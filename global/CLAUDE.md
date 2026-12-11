# Instrucciones globales

Este archivo vive en el repo de skills (`~/.claude/skills/global/CLAUDE.md`); `~/.claude/CLAUDE.md` es un enlace a él. El `CLAUDE.md` de cada proyecto manda sobre lo que pone aquí.

## Subagentes en las skills

Las skills de `~/.claude/skills` se hacen **sin subagentes** salvo que el usuario los pida. Donde una skill ofrezca subagentes (revisión sobre capturas, auditorías en paralelo, leer muchas páginas de `normas`), se hace inline, como dice la propia skill para este caso. El agente `web-fetch` para leer una página cuenta como herramienta, no como subagente. `best-of-n` está apagada (`skillOverrides` en `~/.claude/settings.json`): para variantes, `prototype`.

## Flujo de skills

Tabla completa en `~/.claude/skills/README.md`. Se carga la skill que pide el encargo, no todas.

1. **Feature nueva y no trivial** → `spec` antes del código.
2. **Valoración** (¿qué te parece?, ¿cuál es mejor?, ¿qué harías?) → `investigar`: referentes en captura y evidencia, separadas del criterio.
3. **Diseñar con libertad creativa** → `diseno-libre` (usa `investigar`, después `ux-craft`, y verifica contra lo decidido).
4. **Construir o revisar una pantalla** → `ux-craft` y, como mucho, **una** skill de tema: `conversion`, `diseno-web`, `premium`, `tiendas`, `apps-moviles` o `paneles`. Cuánto avanzar frente a lo conocido, `maya`; animación, `movimiento`; web que debe sentirse nativa en el móvil, `mobile-native`.
5. **Evidencia** cuando haga falta una medida, una regla o un dato: `normas` (Apple, Material y GOV.UK comparadas; `hig`, `m3` y `govuk` se leen a través de ella) y `nng`.
6. **Herramientas:** ver la web o la app, `capturas`; datos extremos, `break-ui`; variantes renderizadas, `prototype`; elegir librería, `pick-ui-library`.

**Si se contradicen, manda:** proyecto > `normas` / `nng` en su terreno > `ux-craft` (incluido `mitos.md`) > `action-hm:estandar-hm` > skills de tema (criterio de diseñadores, no evidencia).
