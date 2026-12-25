# Mantenimiento

Para quien edita las skills. Para usarlas, basta con el [README](../README.md).

## Dónde vive cada cosa

- **Qué hace cada skill y cuándo se usa:** en su `description`, lo único que el agente ve siempre. Las que se confunden con una vecina acaban con «No: …» para mandar a la correcta. La tabla del README es la copia para personas.
- **Reglas del flujo** (autoridad, gasto, orden): `global/CLAUDE.md`.
- **Cuándo usar cada skill de Emil Kowalski:** `global/emil.md`. Lo que añaden otros autores: `global/emil-anexos.md`.
- **Qué temas junta una pasada de UX:** solo en `ux-craft`.
- Claude Code lee las skills en carpeta plana (`<nombre>/SKILL.md`), así que no se agrupan en subcarpetas.

## Avisos automáticos (`global/arnes.py`)

- `aviso` (hook `UserPromptSubmit`) clasifica el mensaje, dice qué skill conviene y entrega la base y hasta 3 guías. `archivo` (`PostToolUse`) hace lo mismo cuando se edita un archivo de interfaz sin haber hablado de diseño; cubre también a los subagentes. Cada pieza llega una vez por sesión y agente; `olvidar` (`SessionStart`, al resumirse la conversación) permite volver a entregarlas. `comprobar` (hook `Stop`) solo pone al día las capturas compartidas. Hasta el 22/12/2026 devolvía la respuesta si faltaba leer algo; se quitó porque obligar a pasos encarece y resta flexibilidad.
- `python3 global/arnes.py historial` clasifica tus mensajes anteriores: sirve para ver qué cambia al tocar sus expresiones. Se queda en tu máquina.

## Base y guías (`global/base.md`, `global/guias.md`)

Existen desde el 25/12/2026: los consejos ya estaban, pero repartidos, y el usuario seguía repitiendo los mismos en cada diseño. La base salió de leer sus mensajes de un mes; las guías, de los resúmenes por tema.

- **Entra en la base** lo que vale para casi cualquier pantalla y se ha visto fallar o hay que repetir. Máximo 3.500 bytes: para meter algo, junta o quita otra cosa. Lo de un solo proyecto va en su `CLAUDE.md`.
- **Una guía por pantalla:** qué tiene que responder, qué funciona, dónde se falla, qué páginas de NN/g, Apple, Material y GOV.UK consultar y qué temas abrir. `investigar-ui` usa sus preguntas para comparar referentes. Máximo 1.500 bytes. Si es nueva, necesita su patrón en `GUIAS` (`global/arnes.py`).
- **El detalle sigue en los temas.** Un consejo nuevo de un autor va ahí, no a la base.
- Un hook puede añadir 10.000 caracteres; si pasa, Claude Code lo guarda en un archivo que el agente no lee. Hay una prueba para eso.

## Comprobaciones

```sh
python3 global/tema.py huecos              # secciones sin tema, resúmenes que faltan, citas rotas (lo pasa el hook de commit)
python3 global/test_tema.py                # que las salidas quepan y las citas abran (también en el hook)
python3 global/test_arnes.py               # que la base y las guías lleguen cuando tocan (también en el hook)
claude plugin validate ~/.claude/skills    # formato de todas las skills
```

## Cómo escribir o tocar una skill

Según Anthropic, a 22/12/2026: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [The new rules of context engineering](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) y [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/).

