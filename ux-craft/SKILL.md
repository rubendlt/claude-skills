---
name: ux-craft
description: >-
  Pasada de UI/UX para web y móvil: que se entienda de un vistazo, buena técnica y nada de «AI slop» (trae escáner).
  USAR al construir, revisar, mejorar o pulir una pantalla, componente o flujo («mejora la UX», «hazlo más fácil de
  usar», «pásale una revisión»), si algo parece de plantilla o al construir tras investigar. No: decidir qué poner o
  cómo lo resuelven otros (investigar-ui).
argument-hint: "[web|movil] [rutas, pantalla o encargo] [--solo-revisar]"
---

# UX Craft

Terminada = se entiende de un vistazo, no le falta técnica, no le sobra nada.

- **Claridad:** qué pregunta responde, qué es lo principal, qué va junto, qué sobra. Se juzga renderizada, no en el código.
- **Técnica:** respuesta al tocar, estados, medidas de una escala, accesibilidad.
- **Slop:** ausencia de decisiones. Delata el conjunto, no un patrón: Inter, índigo, hero centrado, tres tarjetas, 01/02/03 y fade-in a la vez.

## Pasada de UX completa: qué leer

Primero la base y la guía de la pantalla. Suelen llegar solas a la conversación; si no están, `python3 ~/.claude/skills/global/tema.py guia <pantalla>` (sin nombre, la lista). Para lo demás:

`python3 ~/.claude/skills/global/tema.py <temas>` da el resumen de cada tema que toque el encargo; después, `tema.py ver <id>` con las secciones que tengan que ver con lo que has encontrado en la pantalla:

| Encargo | Temas |
|---|---|
| Componente o interacción | `micro`, `estados` o el suyo, y la skill de Emil que toque (`~/.claude/skills/global/emil.md`) |
| Pantalla o flujo | `claridad`, `slop`, `copy` y el del producto: `paneles`, `apps`, `conversion`, `tiendas`, o `layout` + `tipografia` + `color` |
| Además, si se tocan | `formularios`, `navegacion`, `movil`, `movimiento`, `imagenes`, `accesibilidad`… |

Si la pantalla ya se investigó, su informe está en `docs/investigacion/`: sigue su «Al construir». Medidas y reglas, de `normas`; dudas con alternativas reales, `nng`; cuánto innovar, `maya`. Antes de citar una «ley» de UX, lee `references/mitos.md` (falsas o matizadas).

## Cómo trabajar

**Al construir**, decide antes de programar:

- **Qué tiene que hacer:** pregunta que responde, acción principal, estructura en texto. Si no se sabe la tarea principal, pregunta.
- **De dónde sale su aspecto:** de este negocio (materiales, oficio, palabras, fotos, lo que su público reconoce como de fiar); si hay marca, dentro de sus tokens.
- **Dónde está lo memorable:** en un solo sitio; el resto, callado.

Compara el plan con el que saldría para un negocio parecido: lo que coincida es valor por defecto; cámbialo o ten un motivo. El primer render suele quedarse en correcto: llévalo a acabado de estudio (jerarquía clara, espacios exactos, imagen con intención, estados cuidados).

**Al revisar**, mira la pantalla con `capturas` (web, también a 1920 px: a 1280 una página encajonada parece correcta) y pasa el escáner, que da candidatos y no decide:

```sh
python3 ~/.claude/skills/ux-craft/scripts/scan.py <rutas…>
```

Cada hallazgo, un veredicto:

| Veredicto | Cuándo |
|---|---|
| **Mantener** | Cumple función o es marca con medida |
| **Racionar** | Marca repetida hasta ser ruido: déjala en un nivel de jerarquía |
| **Quitar** | Decoración sin función; sin sustituto |
| **Sustituir** | Hace falta, pero es genérico: token, fuente o texto de este producto |
| **Corregir** | Incumple una regla de claridad, técnica o accesibilidad: cítala |

Orden: lo que bloquea a alguien > primera pantalla y lo que se repite en muchas.

**Informe**, tabla: qué falla · dónde (`archivo:línea`) · por qué, con fuente · veredicto · cambio. Debajo, lo que se queda a propósito y lo que no se ha podido ver. Con `--solo-revisar`, o si solo pidió revisar, acaba ahí.

**Aplica** lo local: estilos, textos, accesibilidad, un componente. **Propón antes** lo que cambia identidad o comportamiento: rehacer una composición, quitar una sección, cambiar fuente o paleta, añadir una técnica (⌘K, hápticos), tocar precios, textos legales o nombres de planes. Los edge cases que abra un cambio, con `comportamiento`.

## Donde se suele fallar

- **Cambiar un cliché por otro:** crema con serif, bento, grano o «lift con spring» también son plantilla. Salida: marca, contenido y usuarios.
- **Meter una técnica porque aparece aquí** (⌘K, skeleton).
- **Borrar todo lo que marca el escáner:** `rounded-full` en un avatar o `grid-cols-3` en un calendario están bien.
- **Romper al limpiar:** puedes quitar un skeleton o un toast si la carga y el aviso llegan por otro lado.
- **Valores sueltos:** si falta un token, créalo en su archivo. Colores, fuentes y radios, los del proyecto.
- **APIs de memoria** (Expo, React Native, iOS, navegador): mira la versión instalada.
