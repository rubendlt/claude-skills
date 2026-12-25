# Construir una pieza (tooltip, modal, menú, tabla…)

Sin informe. Cierra en tres líneas: qué se decidió, por qué y qué se descartó.

1. **¿Es la pieza correcta y hace falta?** Una etiqueta visible suele ganar a un tooltip, y deshacer a confirmar. Si otra cosa lo resuelve mejor, dilo antes de construir.
2. **Ficha** en `~/.claude/skills/investigar-ui/fichas/<pieza>.md`: si existe, salta al 4.
3. **Sin ficha:** `nng`, `normas`, la skill de Emil que toque (`~/.claude/skills/global/emil.md`) y 2-3 referentes que la resuelvan bien. Escribe la ficha (formato en `fichas/README.md`).
4. **Edge cases** (pulsar fuera, salir a medias, recargar, borrar…) con la skill `comportamiento`: antes de construir, lo que cambie la estructura; el resto, al enseñarla.
5. **Construir** con componentes y tokens del proyecto y los estados que apliquen: hover, foco, teclado, táctil, carga, error, vacío, texto largo.
6. **Verla** en escritorio y móvil con `capturas`.
