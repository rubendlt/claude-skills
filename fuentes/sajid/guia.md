---
name: sajid-ui
description: >-
  Tips de UI y de CSS sacados de los vídeos de Sajid (@whosajid, diseñador y desarrollador web) y de su web iamsajid.com:
  color con tonos en HSL/OKLCH y profundidad (capas, highlight, sombras dobles), tipografía con pocos tamaños, escala de
  espaciado en rem, tarjetas (cuándo sí, radios, rejilla, precios), dashboards que responden preguntas, «menos es más»
  matizado, la web premium frente al uniforme de la IA, layout responsive con flex/grid y animación web paso a paso.
  No es una skill: alimenta a diseno-web, premium, paneles, conversion y movimiento.
---

# Sajid: UI práctica con el CSS que la hace

## Índice

- Cómo leerla
- 1. Color
- 2. Profundidad: lo más barato para pasar de «normal» a «bueno» (wcZ6, vvPk)
- 3. Tipografía (9-oe, qyom, NJGL, DBJo)
- 4. Espaciado (-O1d, qyom, NJGL)
- 5. Tarjetas: cuándo y cómo (FAGD = `/ui-cards`)
- 6. «Menos es más» es media verdad (OCgt, 9zt_, qyom)
- 7. Dashboards (H0hh, OCgt, wcZ6)
- 8. Web premium frente al uniforme de la IA (DBJo)
- 9. Proceso, referentes y estructura (qyom, OjEg, NJGL, 41IM, l04d, -uyI, Kkjp)
- 10. Responsive y CSS útil (l04d, AmY3, xyA-, PgxT)
- 11. Animación web (hZh-, `/motion-design`)
- 12. Los estados que se olvidan (3OxM)
- Choques y matices

Tips de **20 de sus 26 vídeos** (leídos enteros por subtítulos el 03/12/2026; 3OxM, el 19/12) y de las páginas de su web con contenido (`iamsajid.com/ui-cards`, `/motion-design`, `/ui-colors`, `/colors`). Agrupados **por problema, no por vídeo**. Las abreviaturas (vvPk, FAGD…) remiten a `references/fuentes.md`.

## Cómo leerla

1. **Es criterio de un diseñador que además programa**, no investigación. Sus números (L 60 %, 0,25 rem, filas al doble que columnas…) son reglas de bolsillo suyas. Para evidencia de usabilidad, `nng`; para medidas de plataforma, `normas`.
2. **Su sello:** cada consejo visual viene con la propiedad CSS que lo resuelve. Lo marcado `[CSS]` es técnica; compruébala en el navegador objetivo antes de darla por buena (`corner-shape` y `text-box` no están en todos).
3. **Su ámbito es la UI de producto** (dashboards, ajustes, tarjetas) más que la web editorial. Su escala de tipo plana y su «sigue las convenciones» valen para producto; en una web de identidad, manda el proyecto.
4. **Mobbin patrocina 6 vídeos** (DBJo, qyom, -uyI, OCgt, H0hh, l04d) y Framer uno (hZh-): sus recomendaciones de herramienta llevan sesgo comercial. El principio de fondo (mirar referentes reales antes de diseñar) sí es suyo y constante.
5. **No menciona WCAG ni `prefers-reduced-motion`** en ningún vídeo. Sus texto atenuado y sus animaciones se aplican midiendo contraste y respetando la preferencia de movimiento (reglas en `ux-craft` y `movimiento`).

---

## 1. Color

**Tres familias bastan** (vvPk)
- **Neutros** (fondo, texto, bordes: casi todo), **un color de marca** (acciones principales y algo de carácter) y **semánticos** (estados). Lo que de verdad se usa son **tonos** de esos colores: hover, fondos, degradados.
- **Grises + un acento elegido por ti gana al arcoíris:** uno, dos como mucho (DBJo). Netflix: negro, blanco y rojo (NJGL). Acento el **5-10 %** de la superficie: botones, iconos, gráficos (NJGL). Otros vídeos suyos dicen «cuatro colores» (OjEg, AmY3, `/colors`): cuentan texto y fondo como colores; el acento sigue siendo uno.
- **El acento sale del producto:** en una app de vinilos, de la portada del disco; al elegir otro disco, la web entera cambia de color (DBJo).
- **No hace falta psicología del color:** un oscuro y un claro para texto y fondo, y que sea legible y no agobie (qyom).

