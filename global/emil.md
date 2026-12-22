# Skills de Emil Kowalski: cuándo usar cada una

Su repo, sin tocar, está en `~/.claude/skills/vendor/emil/skills/<nombre>/` (submódulo de git; actualizar con `git -C ~/.claude/skills submodule update --remote vendor/emil`). **No están en la lista de skills:** se usan leyendo su `SKILL.md` **entero**, y los archivos de apoyo que él mande, de la misma carpeta.

- **Cuando el encargo encaja en una fila, se lee antes de responder**, también si solo se pregunta «¿qué harías?» o «¿cómo lo harías?»: decir «leería `X`» sin leerla no vale. En la respuesta se dice cuál se usó.
- **Con la herramienta Read, una skill por llamada y sin `offset` ni `limit`.** Nunca con `bat`, `head` o `rg` en Bash: la salida larga se corta y la skill acaba leída a trozos.

- **Encima de ellas**, el proyecto (estrategia, marca, tokens) y la evidencia (`normas`, `nng`). En su terreno (movimiento, interacción, gestos, pulido de componentes), Emil va por delante del resto de autores de `fuentes/`.
- **Lo que otros autores añaden** a cada una está en `~/.claude/skills/global/emil-anexos.md`, sección con su nombre: leerla después de la skill. Los consejos de todo un tema (de Emil y del resto) se juntan con `tema.py` («Consejos por tema» en `CLAUDE.md`); esta tabla dice qué procedimiento de Emil seguir para la tarea.
- Su «Initial Response» (saludo) se ignora: se aplica directamente al encargo. Donde diga que se lancen subagentes, inline salvo que el usuario los pida.
- Cuando una skill suya nombre otra (`animate`, `review-animations`…) o una nuestra nombre `movimiento`, `break-ui`, `prototype`, `mobile-native`, `fix-layout-shift`, `pick-ui-library`, `emil-design-eng`, `apple-design` o `fuentes/emil`, es la carpeta de ese nombre aquí (`movimiento` = las filas de movimiento).

| Cuando… | Leer |
|---|---|
| Microinteracciones; construir o revisar un componente o una interacción: estados, cómo responde un botón al pulsar o al enviar, hover, foco, menús, popovers, toasts, el detalle que hace que algo «se sienta bien» | `emil-design-eng` y su sección del anexo |
| Algo táctil o que deba sentirse físico: gestos, arrastrar, sheets, muelles, inercia, materiales, «que parezca nativo / de Apple» | `apple-design` |
| Investigar cómo resuelven otros un componente, patrón o interacción antes de construirlo (valoraciones con evidencia, conversión, SEO o temas que no son de interfaz: skill `investigar`) | `ui-research` |
| Varias versiones de una pieza para compararlas en vivo | `prototype` |
| Probar una interfaz con datos extremos (nombres largos, vacíos, cifras enormes) | `break-ui` |
| Contenido que salta al cargar o al interactuar | `fix-layout-shift` |
| Web que debe sentirse nativa en el móvil (100vh, zoom en campos, hover pegado, notch, PWA) | `mobile-native` |
| Elegir o añadir una librería de frontend | `pick-ui-library` |
| El proyecto usa Sonner o se van a añadir toasts con Sonner | `ask-sonner` |
| Al cerrar una sesión de diseño con correcciones del usuario, o «apunta lo que te he corregido» | `learn-taste` (las reglas van a `CLAUDE.md` del proyecto con su porqué en `DECISIONES.md`, no a un `DESIGN.md` nuevo) |
| **Movimiento web:** animar algo desde cero | `animate` |
| Varias piezas que se mueven a la vez (escalonado, entrada, cambio de vista) | `choreograph` |
| Arrastrar, deslizar, sheets o swipe en web | `gestures` |
| Va a tirones, pierde fotogramas, qué propiedad animar | `animation-performance` |
| Revisar el movimiento tras escribirlo o cambiarlo, o si lo piden | `review-animations` |
| Animaciones que saltan, reinician o ignoran clics al repetir rápido | `interrupt-ui` |
| Auditar el movimiento de todo el código y planificar mejoras | `improve-animations` |
| «Va lento», «demasiada animación», quitar movimiento | `remove-animations` |
| «¿Qué se podría animar aquí?» | `find-animation-opportunities` |
| Poner nombre a un efecto descrito de forma vaga | `animation-vocabulary` |
| Cualquier animación o gesto en Expo / React Native | `animate-expo` |

No se usan `ask-emil` (esta tabla lo sustituye) ni `write-swift` (fuera del stack).
