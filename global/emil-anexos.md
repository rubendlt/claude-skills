# Lo que añaden otros autores a las skills de Emil

Se lee después de la skill de Emil, por su sección. Solo lo que él no dice o lo que lo matiza; si choca, manda Emil en su terreno y el proyecto por encima de todo.

## emil-design-eng (microinteracciones, estados y pulido de componentes)

Emil cubre cómo se mueve la interacción (pulsar, popovers, tooltips, transiciones, muelles, hover en táctil). Esto es lo que añaden los demás, sobre todo **estados, feedback y confianza**. Medidas (opacidad de cada estado, foco, objetivo táctil): `normas`. Cuánto avanzar frente a lo que el usuario conoce: `maya` (unos detalles pulidos y coherentes en toda la web cuentan como un solo avance).

**Estados y feedback**
- **Cada control con todos sus estados:** normal, hover, pulsado, desactivado; campos con foco, error y aviso; carga y éxito visibles; y un microfeedback que confirme lo hecho («Copiado», «Guardado») (Kole Jain, `fuentes/kolejain/guia.md` § 10).
- **Botón que envía:** mismo ancho, spinner dentro e ignora más clics hasta la respuesta; si falla, se conserva lo escrito y el error va arriba (Sajid, `fuentes/sajid/guia.md` § 12). Actualización optimista solo en lo que casi nunca falla, no en pagos ni borrados (Sajid § 12).
- **Campos:** validar al salir, no mientras se escribe; quitar el error en cuanto se corrige; no solo con color (Sajid § 12). Sacudida con `translate` en el fallo y el mismo mecanismo con una clase de éxito (Sajid § 11).
- **Feedback con contexto**, no solo «hecho»: «2 horas más que ayer» (UX Peak, `fuentes/uxpeak/guia.md`); proyectar el estado futuro antes de confirmar («saldo 1.200 € → 950 €») (UX Peak, en `apps-moviles` § 6).
- **Estado escondido en un píxel:** el punto de «sin guardar», «editado» junto al título, el cursor que avisa de que lo siguiente saldrá en negrita (Mutter, `fuentes/equipos/guia.md` § 11).

**Cuándo y cómo responde**
- **El timing sigue al contenido:** en «añadir al carrito», el contador cambia cuando llega la imagen, no al pulsar, y luego un pulso en el icono (Sajid § 11).
- **Acción al soltar, no al pulsar,** en botones que se pueden cancelar arrastrando fuera; un retardo para distinguir clic de doble clic solo si compiten (Kole Jain § 10).
- **Deshacer mejor que confirmar:** borrar con aviso y «Deshacer»; modal solo para lo irreversible (Kole Jain § 10).
- **Submenús tolerantes** al movimiento en diagonal (el triángulo invisible); en arrastrar y soltar, marcar dónde caerá y acelerar el scroll cerca del borde (Kole Jain § 10).
- **Teclado coherente con el ratón:** si pasas el ratón y luego pulsas una flecha, sigue desde el ratón; decidir qué cierra Escape (Notion, `fuentes/equipos/guia.md`). Lo que tapa el dedo se enseña fuera de él (la lupa, la tecla ampliada) (equipos § 11).
- **Cursor contextual:** lupa sobre fotos ampliables, play sobre vídeo, «arrastrar» en galerías; indicador que se desliza entre pestañas (UX Peak). El fondo que se desliza, con `transform`, no con `left`/`width` (Sajid § 11).

**Cuánto y dónde**
- **Hover que invita, no que apaga:** un tono más claro o un brillo, no desvanecer el enlace; nada esencial solo en hover (Schaad, `fuentes/ycreview/guia.md` § 7).
- **Microinteracción solo en lo interactivo:** hover-lift o press-scale en todo, y `hover:scale-105` en tarjetas, son el uniforme de la IA; cambiar `opacity-80` por «lift con muelle» es cambiar un cliché por otro (`ux-craft/references/slop.md`). «¿Lo harías si te costara una semana?» (Schaad, YC § 7).
- **Afinar hasta que sea sutil:** las tarjetas animadas de Stripe pasaron por varias versiones hasta que dejaron de molestar (equipos); un menú tiene 100-200 detalles y cada usuario nota uno o dos (Notion, en `premium` § 3).
- **Ceremonia solo en lo raro y valioso:** en un hábito que se repite, un pequeño ritual rápido en vez del toast genérico; en una entrega importante, anticipación, revelar y un momento después (Tim Gabe, `fuentes/timgabe/references/onboarding-retencion.md`). Enseñar el trabajo en acciones raras (el dinero en camino de Wise); en lo diario manda la velocidad (`apps-moviles` § 6).
- **El pulido da confianza en sectores de riesgo** (finanzas, salud, seguros) (Tim Gabe); una microinteracción bien hecha es de lo que hace «buena» una web (Crawford, `fuentes/crawford/guia.md` § 7); hovers sin propósito, de lo que la delata (Crawford § 9).
- **Choca con Emil:** la curva con rebote de Sajid (`cubic-bezier(0.3, 0.8, 0.2, 1.3)`) solo en piezas lúdicas o de marketing; en interfaz, las curvas de Emil.

## Movimiento (todas las de animación)

