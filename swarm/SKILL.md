---
name: swarm
description: >-
  Modo de trabajo para construir, arreglar o rehacer código y demostrar que funciona: elige el camino según el encargo
  (feature, bug, refactor, rendimiento, duda) y le da el rigor que merece. USAR con «swarm», «swarm it», «continúa con
  agentes» o «hazlo todo tú con agentes». No: escribir el spec (spec), textos o estilos sueltos.
argument-hint: "[qué construir o arreglar | continúa]"
---

# Swarm

**Encargo:** $ARGUMENTS

Es `poteto-mode` a escala de proyectos pequeños: el rigor va con lo que puede salir mal, no con lo que ocupa el cambio. Cuántos agentes, cuáles y con qué modelo lo decides tú. Cómo se escribe el código, los tests y qué se pregunta está en el `CLAUDE.md` general; aquí, lo que se añade.

## 1. Elige el camino

Di en una línea cuál es y si es delicado (apartado 3), y empieza.

| Encargo | Camino |
|---|---|
| **Feature** | Lista de lo que hay que demostrar → estructura → construir → demostrar |
| **Bug** | Reprodúcelo donde le pasa al usuario → descarta causas ejecutando hasta que quede una → arregla donde empieza → mira qué más pasa por ahí → la reproducción pasa a ser el test. Lo que probaste y no era, se quita |
| **Refactor** | Fija con tests lo que hace hoy → quita lo que sobra → cambia la estructura en pasos con los tests en verde. Si aparece un bug, va aparte. Si no se lee mejor que antes, se deshace |
| **Rendimiento** | Mide → deja de hacer el trabajo que sobra antes que hacerlo más rápido → mide igual que antes. Si la diferencia no supera la variación entre medidas, no ha mejorado |
| **Duda de cómo hacerlo** | Un prototipo de usar y tirar que la resuelva, fuera del código del proyecto. Se entrega la decisión |
| **Pregunta sobre el código** | Se responde con archivo y línea, sin tocar nada |

Un encargo que mezcla dos se parte: primero el refactor, después la feature.

## 2. Si es una feature

- **Sale del spec.** Si no hay y es grande o quedan dudas de UI o UX, primero `spec` y mi visto bueno. Si no voy a estar, sigue con lo que recomendarías y cuéntamelo al final.
- **La lista:** cada criterio y cada caso que decidí (pulsar fuera, recargar a medias…), con la prueba que lo demuestra.
- **Primero lo que puede tumbar el plan:** un límite, un permiso, una API que quizá no hace lo supuesto. Después, en trozos que acaben probados.

## 3. Demuestra que funciona

**Siempre:**

- **Un test por cada punto que cambie lo que nota quien lo usa.** Si solo probaría simulaciones, mejor ninguno: demuéstralo usando la app y dilo.
- **Úsalo de verdad:** el flujo en la app abierta, en móvil y escritorio si tiene pantalla, o la orden o la API con datos reales.
- **Al final, lo que el proyecto pida para darlo por terminado,** una vez y sin ampliarlo. Si no dice nada, los tests de lo tocado.

**Si es delicado** (permisos, dinero, datos guardados o varias partes a la vez), además:

- **Todos los tests nuevos, vistos fallar.** El que sigue en verde con el código roto se arregla o se borra.
- **Alguien que no lo ha escrito intenta romperlo.** Dale lo pedido, el diff y este encargo: «Rompe este cambio. Cuenta solo lo que hayas ejecutado y falle: la orden, lo que salió y lo que se pedía. Sin estilo, nombres ni riesgos futuros. No encontrar nada es un buen resultado». Si el proyecto ya pide una revisión, como `/code-review`, vale esa.

**Si un arreglo falla dos veces,** la idea de partida suele estar mal: ponla a prueba antes de intentar un tercero.

## 4. Si repartes entre agentes

- **Cada uno con sus archivos y en su copia** (`isolation: "worktree"`).
- **Su encargo:** qué conseguir, su parte de la lista, la estructura, qué módulo imitar y cómo se comprueba. No ha visto la conversación. Devuelve también lo que nadie decidió, sin resolverlo por su cuenta.
- **El diff lo lees tú.** Lo que dice el agente no es una prueba.

## 5. Entrega

Qué se pidió, cómo se ha demostrado y qué queda sin demostrar. En un bug, también la causa; en rendimiento, antes y después. Debajo, lo que nadie decidió, con tu recomendación. Si puede pasar de una conversación, la lista vive en el plan del proyecto, para seguir con «continúa».

## Límites

- Se trabaja en una rama `swarm/<tema>` sacada de la principal, salvo que la actual ya sea de este encargo. Fusionar, subir y desplegar son del usuario; sus cambios sin guardar no se tocan.
- Migraciones, de una en una y nunca en producción.
- Un test no se debilita ni se borra para que pase.
