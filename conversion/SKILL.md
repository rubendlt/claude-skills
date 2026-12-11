---
name: conversion
description: >-
  Criterio de conversión para webs de empresa y de servicios (B2B, captación de contactos): qué decisión toma el visitante
  y qué necesita creer antes, la hero como «mini web», un solo camino de CTA y textos de botón que dicen qué pasa, prueba
  social en el punto de duda, cuánta información enseñar según lo que arriesga el comprador, quitar el miedo, decir qué pasa
  después de enviar, formulario de primer contacto, páginas de servicio, «sobre nosotros», proceso y FAQ; el diseño que
  lleva a la acción (dónde cae el ojo, CTA que destaca y parece pulsable, imagen que enseña la oferta, aire y densidad,
  confianza que se ve, móvil y movimiento), y cómo revisar sobre capturas, con el mensaje y el diseño por separado, y
  medir antes de rediseñar. Junta los consejos de Sam Crawford, Tim Gabe, UX Peak, Kole Jain, Self-Made Web Designer y Sajid, con
  casos de antes y después, y las revisiones de webs de Y Combinator (Stripe, Linear, Cursor, Framer, Optimizely). USAR al construir o revisar una home, landing, página de servicio o contacto cuyo objetivo es
  que el visitante contacte, pida presupuesto o reserve; al auditar por qué una web «no convierte»; al decidir CTA, orden
  de secciones, prueba social o si el diseño de una página ayuda o estorba a que contacten. Para tiendas (ficha, carrito, precios) usar tiendas; para que parezca cara, premium; para
  apps (onboarding, paywalls), apps-moviles. También para preguntas cortas (leer solo la sección pertinente). NO usar en cambios de código triviales (un margen, una palabra) ni en lo ya decidido.
argument-hint: "[página o encargo]"
---

# Conversión: que el visitante correcto dé el paso

Criterio de diseñadores con experiencia, **no evidencia**. Orden de autoridad: el proyecto (`CLAUDE.md`, decisiones) > evidencia (`normas`, `nng`, estudios citados) > esta skill. Cada consejo lleva su autor; el texto completo de cada uno está en `~/.claude/skills/fuentes/<autor>/guia.md`. Las cifras sin fuente son anécdotas del autor: no citarlas como dato. «YC» remite a `fuentes/ycreview/guia.md` (revisiones de webs de Y Combinator).

Casos de antes y después para justificar un cambio: `references/casos-crawford.md` (energía, consultoría, salud, audiovisual, adquisiciones, agencia, catálogo industrial).

## Cómo revisar una página: mensaje y diseño

Una revisión de conversión valora **las dos capas** y las da por separado: el texto solo no basta. Crawford puntúa una home por mensaje, **jerarquía e historia visual**, **camino de conversión** (¿la acción se ve y está apoyada en toda la página?), encaje de marca y construcción; y pregunta «¿venden las palabras o el diseño tapa un texto flojo?». Con ofertas parecidas, el diseño decide (NN/g, § 7).

1. **Verla, no leer el código.** Skill `capturas`: primera pantalla y página entera, en escritorio (1440 y 1920) y móvil (390). Si no hay forma de verla, decirlo y no dar la parte de diseño por buena.
2. **Pasar las pruebas sobre las capturas** y anotar qué sale en cada una:
   - **5 segundos** (Crawford, Gabe; NN/g *testing-visual-design*): ¿qué hace, para quién y qué pulsarías?
   - **Ojos entornados o captura desenfocada** (Self-Made, Crawford): ¿siguen destacando titular y CTA? ¿Qué se ve 1.º, 2.º y 3.º, y coincide con lo que se pregunta el visitante (§ 1)?
   - **Prueba de la mano** (Crawford): tapar el diseño y leer solo el texto. Si la oferta se sostiene y aun así no convence, falla el diseño; si no se sostiene, falla el texto.
   - **Logo del competidor** (Crawford): con su logo, ¿fotos, iconos y estilo encajarían igual?
   - **Móvil en una mano** (Crawford): leer sin zoom, pulsar el CTA con el pulgar, ¿el titular empuja lo importante fuera de la pantalla?
