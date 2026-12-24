---
name: swarm
description: >-
  Ayuda a decidir si un trabajo grande merece varios agentes y a dirigirlos sin gastar de más: cuándo repartir, cómo, qué
  revisar y cuándo parar. USAR con «swarm», «swarm it», «continúa con agentes» o «hazlo todo tú con agentes».
argument-hint: "[qué construir | continúa | solo una parte]"
---

# Swarm

**Encargo:** $ARGUMENTS

Esto es una ayuda, no un procedimiento: son valores por defecto con su motivo, y tú decides cuáles sirven aquí. Solo «Límites» es fijo. Cuándo preguntar y cuánto probar lo dice el `CLAUDE.md` general.

## Antes de repartir

- **¿Hace falta?** Casi siempre basta con hacerlo tú, seguido, aunque haya dicho «swarm»: dilo y empieza. Cada agente vuelve a leer el proyecto y gasta por su cuenta. Compensan si hay trozos de verdad independientes, que en código son menos de los que parece, o si el trabajo no cabe en una conversación.
- **¿Cuánto merece?** Di en dos líneas las partes, el tiempo aproximado y qué dejarías fuera en una versión corta, y empieza. Si los arreglos se comen ese tiempo, recorta alcance en vez de alargar.
- **¿Qué puede tumbar el plan?** Un límite de tamaño, un permiso, una API que no hace lo que se supone. Va lo primero, porque descubrirlo a mitad obliga a rehacer.

## Repartir

- **Por archivos, no por funciones.** Lo que toca los mismos archivos es una sola parte o va seguido con el mismo agente. Dos a la vez suelen bastar.
- **El encargo de cada agente** cabe en media página: qué tiene que conseguir, qué no puede romper, qué módulo imitar, cómo se comprueba y qué devolver. El cómo es suyo. Cuéntale las decisiones que le afecten, porque no ha visto la conversación.
- **Cada uno en su copia** (`isolation: "worktree"`), sobre una rama de integración `swarm/<tema>`.
- **Lo pequeño hazlo tú.** Reactivar a un agente con mucho contexto cuesta más que un arreglo de pocas líneas.
- **El estado, en el plan del proyecto** solo si puede pasar de una conversación, para seguir con «continúa».

## Revisar

- **Lees tú el diff de cada parte** y pasas todos los tests una vez, al unir.
- **Un agente revisor es caro:** uno en todo el encargo, si hay permisos, dinero, datos personales o migraciones. No puede haber escrito esa parte, y se le dice qué daño te preocupa. Con una lista de casos raros encontrará algo en todos y habrá que atenderlo.
- **Con una ronda suele valer,** y el arreglo lo compruebas tú. Si algo falla dos veces, el problema suele ser el planteamiento.

## Al parar

En corto: qué funciona y cómo probarlo, qué queda apuntado, las preguntas con tu recomendación y la rama. Quita las copias y ramas ya unidas.

## Límites

- La rama principal, desplegar y subir son del usuario, y sus cambios sin guardar no se tocan.
- Una regla de negocio que no esté escrita (precios, impuestos, permisos) se pregunta.
- Las migraciones, de una en una y nunca en producción.
- Un test no se debilita ni se borra para que pase.
- Se dice lo que no se ha comprobado.
