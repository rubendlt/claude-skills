# Performance scripts — adaptar al stack del proyecto

## Next.js
```json
"analyze": "ANALYZE=true next build",
"perf:lh": "npx lighthouse http://localhost:PORT --output=html --output-path=./e2e/lighthouse-report.html --chrome-flags='--headless' --only-categories=performance,accessibility,best-practices,seo",
"assets:check": "bash scripts/optimize-assets.sh 2>&1 | grep -E '(⚠|✓|──)'",
"assets:optimize": "bash scripts/optimize-assets.sh"
```
Dependencia: `@next/bundle-analyzer`

## Vite / SvelteKit / Astro
```json
"analyze": "vite build --mode analyze",
"perf:lh": "npx lighthouse http://localhost:PORT --output=html --output-path=./e2e/lighthouse-report.html --chrome-flags='--headless'",
"assets:check": "bash scripts/optimize-assets.sh 2>&1 | grep -E '(⚠|✓|──)'",
"assets:optimize": "bash scripts/optimize-assets.sh"
```
Dependencia: `rollup-plugin-visualizer` o `vite-bundle-visualizer`

## Remix / Nuxt
Usar Lighthouse directamente. Bundle analyzer según el bundler subyacente.

## Targets mínimos (todos los proyectos)
- Performance: ≥85
- Accessibility: ≥90
- Best Practices: ≥90
- SEO: ≥90