3. **Informe en dos bloques, «Mensaje» y «Diseño»**, nunca solo uno; si una capa está bien, decirlo en una línea. Cada hallazgo: qué se ve (sección o captura), qué duda o fricción le crea al visitante y el arreglo concreto con los tokens del proyecto. Los hallazgos se ordenan por cuánto frenan la decisión, no por capa.
4. **Solo el diseño que afecta a la decisión.** El oficio visual que no frena a nadie (escala tipográfica fina, rejilla, paleta) se apunta como pendiente para una pasada de `diseno-web`, no en esta (una skill de tema por encargo).

Para comparar dos versiones, la rúbrica de Crawford (`fuentes/crawford/guia.md` § 9, 0-10 por criterio), con los criterios fijados antes de mirar la segunda.

## Evidencia B2B (NN/g: tests con usuarios)

Manda sobre el criterio de los demás apartados cuando choquen. Fichas en `~/.claude/skills/nng/fichas/`.

- **La compra B2B es larga y la deciden varios:** el que investiga tiene que justificarla ante otros; darle material reutilizable (fotos de uso real, especificaciones, comparativas, presupuesto detallado) y hablar a quien elige y a quien usa (*b2b-vs-b2c*, *b2b-convincing-decision-makers*).
- **Precio:** ocultarlo tras «pedir presupuesto» añade un paso, hace que busquen precios fuera y parece caro; la primera web que da un precio fija la expectativa. Si varía, **escenarios de precio habituales** («desde X para…») (*show-price*, *b2b-trust-from-b2c*).
- **Miedo al comercial:** contactar estresa (insistente, que venda de más); hace falta confianza antes de ese paso y decir qué pasará (*b2b-trust-from-b2c*).
- **Contacto:** teléfono, email y dirección visibles; teléfono en toda la web sube la confianza; buscan «Contacto» arriba a la derecha o en el pie; el formulario solo **además** del teléfono, de 3 a 5 campos; esperan respuesta en **24 h** y plazo por canal (*contact-us-pages*).
- **Especificaciones en HTML**, no solo en PDF, con las normas que se usan para medir (*b2b-specs*).
- **No poner tras un formulario** artículos o guías si el objetivo es confianza o tráfico; solo lo muy valioso y único justifica pedir datos (*content-behind-forms*).
- **Distintos tamaños de cliente** sin espantar a ninguno (*b2b-vs-b2c*).
- **Los compradores B2B esperan la misma usabilidad que en una tienda** (ley de Jakob) (*b2b-trust-from-b2c*).

## 1. Antes de diseñar: qué decisión y qué necesita creer

- **La decisión en una frase** (pedir presupuesto, reservar, comprar). «Si no lo sabes decir, la web tampoco» (Crawford). Cada decisión se juzga con «¿ayuda a la persona correcta a hacer la acción correcta?», no «¿queda bien?».
- **¿Quién llega, de dónde y qué sabe ya? ¿Qué tiene que entender o creer antes de decidir?** Eso da razón a cada sección, su orden y su peso (Crawford; UX Peak § 1: qué duda le frena justo antes de la acción).
- **La oferta en una frase** y que hero, menú, ejemplos y CTA defiendan esa misma oferta (Crawford, caso Designjoy).
- **Cada página, un trabajo:** inicio = primera impresión; sobre nosotros = confianza; servicios = deseo; contacto = quitar fricción (Crawford).
- **La home no es una galería de todo lo que hace la empresa:** ayuda al visitante correcto a reconocerse, entender la oferta, creerla y dar el paso (Crawford).
- **Ejercicio de la sección:** por cada una, escribir qué ayuda a entender o a hacer; si no se sabe, probablemente sobra (Crawford).
- **Lo que se pregunta el visitante, en orden:** ¿qué es?, ¿es para mí?, ¿funciona?, ¿es creíble? (Ryo Lu, YC § 1). Con **sus palabras**, no las tuyas: nada de conceptos inventados ni de describirse con otros productos («Cursor para el email»); preguntar a clientes «¿por qué nos elegiste?» y «¿cómo lo describirías?» y usar eso (YC § 1). Muchas webs hechas con IA parecen un pitch para inversores en vez de hablar del problema del usuario (YC § 1).
- **No aparentar más madurez de la que tienes:** una web «de gran empresa» para un producto nuevo crea expectativas falsas; el término exacto del primer cliente filtra a quien no es, aunque no sea tu visión a largo plazo (Saarinen, YC § 1).
- **Resolver el problema del cliente, no «hacer bonito»:** quien paga quiere clientes (Jain § 8). Un rediseño más bonito que hundió las ventas por olvidar el recorrido (Crawford, su caso de aviso).