**Formato: HSL u OKLCH, nunca hex para construir la paleta** (vvPk, 9-oe, AmY3)
- En hex, tres grises casi iguales tienen códigos sin relación. En HSL se generan tonos tocando **solo la luminosidad**: hover más claro = subir L, sin abrir la rueda.
- **OKLCH es mejor:** HSL pierde saturación percibida en los tonos muy claros y muy oscuros; en OKLCH los pasos se ven naturales. Croma en UI: casi nunca más de **0,15-0,2** (vvPk). Tailwind v4 lo usa por defecto.
- **Neutros = saturación 0**; el matiz se decide **al final**: primero luminosidades, después teñir la paleta (fría y vibrante o cálida y neutra) (vvPk). Grises **ligeramente teñidos de azul** en un dashboard (H0hh).
- **Paleta por matiz** (`/colors`, AmY3): terciario y acento a ±60° del primario.

**Capas y modo oscuro/claro** (vvPk, 9-oe, wcZ6)
- **Oscuro (HSL, S = 0):** base L 0 %, superficie L 5 %, elevado L 10 %. **Lo más claro parece más cerca**: reservarlo a lo importante.
- **Títulos a L 90 %, no 100 %** (el blanco puro cansa); texto secundario hacia **L 60-70 %** (9-oe). Medir contraste: él no lo hace.
- **Pasar a claro: 100 − L como punto de partida** y luego corregir a ojo: en claro también lo elevado es lo más claro y la base lo más oscuro (la luz viene de arriba) (vvPk).
- **Nombres de tokens que valen en ambos temas:** `bg-dark` siempre el más oscuro, `bg` y `bg-light` el más claro, en los dos modos; texto `text` / `text-muted`; bordes `highlight`, `border`, `border-muted`; acción `primary` / `secondary`; alertas `danger`, `warning`, `success`, `info` (`/ui-colors`).
- **Tema por defecto en `:root`, el otro en una clase del `body`** o en `@media (prefers-color-scheme)` [CSS] (vvPk, AmY3).
- **No ignorar el modo claro aunque tú uses oscuro:** es el de la mayoría (wcZ6, H0hh). Un color que funciona en oscuro puede fallar en claro: su línea de gráfico amarilla pasa a azul en claro (H0hh).

## 2. Profundidad: lo más barato para pasar de «normal» a «bueno» (wcZ6, vvPk)

- **Receta:** 3-4 tonos del mismo color subiendo L en pasos de ~0,1 (OKLCH) + sombras. Lo más claro, encima. Pasar de medio a bueno cuesta mucho menos que de bueno a excelente: la profundidad es el punto dulce (wcZ6).
- **Tres tonos para una pantalla:** `bg-dark` para la página, `bg` para las secciones, `bg-light` para los elementos interactivos, «que son los que forman la interfaz» (wcZ6).
- **Con capas de color sobran los bordes** en los elementos claros. Una etiqueta «Pro» no necesita borde: basta un tono más claro (wcZ6).
- **Highlight:** borde superior más claro que simula luz desde arriba; en controles, `inset` claro arriba (vvPk, wcZ6). En claro, el highlight se ve como un borde corriente: subirlo al máximo y fundir el borde normal con el fondo (vvPk).
- **Sombras siempre dobles:** una oscura y corta + una clara y larga, con transparencia. La pequeña se siente más natural que las grandes. Sombra mayor en hover (vvPk, wcZ6).
- **Elevar y hundir:** lo seleccionado (opción de radio, pestaña) sube con inset claro arriba + sombra oscura abajo; una tabla o una pista de barra de progreso se **hunde** con inset oscuro arriba y claro abajo y fondo algo más oscuro (wcZ6).
- **Dashboard en claro:** oscurecer el fondo de página y luego **atenuar** las piezas secundarias (la tabla, un tono más oscuro) para que no salte todo a la vez (wcZ6).
- **En oscuro las sombras no se ven:** la elevación la da el tono más claro de la tarjeta, más un borde fino si hace falta (H0hh).
- **Degradado sutil:** con los propios colores de fondo; si distrae, solo en hover (vvPk). Para teñir una tarjeta, cambiar el matiz con la misma luminosidad (OCgt).

