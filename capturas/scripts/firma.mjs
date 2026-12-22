// De qué archivos depende cada pantalla y qué firma tiene su contenido.
// Una captura caduca solo si cambia algo que se ve en ella: commits, documentos, pruebas y pantallas ajenas no cuentan.
// Ante la duda (ruta que no se encuentra, stack desconocido) una pantalla depende de todo lo visual.
import { readFileSync, existsSync } from "node:fs";
import { join, dirname, basename, posix } from "node:path";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";

const CODIGO = /\.(tsx?|jsx?|mjs|cjs|astro|vue|svelte|css|scss|sass|less|html|liquid)$/;
const DATOS = /\.(json|mdx?|ya?ml|csv|svg|png|jpe?g|webp|avif|gif|ico|mp4|webm|woff2?|ttf|otf)$/;
const FUERA = /(^|\/)(\.[^/]+|node_modules|tests?|__tests__|e2e|docs?|scripts|supabase|spike|playwright-report|test-results)\/|\.(test|spec|stories|d)\.\w+$|(^|\/)(README|CHANGELOG|CLAUDE|AGENTS|LICENSE)[^/]*$|(^|\/)(eslint|prettier|playwright|vitest|jest|lighthouse|commitlint)[^/]*$/i;
const CONFIG = /(^|\/)(next|vite|astro|tailwind|postcss|app|babel|metro)\.config\.\w+$|(^|\/)(src\/)?(middleware|proxy)\.[jt]s$/;
const JSON_AJENO = /(^|\/)(package(-lock)?|tsconfig[^/]*|components|vercel|firebase|shots\.config|turbo|biome|\.?[\w-]*rc|[\w-]+-lock|results)\.json$|(^|\/)pnpm-[^/]*\.yaml$/;
const EXT = ["", ".tsx", ".ts", ".jsx", ".js", ".mjs", ".css", ".astro", ".json", "/index.tsx", "/index.ts", "/index.jsx", "/index.js"];
const sha = (x) => createHash("sha1").update(x).digest("hex");
const leer = (p) => { try { return readFileSync(p, "utf8"); } catch { return ""; } };

