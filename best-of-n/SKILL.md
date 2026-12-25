---
name: best-of-n
description: Genera N variantes de diseño en paralelo con subagentes (un worktree por variante), las captura en navegador y eliges la mejor. Para secciones o animaciones grandes y ambiguas (hero, layout de página, secuencia de scroll). Solo en cuentas que usan subagentes; si no, o si es una pieza pequeña (un botón, una tarjeta, un toast), usar prototype.
argument-hint: "<componente o sección> [— direcciones opcionales separadas por ;]"
---

# Best-of-N de diseño

Objetivo: cuando una decisión de diseño es ambigua (un hero, una secuencia de scroll, un layout, un estado vacío), generar **3-4 variantes distintas en paralelo** y dejar que el usuario elija viéndolas de verdad, en vez de iterar una sola a ciegas. El código generado es barato; el gusto es el cuello de botella.

Encargo: **$ARGUMENTS**

## Antes de empezar

- **¿Ha pedido el usuario esta skill o usar subagentes?** Invocar `best-of-n` ya es pedirlos. Si no ha pedido ninguna de las dos cosas, no sigas: usa la skill `prototype` (variantes en el mismo árbol, sin subagentes) y dilo en una línea.
- **¿Pieza pequeña?** Un componente suelto va con `prototype`; esta skill es para secciones o páginas donde las variantes necesitan su propio servidor.

## Protocolo

1. **Acotar antes de generar.** Si el encargo o las direcciones no están claros, para y pregunta: ¿qué elemento exacto?, ¿qué referencia o tono?, ¿qué debe variar (composición, tipografía, movimiento, color) y qué queda fijo (contenido, marca)? Un brief borroso desperdicia worktrees.

2. **Definir N direcciones DISTINTAS** (no N intentos del mismo enfoque). Para trabajo editorial o landing, ejes típicos: tipográfico colosal frente a minimal de filetes finos; estático frente a guiado por scroll; denso frente a aireado. Cada variante, una tesis de diseño con nombre. Aplica el criterio anti-slop de `ux-craft` (`slop.md`) y las reglas del proyecto.

3. **Generar en paralelo, aislado.** Un subagente por variante con la herramienta Agent e `isolation: "worktree"`: cada uno trabaja en su propia copia del repo y solo implementa su dirección. Tope **3-4 variantes**: con más, el cuello de botella pasas a ser tú revisando. Cada subagente deja la variante renderizable (su servidor de desarrollo en un **puerto propio**, que le indicas tú) y dice en su respuesta la rama, la ruta del worktree y la URL; no basta con el diff.

4. **Capturar y comparar.** Captura todas las variantes en los mismos viewports y con los mismos datos, en una sola llamada (escritorio 1440×900 y móvil 390×844; `--full` si importa lo de abajo):

   ```sh
   node ~/.claude/skills/investigar-ui/scripts/capture.mjs <carpeta> "http://localhost:3101/|propia" "http://localhost:3102/|propia" ...
   ```

   (`variantes.mjs` de `capturas` no sirve aquí: usa un solo `baseUrl`.) Preséntalas lado a lado (en un artifact si el entorno lo permite) con su nombre de tesis y una línea de qué la distingue. **No elijas tú por defecto**: es una decisión de gusto del usuario; da tu recomendación con su porqué.

5. **Integrar y limpiar.** Integra solo la elegida en la rama de trabajo. Si el usuario lo pide, injerta el mejor detalle de las descartadas. Para los servidores de desarrollo y elimina los worktrees y las ramas de las demás (`git worktree remove`, `git branch -D`). Sin residuos.

## Guardarraíles

- Comprobar en el navegador antes de dar una variante por «lista»: nada de darla por buena leyendo el código.
- Respeta `prefers-reduced-motion` en toda variante con animación.
- Si solo hay una dirección sensata, dilo y **no** fuerces N variantes artificiales: el patrón es para ambigüedad real.
- Accesibilidad y contraste WCAG AA en todas las variantes, no solo en la ganadora.
