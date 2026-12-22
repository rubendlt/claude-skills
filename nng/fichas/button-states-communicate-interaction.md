---
titulo: "Button States: Communicate Interaction"
url: https://www.nngroup.com/articles/button-states-communicate-interaction/
publicado: 2025-04-25
actualizado: 2026-03-18
temas: Interaction Design, buttons
leido: 2026-11-28
---

**Método:** guía, sin estudio propio.

**Hallazgos**
- Cinco estados base: habilitado, desactivado, hover, foco y pulsado; más carga y elegido.
- Hover: proponen un retardo de ~150–200 ms para que no cambie al cruzar la pantalla con el ratón.
- Foco: que aparezca en ~100–150 ms tras la tecla; mejor contorno que solo color.
- Pulsado: en 100–150 ms, cambio de color leve o animación muy corta; si tarda, la gente pulsa varias veces.
- Carga: el botón conserva su aspecto y añade un indicador junto al texto; a menudo pasa a un visto al terminar.
- Desactivado: con `aria-disabled="true"` sigue siendo enfocable y el lector lo anuncia.

**Para aplicar**
- Todo lo pulsable responde al pulsar en menos de 150 ms; el estado de carga no cambia el botón, le añade el indicador.

**Cuidado:** el retardo en hover es opinión de la autora, no un dato medido; choca con la regla «hover al momento» de Linear/Apple.
