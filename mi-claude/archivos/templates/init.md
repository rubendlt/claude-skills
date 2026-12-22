# Plantillas para un proyecto web nuevo

Se copia solo lo que haga falta.

- `../AGENT_TEMPLATE.md` → `CLAUDE.md` del proyecto.
- `PRODUCT.md`: para quién es y qué debe transmitir. `DESIGN.md`: color, letra y espaciado.
- `e2e/` y su `playwright.config.ts`: `smoke.spec.ts` comprueba que la página carga sin errores; `visual.spec.ts` compara capturas con una referencia.
- `github/workflows/e2e.yml`: pasa los tests en cada PR.
- `scripts/optimize-assets.sh`: optimiza imágenes. `scripts/perf-check.md`: cómo medir el peso y la velocidad.
