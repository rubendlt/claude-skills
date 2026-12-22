---
name: equipos-producto
description: >-
  Lo que cuentan en vídeo los equipos de diseño e ingeniería de Linear, Notion, Stripe, Apple y Vercel: producto con
  opinión, microdetalles de menús, listas y tooltips, velocidad (sync local), cuándo animar, temas de color derivados,
  web de marketing de Stripe (bento, prueba con un dato propio, movimiento sutil), cultura de calidad (arreglos semanales,
  cero bugs, «walk the store», retrasar si no está pulido), design engineering y diseñar con IA sin bajar el listón.
  También Google (Material Design): principios de un sistema, acción principal destacada y accesibilidad universal.
  Ampliada el 05/12/2026 con entrevistas de Lenny's Podcast (Katie Dill, Karri Saarinen, Bob Baxley, Julie Zhuo, Rahul
  Vohra, Jessica Hische, Guillermo Rauch), 10 charlas de Config 2026 (OpenAI, Anthropic, Notion, Spotify, Instagram,
  Plaid, Figma, T-Mobile, Stripe) y el ensayo de Rauno Freiberg: niveles de calidad, registro de fricción, principios que
  deciden, hacer cumplir el sistema de diseño, producto con IA, gestos, nombrar mecanismos, densidad, escritorio,
  accesibilidad que cambia a mitad de tarea, marca y confianza. No es una skill: alimenta a paneles, ux-craft (y web.md), premium, conversion, diseno-web, movimiento,
  apps-moviles.
---

# Equipos de producto: lo que cuentan Linear, Notion, Stripe, Apple, Vercel y Google

## Índice

- Cómo leerla
- 1. Producto con opinión: la herramienta enseña cómo trabajar
- 2. Microdetalles de interacción
- 3. Velocidad: que nunca haya pantalla de carga
- 4. Movimiento: poco y con propósito
- 5. Color y temas
- 6. Web de marketing (Stripe, web nueva de enero de 2026)
- 7. Cultura de calidad
- 8. Diseñar con IA
- 9. Sistemas de diseño y accesibilidad (Google, Material Design)
- 10. Producto con IA
- 11. Interacción: gestos y mecanismos con nombre
- 12. Densidad, plataformas y casos límite
- 13. Marca, emoción y confianza
- Fuentes

Qué leer según el trabajo: panel o app de trabajo, §§ 1–4, 9 y 12; web de captación, §§ 4 y 6 (y `fuentes/ycreview/guia.md` §§ 6–7).

Consejos de **12 vídeos** en los que hablan los propios diseñadores e ingenieros, leídos por subtítulos el 28/11/2026 y **agrupados por problema**. Las claves entre corchetes remiten a la tabla de fuentes del final.

**Ampliación del 05/12/2026:** 8 entrevistas de Lenny's Podcast leídas por transcripción, 10 charlas de Config 2026 leídas por subtítulos y el ensayo de interacción de Rauno Freiberg (Vercel). Van como puntos nuevos en § 7 y § 8 y en las secciones 10 a 13. Las revisiones de webs de Y Combinator tienen su propia guía: `fuentes/ycreview/guia.md`.

## Cómo leerla

- **Es criterio de gente con mucha práctica, no evidencia.** Nadie aporta tests; Stripe es la excepción en dos puntos (acordeón frente a bento, probado con usuarios). Por debajo de `nng` y `normas`.
- **Linear y Notion hacen herramientas de trabajo diario** para expertos. Lo que vale para ellos (densidad, teclado, cero animación) vale para un panel o un ERP, no para una web de captación.
- **Los vídeos de Enrico Tartarotti** mezclan narración del presentador con lo que dice el equipo. Aquí solo va lo que dice el equipo o lo que el presentador enseña en pantalla.
- Los nombres propios salen de subtítulos automáticos y alguno puede estar mal escrito.
- Los principios de Apple de la WWDC26 ya están en `fuentes/apple/guia.md` § 16; aquí no se repiten.

---

## 1. Producto con opinión: la herramienta enseña cómo trabajar