## 3. Tipografía (9-oe, qyom, NJGL, DBJo)

- **Es el 80 % del resultado:** casi toda UI es texto y botones (9-oe).
- **Base 14 o 16 px y subir o bajar 2 px cuando haga falta.** Tres tamaños + peso + color hacen una UI entera; YouTube: todo a 14 px salvo título y canal. No hace falta escala modular larga **en producto** (9-oe). Método: todo al tamaño de cuerpo, subir lo importante, bajar lo menos relevante (NJGL).
- **Cuatro palancas para agrupar y separar:** tamaño, color, espaciado (proximidad) y peso (9-oe).
- **Enfatizar restando:** blanco sobre negro ya es el máximo; para que el título destaque, **atenuar lo demás**. Orden: color, luego peso, luego tamaño; cambios pequeños bastan (qyom, 9-oe).
- **Si un texto grande y grueso se siente duro, bajar el peso, no el tamaño.** Si a tamaño real algo pequeño no se lee, darle peso (9-oe).
- **Etiqueta por jerarquía del documento, estilo por jerarquía visual:** no todos los H1 se ven igual; un H3 puede ser mayor que un H2 (9-oe, qyom).
- **El interlineado hace de margen** entre textos: en la mayoría de casos no hace falta añadir gap. Interlineado inverso al tamaño (9-oe, qyom) [CSS].
- **`rem` para tamaños y márgenes**, que respetan el tamaño de letra del usuario (9-oe, qyom) [CSS].
- **Sin texto centrado** en párrafos ni en tamaños pequeños (qyom).
- **Una fuente es lo seguro** (NJGL, OjEg). **Para tener voz: una display con personalidad para titulares + una de cuerpo legible** (DBJo). La fuente dice una verdad del producto: herramienta de precisión → grotesca «de ingeniería» (Space Grotesk + JetBrains Mono para código); app de vinilos → serif dramática de alto contraste. Inter en todo es seguro y por eso no dice nada (DBJo).
- **Diseñar con el contenido que cambia:** dígitos y longitudes reales (9-oe).

## 4. Espaciado (-O1d, qyom, NJGL)

- **Escala en pasos de 0,25 rem (4 px)**; nada de píxeles al azar. Todo divisible por 4 (NJGL) [CSS].
- **Empezar grande y bajar:** partir de 1,5 rem (qyom: 40 px → 20 → 12) y reducir. «Un poco de más espacio es mejor que un poco de menos» (-O1d).
- **Agrupar con el menor espacio posible y separar grupos con +1 rem** (o 2 si hay sitio). Tres botones a igual distancia hacen pensar a qué grupo pertenece cada uno (-O1d).
- **Regla de oro: el espacio interior nunca mayor que el exterior.** Hueco icono-texto de un botón ≤ su padding; gap entre tarjetas = padding interior para equilibrio (-O1d). Excepción: acciones opuestas (me gusta / no me gusta) pueden separarse más.
- **Peso óptico: padding horizontal 2-3× el vertical** en botones. El texto tiene «ruido» a los lados y la altura de mayúsculas limita el vertical; igual en los dos ejes se ve hinchado (-O1d).
- **Método:** padding de sección generoso → partir la UI en grupos → 1,5 rem entre grupos → 0,5 rem para lo muy relacionado, 1 rem para opciones que necesitan aire → reajustar el global al final (2 rem le sobró, bajó a 1,5) (-O1d).
- **Tres valores bastan para casi todo:** ~0,5 / 1 / 1,5-2 rem; 2 rem entre secciones. También dan radios ópticamente equilibrados (-O1d).
- **La consistencia gana a la exactitud:** con un valor «incorrecto» pero igual en todo, el diseño pasa; 20 px de gap en un sitio y 28 en otro, no (-O1d, NJGL).
- **Filas etiqueta-control con `space-between`**; la acción principal a la derecha, donde se espera; misma altura en controles de una fila (-O1d).
- **Lo que parece mucho espacio en un elemento suelto es poco cuando se escanea la UI entera** (qyom).

