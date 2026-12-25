# Guías por tipo de pantalla

Qué tiene que responder cada una, qué suele funcionar y dónde se falla. Son un punto de partida: mandan el proyecto y lo que necesite quien la usa. Entre corchetes, de dónde sale; se abre con `tema.py ver <id>`. «Consulta»: por dónde empezar al investigar; NN/g, con la skill `nng`, y lo demás, archivos de `~/.claude/skills/`.

## landing
Home, landing o página de servicio que busca un contacto o una venta.
- **Tiene que responder, más o menos en este orden:** qué es y qué gano · es para mí · lo habéis hecho antes · qué incluye · cuánto cuesta · cómo va y cuánto tarda · por qué fiarme · dudas · qué hago ahora. [conversion/8-paginas]
- **Primera pantalla:** titular que afirma qué haces y para quién, una prueba, imagen real de la oferta y un botón. En móvil, titular de 2-3 líneas y el botón a la vista. Que asome la sección siguiente. [conversion/2-hero]
- **Funciona mejor:** un solo objetivo en la página, repetido con el mismo texto, y cada prueba junto a la duda que resuelve, con enlace para comprobarla (la nota de Google, el caso). [conversion/3-cta, crawford:4]
- **Precio:** si varía, escenarios «desde X para…» en vez de esconderlo. [conversion/evidencia-b2b]
- **Página de servicio:** título con el nombre del servicio y, en el primer párrafo, para quién y qué resuelve. [conversion/8-paginas]
- **Se falla en:** eslogan que valdría para otra empresa, repetir la misma idea o el mismo formato en cada sección, y rellenar lo que falta: servicios que el cliente no ha dicho, plazos dados como promesa. [kolejain:5, conversion/8-paginas]
- **Consulta:** NN/g `homepage-design-principles`, `show-price`, `social-proof-ux`.
- **Temas:** hero, landing, cta, prueba-social, copy.

## sobre-nosotros
- **Tiene que responder:** qué hacéis · quién está detrás · por qué puedo fiarme · cómo os contacto (NN/g, `about-us-information-on-websites`).
- **Orden:** resumen de 1-2 párrafos, prueba de experiencia, personas o trabajo reales, historia corta solo si explica por qué estáis cualificados, contacto. [crawford:10]
- **Funciona mejor:** contarlo desde el problema del cliente y en lenguaje llano; fotos reales y avales de fuera. [crawford:10]
- **Se falla en:** «apasionados por…», fotos de stock, muros de texto y tono de venta agresivo.
- **Consulta:** NN/g `about-us-information-on-websites`, `about-us-summaries`, `communicating-trustworthiness`.
- **Temas:** prueba-social, copy.

## contacto
- **Tiene que responder:** por qué vía os hablo · qué os cuento · cuándo contestáis · qué pasa después.
- **Funciona mejor:** teléfono y email a la vista además del formulario, con horario y plazo de respuesta (NN/g, `contact-us-pages`).
- **Formulario:** nombre, cómo contactar y qué necesita; sin crear cuenta. Al enviar, confirma qué viene ahora y cuándo. [conversion/8-paginas]
- **Se falla en:** el formulario como única vía o escondido tras un botón. [crawford:3, ycreview:2]
- **Consulta:** NN/g `contact-us-pages`; `govuk/patterns/contact-a-department-or-service-team`.
- **Temas:** formularios, cta.

## formulario
- **Tiene que responder:** qué me pides y para qué · cuánto falta · qué he hecho mal · ha llegado.
- **Funciona mejor:** una columna, etiqueta visible encima, solo lo necesario, lo habitual preseleccionado, teclado y autocompletado correctos. [ux-craft/claridad:7, ux-craft/web:5]
- **Errores:** al enviar, junto a cada campo y resumidos arriba; se conserva lo escrito. [ux-craft/web:5]
- **Botón:** activo; si falta algo, lo explica. Un doble clic no envía dos veces. [sajid:12]
- **Largo o en pasos:** se puede volver sin perder nada y se guarda el avance. [paneles:1]
- **Se falla en:** usar el placeholder como etiqueta y validar mientras se teclea.
- **Consulta:** NN/g `errors-forms-design-guidelines`, `required-fields`; `hig/entering-data`, `m3/components/text-fields`, `govuk/patterns/validation`.
- **Temas:** formularios, estados.