- **Lo que quieres que se use poco, ponlo un nivel más hondo.** Muchos piden fecha límite en las incidencias; Linear cree que priorizar por fechas empeora el trabajo, así que el campo existe pero va en un submenú y solo se ve si tiene valor. Resultado: se usan menos fechas y hay menos presión [LIN].
- **Un solo responsable por cosa:** una persona asignada por incidencia, un líder por proyecto. Lo piden mucho y Linear dice que no [LIN].
- **El tamaño del campo decide cuánto se escribe.** La actualización de proyecto es un campo pequeño, como un comentario, porque la van a leer muchos; sin plantillas, para que se escriba solo lo que no se puede sacar de los datos. Se le suma un selector de salud (en plazo / en riesgo / fuera de plazo) para que un jefe con cien proyectos vea dónde mirar [LIN].
- **Hablar mucho con clientes y aun así tener criterio propio** sobre cómo debería ser el trabajo. Construir lo que te piden da una herramienta genérica [LIN].
- **Las herramientas de seguimiento se hacían para el jefe**, para que los demás le reporten. Linear le dio la vuelta: «el gestor de incidencias que vas a disfrutar usando», pensado para quien hace el trabajo [LIN].
- **Un juguete pequeño cabe en una herramienta seria si no roba tiempo.** Al vaciar la bandeja (con más de cinco avisos) sale un juego de la serpiente, hecho muy difícil para perder rápido y volver al trabajo, sin «otra partida» [LIN].
- **Hecho para alguien, no plataforma configurable:** Linear se presentó como «gestor de incidencias» a propósito, porque esa palabra la entienden los desarrolladores y filtra al público que no es el suyo. Otros pueden usarlo (legal, en una revisión), pero no se diseña para ellos [LQ].
- **La intuición se entrena, no es magia:** es experiencia acumulada. Antes de construir, preguntaban a gente del sector «¿qué haces?, ¿qué problemas tienes?», no «¿qué quieres?», y usaban las respuestas para comprobar su intuición, no para hacer una lista [LQ].
- **Al crecer, no cambiarlo todo:** el éxito viene de algo que ya hacías; primero ver qué funcionó [LQ].
- **En herramientas de trabajo hay inercia para cambiar:** hay que ser mucho mejor que lo que ya usan, no un poco [LQ].
- **Pocos bloques genéricos** (lista, tabla, tablero, enlace) con los que cada usuario monta lo suyo [NOT].
- **Unir conceptos que hacen lo mismo:** en Notion Mail, destacado, fijado, bandera, etiqueta y carpeta pasan a ser una etiqueta personalizable, y las vistas se construyen sobre ella [NOT].
- **Palabra sencilla salvo que el concepto sea nuevo de verdad:** «base de datos» y no «tabla», porque no se comporta como una [NOT].
- **Diseñar por niveles de usuario, no para la media:** residentes (60–70 %, solo quieren usarlo), jardineros, constructores y arquitectos. Lo avanzado se descubre poco a poco [NOT].
- **Cerrar lo abierto alrededor del uso real:** un cuadro de texto libre «para hacer de todo» con el correo no se entendía; como casi todos lo usaban para etiquetar, pasó a ser «etiquetado automático» con sugerencias y botones, sin escribir instrucciones [NOT].
- **Diseñar para ti si eres usuario:** la letra por defecto de Notion Mail es pequeña y compacta porque se hizo para fundadores que despachan mucho correo; usarlo a diario evita esperar a encuestas [NOT].
- **Tirar prototipos aunque lleven meses:** el correo tipo chat y el correo como base de datos se descartaron porque distraían de las acciones principales [NOT].
- **Filas de ejemplo en una base de datos vacía:** cinco filas de muestra explican qué es una tabla mejor que una sola. Decisión discutida dentro del equipo [NOT].

## 2. Microdetalles de interacción

- **Un menú tiene entre 100 y 200 detalles.** Si están bien, nadie los nota; lo que se nota es que alguien se preocupó [NOT]. Linear dedica de media hora a una hora a perfeccionar una sola animación de menú, y lo multiplica por miles: cada usuario nota uno o dos, y basta [LIN].
- **Selector de etiquetas (Linear):** se abre con el foco en el buscador para filtrar escribiendo y moverse con flechas; las etiquetas elegidas van agrupadas arriba, **pero al marcar una no salta arriba** mientras el menú está abierto (habría que buscarla otra vez para desmarcarla). Se reagrupa al cerrar y volver a abrir. Igual al desmarcar [LIN].
- **Todo icono tiene tooltip**, y el retardo depende de la información: lento en general, casi inmediato en los iconos de la barra lateral, que se usan a diario. Tras el primero, los vecinos salen al instante, como en el sistema operativo [LIN].
- **Menús que nacen del disparador:** si el menú se abre hacia abajo y a la izquierda, la animación también [LIN]. Triángulo de tolerancia en submenús, calculado entre el puntero y las esquinas del submenú [LIN, NOT].
- **Pistas de lo que se puede hacer:** la barra lateral enseña que se puede arrastrar para cambiar el ancho, que se cierra con clic y su atajo; el icono de plegar se anima para reflejar el estado [LIN].
- **Flechas coherentes con el ratón (Notion):** la lista se desplaza sola dejando margen abajo, mantener la tecla repite, no da la vuelta al llegar al final, y si pasas el ratón y luego pulsas una flecha, sigue desde donde está el ratón. Qué cierra Escape (¿solo el submenú o los dos?) es una de las decisiones que hay que tomar a propósito; Notion la plantea como pregunta, no da la respuesta [NOT].
- **Casillas con zona de clic mayor que lo que se ve**, porque son un objetivo pequeño y la gente falla por poco [NOT].
- **Radios que cambian con el estado de la fila:** si el correo está abierto, elegido o con el ratón encima, las esquinas se ajustan para encajar con la fila de al lado [NOT].
- **Números tabulares en listas numeradas** para que 1…10 no bailen, y el inicio del texto alineado en todos los tipos de lista [NOT].
- **Sangría con Tab y Mayús+Tab definida al milímetro:** no se puede saltar un nivel vacío; Mayús+Tab en el primer nivel quita la viñeta [NOT].
- **Iconos alineados entre sí** aunque la página muestre cosas muy distintas [NOT].
- **De lista de reunión a tareas:** en un documento, una lista de puntos se convierte en incidencias de un golpe [LIN].