## 5. Tarjetas: cuándo y cómo (FAGD = `/ui-cards`)

**Las siete reglas**
1. **Si la tarjeta necesita la caja para sostenerse, arreglar antes el layout** (tamaños, huecos, jerarquía). YouTube no usa cajas: la miniatura ya tiene borde. Una caja alrededor de una lista no la ordena.
2. **La tarjeta más fuerte para lo más interactivo:** en una ficha de alojamiento, el formulario de reserva es la tarjeta real (tono más claro + sombra); el bloque del anfitrión, solo borde fino.
3. **Radio y padding se eligen juntos:** padding al menos igual al radio, o el contenido sobresale por la esquina.
4. **Responder la duda junto al botón:** una línea bajo el primario: «Aún no se te cobrará», «Cancela cuando quieras», «Sin tarjeta».
5. **Por cada campo: «¿pulsarían igual sin él?»** Si sí, fuera. Su ejemplo partía de 11 campos.
6. **Una tarjeta no arregla un diseño flojo.** No todo es tarjeta. Prueba: si el trozo tendría sentido en otra página, es tarjeta; un menú con sombra no.
7. **Elegir con los ojos → tarjetas; comparar cifras o leer nombres → filas.** YouTube: rejilla al navegar, filas en la búsqueda; Spotify, los dos. Encontrar el vuelo más barato en tarjetas cuesta más.

**Medidas y técnica**
- **Radio = decisión de marca:** más afilado, más serio; más redondo, más amable. Vercel ~6 px, Stripe 8 px en su tarjeta ancha, Apple 28 px en una pieza pequeña: tarjeta más grande no implica radio mayor.
- **Radio interior = exterior − padding** (mismo centro). Si sale negativo, poner un suelo: `border-radius: max(8px, calc(var(--r) - var(--pad)))` [CSS]. Con huecos grandes el ojo no compara las esquinas: probar pares como 8/12.
- **Esquinas tipo icono de Apple:** `corner-shape: squircle` (Chrome/Edge; el resto cae a esquina normal) [CSS].
- **Padding que se ve igual en los cuatro lados:** recortar el interlineado con `text-box: trim-both cap alphabetic` [CSS].
- **Rejilla de tarjetas: hueco entre filas ≈ el doble que entre columnas** (`column-gap: 16px; row-gap: 32px`), para que cada título se lea con su foto (como YouTube) [CSS].
- **Foto a sangre:** quitar el padding a la imagen y dejarlo solo en el texto; quitando la caja entera, la imagen ya hace de tarjeta.
- **Contenido real:** `aspect-ratio` + fondo de reserva en la foto para que nada salte al cargar; icono sobre foto con relleno oscuro semitransparente y trazo blanco (se ve sobre foto clara y oscura); **«Nuevo» en vez de «0,0»** sin valoraciones.
- **Tarjeta entera clicable sin anidar botones:** la tarjeta `position: relative`, el enlace con `::after { inset: 0 }`, los botones internos `position: relative; z-index: 1` [CSS].
- **Formulario de reserva fijo:** `position: sticky; top: 24px; align-self: start` (sin lo último se estira en la rejilla) [CSS].
- **Tarjetas de precio:** un solo botón relleno (el siguiente paso obvio), borde de color + tono más claro para el plan recomendado: «la decisión está medio tomada antes de leer». Alinear precios y botones con textos desiguales: `grid-template-rows: subgrid`; `margin-top: auto` falla si hay contenido bajo el botón [CSS].
- **Una tarjeta más grande da el primer vistazo** («léeme primero»); con container queries, la tarjeta grande pasa a foto al lado del texto (`min-width: 480px`) [CSS].
- **Tarjeta de métrica:** una cifra protagonista con contexto (% de cambio), las secundarias en columna, línea de progreso.

## 6. «Menos es más» es media verdad (OCgt, 9zt_, qyom)

