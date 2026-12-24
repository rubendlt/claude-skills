# estados

Decide qué se ve cuando no está el caso ideal: carga, vacío, error y datos extremos.

- **Diseña cinco versiones de cada pantalla con datos:** cargando, vacía, error, desbordada y cargada. [sajid:12]
- **Distingue tres vacíos:** primer día (qué irá aquí y un botón), búsqueda sin resultados (repite lo buscado) y «todo hecho». Un vacío lleva una sola acción principal y dice qué es o por qué no hay nada. [sajid:12, paneles:7]
- **`[]` solo si el servidor dijo cero;** ni la carga ni el error son una lista vacía. [sajid:12]
- **Cambia solo la caja de los datos** y, al refrescar, deja las filas viejas atenuadas. [sajid:12]
- **Por debajo de 1 s no muestres nada;** más de 10 s, barra con progreso y en segundo plano. [paneles:7]
- **Evita el parpadeo:** el indicador espera 150-500 ms antes de salir y, si sale, dura al menos 200-500 ms (las fuentes dan cifras distintas). [ux-craft/reglas, sajid:12]
- **Esqueleto solo si la carga se nota** y calca el contenido final. [ux-craft/reglas]
- **Di qué falló, cómo arreglarlo y ofrece «Reintentar»;** rompe solo la caja afectada. [sajid:12]
- **Optimista solo si casi nunca falla,** con marcha atrás; en pagos, plazas o borrados, estado pendiente. [sajid:12, ux-craft/reglas]
- **Toast solo para lo que no se ve;** un problema que sigue deja una marca fija. [ux-craft/reglas, sajid:12]
- **Reserva el hueco** de imágenes y contenido asíncrono. [ux-craft/web:4]
- **Prueba nombres largos, 0, 1 y muchos;** el nombre visible no debe tapar el identificador (permite suplantar). [emil-anexos:break-ui, sajid:12]
- **En el botón que envía,** mismo ancho, spinner dentro y sin doble envío. [sajid:12, ux-craft/web:4]

**Abre además:** datos de prueba → [emil/break-ui/CATALOG:people-and-names, emil/break-ui/CATALOG:numbers-and-money]; saltos de layout → [emil/fix-layout-shift:hard-rules]; botones y microfeedback → [emil-anexos:emil-design-eng].
