---
name: mi-claude
description: >-
  Lleva la configuración de Claude Code de un equipo a otro con este repositorio. USAR con «actualiza mi Claude»,
  «trae mi configuración», «guarda mi Claude» o «sube mi configuración». No: cambiar un ajuste suelto.
argument-hint: "[actualiza | guarda]"
---

# Mi Claude en varios equipos

El repositorio es el original; cada equipo tiene una copia en `~/.claude`. El script compara la última sincronizada, la de aquí y la del repositorio: no pisa cambios locales sin guardar, avisa.

```sh
S=~/.claude/skills/mi-claude/sincronizar.py
python3 $S estado      # qué ha cambiado aquí, sin tocar nada
python3 $S actualiza   # baja el repositorio y lo aplica en este equipo
python3 $S guarda      # pasa los cambios de este equipo al repositorio, sin commit
```

## «Actualiza mi Claude»

1. `actualiza`; la primera vez en un equipo, con `--primera-vez` (instalar desde cero: `README.md` del repositorio, «Tu configuración en varios equipos»).
2. Si algo cambió en los dos lados, enseña las dos versiones y que elija el usuario.
3. La primera vez, mira `~/.claude/CLAUDE.md`: bajo la línea importada queda lo que ya había. Propón quitar lo que repita o contradiga lo importado, no lo propio del equipo.
4. Di en corto qué ha cambiado y que se nota en una sesión nueva.

## «Guarda mi Claude»

1. `guarda` y lee el diff entero. **El repositorio es público:** no entran claves, datos personales ni nombres de clientes, proyectos o herramientas internas del trabajo. Si aparecen, se quedan en el `~/.claude/CLAUDE.md` de ese equipo y se dice.
2. Commit convencional, solo con los archivos que tocan, y push. Pedir «guarda» ya es permiso para subirlo.
3. Si el push falla por permisos (en el trabajo puede ser otra cuenta de GitHub), no dejes el commit: impediría traer lo siguiente. Enseña el diff para que el usuario lo lleve al equipo que sí puede subirlo, y deja los cambios en `~/.claude`.

## Dónde va cada cosa

| Qué | Dónde |
|---|---|
| Instrucciones para todos los equipos | `mi-claude/CLAUDE.md` (lo importa cada `~/.claude/CLAUDE.md`) |
| Lo propio de un equipo: cliente, permisos, herramientas | Su `~/.claude/CLAUDE.md`, bajo la línea importada |
| Plantilla, hooks, reglas, agentes, barra de estado | `mi-claude/archivos/`, con las mismas rutas que en `~/.claude` |
| Ajustes comunes | `mi-claude/settings.json` |

Lo que un equipo tenía antes de sincronizarse (un permiso, un hook) se queda en él; solo viaja lo que cambie después.

No viajan la memoria, las sesiones ni lo que depende de la cuenta o de la confianza en el equipo: modelo y esfuerzo, modo de permisos, `autoMode`, conectores (lista: `SOLO_LOCAL`, en el script).