- **Sirve a los juniors** porque quitar obliga a preguntar si cada elemento aporta. Convertido en estética (mucho blanco, sin bordes, sin color ni contexto) da diseños «premium y sin alma» (OCgt).
- **Menos elementos ≠ más simple:** a veces hace falta mucha información para decidir (sliders, casillas), otras un solo botón. A veces añadir simplifica: pestañas agrupadas por relación con iconos, contenedor en la activa y un deslizamiento al cambiar (OCgt).
- **Texto con jerarquía (una cosa en negrita, una en color, el resto atenuado) se siente más simple** que el mismo texto plano (OCgt).
- **No ocultar contexto por limpieza:** resultados de búsqueda con fragmento y migas de pan; «0 resultados» por una errata es pereza: sugerir resultados. Estado vacío con dirección, no «sin datos». Carga: **nombrar el paso exacto y el progreso real**, no un spinner (OCgt).
- **Pared de texto (tarjeta de embarque):** todo con el mismo estilo y atenuado → subir lo que se necesita primero → quitar etiquetas redundantes (el logo dice la aerolínea) → destacar los códigos de ciudad con icono de avión → lo menos crítico abajo → color solo en el estado del vuelo → espacios que hagan «bolsillos» de información (OCgt).
- **Buen diseño = el menor posible** (qyom) y **«no me hagas pensar»** (9zt_): convenciones (lupa = buscar, navegación arriba o lateral, botones que parecen botones, acción principal siempre en el mismo sitio), la opción correcta es la más obvia porque la gente pulsa la primera razonable. Simple no es minimalismo hasta lo inútil.
- **Texto clicable, subrayado** (9zt_).

## 7. Dashboards (H0hh, OCgt, wcZ6)

- **Primero dónde va cada cosa, luego cómo se ve.** Su dashboard tenía 9 filtros y 2 botones antes de los datos: los filtros van en columna junto al gráfico que modifican; las cifras, lo primero (H0hh).
- **Un dashboard sin acabar hace desconfiar de los datos:** controles nativos sin estilo, otra fuente en los desplegables, bordes gruesos, el mismo azul en exportar, pestaña activa, paginación y barras (H0hh).
- **Gris primero; color y tamaño solo donde signifique algo.** Azul para datos y lo activado; gris para botones, pestañas y paginación. Un radio para controles y uno mayor para tarjetas (H0hh).
- **Ninguna cifra sin contexto:** «24K visitantes» ¿es bueno? Cambio frente al periodo anterior bajo el número. Su versión: un solo color, flecha para la dirección y tono más apagado para lo malo (choca con la convención rojo/verde que él mismo enseña en Squarespace y otras: ver matices) (H0hh).
- **Un gráfico responde en un segundo:** barras sin escala → línea con cuadrícula suave, tooltip con el valor real y la semana anterior en gris discontinuo. Una línea azul fina tiene poco contraste en oscuro (H0hh).
- **Fuera los controles que hacen el mismo trabajo:** filtro duplicado con una pestaña, tres formas de elegir fecha, selector de tipo de gráfico (elígelo tú), botón «Aplicar» (actualización en vivo). Control justo: toggle para comparar, casillas para varias métricas, slider con lo que se gana y pierde en los extremos («más rápido» / «más preciso») (H0hh).
- **Lo que espera de una app seria:** hover en todo lo clicable y en filas, cifras a la derecha, iconos en la navegación, selector de espacio de trabajo, búsqueda, migas, perfil con foto abajo junto a ajustes, logos junto a cada referente, piezas lado a lado para que quepa en una pantalla (H0hh).
- **Gráficos con ejes, tooltips y contexto:** «el de la izquierda es fácil de diseñar, el de la derecha fácil de usar» (OCgt).

## 8. Web premium frente al uniforme de la IA (DBJo)