## 3. Velocidad: que nunca haya pantalla de carga

- **Linear guarda una copia del espacio de trabajo en el navegador** (motor de sincronización): al hacer clic los datos ya están; los cambios se mandan al servidor en segundo plano y de ahí al resto del equipo. El cofundador pasó meses construyéndolo antes que nada [LIN].
- **«Si la tinta saliera un segundo después de escribir, el bolígrafo no serviría.»** En herramientas diarias la inmediatez es la calidad [LIN].
- **Unas pocas bases bien puestas pesan tanto como los mil detalles:** la sincronización y que todas las acciones (botón, menú, teclado) pasen por el mismo sistema hacen el producto coherente [LIN].

## 4. Movimiento: poco y con propósito

- **Animar solo lo que explica algo:** al arrastrar una incidencia a otro estado, la animación enseña adónde va. «Si animas todo, la interfaz parece un árbol de Navidad»; animar poco hace que lo animado destaque [LIN].
- **Contención en marketing también:** ¿apoya el mensaje o solo roba atención? ¿Se entiende lo que hacéis solo con lo visual? [VER]
- **Afinar hasta que sea sutil:** las tarjetas animadas de Stripe pasaron por versiones con demasiadas líneas, demasiado pocas y una bola demasiado rápida. El movimiento da presencia y dice que se puede pulsar; si se pasa, molesta [STW].
- **Cada animación comunica algo concreto:** las de métricas no son un gráfico de datos sino sensación de continuidad, y cambian con la hora del día [STW].
- **Prototipar el movimiento en el navegador, no en Figma:** una curva en Figma se siente distinta en Chrome o Safari [VER]. Para animaciones complejas, una página de pruebas con controles para que el diseñador ajuste solo [VER].

## 5. Color y temas

- **Temas desde 3 variables** (acento, fondo y contraste) de las que se derivan unos 80–90 colores con máscaras; antes cada tema necesitaba 98 variables a mano. Da libertad sin dejar que el usuario lo haga feo [LIN].
- **El color, al final del rediseño:** Linear lo aplazó hasta que todas las piezas encajaban, y para el pulido se hicieron en un día un editor de tema a medida [LID].
- **Activo de marca con una herramienta de parámetros:** la ola de Stripe se afinó con controles de desenfoque, grano, escala, giro, textura, color y movimiento, con estados guardables; antes, decidir la intención (vibrante o apagada, plana u objeto, monocroma o arcoíris) [STW].
- **Probar en contexto cuanto antes:** lo que funciona en un tablero cambia con la tipografía y los logos encima. Empezar con estáticos y llegar a 5 variantes antes de programar [STW].

## 6. Web de marketing (Stripe, web nueva de enero de 2026)

- **La web es tu manifiesto:** dice quién eres y qué cuidas también con colores, tipografía y qué detalles pules [STW].
- **Rehacer el relato cuando cambia el negocio,** no solo cuando el diseño envejece. La web vieja creció sección sobre sección y perdió la historia [STW].
- **Prueba de confianza con un dato que solo tú puedes dar:** un contador en vivo del porcentaje del PIB mundial que pasa por Stripe, junto a logos [STW].
- **Enseñar en vez de explicar:** bento de seis productos con muy poco texto. El acordeón se probó con usuarios y costaba digerirlo porque pide un esfuerzo; «la mayoría no hace clic en pestañas», resume el entrevistador y Dill lo confirma. Todo en una pantalla era demasiado texto; sección tras sección, demasiado scroll [STW].
- **Ampliar en una capa sin salir de la página** para dar más detalle a quien navega «recostado» [STW].
- **Pausas para quien baja rápido:** imágenes de clientes hechas a medida que hacen detenerse, como un estribillo [STW].
- **El texto manda:** «el diseño web es un 90 % texto»; relato coherente entre páginas, trabajado con marketing [VER].
- **Bloques componibles sobre un CMS** (20–30 tipos) para montar una página de campaña en minutos sin diseñar de cero, y que se puedan encender y apagar [VER].
- **Coherencia entre web, registro, primer uso y panel:** que no parezcan dos mitades distintas [VER].

## 7. Cultura de calidad

