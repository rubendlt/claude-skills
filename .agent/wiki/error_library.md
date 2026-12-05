# Error library (repo de skills)

## ERR-001 · nng: índice sin temas

- **Síntoma:** `update.py` terminó con «1750 artículos, 0 temas»; `temas.md` vacío.
- **Causa:** buscaba los enlaces `/topic/` antes de `.article-body`, pero NN/g los pinta en la barra lateral «Related Topics», después del cuerpo.
- **Fix:** extraer `a.ga-article-related-topic` de toda la página, más `#gaDataAllTopics` como etiquetas; aviso si ningún artículo trae temas.
- **Regla:** al raspar una web, comprobar el campo sobre la página real (posición en el HTML) y que el script falle en voz alta si un campo sale vacío en todo el lote.

## ERR-002 · rules/testing.md se cargaba en todas las sesiones

- **Síntoma:** `rules/testing.md` aparecía en el contexto incluso en `~` sin archivos de test; las demás reglas con `paths:` no.
- **Causa:** el frontmatter usaba `globs:` (formato de Cursor); Claude Code solo entiende `paths:` y, sin él, carga la regla siempre.
- **Fix:** cambiar a `paths:` en lista YAML.
- **Regla:** las reglas de `~/.claude/rules/` van con `paths:`; tras crear una, comprobar en una sesión fuera del proyecto que no se carga.
