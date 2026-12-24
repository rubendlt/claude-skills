# micro

Decide cómo responde cada control. En movimiento e interacción mandan las guías de Emil; si el proyecto limita el movimiento, manda el proyecto.

- **Da respuesta al tocar y ejecuta la acción al soltar**; arrastrar fuera la cancela. [ux-craft/movil:1, emil/apple-design:1]
- **Todo lo pulsable se hunde**: `scale(0.97)` en `:active`, 100-160 ms. [emil/emil-design-eng:component-building-principles, emil/emil-design-eng:the-animation-decision]
- **Sin animación en lo que se lanza con teclado o se usa más de 100 veces al día**; a decenas, quítala o redúcela. [emil/emil-design-eng:the-animation-decision]
- **Cada control con sus estados** (hover, pulsado, desactivado, foco, error, carga, éxito). [kolejain:10, emil-anexos:emil-design-eng]
- **Botón que envía:** mismo ancho, spinner dentro y sin más clics; si falla, conserva lo escrito. [sajid:12]
- **Optimista solo en lo que casi nunca falla**; en pagos, plazas o borrados, estado pendiente. [sajid:12, ux-craft/reglas]
- **Mejor deshacer que confirmar**; modal para lo irreversible. [kolejain:10, ux-craft/reglas]
- **Confirma donde ocurre el cambio**; toast solo para lo que no se ve. [ux-craft/reglas]
- **Hover solo con ratón** (`(hover: hover) and (pointer: fine)`), sin esconder en él nada esencial. [ux-craft/web:1]
- **Amplía la zona de clic sin agrandar el control**: 44 px en táctil, 24 px como mínimo WCAG. [ux-craft/web:1, ux-craft/movil:1]
- **Tooltips:** retardo en el primero; los vecinos, al instante y sin animación. [emil/emil-design-eng:component-building-principles]
- **Celebra solo lo raro y valioso**; en lo diario manda la velocidad. [emil-anexos:emil-design-eng, apps-moviles:6]

**Abre además:** revisar código de UI → [emil/emil-design-eng:review-checklist]; menús, submenús y selectores → [ux-craft/web:1, equipos:2]; estados de datos → [sajid:12] y tema `estados`; atajos → [ux-craft/web:2]; hápticos y sonido → [ux-craft/movil:3, apple:32]; validar campos → tema `formularios`.