## registro
Alta, inicio de sesión y recuperar la contraseña.
- **Tiene que responder:** qué gano con la cuenta · puedo seguir sin ella · cómo entro si se me olvida.
- **Funciona mejor:** dejar usar el producto y pedir la cuenta cuando aporta algo, como guardar o publicar (NN/g, `login-walls`). [apple:34]
- **Contraseña:** se puede pegar, mostrar y rellenar sola. [ux-craft/web:5]
- **Correo por confirmar:** botón que abra el correo y deje reenviarlo. [apps-moviles:1]
- **Se falla en:** muro al entrar, esconder «seguir sin cuenta» y revelar en el error si un correo está registrado.
- **Consulta:** NN/g `login-walls`, `checklist-registration-login`; `hig/managing-accounts`, `govuk/patterns/passwords`.
- **Temas:** formularios, onboarding.

## onboarding
- **Tiene que responder:** qué consigo aquí · qué hago primero · ya me está sirviendo.
- **Funciona mejor:** llegar pronto a un resultado real, idealmente en el primer minuto, y aprender haciendo. [apps-moviles:1]
- **Pasos:** pocos por defecto; largo solo si cada paso personaliza algo que luego se nota. Progreso real y opción de saltar. [mobbin:1, growthdesign:2]
- **Permisos:** al ir a usarlos, diciendo qué se gana. [apple:34]
- **Después:** checklist que se queda en vez de tour, y la pantalla vacía ya ofrece el primer paso. El progreso enseña lo que le importa a la persona (el dinero, los kilómetros), no los días usados. [mobbin:1]
- **Se falla en:** diapositivas de bienvenida, pedir datos que no cambian nada y enseñar un total de pasos muy largo.
- **Consulta:** NN/g `mobile-app-onboarding`, `onboarding-tutorials`, `permission-requests`; `hig/onboarding`.
- **Temas:** onboarding, estados.

## tienda
Portada, catálogo y listados.
- **Tiene que responder:** qué vendéis · dónde está lo que busco · en qué se diferencian estos dos · cuánto cuesta.
- **Filtros:** todos a la vista en un panel, u hoja en móvil; cuántos resultados hay en cada opción y en el total, al momento; los activos se ven y se quitan de un toque, uno a uno o todos. [uxpeak:9, tiendas:4]
- **Sin resultados:** repite lo buscado y ofrece quitar el filtro que estorba o ver algo parecido. [apple:20]
- **Tarjeta:** foto, nombre, precio y el dato que ayuda a elegir; toda enlaza a la ficha. Al volver, mismos filtros y misma posición. [tiendas:4]
- **Lista larga:** «Mostrar más» antes que scroll infinito. [tiendas:4]
- **Se falla en:** filtros por jerga interna, opciones que llevan a cero y urgencia o tachados falsos. [tiendas:3]
- **Consulta:** NN/g `applying-filters`, `filter-categories-values`, `mobile-faceted-search`; `hig/collections`, `m3/components/chips`.
- **Temas:** tiendas, busqueda-filtros, imagenes.

## ficha
Página de un producto.
- **Tiene que responder:** es lo que busco · cómo es de verdad · cuánto cuesta en total · cuándo llega · y si no me vale.
- **Funciona mejor:** fotos grandes, en uso y de detalle; variantes a la vista, no en desplegable; opiniones, también las malas. [tiendas:2, tiendas:evidencia-mide-no]
- **Compra:** precio total en el botón y, al lado, envío y devolución. En móvil, barra fija abajo. [tiendas:3, tiendas:2]
- **Al añadir:** el carrito cambia al momento y se puede deshacer o seguir comprando.
- **Se falla en:** esconder gastos, un agotado sin alternativa y fichas cada una en un orden. [tiendas:2]
- **Consulta:** NN/g `ecommerce-product-pages`, `ai-reviews`; `hig/image-views`.
- **Temas:** tiendas, prueba-social.

