---
name: apps-moviles
description: >-
  Criterio de producto y diseño para apps móviles de consumo (Expo/React Native, iOS, Android): onboarding y primera
  sesión, retención y hábito, gamificación y rachas, paywalls y monetización, baja de la suscripción, navegación
  inferior y ergonomía del pulgar, interacción y confianza (deshacer, feedback), estados vacío/carga/error y producto
  con IA. USAR al diseñar o revisar una app o un flujo (alta, permisos, home, paywall, perfil, cancelar suscripción),
  al decidir cómo retener o cobrar o al montar la navegación móvil; también en preguntas cortas (leer solo la
  sección). No: webs sin cuentas (conversion, diseno-web), paneles y tablas (paneles), web que deba sentirse nativa
  (mobile-native).
argument-hint: "[app, flujo o pantalla]"
---

# Apps móviles: valor rápido, hábito sin trampas, todo al alcance del pulgar

Criterio de diseñadores, **no evidencia**. Manda el proyecto, y en medidas y componentes manda la norma (`normas`: Apple y Material comparadas). Cada consejo lleva su autor; guías completas en `~/.claude/skills/fuentes/<autor>/guia.md` (Gabe tiene temas sueltos en `fuentes/timgabe/references/`). «RevenueCat» y «growth.design» remiten a `fuentes/growthdesign/guia.md`; «YC», a `fuentes/ycreview/guia.md`.

## 1. Onboarding y primera sesión

- **La primera sesión es todo el juego:** el 77 % se va en 3 días y la mayoría de pruebas empiezan el día de instalación (Gabe, datos citados). El 55 % de las cancelaciones de pruebas de 3 días se hace el mismo día 0 (RevenueCat 2026).
- **Valor en los primeros 60 s**, sin ajustes ni tutorial delante (Gabe, «la muestra de sopa»).
- **Pasos cortos que se vean terminables** (tres, no doce) y progreso visible; con muchos pasos, no enseñar el total antes de dar valor (Gabe).
- **Aprender haciendo**, no diapositivas en un modal (Gabe; Jain § 9 cita un test de NN/g sin verificar). Preguntar qué va a hacer el usuario y adaptarle el producto (Jain).
- **Descubrir antes que señalar:** se recuerda lo que uno descubre; un tooltip o una flecha de bienvenida quita la recompensa y se olvida (Apple, WWDC18; `fuentes/equipos/guia.md` § 7). Si hace falta un consejo en contexto, el de Apple (TipKit): solo a quien ha usado la zona varias veces y aún no la función, junto al elemento, uno cada vez, y se retira para siempre al usarla o tras unas cuantas veces; nunca para promocionar ni para errores (`fuentes/apple/guia.md` § 27).
- **Nunca empezar en 0 %:** contar el registro como primer paso hecho, si el progreso es real (UX Peak § 12).
- **Dar antes de pedir:** no secuestrar el resultado tras un email (UX Peak § 12). **Efecto IKEA:** dejar personalizar algo antes del registro (UX Peak, Gabe).
- **Corto por defecto;** largo solo si personaliza el primer uso o filtra compradores (Gabe: Cal AI, Noom).
- **Interfaz según la madurez:** nuevo, un objetivo; intermedio, plan del día; experto, panel denso (UX Peak § 12).
- **El largo no es el problema, el valor sí:** la app media tiene 25 pantallas y algunas de las que más venden están entre las más largas. Un flujo largo no se siente largo si da valor antes de pedir la cuenta (Duolingo: ~60 pantallas) y en cada paso pasa algo. Si el producto se explica solo (un chat de IA), sin onboarding (Mobbin § 1).
- **Enseñar lo que desbloquean las respuestas:** plan con fecha de llegada, home ya llena con lo suyo. Dejar elegir **varios** objetivos (Headspace: +10 % de pruebas) (Mobbin § 1).
- **Problema → pequeña revelación → función como solución**, y onboarding según el anuncio de origen (Moonly: LTV ×2) (Mobbin § 1).
- **Empezar por el motivo de llegada:** Cash App lleva a quien viene por las «tags» de Instagram al pedido en pocos toques, y a quien viene por «neighborhoods», a un alta corta que acaba en el mapa (70 experimentos). «Añadir pasos al alta es facilísimo y quitarlos, dificilísimo»; «si una función no se adopta, no es un problema de formación» (Mobbin § 1).
- **Dibujar los pasos hasta el momento «ajá» y quitar los que sobran:** estaba en el paso 7 y pasó al 2. Al entrar por primera vez, nada de errores por defecto («la escena no tiene descripción») ni guías en recuadro rojo, que parece un error (Koomen, YC § 8).
- **Encuesta de onboarding que se note:** preguntas fáciles primero, «Saltar la personalización» en vez de «Saltar», decir «porque elegiste X» y no volver a preguntar lo respondido; el paywall con el plan que encaja con las respuestas subió un 10 % las mejoras de plan (Grammarly, growth.design).
- **Confirmar el correo de un toque:** en «revisa tu correo», un botón «Abrir Gmail» con una búsqueda solo de tus correos (`from:tu-dominio in:anywhere newer_than:1d`), que encuentra también el spam: +7 % de confirmaciones (growth.design). Entre un 27 y un 61 % nunca confirma.
- **Checklist que se queda** en vez de tours y pop-ups (Mural: +10 % de retención a la semana); explicar cada paso cuando llega, no al principio (Mobbin § 1).
- **Pantalla propia antes del permiso de notificaciones:** para qué es y, mejor, qué aviso recibirá (Mobbin § 1). Mejor aún, en contexto y con nombre: LinkedIn lo pide tras enviar un mensaje («¿Quieres saber cuándo te responde Bill?»), entre un 5 y un 10 % acepta frente al 1-2 % sin contexto. iOS no deja repetir tras «No permitir»: el primer intento cuenta (growth.design).
- **Ubicación (Apple, WWDC20; § 48):** que la app funcione con ubicación aproximada, con su propio símbolo (un área, no un punto falso) y sin tiempos o distancias que no se pueden calcular; precisión solo para la función que la necesita y al usarla (Mapas: «Mi ubicación» como origen al pedir la ruta).
- **Pedir menos que un permiso:** un selector del sistema da solo las fotos elegidas sin pedir permiso, y en web `<input type="file" accept="image/*">` tampoco lo pide (Apple, WWDC25; § 27).
- **¿Hace falta la cuenta?** Preguntarse para qué se pide antes de ponerla; Moonly la quitó (Mobbin § 1).

