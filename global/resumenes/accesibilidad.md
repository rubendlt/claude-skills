# accesibilidad

La referencia legal es WCAG 2.2 AA. Diseña para limitaciones permanentes, temporales o de la situación.

- **Contraste 4.5:1 en texto y 3:1** en iconos, bordes de controles y foco. [ux-craft/reglas]
- **No uses solo el color:** añade forma o texto a estados y avisos (check o cruz, no dos puntos de color). [apple:39]
- **Da alternativa de un toque o clic a cada gesto o arrastre.** Permite pegar en contraseñas y códigos. [ux-craft/reglas]
- **Usa HTML nativo antes que ARIA;** `aria-label` sustituye al texto visible. [ux-craft/web:8]
- **Foco visible con `outline`, no `box-shadow`** (desaparece en alto contraste), y sin taparlo con cabeceras fijas. En modales, atrapa el foco, cierra con Escape y devuélvelo al origen. [ux-craft/web:8]
- **Aguanta texto al 200 %:** `rem` en web; en móvil, sin cortar y filas que pasan a columna. [ux-craft/web:8, ux-craft/movil:9]
- **Con movimiento reducido,** sin paralaje ni autoplay y deslizamientos como fundidos. [apple:39]
- **En controles a medida da nombre, valor, acciones y respuesta.** [apple:27]
- **Pide un solo campo de nombre completo;** acepta guiones, acentos y cualquier largo. [apple:47]
- **No hagas una «versión accesible» aparte:** las mismas tareas por caminos distintos. [equipos:9, ux-craft/reglas]
- **Pon «Saltar al contenido»** como primer elemento enfocable, tras el banner de cookies. [ux-craft/web:8]
- **Prueba activando cada ajuste del sistema,** de uno en uno. [apple:39]
- **Haz que la etiqueta diga la función en contexto** («Quitar favorito») y revisa el orden de lectura. [apple:47]

**Abre además:** app Expo o nativa, VoiceOver y anuncios → [ux-craft/movil:9]; atajos y paleta de comandos → [ux-craft/web:2]; arrastrar, árboles y enlace de salto → [ux-craft/web:8]; público de varios países → [apple:38]; animación grande o espacial → [apple:50].