## carrito
Carrito, pago y confirmación.
- **Tiene que responder:** qué llevo · cuánto pago en total · cuándo llega · es seguro · ha salido bien.
- **Carrito:** foto, enlace a la ficha, cantidad y quitar con deshacer; envío e impuestos a la vista desde aquí. [tiendas:evidencia-mide-no]
- **Pago:** sin cuenta obligatoria y con los campos justos. No es optimista: estado pendiente y sin doble cobro. [tiendas:evidencia-mide-no, sajid:12]
- **Vacío:** lleva a comprar algo concreto, no solo «está vacío».
- **Después:** confirmación clara, estado del pedido y contacto. [tiendas:6]
- **Se falla en:** costes que aparecen al final y perder el carrito al recargar.
- **Consulta:** NN/g `shopping-cart`, `mobile-checkout-ux`, `optional-registration`, `ecommerce-taxes-fees`; `govuk/patterns/payment-card-details`.
- **Temas:** tiendas, formularios.

## precios
- **Tiene que responder:** cuál es el mío · qué incluye y qué no · qué pago, cuándo y cómo lo dejo.
- **Funciona mejor:** pocos planes, uno recomendado, límites concretos sin jerga y la duda resuelta junto al botón. [uxpeak:3, apps-moviles:4]
- **Se falla en:** «consúltanos» sin una cifra orientativa y tachar precios que no existieron. [conversion/evidencia-b2b, uxpeak:3]
- **Consulta:** NN/g `show-price`, `show-prices-for-common-scenarios`.
- **Temas:** precios, cta.

## paywall
Suscripción dentro de una app.
- **Tiene que responder:** qué desbloqueo · qué me cobran hoy y después · cómo cancelo.
- **Funciona mejor:** después de una primera victoria o con el plan ya hecho con sus datos; línea de tiempo «hoy, aviso, cobro»; dos planes a la vista y precio exacto en el botón. [growthdesign:2, mobbin:2, uxpeak:3]
- **Baja:** tan fácil como el alta. [mobbin:3]
- **Se falla en:** cierre escondido, urgencia falsa, interruptor de prueba y pasos de más hasta pagar. [mobbin:2, apple:35]
- **Consulta:** NN/g `commitment-levels`; `hig/apple-in-app-purchase`.
- **Temas:** paywalls, retencion.

## app
Pantalla de inicio y navegación de una app móvil.
- **Tiene que responder:** qué hago ahora · qué ha cambiado · dónde está lo demás.
- **Inicio:** enseña ya el contenido o la tarea del día, no un banner hacia ella. [uxpeak:9]
- **Navegación:** barra inferior de 3 a 5 destinos con etiqueta; cada pestaña recuerda dónde estabas. [ux-craft/movil:4]
- **Gestos:** un atajo de algo que también tiene botón. [apple:19]
- **Se falla en:** pedir cuenta y permisos al abrir, y copiar en Android lo que es de iOS o al revés. [apple:34]
- **Consulta:** NN/g `mobile-navigation-patterns`; `hig/tab-bars`, `m3/components/navigation-bar`.
- **Temas:** apps, navegacion, movil, gestos.

## panel
Pantalla de un programa, panel de administración o herramienta de trabajo.
- **Tiene que responder:** qué necesita mi atención · dónde está lo que busco · qué hago con ello.
- **Funciona mejor:** ancho completo, barra lateral, lo frecuente a la vista y lo raro un nivel más abajo. [ux-craft/web:3, paneles:1]
- **Acciones:** la principal, en el mismo sitio en todas las pantallas; las de cada elemento, junto a él. El detalle se abre al lado, sin perder la lista. [paneles:1]
- **Guardar:** explícito en formularios; automático en interruptores y similares. Se ve qué ha pasado. [paneles:4]
- **Se falla en:** cadena de modales, tarjetas para datos que se comparan y no pensar quién lo usa a diario. [paneles:0, paneles:7]
- **Consulta:** NN/g `strategies-complex-application-design`, `usability-heuristics-complex-applications`; `hig/sidebars`, `m3/foundations/layout/canonical-examples`.
- **Temas:** paneles, tablas, navegacion, estados.