## 2. La hero: una mini web en una pantalla

- **Responde «¿es para mí?»** en segundos: qué es, para quién, qué gano, qué hago ahora. Mucha gente no baja: no guardar lo mejor para el final (Crawford).
- **Cuatro piezas sin scroll:** titular que explica la oferta, contexto debajo, **prueba relevante** y CTA claro (Crawford). Equivalente: captar atención, decir de qué va, dar ganas, enseñar el siguiente paso (Self-Made).
- **Titular claro, no ingenioso:** afirmación, no pregunta; nombrar la categoría; el problema del cliente, no los premios propios; palabras que el público buscaría (Crawford, Self-Made). ~7 palabras de titular y ~14 de subtítulo (Jain).
- **La imagen refuerza el titular**, enseña el resultado (Gabe, Crawford).
- **Una pizca de prueba debajo** (logos, nota de reseñas) empieza el halo (Crawford). Logos de clientes en 41 de 50 webs revisadas (Jain).
- **Contactar ahí mismo** con la menor fricción (Crawford: formulario corto en su hero; anécdota).
- **Minimalismo no es dogma:** si el público pide información arriba, dársela (Crawford: el doble de contenido sobre el pliegue convirtió casi el doble; anécdota).
- **Prueba de 5 segundos:** enseñar la primera pantalla, quitarla y preguntar qué hace la empresa y qué pulsaría (Crawford, Gabe: test de 3 s, Jain).

## 3. Un solo camino de CTA

- **Un objetivo por página** (Self-Made); un CTA principal (Gabe cita Unbounce: 13,5 % con uno, 11,9 % con dos, 10,5 % con tres). **Puede haber diez botones si todos llevan al mismo sitio** (Crawford).
- **Repetir, siempre al mismo destino:** primario en cabecera, hero y cierre; en cada sección, un enlace discreto al mismo sitio (Crawford). CTA visible en segundos y cada pocos pantallazos (Self-Made).
- **La acción junto a la prueba:** un botón al lado de cada caso (Crawford).
- **Cerrar con la misma acción del principio**, no con un pie genérico (Crawford).
- **El texto dice qué pasa y el destino coincide:** verbo concreto («Pedir presupuesto», «Ver obras») > «Hablemos» > «Contactar»; nunca «Saber más» ni «Haz clic aquí» (Crawford, Self-Made, UX Peak § 5: verbo + objeto + cantidad).
- **El primario salta, el secundario se apaga:** el CTA es lo único saturado de la sección (Gabe); un solo color para botones y nada más con ese color (Self-Made); nunca botón fantasma como acción principal (Self-Made, Jain: el más importante, el más oscuro y lleno).
- **Visitantes de distinta madurez:** primario + secundario + una válvula de baja fricción (Gabe).
- **Misma intención, varias vías:** formulario, teléfono y email; quien no rellena formularios se va si es la única opción (Crawford).
- **El mismo CTA, mismo texto y color, por toda la página** y fijo al bajar; dos botones que llevan a sitios distintos («Abrir» y «Registrarse») se unifican (Koomen, YC § 2).
- **Un paso más pequeño antes de «reservar una demo»:** 20 minutos con una persona es mucho pedir sin haber enseñado el producto; antes, capturas o un vídeo de 2 minutos. En enterprise se vende en persona: hacen falta páginas que enlazar en los correos (seguridad, casos) (van Dijk, Saarinen, YC § 2).
- **El formulario abierto en la página, no tras un botón:** en Creative Market el campo de email visible convertía mucho más que un botón que lo abre o un popup; Magic Patterns quitó su caja de prompt de la portada y la conversión se hundió. Si el producto lo permite, se prueba antes de pedir la cuenta (YC § 2; test contado por la empresa).
- **No inventar acciones** que no están en el objetivo (Crawford). Se vende contra la inacción y el miedo a equivocarse, no contra el competidor.