- **Objetivo, motivo y cuándo está terminado**, no cada paso. Los pasos se escriben si el orden importa.
- **Solo lo que Claude no haría por su cuenta:** opiniones propias, fallos ya vistos, scripts. Lo que ya sabe sobra.
- **Ojo, son skills de diseño:** lo que Anthropic midió al recortar fue programar. Se recortan los pasos y las repeticiones, no el criterio, los ejemplos concretos ni la lista de tópicos: su propia skill `frontend-design` es casi toda criterio.
- **Una acción concreta y su motivo:** «haz X, porque Y». El motivo dice cuándo no aplica. Sin rodeos («me gusta que…»).
- **Sin «nunca», «siempre», «importante» ni mayúsculas:** los modelos actuales los aplican de más. Una frase normal que diga cuándo vale y por qué. Lo que no se pueda incumplir va en un hook (`global/arnes.py`).
- **Sin rituales** de «compruébalo otra vez»: una comprobación al final, con criterio claro.
- **Qué va en cada sitio:** en `mi-claude/CLAUDE.md`, lo que vale también para un cambio de cinco líneas; en una skill, el proceso que solo hace falta cuando se lanza.
- **Una cosa, en un sitio.** Las demás remiten con `skill § N`. Al renumerar, `rg "§ N"`.
- **`description`:** qué hace y cuándo usarla, con las palabras del usuario al principio; acaba con «No: tema (skill)» para las vecinas. Se paga en cada turno: aquí, unos 450 caracteres.
- **`SKILL.md`:** corto. Los consejos, en `references/`, a un solo nivel y repartidos por temas en `global/temas.tsv`; más de 100 líneas, con índice.
- **Después de un cambio**, el mismo encargo real antes y después, en sesiones nuevas: `claude -p`. `/doctor prompt-audit` busca instrucciones anticuadas.
- **Al añadir, quitar o renombrar una skill:** su `description`, la tabla del README y, si es de diseño, la tabla de `global/CLAUDE.md`.

## Fuentes (`fuentes/`, no son skills)

Guías originales de cada autor, de las que salen los `references/criterio.md` de las skills de tema. Sirven para comprobar de dónde viene un consejo; no se cargan solas. **Excepción:** `equipos/` y `ycreview/` se leen en cada pasada de UX, siempre por secciones (su índice dice cuáles según el trabajo).

| Carpeta | Autor | Alimenta a |
|---|---|---|
| `crawford/` | Sam Crawford (@bycrawford) | conversion, premium, diseno-web, tiendas |
| `kolejain/` | Kole Jain | diseno-web, premium, apps-moviles |
| `timgabe/` | Tim Gabe | conversion, apps-moviles, diseno-web, premium |
| `uxpeak/` | UX Peak | tiendas, conversion, apps-moviles |
| `selfmade/` | Self-Made Web Designer | diseno-web (layouts, estilos, proceso), conversion |
| `apple/` | Apple, con `apple-design` de Emil al principio (WWDC y tech talks 2014–2026; desde el 06/12/2026, §§ 18–50: navegación, búsqueda, descubribilidad, textos, alertas, nombres, gráficos, inclusión, Liquid Glass, puntero y hover, pantalla grande, iconos, modo oscuro, sonido, notificaciones, suscripciones, marca, tipografía, IA, privacidad, proceso y prototipos, web) | premium, apps-moviles, movimiento, paneles, tiendas, maya, mobile-native, diseno-web, ux-craft (copy.md, web.md, movil.md) |
| `equipos/` | Equipos de Linear, Notion, Stripe, Apple, Vercel y Google (vídeos con sus diseñadores); desde el 05/12/2026 también Lenny's Podcast (Dill, Saarinen, Baxley, Zhuo, Vohra, Hische, Rauch), 10 charlas de Config 2026 y el ensayo de Rauno Freiberg | paneles, ux-craft, premium, conversion, diseno-web, movimiento, apps-moviles, maya, break-ui |
| `ycreview/` | «Design Review» de Y Combinator: responsables de diseño de Stripe, Linear, Cursor, Framer, Figma y Shopify revisando webs reales | conversion, diseno-web, premium, ux-craft (slop, copy), movimiento, apps-moviles |
| `growthdesign/` | RevenueCat (State of Subscription Apps 2026) y 6 casos de growth.design | apps-moviles (paywalls, prueba, permisos, onboarding, cobros fallidos) |
| `mobbin/` | Mobbin (@mobbindesign): datos de su biblioteca y tests de empresas | apps-moviles (onboarding, paywalls, baja, rachas), paneles (dashboards), conversion (cómo probar) |
| `sajid/` | Sajid (@whosajid, iamsajid.com): UI de producto con el CSS que la resuelve | diseno-web (color, profundidad, tipo, espaciado, tarjetas), premium (uniforme de la IA, profundidad), paneles (dashboards, estados), conversion (duda junto al botón), movimiento (recetas CSS) |

