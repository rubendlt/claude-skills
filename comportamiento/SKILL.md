---
name: comportamiento
description: >-
  Pregunta qué hace la interfaz en cada situación (pulsar fuera, vaciar el texto, salir a medias, borrar, fallo de red)
  antes de programarla, en vez de suponerlo. USAR antes de crear o cambiar algo que responde a quien lo usa: comentarios,
  formulario, modal, editor, menú, arrastrar, guardar, borrar. No: estilos, textos, bugs con causa clara, backend.
argument-hint: "[pieza o encargo]"
---

# Comportamiento antes de programar

El usuario pide una pieza y descubre después, usándola, lo que se decidió por él. Aquí lo ve antes y lo corrige con una frase.

## 1. Busca lo que ya está decidido

El encargo, el código, los documentos del proyecto y las piezas parecidas que ya tiene. Lo resuelto se sigue y no se pregunta; si dos sitios se contradicen, eso sí.

## 2. Recorre la lista

Entera, aunque creas no tener dudas: lo que se da por supuesto no se nota.

- **Qué se ve:** qué aparece, dónde y en qué forma (modal o en el sitio, botón o menú).
- **Abrir y cerrar:** pulsar fuera, Esc, ✕, botón atrás, abrir otro con uno abierto.
- **Escribir:** enviar vacío, borrar todo al editar, texto muy largo, Intro.
- **Salir a medias:** cambiar de página, recargar o cerrar con algo escrito.
- **Guardar:** solo o con botón, qué se ve mientras, doble clic, sin red.
- **Borrar:** confirmar o deshacer, y qué se lleva por delante.
- **Quién:** quién ve, crea, edita y borra; sin sesión.
- **A la vez:** otra persona lo cambia o lo borra mientras lo tienes abierto.
- **Listas:** orden, dónde aparece lo nuevo, vacía, con muchos.
- **Tocar y mover:** móvil sin hover, teclado, arrastrar, seleccionar.

A la tabla va lo que dos buenos productos resolverían de forma distinta y todo lo que puede perder datos. Lo que solo tiene una respuesta sensata va debajo, en una línea, para que también se vea. El detalle visual (espacios, tamaños, tonos) lo decides tú.

## 3. Enséñalo y espera

Una tabla, con lo que más cambia el resultado arriba y sin jerga. Lo normal son 4-10 filas; si salen más, ve por piezas.

| # | Si alguien… | Haría | Otra opción |
|---|---|---|---|
| 1 | Borra todo el texto al editar y guarda | No deja guardar y avisa | Borrar el comentario |

**Doy por hecho:** Esc cierra, el doble clic no envía dos veces…

Si dudas de verdad entre dos, dilo en esa fila. Cierra con: «Dime "vale" o los números que cambiarías». Hasta entonces, no edites archivos.

Si ha dicho que no va a estar, que no preguntes o «haz lo que veas», sigue con lo de «Haría» y pásalo todo al paso 5.

## 4. Si aparece un caso al programar

Los casos raros salen muchas veces con el código delante. Si iría a la tabla, pregúntalo igual y sigue mientras con lo que no dependa de él.

## 5. Al terminar

- Prueba cada fila acordada.
- **He supuesto:** lo que se decidió sin preguntar y se nota al usarlo. Si no hubo nada, dilo.
- Si el proyecto guarda decisiones o specs, apunta ahí lo acordado, para no volver a preguntarlo.