## 4. Prueba social y confianza

- **Pesa más que el diseño bonito:** contar cuánta prueba hay antes de rediseñar (Crawford).
- **En el punto de duda, no en una página aparte:** logos junto a la hero, caso tras la oferta, confianza alrededor del CTA; «cada afirmación, con su prueba a un scroll» (Crawford).
- **Cada prueba responde una pregunta:** logos = con quién; obras = cómo es el trabajo; testimonio = cómo fue y qué resultado. Elegir por la objeción que responde (Crawford).
- **Que se parezca al visitante** (mismo sector, tamaño, problema) más que un logo famoso ajeno (Crawford).
- **Caso de estudio > testimonio:** reto, qué se hizo, resultado con cifra; no un resultado perfecto, que despierta escepticismo (Crawford, Gabe, Jain § 8).
- **Prueba «en bruto»:** vídeo o audio de móvil > reseñas en sitios que el negocio no controla > afirmaciones concretas («los ingresos subieron un 21 %») (Self-Made). Si el proyecto prohíbe testimonios, vale lo último.
- **Cifras específicas, no redondas** («4,9 (221 reseñas)» frente a «100+») (UX Peak § 4). Solo si son reales.
- **Responder la objeción principal justo bajo la acción:** «Sin compromiso», «Te llamamos antes de cobrar» (UX Peak § 4). Sajid lo hace regla: buscar qué preocupa justo antes de pulsar (¿me cobran ya?, ¿habrá costes ocultos?) y contestarlo en una línea bajo el botón.
- **Nada inventado:** logos de empresas que no existen y cifras redondas de relleno delatan una web hecha por IA; sustituirlos por lo real y comprobable (clientes, formatos o integraciones reales, un dato propio) (Sajid § 8).
- **Garantía concreta** del sector, no sellos genéricos; un sello sin respaldo resta (UX Peak, Crawford).
- **Efecto pratfall:** decir para quién no es; lo perfecto parece falso (Crawford).
- **Honestidad que se nota:** «las empresas más admiradas» sin serlo, o «alta calidad» con ejemplos genéricos, restan; testimonios Con Cada Palabra En Mayúscula y sin empresa parecen inventados y arrastran las cifras de al lado. Variante creíble: citas reales de varios clientes cosidas, con quién lo dijo a la vista o al pasar el ratón (YC § 3).
- **Si pides datos sensibles** (correo, archivos, mensajes): privacidad en el hero («en tu dispositivo») y «Seguridad y privacidad» en la navegación, con qué datos, dónde y cuánto tiempo (Magic Patterns, YC § 8).
- **Un dato que solo tú puedes dar:** Stripe pone un contador en vivo del porcentaje del PIB mundial que procesa, junto a los logos (Stripe, web de 2026, `fuentes/equipos`). Versión pequeña: una cifra propia y verificable en vez de un adjetivo.

## 5. Cuánta información enseñar

