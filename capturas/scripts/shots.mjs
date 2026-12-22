#!/usr/bin/env node
// Capturas del proyecto con caché: solo rehace las que el código ha dejado viejas.
// Uso (desde la raíz del proyecto):
//   node ~/.claude/skills/capturas/scripts/shots.mjs [opciones] [pagina...]
//   pagina...        nombres de shots.config.json (por defecto, las marcadas "key")
//   --all            todas las páginas del config
//   --vp a,b         viewports (por defecto, los marcados "key")
//   --force          rehacer aunque estén al día
//   --status         solo decir qué está al día y qué no, sin capturar
//   --auto           lo usa el hook al terminar un turno: solo si el servidor del proyecto ya está abierto, sin ruido
// Salida en .shots/: <pagina>-<vp>.png (página entera) y <pagina>-<vp>-N.png (trozos de una pantalla),
// manifest.json, firmas/ (de qué archivos salió cada captura) e index.md (qué hay).
// Hay una sola captura por pantalla: la nueva sustituye a la anterior. Si varios agentes lo lanzan a la vez,
// esperan turno y aprovechan lo que haya hecho el primero.
import { die, findPlaywright, browserPool, ensureServer, hideCss, dismissCookies, loadLazy } from "./lib.mjs";
import { proyecto, cambios } from "./firma.mjs";
import { readdirSync, existsSync, mkdirSync, readFileSync, writeFileSync, renameSync, rmSync } from "node:fs";
import { join } from "node:path";
import { setPriority } from "node:os";

try { setPriority(10); } catch {} // en segundo plano: que no frene el ordenador
const ROOT = process.cwd();
const OUT = join(ROOT, ".shots");
const MAX_SEGMENTS = 10;

// ---------- config ----------
const cfgPath = join(ROOT, "shots.config.json");
if (!existsSync(cfgPath)) { console.error("Falta shots.config.json en la raíz (ver SKILL.md → Preparar el proyecto)."); process.exit(1); }
const cfg = JSON.parse(readFileSync(cfgPath, "utf8"));
const DEFAULT_VP = {
  movil: { width: 375, height: 812, mobile: true, browser: "webkit", key: true },
  desk: { width: 1366, height: 768, key: true },
};
const viewports = cfg.viewports ?? DEFAULT_VP;
const pages = cfg.pages ?? [];

const args = process.argv.slice(2);
const FLAGS = ["--all", "--vp", "--force", "--status", "--auto"];
const unknown = args.find((a) => a.startsWith("-") && !FLAGS.includes(a));
if (unknown) {
  const help = unknown === "--help" || unknown === "-h";
  if (!help) console.error(`Opción desconocida: ${unknown}`);
  console.log("Uso: shots.mjs [--all] [--vp a,b] [--force] [--status] [--auto] [pagina...]\nPáginas: " + pages.map((p) => p.name).join(", ")
    + "\nViewports: " + Object.keys(viewports).join(", "));
  process.exit(help ? 0 : 1);
}
const flag = (f) => args.includes(f);
const opt = (f) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : undefined; };
const vpArg = opt("--vp");
const names = args.filter((a, i) => !a.startsWith("--") && args[i - 1] !== "--vp");

const selPages = names.length ? names.map((n) => pages.find((p) => p.name === n) ?? die(`Página «${n}» no está en shots.config.json`))
  : flag("--all") ? pages : pages.filter((p) => p.key);
const selVps = (vpArg ? vpArg.split(",") : Object.keys(viewports).filter((v) => viewports[v].key))
  .map((v) => viewports[v] ? v : die(`Viewport «${v}» no está en shots.config.json`));


// ---------- qué está al día ----------
const manifestPath = join(OUT, "manifest.json");
const id = (p, v) => `${p.name}-${v}`;
const json = (f) => { try { return JSON.parse(readFileSync(f, "utf8")); } catch { return undefined; } };
const firmaPath = (k) => join(OUT, "firmas", `${k}.json`);
let manifest = json(manifestPath) ?? {};
const nuevoFirmante = () => proyecto(ROOT, { ...cfg, pages });
let firma = nuevoFirmante();
if (!firma && !flag("--auto")) console.error("(sin git no se puede saber si una captura está al día: se rehacen todas)");
const alDia = ({ p, v }) => firma && manifest[id(p, v)]?.sig === firma(p, viewports[v]).sig && existsSync(join(OUT, `${id(p, v)}.png`));
const pedidas = selPages.flatMap((p) => selVps.map((v) => ({ p, v })));

