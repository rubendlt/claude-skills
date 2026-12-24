---
name: capturas
description: >-
  Capturas compartidas de las pantallas del proyecto en .shots/, las mismas para todos los agentes: se leen antes de
  sacar ninguna y solo se rehace la que cambió. USAR cuando haya que VER la web o la app (¿cómo se ve?, revisa el
  móvil, comprueba el cambio, compara), al cerrar un cambio visual, para un antes y después sin tocar código, para
  estados (menú abierto, error) y con «/capturas init». Next.js, Vite, Astro, HTML, Expo (vía web) y Shopify.
argument-hint: "[init | status | pagina... | --all | --vp movil,desk | --force | variantes <archivo.mjs>]"
---

# Capturas compartidas

**Una captura por pantalla y viewport, para todos los agentes.** Lee la que hay; si cambias algo que se ve en ella, rehazla: sustituye a la anterior.

Desde la raíz del proyecto. Sin `shots.config.json`, sigue `references/init.md`.

```sh
S=~/.claude/skills/capturas/scripts
node $S/shots.mjs --status              # qué hay, si está al día y qué archivos cambiaron
node $S/shots.mjs [pagina] [--vp movil] # rehace solo las viejas; sin argumentos, las principales
node $S/variantes.mjs <archivo.mjs>     # estados, zonas y antes/después
```

- **Al día:** léela. Mejor el trozo que interesa (`<pagina>-<vp>-N.png`, uno por pantalla); la entera, para juzgar el orden.
- **Vieja o falta:** rehaz esa, salvo que el cambio no afecte a lo que miras: úsala y dilo.
- **Otra ruta, viewport o estado:** `variantes.mjs`; si se va a mirar a menudo, añádelo a `shots.config.json`.
- **Al cerrar un cambio visual:** `shots.mjs` y mira las que cambiaron. Si se olvida, lo hace un hook al acabar el turno, si el servidor ya está abierto (`.shots/.auto.log`).

Al responder, di de qué captura sale y si estaba al día.

## Variantes: estados, y antes y después

Captura una zona antes y después de aplicar el cambio en el navegador. Archivo, en el scratchpad; salida, en `.shots/variantes/`.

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

- Con `only: true` y sin `prepare` ni `region`, reutiliza la captura compartida de esa página.
- Mira el JSX antes de escribir el selector: un menú puede ser `<details>` y no `<button>`. `DEBUG=1` da el error completo.
- Para elegir entre propuestas: las parejas en un artifact, una casilla por cambio y «Copiar selección».
- Es un boceto: al aplicarlo de verdad, `shots.mjs`.

## Cuándo no fiarse de «al día»

Caduca al cambiar el código, los estilos, las fotos o los datos que usa su ruta. No se entera de:

- **Contenido de fuera del repo** (CMS, Firestore, Shopify, una API) ni piezas cargadas con rutas montadas con variables: `--force`.
- **Animaciones de entrada:** captura con movimiento reducido; se juzgan aparte.
- **Lo nativo en Expo** (barra de estado, notch, gestos): es la versión web, puede no coincidir.