- **Lo decide lo que arriesga el comprador.** Cuanto más arriesga, más necesita antes de contactar; una página seria reducida a titular y botón parece que oculta algo (Crawford, caso Attune).
- **Antes de quitar una sección:** «¿qué tendría que adivinar el visitante si desaparece?» (Crawford).
- **Copy Ricitos de Oro:** ni tantas objeciones sin resolver ni tanto texto que abrume (Gabe).
- **Punto justo de fricción:** el dato secundario pero importante, tras un desplegable (Gabe).
- **Reorganizar, no borrar:** información pesada pero necesaria en su propia sección etiquetada (Crawford, caso IBridge).
- **Agrupar las razones:** la memoria de trabajo aguanta 3-4 cosas; razones sueltas se olvidan (Self-Made, «tres amigos»).
- **No esconder lo importante en pestañas o acordeones:** Stripe probó un acordeón con usuarios y costaba digerirlo, «la mayoría no hace clic en pestañas»; ganó una rejilla de seis productos con imagen y poco texto, y el detalle en una capa que se abre sin salir de la página (Stripe, web de 2026). Lo de la diapositiva 9 de 10 de un carrusel no lo ve nadie; si avanzan solos, que paren con el ratón encima y no arranquen antes de verse (Koomen, van Dijk, YC § 4).
- **Vídeo y capturas que se entiendan:** la miniatura aporta aunque nadie le dé al play; en el vídeo, zoom en lo que importa, el resto difuminado, texto encima y más despacio en lo clave (Dill, Koomen, YC § 4).

## 6. Texto que vende

- **Nadie lee, escanean:** H1, subtítulos, CTA y prueba tienen que contar la historia solos (Crawford, Gabe, Jain § 11).
- **Prueba de la mano:** tapar el diseño y leer solo el texto; si la oferta no se sostiene, falla el texto (Crawford). «Las palabras cierran ventas» (Self-Made).
- **Titulares que dicen el resultado, con cifra si la hay** («decenas de empresas de miles de millones salieron de YC»), no etiquetas («Top companies») ni «los resultados hablan por sí solos»; sin secciones en negativo. **No poner en negrita lo negativo** («prueba y error»): quien escanea se queda con eso. Prueba: solo con los titulares, ¿se entiende qué es, para quién y qué aporta? (YC § 3)
- **Vender el resultado, no la característica**; el cliente es el héroe (Crawford, Gabe, Jain: de «qué hace» a «cómo te ayuda»).
- **Cortar a la mitad, y otra vez**, sin perder respuestas a dudas reales; sin jerga (Crawford). Certeza numérica: «en 2 toques» frente a «rápido» (UX Peak § 5).
- **Decir qué pasa después y cuándo**, junto al botón (Gabe cita Blinkist: +23 % de conversión, −55 % de quejas). Certeza mejor que rango (Gabe, UX Peak § 3).
- **«Escríbenos si… / no nos escribas si…»** para que se autoseleccionen (Crawford).

## 7. Diseño que lleva a la acción

El diseño de conversión no es que quede bonito: es que el ojo vaya, en orden, a la oferta, a la prueba y a la acción, y que la página parezca de fiar. Lo que es solo oficio visual está en `diseno-web`; lo de parecer cara, en `premium`.

**Evidencia (NN/g; manda sobre el criterio de abajo cuando choquen):**
- **Con ofertas parecidas, el diseño decide:** 4 de 5 eligieron el servicio con fotos cuidadas y espacio en blanco; erratas y enlaces rotos hunden la credibilidad (*trustworthy-design*, cualitativo). Lo atractivo se percibe más usable, pero no tapa una tarea que falla (*aesthetic-usability-effect*).
- **El 80 % de la mirada se queda sobre el pliegue** y solo se baja si lo de arriba promete (*scrolling-and-attention-original-research*, 2010, confirmado en 2024; *homepage-design-principles*).
- **Lo pulsable tiene que parecerlo:** con botones fantasma y enlaces como texto, 22 % más tiempo y 25 % más fijaciones para encontrar dónde pulsar (*flat-ui-less-attention-cause-uncertainty*).
- **Las fotos que informan se miran; las decorativas, no.** El equipo real se mira más que su biografía; el stock genérico se salta (*photos-as-web-content*). Hero con la obra o el producto real: el stock hace malinterpretar la oferta (*homepage-design-principles*). Todas las fotos con el mismo tratamiento (*imagery-in-visual-design*). Las de IA rinden como el stock, pero si el visitante sospecha que lo son, puntúa peor toda la web (*ai-generated-images*).
- **Pocas variaciones:** unos 3 tamaños y 3 niveles de contraste por pantalla; si todo contrasta, nada destaca (*visual-hierarchy-ux-definition*). El texto gris claro baja la legibilidad y la confianza y parece desactivado (*low-contrast*).
- **Se escanea en tarta de capas:** encabezados y subtítulos que se distinguen y cuentan la historia (*text-scanning-patterns-eyetracking*).