- **Una web de IA es una página hecha de valores por defecto; premium es que alguien tomó decisiones.** El uniforme: degradado índigo-violeta tras la hero, titular centrado, tres tarjetas con emoji en cuadrado redondeado, fila de logos grises inventados, estadísticas grandes inventadas, rayas largas (—) en el texto.
- **Seis pasos, cada uno cambia un default por una decisión:** 1) **tipo** con trabajo (ver § 3); 2) **layout** fuera del centrado total: alineado a la izquierda, con el lado derecho de la hero para una pieza que enseñe el producto; 3) **color**: matar el degradado, grises + un acento donde se lo gana; 4) **contenido**: frases que solo valen para este producto («Espaciado que nunca se rompe. Una escala detrás de todo lo que publicas» frente a «Todo lo que tu sistema de diseño necesita»); logos inventados → formatos a los que exporta de verdad; cifras inventadas → un fragmento real de lo que genera; 5) **firma**: la pieza central **demuestra el producto** (un generador de escala en vivo con un antes/después «valores al azar / valores de la escala»), no lo decora; 6) **oficio**: llevar esa decisión a toda la página (bento con piezas del sistema en movimiento en vez de tres tarjetas).
- **El movimiento también necesita un trabajo:** cada animación enseña algo verdadero del producto.
- **Revisar nombrando lo que falla:** «una vez que puedes nombrarlos no puedes dejar de verlos».

## 9. Proceso, referentes y estructura (qyom, OjEg, NJGL, 41IM, l04d, -uyI, Kkjp)

- **No empezar por la cabecera:** empezar por la función clave o el argumento de venta (a menudo un titular, un campo y un botón) y construir alrededor (qyom).
- **Diseñar con el contenido final, nunca con lorem ipsum:** un espaciado perfecto en una tarjeta es un desastre en otra (qyom, OjEg). Audiencia y problema primero: de ahí salen titulares, imágenes y si hacen falta tarjetas (OjEg).
- **Hero:** titular que responde qué problema de hoy resuelves + 2-3 frases + imagen o demo + CTA visible. Un buen titular suele ser una oferta que la competencia no tiene o la respuesta a una duda común («Sin anuncios. Sin riesgos para tu privacidad.») (OjEg).
- **Cada sección con un propósito:** si explica, palabras simples; cada titular responde una duda real (OjEg).
- **Diseño repetible:** pocos componentes reutilizados (una sección de dos columnas en versión normal e invertida resuelve media web); repetir layout, fuente y color; «el buen diseño se repite» (NJGL, -uyI, Kkjp).
- **Sistema mínimo:** colores, fuentes y espaciado como variables; nunca `black` ni `40px` sueltos; dos botones y dos enlaces (primario y secundario) (qyom, -uyI) [CSS].
- **Boceto de cada sección en cada tamaño antes de programar:** ¿qué pasa entre 1 y 3 columnas? Hacerlo en código lleva a quedarse con «lo suficiente» (l04d).
- **Originalidad en dosis pequeñas:** color, tipo, una microinteracción, cómo cargan las imágenes. Tomar un patrón que funciona y ejecutarlo mejor; no evitar algo porque la competencia lo hace (41IM).
- **Referentes de producción, no de escaparate:** pantallas reales filtradas por sector y pieza (p. ej. testimonios en finanzas: pocos, con cara y lenguaje llano), y la competencia; Dribbble y Behance traen diseños sin probar (qyom, xyA-, PgxT). Comprobar el referente en móvil (xyA-).
- **Probar con alguien:** enseñar la captura y preguntar cuál se lee mejor (OCgt, 9-oe); test con la tarea en tu app y en la de la competencia para convencer al cliente (9zt_).
- **Con IA:** pedir una revisión («no parece profesional») y luego iterar por problemas concretos (espaciado → jerarquía → botones), ajustando tú los valores; validar el movimiento en el navegador, que en Figma engaña (LoWn, Lxeh).
- **Bonito no es la meta** (NJGL): webs feas con decenas de millones de visitas ganan por contenido y propósito. Lo útil del argumento: contenido y facilidad de uso primero; lo discutible: que el cuidado visual no importe (ver matices).

## 10. Responsive y CSS útil (l04d, AmY3, xyA-, PgxT)

