# Reglas de las skills de diseño

`instalar.py` importa este archivo desde `~/.claude/CLAUDE.md`, así que vale en todos los proyectos. El `CLAUDE.md` de cada proyecto manda sobre lo que pone aquí, salvo en no reabrir decisiones (ver «Lo ya decidido»).

## Subagentes en las skills

Las skills de `~/.claude/skills` se hacen **sin subagentes** salvo que el usuario los pida. Donde una skill ofrezca subagentes (revisión sobre capturas, auditorías en paralelo, leer muchas páginas de `normas`), se hace inline, como dice la propia skill para este caso. El agente `web-fetch` para leer una página cuenta como herramienta, no como subagente. `best-of-n` está apagada (`skillOverrides` en `~/.claude/settings.json`): para variantes, `prototype`.

## Flujo de skills

Tabla completa en `~/.claude/skills/README.md`. Se carga la skill que pide el encargo, no todas.

1. **Feature nueva y no trivial** → `spec` antes del código.
2. **Valoración** (¿qué te parece?, ¿cuál es mejor?, ¿qué harías?) → `investigar`: cómo se suele solucionar, qué dicen las guías, referencias y recomendación.
3. **Web, pantalla, hero o sección nueva** → informe de `investigar`, sin construir; después, si lo pide, `ux-craft`.
4. **Construir o revisar una pantalla** → `ux-craft` (su «Pasada de UX completa» dice qué temas juntar con `tema.py`) y la skill de tema para su método: `conversion`, `diseno-web`, `premium`, `tiendas`, `apps-moviles` o `paneles`. Cuánto avanzar frente a lo conocido, `maya`; animación, gestos y pulido de componentes, las skills de Emil (`~/.claude/skills/global/emil.md`); web que debe sentirse nativa en el móvil, `mobile-native`.
5. **Evidencia** cuando haga falta una medida, una regla o un dato: `normas` (Apple, Material y GOV.UK comparadas; `hig`, `m3` y `govuk` se leen a través de ella) y `nng`.
6. **Herramientas:** ver la web o la app, `capturas`; datos extremos, variantes renderizadas, saltos de layout y elegir librería, las de Emil (`break-ui`, `prototype`, `fix-layout-shift`, `pick-ui-library`).

**Si se contradicen, manda:** proyecto (estrategia, marca, tokens; las decisiones pasadas son contexto, no regla) > `normas` / `nng` en su terreno > `ux-craft` (incluido `mitos.md`) > skills de tema (criterio de diseñadores, no evidencia).

**Medidas y reglas de plataforma**, siempre de `normas`, nunca de memoria.

## Cuándo cargar algo

Cada carga ocupa contexto en todos los turnos que siguen:

- **Por defecto, ninguna.** Lógica, datos, bugs, backend, configuración, git o dudas técnicas van sin skills de diseño. Los cambios triviales, también.
- **Una pregunta corta de diseño sí pasa por `investigar`.** Si el usuario dice «rápido» o «sin investigar», basta su tema concreto con `tema.py` o `normas`.
- **Por tarea,** una skill de proceso como mucho (`spec`, `investigar` o `ux-craft`). Una skill ya cargada en la conversación no se vuelve a cargar.

## `investigar`: el agente como investigador

El usuario quiere saber cómo se suele solucionar algo, qué recomiendan NN/g, Apple, Material y GOV.UK, referencias que pueda abrir y qué se recomienda para su caso. Decide él.

- **Antes de recomendar,** estrategia del proyecto, guías y referentes capturados, aunque no lo pida: una recomendación sin leer nada sale genérica. Los hooks de `global/arnes.py` lo recuerdan y lo comprueban al terminar.
- **Una web, pantalla, hero o sección nueva** se entrega como investigación, no hecha. Se construye con `ux-craft` cuando lo pida después, o si dice «sin investigar».
- **No hace falta** en un ajuste menor, una duda técnica con respuesta clara o si pide rapidez. Si no se usa en una valoración relevante, se dice en una línea.
- **Nada de memoria se presenta como visto:** lo no capturado ni leído en esta sesión va marcado como criterio.

## Auditar una web entera

`capturas` → `ux-craft` (escáner y su «Pasada de UX completa») → temas con `tema.py` según el objetivo (captación: `conversion`, `claridad`, `slop`, `copy`, `premium`, `layout`, `micro` y `movil`; con catálogo, también `tiendas`) → el método de la skill de tema. Se entregan propuestas con antes y después (`variantes.mjs`, en `capturas`) y no se aplica nada hasta que el usuario elija.

## Lo ya decidido

- **Si el usuario pregunta algo, se investiga otra vez.** Sabe que hubo una decisión y por algo vuelve a preguntar: «ya está decidido» no es una respuesta. Un estudio viejo sirve de pista, no de conclusión.
- **Una decisión pasada es contexto con fecha, no una regla.** Se valora como una opción más. Si la recomendación la cambia, se dice en una línea.
- **Si pide un cambio, se hace,** aunque contradiga algo anterior. Lo que no menciona se queda como está.
- Siguen siendo límites la seguridad, lo legal y los datos reales.

## Consejos por tema (todas las skills y fuentes a la vez)

Ante cualquier pregunta o encargo de diseño, UX, interacción, movimiento, conversión, tienda, app o panel, **antes de responder o de escribir código**:

1. Elegir el tema o temas: `micro`, `movimiento`, `gestos`, `estados`, `velocidad`, `formularios`, `componentes`, `navegacion`, `movil`, `accesibilidad`, `claridad`, `layout`, `tipografia`, `color`, `profundidad`, `imagenes`, `copy`, `slop`, `premium`, `estilo`, `proceso`, `revisar`, `conversion`, `hero`, `cta`, `prueba-social`, `landing`, `precios`, `tiendas`, `busqueda-filtros`, `apps`, `onboarding`, `paywalls`, `retencion`, `producto-ia`, `paneles`, `tablas`, `dashboards`, `maya` (qué cubre cada uno: `python3 ~/.claude/skills/global/tema.py temas`).
2. `python3 ~/.claude/skills/global/tema.py <tema> [<tema>…]` junta los consejos de ese tema de **todas** las skills, guías de autores, anexos y skills de Emil, y dice qué partes leer.
3. **Leer cada parte entera con Read** (sin `offset` ni `limit`), también si solo se pregunta «¿qué harías?». En la respuesta, decir qué temas se leyeron.

Pregunta concreta → su tema concreto («¿qué texto pongo en la hero?» → `hero` y `copy`). Encargo amplio → el tema paraguas y los transversales que toquen («mejora la conversión» → `conversion`; «mejora las microinteracciones» → `micro`). Esto sustituye a leer secciones sueltas de skills y fuentes; las skills siguen dando su método (revisión, tabla de cobertura) y la de Emil de la tarea, su procedimiento. Lo que manda sigue igual: proyecto > evidencia (`normas`, `nng`) > consejos.

@~/.claude/skills/global/emil.md
