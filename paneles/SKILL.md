---
name: paneles
description: >-
  Paneles y herramientas de trabajo en web (SaaS, /admin, back-office, CMS): tablas de datos, filtros, acciones por
  fila, dashboards y gráficos, formularios densos, guardar y deshacer, esperas largas y navegación compleja. USAR al
  diseñar o revisar un panel, una tabla, un dashboard o cualquier pantalla de trabajo con datos. No: apps de consumo
  (apps-moviles), webs de captación (conversion).
argument-hint: "[panel, tabla, dashboard o pantalla]"
---

# Paneles: pantallas de trabajo con datos

Los consejos están repartidos por temas. Lee solo los que toca el encargo:

```sh
python3 ~/.claude/skills/global/tema.py tablas       # o: dashboards, formularios, estados, navegacion…
```

`paneles` los junta todos: para un panel entero. Otras skills citan «`paneles` § N»: es `references/criterio.md`.

**Lo primero que cambia el diseño es quién lo usa y cuánto.** Quien pasa 8 horas al día en el panel agradece densidad, atajos y personalización; quien entra una vez al mes necesita pocas opciones, etiquetas claras y que nada se rompa. Si no se sabe, es la pregunta que hay que hacer.

- **Fuentes, por peso:** NN/g (medido) > Primer, Carbon y Atlassian (productos de trabajo muy usados) > diseñadores. El proyecto va por encima.
- **Una tabla sirve para encontrar, comparar, editar y actuar.** Di qué parte del diseño resuelve cada una.
- **Los datos de ejemplo engañan.** Nombres largos, columnas vacías y miles de filas cambian el diseño: pruébalo con `break-ui`.
