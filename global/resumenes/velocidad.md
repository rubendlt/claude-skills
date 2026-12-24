# velocidad

Decide qué se percibe como rápido: respuesta, carga, saltos y fotogramas.

- **Límites:** 0,1 s se siente instantáneo, 1 s no rompe el hilo, desde 10 s pide barra de progreso. [ux-craft/reglas]
- **Carga:** nada si baja de ~1 s; esqueleto para pantalla completa, spinner para un bloque. [ux-craft/movil:7]
- **Sin parpadeos:** retrasa el indicador unos 150-300 ms y, si sale, mantenlo al menos 300-500. [ux-craft/reglas]
- **El esqueleto copia el contenido final**; no acorta la espera percibida. [ux-craft/reglas]
- **Optimista con marcha atrás** en lo que casi nunca falla; en pagos o plazas, pendiente. [ux-craft/movil:7]
- **Adelanta trabajo:** precarga lo probable y sube datos mientras se rellena. [ux-craft/movil:7, ux-craft/web:4]
- **Reserva el hueco** de imágenes y datos; no tapes un salto ocultando o retrasando contenido. [emil/fix-layout-shift:hard-rules]
- **Mide saltos con red lenta, sin caché, a 390 y 1440 px**, también tras interactuar. [emil/fix-layout-shift:hard-rules, emil/fix-layout-shift:workflow]
- **Anima `transform` y `opacity`** y no des por fluido lo visto en un equipo rápido. [emil/animation-performance:hard-rules]
- **Si la página está ocupada, anima con CSS o WAAPI**; `layout` de Motion va en el hilo principal. [emil/animation-performance:where-it-runs]
- **No animes con estado de React ni con variables CSS heredadas** por fotograma. [emil/animation-performance:react-don-t, emil/animation-performance:two-traps-that]
- **`will-change` al final**, tras ver el salto o medirlo. [emil/animation-performance:will-change]

**Abre además:** animación a tirones → [emil/animation-performance:the-symptom-table, emil/animation-performance:workflow]; cazar saltos de layout → [emil/fix-layout-shift:workflow]; listas largas y botón en carga → [ux-craft/web:4]; app que no enseña «cargando» → [equipos:3]; estados de carga y error → tema `estados`.
