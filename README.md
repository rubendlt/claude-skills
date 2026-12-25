# claude-skills

Skills de [Claude Code](https://code.claude.com/docs) para decidir y revisar diseño de webs y apps con información, no de memoria.

Tú cuentas qué quieres hacer. El agente lee la estrategia de tu proyecto, consulta NN/g, Apple HIG, Material 3 y GOV.UK, captura referentes reales y te entrega una recomendación con sus fuentes. **La decisión es tuya: no construye nada hasta que se lo pidas.**

- [Cómo se usa](#cómo-se-usa)
- [Cómo funciona](#cómo-funciona)
- [Instalación](#instalación)
- [Tu configuración en varios equipos](#tu-configuración-en-varios-equipos)
- [Las skills](#las-skills)
- [Problemas frecuentes](#problemas-frecuentes)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Origen y licencias](#origen-y-licencias)

## Cómo se usa

Abre Claude Code en la carpeta de tu proyecto y escribe como hablas. No hace falta nombrar ninguna skill.

| Quieres… | Escribe algo como | Recibes |
|---|---|---|
| Contrastar tu idea | «En el inicio de la app quiero poner las personas y el filtro de zona, que es lo importante» | Informe que responde pieza por pieza: se queda, se mueve, se junta o sale |
| Saber qué poner | «¿Qué pondrías en la hero de una empresa de reparaciones?» | Qué es habitual en el sector, qué falta y qué dicen las guías |
| Saber cómo se resuelve algo | «¿Cómo se suelen poner los filtros en móvil?» | Las soluciones habituales, quién usa cada una y cuál te conviene |
| Una segunda opinión | «Yo quitaría el buscador, ¿qué opinas?» | Si está de acuerdo, por qué y qué haría |
| Revisar una pantalla hecha | «Mejora la UX de esta pantalla» | Pasada de claridad, estados, accesibilidad y textos |
| Construir | «Vale, constrúyela» | La pantalla, revisada en escritorio y móvil |

Para ir más rápido, añade **«rápido»** o **«sin investigar»**. Para que no te pregunte, **«decide tú»**.

### Ejemplo

> Quiero hacer la pantalla de inicio de una app para buscar compañeros de piso. Quiero poner las personas, el filtro de zona, otros filtros secundarios y un buscador quizás.

1. **Pregunta lo que cambiaría la pantalla:** «¿Quién usa la app: quien tiene habitación, quien la busca o ambos?». Si nada importante está en duda, no pregunta.
2. **Investiga:** apps del sector, otras con el mismo problema (BlaBlaCar: fiarse de un desconocido) y las guías que tocan.
3. **Entrega el informe** en `docs/investigacion/` y lo abre en el navegador, con las capturas a la vista. Por ejemplo: «el buscador se junta con la zona, porque nadie busca por nombre a quien no conoce».
4. **Espera.** Tú eliges qué se hace.

## Cómo funciona

```mermaid
flowchart TD
    A[Escribes tu mensaje] --> B{¿Va de diseño?}
    B -- No --> Z[Claude responde sin más]
    B -- Sí --> C[Lee la estrategia y la pantalla actual]
    C --> D{¿Hay una duda que<br/>cambiaría la recomendación?}
    D -- Sí --> E[Pregunta, 3 como mucho] --> F
    D -- No --> F[Investiga: guías, referentes<br/>del sector y de fuera]
    F --> G[Informe con capturas y recomendación]
    G --> H{Tú decides}
    H -- Cambiar algo --> F
    H -- Construir --> I[Construye y revisa en capturas]
```

**La base y las guías llegan solas.** Un script (`global/arnes.py`) reconoce los mensajes de diseño, y también cuándo el agente edita un archivo de interfaz, y pone en la conversación:

- **La base** (`global/base.md`): lo que se espera de cualquier diseño, como estados vacíos con salida, filtros con recuento o interfaz optimista.
- **La guía de esa pantalla** (`global/guias.md`): qué tiene que responder una landing, una tienda, un onboarding o un panel, qué funciona y dónde se falla.

Además recuerda qué skill conviene. No bloquea nada: decide el agente. Para que cambie lo que se da por hecho en todos tus diseños, edita `global/base.md`.

**Cuando las fuentes no coinciden**, manda este orden:

1. Tu proyecto: estrategia, público y marca.
2. La evidencia: NN/g y las normas de Apple, Material y GOV.UK.
3. El criterio de diseñadores, que se marca como criterio.

**Las capturas de tu proyecto se comparten.** Hay una por pantalla en `.shots/`. Cuando un agente cambia algo que se ve en ella, se rehace al terminar y sustituye a la anterior (con el servidor de desarrollo abierto; si no, la rehace el siguiente que la necesite). Para prepararlo: `/capturas init`.

Lo que decidiste hace tiempo cuenta como contexto, no como regla: si vuelves a preguntar, se vuelve a investigar.

**Para mejores resultados**, ten en el proyecto un documento de estrategia (`docs/ESTRATEGIA.md`, un brief…) con quién es tu cliente, qué ofreces y qué quieres conseguir. Es lo primero que lee.

## Instalación

**Necesitas** Claude Code, Git, Python 3.9 o posterior y Node.js. ImageMagick es opcional: reduce el peso de los informes. Se usa en Linux; en macOS y Windows no está probado.

Copia esto en la terminal:

```sh
git clone https://github.com/rubendlt/claude-skills.git ~/.claude/skills && python3 ~/.claude/skills/instalar.py
```

Abre una sesión nueva de Claude Code en un proyecto y pregunta «¿qué pondrías en esta sección?». Debería empezar a investigar.

Si ya tienes una carpeta `~/.claude/skills`, guárdala antes en otro sitio y después copia dentro tus skills.

### Qué hace el instalador

| Paso | Dónde |
|---|---|
| Descarga las skills de Emil Kowalski | `vendor/emil/` |
| Descarga la guía de Apple y la de Material desde sus webs | `hig/` y `m3/` |
| Instala Chromium para las capturas | Caché de Playwright |
| Carga las reglas del flujo | Una línea en `~/.claude/CLAUDE.md` |
| Activa los avisos automáticos y apaga `best-of-n`, que gasta mucho | `~/.claude/settings.json` |

Guarda una copia de `CLAUDE.md` y `settings.json` antes de cambiarlos, y conserva lo que ya tengas. Si algo falla, dice qué es y cómo arreglarlo; puedes repetirlo sin que se duplique nada. Con `--sin-ajustes` no toca esos dos archivos.

**Las guías de Apple y Google no vienen en el repositorio** porque el texto es suyo: el instalador se baja tu copia de la web oficial. Si una falta, el agente la descarga cuando la necesita.

### Actualizar

```sh
git -C ~/.claude/skills pull --recurse-submodules && python3 ~/.claude/skills/instalar.py --actualizar
```

### Desinstalar

Borra `~/.claude/skills`, la línea `@~/.claude/skills/global/CLAUDE.md` de `~/.claude/CLAUDE.md` y los cinco hooks con `arnes.py` de `~/.claude/settings.json`.

## Tu configuración en varios equipos

Además de las skills, el repositorio guarda en `mi-claude/` la configuración personal del autor: instrucciones, plantilla de `CLAUDE.md`, hooks, reglas, agentes y ajustes. **El instalador normal no la aplica.** Si quieres usar la tuya, haz un fork y cambia esos archivos.

| Quieres… | Dile al agente |
|---|---|
| Traer los últimos cambios a este equipo | «Actualiza mi Claude» |
| Llevar al repositorio lo que has cambiado aquí | «Guarda mi Claude» |
| Montarlo en un equipo nuevo | El mensaje de «Equipo nuevo», abajo |

La memoria, las sesiones, el modelo, los permisos concedidos y los conectores se quedan en cada equipo. Lo propio de uno va en su `~/.claude/CLAUDE.md`, debajo de la línea que importa lo común.

### Equipo nuevo

No hace falta cuenta de GitHub para montarlo ni para actualizarlo; solo para subir cambios. Pega esto en Claude Code:

> Monta mi Claude: clona https://github.com/rubendlt/claude-skills en `~/.claude/skills` y sigue el apartado «Equipo nuevo» de su README. Si ya existe esa carpeta, muévela antes a `~/.claude/skills-antes`, sin borrarla.

Pasos para el agente, con el repositorio ya en `~/.claude/skills`:

1. **Herramientas:** hacen falta `git`, `python3` (3.9 o más), `node`, `jq`, `rg` y `fd`. En Mac: `brew install node jq ripgrep fd`, solo las que falten. Si no hay Homebrew o el equipo no deja instalar, di cuáles faltan y sigue.
2. **Aplicar:** `python3 ~/.claude/skills/mi-claude/sincronizar.py actualiza --primera-vez`. Tarda unos minutos: descarga las guías y el navegador, guarda copia de lo que cambia en `~/.claude/backups/` y conserva los permisos y ajustes propios del equipo. Se puede repetir si algo falla.
3. **Skills que ya había:** si existe `skills-antes`, copia de ahí las que no estén en el repositorio y añade sus carpetas a `.git/info/exclude`, para que no se suban.
4. **Instrucciones que ya había:** lee `~/.claude/CLAUDE.md`. Si debajo de la línea importada queda algo que repite o contradice lo común, propón quitarlo.
5. **Comprobar:** `sincronizar.py estado` dice que no hay cambios. Pide que se abra una sesión nueva.

## Las skills

Se cargan solas según lo que pidas. También puedes llamarlas por su nombre, como `/investigar-ui` o `/conversion`.

| | Skill | Para qué |
|---|---|---|
| **Proceso** | `investigar-ui` | Investigar y recomendar diseño, con capturas de referentes y fuentes. Es la principal |
| | `investigar` | Competencia, mercado, viabilidad y brief, en texto |
| | `ux-craft` | Construir, revisar o pulir una pantalla |
| | `comportamiento` | Edge cases sin respuesta obvia: informarse y preguntarlos, en el primer mockup y en cada cambio |
| | `spec` | Escribir qué debe hacer una función antes de programarla |
| | `swarm` | Construir, arreglar o rehacer código y demostrar que funciona, con el rigor que merece cada encargo |
| | `best-of-n` | Varias versiones de una sección en paralelo (apagada) |
| **Criterio** | `conversion` | Que el visitante contacte o pida presupuesto |
| | `diseno-web` | Layout, tipografía, color, espaciado e imágenes |
| | `premium` | Que parezca cuidado y no una plantilla |
| | `tiendas` | Fichas de producto, filtros, precios y carrito |
| | `apps-moviles` | Alta, retención, pagos y navegación en apps |
| | `paneles` | Tablas, dashboards y herramientas de trabajo |
| | `maya` | Cuánto innovar sin que el usuario se pierda |
| **Evidencia** | `nng` | Artículos de Nielsen Norman Group: índice y resúmenes |
| | `normas` | Compara Apple HIG, Material 3 y GOV.UK (`hig`, `m3`, `govuk`) |
| **Herramientas** | `capturas` | Una captura de cada pantalla de tu web o app, compartida por todos los agentes; antes y después |
| | `mi-claude` | Llevar tu configuración de un equipo a otro |

Además incluye las [skills de Emil Kowalski](https://github.com/emilkowalski/skills) para animación, gestos y pulido de componentes. El agente las consulta cuando tocan, según `global/emil.md`.

### Comandos útiles

```sh
cd ~/.claude/skills

# Consejos sobre un tema: resumen, secciones enteras y búsqueda
python3 global/tema.py temas
python3 global/tema.py hero cta
python3 global/tema.py ver conversion/2-hero
python3 global/tema.py buscar "testimonio"

# Capturas de una app desde la App Store
python3 investigar-ui/scripts/apps.py capturas/ "BlaBlaCar" "Airbnb"

# Capturas de una web en escritorio y móvil (indicando de dónde sale la dirección)
node investigar-ui/scripts/capture.mjs capturas/ "https://ejemplo.com|propia"

# Convertir un informe .md con capturas en una página
python3 investigar-ui/scripts/informe.py docs/investigacion/inicio.md
```

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| Responde sin investigar | Escribe `/investigar-ui` delante. Si pasa siempre, repite `python3 ~/.claude/skills/instalar.py` |
| No captura webs | `npx -y playwright install chromium`. Algunas webs bloquean las capturas; el agente busca otra |
| La captura de una app es antigua | Salen de la App Store y las elige cada empresa. Pásale tú una captura de la pantalla real |
| Investiga algo trivial | Añade «rápido» o «sin investigar» |
| Falta una guía o las skills de Emil | `python3 ~/.claude/skills/instalar.py` |

## Estructura del repositorio

```text
<skill>/SKILL.md     Instrucciones de cada skill, con sus references/ y scripts/
investigar-ui/fichas/   Respuestas ya investigadas que sirven para cualquier proyecto
nng/fichas/          Resúmenes de artículos de NN/g ya leídos
global/              Reglas del flujo, control automático e índice de consejos por tema
fuentes/             Guías por autor de las que salen los consejos
vendor/emil/         Skills de Emil Kowalski (submódulo)
mi-claude/           Configuración personal del autor: instrucciones, plantilla, hooks, reglas y ajustes
docs/                Mantenimiento
instalar.py          Instalador
```

¿Vas a editar o añadir una skill? Lee [docs/mantenimiento.md](docs/mantenimiento.md).

## Origen y licencias

Lo propio se publica con licencia [MIT](LICENSE): puedes usarlo, cambiarlo y compartirlo. Lo de terceros sigue siendo de sus autores:

| Contenido | De quién es | Cómo está aquí |
|---|---|---|
| Skills, scripts y resúmenes de `fuentes/` y `nng/fichas/` | Propio; cada resumen cita su fuente | Incluido, MIT |
| `vendor/emil/` y parte de `fuentes/apple/` | Emil Kowalski | Enlazado e incluido, con su [licencia MIT](fuentes/apple/LICENSE) |
| `govuk/` | Crown Copyright, Government Digital Service | Incluido, con su [licencia MIT](govuk/LICENSE) |
| `hig/` | Apple | **No incluido.** Se descarga de [su web](https://developer.apple.com/design/human-interface-guidelines) |
| `m3/` | Google | **No incluido.** Se descarga de [su web](https://m3.material.io) |
| `nng/index.tsv` | Nielsen Norman Group | Solo título, fechas, temas y dirección de cada artículo. Sin textos |

Las guías descargadas son para tu consulta: no las vuelvas a publicar. Este proyecto no tiene relación con Apple, Google, Nielsen Norman Group ni los autores citados.
