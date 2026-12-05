---
name: movimiento
description: "Animación y movimiento en web y en Expo/React Native (guías de Emil Kowalski): construir una animación o transición, revisar la que hay, auditar el movimiento de todo el código, buscar qué debería animarse y qué no, arreglar animaciones que van a tirones y poner nombre a un efecto («¿cómo se llama cuando…?»). USAR cuando haya que animar algo, añadir gestos, sheets, transiciones o respuesta al toque, revisar o auditar motion, o cuando una animación pierda fotogramas."
argument-hint: "[construir|expo|rendimiento|revisar|auditar|oportunidades|vocabulario] [encargo o rutas]"
---

# Movimiento

Una skill con siete guías. Lee **solo la guía del modo** que pide el encargo (y su archivo de apoyo si la guía lo manda), nunca todas.

| Modo | Cuándo | Guía |
|---|---|---|
| construir | animar algo en web desde cero: si animarlo, propiedad, curva, duración, interrupción, salida | `animate/guia.md` (+ `RECIPES.md` para casos típicos) |
| expo | cualquier animación o gesto en Expo / React Native (Reanimated, Gesture Handler, haptics) | `animate-expo/guia.md` (+ `RECIPES.md`) |
| rendimiento | va a tirones, pierde fotogramas, elegir propiedad, CSS frente a JS, `will-change` | `animation-performance/guia.md` (+ `performance-cheatsheet.md`) |
| revisar | tras escribir o cambiar motion, o cuando el usuario pide revisarlo | `review-animations/guia.md` (+ `STANDARDS.md`) |
| auditar | revisar el movimiento de todo el código y planificar mejoras, sin tocar código | `improve-animations/guia.md` (+ `AUDIT.md`, `PLAN-TEMPLATE.md`) |
| oportunidades | «¿qué se podría animar aquí?»: propone y descarta, sin implementar | `find-animation-opportunities/guia.md` |
| vocabulario | poner nombre a un efecto descrito de forma vaga | `animation-vocabulary/guia.md` |

Cuando una guía mencione otra skill por su nombre antiguo (`animate`, `review-animations`, `improve-animations`…), es la carpeta del mismo nombre aquí dentro.

## Reglas por encima de las guías

- **El proyecto manda.** Si su `CLAUDE.md` limita el movimiento (p. ej., «nada se mueve si no lo mueve el usuario»), las guías solo sirven para lo permitido. Mejor proponer menos movimiento que justificar más.
- **Sin subagentes por defecto.** Donde una guía diga que se lancen subagentes en paralelo (auditar), hazlo inline salvo que el usuario los pida.
- **Lo que cuentan los equipos de producto** (criterio, `fuentes/equipos/guia.md` § 4): animar solo lo que explica algo, como arrastrar una tarea a otro estado y ver adónde va; «si animas todo, parece un árbol de Navidad» (Linear). En marketing, preguntar si apoya el mensaje o solo roba atención (Vercel). Afinar hasta que sea sutil: Stripe pasó por versiones con demasiadas líneas y una bola demasiado rápida, y retrasó su web un mes porque cuatro animaciones se sentían torpes. Prototipar el movimiento en el navegador, no en Figma (las curvas se sienten distintas), y en animaciones complejas, una página con controles para que el diseñador ajuste solo (Vercel). Los menús nacen de su disparador (Linear).
- **Sajid** (criterio y recetas CSS, `fuentes/sajid/guia.md` § 11): el timing manda (en «añadir al carrito» el contador cambia cuando llega la imagen, no al pulsar); curvas propias en vez de las de palabra, con su rebote `cubic-bezier(0.3, 0.8, 0.2, 1.3)` solo donde el peso tenga sentido; `perspective: 800px` para 3D creíble; morph SVG con el mismo número de puntos. Sus demos no traen `prefers-reduced-motion` y animan `left`/`width`: aplicarlas con las reglas de `animation-performance` y `review-animations`.
- **Gestos: cuándo se decide la acción** (Rauno Freiberg, `fuentes/equipos/guia.md` § 11): lo ligero se dispara durante el gesto al pasar un umbral; lo destructivo, solo al soltar, para poder arrepentirse. La respuesta empieza en el primer píxel (escala que sigue al dedo, no un salto en el umbral). Lo de al lado se puede mirar sin comprometerse hasta soltar. El origen dice de dónde viene (abrir desde el icono si está a la vista). El dedo tapa lo que toca: el arrastre sigue aunque se salga del control, y lo de debajo se enseña fuera del dedo.
- **Nombrar para poder pedirlo** (Mutter, § 11; Rauch, § 8): «no puedes pedir lo que no sabes nombrar». Estado oculto en un píxel (punto de sin guardar, *cursor affinity*), imanes y zonas de clic que perdonan, el mismo gesto girado 90° como otro patrón. Para el glosario: modo vocabulario.
- **En webs de marketing** (`fuentes/ycreview/guia.md` § 7): «¿lo harías si te costara una semana?» (cursor perseguido, luz que sigue al ratón, línea de scroll: fuera); animar lo que refuerza el mensaje, lo que hay que recordar o el CTA cuando ya se ha entendido, nunca varias cosas a la vez; sin fade-in por bloque al hacer scroll ni scroll secuestrado; hover que refuerza, nunca que desvanece.
- El pulido general de interfaz (no solo motion) de Emil Kowalski y Apple está en `~/.claude/skills/fuentes/emil/` y `fuentes/apple/` (y resumido en las skills `premium` y `apps-moviles`).
