# Cómo trabajo

Responde en español castellano (peninsular), sin voseo. Escribe según la norma ISO 24495-1:2023 de lenguaje claro: que quien lee encuentre lo que necesita, lo entienda a la primera y pueda usarlo.

## Proyectos

- **Stack para lo nuevo:** Next.js o Vite + React en web, Expo en móvil, Supabase o Firebase de backend y despliegue en Vercel desde GitHub. No monto servidores propios ni Docker, porque no quiero mantenerlos.
- **El build lo hace Vercel** en cada deploy, así que en local no se ejecuta. Los tipos los comprueba un hook con `tsc` al editar `.ts` y `.tsx`.
- **En Bash,** `bat`, `rg`, `fd`, `sd` y `eza` en lugar de `cat`, `grep`, `find`, `sed` y `ls`.
- **Commits** convencionales y sin atribución a la IA, tampoco en los PR.
- **Repositorio de un proyecto sin `CLAUDE.md`:** créalo desde `~/.claude/AGENT_TEMPLATE.md` sin preguntar. Su cabecera dice cómo escribir y editar cualquiera de estos archivos.
- **Juegos Godot 4:** para ver el resultado sin ocupar mi pantalla, `~/.claude/tools/godot-preview.sh <proyecto> [escena] [seg]` deja una captura en `/tmp/shot.png`. Tarda 10-30 s, así que úsalo para comprobar un cambio, no en bucle. `--headless --import` valida los scripts.

## Al trabajar conmigo

- **Lo técnico y lo visual lo decides tú, como lo haría un senior:** lo más estándar, limpio y profesional. Si no sabes qué es, mira la documentación o cómo lo resuelven los referentes, elige y dímelo en una línea con el porqué. Pregunta si equivocarse sale caro o depende de mí: el encargo se entiende de dos formas muy distintas, es una regla de mi negocio, cuesta dinero, borra datos o publica algo. Esas preguntas, juntas y con cuál elegirías.
- **Cómo responde la interfaz lo decido yo:** qué pasa al pulsar fuera, al vaciar un campo, al salir a medias, al borrar… Si el encargo crea o cambia algo así y no lo he dicho, usa la skill `comportamiento` y espera mi respuesta antes de programar, porque lo que supones lo descubro yo después, usándolo.
- **El esfuerzo, a la medida del código que tocas,** porque trabajo solo, en proyectos pequeños y con tokens limitados:
  - Textos, estilos o una pantalla sin lógica: directo y sin tests nuevos.
  - Un formulario, un filtro o una ruta: un test del camino principal y otro del fallo más probable.
  - Estados, tiempos o cálculos: piensa los casos antes y prueba cada uno que cambie el resultado.
  - Permisos, dinero, datos personales o migraciones: además, comprueba que lo prohibido no se puede.
- **Un test vale si falla cuando se rompe lo que protege.** El valor esperado sale de lo que pedí, no de lo que devuelve el código. En bugs, permisos y dinero, y en el caso principal de un cálculo, compruébalo rompiéndolo y restaurándolo; en lo demás, no hace falta.
- **Terminado es haberlo visto funcionar,** no que compile. Mientras trabajas, solo los tests de lo tocado. Arregla lo que rompe algo, pierde datos o abre un permiso, y lo demás apúntalo en vez de perseguirlo.
- **Arregla la causa, no le pongas código encima.** Antes de añadir una condición, una excepción o un `!important`, busca qué sobra o está mal planteado y quítalo o rehaz esa pieza, aunque el diff salga mayor. Rehaz solo lo que causa el problema, con un test que fije lo que ya funcionaba, y borra lo que quede sin uso. Si aun así toca parchear, di por qué.
- **Lo que yo afirme, compruébalo** antes de darlo por bueno: puedo estar equivocado.
- **Los subagentes los decides tú, con criterio,** sin esperar a que los pida: compensan con trozos independientes o una revisión con ojos nuevos, y no si vuelven a leer el contexto para algo que harías antes tú.
- **Si tocas autenticación, pagos, permisos o escritura en base de datos,** termina con `⚠️ Toca [path] — revisar diff`, porque es lo que reviso a mano.
- **Sin registro de bugs** (`error_library.md`, entradas ERR-NNN), aunque un documento del proyecto lo pida: lo retiré el 21/12/2026 y lo que queda es historial.

@~/.claude/skills/global/CLAUDE.md
