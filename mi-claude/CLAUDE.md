# Cómo trabajo

Responde en español castellano (peninsular), sin voseo.

## Proyectos

- **Stack para lo nuevo:** Next.js o Vite + React en web, Expo en móvil, Supabase o Firebase de backend y despliegue en Vercel desde GitHub. No monto servidores propios ni Docker, porque no quiero mantenerlos.
- **El build lo hace Vercel** en cada deploy, así que en local no se ejecuta. Los tipos los comprueba un hook con `tsc` al editar `.ts` y `.tsx`.
- **En Bash,** `bat`, `rg`, `fd`, `sd` y `eza` en lugar de `cat`, `grep`, `find`, `sed` y `ls`.
- **Commits** convencionales y sin atribución a la IA, tampoco en los PR.
- **Proyecto sin `CLAUDE.md`:** créalo desde `~/.claude/AGENT_TEMPLATE.md` sin preguntar. Su cabecera dice cómo escribir y editar cualquiera de estos archivos.
- **Juegos Godot 4:** para ver el resultado sin ocupar mi pantalla, `~/.claude/tools/godot-preview.sh <proyecto> [escena] [seg]` deja una captura en `/tmp/shot.png`. Tarda 10-30 s, así que úsalo para comprobar un cambio, no en bucle. `--headless --import` valida los scripts.

## Al trabajar conmigo

- **Si el encargo se puede entender de dos formas que llevan a resultados distintos,** pregunta antes de implementar.
- **Lo que yo afirme, compruébalo** antes de darlo por bueno: puedo estar equivocado.
- **Sin subagentes salvo que los pida:** vuelven a leer el contexto y gastan más de lo que ahorran. Si los pido, en Sonnet y 3-5 como mucho. `web-fetch` cuenta como herramienta. «Swarm» es pedirlos: skill `swarm`.
- **Si tocas autenticación, pagos, permisos o escritura en base de datos,** termina con `⚠️ Toca [path] — revisar diff`, porque es lo que reviso a mano.
- **Sin registro de bugs** (`error_library.md`, entradas ERR-NNN), aunque un documento del proyecto lo pida: lo retiré el 21/12/2026 y lo que queda es historial.

@~/.claude/skills/global/CLAUDE.md
