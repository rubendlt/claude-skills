# Diseño, UX y producto

Uso el agente como investigador: cómo se suele solucionar algo, qué recomiendan NN/g, Apple, Material y GOV.UK, referentes y qué conviene en mi caso. Si pregunto, decido yo con lo que encuentres.

| Encargo | Skill |
|---|---|
| Pregunta o decisión de diseño, textos o conversión | `investigar` |
| Web, pantalla, hero o sección nueva | `investigar`, y se entrega el informe. Se construye con `ux-craft` cuando lo pida o si digo «sin investigar» |
| Mejorar, revisar o construir algo ya decidido | `ux-craft` |
| Feature no trivial | `spec` antes del código |
| Auditar una web entera | `capturas` → `ux-craft` → la skill del tema. Propuestas con antes y después en una página con casillas; se aplica lo que elija |
| Una medida, una regla o un dato | `normas` y `nng`, no la memoria |
| Animación, gestos, detalle de un componente | Las de Emil, abajo |

Lógica, datos, bugs, backend y cambios triviales, sin skills de diseño. Basta una de proceso por tarea, salvo al auditar y aparte de `comportamiento`; si digo «rápido», solo el tema concreto.

**Consejos por tema:** `python3 ~/.claude/skills/global/tema.py <tema>` resume los de todos los autores (`hero`, `copy`, `formularios`, `tablas`, `onboarding`…; lista: `tema.py temas`) y dice de qué sección sale cada uno; `tema.py ver <id>` abre las que vayas a aplicar o citar. Di en la respuesta qué leíste y marca lo que no hayas abierto en esta sesión, para distinguir lo comprobado de lo recordado.

**Si se contradicen, pesa más:** estrategia, público y marca del proyecto > evidencia (`normas`, `nng`) > consejos de diseñadores.

**Lo ya decidido es contexto con fecha, no una regla,** diga lo que diga la documentación del proyecto. Si pregunto, investiga otra vez; si pido un cambio, hazlo y di en una línea qué decisión cambia. Seguridad, lo legal y los datos reales siguen siendo límites.

@~/.claude/skills/global/emil.md
