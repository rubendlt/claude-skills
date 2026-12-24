# componentes

Decide la forma y conducta de botones, tarjetas, menús y modales. En interacción mandan las guías de Emil; en medidas y formularios, las normas.

- **Botones:** `scale(0.97)` al pulsar; nombra verbo y objeto en la etiqueta. [emil/emil-design-eng:component-building-principles, apple:32]
- **Popovers y menús crecen desde su disparador**, desde `scale(0.9)` o más, con opacidad; los modales, desde el centro. [emil/emil-design-eng:component-building-principles]
- **No todo es tarjeta:** para elegir con los ojos, tarjetas; para comparar cifras o leer nombres, filas. [sajid:5]
- **Tarjeta entera clicable sin anidar botones** (`::after` con `inset: 0`; botones internos encima). [sajid:5]
- **Radio interior = exterior − padding**, con suelo si sale negativo; no anides tarjetas. [sajid:5, ux-craft/slop:3]
- **No esconder lo importante en pestañas o carruseles**: casi nadie las pulsa. Si avanzan solos, que paren con el ratón encima. [ycreview:4]
- **Alertas solo para lo que hay que saber ya**; lo destructivo se confirma lejos del botón, y mejor deshacer. [apple:33, ux-craft/movil:5]
- **Un panel cada vez**; modal para tareas cortas y con salida clara. [ux-craft/movil:5]
- **La X solo si no se ha escrito nada**; con datos, «Cancelar» y un verbo. [ux-craft/claridad:6]
- **Iconos con etiqueta visible**, salvo glifos estándar; el tooltip no cuenta. [ux-craft/claridad:6]
- **Chips no son botones:** más finos y sin color de CTA. [kolejain:13]
- **Antes un `select` nativo estilable que un desplegable de divs:** conserva la accesibilidad. [ux-craft/web:5]

**Abre además:** tarjetas de precio, rejilla o métricas → [sajid:5]; submenús, tooltips, toasts y hover según tamaño → [ux-craft/web:1]; pestañas, tab bar y modales tipo iOS → [apple:18]; formularios y botón de envío → [ux-craft/web:5] y tema `formularios`; web usada con ratón y táctil → [apple:26]; control propio accesible → [apple:27]; recetas con `clip-path` → [emil/emil-design-eng:clip-path-for].