function writeIndex() {
  const rows = Object.entries(manifest).sort(([a], [b]) => a.localeCompare(b)).map(([k, m]) =>
    `| \`${k}.png\` | ${m.url} | ${m.vp} | ${m.segments} | ${m.date} |`);
  writeFileSync(join(OUT, "index.md"),
    `# Capturas\n\nUna por pantalla, compartida por todos los agentes. Para saber si están al día: \`node ~/.claude/skills/capturas/scripts/shots.mjs --status\`.\n` +
    `Trozos: \`<nombre>-1.png\` … \`-N.png\`, una pantalla cada uno (leer solo el que interese).\n\n` +
    `| Archivo | URL | Viewport | Trozos | Fecha (UTC) |\n|---|---|---|---|---|\n${rows.join("\n")}\n`);
}

if (flag("--status")) {
  for (const x of pedidas) {
    const k = id(x.p, x.v), m = manifest[k];
    let nota = "";
    if (m && !alDia(x) && firma) {
      const c = cambios(json(firmaPath(k)), firma(x.p, viewports[x.v]).archivos);
      if (c.length) nota = `  desde entonces cambió: ${c.slice(0, 4).join(", ")}${c.length > 4 ? ` y ${c.length - 4} más` : ""}`;
    }
    console.log(`${!m ? "✗ falta " : alDia(x) ? "✅ al día" : "⚠️ vieja"}  .shots/${k}.png${nota}`);
  }
  process.exit(0);
}
if (!flag("--force") && pedidas.every(alDia)) { if (!flag("--auto")) console.log("Todo al día. Nada que capturar: lee las de .shots/."); process.exit(0); }

// ---------- turno: un solo proceso captura a la vez ----------
mkdirSync(join(OUT, "firmas"), { recursive: true });
const LOCK = join(OUT, ".turno");
const vivo = (pid) => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === "EPERM"; } };
for (let avisado = false, t0 = Date.now(); ;) {
  try { writeFileSync(LOCK, String(process.pid), { flag: "wx" }); break; } catch {}
  const pid = +(existsSync(LOCK) ? readFileSync(LOCK, "utf8") : 0);
  if (pid && !vivo(pid)) { rmSync(LOCK, { force: true }); continue; }
  if (Date.now() - t0 > 600000) die("Otro proceso lleva 10 min capturando. Mira .shots/.turno.");
  if (!avisado && !flag("--auto")) { console.log("Otro agente está capturando: espero y aprovecho las suyas."); avisado = true; }
  await new Promise((r) => setTimeout(r, 700));
}
process.on("exit", () => { try { if (+readFileSync(LOCK, "utf8") === process.pid) rmSync(LOCK); } catch {} });
manifest = json(manifestPath) ?? {};
firma = nuevoFirmante();
const todo = pedidas.filter((x) => flag("--force") || !alDia(x));
if (!todo.length) { if (!flag("--auto")) console.log("Ya las ha hecho otro agente. Lee las de .shots/."); process.exit(0); }

// ---------- servidor y navegador ----------
const pw = findPlaywright(ROOT) ?? die("No encuentro Playwright: npx -y playwright install chromium webkit");
const srv = await ensureServer({ ...cfg, pages }, ROOT, { soloAbierto: flag("--auto") });
if (!srv) process.exit(0);
const { base, server } = srv;
const { get: getBrowser, closeAll } = browserPool(pw);
const HIDE = hideCss(cfg);