## 2. Retención, hábito y emoción

- **Contenido antes que registro:** Jetsetter enseña destinos al abrir y pide la cuenta solo al reservar; un muro de registro al abrir es «un casero que pide el pasaporte antes de enseñar el piso». Permisos al usarse (Strava: ubicación al pulsar grabar, fotos al añadir foto); si la app no vale nada sin él (Transit), al abrir y enseñando el valor nada más concederlo (Apple, WWDC17; `fuentes/apple/guia.md` § 34).
- **Notificaciones:** cada una conecta personas o trae algo con sentido y se resuelve sin abrir la app (valorar y pagar, ampliar el parquímetro); nunca una excusa para abrirla. Dejar elegir cuándo y cuántas, pausarlas si el usuario deja de responder (Duolingo), ajustes por tema dentro de la app para que no lo apague todo, y lo pasivo (likes, artículos) en silencio sin pedir permiso (Apple, WWDC18; § 34).
- **Tres capas:** que el trabajo salga rápido y bien; interfaz como señal de confianza; diseño emocional puntual (Gabe).
- **Peak-end:** elegir un pico por flujo y cuidar el final y los errores (Gabe).
- **Ceremonia de entrega:** anticipación, revelar con peso, dejar un momento para compartir; con responsabilidad (Robinhood retiró su confeti tras una multa) (Gabe).
- **Un enfoque por pantalla** (Hick) y prueba social en vivo si es real (Gabe).
- **Monetizar tras el valor**, con mejoras contextuales y no muros (Gabe, Tinder).
- **Un momento propio en tres sitios:** antes de cobrar, el trabajo hecho con sus datos (Juno junta sus medicinas y síntomas en «tu coach» justo antes del paywall); en la primera victoria, unos segundos de anticipación (la caja fuerte de Freecash gira ~6 s); en el hábito que se repite, un pequeño ritual en vez del toast genérico (Documented firma al sellar un registro). El tono según el público (Gabe, FaXA).
- **Aversión a la pérdida** en avisos de límite: enseñar qué se pierde en concreto, sin cuentas atrás falsas ni botones que avergüenzan (UX Peak § 12).