- **Usar tu propio producto a diario:** Linear, Notion y Figma lo comparten. Linear al principio solo tenía las funciones que el equipo necesitaba para construir Linear [LIN, NOT].
- **Un arreglo de calidad por ingeniero y semana**, desde hace unos dos años: al principio cuesta encontrarlos; entrena el ojo. Los arreglos pequeños se celebran igual que lo nuevo: «si la base no funciona cada día, ¿para qué construyes cosas nuevas?» [LIN].
- **Cero bugs: cada bug arreglado en 7 días como mucho** [LCF].
- **La calidad no sale en un panel:** se mide por señales (que la gente hable de ella, que lleguen clientes por recomendación). Primero tienen que creerla los fundadores, luego contratar a quien la cuide y no montar equipos premiados solo por velocidad o métricas [LQ].
- **Valores que salen de lo que ya se hace,** contados como historia de la empresa, no inventados en una sala; si al presentarlos nadie se sorprende, están bien [LQ].
- **Mejor tarde y bien que a tiempo y a medias:** «nadie está esperando funciones nuevas» [LIN]. Stripe retrasó la web de diciembre a enero porque cuatro animaciones se sentían torpes [STW].
- **Calidad no es perfección:** betas internas o limitadas sí; lo que sale a todos cumple el estándar [LCF]. Stripe lo llama *producto mínimo viable de calidad* [STW].
- **«Walk the store»:** todos usan el producto como clientes buscando callejones sin salida; los fundadores lo hacen cada viernes delante de la empresa. Más un marcador rojo / amarillo / verde de los recorridos esenciales [STW].
- **No aceptar el «bastante bien»:** «es muy fácil aceptar lo suficiente»; decidido así cada día, el total es mediocre [STW].
- **Prototipar, no presentar:** probar la solución como un usuario, sin la explicación [STW]. Explorar en código lo que Figma no captura: menús, foco, teclado, scroll [NOT]. Para un problema difícil, Linear construyó 5 direcciones y las probó; la posición de un botón se probó en producción con el equipo [LIN].
- **No sustituir el criterio por métricas:** «cambiamos el propósito por métricas», de «¿se siente bien?» a «¿convierte?» [LCF].
- **Equipos pequeños sin entregas de mano en mano;** el boceto inicial está abierto a debate entre diseño e ingeniería [LCF, VER].
- **Crítica continua** en canales abiertos con trabajo a medias, sin esperar a la reunión [VER].
- **Qué significa calidad para tu producto:** definirlo en voz alta; nada aleatorio; si todo sale demasiado fácil, desconfiar [A18].
- **Enseñar descubriendo, no con flechas ni tooltips** de bienvenida: se recuerda lo que uno descubre [A18].
- **Exagerar para discutir un detalle:** dibujar una caricatura de lo que molesta para que el resto lo vea [A18].
- **Niveles de calidad:** 1) funciona y cumple su trabajo; 2) sin errores y redondo; 3 a 5) supera lo que el usuario esperaba. El listón lo marca lo que espera el usuario, no el equipo: sin competencia basta el nivel 1; con competencia deciden «la costura del asiento y el sonido de la puerta» [KDL 11:39].
- **La calidad se degrada sola:** lo que salió pulido empeora con lo que se lanza después («si renuevas una habitación, las demás parecen peores»); repasar el recorrido entero cada cierto tiempo, no solo la pieza nueva [KDL 33:16].
- **Registro de fricción con plantilla:** recorrer el producto como un cliente desde la búsqueda en Google (web, documentación, panel); por cada momento, captura y etiqueta (buen detalle / a arreglar / urgente); al final, nota de utilidad, usabilidad, deseabilidad y «sorprendentemente bueno». Ingeniería, producto y diseño lo hacen juntos y las notas se calibran en una revisión de calidad [KDL 35:20, 44:44]. Hoy son 17 recorridos esenciales revisados cada trimestre con marcador público, un correo de fallos al que escribe cualquiera y gente de ventas que recorre otros productos y manda su registro: la mirada sin contexto (`ycreview` [KDY]).
- **Un editor que dice «casi, pero no»:** alguien que ve cómo encajan las piezas y quita lo que sobra (Brian Chesky en Airbnb, el director en The Economist). Lo difícil es decir «aún no» a un equipo que se ha dejado la piel [KDL 31:19].
- **Visión de 11 estrellas antes de recortar:** dibujar la versión ideal del recorrido completo para apuntar lejos; el miedo a las ideas grandes lleva a mejoras pequeñas y medibles que no mejoran el conjunto [KDL 1:07:50].
- **Lanzar por fases:** primera semana en producción visible solo para el equipo; después beta para quien se apunte, avisando de que no está acabado; el pulido antes de abrirlo a todos, con el fundador probando estados y pudiendo retrasar unos días [KSL 08:43].
- **Cada consulta a soporte es un fallo de diseño:** en Stripe escribían porque no sabían en qué estado estaba una factura; el botón era bonito pero poco claro. Al arreglarlo bajaron los contactos [KDL 48:43].