export function proyecto(root, cfg) {
  const git = (...a) => execFileSync("git", a, { cwd: root, encoding: "utf8", maxBuffer: 1 << 28, stdio: ["ignore", "pipe", "ignore"] }).split("\0").filter(Boolean);
  let tocados, blobs = new Map();
  try {
    for (const l of git("ls-files", "-s", "-z")) { const [meta, f] = l.split("\t"); blobs.set(f, meta.split(" ")[1]); }
    tocados = new Set([...git("diff", "--name-only", "--relative", "-z"), ...git("ls-files", "-o", "--exclude-standard", "-z")]);
  } catch { return null; } // sin git no hay firma
  const todos = [...new Set([...blobs.keys(), ...tocados])];
  const visibles = new Set(todos.filter((f) => !FUERA.test(f) && (CODIGO.test(f) || DATOS.test(f)) && !JSON_AJENO.test(f)
    && !(/\.md$/.test(f) && !/(^|\/)(content|contenido|posts|blog)\//.test(f)) && (!tocados.has(f) || existsSync(join(root, f)))));

  // El contenido, no el commit: lo limpio usa el blob de git; lo tocado se lee y se calcula igual, para que commitear no cambie nada.
  const cache = new Map();
  const huella = (f) => {
    if (!cache.has(f)) {
      let h = blobs.get(f);
      if (!h || tocados.has(f)) { try { const b = readFileSync(join(root, f)); h = createHash("sha1").update(`blob ${b.length}\0`).update(b).digest("hex"); } catch { h = "borrado"; } }
      cache.set(f, h.slice(0, 12));
    }
    return cache.get(f);
  };

  const alias = todos.filter((f) => /(^|\/)tsconfig[^/]*\.json$/.test(f)).flatMap((f) => {
    const t = leer(join(root, f)), d = dirname(f) === "." ? "" : dirname(f), b = t.match(/"baseUrl"\s*:\s*"([^"]+)"/)?.[1] ?? ".";
    const bloque = t.match(/"paths"\s*:\s*\{([\s\S]*?)\}/)?.[1] ?? "";
    return [...bloque.matchAll(/"([^"]+)"\s*:\s*\[\s*"([^"]+)"/g)].map(([, de, a]) => ({ d, de: de.replace(/\*$/, ""), a: posix.join(d, b, a.replace(/\*$/, "")), comodin: de.endsWith("*") }));
  });
  const paquetes = todos.filter((f) => /\/package\.json$/.test(f)).map((f) => ({ dir: dirname(f), nombre: leer(join(root, f)).match(/"name"\s*:\s*"([^"]+)"/)?.[1] })).filter((p) => p.nombre);
  const archivo = (p) => {
    const sin = p.replace(/\.(js|jsx|mjs)$/, "");
    return EXT.map((e) => p + e).find((x) => visibles.has(x)) ?? EXT.map((e) => sin + e).find((x) => visibles.has(x));
  };
  const resolver = (desde, que) => {
    que = que.split("?")[0];
    if (que.startsWith(".")) return [archivo(posix.join(dirname(desde), que))];
    for (const a of alias) if ((!a.d || desde.startsWith(a.d + "/")) && (a.comodin ? que.startsWith(a.de) : que === a.de)) {
      const r = archivo(posix.join(a.a, a.comodin ? que.slice(a.de.length) : ""));
      if (r) return [r];
    }
    const p = paquetes.find((x) => que === x.nombre || que.startsWith(x.nombre + "/"));
    return p ? [...visibles].filter((f) => f.startsWith(p.dir + "/") && CODIGO.test(f)) : [];
  };

  const memo = new Map();
  const analiza = (f) => {
    if (!memo.has(f)) {
      const t = CODIGO.test(f) || /\.(json|mdx?|ya?ml|csv)$/.test(f) ? leer(join(root, f)) : "";
      const deps = CODIGO.test(f) || /\.mdx$/.test(f) ? [...t.matchAll(/(?:\bfrom|\bimport|\brequire|@import|\burl)\s*\(?\s*(?:url\()?\s*["'`]?([^"'`)\s;]+)/g)].flatMap((m) => resolver(f, m[1])).filter(Boolean) : [];
      const cita = new Set([...t.matchAll(/[\p{L}\w@.-]+\.(?:json|mdx?|ya?ml|csv|svg|png|jpe?g|webp|avif|gif|ico|mp4|webm|woff2?|ttf|otf)\b/gu)].map((m) => m[0]));
      const vagos = CODIGO.test(f) ? [...t.matchAll(/\bimport\s*\(\s*["'`]([^"'`]+)/g)].flatMap((m) => resolver(f, m[1])).filter(Boolean) : [];
      memo.set(f, { deps, cita, vagos });
    }
    return memo.get(f);
  };
  const alcanza = (entradas, corte = new Set()) => {
    const v = new Set(), q = [...entradas];
    while (q.length) { const f = q.pop(); if (v.has(f) || corte.has(f)) continue; v.add(f); q.push(...analiza(f).deps); }
    return v;
  };

  // Next.js (app router): la página de esa ruta y los layouts que la envuelven.
  const appDirs = [...new Set(todos.map((f) => f.match(/^((?:.*\/)?(?:src\/)?app)\/(?:.*\/)?(?:page|layout)\.[jt]sx?$/)?.[1]).filter(Boolean))].sort((a, b) => a.length - b.length);
  const rutas = (ruta) => {
    for (const app of appDirs) {
      const paginas = [...visibles].filter((f) => f.startsWith(app + "/") && /\/page\.[jt]sx?$/.test(f));
      const segs = decodeURI(ruta.split(/[?#]/)[0]).split("/").filter(Boolean);
      const puntos = (f) => {
        const s = f.slice(app.length + 1).split("/").slice(0, -1).filter((x) => !/^(\(.*\)|@.*)$/.test(x));
        let n = 0;
        for (let i = 0; i < s.length; i++) {
          if (/^\[?\[\.\.\./.test(s[i])) return segs.length > i || s[i].startsWith("[[") ? n : -1;
          if (segs[i] === undefined) return -1;
          if (s[i] === segs[i]) n += 10; else if (/^\[/.test(s[i])) n += 1; else return -1;
        }
        return s.length === segs.length ? n + 1 : -1;
      };
      const [mejor] = paginas.map((f) => [puntos(f), f]).filter(([n]) => n >= 0).sort((a, b) => b[0] - a[0]);
      if (!mejor) continue;
      const out = [mejor[1]];
      for (let d = dirname(mejor[1]); d.startsWith(app); d = dirname(d)) out.push(...[...visibles].filter((f) => dirname(f) === d && /^(layout|template)\.[jt]sx?$/.test(basename(f))));
      return out;
    }
  };

  const principal = [...visibles].filter((f) => /^(src\/)?(main|index|App)\.[jt]sx?$/.test(f) || f === "index.html");
  const pkg = (() => { try { const j = JSON.parse(leer(join(root, "package.json"))); return JSON.stringify(j.dependencies ?? {}); } catch { return ""; } })();
  // Lo que no se importa: datos de cualquier sitio, y fotos o fuentes solo si están en la carpeta que se sirve.
  const sueltos = [...visibles].filter((f) => !CODIGO.test(f) && (/\.(json|mdx?|ya?ml|csv)$/.test(f) || !appDirs.length && !principal.length || /(^|\/)(public|static)\//.test(f)));

  function archivosDe(p) {
    let v;
    if (p.entry) {
      if (!visibles.has(p.entry)) throw new Error(`shots.config.json: no existe la entrada «${p.entry}» de «${p.name}»`);
      // Lo común es lo que carga la app al abrirse, sin entrar en las pantallas que carga aparte (lazy).
      const comun = alcanza(principal), aparte = new Set([...comun].flatMap((f) => analiza(f).vagos));
      v = new Set([...alcanza(principal, aparte), ...alcanza([p.entry])]);
    } else {
      const r = rutas(p.path);
      if (!r) return [...visibles].sort();
      v = alcanza(r);
    }
    for (const f of visibles) if (CONFIG.test(f)) v.add(f);
    // Fotos, fuentes y datos que no se importan: cuentan para quien los nombra; si no los nombra nadie, para todas.
    const citas = new Set([...v].flatMap((f) => [...analiza(f).cita]));
    for (const f of sueltos) if (citas.has(basename(f)) || !nombrados().has(basename(f))) v.add(f);
    return [...v].sort();
  }
  let _n; const nombrados = () => (_n ??= new Set([...visibles].filter((f) => CODIGO.test(f) || /\.(json|mdx?|ya?ml|csv)$/.test(f)).flatMap((f) => [...analiza(f).cita])));

  const hechos = new Map();
  /** { sig, archivos: { ruta: huella } } de una página con un viewport. */
  return (p, vp) => {
    if (!hechos.has(p.name)) hechos.set(p.name, Object.fromEntries(archivosDe(p).map((f) => [f, huella(f)])));
    const archivos = hechos.get(p.name);
    return { archivos, sig: sha(JSON.stringify([archivos, pkg, p.path, vp, cfg.hideSelectors ?? []])).slice(0, 12) };
  };
}

/** Qué ha cambiado entre la captura y ahora, para decidir si la vieja aún sirve. */
export function cambios(antes, ahora) {
  if (!antes) return [];
  return [...new Set([...Object.keys(antes), ...Object.keys(ahora)])].filter((f) => antes[f] !== ahora[f]);
}
