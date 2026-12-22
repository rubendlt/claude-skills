---
paths:
  - "**/*.tsx"
  - "**/*.jsx"
  - "src/components/**"
  - "src/app/**"
---

# Accesibilidad

Objetivo: WCAG 2.2 AA en todo lo que tenga interfaz, porque a los clientes de agencia les pueden reclamar legalmente. Las medidas exactas (contraste, zona táctil, foco) se consultan en la skill `normas`.

Lo que más se escapa:

- Errores de formulario enlazados al campo con `aria-describedby`, y etiqueta visible además del placeholder.
- Foco visible: si se quita el `outline`, se pone otra señal (`focus-visible`).
- Modales con el foco dentro, Escape para cerrar y vuelta al botón que los abrió.
- Un estado que solo se distingue por el color necesita además texto o icono.
- `prefers-reduced-motion` también en animaciones por JavaScript (GSAP, Motion), que no lo respetan solas.
- Enlace para saltar al contenido si la navegación se repite en cada página.

Antes de entregar a un cliente: Lighthouse de accesibilidad en 90 o más, y `npx @axe-core/cli <url>` si se pide a fondo.
