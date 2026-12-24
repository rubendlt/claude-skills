# gestos

Decide cómo se siente arrastrar, deslizar y soltar. Mandan las guías de Emil: el movimiento sale de la posición actual, hereda la velocidad y se puede agarrar e invertir.

- **Para un sheet o drawer usa una librería** (Base UI Drawer, o la que ya tenga el proyecto). [emil/gestures:first-decision-build]
- **Con el dedo abajo, 1:1:** sin curva ni muelle, respetando el punto de agarre y con `setPointerCapture`. [emil/gestures:the-two-phases, emil/apple-design:2]
- **Todo interrumpible:** muelles (transiciones si es solo CSS), nunca `@keyframes`, y sin bloquear la entrada. [emil/gestures:interruptibility-is-non, emil/apple-design:3]
- **Al soltar, muelle con la velocidad del gesto.** [emil/apple-design:5]
- **Descarta por distancia (~40-50 %) o por velocidad** (un gesto rápido y corto basta). [emil/gestures:the-two-phases, emil/emil-design-eng:gesture-and-drag]
- **Elige el destino proyectando la inercia**, no por el punto donde se soltó. [emil/apple-design:6]
- **Rebote solo si el gesto traía impulso** (0,1-0,3); al cerrar con un botón, cero. [emil/gestures:the-two-phases, emil/apple-design:4]
- **En los límites, resistencia progresiva**, no un tope seco. [emil/apple-design:9]
- **Umbral de ~10 px** antes de fijar la dirección; pon `touch-action` (`pan-x` si se arrastra en vertical). [emil/apple-design:10, emil/gestures:touch-checklist]
- **Lo destructivo se ejecuta al soltar**, para poder arrepentirse. [equipos:11]
- **Ningún gesto como única vía**: deja un toque o clic equivalente. [ux-craft/reglas]
- **Sale por donde entró.** [emil/gestures:spatial-consistency]
- **Pruébalo en un móvil real.** [emil/gestures:touch-checklist]

**Abre además:** código de arrastre en Motion → [emil/gestures:motion-drag-props]; sheet solo con CSS → [emil/gestures:sheets-without-springs]; React Native → [ux-craft/movil:1] y tema `movimiento`; hápticos → [ux-craft/movil:3]; mantener pulsado → [emil/gestures:hold-gestures-are]; movimiento reducido → [emil/gestures:reduced-motion].