## 8. Diseñar con IA

- **Qué no hacer importa más que hacerlo rápido** cuando construir es instantáneo; fijar criterios de éxito antes de construir [LID].
- **La IA para ver más variantes, no para bajar el listón;** alguien con criterio hace de jardinero y poda [STD]. «No sustituye al oficio ni al gusto»: cada imagen generada se revisó píxel a píxel [STW].
- **Prototipos con componentes reales:** Stripe tiene una herramienta interna con la estructura del panel y un asistente [STD].
- **Revisar textos con una skill que cita tus normas:** el asistente de redacción de Stripe lee sus estándares, lista fallos y propone el cambio en el código; lo revisa una persona [STD].
- **Cambios de un agente explicados por intención, no por archivo:** Linear agrupa los cambios de código en secciones temáticas resumidas por un modelo, y enseña el tamaño que importa (sin tests ni archivos generados) con un icono que dice que no es el total [LIN].
- **Hacer cumplir el sistema, también a los agentes:** de lo ignorable (documentación, avisos) a lo inevitable: lint y *ratchet*, un contador de usos de lo obsoleto que solo puede bajar y bloquea la PR. Los agentes esquivan reglas (Notion los pilló metiendo estilos por `ref`): que el camino correcto sea el fácil. Para cambios masivos, regresión visual automática, porque los agentes fallan en lo perceptivo (comparar colores, ver cómo está dibujado un icono). Color: los mismos tokens en cada paleta y una versión translúcida de cada color opaco, porque los colores del usuario se superponen en orden impredecible [NDS 5:18–17:29].
- **Sistema de diseño preparado para agentes:** en Cash App lo determinista lo monta un agente con componentes reales y el diseñador revisa; lo creativo va fuera del sistema; prototipos con datos reales (`fuentes/mobbin/guia.md` § 1).
- **El nombre del efecto cambia lo que genera la IA:** un diseñador de Vercel consiguió en v0 la animación que buscaba pidiendo «turbulence» [RAU 26:49]. Ver § 11, «no puedes pedir lo que no sabes nombrar».
- **«No esperes que la máquina de promedios produzca otra cosa que promedios»** [OAI 18:24]. El tiempo que ahorra la IA, a la marca: la «shadcnificación» deja webs bien hechas e idénticas; la animación de tirar para recargar de Claude Code podía ser un spinner y no lo es [FIG 11:38, 16:43].

## 9. Sistemas de diseño y accesibilidad (Google, Material Design)

- **Una acción principal destacada y rara:** el botón flotante (FAB) nació porque las maquetas en blanco «necesitaban un punto focal» y porque en la barra de Android todos los iconos pesaban igual aunque hicieran cosas muy distintas. Se saca la acción clave a una esquina, con color de acento, y se hace escasa: «no cinco círculos por pantalla» [GMS].
- **Desviarse con propósito** («deviate with purpose»): salir del sistema vale si sabes qué efecto tiene en el usuario. En ~1.000 revisiones de diseño, la pregunta siempre vuelve al usuario: qué espera de la marca, de la plataforma y del producto [GMS].
- **Componentes en código o no se adopta:** los ingenieros usan lo que ya está programado y rechazan un diseño sin código detrás [GMS]. Si el componente trae de serie contraste, rejilla y tamaño táctil, el equipo de producto no tiene que elegir entre accesibilidad y la siguiente función [GMS].
- **Accesibilidad universal:** la discapacidad puede ser permanente, temporal o de situación (reflejo del sol en el móvil); diseñar para el extremo ayuda a todos. Nada de una «versión accesible» aparte: las mismas tareas para todos, por caminos distintos [GMS].
- **Botón cerca del borde:** un usuario ciego con lector de pantalla llega al borde con un gesto, así que la acción en la esquina se encuentra rápido [GMS].
- **Los principios salen del trabajo, no al revés:** no son lo que te gustaría que fuera el sistema sino lo que ya está dentro; «Material» y «el movimiento da significado» aparecieron a mitad del proyecto. El nombre «theming» lo pusieron los socios que lo probaban [GMF].
- **Ejemplos = vocabulario, principios = gramática:** los diseñadores miran ejemplos primero (enseñar ejemplos que se vean bien y lleven el principio dentro), pero sin principios copian lo obvio y se pierden los matices. Principios cortos y fáciles de recordar; sirven para saber si algo nuevo amplía el sistema o lo cambia [GMF].
- **Documentar saca el sistema de una sola cabeza;** al escribirlo aparece lo que no estaba resuelto y en qué no está de acuerdo el equipo, y eso es bueno [GMF].
- **Cifras de Google sin verificar:** B&H +700 % de ventas, Trello +42 % de tableros por sesión tras pasar a Material [GMS]. Son de la propia charla, sin método.