- **Todo son cajas en filas y columnas:** dibujar el árbol padre-hijos antes del HTML; flex por defecto (`flex-wrap: wrap` + `gap`), grid cuando se quiere estructura rígida (l04d).
- **Tarjetas del mismo ancho en 1, 2 o 3 columnas sin media queries:** `repeat(auto-fit, minmax(min(400px, 100%), 1fr))` (l04d) [CSS].
- **Gotcha de flex:** con `flex-grow: 1` en todos, el más grande se queda el sobrante (por `flex-basis: auto`): fijar `flex-basis` (l04d) [CSS].
- **Media queries solo para lo que flex/grid no resuelven**, al final del CSS; sticky dentro de un padre flex necesita `align-self: flex-start` (l04d) [CSS].
- **Nativo antes que JS:** `<dialog>` con `showModal()`, `<details>/<summary>`, `<datalist>`, `<progress>`/`<meter>`, `inert`, `inputmode` para el teclado correcto, `<picture>` con versión recortada para móvil, WebP, SVG para iconos, `text-underline-offset`, hover dentro de `@media (hover: hover)` (AmY3) [CSS]. El `title` como tooltip no sirve en táctil ni teclado.
- **`max-width` + `margin: auto`** para que el contenido no ocupe todo el ancho; imagen con `width: 100%` (PgxT) [CSS].

## 11. Animación web (hZh-, `/motion-design`)

- **Toda animación combina pocas primitivas:** traslación, rotación, escala, sesgo, morph, opacidad, desenfoque, brillo, color, recorte/máscara y perspectiva (`/motion-design`).
- **Curvas:** las de palabra se quedan cortas; `cubic-bezier` con editor visual. En la curva, la y dice cuánto avanza y la x cuándo. Base `cubic-bezier(0.4, 0, 0.2, 1)`; más marcada `(0.6, 0, 0.2, 1)`; su favorita, con rebote, `(0.3, 0.8, 0.2, 1.3)` (y2 > 1 = se pasa y vuelve, da peso) (`/motion-design`, hZh-).
- **Animar es cuestión de timing:** en «añadir al carrito», la imagen vuela 700 ms y el contador cambia **cuando llega**, no al pulsar; luego un pulso en el icono. Encadenar piezas con retardos (0,3 s, 0,6 s, 1 s) (hZh-).
- **3D creíble:** `perspective: 800px` (100 px es «el libro pegado a la nariz»), `transform-style: preserve-3d`, `backface-visibility: hidden` en el giro de tarjeta (hZh-) [CSS].
- **Fondo activo que se desliza** entre enlaces: un elemento fantasma que JS coloca midiendo el enlace y CSS suaviza (hZh-) [CSS]. Mejor con `transform` que con `left`/`width`.
- **SVG:** `offset-path` para mover por un trazado; dibujar un trazo con `pathLength="1"` + `stroke-dasharray: 1` animando `stroke-dashoffset` de 1 a 0; morph solo con el mismo número de puntos (shapeshifter.design los iguala); disparar desde un `<button>`, no desde el SVG (hZh-) [CSS].
- **Error y éxito en campos:** sacudida con `translate` en el fallo, el mismo mecanismo con clase de éxito (hZh-).
- **El CSS es como la sal** (xozC): sin él no se puede, de más estropea la experiencia; empezar por animaciones simples (xyA-).

## 12. Los estados que se olvidan (3OxM, 17/12/2026)

Una pantalla con datos se diseña en cinco versiones: **cargando, vacía, error, desbordada y cargada**; la de carga es la que se ve siempre primero.

