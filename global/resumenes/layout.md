# layout

Decide cómo se reparte el espacio: jerarquía, rejilla, espaciado y ritmo. En aplicaciones manda el ancho completo; en lo que se lee o rellena, un límite en su bloque.

- **Espacia por relación**: al menos el doble entre grupos que dentro. [diseno-web:5]
- **Usa una escala de 4/8 y el mismo valor para el mismo papel**; 16 aquí y 22 allí se ve descuidado. [sajid:4, uxpeak:7]
- **El espacio interior no supera al exterior**: icono-texto ≤ padding del botón (salvo separar acciones opuestas). [sajid:4]
- **En paneles, sin `max-w-7xl` global**: el ancho sobrante da más columnas o paneles. Párrafos ~65ch; formularios 640-720 px. [ux-craft/web:3]
- **Una idea protagonista por sección**. [diseno-web:2, diseno-web/layouts:para-que-sirve]
- **Varía el layout con motivo** según lo que el usuario piensa ahí; no repitas imagen-texto. [diseno-web:2]
- **Rejilla de 12/8/4 columnas**; en móvil se reordena (1 columna casi siempre), no se encoge. [diseno-web/layouts:la-rejilla]
- **El 57 % de la mirada queda sobre el pliegue**: pon arriba lo que hace bajar, sin hero al 100 % de alto. [conversion/7-diseno, diseno-web:2]
- **Antes que contenedores y líneas, aire**. [kolejain:3, diseno-web:5]
- **Densidad según lo que el usuario decide**: menos elementos no es más simple. [sajid:6]
- **Prueba textos largos, cortos y listas vacías**. [equipos:12, diseno-web/layouts:cuatro-columnas]
- **Un radio por tipo de componente**; en esquinas anidadas, interior = exterior − distancia. [ux-craft/reglas, kolejain:3]

**Abre además:** elegir composición de una sección → [diseno-web/layouts:dos-columnas, diseno-web/layouts:tres-columnas]; pie, navegación o muchos enlaces → [diseno-web/layouts:cinco-o-mas]; CSS responsive sin media queries → [sajid:10]; app de escritorio o iPad con barra lateral → [apple:43]; barra lateral, detalle y estado en la URL → [ux-craft/web:3]; errores vistos en webs reales → [diseno-web/layouts:errores-que-senala].
