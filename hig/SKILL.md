---
name: hig
description: "Consulta de datos: copia local de las Human Interface Guidelines de Apple, en markdown buscable. USAR para mínimos de accesibilidad y ergonomía (zona táctil, Dynamic Type), nombres y capacidades de los componentes del sistema y convenciones de iOS, iPadOS, macOS, tvOS, visionOS y watchOS. No: dirección visual."
disable-model-invocation: true
user-invocable: true
context: fork
agent: Explore
---

# Human Interface Guidelines (copia local)

Guía oficial de Apple. El texto no viene en el repositorio: se descarga de su web (`INSTALAR.md`). Fecha de la copia en `VERSION`.

**Si no existe `hig-index.md`,** ejecuta `python3 ~/.claude/skills/hig/scripts/update.py` (unos segundos) y sigue. Si falla, dilo; no respondas de memoria.

## Cómo usarla

1. Busca la página en `hig-index.md` (todas, con su resumen) o con `rg -l "<término en inglés>" ~/.claude/skills/hig/`. Cada una es `<nombre>.md`: `buttons.md`, `sheets.md`, `typography.md`…
2. Lee **solo la sección** que responde. `rg -n "^#" <archivo>` enseña las secciones; «Platform considerations» separa lo propio de cada sistema.
3. Devuelve la regla o la medida concreta citando archivo y sección, con la URL `source` si hace falta.
4. **Datos y comportamiento, no estética.** Dice qué da el sistema y qué exige, no cómo debe verse tu pantalla.
5. Si choca con `m3` o `govuk`, se decide con los criterios de la skill `normas`.
6. Las imágenes van como `[imagen: descripción]`; la imagen está en la página web.
