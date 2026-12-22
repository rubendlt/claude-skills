---
name: spec
description: "Spec (PRD) de una feature antes de implementarla: problema, usuarios, comportamiento, fuera de alcance, datos, impacto y criterios de terminado, escrito donde el proyecto guarda sus specs. USAR cuando el usuario pida un spec o PRD, o antes de una feature nueva que toque varias partes del proyecto o tenga dudas de comportamiento. NO para bugs con causa clara, ajustes pequeños ni features ya especificadas en los documentos del proyecto."
argument-hint: <nombre o descripción de la feature>
---

# Spec antes de implementar

**Feature:** $ARGUMENTS

El spec existe para decidir antes de escribir código: qué se hace, qué no y cómo se sabe que está terminado. No se implementa nada en esta skill.

## 1. Leer el proyecto

- `CLAUDE.md` / `AGENTS.md`, los documentos de producto y técnicos que toquen la feature, el código afectado y las memorias del proyecto.
- **Dónde y cómo guarda el proyecto sus specs** (p. ej. `docs/`, `specs/`, una ficha por pantalla) y su plantilla, si la tiene.
- Las decisiones anteriores (fases, límites, reglas) son contexto con fecha: si la feature pedida choca con alguna, manda lo que se pide ahora, y el spec dice qué decisión cambia.
- Si la feature ya está especificada en un documento del proyecto, dilo y propón completar ese documento en vez de crear otro.

## 2. Preguntar solo lo que cambia el spec

Si no sabes quién la usa, cuál es el caso principal o qué queda fuera, pregunta antes de escribir (pocas preguntas y concretas). Lo demás, dedúcelo del proyecto y dilo en el spec.

## 3. Escribir

**Dónde:** donde el proyecto guarda sus specs, con su formato. Sin convención, `spec.md` en la raíz.

**Estructura** (si el proyecto tiene la suya, manda la suya):

```markdown
# Spec: <nombre de la feature>

## Problema
Qué problema resuelve y por qué ahora. Una o dos frases.

## Usuarios afectados
Quién la usa y en qué contexto.

## Comportamiento esperado
Desde la perspectiva del usuario:
- [ ] Caso principal
- [ ] Casos secundarios relevantes
- [ ] Qué pasa si falla (error, sin conexión, sin permisos, vacío)

## Fuera de alcance
Qué NO incluye esta versión.

## Datos
Si aplica: datos nuevos o que cambian (modelo, base de datos, reglas de acceso, migraciones).

## Impacto en el código
Archivos, módulos o pantallas afectados y qué se puede romper.

## Criterios de terminado
Comprobables:
- [ ] <criterio de comportamiento>
- [ ] Las comprobaciones del proyecto pasan (las de su `CLAUDE.md` o `package.json`: lint, typecheck, tests…)
- [ ] Documentación del proyecto al día, si la feature cambia algo que cuenta

## Preguntas abiertas
Lo que falta decidir, y quién lo decide.
```

## 4. Cerrar

Resumen de tres líneas con lo más importante, la ruta del spec y las preguntas abiertas. **Espera a que el usuario lo apruebe** (o resuelva las preguntas) antes de implementar.
