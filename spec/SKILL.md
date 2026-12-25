---
name: spec
description: >-
  Spec (PRD) de una feature antes de implementarla, escrito donde el proyecto guarda los suyos. USAR cuando se pida, o
  antes de una feature que toque varias partes del proyecto o tenga dudas de comportamiento. No: bugs con causa clara,
  ajustes pequeños, features ya especificadas.
argument-hint: <nombre o descripción de la feature>
---

# Spec antes de implementar

**Feature:** $ARGUMENTS

Decide qué se hace, qué no y cómo se sabe que está terminado. Acaba en el documento; se implementa cuando el usuario lo apruebe.

- **Lee** los documentos y el código que toque. Si ya está especificada, propón completar ese documento. Si choca con una decisión anterior, manda lo que se pide ahora y el spec dice cuál cambia.
- **Pregunta** solo lo que cambiaría el spec: quién la usa, caso principal, qué queda fuera. Cómo responde la interfaz, con la lista de `comportamiento`, entera: lo estándar se escribe, lo dudoso se pregunta. Si la feature es grande o la idea está verde, por rondas: primero lo que condiciona lo demás, con tu recomendación, y después lo que abran las respuestas. Lo que se pueda mirar en el código no se pregunta.
- **No rellenes huecos en silencio:** un caso sin decidir va a «Preguntas abiertas», no a «Comportamiento esperado» como si se hubiera acordado.
- **Escríbelo** donde y como el proyecto guarda los suyos; sin convención, `spec.md` en la raíz, sin los apartados que no apliquen:

```markdown
# Spec: <feature>
## Problema                  qué resuelve y por qué ahora, en una o dos frases
## Usuarios                  quién y en qué contexto
## Comportamiento esperado   casos principal y secundarios, y qué pasa si falla (error, sin conexión, sin permisos, vacío)
## Fuera de alcance
## Datos                     modelo, reglas de acceso, migraciones
## Impacto en el código      qué se toca y qué se puede romper
## Criterios de terminado    comprobables, con las comprobaciones del proyecto
## Preguntas abiertas        qué falta decidir y quién lo decide
```

Cierra con tres líneas: lo más importante, la ruta y las preguntas abiertas.
