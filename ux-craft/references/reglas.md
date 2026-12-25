# Reglas comunes a web y móvil

## Reglas comunes a web y móvil

### Movimiento
- **Solo cuando comunica**, sin animación en lo que se hace cientos de veces al día, sin `ease-in`, ≤ 300 ms, solo `transform`/`opacity` y respetando reducir movimiento. Cómo hacerlo y revisarlo: las skills de animación de Emil (`~/.claude/skills/global/emil.md`).

### Velocidad percibida
- **Límites de respuesta** (Miller 1968, Card 1991, NN/g): hasta 0,1 s se siente instantáneo, hasta 1 s no rompe el hilo, a partir de 10 s pide barra de progreso. Superhuman apunta a menos de 100 ms por acción y lo mide como *porcentaje de eventos bajo 100 ms*, no con percentiles.
- **Interfaz optimista:** pinta el resultado al instante y revierte si falla (el like de Instagram). **Excepción:** recursos escasos que el servidor puede rechazar (una plaza, un pago, stock). Ahí se muestra estado pendiente o se reserva el recurso en el servidor.
- **Trabajo anticipado:** Instagram subía la foto mientras el usuario escribía el pie de foto (Mike Krieger, 2011). Precarga lo probable.
- **Datos en local y sincronización detrás:** Linear guarda una copia del espacio de trabajo en el navegador y nunca enseña pantallas de carga; «si la tinta saliera un segundo después, el bolígrafo no serviría» (`fuentes/equipos/guia.md` § 3).
- **Indicadores de carga anti-parpadeo:** si se sabe que tarda menos de 1 s, sin indicador (Primer, NN/g). Si no se sabe, sale a los 300 ms y dura al menos 500 ms (dentro de lo que pide [Vercel](https://vercel.com/design/guidelines): 150–300 y 300–500).
- **Skeleton solo si la carga es perceptible y reproduce el contenido final exacto** (evita saltos de layout). No acorta la espera percibida: en el test de Viget quedó peor que el spinner. Con datos locales que cargan al instante, sobra.

### Feedback, copy y errores
- **Deshacer mejor que confirmar:** los diálogos se aceptan por costumbre y no protegen (Aza Raskin, 2007; Gmail). Deja el diálogo solo para lo irreversible y grave.
- **Toast solo para lo que no se ve en la vista** (guardado en segundo plano, deshacer). Los errores de validación van junto al campo, y confirmar un cambio que ya se ve sobra.
- **Botones con verbo y objeto:** "Cancelar reserva", "Eliminar socio"; no "OK", "Sí" ni "Confirmar". Etiquetas y títulos en voz activa y cortos. Monzo pone un máximo de 3 palabras en botones.
- **Mínimo texto en la UI, solo lo estrictamente necesario.** Si quitar una palabra no cambia lo que el usuario entiende o puede hacer, sobra. Suele sobrar:
  - Títulos de pantalla que repiten la pestaña o la ruta ("Inicio", "Perfil", "Ajustes" encima de la pantalla "Inicio", "Perfil", "Ajustes"). La barra de navegación ya dice dónde estás.
  - Numeración decorativa ("01", "02", "03") en secciones, tarjetas, pasos o listas. Solo se numera si el orden importa al usuario (pasos de un proceso).
  - Subtítulos, eyebrows, descripciones o frases de ayuda que explican lo evidente.
  - Etiquetas junto a un icono que ya se entiende, ni saludos, eslóganes o relleno.
  Si una pantalla necesita ese texto para entenderse, el fallo está en la estructura (orden, agrupación, jerarquía o el nombre del control): se arregla eso y después se quita el texto. Se queda solo el que da información que el diseño no puede mostrar: el formato de un campo, la consecuencia de una acción, por qué falló algo o la etiqueta de un icono que no es estándar.
- **Los errores dicen qué pasó y cómo arreglarlo**, y si se puede ofrecen el botón que lo arregla (Shopify Polaris, Vercel).
- **Estados vacíos que enseñan:** explican qué va a haber ahí y llevan directos a la acción que lo llena (NN/g). La sección vacía se enseña, no se oculta.
- Marcas de IA en el texto (vocabulario, tríadas, em dashes, saludos con emoji): `copy.md`.

### Medidas: una escala y el mismo valor para el mismo papel
- **Ninguna medida suelta.** Espaciados (padding, margin, gap), radios, alturas de control, tamaños de icono y de letra, grosores de borde y sombras salen de la escala del proyecto, no de un valor a ojo (13, 14, 18, 22 px). Si el proyecto no tiene escala, base 4: 4, 8, 12, 16, 24, 32, 48, 64. Material alinea los componentes a 8 dp y los iconos y el texto a 4 dp; Atlassian usa base 8 px y pide tokens en lugar de píxeles; Carbon: salirse de la escala "should be avoided whenever possible".
- **Pasos que se distinguen:** dos valores contiguos de la escala se separan al menos un 25 % (Refactoring UI). 14 y 16 no son dos decisiones distintas; uno de los dos está mal.
- **El mismo papel, el mismo valor, en toda la app:** el margen lateral de las pantallas, el relleno de las tarjetas, la separación entre secciones, entre campos y entre etiqueta y campo son los mismos. Si una tarjeta lleva 16 de relleno y otra del mismo tipo 20, hay que igualarlas.
- **Igual no es uniforme:** la diferencia de espacio es lo que agrupa (más entre grupos que dentro, `claridad.md` § 3). Lo que se fija es el valor de cada nivel (dentro de un grupo, entre grupos, entre secciones), y ese valor se repite en todas las pantallas.
- **Radios: pocos y por tipo de elemento.** Dos o tres valores más la cápsula. Todos los botones con el mismo radio, todos los inputs con el mismo, todas las tarjetas con el mismo; un botón y un input que van juntos comparten radio y altura. Material 3 asigna a cada componente un nivel de su escala de radios y Radix Themes deriva todos de un solo ajuste. Cápsula o círculo solo donde la forma significa algo (avatar, chip, toggle; `slop.md` § 3).
- **Esquinas concéntricas:** radio interior = radio exterior − relleno. El hijo no tiene más radio que el padre (Apple WWDC25, Vercel).
- **Alturas e iconos en tamaños fijos:** los controles que comparten fila (botón, input, select) miden lo mismo, y los iconos van en 2–3 tamaños (p. ej. 16, 20, 24) según el texto al que acompañan.
- **La única excepción es el ajuste óptico** de ±1 px cuando la geometría no coincide con lo que se percibe (`web.md` § 7). Es una corrección puntual, no un paso nuevo de la escala.
- **Se comprueba con inventario, no a ojo:** lista los valores distintos de cada propiedad en lo que se revisa (`p-*`, `gap-*`, `rounded-*` y valores arbitrarios `[13px]` en Tailwind; `padding`, `margin`, `gap`, `borderRadius`, `height` en estilos). Cada valor fuera de la escala, o distinto para el mismo papel, es un **Corregir**. Si la escala no existe, se crea en el archivo de tokens en vez de arreglar valor a valor.

### Tipografía y color
- **Cifras tabulares** en números que cambian o se comparan; **color con significado fijo** y no como único portador de información. El resto (escala, interlineado, paleta, modo oscuro): skill `diseno-web`.

### Accesibilidad base (WCAG 2.2 AA es la referencia legal)
- Contraste 4.5:1 en texto y 3:1 en iconos, bordes de controles y anillo de foco.
- Todo lo que se hace con un gesto o arrastre tiene alternativa con un toque o clic (WCAG 2.5.7).
- Se puede pegar en todos los campos, incluidos contraseña y códigos de verificación (WCAG 3.3.8).
- El placeholder no sustituye a la etiqueta.
- **Espectro de personas** (Microsoft): una misma limitación puede ser permanente, temporal o de la situación. Diseñar para una mano sirve a quien tiene un brazo, a quien lleva un yeso y a quien sujeta algo.
- **Necesidades que cambian a mitad de tarea:** dentro de un mismo grupo hay necesidades distintas y cambian sobre la marcha (T-Mobile: tres modos conmutables sin salir de la llamada y respuestas rápidas de un toque). Modo oscuro no es invertir: parejas de texto y fondo que aguanten en ambos. «Trata los bordes de tu público como si fueran el centro» (`fuentes/equipos/guia.md` § 12).
- **Nada de «versión accesible» aparte:** las mismas tareas para todos, por caminos distintos; mejor que los componentes traigan de serie contraste y zona táctil para que nadie tenga que elegir entre accesibilidad y la siguiente función (Google, Material; `fuentes/equipos/guia.md` § 9).
