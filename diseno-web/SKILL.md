---
name: diseno-web
description: >-
  Criterio visual para webs (empresa, landings, webs de cliente): layout de cada sección y paso a móvil, rejilla,
  jerarquía, tipografía (escala, interlineado, combinar fuentes), color y contraste, espaciado, iconos, sombras y
  degradados, imágenes y texto sobre foto, ritmo entre secciones, componentes web, estilo que pide el cliente y
  proceso (moodboard, revisiones). USAR al maquetar o revisar visualmente una página o sección, al elegir paleta,
  fuentes, escala o layout, o cuando una web se vea desordenada; también en preguntas cortas (leer solo la sección).
  No: que el visitante actúe (conversion), que parezca cara (premium), claridad y anti-slop (ux-craft), medidas y
  accesibilidad (normas), cambios triviales.
argument-hint: "[página, sección o encargo]"
---

# Diseño web: layout, tipo, color, espacio e imagen

Criterio de diseñadores, **no evidencia**. Manda el proyecto (tokens, `CLAUDE.md`): estos consejos se aplican dentro de su sistema, nunca lo sustituyen. Cada consejo lleva su autor; las guías completas, en `~/.claude/skills/fuentes/<autor>/guia.md`. «YC» remite a `fuentes/ycreview/guia.md` (revisiones de webs de Y Combinator).

Referencias de esta skill:

| Archivo | Cuándo |
|---|---|
| `references/layouts.md` | Elegir el layout de una sección según cuántas ideas lleva (1 a 5+ columnas), rejilla y paso a móvil (Self-Made) |
| `references/estilos.md` | Traducir lo que pide el cliente («algo limpio», «efecto wow») a un estilo, y tendencias 2026 (Self-Made) |
| `references/proceso.md` | Proceso de un proyecto de cliente: objetivo, moodboard, stylescape, borrador, la home como plano, revisiones (Self-Made) |

## 1. Lo que importa y en qué orden

- **Layout, color, tipografía e imágenes.** Si esas cuatro están bien, no hace falta lo llamativo (Self-Made). Detalles al final, cuando lo demás funciona (Gabe).
- **Estás haciendo demasiado:** quitar primero y volver a añadir solo lo que el proyecto pida (Self-Made, Gabe: «quitar todo y añadir con criterio»).
- **Diseñar es decidir qué suena alto y hacer callar al resto** (Self-Made). Casi toda «web confusa» es un problema de jerarquía: tamaño, contraste, espacio (Crawford).
- **Lista la jerarquía antes de estilar:** 1.º, 2.º, 3.º (Jain).
- **Convenciones aburridas en lo que debe ser invisible** (logo a inicio, menú donde se espera); originalidad en las ideas (Crawford, ley de Jakob; Self-Made: el primer «amigo» solo quiere sentirse a salvo).
- **Diseñar para cada contexto, no encoger el escritorio** (Self-Made, Crawford § 8).
- **Cada web es un reparto de prioridades** (SEO, conversión, rendimiento, accesibilidad, marca): decidir qué manda en este proyecto y a veces en cada sección (Self-Made).
- **Nada se añade por defecto:** sombras, skeleton, halos o 3D solo si resuelven algo en esa pantalla (UX Peak).
- **No intentar ser original de cero:** tomar lo que funciona y adaptarlo al contexto (Self-Made). Originalidad en dosis pequeñas: color, tipo, una microinteracción, cómo cargan las imágenes (Sajid).
- **Empezar por la función clave, no por la cabecera:** a menudo un titular, un campo y un botón; lo demás se construye alrededor. Con el contenido final, nunca con lorem ipsum (Sajid).

## 2. Layout y ritmo

