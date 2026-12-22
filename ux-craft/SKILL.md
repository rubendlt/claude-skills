---
name: ux-craft
description: >-
  Pasada de UI/UX para web y móvil: que la pantalla se entienda de un vistazo, buena técnica y nada de «AI slop» (trae
  escáner). USAR al construir, revisar, mejorar o pulir una pantalla, componente o flujo, con «mejora la UX», «hazlo
  más fácil de usar» o «pásale una revisión», cuando algo parezca de plantilla, o al construir tras investigar. No:
  decidir qué poner o cómo lo resuelven otros (investigar).
argument-hint: "[web|movil] [rutas, pantalla o encargo] [--solo-revisar]"
---

# UX Craft: que se entienda, bien hecho y sin relleno

Una pantalla está terminada cuando se entiende de un vistazo, no le falta técnica y no le sobra nada.

- **Claridad:** qué pregunta responde, qué es lo principal, qué va junto y qué sobra. Se juzga sobre la pantalla renderizada; leyendo el código parece correcta.
- **Técnica:** respuesta al tocar, estados, medidas de una escala, accesibilidad.
- **Slop:** no es un patrón suelto, es la ausencia de decisiones. Lo que delata es el conjunto: Inter, índigo, hero centrado, tres tarjetas, 01/02/03 y fade-in a la vez.

## Pasada de UX completa: qué leer

Los consejos se juntan por tema con `python3 ~/.claude/skills/global/tema.py <temas>`. Elige los que toca el encargo:

| Encargo | Temas |
|---|---|
| Un componente o una interacción | `micro`, `estados` o el suyo, y la skill de Emil que toque (`~/.claude/skills/global/emil.md`) |
| Una pantalla o un flujo | `claridad`, `slop`, `copy` y el del producto: `paneles`, `apps`, `conversion`, `tiendas`, o `layout` + `tipografia` + `color` |
| Además, si se tocan | `formularios`, `navegacion`, `movil`, `movimiento`, `imagenes`, `accesibilidad`… |

Una medida o una regla se cita desde `normas`; una duda con alternativas reales, desde `nng`; cuánto innovar, desde `maya`. `references/mitos.md` recoge «leyes» de UX falsas o matizadas: míralo antes de citar una.

## Cómo trabajar

**Al construir**, decide antes de programar:

- **Qué tiene que hacer:** la pregunta que responde la pantalla, su acción principal y la estructura en texto. Si no se sabe cuál es la tarea principal, se pregunta.
- **De dónde sale su aspecto:** de este negocio, no de «una web moderna». Sus materiales, su oficio, sus palabras, sus fotos y lo que su público reconoce como de fiar dan la tipografía, el color y la imagen; en un proyecto con marca, dentro de sus tokens.
- **Dónde está lo memorable:** en un solo sitio, y lo de alrededor, callado y bien ajustado.

Antes de escribir código, compara ese plan con el que saldría para otro negocio parecido. Lo que coincida es el valor por defecto, no una decisión: cámbialo o ten un motivo. Y al verlo renderizado, llévalo a un acabado de estudio, porque lo primero que sale suele quedarse en correcto: jerarquía clara, espacios exactos, imagen con intención y estados cuidados.

**Al revisar**, mira la pantalla con `capturas` (en web, también a 1920 px: a 1280 una página encajonada parece correcta) y pasa el escáner, que encuentra candidatos y no decide:

```sh
python3 ~/.claude/skills/ux-craft/scripts/scan.py <rutas…>
```

Con cada hallazgo se hace una de estas cosas:

| Veredicto | Cuándo |
|---|---|
| **Mantener** | Cumple una función o es marca usada con medida |
| **Racionar** | Es marca, pero repetida hasta ser ruido: se deja en un nivel de jerarquía |
| **Quitar** | Decoración sin función. Sin sustituto |
| **Sustituir** | Hace falta algo, pero es genérico: el token, la fuente o el texto de este producto |
| **Corregir** | Incumple una regla de claridad, técnica o accesibilidad. Se cita la regla |

Primero lo que bloquea a alguien, después lo que se ve en la primera pantalla y lo que se repite en muchas.

**El informe** es una tabla: qué falla · dónde (`archivo:línea`) · por qué, con su fuente · veredicto · cambio propuesto. Debajo, lo que se queda a propósito y lo que no se ha podido ver. Con `--solo-revisar`, o si solo se pidió revisar, acaba ahí.

**Se aplica directamente** lo local: estilos, textos, accesibilidad, un componente. **Se propone antes** lo que cambia la identidad o el comportamiento: rehacer una composición, quitar una sección, cambiar fuente o paleta, añadir una técnica nueva (⌘K, hápticos, interfaz optimista), o tocar precios, textos legales y nombres de planes.

## Donde se suele fallar

- **Cambiar un cliché por otro:** crema con serif, bento, grano o «lift con spring» también son plantilla. La salida está en la marca, el contenido y los usuarios.
- **Meter una técnica porque aparece aquí.** Un ⌘K o un skeleton por inercia empeoran el producto.
- **Borrar todo lo que marca el escáner.** Un `rounded-full` en un avatar o un `grid-cols-3` en un calendario están bien.
- **Romper algo al limpiar:** si se quita un skeleton o un toast, la carga y el aviso tienen que llegar por otro lado.
- **Valores sueltos.** Si falta un token se crea en su archivo. Los colores, fuentes y radios son los del proyecto.
- **Usar una API de memoria.** Las de Expo, React Native, iOS o el navegador cambian: mira la versión instalada.
