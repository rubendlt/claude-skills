---
name: [Nombre del proyecto]
description: [Tagline de una línea]
colors:
  primary: "#000000"       # color principal / acento
  neutral-bg: "#ffffff"    # fondo base
  # Añadir colores reales — eliminar placeholders
typography:
  display:
    fontFamily: "[Display font], sans-serif"
    fontSize: "clamp(2rem, 6vw, 5rem)"
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: "-0.03em"
  body:
    fontFamily: "[Body font], system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0"
  label:
    fontFamily: "[Mono/Label font], monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "0.1em"
rounded:
  sm: "4px"
  md: "8px"
  lg: "16px"
  pill: "9999px"
spacing:
  section-py: "clamp(4rem, 10vh, 8rem)"
  container-max: "1200px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-bg}"
    rounded: "{rounded.md}"
    padding: "12px 32px"
  button-primary-hover:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-bg}"
    rounded: "{rounded.md}"
    padding: "12px 32px"
---

# Design System: [Nombre del proyecto]

<!-- Generado con $impeccable document — re-ejecutar cuando el sistema visual cambie -->
<!-- Si es un seed, añadir: <!-- SEED — re-run $impeccable document once there's code --> -->

## 1. Overview

**Creative North Star: "[Metáfora nombrada]"**

[2-3 párrafos: personalidad, densidad, filosofía estética. Qué rechaza explícitamente este sistema (de PRODUCT.md anti-references). Terminar con lista **Key Characteristics:**]

**Key Characteristics:**
- [Característica 1]
- [Característica 2]
- [Característica 3]

## 2. Colors

[Una frase sobre el carácter de la paleta.]

### Primary
- **[Nombre descriptivo]** (`#HEX`): [Dónde y por qué se usa. Específico, no genérico.]

### Neutral
- **[Nombre descriptivo]** (`#HEX`): [Rol: texto / fondo / borde / divisor.]

### Named Rules
**The [Nombre] Rule.** [Doctrina corta y directa sobre el uso del color.]

## 3. Typography

**Display Font:** [Familia] (con [fallback])
**Body Font:** [Familia] (con [fallback])
**Label/Mono Font:** [Familia, si es distinta]

**Character:** [1-2 frases sobre la personalidad del pairing tipográfico.]

### Hierarchy
- **Display** ([peso], [tamaño/clamp], [line-height]): [Propósito — dónde aparece.]
- **Body** ([peso], [tamaño], [line-height], max [X]ch): [Propósito.]
- **Label** ([peso], [tamaño], [letter-spacing], [mayúsculas si aplica]): [Propósito.]

### Named Rules
**The [Nombre] Rule.** [Doctrina sobre uso tipográfico.]

## 4. Elevation

[¿Este sistema usa sombras, capas tonales, o es plano? Si es plano, decirlo explícitamente y describir cómo se expresa la profundidad.]

### Named Rules
**The [Nombre] Rule.** [Doctrina sobre sombras/elevación.]

## 5. Components

### Buttons
- **Shape:** [radio con valor exacto en paréntesis]
- **Primary:** [asignación de color + padding]
- **Hover / Focus:** [transición, tratamiento]

### Inputs / Fields
- **Style:** [trazo, fondo, radio]
- **Focus:** [tratamiento]
- **Error / Disabled:** [si aplica]

### Navigation
- **Style, tipografía, estados default/hover/active.**

## 6. Do's and Don'ts

### Do:
- **Do** [prescripción específica con valores exactos].
- **Do** [...]

### Don't:
- **Don't** [prohibición específica — nombrar el anti-pattern exacto de PRODUCT.md].
- **Don't** [...]
