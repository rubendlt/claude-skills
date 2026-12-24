---
name: nng
description: >-
  Índice local de los ~1.750 artículos de Nielsen Norman Group y fichas de los leídos. USAR cuando haga falta evidencia
  de usabilidad para decidir UX, copy o conversión, para comprobar una afirmación o cifra, o al mencionar NN/g o
  Nielsen. Sustituye a buscarlo en internet. No: ajustes menores, dudas técnicas.
argument-hint: "[tema o pregunta]"
---

# NN/g (índice local)

Catálogo, no textos. Busca aquí: la web mezcla informes de pago, el blog de Nielsen, versiones viejas y copias. Rutas desde `~/.claude/skills/nng/`.

Compensa si lo medido cambiaría la respuesta: elegir patrón, ver si algo se entiende, respaldar una regla. Si choca con algo decidido, dilo: es un argumento para cambiarlo.

1. **Fichas:** `rg -il "<término en inglés>" fichas/`. Si una responde, cítala y basta.
2. **Índice**, con 2-3 sinónimos en inglés y siempre con `rg` (`index.tsv` es enorme):
   ```sh
   rg -iI "contact|get in touch" index.tsv descripciones.tsv | cut -f1-4 | head -40
   rg -A40 'id="navigation"' temas.md      # por tema; la lista, con rg "^## " temas.md
   ```
3. **Leer:** `python3 scripts/leer.py <slug>`, entero (los datos suelen ir al final). Suele bastar uno.
4. **Guardar ficha** de lo usado en `fichas/<slug>.md`, con `plantilla-ficha.md`.
5. **Citar:** `NN/g, «Título» (año) → hallazgo`, aparte de tu criterio. Solo cifras leídas en esta sesión o en una ficha. Si no hay nada, dilo.

## Trampas

- No hay tema «Forms» ni «Errors»: están en *Application Design* e *Interaction Design*. Palabras cortas, con `rg -iw "forms?"`, o saldrá *information*.
- `[APRIL FOOLS]` son bromas.
- `descripciones.tsv` puede faltar (no se publica): prueba más sinónimos.
- **Fecha:** `actualizado` puede ser un retoque. Estudio anterior a 2015 sobre móvil, iconos o patrones: busca uno más nuevo.
- **Peso:** estudio con método y n > cualitativo > guía. Las 10 heurísticas son principios, no datos.
- **Público:** muchos son de EE. UU. y generales. Para uno concreto, `senior|older adults`, `b2b` o `low literacy`.
- Cifras que solo salen en informes de pago (`/reports/`): no se citan.
- Índice con más de dos meses (`VERSION`): `python3 scripts/update.py`.