## 3. Gamificación (con cuidado)

- **Puntos, insignias y rankings son el marcador, no el juego** (Gabe: LinkedIn retiró sus insignias).
- **Rankings pequeños y ganables** (Strava: micro-competiciones locales) (Gabe).
- **Rachas con agencia** (objetivo elegible, congelar); cuanto más duran, más obligan (Gabe).
- **Rachas que perdonan:** poder congelarlas (Duolingo: +0,38 % de usuarios diarios) y mantenerlas con el mínimo (una lección en vez del objetivo entero: +40 % mantuvo la de 7 días). Diseñar para volver tras fallar: las rachas miden volver a la app, no que el hábito se forme (Mobbin § 4).
- **El botón como promesa:** «Me comprometo con mi objetivo» en vez de «Continuar» (Duolingo) (Mobbin § 4).
- **Curva en S:** más mecánicas ayudan hasta un punto y luego restan (Gabe).
- **Juguetes, no gamificación:** puntos y medallas no hacen divertida una app; un juguete sí, porque invita a explorar sin objetivo y sorprende (el campo de fecha de Superhuman entiende «2d», «8 am en Tokio» o «nunca») (Vohra, `fuentes/equipos/guia.md` § 12).
- Rachas, recompensa variable y precios opacos pueden atrapar: transparencia y control del usuario (Gabe lo avisa).

## 4. Monetización y paywalls

- **Estructura antes que precio:** número de planes y estructura de prueba mueven más que un test de precio (Gabe, datos de Adapty/RevenueCat).
- **Muro duro frente a freemium:** conversión de prueba a pago al día 35, 10,7 % frente a 2,1 %; ingresos por instalación al día 60, 3,09 $ frente a 0,38 $; pero al año retienen igual (27 % y 28 %). El muro duro adelanta ingresos, no retiene más. **Pruebas largas:** las de 17 a 32 días convierten un 42,5 %; las de menos de 4 días, un 25,5 % (RevenueCat 2026).
- **Cobrar después de la primera victoria:** Mine pedía pagar justo antes de la primera reclamación y casi pierde al usuario; dejar hacer la acción clave una vez y enseñar el dato que más preocupa antes del muro. Antes de un permiso delicado (leer el correo), un plan de pasos con qué viene y por qué (growth.design).
- **Cobrar en el momento de más valor, no cerrar lo mejor antes de probarlo:** dejar usar casi todo hasta un tiempo, una cuota o unos créditos (aviso de Google Meet a los 50 min); si la app empieza vacía, lo primero es llenarla con sus datos (Attio pide conectar correo y calendario: más del doble encuentra valor en 30 días) (Jain § 14).
- **Paywall honesto:** cuándo y qué se cobra; la prueba explicada en línea de tiempo (hoy, día 5 aviso, día 7 cobro) (UX Peak § 3, Gabe: Blinkist). Sin asterisco con letra pequeña (recuerda a la teletienda) ni botón de cerrar escondido, que hace sentirse atrapado y se rechaza más (growth.design, Blinkist).
- **El total dentro del botón** y precio exacto, no rango (UX Peak § 3).
- **Opción recomendada en tarjeta, no en radio** (UX Peak § 2). Planes: cinco son demasiados; el precio grande, el nombre pequeño (Jain § 6, § 13).
- **Bloqueo suave donde sube la intención** (Gabe: Busuu). Marco de palabra: «guest pass» frente a «trial» (Gabe).
- **Primer paywall sencillo** (titular, dos viñetas, botón); optimizar cuando haya tráfico. Al probar: primero diseños radicalmente distintos, luego personalización, al final precio (Mobbin § 2).
- **Vender el resultado antes de pedir dinero:** paywall de varias pantallas al final del onboarding, «tu plan está listo» (Opal: del 7 al 17 % de pruebas) (Mobbin § 2).
- **Anual por defecto y solo dos planes a la vista**, el resto en una hoja; «Sin compromiso, cancela cuando quieras» bajo el botón (Mobbin § 2).
- **Un paywall único «desbloquea todo»** mejor que uno por función; imagen en la que el público se reconozca (Moonly) (Mobbin § 2).
- **Fricción al suscribirse (Apple, datos de 3 apps de vídeo):** 3 toques → 61 % de conversión, 4 → 48 %, 9 → 7 %; personalizar y pedir datos después. La oferta nunca con aspecto de anuncio o pop-up (se cierra por reflejo): botón discreto y fijo que encaja con la UI o en el momento de interés (HER: al intentar deshacer un descarte); vista previa desenfocada de lo premium (Sleep Cycle) o muestreo elegido por el usuario (NYT: 10 artículos al mes); siempre se puede suscribir desde Cuenta (`fuentes/apple/guia.md` § 35).
- **Medir:** % de instalaciones que ven el paywall (> 80 %), prueba → pago, LTV, retención D1/D7/D30. El ARPU engaña con planes semanales (Mobbin § 2).
- Patrones oscuros a evitar: monedas opacas, puertas graduales, «anti-calculadora» (Gabe); ruleta de descuento, urgencia falsa, 80 % de descuento nada más acabar el onboarding, interruptores de prueba gratuita (Apple los rechaza desde 2026) (Mobbin § 2).

