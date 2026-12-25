# movil

Decide cómo se toca y se ve en el teléfono, en app o web. Manda el móvil real: la emulación no reproduce estos fallos. [emil/mobile-native:operating-posture]

- **Respuesta al tocar, acción al soltar;** arrastrar fuera cancela. [ux-craft/movil:1]
- **Zona táctil de 44 pt (Apple) o 48 dp**, con espacio entre controles. [ux-craft/movil:1]
- **Campos de 16 px o más:** si no, iOS hace zoom. No bloquees el zoom. [emil/mobile-native:the-fixes, emil/mobile-native:hard-rules]
- **`100dvh` en apps y `100svh` en heroes**, no `100vh`. [emil/mobile-native:the-fixes]
- **`viewport-fit=cover` y `env(safe-area-inset-*)`** en barras, sheets y toasts. [emil/mobile-native:the-fixes]
- **`:hover` solo en `@media (hover: hover) and (pointer: fine)`**, y `:active` propio. [emil/mobile-native:the-fixes]
- **Acciones críticas abajo**, grandes y fáciles de alcanzar. [apps-moviles:5]
- **Reordena, no encojas:** titular y CTA antes que la imagen; lo importante, fuera de carruseles. [crawford:8]
- **Texto al 200 % sin romperse:** lo que va en fila pasa a columna. [ux-craft/movil:9]
- **Un panel cada vez**, sin contenido largo dentro. [ux-craft/movil:5]
- **Gestos con muelle interrumpible**, sin rebote salvo impulso. [ux-craft/movil:2]
- **Di qué queda por probar en el teléfono.** [emil/mobile-native:hard-rules, emil-anexos:mobile-native]
- **Carga:** nada bajo ~1 s; skeleton en pantalla completa, spinner en un bloque, barra desde 10 s. [ux-craft/movil:7]
- **En apps con scroll propio, `overscroll-behavior`:** `none` en la raíz, `contain` dentro. [emil/mobile-native:the-fixes]

**Abre además:** web que parece web → [emil/mobile-native:the-symptom-table]; web móvil nueva → [emil/mobile-native:baseline]; PWA instalada → [apple:29]; hápticos → [ux-craft/movil:3]; carga y optimismo → [ux-craft/movil:7]; lector de pantalla → [ux-craft/movil:9]; repaso final → [ux-craft/movil:10].
