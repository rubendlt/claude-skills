# movimiento

Decide si algo se mueve y cómo. Manda el proyecto si limita el movimiento; después, las guías de Emil.

- **Decide por frecuencia:** teclado o más de 100 veces al día, nada; decenas, quítalo o redúcelo; ocasional, estándar. [emil/review-animations/STANDARDS:should-it-animate]
- **Cada animación con un propósito** (origen, estado, explicación, respuesta, evitar saltos). [emil/emil-design-eng:the-animation-decision]
- **Entradas y salidas con `ease-out`** (`cubic-bezier(0.23, 1, 0.32, 1)`), desplazamientos con `ease-in-out`, sin `ease-in`. [emil/review-animations/STANDARDS:easing]
- **Duraciones:** pulsar 100-160 ms, tooltip 125-200, desplegable 150-250, modal y drawer 200-500, toast ~400; el resto, bajo 300. [emil/review-animations/STANDARDS:duration]
- **Anima por defecto `transform` y `opacity`**, sin `transition: all`. [emil/animation-performance:hard-rules]
- **Nada desde `scale(0)`** (parte de 0,9-0,97); los popovers, desde su disparador. [emil/review-animations/STANDARDS:physicality]
- **Transiciones, no keyframes**, en lo que se repite rápido. [emil/review-animations/STANDARDS:interruptibility]
- **Movimiento reducido:** quita desplazamientos y conserva fundidos y color. [emil/review-animations/STANDARDS:accessibility]
- **En marketing, sin fade-in en cada bloque ni scroll secuestrado**; anima lo que refuerza el mensaje, no varias cosas a la vez. [ycreview:7, ux-craft/slop:6]
- **Escalonado de 30-80 ms**, sin bloquear. [emil/review-animations/STANDARDS:stagger]

**Abre además:** revisar código → [emil/emil-design-eng:review-checklist]; muelles → [emil/emil-design-eng:spring-animations]; `clip-path`, pestañas o mantener pulsado → [emil/emil-design-eng:clip-path-for]; va a tirones → [emil/animation-performance:the-symptom-table] y tema `velocidad`; gestos → tema `gestos`; React Native → [ux-craft/movil:2]; materiales translúcidos → [emil/apple-design:12].
