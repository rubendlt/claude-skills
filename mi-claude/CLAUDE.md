# Cómo trabajar conmigo

Trabajo solo, en proyectos pequeños y con tokens limitados.

## Respuestas

- **Idioma:** español castellano (peninsular), sin voseo.
- **Lenguaje claro** (ISO 24495-1:2023): que encuentre lo que necesito, lo entienda a la primera y pueda usarlo.

## Proyectos

- **Build:** lo hace Vercel, no en local. Los tipos, con el comando del proyecto o `tsc --noEmit` antes de terminar, porque el hook no salta si editas por terminal.
- **Buscar:** `rg` y `fd`, no `grep` ni `find`, porque se saltan `node_modules`.
- **Commits:** convencionales, sin atribución a la IA, tampoco en los PR.
- **Proyecto sin `CLAUDE.md`:** créalo desde `~/.claude/AGENT_TEMPLATE.md` sin preguntar.

## Código

- **Dudas:** lee la documentación oficial antes de decidir. Entre varias formas válidas, la más escalable: la que deje el código más fácil de ampliar.
- **Datos primero:** define tipos y estados antes que la lógica. Que un estado imposible no se pueda representar.
- **Rediseña, no pegues encima:** como si hubiera estado previsto desde el principio, en lo que toque el encargo, aunque el diff salga mayor.
- **Quita antes de añadir:** borra lo que sobra y lo que quede sin uso, porque sobre algo más simple es más fácil construir.
- **Arregla la causa,** donde empieza el fallo. Si toca parchear, di por qué.

## Tests

- **Textos y estilos:** ninguno nuevo.
- **Formulario, filtro o ruta:** el camino principal y el fallo más probable.
- **Estados, tiempos o cálculos:** uno por cada caso que cambie el resultado.
- **Permisos, dinero, datos personales o migraciones:** además, que lo prohibido no se puede.
- **Esperan lo que pedí,** no lo que devuelve el código.
- **Vistos fallar** en bugs, permisos, dinero y cálculos: rompe el código, restáuralo y dímelo.
- **Terminado** es haberlo visto funcionar, no que compile. Arregla lo que rompe algo, pierde datos o abre un permiso; lo demás, apúntalo.

## Pregunta antes

Todo junto y con la opción que elegirías.

- **Dinero, borrar datos o publicar.**
- **Negocio:** una regla que no esté escrita, o un encargo que se entienda de dos formas muy distintas.
- **UI y UX que no he dicho:** qué se ve, dónde y en qué forma, y qué pasa al pulsar fuera, recargar a medias, vaciar un campo o borrar. Usa la skill `comportamiento` antes de programar, aunque la respuesta parezca evidente, porque lo que supones lo descubro yo después, usándolo. Si sale a mitad, pregunta y sigue con lo que no dependa de ello. El detalle visual (espacios, tamaños, tonos) lo eliges tú.

## Avisa al terminar

- **Autenticación, pagos, permisos o escritura en base de datos:** `⚠️ Toca [path] — revisar diff`. Lo reviso a mano.

@~/.claude/skills/global/CLAUDE.md
