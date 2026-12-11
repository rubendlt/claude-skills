# claude-skills

Skills de Claude Code (user scope). Este repo es `~/.claude/skills`.

## Instalar en otra máquina

```sh
git clone git@github.com:rubendlt/claude-skills.git ~/.claude/skills
ln -s skills/global/CLAUDE.md ~/.claude/CLAUDE.md   # si ya hay uno, junta los dos antes
```

Y en `~/.claude/settings.json` (no está en el repo):

```json
"skillOverrides": { "best-of-n": "off" },
"hooks": { "UserPromptSubmit": [ { "hooks": [
  { "type": "command", "command": "python3 ~/.claude/skills/diseno-libre/scripts/hook.py", "timeout": 5 }
] } ] }
```

El hook recuerda usar `diseno-libre` cuando el mensaje da libertad creativa para diseñar. Para comprobar el formato de todas las skills: `claude plugin validate ~/.claude/skills`.

## Cómo están ordenadas

Por **para qué sirven**, no por de dónde salen. Claude Code solo lee skills en carpeta plana (`<nombre>/SKILL.md`), así que el orden está en esta tabla y en el «Flujo de skills» de `global/CLAUDE.md` (enlazado como `~/.claude/CLAUDE.md`), que también dice que las skills van sin subagentes salvo que se pidan.

| Capa | Skill | Para qué |
|---|---|---|
| **Proceso** | `spec` | Spec (PRD) antes de una feature no trivial |
| | `investigar` | Valorar con referentes y evidencia |
| | `diseno-libre` | Diseñar con libertad creativa: referentes → ideas → construir → verificar |
| | `ux-craft` | Pasada de construir o revisar: claridad, medidas, craft, anti-slop, escáner |
| | `prototype` | Variantes renderizadas de una pieza, sin subagentes |
| | `best-of-n` | Variantes de secciones grandes con subagentes y worktrees (solo cuentas con subagentes; apagada aquí en `settings.json`) |
| **Criterio por tema** | `conversion` | Que el visitante contacte: mensaje y diseño (hero, CTA, prueba social, jerarquía, imagen, confianza visual), formulario, revisar sobre capturas, medir |
| | `diseno-web` | Layout, tipografía, color, espaciado, imágenes, estilo, proceso |
| | `premium` | Que parezca caro y cuidado; no plantilla ni IA |
| | `tiendas` | Ficha de producto, listados, filtros, precios, carrito, catálogo B2B (con datos de Baymard y NN/g) |
| | `apps-moviles` | Apps de consumo: onboarding, retención, gamificación, paywalls, navegación |
| | `paneles` | SaaS, /admin, tablas de datos, dashboards, esperas largas (NN/g + criterio) |
| | `maya` | Cuánto avanzar una tarea frente a lo que el usuario ya conoce |
| | `movimiento` | Animación, transiciones, gestos (web y Expo) |
| | `mobile-native` | Web que se sienta nativa en el móvil |
| **Evidencia** | `normas` | Consulta Apple, Material y GOV.UK a la vez y decide con criterios escritos (ninguna manda por defecto) |
| | `hig`, `m3`, `govuk` | Copias locales que lee `normas`; no se activan solas (`disable-model-invocation`), se pueden llamar a mano |
| | `nng` | Índice y fichas de Nielsen Norman Group |
| **Herramientas** | `capturas` | Capturas en `.shots/` con caché; antes y después reales y estados con `variantes.mjs` |
| | `break-ui` | Probar una UI con datos extremos |
| | `pick-ui-library` | Elegir librería de frontend |

**Pasada de UX:** `ux-craft` hace de centro. Carga entera la skill de tema del producto y lee solo las secciones de las demás que marca su tabla «Pasada de UX completa», más `fuentes/equipos/guia.md` (regla también en `~/.claude/CLAUDE.md`).

## Fuentes (`fuentes/`, no son skills)

Guías originales de cada autor, de las que salen las skills de tema. Sirven para comprobar de dónde viene un consejo; no se cargan solas.

| Carpeta | Autor | Alimenta a |
|---|---|---|
| `crawford/` | Sam Crawford (@bycrawford) | conversion, premium, diseno-web, tiendas |
| `kolejain/` | Kole Jain | diseno-web, premium, apps-moviles |
| `timgabe/` | Tim Gabe | conversion, apps-moviles, diseno-web, premium |
| `uxpeak/` | UX Peak | tiendas, conversion, apps-moviles |
| `selfmade/` | Self-Made Web Designer | diseno-web (layouts, estilos, proceso), conversion |
| `emil/`, `apple/` | Emil Kowalski / Apple | premium, apps-moviles, movimiento |
| `equipos/` | Equipos de Linear, Notion, Stripe, Apple, Vercel y Google (vídeos con sus diseñadores); desde el 05/12/2026 también Lenny's Podcast (Dill, Saarinen, Baxley, Zhuo, Vohra, Hische, Rauch), 10 charlas de Config 2026 y el ensayo de Rauno Freiberg | paneles, ux-craft, premium, conversion, diseno-web, movimiento, apps-moviles, diseno-libre, maya, break-ui |
| `ycreview/` | «Design Review» de Y Combinator: responsables de diseño de Stripe, Linear, Cursor, Framer, Figma y Shopify revisando webs reales | conversion, diseno-web, premium, ux-craft (slop, copy), movimiento, apps-moviles, diseno-libre |
| `growthdesign/` | RevenueCat (State of Subscription Apps 2026) y 6 casos de growth.design | apps-moviles (paywalls, prueba, permisos, onboarding, cobros fallidos) |
| `mobbin/` | Mobbin (@mobbindesign): datos de su biblioteca y tests de empresas | apps-moviles (onboarding, paywalls, baja, rachas), paneles (dashboards), conversion (cómo probar) |
| `sajid/` | Sajid (@whosajid, iamsajid.com): UI de producto con el CSS que la resuelve | diseno-web (color, profundidad, tipo, espaciado, tarjetas), premium (uniforme de la IA, profundidad), paneles (dashboards, estados), conversion (duda junto al botón), movimiento (recetas CSS) |

Movidas a su skill: casos de Crawford → `conversion/references/casos-crawford.md`; layouts, estilos y proceso de Self-Made → `diseno-web/references/`.

**Consejo nuevo de un autor:** se añade en su guía de `fuentes/` y, resumido con su autor entre paréntesis, en la skill del tema. Un autor nuevo no crea una skill: se reparte por temas.

## Origen y licencias

| Contenido | Origen |
|---|---|
| ux-craft, diseno-libre, investigar, capturas, nng, m3, maya, normas, paneles, conversion, diseno-web, premium, tiendas, apps-moviles, spec, best-of-n; resúmenes de `fuentes/` (crawford, kolejain, timgabe, uxpeak, selfmade, mobbin, sajid, equipos, ycreview, growthdesign) | Propias |
| movimiento, break-ui, mobile-native, pick-ui-library, prototype, `fuentes/emil`, `fuentes/apple` | Emil Kowalski (sin licencia: no publicar) |
| hig | vabole/apple-skills (texto de las HIG de Apple: no publicar) |
| govuk | alphagov/govuk-design-system (MIT). Refrescar: `govuk/scripts/update.sh` |

Fuera del repo: `synced/` (sincronización de claude.ai). Desactivadas o ajustadas en `~/.claude/settings.json` → `skillOverrides`.
