---
name: normas
description: >-
  Normas oficiales de interfaz: busca en Apple HIG, Material 3 y GOV.UK (copias locales), las compara y decide. Zona
  táctil, contraste, foco, anatomía y comportamiento de componentes, formularios, errores y validación, 404, cookies,
  breakpoints, duraciones de movimiento y redacción de interfaz. USAR cuando haga falta una regla o una medida, aunque
  parezca conocida: se cita de la fuente, no de memoria. No: aspecto visual.
argument-hint: "[pregunta, componente o pantalla] [ios|android|web]"
---

# Normas: Apple, Material y GOV.UK juntas

| Fuente | Carpeta en `~/.claude/skills/` | En qué es fuerte |
|---|---|---|
| **Apple HIG** | `hig/` | Lo que espera un usuario de iPhone, Dynamic Type, hápticos, materiales |
| **Material 3** | `m3/` | Medidas y anatomía de componentes, estados, breakpoints, duraciones; Android y web |
| **GOV.UK** | `govuk/` | Formularios, errores, páginas de estado y textos, probados con todo tipo de usuarios |

Son datos y comportamiento, no estética: las formas, colores y letras de cada sistema son su identidad.

## Consultar

1. `rg -i "<tema>" ~/.claude/skills/normas/references/indice.md` da el archivo de cada fuente. Si no sale, `rg` en las tres carpetas.
2. Lee la sección que toca en cada una. A menudo se completan: Material da la medida, GOV.UK el comportamiento y Apple la convención.
3. Si chocan, decide por este orden:
   1. **El proyecto:** al construir se sigue su sistema, y se dice si la norma discrepa.
   2. **Accesibilidad y mínimos legales** (WCAG 2.2 AA): la más estricta.
   3. **Lo que el usuario ya conoce:** en app nativa, la convención de su plataforma.
   4. **Lo que mejor sirve en esta tarea:** público general o poco experto → GOV.UK; producto denso de uso diario → Material o Apple.
   5. **Empate:** lo más sencillo de construir y mantener.

Una línea por decisión, con las fuentes delante y el criterio que decidió:

```
Zona táctil: HIG 44 pt · M3 48 dp → 48 dp (la más estricta). [hig/accessibility.md · m3/foundations/designing.md]
```

Si solo la trata una fuente, o ninguna, se dice.

**Si falta una guía** (no existe `hig/hig-index.md` o `m3/INDEX.md`): `python3 ~/.claude/skills/instalar.py --actualizar`. Si falla, di cuál ha faltado en vez de completarla de memoria.
