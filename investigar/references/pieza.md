# Construir una pieza (tooltip, modal, menú, tabla…)

Sin informe. Se cierra en tres líneas: qué se decidió, por qué y qué se descartó.

1. **¿Es la pieza correcta y hace falta aquí?** Una etiqueta visible suele ganar a un tooltip, y deshacer a confirmar. Si otra cosa lo resuelve mejor, dilo antes de construir.
2. **Ficha** en `~/.claude/skills/investigar/fichas/<pieza>.md`. Si existe, basta con ella.
3. **Sin ficha:** `nng`, `normas`, la skill de Emil que toque (`~/.claude/skills/global/emil.md`) y 2-3 referentes que la resuelvan bien. Con eso se escribe la ficha (formato en `fichas/README.md`).
4. **Construir** con los componentes y tokens del proyecto, con los estados que apliquen: hover, foco, teclado, táctil, carga, error, vacío y texto largo.
5. **Verla** en escritorio y móvil con `capturas`.
