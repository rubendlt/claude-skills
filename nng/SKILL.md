---
name: nng
description: >-
  Índice local de los ~1.750 artículos de Nielsen Norman Group y fichas de los ya leídos. USAR cuando haga falta
  evidencia de usabilidad para una decisión de UX, copy o conversión, para comprobar una afirmación o una cifra, o si se
  menciona NN/g o Nielsen. Sustituye a buscarlo en internet. No: ajustes menores, dudas técnicas.
argument-hint: "[tema o pregunta]"
---

# NN/g (índice local)

Está su catálogo, no sus textos. Se busca aquí y no en la web, donde salen mezclados informes de pago, el blog personal de Nielsen, versiones viejas y copias. Las rutas son de `~/.claude/skills/nng/`.

Compensa si la respuesta cambiaría con lo que han medido: elegir entre dos patrones, valorar si algo se entiende, respaldar una regla. Si lo que encuentras choca con algo ya decidido, es un argumento para cambiarlo: dilo.

1. **Fichas:** `rg -il "<término en inglés>" fichas/`. Si una responde, cítala y ya está.
2. **Índice**, con 2-3 sinónimos en inglés. `index.tsv` es enorme, así que se busca con `rg`:
   ```sh
   rg -iI "contact|get in touch" index.tsv descripciones.tsv | cut -f1-4 | head -40
   rg -A40 'id="navigation"' temas.md      # por tema; la lista, con rg "^## " temas.md
   ```
3. **Leer el artículo:** `python3 scripts/leer.py <slug>`, entero, porque los datos suelen ir al final. Con uno basta para una pregunta normal.
4. **Guardar la ficha** de lo que hayas usado en `fichas/<slug>.md`, con `plantilla-ficha.md`.
5. **Citar:** `NN/g, «Título» (año) → hallazgo`, separado de tu criterio. Solo cifras leídas en esta sesión o en una ficha. Si no hay nada sobre el tema, se dice.

## Trampas

- No hay tema «Forms» ni «Errors»: están en *Application Design* e *Interaction Design*. Con palabras cortas, `rg -iw "forms?"`, o saldrá *information*.
- `[APRIL FOOLS]` son bromas.
- `descripciones.tsv` puede faltar (no se publica): prueba más sinónimos.
- **Fecha:** `actualizado` puede ser solo un retoque. Si el estudio es anterior a 2015 y va de móvil, iconos o patrones, busca uno más nuevo.
- **Peso:** estudio con método y n > cualitativo > guía. Las 10 heurísticas son principios, no datos.
- **Público:** muchos estudios son de EE. UU. y generales. Para uno concreto, busca `senior|older adults`, `b2b` o `low literacy`.
- Las cifras que solo salen en un informe de pago (`/reports/`) no se citan.
- Si el índice tiene más de dos meses (`VERSION`), `python3 scripts/update.py`.
