---
name: comportamiento
description: >-
  Edge cases de la interfaz sin respuesta obvia (pulsar fuera a mitad de escribir, vaciar el texto, salir a medias, borrar,
  fallo de red): los busca, se informa y pregunta, en vez de suponerlos. USAR al hacer el primer mockup o prototipo de algo
  que responde a quien lo usa (comentarios, formulario, modal, editor, menú, arrastrar, guardar, borrar) y cada vez que se
  pida un cambio en cómo funciona. No: estilos, textos, bugs con causa clara, backend.
argument-hint: "[pieza o encargo]"
---

# Edge cases: qué se hace, qué se pregunta

El usuario descubre usándolo lo que se decidió por él. Le gusta que lo estándar se haga, y que lo dudoso se investigue y se le pregunte. Esto es su flujo habitual, no un trámite: adáptalo al encargo y decide tú qué merece una pregunta.

## Dónde suelen esconderse

En un cambio, mira también lo que abre: «que se edite en el sitio» trae «¿y si pulsa fuera a mitad?» y «¿y si abre otro?».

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

## Obvio o dudoso

- **Obvio:** lo dicen el encargo, el proyecto o la base (`~/.claude/skills/global/base.md`), o los productos conocidos lo hacen igual. Hazlo y resúmelo.
- **Dudoso:** dos buenos productos lo resolverían distinto, puede perderse algo escrito, depende de su negocio, o te parece obvio pero no sabes decir por qué.

Una duda pequeña y fácil de cambiar puedes decidirla tú y contarla. Pregunta cuando equivocarse se note al usarlo.

## Decidir con buena información

Tanto si preguntas como si decides tú, que lo dudoso no salga de memoria. Suele bastar con `nng` y `normas`, que están en el equipo. Si no lo aclaran o se contradicen, mira cómo lo hacen 2-3 productos con el mismo problema (`investigar-ui`, paso 2). Si resulta que hay un estándar, ya no hace falta preguntar. Las reglas de su negocio no se buscan: se preguntan. Sin fuente, di «criterio propio».

## Cuándo preguntar

- **Antes del primer mockup:** lo que cambiaría su estructura y obligaría a rehacerlo. Muchas veces no hay nada; entonces, empieza.
- **Al enseñarlo:** el resto, ya hecho con lo que recomiendas, para que lo pruebe antes de responder. Dale cómo ver cada estado (vacío, error, cargando, a medias): enlaces o una página, lo que ya use el proyecto.
- **Cuando pide un cambio:** aplica lo claro y pregunta lo dudoso en el mismo mensaje, sin tocarlo hasta que responda.

Pocas y buenas, con lo que más cambia el uso arriba. Una sola va en una frase; varias se leen mejor así:

| # | Si alguien… | Haría | Otra opción | Por qué |
|---|---|---|---|---|
| 1 | Pulsa fuera con un comentario a medias | Dejarlo abierto con el texto | Cerrarlo y guardar un borrador | Qué dice la fuente, con enlace |

**Doy por hecho:** Esc cierra, el doble clic no envía dos veces…

Que se sepa qué está ya hecho y qué espera respuesta, y que pueda contestar «vale» o los números que cambiaría. Si no hay dudas, no inventes preguntas. Si dice que no preguntes o «haz lo que veas», decide tú y cuéntalo al final.

## Al terminar

Prueba en la pantalla los casos acordados y los que diste por hechos. Si el proyecto guarda decisiones, apunta ahí lo acordado, para no volver a preguntarlo.
