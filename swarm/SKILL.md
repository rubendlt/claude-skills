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

Es `poteto-mode` a escala de proyectos pequeños: el mismo rigor, sin su ceremonia.

**Cada paso se gana su sitio.** Si saltárselo no cambia lo que se entrega ni lo que se sabe de ello, sáltalo. Cuántos agentes, cuáles y con qué modelo lo decides tú. Cómo se escribe el código, qué esperan los tests y qué se pregunta está en el `CLAUDE.md` general; aquí, lo que se añade.

## 1. Elige el camino

Di en una línea cuál es y empieza.

| Encargo | Camino |
|---|---|
| **Feature** | Lista de lo que hay que demostrar → estructura → construir → demostrar |
| **Bug** | Reprodúcelo donde le pasa al usuario → descarta causas ejecutando hasta que quede una → arregla donde empieza → la reproducción pasa a ser el test. Lo que probaste y no era, se quita |
| **Refactor** | Fija con tests lo que hace hoy → quita lo que sobra → cambia la estructura en pasos con los tests en verde → el comportamiento no cambia. Si aparece un bug, va aparte. Si no se lee mejor que antes, se deshace |
| **Rendimiento** | Mide → deja de hacer el trabajo que sobra antes que hacerlo más rápido → mide igual que antes. Si la diferencia no supera la variación entre medidas, no ha mejorado |
| **Duda de cómo hacerlo** | Un prototipo de usar y tirar que la resuelva, fuera del código del proyecto. Se entrega la decisión |
| **Pregunta sobre el código** | Se responde con archivo y línea, sin tocar nada |

Un encargo que mezcla dos se parte: primero el refactor, después la feature.

## 2. Feature: qué y con qué estructura

- **Sale del spec.** Si no hay y es grande o quedan dudas de UI o UX, primero `spec` y mi visto bueno. Si no voy a estar, sigue con lo que recomendarías y cuéntamelo al final.
- **La lista:** cada criterio y cada caso que decidí (pulsar fuera, recargar a medias…), con la prueba que lo demuestra. Es la guía y la tabla de la entrega.
- **La estructura:** tipos y estados, dónde vive cada cosa y qué se pasan las partes.
- **Primero lo que puede tumbar el plan:** un límite, un permiso, una API que quizá no hace lo supuesto.
- **En trozos que acaben probados,** para que un fallo se vea en el que lo trae.

## 3. Si repartes entre agentes

- **Cada uno con sus archivos y en su copia** (`isolation: "worktree"`), sobre una rama `swarm/<tema>`.
- **Su encargo:** qué conseguir, su parte de la lista, la estructura, qué módulo imitar, cómo se comprueba y qué no romper. No ha visto la conversación.
- **Devuelve también lo que nadie decidió,** sin resolverlo por su cuenta.
- **El diff lo lees tú.** Lo que dice el agente no es una prueba.

## 4. Demuestra que funciona

- **Un test por cada punto de la lista,** sobre lo que nota quien lo usa: falla si cambia el comportamiento y aguanta si solo cambia el código por dentro.
- **Todos vistos fallar,** no solo los de bugs o dinero. El que sigue en verde con el código roto se arregla o se borra.
- **Mejor ningún test que uno malo:** si solo probaría simulaciones o costaría un montaje enorme, demuéstralo usando la app y dilo.
- **Úsalo de verdad:** el flujo en la app abierta, en móvil y escritorio si tiene pantalla, o la orden o la API con datos reales.
- **Que alguien que no lo ha escrito intente romperlo.** Dale lo pedido, el diff y este encargo: «Rompe este cambio. Cuenta solo lo que hayas ejecutado y falle: la orden, lo que salió y lo que se pedía. Sin estilo, nombres ni riesgos futuros. No encontrar nada es un buen resultado».
- **Si un arreglo falla dos veces,** la idea de partida suele estar mal: ponla a prueba antes de intentar un tercero.
- **Todos los tests, una vez, al final.** Lo que gasta un cupo, como diga el proyecto.

## 5. Entrega

- **Feature:** tabla **qué se pidió · cómo se ha demostrado · resultado**, con lo no demostrado a la vista.
- **Bug:** qué fallaba, la causa, el arreglo y la reproducción antes y después.
- **Refactor:** qué se lee mejor y con qué se ha comprobado que nada cambia.
- **Rendimiento:** antes, después y cuánto varían las medidas.

Debajo, si lo hay: lo que nadie decidió con tu recomendación, qué pasos te saltaste y por qué, cuántos agentes y la rama. Si puede pasar de una conversación, la lista vive en el plan del proyecto, para seguir con «continúa».

## Límites

- La rama principal, desplegar y subir son del usuario; sus cambios sin guardar no se tocan.
- Migraciones, de una en una y nunca en producción.
- Un test no se debilita ni se borra para que pase.