## tabla
Tablas, listas de trabajo y bandejas.
- **Tiene que responder:** cuál es el que busco · en qué estado está · qué le hago.
- **Se abre en lo que pide trabajo,** no en «Todos», y el paso siguiente es un botón de la fila; lo demás, en «⋯».
- **Columnas:** primero un nombre legible, cifras a la derecha, solo lo que ayuda a decidir. Ancho según el contenido, sin un hueco enorme entre el nombre y sus datos. [paneles:2, paneles:7]
- **Funciona mejor:** orden por defecto con sentido, total de resultados, filtros activos a la vista y los poco usados dentro de un botón. [paneles:2]
- **Acciones:** última columna; si solo salen al pasar el ratón, también con teclado y en táctil. Al seleccionar, barra de lotes. [paneles:7]
- **Móvil:** cada fila pasa a lo esencial en dos líneas, o scroll horizontal que se note. [paneles:2]
- **Se falla en:** hover que parece cabecera o selección, columnas vacías y texto cortado sin forma de leerlo. [paneles:7]
- **Consulta:** NN/g `data-tables`, `mobile-tables`; `hig/lists-and-tables`, `govuk/components/table`.
- **Temas:** tablas, busqueda-filtros.

## dashboard
- **Tiene que responder:** va bien o mal · qué ha cambiado · qué hago.
- **Funciona mejor:** 2 o 3 conclusiones, cada cifra comparada con algo y un enlace a lo que hay detrás. [apple:22, sajid:7]
- **Gráficos:** barras o líneas, con título que diga la conclusión; color solo si significa algo. [paneles:3, apple:22]
- **Se falla en:** cuatro tarjetas de cifras sin contexto, tartas y repetir el mismo dato. [paneles:3]
- **Consulta:** NN/g `dashboards-preattentive`; `hig/charting-data`.
- **Temas:** dashboards, color.

## buscador
Buscador y filtros, en cualquier producto.
- **Tiene que responder:** dónde busca · qué puedo escribir · por qué no sale nada.
- **Funciona mejor:** al enfocar, búsquedas recientes que se pueden borrar y sugerencias; resultados al escribir, sin parpadeo. [apple:20, uxpeak:9]
- **Filtros:** juntos, con el recuento en cada opción; los poco usados, dentro de un botón que dice cuántos hay puestos. [uxpeak:9]
- **Sin resultados:** repite lo buscado y ofrece corregir, quitar filtros o ver algo parecido. [apple:20]
- **Se falla en:** no decir en qué sección busca y perder la búsqueda al volver.
- **Consulta:** NN/g `scoped-search`, `search-no-results-serp`, `site-search-suggestions`; `hig/searching`, `m3/components/search`.
- **Temas:** busqueda-filtros, navegacion.

## ajustes
- **Tiene que responder:** dónde está lo que quiero cambiar · qué hace · se ha guardado.
- **Funciona mejor:** pocos ajustes con buenos valores por defecto; lo de una tarea se cambia en esa tarea, no aquí (Apple HIG, `settings`).
- **Guardar:** los interruptores, al momento; los textos, con botón. No mezcles los dos en un mismo bloque. [paneles:4]
- **Peligroso:** borrar cuenta o datos, aparte, diciendo qué se pierde.
- **Consulta:** NN/g `toggle-switch-guidelines`, `the-power-of-defaults`; `hig/settings`, `m3/components/switch`.
- **Temas:** paneles, formularios.

## ia
Chat, asistente o función con IA.
- **Tiene que responder:** qué puede hacer · qué está haciendo · puedo fiarme · cómo lo corrijo.
- **Funciona mejor:** dentro de la tarea y no en un chat vacío; si hay chat, ejemplos útiles para esta pantalla. [apps-moviles:8, ycreview:8]
- **Esperas:** enseña pasos reales y deja parar. [ycreview:8]
- **Resultado:** se puede comprobar, editar y deshacer; antes de algo importante, pide confirmación. [apps-moviles:8]
- **Se falla en:** esconder el límite hasta que falla y dar un porcentaje de confianza que nadie entiende. [apple:40]
- **Consulta:** NN/g `ai-chatbots-design-guidelines`, `less-chat-more-answer`, `new-ai-users-onboarding`; `hig/generative-ai`.
- **Temas:** producto-ia, estados.