- **Una idea protagonista por sección**; pocas ideas por sección (Self-Made, `layouts.md`).
- **Variar con motivo:** si todas las secciones tienen el mismo layout, se deja de mirar; alternar columnas, tamaños y fondos según lo que el usuario piensa en ese punto (Self-Made, Jain § 5: no repetir imagen-izquierda/texto-derecha).
- **Romper el patrón una vez por página** (Gabe): una ruptura con intención, no una por sección.
- **Rejilla 12/8/4 columnas**, guía y no jaula; un bloque de texto ocupa 3-5 columnas (Self-Made). Contenedor con ancho máximo (Gabe).
- **Equilibrio, no simetría** (Self-Made).
- **Mucha información apilada:** líneas e iconos para que se vea dónde empieza cada idea (Self-Made).
- **«Mostrar más» mejor que scroll infinito**: deja llegar al pie. Scrolljacking, casi nunca (Jain).
- **Secciones típicas:** hero, propuesta de valor, características, CTA y pie como segunda navegación (Gabe). **Secciones útiles** para variar: banda fina de foto con texto como separador, pestañas (diseñar *todas*), carrusel de 3-10 tarjetas, bento simple, texto a solas con aire (Jain § 5).
- **Una página con una sola misión** y sin CTA en cabecera necesita uno claro en el cuerpo (Jain § 5).
- **Hero sin el 100 % de alto:** que asome algo de lo siguiente en vez de escribir «haz scroll»; menú legible sobre vídeo de fondo. Una barra de prompt flotando abajo parece un banner de cookies y se ignora: se diseña sabiendo qué está acostumbrado a ignorar el usuario (Schaad, Saarinen, YC § 5).
- **Navegación como Wikipedia:** cada sustantivo que tiene página es enlace, no solo el menú (Jain § 9).
- **Mostrar el contenido, no un banner hacia él** (UX Peak § 9).
- **Pausas para quien baja rápido:** imágenes hechas a medida que hacen detenerse, «como un estribillo» (Stripe). Más detalle en una capa que se abre sin salir de la página, para quien navega recostado (Stripe). Bloques componibles que se encienden y apagan para montar páginas de campaña sin diseñar de cero (Vercel). `fuentes/equipos/guia.md` § 6.
- **Diseño repetible:** pocos componentes reutilizados (una sección de dos columnas, normal e invertida, resuelve media web); boceto de cada sección en cada tamaño antes de programar: ¿qué pasa entre 1 y 3 columnas? (Sajid).
- **Un sistema aburrido pero coherente** supera a uno ingenioso y caótico; la home es el plano de las demás páginas (Crawford, Self-Made `proceso.md` § 5).

## 3. Tipografía

- **Una familia basta; dos como mucho, tres el máximo absoluto** (Jain, Gabe, Self-Made). Para combinar, anclar en el titular y buscar contraste claro, nunca dos casi iguales (Self-Made).
- **Jerarquía con tamaño, peso y color:** máximo 4 tamaños y 2 pesos por pantalla (Gabe; Jain: ~6 tamaños en toda la web). Si el título ya es grande, no hace falta negrita (Jain).
- **Escala:** base 16-18 px, paso ×1,25-1,3 (Gabe, Self-Made; Jain: ×1,27, ×1,17 en móvil o interfaces densas). Ceñirse a la escala elegida importa más que cuál (Self-Made).
- **Interlineado:** títulos 1,1-1,3; cuerpo 1,4-1,6; baja cuanto mayor el texto (Gabe, Jain, UX Peak).
- **Interletrado:** títulos grandes −1 a −3 %; cuerpo sin tocar; mayúsculas con algo de espacio (Gabe, Jain, Self-Made).
- **50-75 caracteres por línea** (~600-700 px); más de 3 líneas, a la izquierda; nunca mezclar centrado e izquierda en un bloque (Gabe, Self-Made).
- **Opacidad para la jerarquía del texto:** titular 100 %, subtítulo ~60-80 % (Gabe, Self-Made, Jain). Contraste AA siempre; gris claro sobre blanco cansa: medirlo (Crawford).
- **Texto grande como elemento visual** una o dos veces por página (Jain). Display solo en textos cortos (Self-Made).
- **Tipografía fluida sin breakpoints** con `clamp()` (Jain § 2).
- **Enfatizar restando:** si el título no destaca, atenuar lo demás antes que agrandarlo; orden: color, peso, tamaño. Grande y grueso que se siente duro: bajar el peso, no el tamaño. Etiqueta HTML por jerarquía del documento, estilo por jerarquía visual (Sajid § 3).
- **En UI de producto** basta base 14-16 px ±2 px y tres tamaños, con peso y color haciendo el resto; el interlineado hace de margen entre textos; tamaños en `rem` (Sajid § 3). En web de marca, la escala de arriba.
- **La web es texto:** una display con carácter para titulares y una estándar legible en pequeño; si dudas, fuentes del sistema. Una palabra del titular en otro color y subrayada parece un enlace visitado (Saarinen, Ryo Lu, YC § 5).
- **Elegir la fuente (Apple, WWDC17; `fuentes/apple/guia.md` § 37):** display con contraste alto y detalle, grande y con espaciado apretado; de texto, contraste bajo y más espaciada en pequeño, sin extremos. Para emparejar, misma altura aparente (comparar candidatas al mismo cuerpo) y un contraste evidente de peso o de estilo. Nunca por el nombre («Sign Painter» para un congreso de rotulistas); el estilo se lee por asociación.
- **Voz tipográfica:** la fuente dice una verdad del producto (herramienta de precisión → grotesca técnica; app de vinilos → serif de alto contraste); Inter en todo es seguro y no dice nada (Sajid § 3).
- Errores típicos: H1 más pequeño que un subtítulo, mismo peso en todo, espaciado excesivo, cuerpo diminuto en móvil (Crawford).

