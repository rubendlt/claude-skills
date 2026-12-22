---
name: spec
description: >-
  Spec (PRD) de una feature antes de implementarla, escrito donde el proyecto guarda los suyos. USAR cuando se pida un
  spec o PRD, o antes de una feature que toque varias partes del proyecto o tenga dudas de comportamiento. No: bugs con
  causa clara, ajustes pequeños, features ya especificadas.
argument-hint: <nombre o descripción de la feature>
---

# Spec antes de implementar

**Feature:** $ARGUMENTS

Sirve para decidir antes de escribir código qué se hace, qué queda fuera y cómo se sabe que está terminado. Acaba en el documento; se implementa cuando el usuario lo aprueba.

- **Lee** los documentos y el código que toque. Si la feature ya está especificada, propón completar ese documento. Si choca con una decisión anterior, manda lo que se pide ahora y el spec dice cuál cambia.
- **Pregunta** solo lo que cambiaría el spec: quién la usa, el caso principal, qué queda fuera. Lo demás se deduce y se dice.
- **Escríbelo** donde y como el proyecto guarda sus specs; sin convención, `spec.md` en la raíz con estos apartados, sin los que no apliquen:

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
