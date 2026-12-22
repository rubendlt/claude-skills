// Piezas comunes de shots.mjs y variantes.mjs: buscar Playwright, abrir navegadores, arrancar el servidor
// del proyecto, quitar el banner de cookies y cargar las imágenes diferidas.
import { createRequire } from "node:module";
import { readdirSync, existsSync, readlinkSync, realpathSync } from "node:fs";
import { join } from "node:path";
import { homedir, platform } from "node:os";
import { execSync, spawn } from "node:child_process";
import { createServer } from "node:net";

const H = homedir();
const MAC = platform() === "darwin";

export function die(m) { console.error(m); process.exit(1); }

export function findPlaywright(root) {
  const roots = [join(root, "node_modules")];
  try { roots.push(execSync("npm root -g", { encoding: "utf8" }).trim()); } catch {}
  try { roots.push(execSync("pnpm root -g", { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim()); } catch {}
  const npx = join(H, ".npm/_npx");
  if (existsSync(npx)) for (const s of readdirSync(npx)) roots.push(join(npx, s, "node_modules"));
  for (const r of roots) for (const pkg of ["playwright", "playwright-core"])
    if (existsSync(join(r, pkg))) return createRequire(join(r, "x.js"))(pkg);
  return null;
}

export function browserPool(pw) {
  const browsers = {};
  async function get(name) {
    if (browsers[name]) return browsers[name];
    try { browsers[name] = await pw[name].launch(); }
    catch {
      if (name === "chromium") {
        const cache = process.env.PLAYWRIGHT_BROWSERS_PATH || (MAC ? join(H, "Library/Caches/ms-playwright") : join(H, ".cache/ms-playwright"));
        const exe = existsSync(cache) && readdirSync(cache).filter((d) => /^chromium-\d+$/.test(d)).sort().reverse()
          
          .flatMap((d) => ["chrome-linux64/chrome", "chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing", "chrome-mac/Chromium.app/Contents/MacOS/Chromium"].map((r) => join(cache, d, r))).find(existsSync);
        if (!exe) throw new Error("Sin Chromium: npx -y playwright install chromium");
        browsers[name] = await pw.chromium.launch({ executablePath: exe });
      } else {
        console.error(`(sin ${name}: uso Chromium con viewport móvil)`);
        browsers[name] = await get("chromium");
      }
    }
    return browsers[name];
  }
  const closeAll = () => Promise.all([...new Set(Object.values(browsers))].map((b) => b.close().catch(() => {})));
  return { get, closeAll };
}

/** Puertos abiertos y la carpeta del proceso que los abrió, o null si el sistema no lo dice. */
function puertos() {
  const sh = (c) => execSync(c, { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] });
  try {
    if (!MAC) return sh("ss -ltnpH").split("\n").flatMap((l) => {
      const port = l.match(/:(\d+)\s+\S+:\*/)?.[1];
      return [...l.matchAll(/pid=(\d+)/g)].flatMap(([, pid]) => { try { return [{ port: +port, cwd: readlinkSync(`/proc/${pid}/cwd`) }]; } catch { return []; } });
    });
    const out = []; let pid;
    for (const l of sh("lsof -nP -iTCP -sTCP:LISTEN -Fpn").split("\n")) {
      if (l[0] === "p") pid = l.slice(1);
      else if (l[0] === "n") out.push({ pid, port: +l.split(":").pop() });
    }
    const cwd = {};
    for (const p of new Set(out.map((o) => o.pid))) cwd[p] = sh(`lsof -a -d cwd -p ${p} -Fn`).split("\n").find((l) => l[0] === "n")?.slice(1);
    return out.map((o) => ({ port: o.port, cwd: cwd[o.pid] })).filter((o) => o.cwd);
  } catch { return null; }
}

const responde = async (base, ruta = "/") => {
  try { const r = await fetch(base + ruta, { signal: AbortSignal.timeout(20000) }); return r.status < 400 && /html/.test(r.headers.get("content-type") ?? ""); } catch { return false; }
};
const libre = () => new Promise((ok) => { const s = createServer().listen(0, () => { const { port } = s.address(); s.close(() => ok(port)); }); });

/**
 * Servidor de ESTE proyecto: { base, server }. `server` solo si hubo que arrancarlo (para pararlo al acabar).
 * Varios proyectos comparten el puerto 3000, así que se mira de qué carpeta es el proceso antes de fiarse.
 * Con `soloAbierto`, devuelve null si no hay ninguno abierto en vez de arrancarlo.
 */
export async function ensureServer(cfg, root, { soloAbierto = false } = {}) {
  const base = (cfg.baseUrl ?? "http://localhost:3000").replace(/\/$/, "");
  const url = new URL(base), ruta = (cfg.pages?.find((p) => p.key) ?? cfg.pages?.[0])?.path ?? "/";
  if (!/^(localhost|127\.0\.0\.1|\[::1\]|0\.0\.0\.0)$/.test(url.hostname)) return { base };
  const dir = realpathSync(root), pref = +url.port || 80;
  const buscar = async () => {
    const lista = puertos();
    if (!lista?.length) return (await responde(base, ruta)) ? base : null; // el sistema no dice de quién es
    const mios = [...new Set(lista.filter((o) => o.cwd === dir || o.cwd.startsWith(dir + "/")).map((o) => o.port))].sort((a, b) => (b === pref) - (a === pref));
    for (const p of mios) { const b = `${url.protocol}//localhost:${p}`; if (await responde(b, ruta)) return b; }
    // Un servidor lanzado desde otra carpeta (Docker, shopify) solo vale si no se sabe de quién es el puerto.
    return !lista.some((o) => o.port === pref) && (await responde(base, ruta)) ? base : null;
  };
  const ya = await buscar();
  if (ya) return { base: ya };
  if (soloAbierto) return null;
  if (!cfg.start) die(`${base} no responde y shots.config.json no tiene "start". Arranca el servidor y repite.`);
  const ocupado = puertos()?.some((o) => o.port === pref);
  const port = ocupado ? await libre() : pref;
  console.log(`Arrancando: ${cfg.start}${ocupado ? ` (el puerto ${pref} es de otro proyecto; uso otro)` : ""}`);
  const server = spawn(cfg.start, { cwd: root, shell: true, stdio: "ignore", detached: true, env: { ...process.env, PORT: String(port) } });
  const parar = () => { try { process.kill(-server.pid); } catch {} };
  for (const s of ["SIGINT", "SIGTERM"]) process.once(s, () => { parar(); process.exit(1); });
  const t0 = Date.now();
  for (let b; ; await new Promise((r) => setTimeout(r, 1000))) {
    if ((b = await buscar())) return { base: b, server };
    if (Date.now() - t0 > 180000) { parar(); die(`El servidor del proyecto no respondió en 3 min (${cfg.start}).`); }
  }
}

export const hideCss = (cfg) => "nextjs-portal, [data-nextjs-toast], #vite-error-overlay, #__next-build-watcher { display: none !important; }"
  + (cfg.hideSelectors?.length ? `${cfg.hideSelectors.join(",")} { display: none !important; }` : "");

export async function dismissCookies(page) {
  for (const re of [/^(rechazar|reject|decline|deny|denegar)/i, /^(aceptar|accept|agree|allow|entendido|ok)$/i]) {
    const btn = page.getByRole("button", { name: re }).first();
    if (await btn.isVisible({ timeout: 800 }).catch(() => false)) { await btn.click({ timeout: 2000 }).catch(() => {}); return; }
  }
}

export async function loadLazy(page) {
  await page.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += window.innerHeight) {
      window.scrollTo({ top: y, behavior: "instant" }); await new Promise((r) => setTimeout(r, 120));
    }
    window.scrollTo({ top: 0, behavior: "instant" }); await new Promise((r) => setTimeout(r, 200));
  }).catch(() => {});
  await page.waitForLoadState("networkidle", { timeout: 8000 }).catch(() => {});
  await page.evaluate(() => document.fonts?.ready).catch(() => {});
}

/** Espera a las imágenes que falten, con techo: una imagen diferida fuera de pantalla nunca dispara onload. */
export async function settleImages(page, ms = 3000) {
  await page.evaluate((ms) => Promise.race([
    new Promise((r) => setTimeout(r, ms)),
    Promise.all([...document.images].filter((i) => !i.complete).map((i) => new Promise((r) => { i.onload = i.onerror = r; }))),
  ]), ms).catch(() => {});
}