**Baja de la suscripción** (Mobbin § 3, datos de Churnkey)
- **Cancelar tan fácil como suscribirse:** «Gestionar suscripción» en la cuenta y salida en cada pantalla del flujo. No baja los rescates y da confianza.
- **Una oferta según el motivo:** presupuesto → descuento de hasta el 40 % durante 3 meses o plan más barato; descanso → pausa con tope y fecha de vuelta a la vista; prueba recién empezada → alargarla.
- **Encuesta:** un solo motivo, 4–5 opciones concretas y **sin «Otro»**, en palabras que no cierran la puerta («No me cabe en el presupuesto», «Me tomo un descanso»).
- **Confirmación con su nombre, fecha exacta y «no se te cobrará más»**, y volver en un toque. Rescatar más del 50 % = oferta demasiado generosa.
- **Datos de Apple (WWDC26, mensajes de retención en la pantalla de baja del App Store):** recordar lo que se pierde sube la tasa de rescate +1,4 puntos de media (+82 %); con oferta promocional, +5,5 puntos (+223 %), con resultados variables según la app. Formatos: mensaje, mensaje con imagen, mensaje con oferta, o cambio a otro plan (anual).
- **Cobros fallidos:** son el 31 % de las bajas en Google Play y el 14 % en App Store; diseñar el aviso de pago fallido y el periodo de gracia es retención, no papeleo (RevenueCat 2026). El primer mes concentra el 35 % de las bajas anuales.

## 5. Navegación móvil y ergonomía

