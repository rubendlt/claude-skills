---
name: conversion
description: >-
  Criterio de conversión para webs de empresa y de servicios (captación B2B): qué necesita creer el visitante, la
  hero, un solo camino de CTA y textos de botón, prueba social en el punto de duda, cuánta información enseñar, quitar
  el miedo, formulario de primer contacto, páginas de servicio, sobre nosotros, proceso y FAQ, el diseño que lleva a la
  acción, y medir antes de rediseñar. USAR al construir o revisar una home, landing, página de servicio o contacto cuyo
  objetivo es que contacten, pidan presupuesto o reserven, al pedir «revisa la conversión de mi web» o al auditar por
  qué una web «no convierte» (un encargo amplio lee la skill entera; una pregunta concreta, como el texto de la hero, solo
  su tema). No: tiendas (tiendas), que parezca cara (premium), apps
  (apps-moviles), cambios triviales.
argument-hint: "[página o encargo]"
---

# Conversión: que el visitante correcto dé el paso

Criterio de diseñadores con experiencia, **no evidencia**. Orden de autoridad: la estrategia y la marca del proyecto > evidencia (`normas`, `nng`, estudios citados) > esta skill. Cada consejo lleva su autor; el texto completo de cada uno está en `~/.claude/skills/fuentes/<autor>/guia.md`. Las cifras sin fuente son anécdotas del autor: no citarlas como dato.

## Qué leer: depende del encargo (decidir antes de nada)

| Encargo | Ejemplos | Qué se lee |
|---|---|---|
| **Amplio** | «mejora la conversión», «revisa la conversión de la web / de la home», «por qué no convierte», auditar una web, construir una home o landing entera | `python3 ~/.claude/skills/global/tema.py conversion` y **todas** sus partes enteras: los 12 archivos de esta skill, los casos, la guía de Crawford y lo de conversión de los demás autores. Después, el método de abajo con su tabla de cobertura |
| **Concreto** | «¿qué texto pongo en la hero?», «¿qué pongo en el botón?», «¿dónde van los logos?», «¿cuántos campos en el formulario?» | `tema.py` con el tema concreto (`hero`, `cta`, `prueba-social`, `landing`, `formularios`, `copy`, `precios`): junta lo de ese tema de esta skill y de todos los autores. Nada más, ni el método de revisión |

En la duda: si la pregunta nombra una pieza (hero, botón, formulario, FAQ, logos), es concreta; si nombra la web, una página entera o «la conversión», es amplia. El índice de abajo sirve para citar «`conversion` § N» y para ver de un vistazo qué hay.

## Índice

| Tema | Archivo (`references/`) | Crawford (`fuentes/crawford/guia.md`) | Responde a |
|---|---|---|---|
| Evidencia B2B (NN/g): manda sobre el criterio | `evidencia-b2b.md` | — | precio, contacto, miedo al comercial, especificaciones; léase también en cualquier pregunta concreta sobre esos temas |
| Confianza (capacidad, integridad, benevolencia) y personalización por nivel de awareness | `confianza-awareness.md` | — | qué falta para que se fíen, «solo quiere venderme», enseñar por qué te necesitan, qué enseñar en cada página de entrada según lo que ya sabe el visitante |
| § 1 Antes de diseñar: decisión y qué necesita creer | `1-decision.md` | § 1 | qué tiene que entender el visitante, la oferta en una frase |
| § 2 La hero | `2-hero.md` | § 2 | qué va en la hero; para el **texto** de la hero, también § 6 |
| § 3 Un solo camino de CTA | `3-cta.md` | § 3 | texto, número y sitio de los botones; vías de contacto |
| § 4 Prueba social y confianza | `4-prueba-social.md` | § 4 | logos, casos, testimonios, garantías, cifras |
| § 5 Cuánta información enseñar | `5-informacion.md` | § 4 | quitar o reorganizar secciones, acordeones, pestañas, vídeo |
| § 6 Texto que vende | `6-texto.md` | § 10 | titulares, copy, qué pasa después |
| § 7 Diseño que lleva a la acción | `7-diseno.md` | § 5-8 | jerarquía, color del CTA, fotos, aire, confianza visual, móvil, movimiento |
| § 8 Páginas y piezas de captación | `8-paginas.md` | § 10 | orden de una home (plantilla de flujo de 10 pasos), formulario, confirmación, sobre nosotros, proceso, FAQ, servicio, menú |
| § 9 Revisar y medir | `9-medir.md` | § 11 | diagnosticar, medir, probar el formulario, tests A/B |
| Antipatrones rápidos | `antipatrones.md` | § 9 | repaso de errores típicos |
| Casos con antes y después | `casos-crawford.md` (índice al principio) | — | justificar un cambio con un caso parecido; vídeo de origen en `fuentes/crawford/references/fuentes.md` |