*Revisión:* las 12 transcripciones las leyó Claude (Opus) enteras el 28/11/2026 y contrastó cada punto; los primeros extractos de 8 de ellas los había hecho un subagente.

---

## 10. Producto con IA

- **Que la IA diga lo que puede hacer:** los conectores de Claude estaban a 3 o 4 clics y solo el 1 o 2 % los encontraba en el momento útil, mientras la gente le pedía «mira mi calendario». Se resolvió con el asistente ofreciéndolos en el chat: «la gente espera que la IA le diga lo que puede hacer». Si algo no se adopta, quizá no es la interfaz sino ese hueco [ANT 11:26].
- **El lenguaje es diseño:** el prompt para importar memorias sonaba a carta de exigencia y el modelo lo leía como un intento de saltarse las reglas; reescrito como «me cambio de servicio y exporto mis datos», y luego como lista de pasos, funcionó mucho mejor [ANT 6:21].
- **Nombrar por el modelo mental:** «agent mode» pasó a «Cowork» porque los usuarios no querían gestionar agentes sino sentirse más capaces. Principio del equipo: ¿he dejado sitio a la persona? Diseñar contra lo adictivo y evaluar contra la complacencia [ANT 14:28, 21:35].
- **Dónde va el agente, los esperas, el prompt de sistema y la confianza:** Amplitude y la app de becas en `fuentes/timgabe/references/producto-ia.md`; Ryo Lu, Koomen y Magic Patterns en `fuentes/ycreview/guia.md` § 8.

## 11. Interacción: gestos y mecanismos con nombre

Del ensayo de Rauno Freiberg [RAF], salvo donde se indica.
- **Acción durante el gesto o al soltar:** lo ligero (mostrar una capa, un buscador) se dispara durante el gesto al pasar cierta distancia; lo destructivo (cerrar una app) solo al soltar, aunque ya se haya pasado el umbral, para poder arrepentirse a medio camino.
- **Respuesta desde el primer píxel:** al pellizcar una tarjeta, la escala sigue al dedo desde el principio y solo se anima al pasar el umbral; un salto de 0 a 1 no avisa de que se puede pellizcar.
- **Mirar sin comprometerse:** la pantalla de al lado no se fija hasta soltar, aunque ya se vea entera; se puede echar un vistazo y volver cambiando de dirección.
- **El origen dice de dónde viene:** Spotify se abre desde su icono si está a la vista; si no, entra por la derecha, su sitio en el multitarea. El reloj sale siempre de la isla porque solo hay uno.
- **El dedo tapa lo que toca:** si se sale del slider mientras arrastra, el arrastre sigue; lo que queda bajo el dedo se enseña fuera de él (la lupa del cursor, la tecla ampliada).
- **Ocultar lo sensible en el multitarea:** banca y salud desenfocan su contenido en la miniatura.
- **«No puedes pedir lo que no sabes nombrar»** [MUT]: método ver → notar → nombrar → enlazar con su linaje → robar. *Estado oculto en un píxel:* el punto de «sin guardar», «editado» en el título, el cursor con una colita que avisa de que lo siguiente saldrá en negrita (*cursor affinity*) [MUT 4:14]. *Perdonar la imprecisión:* el teclado agranda sin que se vea la zona de la letra probable; ampliar la zona de clic rellenando huecos y márgenes; imanes y snapping; «nunca hagas que el usuario absorba la imprecisión» [MUT 9:20]. *Revelar acciones en el momento:* @ para sustantivos, / para verbos; el mismo gesto girado 90° sobre el contenedor es otro patrón (deslizar una fila ↔ tirar para recargar) [MUT 12:23].
- **No hay decisión neutra:** el usuario da por hecho que todo es intencionado; una silla normal dice «app estándar», una rara sin motivo cae en el valle inquietante de las decisiones, rara a propósito engancha. En Codex, el cursor que podía ir sin más de A a B lleva brillo y personalidad, ajustados con un simulador de trayectorias [OAI 2:12, 12:17].

## 12. Densidad, plataformas y casos límite