Movidas a su skill: casos de Crawford → `conversion/references/casos-crawford.md`; layouts, estilos y proceso de Self-Made → `diseno-web/references/`.

**Consejos por tema (`global/tema.py`):** cada sección con consejos de cualquier skill, guía de `fuentes/`, anexo o skill de Emil está asignada en `global/temas.tsv` a uno o más temas (`micro`, `conversion`, `hero`, `tablas`…). El agente la recibe por capas, como recomienda Anthropic en [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) y [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents):

1. `tema.py <tema>…`: el resumen, `global/resumenes/<tema>.md`. Entre 8 y 13 reglas, cada una con el id de su sección, y qué abrir según el caso.
2. `tema.py ver <id>…`: esas secciones enteras. `indice` las lista y `buscar` encuentra una palabra.
3. `tema.py todo <tema>`: el tema entero, en archivos.

Ninguna salida pasa de 14 KB, porque Claude Code corta las de más de unos 15 y solo enseña el principio; si algo no cabe, la salida dice qué pedir después. Hasta el 24/12/2026 se mandaba leer el tema entero (34.000 palabras en una pasada de UX); en cinco revisiones de prueba ningún agente lo hizo.

**Al añadir o cambiar consejos:** una sección nueva necesita su fila en `temas.tsv`. Si cambia una regla que cita un resumen (`rg '<id>' global/resumenes`), o la nueva pesa más que alguna de las que hay, actualízalo. `tema.py huecos` avisa de secciones sin tema, reglas que no casan, resúmenes que faltan o pasan de 2.300 bytes y citas a secciones que ya no existen; lo pasa, con las pruebas, el hook de commit (`.githooks/pre-commit`; en otra máquina, `git config core.hooksPath .githooks`). El hook `global/arnes.py aviso` manda cargar `ux-craft` cuando el mensaje pide trabajo de UI/UX.

**Consejo nuevo de un autor:** se añade en su guía de `fuentes/` y, resumido con su autor entre paréntesis, en el `references/criterio.md` del tema. Un autor nuevo no crea una skill: se reparte por temas.

**Buscar vídeos nuevos** (última revisión: 25/12/2026, hasta los publicados el 24/12): `yt-dlp` reciente en un venv (el del sistema no lista canales) con `--flat-playlist --print '%(id)s|%(title)s' https://www.youtube.com/@<canal>/videos` y comparar los IDs con `fuentes/<autor>/` (por los 4 primeros caracteres); fecha con `--js-runtimes node --print '%(upload_date)s'`; subtítulos con `youtube-transcript-api`. Kole Jain y Tim Gabe no guardan todos los IDs: comparar por fecha de publicación. Vistos y no leídos a propósito: anuncios de Mobbin (a1DB, 9NeX), tutoriales de Figma de UX Peak, Tim Gabe (29 sin subtítulos en su día) y de YC «How To Design In The Agent Era» (P06R) y Susan Kare (YEvL), de agosto.

## Actualizar el material de terceros

- **Emil Kowalski:** `git submodule update --remote vendor/emil` y commit. No se edita nada dentro de `vendor/emil`. Si su repositorio añade o quita una skill, se añade o quita su fila en `global/emil.md`.
- **GOV.UK:** `govuk/scripts/update.sh`.
- **Apple y Material:** `python3 instalar.py --actualizar`. Si Apple añade o retira páginas, revisar las filas de `normas/SKILL.md`.
- **NN/g:** `python3 nng/scripts/update.py`, que solo baja los artículos nuevos o cambiados. Su `robots.txt` pide 60 segundos entre páginas: no usar `--full` sin motivo.

## Qué no se publica

El texto de Apple y Google (`hig/`, `m3/`) y las descripciones de NN/g (`nng/descripciones.tsv`) no son nuestros y están en `.gitignore`. Antes de añadir material de otro autor: si tiene licencia que lo permita, va con su `LICENSE`; si no, un resumen con palabras propias y el enlace.
