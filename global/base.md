# Base de diseño

Lo que el usuario da por hecho en cualquier diseño, sin tener que pedirlo. Aplícalo directamente y no preguntes por ello. Si el proyecto dice otra cosa, manda el proyecto; si una regla no encaja en este caso, sáltala y dilo.

**Que se entienda**
- Cada pantalla responde una pregunta y tiene una acción principal; se ve primero lo importante y el siguiente paso es obvio.
- Fuera lo que no ayude a entender o a actuar: textos, iconos, líneas, botones, etiquetas sobre los títulos.
- Agrupa con espacio antes que con cajas. Tarjeta solo para objetos sueltos que se eligen o se abren; en programas, bloques integrados en el fondo.
- Lo pulsable parece pulsable, y un icono poco conocido lleva texto.
- Textos en lenguaje normal y concreto; el botón dice qué hace.

**Que se vea cuidado**
- Tamaños, espacios y radios de una sola escala, y lo mismo se ve igual en todas las pantallas.
- Todo alineado: icono con texto, bordes entre secciones, mismo ancho y márgenes de página.
- Color con significado (acción, estado) y el resto neutro. Contraste de 4,5:1 en texto.
- Fotos nítidas, bien encuadradas, sin cortar lo importante y con su hueco reservado.
- Con cara propia: un rasgo sacado del negocio o la marca (en programas, discreto). Limpio no es soso.
- Ni secciones calcadas ni datos, logos u opiniones inventados que parezcan reales.

**Que responda**
- Interfaz optimista en lo que casi nunca falla (guardar, marcar, añadir): cambia al momento y, si falla, vuelve atrás y avisa. En pagos, plazas y borrados definitivos, estado pendiente.
- Carga: nada si se sabe que tarda menos de 1 s; si no se sabe, el indicador sale a los 300 ms y dura al menos 500.
- Los vacíos dicen qué pasa y ofrecen un paso: crear lo primero, quitar filtros, ver algo parecido.
- Los errores dicen qué ha fallado y cómo seguir, y conservan lo escrito. Si algo no se ha guardado, se ve aunque ya esté en otro filtro o pantalla, con «Reintentar».
- Guardar no bloquea: se puede seguir y, si se cambia dos veces, gana lo último. Mejor deshacer que confirmar; si deshacer caduca, dilo. Modal solo para una tarea corta y cerrada; si no, en la propia página.
- Los filtros dicen cuántos resultados hay y cuáles están activos, y se quitan de un toque. Van en la URL, como las pestañas: recargar no pierde nada y Atrás vuelve al paso anterior.
- Hover, foco, pulsado, seleccionado y desactivado, distinguibles e iguales en toda la app.
- Animación corta e interrumpible en lo que se abre, cierra o cambia, sin saltos; menos con movimiento reducido.

**Que aguante**
- En móvil se reordena, no se encoge: acción principal fácil de alcanzar, zonas táctiles de 44 px o más y nada que dependa del hover.
- Textos largos, campos sin datos, 0, 1 y muchos elementos.
- Cantidades absurdas: di el límite y propón un valor que valga; si un texto tiene tope, que se vea al escribir.
- Un doble clic no repite la acción ni pulsa lo que aparece debajo; los clics rápidos en otras filas sí cuentan.

**Lo que no es obvio,** en el primer mockup y en cada cambio: si un edge case no tiene un estándar claro (pulsar fuera a mitad de escribir), mira normas o referentes y pregúntalo con tu recomendación (skill `comportamiento`). Lo estándar, hecho y resumido.

**Antes de enseñarlo:** míralo en móvil y escritorio, y en vacío y con error si los tiene. Repasa esta lista y la guía de la pantalla, corrige lo que falle y di en una línea qué no has podido comprobar.
