# Copy: marcas de IA en el texto de interfaz

Aplica además las reglas de **Feedback, copy y errores** de `SKILL.md` (mínimo texto, botones con verbo y objeto, errores que dicen cómo arreglarse, estados vacíos que enseñan). Aquí está lo que delata a un texto escrito por IA.

El copy delata tanto como el color. El problema de fondo es el mismo: frases gramaticalmente correctas que valdrían para cualquier producto. **Prueba rápida: si cambias el nombre del producto por el de un competidor y la frase sigue funcionando, es slop.**

## Vocabulario

**Inglés:** unlock, unleash, empower, elevate, supercharge, seamless(ly), effortless(ly), revolutionize, transform your, game-changer, next-level, cutting-edge, state-of-the-art, robust, leverage, streamline, harness, delve, tailored, all-in-one, built for (X) who (Y), "the X you'll love", "say goodbye to", "look no further", "take your X to the next level", "in today's fast-paced world".

**Español:** potencia, impulsa, desbloquea, transforma, revoluciona, eleva, "lleva tu X al siguiente nivel", "sin esfuerzo", "de forma sencilla/intuitiva", "todo en un solo lugar", "la mejor experiencia", "diseñado para ti", "descubre", "optimiza", "gestiona de forma eficiente", "olvídate de", "tu aliado", "a otro nivel", "experiencia única", "de manera fácil y rápida".

## Estructuras

- **Titular de dos frases paralelas:** "Build faster. Ship smarter." / "Entrena más. Piensa menos."
- **Tríadas:** "Rápido, seguro y escalable." Tres adjetivos o tres beneficios por reflejo.
- **"No es solo X, es Y":** "No es solo una app, es tu entrenador personal."
- **Pregunta retórica + respuesta:** "¿Cansado de...? Con X, ..."
- **Em dash para dramatizar:** "Tu progreso — sin límites." Sustituir por punto o dos puntos.
- **Descripciones de longitud idéntica** en cada card: todas de ~2 frases y ~15 palabras.
- **Saludo con emoji:** "Welcome back, John 👋", "¡Hola de nuevo! 🎉".
- **Microcopy genérico:** "Get started", "Learn more", "Oops! Something went wrong", "No data available", "Nothing here yet!".
- **Mayúsculas en cada palabra** (Title Case) en español, que no se usa así. En testimonios, además, Con Cada Palabra En Mayúscula y sin empresa parecen inventados (van Dijk, `fuentes/ycreview/guia.md` § 3).
- **Negritas al azar** en mitad de los párrafos, y negritas sobre lo negativo («prueba y error»): quien escanea se queda con eso (Danilevich, Dill, YC § 3).
- **Describirse con otro producto** («el Cursor del email», «ChatGPT para tu correo») o con conceptos inventados («progressive discovery») en vez de las palabras del usuario (Ryo Lu, YC § 1).
- **Titulares-etiqueta** («Top companies», «Los resultados hablan por sí solos») en vez del resultado con cifra (YC § 3).

## Qué hacer

1. **Decir algo que solo este producto puede decir.** Con datos: nombres reales de clases, horarios, cifras reales, el nombre del sitio. "Reserva tu plaza en HIIT de las 18:00" en vez de "Potencia tu entrenamiento".
2. **Botones, errores y estados vacíos con las reglas de `SKILL.md`.** Ejemplos: "Reservar clase" en vez de "Continuar"; "No hay conexión. Tus cambios se guardarán cuando vuelvas a tenerla." en vez de "Oops! Algo salió mal"; "Aún no has reservado ninguna clase esta semana. Ver horario →" en vez de "Nothing here yet!".
3. **Sentence case** en español para títulos y botones.
4. **Ritmo variado:** no todas las descripciones con la misma longitud y estructura.
5. **Si no hay datos reales para escribir algo específico**, deja un texto sobrio y descriptivo y señálalo como pendiente. Es mejor "Clases" que "Descubre clases que transformarán tu rutina".
6. **Ante la duda, borra en vez de reformular.** Un subtítulo genérico no se arregla reescribiéndolo mejor: se quita.
7. **Cuatro cambios pequeños (Apple, WWDC25; `fuentes/apple/guia.md` § 21):** fuera «simplemente», «rápidamente», «fácilmente», que dan por hecho el contexto del usuario; fuera «¡Ups!», «Lo sentimos» y la exclamación cuando algo va mal; juntar título y cuerpo que dicen lo mismo («Pedido retrasado 10 minutos»); y el porqué delante: «Para recibir avisos de tu reserva, añade tu teléfono».
8. **Lista de términos** del proyecto (palabra que se usa · las que no · definición), botones incluidos, para que una misma acción tenga siempre el mismo nombre (Apple, WWDC25).
9. **Alertas:** el título pregunta nombrando el objeto y los botones se entienden solos: «¿Cancelar suscripción Platinum?» → «Cancelar suscripción» / «Mantener suscripción». Ojo con «Cancelar» cuando la acción es cancelar algo (Apple, WWDC22).
10. **Tono según el momento sin perder la voz:** en un aviso serio, claridad al máximo con las cifras exactas; en un logro, más cercanía y ahí sí una exclamación (Apple, WWDC24). Leerlo en voz alta.
11. **Nombres de funciones y etiquetas (Apple, WWDC26; `fuentes/apple/guia.md` § 24):** que encaje con los nombres de alrededor, que prometa lo que da y que aguante traducido. Donde hay dinero o confianza, la palabra estándar gana a la ingeniosa («Saldo», no «Poder de gasto», que además juzga cuando es bajo); planes con nombre creativo obligan a explicarlos. Nombrar lo que hace por la persona, no la tecnología («Diálogo mejorado», no «Aislar voces»). Prueba: meterlo en una frase dicha a un amigo.
13. **Inclusión en textos y datos (Apple, WWDC21; `fuentes/apple/guia.md` § 47):** ejemplos y capturas con nombres, fiestas y comidas variadas, no los primeros que vienen a la cabeza; «miembro de la familia» y no «padre/madre/hijo»; nada de «locamente rápido»; un solo campo «nombre completo» que acepte guiones, tildes y cualquier longitud, más «¿cómo quieres que te llamemos?»; género solo si hace falta, con opción propia y editable. Etiquetas de lector de pantalla con la función («Ajustes de la cuenta»), no la forma («engranaje»).
12. **Alertas que sobran (Apple, WWDC17; § 33):** no para ajustes, elección múltiple, códigos de error ni para arreglar lo prevenible (las reglas de contraseña van en el formulario). Si ocupa casi toda la pantalla, no es una alerta. Responde qué pasó, por qué lo ves y cómo seguir, y nombra el archivo o la cosa concreta.

## Lo que no se toca sin preguntar

Textos legales, precios, nombres de planes y productos, textos de marca aprobados (claims, eslóganes registrados) y cualquier copy que el usuario haya escrito a mano de forma evidente.
