# Revisar la conversión de una web

El resultado es una lista corta de lo que frena la decisión, ordenada por cuánto frena, con la prueba de cada cosa.

## Método

1. **El proyecto y la estrategia primero**, para leer los consejos con el caso en la cabeza. Si un consejo choca con algo decidido antes, se dice; no se calla.
2. **Mirar las páginas, no el código:** home y cada página del camino al contacto (servicio, catálogo y ficha si los hay, contacto), en escritorio y móvil, con `capturas`. Lo que no se haya podido ver se dice.
3. **Pasar estas pruebas sobre las capturas:**
   - **5 segundos**, solo la primera pantalla: ¿qué hace, para quién y qué pulsarías? (Crawford; NN/g *testing-visual-design*)
   - **Ojos entornados**, con la captura desenfocada (`magick in.png -blur 0x12 out.png`): ¿qué se ve 1.º, 2.º y 3.º, y es lo que se pregunta el visitante?
   - **La mano** (Crawford): leer solo el texto. Si la oferta se sostiene y aun así no convence, falla el diseño; si no se sostiene, falla el texto.
   - **Logo del competidor** (Crawford): con su logo, ¿encajaría todo igual?
   - **Móvil en una mano** (Crawford): leer sin zoom y pulsar el CTA con el pulgar.
   - **Tres piezas de la confianza** (`confianza-awareness.md`): qué pruebas hay de capacidad, integridad y benevolencia, y cuál falta.
   - **Plantilla de flujo** (`8-paginas.md`): qué pasos del 1 al 10 faltan o están escondidos.
4. **Tabla de cobertura:** repasar los temas del índice (evidencia B2B, confianza y § 1-9) en cada página: cumple, falla, falta o no aplica. Evita quedarse con los cinco consejos más llamativos.
5. **Profundizar en lo que falla:** la sección de Crawford de su fila y, si lo hay, un caso parecido de `casos-crawford.md`.

## Informe

- Dos bloques, **Mensaje** y **Diseño**, porque arreglar solo uno suele dejar el problema. Si uno está bien, una línea.
- Cada hallazgo: qué se ve → qué duda o fricción crea → qué cambiar, con los tokens del proyecto → por qué (§ N, autor o caso). Si cambia una decisión anterior, se dice ahí mismo.
- Lo que cumple, en una línea por tema. La tabla del paso 4, al final o en un artifact.
- El oficio visual que no frena a nadie se apunta como pendiente para `diseno-web`.

Para comparar dos versiones, la rúbrica de Crawford (`fuentes/crawford/guia.md` § 9), con los criterios fijados antes de mirar la segunda.
