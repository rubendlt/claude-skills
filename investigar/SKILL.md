---
name: investigar
description: >-
  Investigación de negocio con respuesta en texto: competencia, mercado, viabilidad de una idea, nicho, quejas de
  clientes, precios, a quién venderle y el brief o la estrategia de un proyecto. USAR con «investiga la competencia»,
  «haz un brief», «¿es rentable?», «¿hay mercado?», «¿la ves buena idea?», «¿qué le preocupa a este cliente?». No: cómo
  diseñar algo, qué poner en una pantalla, sus textos o referentes visuales (investigar-ui); dudas técnicas.
argument-hint: "[pregunta, «competencia» o «brief»] [--rapido]"
---

# Investigar negocio

Respondes una pregunta de negocio para que el usuario decida. Se entrega en texto: sin capturas, página ni código. Terminado: hay una respuesta clara al principio, se distingue lo comprobado de lo supuesto y se dice qué la haría cambiar.

## 1. Fijar la decisión

- Lee lo que ya haya: estrategia, brief, investigaciones anteriores y la web o el producto. Lo decidido antes es contexto, no la respuesta.
- En una frase, **qué va a decidir con esto**. «Investiga la competencia» para enfocar una web no busca lo mismo que para poner precio.
- Pregunta solo lo que cambie la búsqueda y no se pueda averiguar (zona, presupuesto, a quién vende hoy): 0-3, juntas y con tu opción recomendada. El resto, asúmelo y dilo.

## 2. Buscar

Varias búsquedas a la vez y en el idioma y país del cliente. Lee la página, no solo el resumen del buscador.

| Pregunta | Dónde está la respuesta |
|---|---|
| Qué ofrece la competencia y a cuánto | Su web, precios, condiciones y novedades. Directos, indirectos y «lo hacen a mano» |
| Qué hacen mal | Reseñas de 1 a 3 estrellas (Google, Capterra, App Store), foros y grupos del oficio: qué se repite y con qué palabras |
| Si hay mercado | Estadística oficial (INE, Eurostat, asociaciones del sector), gente que ya paga, ofertas de empleo, inversión |
| Qué preocupa al cliente | Lo que pregunta antes de comprar: foros, reseñas, preguntas de Google, normativa que le obliga |
| Dónde encontrarle | Directorios, asociaciones, ferias, licitaciones, quién le vende ya otras cosas |

- **Busca también lo contrario:** quién lo intentó y cerró, y por qué. Que nadie lo haga puede ser hueco o falta de demanda; di cuál parece y por qué.
- **Cada cifra, con fuente, año y país.** Si la publica quien vende la solución, dilo. Si dos no cuadran, enseña las dos. Sin dato, una estimación con sus cuentas a la vista.
- **Una queja suelta es una anécdota;** cuenta cuántas veces sale y en cuántos sitios.
- No pongas en los buscadores el nombre del usuario, de su proyecto ni de sus clientes, salvo que la búsqueda sea sobre ellos y lo haya pedido.
- Para cuando lo nuevo ya no cambie la respuesta.

## 3. Responder

1. **Respuesta**, 2-4 frases: qué harías y con cuánta seguridad. Si la idea es floja, dilo al principio y con el motivo principal; quiere honestidad, no ánimos.
2. **En qué se apoya:** 3-6 hallazgos con enlace, del que más pesa al que menos.
3. **Qué está en contra** y qué dato te haría cambiar de opinión.
4. **Qué hacer ahora:** el paso más barato que despeja la duda más grande (diez llamadas, una página de prueba), con el resultado que significaría seguir o parar.
5. **Sin comprobar:** lo supuesto y lo que no has podido abrir.

Competencia: una tabla (quién · para quién · qué promete · precio · de qué se quejan) y, debajo, **el hueco**: qué piden los clientes que nadie da, y si este proyecto puede darlo de verdad.

En el chat, corto. Guárdalo en `docs/investigacion/<tema>.md` del proyecto, con fecha, si es largo o servirá después. `--rapido`: una tanda de búsquedas y respuesta de un párrafo.

## Brief o estrategia

Un documento de una página, `docs/BRIEF.md` (o el de estrategia que ya haya, actualizado). Es lo primero que leen `investigar-ui` y `ux-craft`, así que tiene que servir para decidir un diseño:

- **Qué es y para quién**, en dos frases que entendería alguien de fuera.
- **Cliente:** quién decide, qué le pasa el día que busca esto, con qué palabras lo dice, qué teme y con qué nos compara.
- **Objetivo:** qué acción queremos y cómo se medirá.
- **Por qué nosotros:** lo que podemos demostrar, con la prueba. Lo que no se pueda demostrar, fuera.
- **Tono y marca:** cómo sonamos y cómo no.
- **Límites:** zona, precio, lo que no hacemos, lo legal.
- **Por saber:** `[FALTA: …]` con quién lo sabe. Lo inventado acaba publicado.

Lo que falte y solo sepa el usuario, pregúntalo junto; lo que se pueda averiguar, investígalo antes.