- **Cinco densidades** [STR]: Patrick Collison enseñó el terminal de Bloomberg («¿por qué no se parece más a esto?»). Visual (píxeles), informativa (datos por tinta, Tufte), de significado (reordenar sin añadir nada, con la Gestalt), temporal, y de valor = valor ÷ (tiempo × espacio), «valor por segundo por píxel». Depende de quién mira: un electrocardiograma es poco denso en píxeles y vital para un médico. Cuando piden «más denso»: ¿más información, más significado reordenando, menos tiempo o menos espacio? [STR 4:12–20:40]
- **Empezar simple y que la complejidad sea opcional:** Tableau se abre como una cabina de nave espacial, bien para analistas; para usuarios de negocio, ThoughtSpot abría simple y cada uno activaba la potencia que quería. Lo que necesita documentación es un fallo [BAX 40:46].
- **Probar con textos de longitudes distintas antes de lanzar:** los hilos de comentarios de Linear iban bien en la demo; con mensajes largos las animaciones daban tirones y el scroll fallaba, y retrasaron el lanzamiento [KSL 34:27].
- **El escritorio no es una pantalla grande** [SPO]: la app vive junto a Figma o Excel. Un tercio ya controlaba la música con teclas multimedia para no interrumpir su trabajo, así que el «picture-in-picture» de móvil pasó a ser una ventana redimensionable: a tamaño grande, controles solo al pasar el ratón; en pequeño, lo esencial. El feed vertical se adaptó como modo de paso, con metadatos y control por teclado. «Coherencia no es lanzar lo mismo en todas las plataformas»; «la traducción se automatiza, el criterio de plataforma no» [SPO 8:18–17:30].
- **Un nombre largo que oculta el identificador** [IGM]: en la lista de quién vio tu historia, Instagram mostraba el nombre visible (admite mayúsculas y emojis) y las cuentas de spam subían arriba: un arreglo de detalle que era de seguridad. En Twitter, un nombre visible largo empuja fuera el @usuario según el tamaño de letra y de pantalla y se presta a suplantaciones. Preguntas: ¿qué invierte la gente en esto (identidad, sustento)? ¿Qué pasa a ×1.000? [IGM 1:11, 13:19, 17:22]
- **Accesibilidad que cambia a mitad de tarea** [TMO]: en la misma comunidad sorda hay necesidades distintas y cambian a mitad de llamada → tres modos conmutables sin salir de la conversación. Modo oscuro no es invertir colores: parejas de texto y fondo que aguanten en ambos. Probando el prototipo vieron que quien escribe se agota y quien oye solo oye silencio → respuestas rápidas de un toque («uso reconocimiento de voz, ten paciencia»). «Trata los bordes de tu público como si fueran el centro» [TMO 8:32–18:37].
- **Juguetes, no gamificación:** puntos y medallas no hacen divertida una app; un juguete sí, porque invita a explorar sin objetivo y sorprende. El campo de fecha de Superhuman entiende «2d», «en una quincena y un día», «8 am en Tokio» o «nunca» (responde con un emoji encogiéndose de hombros) [VOH 1:02:32].

## 13. Marca, emoción y confianza