- **El proyecto manda.** Si su `CLAUDE.md` limita el movimiento (p. ej., «nada se mueve si no lo mueve el usuario»), las guías solo sirven para lo permitido. Mejor proponer menos movimiento que justificar más.
- **Subagentes, con criterio.** Donde una guía diga que se lancen en paralelo (auditar), decide tú si compensan.
- **Lo que cuentan los equipos de producto** (criterio, `fuentes/equipos/guia.md` § 4): animar solo lo que explica algo, como arrastrar una tarea a otro estado y ver adónde va; «si animas todo, parece un árbol de Navidad» (Linear). En marketing, preguntar si apoya el mensaje o solo roba atención (Vercel). Afinar hasta que sea sutil: Stripe pasó por versiones con demasiadas líneas y una bola demasiado rápida, y retrasó su web un mes porque cuatro animaciones se sentían torpes. Prototipar el movimiento en el navegador, no en Figma (las curvas se sienten distintas), y en animaciones complejas, una página con controles para que el diseñador ajuste solo (Vercel). Los menús nacen de su disparador (Linear).
- **Sajid** (criterio y recetas CSS, `fuentes/sajid/guia.md` § 11): el timing manda (en «añadir al carrito» el contador cambia cuando llega la imagen, no al pulsar); curvas propias en vez de las de palabra, con su rebote `cubic-bezier(0.3, 0.8, 0.2, 1.3)` solo donde el peso tenga sentido; `perspective: 800px` para 3D creíble; morph SVG con el mismo número de puntos. Sus demos no traen `prefers-reduced-motion` y animan `left`/`width`: aplicarlas con las reglas de `animation-performance` y `review-animations`.
- **Gestos: cuándo se decide la acción** (Rauno Freiberg, `fuentes/equipos/guia.md` § 11): lo ligero se dispara durante el gesto al pasar un umbral; lo destructivo, solo al soltar, para poder arrepentirse. La respuesta empieza en el primer píxel (escala que sigue al dedo, no un salto en el umbral). Lo de al lado se puede mirar sin comprometerse hasta soltar. El origen dice de dónde viene (abrir desde el icono si está a la vista). El dedo tapa lo que toca: el arrastre sigue aunque se salga del control, y lo de debajo se enseña fuera del dedo.
- **Nombrar para poder pedirlo** (Mutter, § 11; Rauch, § 8): «no puedes pedir lo que no sabes nombrar». Estado oculto en un píxel (punto de sin guardar, *cursor affinity*), imanes y zonas de clic que perdonan, el mismo gesto girado 90° como otro patrón. Para el glosario: skill `animation-vocabulary`.
- **En webs de marketing** (`fuentes/ycreview/guia.md` § 7): «¿lo harías si te costara una semana?» (cursor perseguido, luz que sigue al ratón, línea de scroll: fuera); animar lo que refuerza el mensaje, lo que hay que recordar o el CTA cuando ya se ha entendido, no varias cosas a la vez; sin fade-in por bloque al hacer scroll ni scroll secuestrado; hover que refuerza, no que desvanece.
- El pulido general de interfaz (no solo motion) de Emil Kowalski y Apple está en `~/.claude/skills/vendor/emil/skills/emil-design-eng/SKILL.md` y `~/.claude/skills/fuentes/apple/guia.md` (y resumido en las skills `premium` y `apps-moviles`).

## break-ui

Filas que añadir a su tabla de fallos (Linear, `fuentes/equipos/guia.md`):

| A long display name pushes the unique handle (`@user`, email, account ID) out of view, or ranks a spammy name first | Display name and identifier share one truncating line; sort by display name | Give the identifier its own line or `flex-shrink: 0`; truncate the display name first; sort by the stable identifier. This is a security bug, not cosmetic: it enables impersonation (Instagram and Twitter, `fuentes/equipos/guia.md` § 12) |
| Animations stutter or scroll breaks only with long messages | Motion and layout tested with demo-length content | Re-run every animated state with short, medium and very long text before shipping (Linear delayed a launch for this, `fuentes/equipos/guia.md` § 12) |

## mobile-native

- **Modo revisión** (cuando otra skill o una auditoría la llama para revisar, no para arreglar): comprobar en el código, sin cambiar nada, las filas de «The Symptom Table», y dar solo lo que falta, una línea por fallo con el porqué y el archivo. Si todo está, decirlo en una línea. Búsqueda rápida:
  ```bash
  rg -n "tap-highlight|touch-action|overscroll|user-select|text-size-adjust|100vh|dvh|svh|safe-area|viewport-fit|themeColor|theme-color" src -g '*.css' -g '*.tsx' -g '*.ts'
  rg -n "<input|<textarea|<select" src -g '*.tsx' -A4 | rg "text-(xs|sm)"   # campos por debajo de 16 px
  ```
  En Tailwind v4, `hover:` ya va dentro de `@media (hover: hover)`: no es un fallo. Lo que solo se ve en un móvil real (retraso al tocar, teclado, rebote) se nombra como pendiente de probar, no como correcto.
- Apple's web details (`fuentes/apple/guia.md` § 42): `<title>` with the content first and the site name after; a per-page `og:image`; no colored stripe at the very top that breaks the `theme-color` blend; check for a `theme-color` injected by favicon tools or the CMS; in landscape keep layouts centred so they don't jump with the notch side.
- Installed web apps on Apple devices (`fuentes/apple/guia.md` § 29): `display: "standalone"` is what makes iOS open it as an app and is required for Web Push and badges; links outside `scope` leave the app. Keep auth in cookies (cookies are copied when the app is added, localStorage isn't), add a one-time code next to email magic links (they open in the browser, not the installed app), and ask for notifications only after a user gesture.

## fix-layout-shift

- si el proyecto ya tiene Playwright por la skill `capturas` (`.shots/`), reutilizar ese navegador y su arranque del servidor en vez de instalar otro. No ejecutar `npm run build`: medir sobre el servidor de desarrollo y avisar de que en producción los tamaños pueden cambiar.