## reserva
Elegir día y hora, o pedir cita.
- **Tiene que responder:** qué reservo y cuánto cuesta · cuándo hay hueco · qué pasa si no puedo ir · está confirmado.
- **Orden:** servicio, día, hora, datos y confirmar, con lo ya elegido a la vista y editable sin empezar de nuevo.
- **Fechas:** calendario para fechas cercanas; los días sin hueco, apagados (NN/g, `date-input`). Si un día está lleno, ofrece el siguiente libre.
- **Al confirmar:** no es optimista. Si alguien se ha adelantado, lo dice, conserva los datos y enseña otras horas. [ux-craft/movil:7]
- **Después:** servicio, día, hora de inicio y fin, sitio y a nombre de quién; añadir al calendario y cómo cambiar o anular. Al volver a abrir la página, la cita sigue ahí.
- **Se falla en:** pedir los datos antes de enseñar huecos y descubrir al final que no quedan.
- **Consulta:** NN/g `date-input`; `hig/pickers`, `m3/components/date-pickers`, `govuk/patterns/dates`, `govuk/patterns/confirmation-pages`.
- **Temas:** formularios, estados, movil.

## comentarios
Comentarios, hilos, notas o mensajes entre personas.
- **Tiene que responder:** quién ha dicho qué y cuándo · qué hay nuevo · se ha enviado el mío.
- **Escribir:** el campo crece con el texto; no envía en blanco; el borrador sobrevive a cerrar o recargar. Di qué hace Intro si envía.
- **Enviar:** aparece al momento; si falla, se queda en su sitio con «Reintentar» y sin perder el texto. [sajid:12]
- **Editar y borrar:** solo lo propio; «editado» a la vista; borrar se puede deshacer. Vaciar el texto al editar no borra.
- **Leer:** fecha relativa con la exacta al pasar o pulsar, enlaces pulsables y textos largos que no rompen el ancho. [equipos:12]
- **Se falla en:** acciones que solo salen al pasar el ratón y saltar de sitio cuando llega otro comentario.
- **Consulta:** NN/g `confirmation-dialog`, `visibility-system-status`; `hig/text-views`, `hig/undo-and-redo`.
- **Temas:** estados, micro.

## avisos
Notificaciones, dentro o fuera de la app.
- **Tiene que responder:** qué ha pasado · me afecta · qué hago.
- **Funciona mejor:** solo lo que importa a esa persona, con nombre y dato concreto, y que lleve justo a eso. Se puede elegir qué y cuándo. [apple:34]
- **Centro de avisos:** lo nuevo se distingue, se marca leído al abrirlo y hay «marcar todo»; el contador cuenta lo que pide acción, no totales (NN/g, `indicators-validations-notifications`).
- **Se falla en:** pedir permiso al abrir, repetir el mismo aviso y usarlos para que la gente vuelva. [apple:34]
- **Consulta:** NN/g `indicators-validations-notifications`, `push-notification`; `hig/managing-notifications`, `m3/components/badges`.
- **Temas:** retencion, estados, copy.

## portfolio
- **Tiene que responder:** qué haces · qué has hecho tú exactamente · qué se consiguió · cómo te contacto.
- **Funciona mejor:** 3-5 proyectos buenos antes que muchos, con capturas legibles y el papel de cada uno (NN/g, `ux-design-portfolios`).
- **Cada caso:** problema, tu papel, límites, solución y resultado; se entiende ojeando títulos e imágenes.
- **Se falla en:** capturas tan pequeñas que no se lee nada, contar el proceso sin el resultado e inventar cifras. Si no hay medidas, dilo con hechos.
- **Consulta:** NN/g `ux-design-portfolios`, `ux-hiring-insights`.
- **Temas:** copy, imagenes, prueba-social.