**Dónde cae el ojo**
- **Casi toda web confusa es un problema de jerarquía:** tamaño, contraste y espacio deciden qué se ve 1.º, 2.º y 3.º (Crawford). Ese orden sigue al del visitante: qué es → para mí → funciona → acción (§ 1).
- **Un punto focal por sección** (Crawford, a partir de Linear). Una sección vistosa que se lleva el ojo a una característica en vez de a la oferta cuenta otra historia (Crawford § 9).
- **El CTA es lo de mayor contraste de la página**, con un acento reservado a la acción; monocromo sin acento: no se sabe dónde pulsar (Crawford, Gabe, Self-Made; § 3). «El acento es diferencia, no propiedad»: si todo va en azul, nada destaca (Jain § 11).
- **Recorrido en Z** en la primera pantalla: logo → CTA de cabecera → titular → CTA (Crawford). Texto alineado a la izquierda para el escaneo (UX Peak § 6, Crawford § 8).
- **Las personas de las fotos miran hacia el titular o el botón**; si miran fuera, el ojo se va con ellas (Self-Made).

**El botón se ve, parece botón y se alcanza**
- **Ley de Fitts:** el CTA grande, cerca y sin enlaces apiñados; en móvil, abajo, en el arco del pulgar (Crawford, Gabe).
- **Lleno, del color de acción y con contraste real:** amarillo con texto blanco no llega (YC § 5); un botón fuera de la paleta delata (Crawford); brillo, degradado y sombra enormes en el botón parecen sin revisar (YC § 6).
- **Un campo que se pierde con el fondo** (el email del formulario de la hero) se rellena de color o se enmarca (Self-Made).
- **Nada que se confunda con lo que el usuario ignora:** una barra flotando abajo parece un banner de cookies (YC § 5); lo que parece interactivo y no lo es resta (YC § 6).

**La imagen enseña la oferta**
- **Producto, obra o equipo reales** antes que stock; capturas reales del producto, algo editadas, convierten más que iconos (Jain § 5); en capturas y vídeos, zoom en lo que importa (YC § 4). Fotos reales aunque imperfectas: el stock despierta «¿qué más no es real?» (Crawford).
- **La estética cuadra con el público:** «grandes call centers» con la imagen de un móvil parece de consumo; naturaleza para una empresa de limpieza no dice nada (YC § 5). El tono visual sigue al comprador, no al gusto del dueño (Crawford).
- **Fotos de una misma sesión y color dentro de la paleta** (Self-Made). Texto sobre foto con degradado y contraste medido, nunca sobre fotos que no controlas (Jain § 12, UX Peak § 8).

**Aire y densidad**
- **Abarrotar comunica desesperación;** huecos por relación: el título más cerca de su texto que del botón (Crawford, Gabe).
- **Pero «menos es más» es media verdad:** la densidad la marca lo que arriesga el comprador (§ 5); blanco sin contexto da diseños «premium y sin alma» (Sajid § 6), e imágenes grandes con poca información molestan la segunda vez (NN/g *aesthetic-usability-effect*).
- **Hero sin el 100 % de alto:** que asome lo siguiente en vez de escribir «haz scroll» (YC § 5).
- **Ritmo:** variar el formato de las secciones en vez de repetir imagen-texto (Jain § 5); imágenes que hagan detenerse a quien baja rápido (Stripe, `fuentes/equipos` § 6).