- **Cargando:** mantener la página (título, menú, buscador) y cambiar solo la caja de los datos; un spinner a pantalla completa hace perder dónde estás. El spinner espera **500 ms** antes de salir (casi siempre los datos llegan antes) y, si sale, se queda al menos **200 ms** para no parpadear. Esperas largas (primera sincronización de cinco bancos): decir qué hace y cuánto falta.
- **Esqueleto sacado del contenido real**, mismas alturas y columnas, para que nada salte al llegar; lo que ya está en la página (títulos, etiquetas) no se pone en gris.
- **Al refrescar, no quitar lo que el usuario ya tenía:** filas viejas atenuadas hasta que lleguen las nuevas.
- **Actualización optimista** en lo que casi nunca falla (marcar como pagado): el check sale al momento y se guarda detrás; si falla, se deshace y se avisa. Nunca en pagos ni borrados.
- **Tres vacíos distintos, tres mensajes:** primer día (titular de 3-4 palabras, una frase de ~13 sobre qué va aquí y cómo llega, un botón que lo hace: lo cumplen 14 de 16 estados vacíos que contó), búsqueda sin resultados (repetir lo buscado y botón para limpiarla) y «todo hecho» (decirlo y que se sienta bien).
- **`null` mientras carga, `[]` solo si el servidor dijo cero;** un error tampoco se convierte en `[]`, o la pantalla miente («no tienes facturas») y luego aparecen.
- **Errores:** qué falló, en palabras normales, y de quién es la culpa; «Reintentar» (lo tienen sus 12 pantallas de error; la mitad solo decía «algo salió mal») y, si no basta, un ID del error con botón de copiar. **Romper solo la caja que se rompió** (si falla el gráfico, el precio y las reglas siguen); fallo parcial con su cifra («1 de 5 cuentas sin sincronizar»), su botón y una marca que se queda en el menú, porque el toast se va y el problema no.
- **Botón que envía:** mismo ancho, spinner dentro e ignora más clics hasta la respuesta (si no, tres altas iguales). Si falla, se conserva lo escrito y el error va arriba.
- **Validar al salir del campo**, no mientras se escribe (NN/g lo llama patrón hostil); quitar el error en cuanto se corrige; nunca solo con color: icono y mensaje.
- **Datos imperfectos a propósito:** sin icono → el de la categoría, no `undefined`; sin precio → «Sin fijar» y sumar solo lo que hay, no `NaN`; cifras exactas por debajo de mil y redondeadas por encima; dominios sin espacios: dos líneas y cortar; la elipsis no funciona sin `min-width: 0` en la caja flexible; «0, 1 y muchos» con su propia palabra («1 resultado»).

---

## Choques y matices

- **Contraste.** Su texto atenuado (L 60-70 %, «100 − L» en claro, líneas finas, grises teñidos) no se mide nunca en sus vídeos: comprobar 4,5:1 en texto y 3:1 en elementos de UI (`normas`).
- **KPI sin rojo ni verde (H0hh).** Comunicar bueno/malo solo con la intensidad del tono es frágil para daltonismo y lectura rápida; si el proyecto no fija otra cosa, flecha + color + texto («−12 % frente a la semana pasada»). En métricas donde bajar es bueno (rebote), el color sigue al significado, no a la dirección (lo que hacen sus propios referentes).
- **Escala plana (9-oe) frente a escalas ×1,25-1,3** (Gabe, Jain en `diseno-web`). La suya vale para producto denso; en web editorial o de marca con titulares grandes, no.
- **Una fuente (NJGL, OjEg) frente a display + cuerpo (DBJo).** La primera es para no estropearlo; la segunda, para tener voz. Manda el proyecto.
- **Degradados.** Condena el lavado índigo-violeta de fondo (DBJo) pero recomienda degradados sutiles del mismo color en controles y tarjetas (vvPk, wcZ6, qyom). No es contradicción: lo malo es el degradado por defecto, no el tono sobre tono.
- **Bordes.** Fuera con capas de color (wcZ6), borde fino + tono en oscuro (H0hh), «sin bordes» como estética sin alma (OCgt). Depende del tema: en oscuro, tono + filete; en claro, capas + sombra.
- **«Solo los novatos hacen webs bonitas» (NJGL)** frente a firma, bento y grano (DBJo). El ejemplo de webs feas con mucho tráfico es sesgo de superviviente: tienen audiencia por su contenido o monopolio. Quedarse con «contenido y uso primero», no con «la estética no importa».
- **Animaciones.** Ninguna demo trae `prefers-reduced-motion`; varias animan `left`, `width` o `transition: all`. Aplicarlas con las reglas de las skills de Emil (`~/.claude/skills/global/emil.md`) (propiedades de compositor, reducir movimiento, bucles que se pueden parar).
- **Hovers por todas partes (xyA-, H0hh)** frente a envolverlos en `@media (hover: hover)` (AmY3): lo segundo siempre.