Otras skills citan «`conversion` § N «Título»»: es el archivo de esa fila.

## Método del encargo amplio

1. **El proyecto primero.** `CLAUDE.md`, documentos de decisiones y de estrategia (`docs/`, `DECISIONES.md`) y la memoria. Las decisiones anteriores son contexto con fecha, no límites («Lo ya decidido» en `~/.claude/CLAUDE.md`): anotar qué consejo choca con cuál (p. ej. «verbo concreto en el CTA» frente a un texto de botón elegido por el usuario) para decirlo, no para callarse el consejo.
2. **Leer todo el tema** (`tema.py conversion`, todas las partes enteras), después del paso 1 para leerlo ya con el proyecto en la cabeza.
3. **Verla, no leer el código.** Skill `capturas`: página entera en escritorio y móvil de la home y de **cada página del camino al contacto** (servicio o sector, catálogo y ficha si los hay, contacto). Si no hay forma de verla, decirlo y no dar la parte de diseño por buena.
4. **Pasar las pruebas sobre las capturas** y escribir el resultado de cada una:
   - **5 segundos** (Crawford, Gabe; NN/g *testing-visual-design*): solo la primera pantalla: ¿qué hace, para quién y qué pulsarías?
   - **Ojos entornados** (Self-Made, Crawford), con una captura desenfocada de verdad (`magick in.png -blur 0x12 out.png`) y leída: ¿qué se ve 1.º, 2.º y 3.º, y coincide con lo que se pregunta el visitante (§ 1)? ¿Destacan titular y CTA?
   - **Prueba de la mano** (Crawford): leer solo el texto de la página. Si la oferta se sostiene y aun así no convence, falla el diseño; si no se sostiene, falla el texto.
   - **Logo del competidor** (Crawford): con su logo, ¿fotos, iconos y estilo encajarían igual?
   - **Móvil en una mano** (Crawford): leer sin zoom, pulsar el CTA con el pulgar, ¿el titular empuja lo importante fuera de la pantalla?
   - **Tres piezas de la confianza** (`confianza-awareness.md`): marcar cada prueba de la página como capacidad, integridad o benevolencia y decir cuál falta; por cada página de entrada, su nivel de awareness y si enseña lo que toca a ese nivel.
   - **Plantilla de flujo** (§ 8): poner cada sección de la home en su paso del 1 al 10 y marcar los pasos que faltan o están escondidos en otro sitio.
5. **Tabla de cobertura**, por página: una fila por cada tema del índice (evidencia B2B, confianza y awareness, y § 1-9) con **cumple / falla / falta / no aplica**, la sección o captura que lo prueba y, en «no aplica», por qué. Ningún tema sin fila. Es lo que demuestra que se tuvo en cuenta toda la skill, no los cinco consejos más llamativos.
6. **Profundizar en cada «falla» o «falta»:** la sección de Crawford de su fila y, si lo hay, un caso parecido de `casos-crawford.md`.
7. **Informe:**
   - Hallazgos en dos bloques, **«Mensaje»** y **«Diseño»** (nunca solo uno; si una capa está bien, una línea), ordenados por cuánto frenan la decisión. Cada uno: qué se ve (sección o captura) → qué duda o fricción crea → qué cambiar, con los tokens del proyecto → por qué (§ N, autor, caso).
   - **Cambia algo decidido:** marcar en su propio hallazgo qué decisión anterior cambia y por qué ahora compensa. No van en un apartado aparte ni pierden prioridad por eso.
   - **Cumple:** una línea por tema que está bien.
   - La tabla de cobertura, al final o en un artifact.
   - Solo el diseño que afecta a la decisión; el oficio visual que no frena a nadie (escala fina, rejilla, paleta) se apunta como pendiente para `diseno-web`.
   - Cifras de autores sin fuente, como anécdota. Lo de otros autores (Gabe, Self-Made, YC, NN/g) entra cuando completa o contradice a Crawford.
8. **Antes de entregar:** ¿todos los temas tienen fila en todas las páginas? ¿Alguna página del camino sin ver? ¿Alguna prueba del paso 4 sin resultado escrito? Si falta algo, se hace o se dice en el informe.

Para comparar dos versiones, la rúbrica de Crawford (`fuentes/crawford/guia.md` § 9, 0-10 por criterio), con los criterios fijados antes de mirar la segunda.