## 4. Color

- **Elegir la emoción antes que el color:** azul o rojo no es gusto, cada color provoca una respuesta; escribir antes qué tiene que sentir el usuario (Stripe: colores vivos = optimismo) (Baxley, Dill; `fuentes/equipos/guia.md` § 13, YC § 5). Amarillo con texto blanco no da contraste para un botón (Saarinen).
- **Menos color es casi siempre más:** base, primario (acción) y neutro de texto (Gabe); un color por función (Jain).
- **El acento es diferencia, no propiedad:** si todo es azul, nada destaca (Jain § 11). El CTA, lo más contrastado (Crawford). Monocromo sin acento: no se sabe dónde pulsar (Crawford, caso Focus).
- **Proporciones:** 60-30-10 en landing; en producto ~90 % neutro, ~8 % otro neutro, ~2 % acento (Jain, Gabe).
- **Fondos neutros**, o neutro con un 2-5 % del tono de marca (Jain). Ni negro ni blanco puros para texto (Jain, UX Peak).
- **Paleta según el contenido:** si la foto es protagonista, marco desaturado (UX Peak § 7); sacar el color de las propias fotos (Gabe, Jain).
- **Marca que falla WCAG:** oscurecerla sin miedo (Jain). Destructivo, siempre rojo (Jain).
- **El color, al final:** Linear aplazó el color de su rediseño hasta que todas las piezas encajaban en gris. Un activo de color de marca (la ola de Stripe) se afina con una herramienta de parámetros (desenfoque, grano, color, movimiento) después de decidir la intención (vibrante o apagada, plana u objeto) y se prueba cuanto antes con la tipografía y los logos encima (`fuentes/equipos/guia.md` § 5).
- **Tres familias:** neutros (casi todo), un color de marca, semánticos; grises + un acento sacado del producto (Sajid § 1).
- **Tonos en HSL u OKLCH, no en hex:** se generan tocando solo la luminosidad; matiz y saturación al final. Lo más claro parece más cerca. Tokens que valen en los dos temas: `bg-dark` / `bg` / `bg-light`, `text` / `text-muted`, `highlight` / `border` / `border-muted`. Paso a claro: 100 − L como punto de partida y corregir a ojo; medir contraste, que él no mide (Sajid § 1).
- **Modo oscuro según Apple (WWDC19; `fuentes/apple/guia.md` § 45):** colores por función (texto primario, secundario, terciario; fondos por nivel), no por valor; oscuro es «bajar las luces», no invertir; lo que está delante (modal, panel) es más claro en oscuro porque la sombra apenas separa; rellenos y separadores semitransparentes, salvo cuadrículas que se cruzan (grises opacos); acento con dos variantes ≥ 4,5:1.
- Rampas, modo oscuro y temas en OKLCH: Jain § 1 en `fuentes/kolejain/guia.md`.

## 5. Espaciado

- **Por relación:** lo que va junto, junto; al menos el doble entre grupos que dentro (Gabe, Self-Made, Jain, Crawford).
- **Rejilla de 4/8** en todo (Gabe, Jain). Padding de sección fijo, no a ojo (Crawford).
- **Más aire, menos contenedores, menos líneas** (Gabe, Jain § 3). Cuando una tarjeta basta, quitar la tarjeta (Jain § 11).
- **Márgenes constantes:** 16 aquí y 22 allí transmite descuido (UX Peak § 7).
- **Esquinas anidadas:** radio interior = exterior − distancia; un radio por tipo de componente (Jain).
- **Escala en pasos de 0,25 rem; empezar grande (1,5 rem) y bajar.** El espacio interior nunca mayor que el exterior (hueco icono-texto ≤ padding del botón; gap entre tarjetas = su padding). Padding horizontal de botón 2-3× el vertical por peso óptico. Tres valores (~0,5 / 1 / 1,5-2 rem) bastan para casi todo; la consistencia gana a la exactitud (Sajid § 4).
- **Grupos del bloque de hero:** subtítulo a 8 px del titular, etiqueta superior a 12 px, botones a 32 px (Jain § 12).

