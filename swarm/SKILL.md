---
name: swarm
description: >-
  Dirige varios agentes para avanzar solo en un proyecto grande: plan, specs, código, comprobación y unión, parte a parte
  hasta acabar. USAR con «swarm», «swarm it», «continúa con agentes» o «hazlo todo tú con agentes». No: una tarea que
  cabe en una conversación, o si no se han pedido agentes.
argument-hint: "[qué construir | continúa | solo una parte]"
---

# Swarm

**Encargo:** $ARGUMENTS

Tú diriges: decides, repartes, compruebas y unes. El código lo escriben los agentes, para que tu contexto aguante hasta el final. Termina cuando todas las partes del plan están unidas y comprobadas, o cuando lo que queda depende de una respuesta del usuario. Hasta entonces, al acabar una tanda empieza la siguiente sin preguntar.

## 1. El plan

El estado vive en `docs/PLAN.md` (o donde el proyecto tenga el suyo), no en la conversación: así se puede parar y seguir con «continúa». Si existe, compruébalo contra el código y sigue por donde va. Si no, lee el proyecto y escríbelo:

- **Normas que ya sigue el código,** con un módulo bueno como ejemplo a imitar.
- **Partes**, cada una con: qué hace, de cuáles depende, qué archivos toca, cómo se comprueba y estado (pendiente, en curso, unida, bloqueada). Una parte cabe en un agente y se puede probar sola.
- **Preguntas para el usuario** y **decisiones tomadas**, con su porqué.

Una regla de negocio que no esté en el código ni en los documentos (impuestos, redondeos, permisos, estados de una factura) no se inventa: se apunta como pregunta, esa parte queda bloqueada y se sigue con las demás. Lo técnico y reversible lo decides tú y lo apuntas. Al empezar un plan nuevo, haz juntas las preguntas que bloqueen más partes; si no hay nadie para contestar, sigue con lo que no dependa de ellas.

## 2. Cada tanda

Todo va a una rama de integración, `swarm/<tema>`. La principal no se toca: unirla es del usuario.

1. **Elige** hasta 3 partes sin dependencias pendientes y que no toquen los mismos archivos. Las migraciones, de una en una, y en una base de datos local o de pruebas.
2. **Escribe su spec** corto en `docs/specs/<parte>.md`: comportamiento, qué pasa si falla, fuera de alcance y criterios comprobables. Haz commit en la rama de integración para que los agentes lo vean.
3. **Lanza un agente por parte,** a la vez, con `isolation: "worktree"`. Solo sabe lo que le digas: ruta del spec, módulo a imitar, comandos de comprobación y esto:
   - Crea tu rama desde la de integración: `git switch -c swarm/<tema>-<parte> swarm/<tema>`.
   - Escribe tests de los criterios del spec, no de cómo está hecho el código. No se cambia ni se borra un test ajeno para que pase.
   - Haz commit y devuelve: rama, qué has comprobado con su salida, y dudas. Si falta una regla de negocio, para y dilo.
4. **Comprueba con otro agente** (`code-reviewer`) que no haya escrito esa parte: spec y diff, pasa los tests y busca un caso real que falle. Solo frena un fallo que se pueda enseñar; lo demás se apunta. Dinero, permisos, autenticación y migraciones los lees además tú.
5. **Los fallos** vuelven al mismo agente (`SendMessage`). Si a la segunda sigue mal, la parte está mal planteada: rehaz el spec o divídela.
6. **Une** de una en una y pasa todos los tests después de cada unión. Actualiza el plan, haz commit y quita el worktree y sus ramas ya unidas (`git branch -d`).

## 3. Al parar

En corto: qué está unido y con qué prueba, qué queda, las preguntas pendientes con tu respuesta recomendada, y la rama. Señala con `⚠️` lo que toque dinero, permisos, autenticación o base de datos, para que lo revise a mano. Sin desplegar ni subir nada, salvo que se haya pedido.