- **Lo bonito da confianza:** si se nota el cuidado en lo que ves, supones que también está en lo que no ves, también en un producto financiero B2B; además atrae a gente que quiere trabajar donde se cuida el oficio [KDL 24:00].
- **La landing es el embalaje:** como la caja de Apple, fija lo que esperas antes de usar el producto; al principio, cuando nadie te conoce, es donde más rinde el diseño. El listón sube cuando una categoría madura: hoy un cliente de correo tiene que estar muy bien diseñado solo para que lo miren [KSL 25:41].
- **Elegir la emoción a propósito:** azul o rojo no es gusto, cada color provoca una respuesta; decidir primero qué tiene que sentir el usuario. Cada cosa que le exiges (entender un login) es un fallo nuestro [BAX 57:58].
- **Principios que deciden, no que adornan:** «claro, simple, bonito» no sirve porque nadie defendería lo contrario. Uno útil zanja debates: «que sea difícil hacer una presentación fea» (Keynote), «empezar simple y que el usuario elija entrar en la complejidad», «que todo parezca hecho por una sola mente» [BAX 38:20]. Una **columna vertebral**: una sola frase a la que se ajusta cada decisión (la de Peter Brook, «evocar mejor que ilustrar»), y ensayar pronto con público, porque las mismas decisiones caducan [OAI 9:15, 11:16].
- **Crítica con fase:** abrir diciendo en qué punto está el trabajo y qué se quiere validar (¿resuelve el problema?, ¿se usa con facilidad?); quien critica describe el problema antes de proponer; pedir opinión a cuatro públicos: diseñadores, el equipo, gente de fuera y clientes [ZHU 52:23].
- **Rediseñar una marca con fans:** conservar el color (con los ojos entornados, una marca se reconoce por él); enseñar el logo a gente que no lo conoce para cazar malas lecturas (en el de Jeni's, el apóstrofo hacía leer otra palabra); diseñar primero para usos reales como el avatar; una tipografía propia se copia peor que una gratuita [HIS 17:18].
- **El lenguaje de confianza de tu propio sector** [PLA]: Plaid toma de los billetes las tramas guilloché (nacieron contra la falsificación) y el grabado, que el público asocia con autenticidad, y las genera por código para que cada una sea única. «No es el recurso lo que crea confianza, sino cómo está hecho»: IA para conceptos, acabado a mano. Pactar por contrato con los artistas las reglas de uso de la IA [PLA 5:14–20:21].
- **Señales de que nadie lo revisó:** iconos de cerrar de tamaños distintos, dos chevrons diferentes en la misma app, dos barras de menú por meter una búsqueda con IA [FIG 4:31]. Más en `fuentes/ycreview/guia.md` § 6.

---

## Fuentes

| Clave | Vídeo | Canal | Id |
|---|---|---|---|
| LIN | The Ridiculous Engineering Of Boring Software (w. Linear Team) | Enrico Tartarotti | icRjQePEa_A |
| NOT | Behind The Scenes Of Notion's INSANE Design (w. Notion Team) | Enrico Tartarotti | b00sgRR_Vc0 |
| LCF | Config 2025: Crafting quality that endures (Karri Saarinen, Linear) | Figma | pCil7YNhNCU |
| LID | Protecting the Thinking Behind Great Design (Inside Linear's Design Team) | Designer Fund | 8wqZXOhuJUM |
| STD | Inside Stripe's Design Team: Moving Fast Without Sacrificing Quality | Designer Fund | JKc2J8Thkoo |
| STW | How Stripe Built Their New Website (Katie Dill) | Y Combinator | ypzNhwpmOD4 |
| A18 | WWDC18: The Qualities of Great Design | Apple Developer | RsbS5JWxFyk |
| A26 | WWDC26: Principles of great design (ya en `fuentes/apple/guia.md` § 16) | Apple Developer | Xa9L2yx_QH8 |
| LQ | Karri Saarinen (Linear) – Conversations on Quality, ep. 02 (subtítulos en inglés traducidos automáticamente) | Linear | R1bwdtQL5uU |
| GMF | Communicating Design Principles at Scale (Richard Fulcher, Material Design) | RETHINK | h2KVDul8jW8 |
| GMS | Material Design at Google (Rob Giampietro y Bethany Fong, 2016) | School of Visual Arts | 57-W-Cl59oY |
| VER | Vercel's Glenn Hitchcock & John Pham, design engineering (Dive Club ep. 46) | Dive Club | U9X2tgPYcNk |

**Ampliación del 05/12/2026** (Lenny's por transcripción del repositorio público `mpnikhil/lenny-rag-mcp`; Config por subtítulos):

| Clave | Fuente | Quién | Id o enlace |
|---|---|---|---|
| KDL | Lenny's Podcast: Building beautiful products | Katie Dill (jefa de diseño de Stripe) | lennysnewsletter.com/p/building-beautiful-products-with |
| KSL | Lenny's Podcast: Inside Linear | Karri Saarinen (CEO y diseñador de Linear) | lennysnewsletter.com/p/inside-linear-building-with-taste |
| BAX | Lenny's Podcast | Bob Baxley (ex jefe de diseño en Apple) | transcripts/Bob Baxley.txt |
| ZHU | Lenny's Podcast | Julie Zhuo (ex VP de diseño de Facebook) | transcripts/Julie Zhuo.txt |
| VOH | Lenny's Podcast | Rahul Vohra (CEO de Superhuman) | transcripts/Rahul Vohra.txt |
| HIS | Lenny's Podcast | Jessica Hische (tipógrafa) | transcripts/Jessica Hische.txt |
| RAU | Lenny's Podcast | Guillermo Rauch (CEO de Vercel) | transcripts/Guillermo Rauch.txt |
| RAF | Ensayo «Interaction design» | Rauno Freiberg (Vercel) | rauno.me/craft/interaction-design |
| STR | Config 2026: Dense by design | Matthew Ström-Awn (ex Stripe) | notTKhz8C2c |
| MUT | Config 2026: Invisible mechanisms | Johannes Mutter (interfacelineage.com) | 6Kxf4BJlA_s |
| SPO | Config 2026: Desktop after mobile | Giulio Fagiolini (Spotify escritorio) | J9ApkvWR3Pg |
| FIG | Config 2026: Don't forget the feeling | Luis Ouriach (Figma) | EgvWTCJj8YM |
| ANT | Config 2026: Writing for humans in an AI world | Chelsea Larsson (content design, Anthropic) | l5VRhrNeidY |
| NDS | Config 2026: Building Notion's design system | equipo de sistema de diseño de Notion | u7_Qof3AJ1g |
| PLA | Config 2026: Designing a trustworthy brand | Chris Warner (Plaid) | vnVAF8o4bwE |
| OAI | Config 2026: Be the director | Kim Beverett (OpenAI, 10 años en Apple) | lr7jom1NHzg |
| TMO | Config 2026: The edge case is everyone | Willie King (T-Mobile) y Lex Liley (Kettle) | fNELWD0bDn8 |
| IGM | Config 2026: Usernames on Instagram | Rose McManus (sistema de diseño de Instagram) | njz16gKVLFs |

Transcripciones de Lenny's: `https://github.com/mpnikhil/lenny-rag-mcp/blob/main/transcripts/<Nombre>.txt`. Descartada: la charla de Attio sobre modo oscuro (cWggqwauYXQ), casi toda opinión. La entrevista a Rich Fulcher del canal Google Design (8Jcim37Z-Cc) no tiene subtítulos.