## 6. Iconos, sombras, degradados, separadores

- **Una sola librería de iconos**, mismo trazo y estilo, en neutro; iconos sin color salvo estado; nada de emojis como icono (Jain, UX Peak § 8, Gabe).
- **Iconos del tamaño del interlineado** y alineados con el texto (Jain § 12).
- **Sombras grandes y tenues** (4-8 % de opacidad, mucho blur) o ninguna; sobre color, teñidas (UX Peak § 7, Jain). Si las tarjetas se lavan, mejor borde que sombra (Jain).
- **Degradados:** variación del mismo color o ninguno (Jain); si lo primero que dicen es «qué degradado», sobra (Crawford).
- **Separadores suaves** o solo espacio (UX Peak). Alinear a bordes: texto a la izquierda, cifras a la derecha (Jain § 11).
- **Tablas y listas:** números a la derecha, chips para valores finitos, truncar lo largo, atenuar filas inactivas (Jain § 4).
- **Iconos y glifos (Apple, WWDC17; `fuentes/apple/guia.md` § 44):** como familia, mismo peso óptico (agrandar los que tienen menos superficie), mismo grosor de trazo y a juego con la tipografía de al lado; centrado óptico (el play, un poco a la derecha) metido en el propio archivo; metáfora universal (un corazón, no una hamburguesa). Favicon e icono de app: probarlos pequeños, entre otros y entrecerrando los ojos, y no cambiarlos en cada versión.
- **Símbolo antes que explicación:** si algo no se entiende, añadir texto lo empeora; arreglar la estructura o usar un icono universal (Jain § 11).
- **Profundidad barata (Sajid § 2):** 3-4 tonos del mismo color, lo más claro encima (página `bg-dark`, secciones `bg`, interactivos `bg-light`); con capas sobran los bordes; highlight (borde o `inset` claro arriba) como luz cenital; sombras dobles (oscura corta + clara larga); lo seleccionado se eleva, una pista o una tabla se hunde (inset oscuro arriba, claro abajo). En oscuro la sombra no se ve: tono más claro + filete.
- **Profundidad, siempre sutil** (textura, ruido, vidrio) y sin competir con el protagonista, si el proyecto la admite (Self-Made § 3).

## 7. Imágenes y texto sobre foto

- **Cada imagen con propósito**; todas como de la misma sesión, con la paleta de la web (Self-Made § 6).
- **Las personas miran hacia el contenido** (Self-Made).
- **Texto sobre foto:** degradado o velo solo detrás del texto y contraste medido; no tapar el centro; no poner texto sobre fotos que no controlas (Jain § 12, Gabe, UX Peak § 8).
- **Iconos sobre foto, con contenedor** (UX Peak § 8).
- **Fotos de catálogo homogéneas**, recortadas sobre fondo neutro (UX Peak § 8). Foto de un objeto → recorte; paisaje → velo + texto (Jain § 5).
- **Que parezca hecho para su público:** fotos del sector, no genéricas (Jain § 12). Fotos reales antes que stock: skill `premium`.
- **Vídeo y capturas del producto:** la miniatura aporta aunque nadie le dé al play; zoom en lo que importa, el resto difuminado, texto encima, más despacio en lo clave. Capturas del mismo tamaño y tratamiento (todas con sombra o ninguna) (Dill, Koomen, Ryo Lu, YC § 4, § 6).
- Técnica: recortar al tamaño final, WebP, ~300 KB como techo orientativo (Self-Made).

## 8. Componentes web

