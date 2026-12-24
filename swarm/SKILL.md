---
name: swarm
description: >-
  Decide si un trabajo grande merece varios agentes y los dirige sin gastar de más: cuándo repartir, cómo, qué revisar y
  cuándo parar. USAR con «swarm», «swarm it», «continúa con agentes» o «hazlo todo tú con agentes».
argument-hint: "[qué construir | continúa | solo una parte]"
---

# Swarm

**Encargo:** $ARGUMENTS

Todo son valores por defecto, a tu criterio, salvo «Límites». Cuándo preguntar y cuánto probar, en el `CLAUDE.md` general.

## Antes de repartir

- **¿Hace falta?** Casi siempre basta con hacerlo tú, seguido, aunque diga «swarm»: dilo y empieza. Cada agente relee el proyecto y gasta aparte. Compensan con trozos de verdad independientes (en código, menos de los que parece) o si el trabajo no cabe en una conversación.
- **¿Cuánto merece?** Di en dos líneas las partes, el tiempo aproximado y qué dejarías fuera en una versión corta, y empieza. Si los arreglos se comen ese tiempo, recorta alcance, no alargues.
- **¿Qué puede tumbar el plan?** Un límite de tamaño, un permiso, una API que no hace lo supuesto: va primero.

## Repartir

- **Por archivos, no por funciones.** Lo que comparte archivos es una sola parte, o va seguido con el mismo agente. Dos a la vez suelen bastar.
- **Encargo de cada agente**, media página: qué conseguir, qué no romper, qué módulo imitar, cómo se comprueba, qué devolver y las decisiones que le afecten (no ha visto la conversación). El cómo es suyo.
- **Cada uno en su copia** (`isolation: "worktree"`), sobre una rama de integración `swarm/<tema>`.
- **Lo pequeño, tú:** reactivar a un agente sale más caro.
- **El estado, en el plan del proyecto** solo si puede pasar de una conversación, para seguir con «continúa».

## Revisar

- **Lees tú el diff de cada parte** y pasas todos los tests una vez, al unir.
- **Un agente revisor es caro:** uno en todo el encargo, y solo si hay permisos, dinero, datos personales o migraciones. Que no haya escrito esa parte. Dile qué daño te preocupa, no una lista de casos raros: encontraría algo en todos.
- **Una ronda suele valer**; el arreglo lo compruebas tú. Si falla dos veces, suele ser el planteamiento.

## Al parar

En corto: qué funciona y cómo probarlo, qué queda apuntado, preguntas con tu recomendación y la rama. Quita copias y ramas ya unidas.

## Límites

- La rama principal, desplegar y subir son del usuario; sus cambios sin guardar no se tocan.
- Una regla de negocio no escrita (precios, impuestos, permisos) se pregunta.
- Migraciones, de una en una y nunca en producción.
- Un test no se debilita ni se borra para que pase.
- Di lo que no has comprobado.