**Confianza que se ve**
- **Si se nota el cuidado en lo que ves, supones que está en lo que no ves**, también en B2B (equipos § 13). Los fallos pequeños rompen el halo de una empresa que trabaja bien (Crawford, caso Prova Health).
- **Señales de que nadie lo revisó** (YC § 6): mayúsculas mezcladas en botones, capturas de tamaños y sombras distintos, márgenes desiguales (UX Peak § 7); un elemento del pie más grande que el título de contacto (Crawford, caso London AV). «Si no controlas esto, ¿qué más se te escapa?»
- **El uniforme de la IA resta credibilidad:** eyebrow sobre cada título, serif cursiva con una palabra en color, seis tarjetas iguales, logos grises inventados, cifras redondas (Crawford § 9, Sajid § 8; escáner en `ux-craft`). Arreglo: una pieza central que **demuestra** el producto en vez de decorarlo (Sajid § 8).
- **¿Parece de otra época?** Color y tipografía viejos leen como empresa parada (Crawford, auditoría de IBridge).

**Móvil y movimiento**
- **Reordenar, no encoger:** titular y CTA antes que la imagen; el cuerpo de texto pequeño es el fallo típico (Crawford § 8). CTA fijo al bajar (YC § 2).
- **Nada se mueve al cargar** mientras el visitante va a pulsar o leer (Self-Made).
- **¿La animación ayuda al visitante o a tu ego?** Con la animación pausada, la página tiene que seguir explicando la oferta; fuera scroll secuestrado, parallax, slider rápido con texto y preloaders (Crawford § 7, YC § 6). Cómo animar: `movimiento`.

## 8. Páginas y piezas de captación

- **Orden de una página de captación:** resultado + contacto directo → ¿encajo? → la prueba más relevante → oferta → proceso → la confianza que les trajo → FAQ → la misma acción (Crawford). Bloque tipo: titular de problema o resultado → subtítulo → visual → pruebas → un CTA (Gabe).
- **Formulario de primer contacto:** nombre, email y una línea; cada campo extra pierde gente (Crawford). Largo solo si personaliza o filtra (Gabe). Cómo se comporta cada campo y cada error: skill `normas`.
- **Confirmación = el final que se recuerda (peak-end):** celebra lo hecho, dice qué pasa ahora y cuándo; cuidar también esperas y errores (Gabe).
- **Sobre nosotros con el foco girado:** «tienes este problema, así lo resolvemos, por esto puedes fiarte» (Crawford).
- **Proceso:** tantos pasos como haya de verdad, mejor en tiempo que numerados (Crawford).
- **FAQ:** las dudas de las últimas 10 llamadas o correos (Crawford).
- **Página de servicio:** título = nombre del servicio; primer párrafo, para quién y qué resuelve (Crawford; también sirve a buscadores e IA).
- **Menú:** cada elemento se entiende sin pensar; más de 7, demasiados; «Más» no significa nada (Crawford).
- **Varios públicos:** una bifurcación clara (Crawford, Market Fair).

## 9. Revisar y medir antes de rediseñar