- **Barra inferior de 3 a 5 destinos estructurales** (máx. 6); nunca ayuda, legales ni cerrar sesión (UX Peak § 11). Sin botón central «+» saliente (Jain § 13).
- **Iconos 24 px, etiquetas legibles, zona táctil ≥ 44 pt / 48 dp**, zona segura inferior (UX Peak § 11; mínimos exactos en `normas`).
- **Estado activo con dos cambios** (relleno + color), no solo color (UX Peak, Jain).
- **Una acción principal destacada y escasa:** el botón flotante de Material nació para que la acción clave no pesara igual que el resto de iconos; con acento y nunca varios por pantalla. Junto al borde, además, un usuario ciego lo encuentra con un gesto (Google; `fuentes/equipos/guia.md` § 9).
- **Acciones críticas abajo, en el arco del pulgar** (UX Peak, Gabe, Jain § 10: Fitts).
- **Pestañas para navegar, nunca para acciones** («Añadir» va dentro de su sección); la carga repartida entre pestañas, no todo en la primera; nada de pestaña «Inicio» que repite acciones de las demás, y nunca cambiar de pestaña sola al tocar algo. Arriba, el nombre de la pantalla, no el logo ni un menú (Apple, WWDC22/25; `fuentes/apple/guia.md` § 18).
- **Push o modal:** push para entrar en detalle, siempre que haya chevron y en lo que se abre y se cierra a menudo (chats); modal solo para una tarea cerrada, con verbo a la derecha desactivado hasta que valga y «Cancelar» que pregunta solo si hay datos. «X» solo sin campos: con filtros no se sabe si aplica o descarta (Apple, WWDC22; § 18).
- **Hamburguesa:** en los tests de Apple ocultó funciones; lo mínimo no es lo simple. Los gestos son atajos con un botón visible para lo mismo, y la transición enseña el gesto (Apple, WWDC21; § 19).
- **Rediseñar = no quitar lo que se usa cada día:** mapear las tareas diarias de cada grupo antes de mover nada; «perdido» y «movido» se sienten igual; por fases (Gabe: Sonos). Cuánto avanzar: skill `maya`.

## 6. Interacción y confianza

- **Las tres dudas del momento de decidir:** antes de pagar, «¿puedo salir si va mal?»; al empezar, «¿merece mi esfuerzo?»; tras actuar, «¿y ahora qué?». Atacar primero la mayor y dejar ver la respuesta antes de pagar (Apple escanea la cara para la talla de las Vision Pro antes de venderlas). Cada petición (permiso, verificación, espera) dice qué gana el usuario; tras actuar, qué pasa ahora (United: temporizador y ruta a la puerta al aterrizar tarde) (Gabe, O42Z).
- **Enseñar el trabajo en acciones raras y valiosas:** tras una transferencia o un análisis, una pantalla breve con el proceso da confianza (Wise anima el dinero en camino); un resultado en 0,01 s hace dudar. Solo si se mueve con datos reales; en lo diario manda la velocidad (growth.design).
- **Ocultar lo sensible en el multitarea:** banca y salud desenfocan su contenido en la miniatura (Rauno Freiberg, `fuentes/equipos/guia.md` § 11).
- **Deshacer mejor que confirmar:** modal solo para lo irreversible (Jain § 10).
- **Guardado automático e historial** cuando se pueda deshacer (Jain).
- **Cada botón con 4 estados**, campos con foco/error/aviso, carga y éxito visibles, microfeedback («Copiado») (Jain § 10).
- **Proyectar el estado futuro antes de confirmar** («saldo 1.200 € → 950 €») (UX Peak § 4).
- **Valores por defecto inteligentes, chips en vez de texto libre, recientes arriba** (UX Peak § 10). Control según el momento: rueda para aproximado y único, campo para exacto o repetido.
- **Ley de Tesler:** que la complejidad la absorba el sistema, no el usuario (Jain § 9).
- **Optimizar el caso más frecuente:** lo importante a ≤ 3 toques, acciones secundarias ocultas (Gabe).
- **Badges** arriba a la derecha del icono, solo para lo importante (UX Peak § 11).
- **Gestos al estilo Apple** (respuesta inmediata, seguimiento 1:1, interrumpible, muelles, rubber-banding, materiales): `apple-design` de Emil, entera (`~/.claude/skills/global/emil.md`), y `fuentes/apple/guia.md`; para construirlos, `animate-expo`.

## 7. Estados

- **Ningún estado vacío muerto:** frase de valor, primer paso y botón; búsquedas sin resultados también (UX Peak § 13, Jain).
- **Buscador:** pestaña de búsqueda con categorías si se explora, o que abre el teclado al momento si se sabe qué buscar; si solo busca en una sección, bajo su título y con el alcance en el placeholder («Buscar en tus álbumes») (Apple, WWDC26; `fuentes/apple/guia.md` § 20).
- **Contenido largo agrupado por tiempo, progreso o relación** (recientes, a medias, parecidos), no por atributo: por ingrediente no escala; por cómo se descubre en la vida real, sí. Recomendaciones que dicen por qué («Porque añadiste X») con el control para corregirlas a la vista y etiquetas con la consecuencia («Sugerir menos X») (Apple, WWDC21/25; §§ 18–19).
- **Post-acción con incertidumbre:** confirmación rotunda, contacto en un toque y línea de tiempo de estados (UX Peak § 13).
- Dashboards, tablas y paneles de datos: skill `paneles`.

