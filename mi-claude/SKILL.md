---
name: mi-claude
description: >-
  Lleva la configuración de Claude Code de un equipo a otro a través de este repositorio. USAR con «actualiza mi
  Claude», «trae mi configuración», «guarda mi Claude» o «sube mi configuración». No: cambiar un ajuste suelto.
argument-hint: "[actualiza | guarda]"
---

# Mi Claude en varios equipos

El repositorio es el original; cada equipo tiene una copia en `~/.claude`. El script compara tres versiones (la última sincronizada, la de aquí y la del repositorio), así que no pisa un cambio local sin guardar: avisa.

```sh
S=~/.claude/skills/mi-claude/sincronizar.py
python3 $S estado      # qué ha cambiado aquí, sin tocar nada
python3 $S actualiza   # baja el repositorio y lo aplica en este equipo
python3 $S guarda      # pasa los cambios de este equipo al repositorio, sin commit
```

## «Actualiza mi Claude»

1. `actualiza`. La primera vez en un equipo, con `--primera-vez`; la instalación desde cero está en el `README.md` del repositorio, «Tu configuración en varios equipos».
2. Si dice que algo cambió en los dos lados, enseña las dos versiones y que elija el usuario.
3. La primera vez, mira `~/.claude/CLAUDE.md`: debajo de la línea importada queda lo que ya había. Lo que repita o contradiga lo importado se propone quitar; lo propio de ese equipo se queda.
4. Di en pocas líneas qué ha cambiado, y que hay que abrir una sesión nueva para que se note.

## «Guarda mi Claude»

1. `guarda` y lee el diff entero. **El repositorio es público:** no entran claves, datos personales, ni nombres de clientes, proyectos o herramientas internas del trabajo. Si aparece algo así, se queda en el `~/.claude/CLAUDE.md` de ese equipo y se dice.
2. Commit convencional, solo con los archivos que tocan, y push. Que pida guardar es el permiso para subirlo.
3. Si el push falla por permisos (en el trabajo puede ser otra cuenta de GitHub), no dejes el commit: impediría traer lo siguiente. Enseña el diff para que el usuario lo lleve al equipo que sí puede subirlo, y deja los cambios en `~/.claude`.

## Dónde va cada cosa

| Qué | Dónde |
|---|---|
| Instrucciones para todos los equipos | `mi-claude/CLAUDE.md` (cada `~/.claude/CLAUDE.md` lo importa) |
| Lo propio de un equipo: cliente, permisos, herramientas | El `~/.claude/CLAUDE.md` de ese equipo, bajo la línea importada |
| Plantilla, hooks, reglas, agentes, barra de estado | `mi-claude/archivos/`, con las mismas rutas que en `~/.claude` |
| Ajustes comunes | `mi-claude/settings.json` |

Lo que un equipo ya tenía antes de sincronizarse (un permiso, un hook) se queda en él; solo viaja lo que cambie después.

No viajan la memoria, las sesiones ni los ajustes que dependen de la cuenta o de la confianza en el equipo: modelo y esfuerzo, modo de permisos, `autoMode`, conectores. La lista está en `SOLO_LOCAL`, en el script.