- **No rediseñar sin diagnosticar:** encontrar dónde abandonan y arreglar esa fuga (Crawford). Dos preguntas: ¿la página me convence?, ¿el registro me hace echarme atrás? (Koomen, YC § 2). Y la conversión no se arregla solo en la landing: ¿el anuncio prometía otra cosa?, ¿qué pasa tras el botón? (Dill, YC § 2).
- **Una décima de segundo vale dinero** (con fuente): Deloitte para Google, 37 marcas, móvil 0,1 s más rápido = +8,4 % de conversión en retail. Antes de tocar nada, apuntar el valor de un cliente nuevo y los contactos por cada 100 visitas, y medir cada cambio contra eso (Crawford § 11).
- **Recorrer la ruta de cada tipo de cliente**, y al revés desde la confirmación, buscando callejones y frenos (Crawford, Self-Made).
- **Probar el formulario:** campo obligatorio vacío, envío real que llega a la bandeja que se lee, confirmación clara (Crawford).
- **Teclado y zoom:** Tab por toda la página, foco visible, se llega al CTA (Crawford). Señales de abandono: sin HTTPS, © viejo, noticias paradas, enlaces rotos.
- **Persuasión sí, trampas no:** urgencia, escasez o pérdida solo si son reales, y nunca para retener a quien quiere irse (UX Peak).
- **Medir:** separar «abrió contacto» de «envió»; calidad de las consultas, no solo cuántas; grabaciones para ver atascos; un cambio cada vez y anotado (Crawford). Prueba con alguien de fuera pensando en voz alta (Self-Made). Evidencia de usabilidad: skill `nng`.
- **Probar en grande antes que en pequeño:** primero versiones radicalmente distintas, luego personalización y al final detalles; la versión actual como control y esperar a que el resultado sea significativo. Solo cambiar titular y subtítulo dio un +12 % en un caso. Más fricción puede convertir mejor si filtra a quien no va en serio (Mobbin § 2, tests de paywalls).
- **Cinco preguntas:** ¿su único trabajo? ¿la primera pantalla dice dónde estoy, qué obtengo y por qué importa? ¿venden las palabras? ¿premium por lo quitado o barata por lo añadido? ¿rápida, encontrable y mantenida? (Crawford)

## Antipatrones rápidos

| Antipatrón | Arreglo | Autor |
|---|---|---|
| Titular en pregunta o eslogan vacío | Afirmación con la oferta y la categoría | Crawford |
| 5 CTA rivales con el mismo peso | Un destino; primario en 3 sitios, secundario discreto | Crawford, Gabe |
| Botón fantasma como acción principal | Botón lleno del único color de acción | Self-Made |
| «Saber más», «Enviar» a ciegas | Verbo + objeto; qué pasa después junto al botón | Crawford, Gabe |
| Página «Testimonios» aparte | Prueba en el punto de duda | Crawford |
| Lo mejor al final de la home | Hero con oferta, prueba y CTA | Crawford |
| Formulario largo de primer contacto | Nombre, email y una línea | Crawford |
| Página seria reducida a titular y botón | Lo que el comprador necesita según su riesgo | Crawford |
| «Reservar una demo» como primer y único paso | Capturas o vídeo corto antes; la demo como segundo paso | van Dijk (YC) |
| Botón que abre el formulario en un popup | Campo de email o caja de prompt abierta en la página | Koomen, Danilevich (YC) |
| Testimonios en Title Case sin empresa | Citas reales con nombre, cargo y empresa | van Dijk (YC) |
| Lo importante en pestañas o en un carrusel automático | En la página; si avanza solo, que pare con el ratón | Koomen, van Dijk (YC) |
| Con los ojos entornados, todo es una mancha | Decidir 1.º, 2.º y 3.º; el CTA, lo de más contraste | Crawford, Self-Made |
| El color del CTA también en lo decorativo, o un botón fuera de la paleta | Un acento reservado a la acción | Crawford, Jain |
| Stock o imagen ajena al servicio en la hero | Obra, producto o equipo reales | NN/g, Crawford |
| Texto gris claro para que parezca sobrio | Contraste AA; quitar peso con tamaño, posición o aire | NN/g, Crawford |
| Hero al 100 % de alto con «Scroll» escrito | Que asome la sección siguiente | YC |
| Mayúsculas, sombras y márgenes que cambian de una sección a otra | Una pasada de coherencia: el descuido resta confianza | YC, UX Peak |
| Animación que se lleva el ojo o retrasa el CTA | Quitarla, o que enseñe algo del producto | Crawford, Sajid |