## 8. Producto con IA y estrategia

- **El chat de IA junto al trabajo**, no en una caja vacía; respuestas que se escanean y se comprueban (Gabe). Amplitude probó su agente en 5 sitios: dentro de la herramienta de gráficos, 13 veces más mensajes. Sacar la IA de la caja negra: requisitos a la vista, comprobación de si el resultado los cumple, estructura planificada antes de generar, y peticiones del chat convertidas en filtros visibles y editables (Gabe, `producto-ia.md`).
- **Que la IA diga lo que puede hacer:** los conectores de Claude estaban a 3-4 clics y solo el 1-2 % los encontraba; funcionó que el asistente los ofreciera en el chat. Nombrar por el modelo mental del usuario («agent mode» → «Cowork»). ¿He dejado sitio a la persona? (Anthropic, `fuentes/equipos/guia.md` § 10).
- **El prompt de sistema, a la vista:** si el prompt es tan largo como el resultado o el texto no suena al usuario, falla el diseño. Dejar ver y editar las instrucciones; mejor, generarlas del historial y convertir cada corrección en regla, sin memoria de caja negra. No meter IA en la app: rediseñar para quitar trabajo repetitivo (Koomen, YC § 8).
- **Esperas de IA:** cada paso real a la vista, centrado en lo que corre y en lo que hay que confirmar; ni mensajes en bucle ni dos spinners; razonamiento desplegable. Dejar probar antes del registro (tres mensajes gratis) (Ryo Lu, YC § 8).
- **Si pide datos sensibles,** la privacidad se dice antes de pedirlos: en la bienvenida y en un apartado de seguridad fácil de encontrar (Magic Patterns, YC § 8).
- **Tecnología compleja dentro de un patrón familiar** y borrar microfricción del alta al primer éxito (Gabe: Spotify, Netflix). Más casos (Raycast, nicho, mecanismos de enganche) en `fuentes/timgabe/references/producto-ia.md` y `gamificacion.md`.
- **Compartir en un toque cosas sobre uno mismo** (no funciones): al detectar una captura, ofrecer el flujo de compartir ya preparado (Moonly) (Mobbin § 6).
- **Patrones de Apple para IA (WWDC19; `fuentes/apple/guia.md` § 40):** varias opciones distintas de verdad con lo que las diferencia; explicar con hechos («porque descargaste X»), nunca perfilar gustos; la confianza como acción («espera / compra ya», Hopper) o rango («llegas entre 18:10 y 18:25»), el % solo donde está aprendido; con poca confianza, preguntar; los límites se explican al ocurrir con un consejo y una alternativa que cumple el objetivo. Feedback: priorizar el negativo con su efecto («Sugerir menos»), aplicarlo al instante y aprender de las correcciones hechas con controles normales (reescribir la palabra, recorte sugerido editable). Si la experiencia es mala y la métrica dice buena, la métrica está mal.
- **Proceso:** fidelidad por fases y tokens definidos para el traspaso (UX Peak § 15). Con IA, referentes reales antes de generar y pedir que marque dónde se desvía de ellos (Mobbin § 7; skill `investigar`).

## Antes de dar por buena una pantalla

- [ ] ¿Valor en la primera sesión sin tutorial delante?
- [ ] ¿Un enfoque por pantalla y la acción principal al alcance del pulgar?
- [ ] ¿Estados vacío, carga, error y éxito diseñados?
- [ ] ¿Cobro transparente, sin trampas de hábito? ¿Cancelar es tan fácil como suscribirse?
- [ ] ¿Cada petición (permiso, pago, espera) dice qué gana el usuario y qué pasa después?
- [ ] ¿Medidas y componentes según `normas`, y pasada de `ux-craft` (`movil.md`)?
