# color

Decide paleta, contraste, temas y dónde va el acento. La marca del proyecto manda; si falla el contraste, se oscurece.

- **Reserva un acento para la acción**: el botón principal es lo más contrastado; si todo lleva color, nada destaca. [crawford:6, diseno-web:4]
- **Mide el contraste**: 4,5:1 en texto y 3:1 en elementos de interfaz. Los grises por defecto suelen fallar en texto pequeño. [sajid:choques-y-matices, apple:39, ux-craft/claridad:5]
- **Da algo más que color a cada estado** (forma, icono o texto). [apple:39]
- **Usa neutros para casi todo, un color de marca y semánticos**. En producto, ~90 % neutro y ~2 % acento (Sajid da 5-10 %); 60-30-10 es para landing. [sajid:1, kolejain:1]
- **Evita negro y blanco puros en texto**, y el gris claro en lo que hay que leer. [diseno-web:4, kolejain:1, ux-craft/claridad:5]
- **Sin marca, pregunta antes de elegir color**; el índigo o violeta por defecto y los degradados decorativos delatan plantilla. [ux-craft/slop:1]
- **Define tokens por función y genera tonos en OKLCH** tocando la luminosidad. [sajid:1, apple:45]
- **En oscuro no inviertas**: lo que está delante es más claro, se desatura el acento y el texto no va en blanco puro. [apple:45, kolejain:1]
- **Revisa también el modo claro**, que es el de la mayoría: un color que va en oscuro puede fallar. [sajid:1]
- **Saca el acento del producto o sus fotos**; si la foto manda, marco desaturado. [sajid:1, uxpeak:7]
- **En un rediseño, pon el color al final**, cuando las piezas encajan en gris, y pruébalo con la tipografía y los logos encima. [equipos:5]
- **Para meter marca en el fondo, tiñe el neutro un 2-5 %**; fondos saturados o degradados chillones, no. [kolejain:1, diseno-web:4]
- **Pinta lo destructivo de rojo**, aunque la marca sea de otro color. [kolejain:1, diseno-web:4]
- **Decide antes qué debe sentir el usuario** y elige el color desde ahí. [diseno-web:4]

**Abre además:** montar tokens claro y oscuro → [sajid:1]; rampas, estados y gráficos → [kolejain:1]; modo oscuro nativo, hojas y menús → [apple:45]; detectar paleta de plantilla en el código → [ux-craft/slop:1]; temas desde pocas variables → [equipos:5].
