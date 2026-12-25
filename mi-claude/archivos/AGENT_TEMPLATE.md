<!--
Cómo escribir un CLAUDE.md (borra este comentario al rellenarlo). Según Anthropic, a 22/12/2026:
code.claude.com/docs/en/best-practices · code.claude.com/docs/en/memory · claude.dev/blog/rethinking-claude-code-best-practices

La prueba de cada línea: ¿podría Claude averiguarlo leyendo el código? Entonces sobra. Se carga en todas las sesiones y le quita atención a cada tarea.

Va aquí:
- Los comandos exactos para comprobar el trabajo, incluido cómo lanzar un solo test.
- Donde el código engaña: un patrón que está en todas partes y no hay que copiar, una carpeta que parece muerta y no lo está.
- Decisiones que no están en el repositorio: cómo se despliega, qué librería se eligió, qué hay que revisar a mano.
- Lo que ya has tenido que corregir dos veces.

No va aquí:
- Lo que ya dice el `~/.claude/CLAUDE.md` general: idioma, tono, tests, commits y qué se pregunta. Se carga a la vez.
- Stack, carpetas o rutas: se leen del código y la descripción caduca.
- «Piensa bien» o «sé exhaustivo»: eso es el nivel de esfuerzo.
- Pasos que se deducen del objetivo, y arreglos de fallos de hace meses: mira si el modelo de hoy los repite.
- Decisiones de diseño una a una, historial y estado del trabajo: en docs/ o DECISIONES.md, y aquí el enlace con cuándo leerlo.

Cada cosa en su sitio:
- No se puede incumplir → regla deny, hook o CI, y aquí una frase.
- Lo comprueba una herramienta (formato, lint) → esa herramienta.
- Solo afecta a una parte del código → .claude/rules/ con `paths`. Los @import se cargan igual: ordenan, pero no ahorran.
- Un procedimiento (publicar, migrar) → una skill.
- Preferencias tuyas en este proyecto → CLAUDE.local.md, en .gitignore.
- Ya hay AGENTS.md → impórtalo con @AGENTS.md.

Cómo se escribe: una acción concreta y su motivo («haz X, porque Y»). Una frase normal con su porqué, que también dice dónde no aplica. Sin IMPORTANTE, NUNCA ni SIEMPRE: los modelos actuales los llevan demasiado lejos. Dos reglas que se contradicen son peor que ninguna.

Tamaño: menos de 200 líneas; lo normal son 30-60. Borra los apartados vacíos.
Mantenimiento: /doctor prompt-audit al cambiar de modelo, y /context all para ver qué se carga.
-->
# {Proyecto}

{Qué es, para quién y qué tiene que conseguir, en dos o tres frases.}

## Comandos

- Arrancar: `{pm} dev`
- Un solo test: `{pm} vitest run ruta/al/archivo.test.ts`
- Tipos y lint: `{pm} typecheck`, `{pm} lint`

## Dónde está lo demás

- `{docs/ESTRATEGIA.md}`: público, objetivo y tono. Antes de tocar textos o diseño.
- `{DECISIONES.md}`: qué se probó, cuándo y por qué. Es historial, no una lista de reglas.

## Cómo trabajamos aquí

- {Qué hacer}, porque {motivo}.

## Límites

- {Lo que de verdad no se puede hacer}, porque {qué pasaría}. Si se puede, además, con un hook o CI.

## Trampas

- {Lo que parece una cosa y es otra, y qué hacer.}

## Paths críticos

- `{path}`: {qué se rompe o se expone si falla}.

## Terminado

- {Qué tiene que pasar para darlo por acabado: tipos y tests de lo tocado en verde, y la pantalla vista en móvil y escritorio si cambió algo visual.}