// ---------- captura ----------
let failed = 0;
async function captura({ p, v }) {
  const vp = viewports[v], name = id(p, v), url = base + p.path;
  const f = firma?.(p, vp); // antes de capturar: si alguien cambia el código a mitad, quedará como vieja
  let ctx;
  try {
    const browser = await getBrowser(vp.browser ?? "chromium");
    ctx = await browser.newContext({
      viewport: { width: vp.width, height: vp.height }, locale: cfg.locale ?? "es-ES",
      isMobile: !!vp.mobile && (vp.browser ?? "chromium") === "chromium", hasTouch: !!vp.mobile,
      deviceScaleFactor: vp.scale ?? 1, reducedMotion: "reduce",
    });
    const page = await ctx.newPage();
    const res = await page.goto(url, { waitUntil: "load", timeout: 90000 });
    if (res && res.status() >= 400) throw new Error(`HTTP ${res.status()}`);
    await page.waitForLoadState("networkidle", { timeout: 8000 }).catch(() => {}); // con conexiones en directo nunca llega
    await page.addStyleTag({ content: HIDE }).catch(() => {});
    await dismissCookies(page);
    await loadLazy(page);
    const height = await page.evaluate(() => document.documentElement.scrollHeight);
    const n = Math.min(MAX_SEGMENTS, Math.ceil(height / vp.height));
    // Quieta: dos capturas seguidas iguales. Un servidor de desarrollo puede estar recargando estilos.
    let img = await page.screenshot({ fullPage: true });
    for (let k = 0; k < 5; k++) { await page.waitForTimeout(250); const otra = await page.screenshot({ fullPage: true }); if (otra.equals(img)) break; img = otra; }
    // Los trozos se cortan de esa misma imagen. Todo va a un nombre provisional; la anterior se quita con la nueva completa.
    const hechas = [], tmp = (nombre) => { const t = join(OUT, `.nueva-${nombre}`); hechas.push([t, join(OUT, nombre)]); return t; };
    writeFileSync(tmp(`${name}.png`), img);
    const mesa = await ctx.newPage();
    await mesa.setContent(`<meta name="viewport" content="width=device-width"><style>*{margin:0}img{display:block;width:${vp.width}px}</style><img decoding="sync" src="data:image/png;base64,${img.toString("base64")}">`, { waitUntil: "load" });
    const pintada = () => mesa.evaluate(async () => { await document.querySelector("img").decode(); for (let k = 0; k < 3; k++) await new Promise(requestAnimationFrame); }); // WebKit pinta en blanco si no se espera
    for (let i = 0; i < n; i++) {
      const alto = Math.min(vp.height, height - i * vp.height);
      await mesa.evaluate((y) => { document.querySelector("img").style.marginTop = `-${y}px`; }, i * vp.height);
      await pintada();
      await mesa.screenshot({ path: tmp(`${name}-${i + 1}.png`), clip: { x: 0, y: 0, width: vp.width, height: alto } });
    }
    for (const a of readdirSync(OUT)) if (a.startsWith(name + "-") && /^\d+\.png$/.test(a.slice(name.length + 1))) rmSync(join(OUT, a));
    for (const [de, a] of hechas) renameSync(de, a);
    if (f) writeFileSync(firmaPath(name), JSON.stringify(f.archivos));
    manifest[name] = { sig: f?.sig, url: p.path, vp: `${vp.width}×${vp.height}${vp.browser === "webkit" ? " WebKit" : ""}`,
      segments: n + (height > MAX_SEGMENTS * vp.height ? "+" : ""), date: new Date().toISOString().slice(0, 16).replace("T", " ") };
    writeFileSync(manifestPath, JSON.stringify(manifest, null, 2));
    console.log(`✓ .shots/${name}.png (${n} trozos)`);
  } catch (e) {
    failed++; console.error(`✗ ${url} (${v}): ${e.message.split("\n")[0]}${manifest[name] ? " · se queda la anterior" : ""}`);
    for (const a of readdirSync(OUT)) if (a.startsWith(`.nueva-${name}`)) rmSync(join(OUT, a), { force: true });
  }
  await ctx?.close().catch(() => {});
}
try {
  for (const n of new Set(todo.map(({ v }) => viewports[v].browser ?? "chromium"))) await getBrowser(n);
  // Compilar cada ruta antes de abrirla: si se compila otra a la vez, los estilos cambian a mitad de una captura.
  for (const ruta of new Set(todo.map(({ p }) => p.path))) await fetch(base + ruta, { signal: AbortSignal.timeout(90000) }).then((r) => r.text()).catch(() => {});
  const cola = [...todo];
  await Promise.all(Array.from({ length: 2 }, async () => { for (let x; (x = cola.shift()); ) await captura(x); }));
} finally {
  await closeAll();
  if (server) try { process.kill(-server.pid); } catch {}
  writeIndex();
}
const sinHacer = pages.filter((p) => p.key).flatMap((p) => Object.keys(viewports).filter((v) => viewports[v].key).map((v) => id(p, v))).filter((k) => !manifest[k]);
if (sinHacer.length) console.log(`Faltan ${sinHacer.length} pantallas principales por capturar (${sinHacer.slice(0, 5).join(", ")}${sinHacer.length > 5 ? "…" : ""}). Ejecuta shots.mjs sin argumentos para dejarlas hechas a los demás agentes.`);
if (failed) { console.error(`${failed} captura(s) fallida(s).`); process.exitCode = 2; }
