---
name: capturas
description: >-
  Capturas compartidas de las pantallas del proyecto en .shots/, las mismas para todos los agentes: se leen antes de
  sacar ninguna y solo se rehace la que haya cambiado. USAR cuando haya que VER la web o la app (¿cómo se ve?,
  revisa el móvil, comprueba el cambio, compara), al cerrar un cambio visual, para enseñar antes y después sin tocar
  el código, para estados (menú abierto, error de formulario) y con «/capturas init». Next.js, Vite, Astro, HTML, Expo
  (vía web) y Shopify.
argument-hint: "[init | status | pagina... | --all | --vp movil,desk | --force | variantes <archivo.mjs>]"
---

# Capturas compartidas

Hay **una captura por pantalla y viewport, para todos los agentes**. Se lee la que hay; si cambias algo que se ve en ella, se rehace y sustituye a la anterior.

Desde la raíz del proyecto. Sin `shots.config.json`, sigue `references/init.md`.

```sh
S=~/.claude/skills/capturas/scripts
node $S/shots.mjs --status              # qué hay, si está al día y qué archivos cambiaron
node $S/shots.mjs [pagina] [--vp movil] # rehace solo las viejas; sin argumentos, las principales
node $S/variantes.mjs <archivo.mjs>     # estados, zonas y antes/después
```

- **Al día:** se lee la guardada. Mejor el trozo que interesa (`<pagina>-<vp>-N.png`, una pantalla cada uno); la entera, para juzgar el orden de toda la página.
- **Vieja o falta:** se rehace esa. Si lo que cambió no afecta a lo que miras, la vieja sirve; dilo.
- **Otra ruta, viewport o estado:** `variantes.mjs`. Si se va a mirar a menudo, se añade a `shots.config.json`.
- **Al cerrar un cambio visual:** `shots.mjs` y mirar las que han cambiado. Si se olvida, un hook lo hace al acabar el turno si el servidor está abierto (`.shots/.auto.log`).

Al responder, di de qué captura sale y si estaba al día.

## Variantes: estados, y antes y después

Abre la página, captura una zona, aplica el cambio en el navegador y la vuelve a capturar. El archivo va en el scratchpad; la salida, en `.shots/variantes/`.

```js
export default [
  // css o apply (función que corre en la página); region: { selector, pad, height } | { y, height } | nada (la pantalla)
  { name: "listado-blanco", path: "/productos/oficina", region: { selector: "main section:nth-of-type(2)", height: 700 },
    css: "#listado { background: #fff !important }" },
  { name: "sin-nota", path: "/producto/silla-x", apply: () => document.querySelector("#nota")?.remove() },
  // prepare corre en Node con la página de Playwright: estados (menú abierto, página bajada, formulario con error)
  { name: "menu-movil", path: "/", vp: "movil", only: true,
    prepare: async (page) => { await page.locator("summary:visible", { hasText: /menú/i }).first().click(); } },
];
```

- Una página tal cual, sin `prepare` ni `region`, usa la compartida.
- Mira el JSX antes de escribir el selector: un menú puede ser `<details>` y no `<button>`. `DEBUG=1` da el error completo.
- Para elegir entre propuestas, las parejas en un artifact con una casilla por cambio y «Copiar selección».
- Es un boceto en el navegador. Al aplicarlo de verdad, `shots.mjs`.

## Cuándo no fiarse de «al día»

Una captura caduca cuando cambia el código, los estilos, las fotos o los datos que usa su ruta. No se entera de:

- **Contenido de fuera del repo** (CMS, Firestore, Shopify, una API) ni de piezas cargadas con rutas montadas con variables: `--force`.
- **Animaciones de entrada:** captura con movimiento reducido. Para juzgarlas, aparte.
- **Lo nativo en Expo** (barra de estado, notch, gestos): es la versión web y puede no coincidir con el móvil.
