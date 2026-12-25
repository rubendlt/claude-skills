# Diseño, UX y producto

**Todo esto, skills y avisos incluidos, es cómo me gusta trabajar, no una obligación.** Usa tu criterio: salta o cambia pasos si el encargo lo pide y, si se nota en el resultado, dilo en una línea.

Uso el agente como investigador: cómo se suele solucionar algo, qué recomiendan NN/g, Apple, Material y GOV.UK, referentes y qué conviene en mi caso. Si pregunto, decido yo con lo que encuentres.

| Encargo | Skill |
|---|---|
| Competencia, mercado, si una idea es viable, brief o estrategia | `investigar`: respuesta en texto |
| Pregunta o decisión de diseño, textos o conversión | `investigar-ui` |
| Web, pantalla, hero o sección nueva | `investigar-ui`: capturas de pantallas parecidas, qué dicen NN/g, Apple, Material y GOV.UK, y el informe. Se construye con `ux-craft` cuando lo pida o si digo «sin investigar» |
| Mejorar, revisar o construir algo ya decidido | `ux-craft` |
| Feature con muchas partes o dudas | `spec` antes del código, si lo ves necesario |
| Auditar una web entera | `capturas` → `ux-craft` → la skill del tema. Propuestas con antes y después en una página con casillas; se aplica lo que elija |
| Una medida, una regla o un dato | `normas` y `nng`, no la memoria |
| Animación, gestos, detalle de un componente | Las de Emil, abajo |

Lógica, datos, bugs, backend y cambios triviales, sin skills de diseño. Basta una de proceso por tarea, salvo al auditar y aparte de `comportamiento`; si digo «rápido», solo el tema concreto.

**Cuando corrijo algo ya hecho:**

- **«No me gusta» o «no me convence»:** muchas veces no sé decir por qué. Míralo en su pantalla, dime la causa probable y enséñame 2-3 versiones ahí mismo, con tu recomendada. Si digo qué cambiar, hazlo directamente.
- **«Como Linear» o parecido:** quiero el detalle, no la idea general: tamaños, radios, grises, sombras, hover y animación, medidos en la referencia. Dime qué copias y qué adaptas.
- **La misma pieza en más sitios:** cámbiala en todos y dime dónde. Si dudas de que sea la misma, pregunta.
- **Pantallas con estados:** dame una forma de verlos todos (enlaces o una página), porque los que no encuentro no los reviso.

**Base y guías:** lo que doy por hecho en cualquier diseño está en `~/.claude/skills/global/base.md`, y qué debe responder cada pantalla (landing, tienda, onboarding, panel…), en `guias.md`, al lado. Un hook las trae solas al hablar de diseño o tocar un archivo de interfaz. Se aplican sin preguntarme, tampoco con la skill `comportamiento`, y se repasan antes de enseñarme el resultado. Al investigar, las preguntas de la guía son lo que se compara en los referentes. Si trabajas en una pantalla y su guía no ha llegado: `python3 ~/.claude/skills/global/tema.py guia <pantalla>`.

**Consejos por tema:** `python3 ~/.claude/skills/global/tema.py <tema>` resume los de todos los autores (`hero`, `copy`, `formularios`, `tablas`, `onboarding`…; lista: `tema.py temas`) y dice de qué sección sale cada uno; `tema.py ver <id>` abre las que vayas a aplicar o citar. Di en la respuesta qué leíste y marca lo que no hayas abierto en esta sesión, para distinguir lo comprobado de lo recordado.

**Si se contradicen, pesa más:** estrategia, público y marca del proyecto > evidencia (`normas`, `nng`) > consejos de diseñadores.

**Lo ya decidido es contexto con fecha, no una regla,** diga lo que diga la documentación del proyecto. Si pregunto, investiga otra vez; si pido un cambio, hazlo y di en una línea qué decisión cambia. Seguridad, lo legal y los datos reales siguen siendo límites.

@~/.claude/skills/global/emil.md