- **Tarjetas repetidas:** la tarjeta entera enlaza; CTA propio solo si la acción es concreta (Jain § 13). Sin anidar botones: enlace con `::after { inset: 0 }` y botones internos con `z-index: 1` (Sajid § 5).
- **Tarjetas, siete reglas (Sajid § 5):** si necesita la caja para sostenerse, arreglar antes el layout; la tarjeta más fuerte para lo más interactivo; radio y padding juntos (padding ≥ radio); la duda respondida junto al botón; cada campo, «¿pulsarían igual sin él?»; no todo es tarjeta; elegir con los ojos → tarjetas, comparar cifras o leer nombres → filas.
- **Medidas de tarjeta (Sajid § 5):** radio como decisión de marca (Vercel ~6, Stripe 8, Apple 28 px); interior = exterior − padding con suelo `max(8px, …)`; rejilla con hueco entre filas ≈ doble que entre columnas; foto con `aspect-ratio` y fondo de reserva; «Nuevo» en vez de «0,0»; una tarjeta más grande da el primer vistazo; precios alineados con `subgrid`. `text-box: trim-both cap alphabetic` y `corner-shape: squircle` solo con soporte del navegador objetivo.
- **Pie:** con 3-5 enlaces, centrado; columnas solo si hay tantos enlaces (Jain § 13).
- **Chips** no son botones: más finos, sin color de CTA (Jain).
- **Carrusel:** indicador de posición y contraste sobre cualquier foto (Jain); manual y que deje ver el siguiente (Crawford, caso Renew); nunca lo importante dentro de un carrusel en móvil (Crawford § 8). Se arrastra con el trackpad, no solo con botones; si avanza solo, para con el ratón encima y no arranca antes de verse; las pestañas casi nadie las pulsa, mejor que avancen con el scroll (Koomen, van Dijk, Schwaibold, YC § 4).
- **Menú con imágenes** en el desplegable da contexto (Jain § 5); menú de 4 elementos mejor que 9 (Crawford).
- **Cada botón con 4 estados** y campos con foco, error y aviso (Jain § 10).
- **Submenús tolerantes:** triángulo invisible hacia el submenú para que no se cierre en diagonal (Jain § 10).
- **Contenido real, no perfecto:** nombres largos, textos que truncan, listas vacías (Jain, UX Peak § 13). Para forzarlo: skill `break-ui`.

## 9. Estilo y proceso

- **El estilo sale del negocio y del público**, no del gusto del diseñador; una web corporativa sobria cae casi siempre entre «Steve Jobs» y «Jensen Huang» (`estilos.md`). Cuánta novedad aguanta: skill `maya`.
- **La estética cuadra con el público:** mensaje de «grandes call centers» con la foto de un móvil y una persona parece de consumo; un público no técnico busca confianza, no una web espectacular, y se reconoce en páginas por cliente o caso de uso con caras como la suya (van Dijk, Saarinen, YC § 5).
- **Mismo layout, otra sensación:** amistoso (cálido, esquinas redondas, botones grandes) frente a profesional (esquinas menores, imágenes sobrias) (Jain § 12).
- **Frankenstein wireframe:** apilar secciones de referentes reales y diseñar encima a tu manera (Gabe, Jain). Referentes con evidencia: skill `investigar`.
- **Primer borrador malo a propósito**, de arriba abajo, sin atascarse en una sección (`proceso.md` § 4).
- **Probar versiones muy distintas** de lo importante antes de pulir una (Self-Made).
- **Referentes de producción, no de escaparate:** pantallas reales filtradas por sector y pieza, y la competencia; Dribbble y Behance traen diseños sin probar (Sajid § 9).
- **La web es tu manifiesto:** dice qué cuidas por los colores, la letra y los detalles que pules. Se rehace cuando cambia el negocio, no solo cuando envejece el diseño; si ha crecido sección sobre sección, perdió el relato (Stripe). «El diseño web es un 90 % texto» (Vercel). La web, el registro, el primer uso y el panel no deben parecer dos mitades distintas (Vercel). `fuentes/equipos/guia.md` § 6.
- **Reducir antes de enseñar al que decide:** Stripe mira un rango amplio y lleva solo las que recomienda; lo que funciona en un tablero cambia en contexto, así que estáticos primero y 5 variantes antes de programar (Stripe). Para verlas renderizadas: skill `prototype`.

## 10. Revisar

- **Prueba del vistazo y de entornar los ojos:** titular y CTA siguen destacando (Self-Made § 7, Crawford).
- **Recorrer la página de abajo arriba** y en un móvil real en una mano (Self-Made, Crawford § 8).
- **Móvil: reordenar, no encoger:** titular y CTA antes que la imagen, todo a la izquierda, menú en su esquina, no encadenar imagen tras imagen, cuerpo legible sin zoom; probar con mala cobertura (Crawford § 8).
- **Que nada se mueva al cargar** mientras el usuario va a leer o pulsar (Self-Made § 7).
- **Ver el diseño en la pantalla real**, no con zoom (Jain).
- **«¿Cada píxel aporta?»:** líneas, flechas, bloques de color y frases como «trusted by the best» que no dicen nada, fuera (Dill, YC § 6). Señales de descuido: `ux-craft` (`slop.md`).
- Pasada completa de claridad, medidas y anti-slop: skill `ux-craft`. Capturas: `capturas`.
