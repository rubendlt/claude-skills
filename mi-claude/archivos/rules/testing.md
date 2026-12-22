---
paths:
  - "e2e/**"
  - "**/*.test.ts"
  - "**/*.test.tsx"
  - "**/*.spec.ts"
  - "**/*.spec.tsx"
  - "playwright.config.*"
---

# Tests

- **Un bug se arregla con un test que lo reproduzca primero.** Si no cabe automatizarlo, se escriben los pasos.
- **Se prueba lo que ve el usuario** en un navegador real, con Playwright. Sin tests unitarios de renderizado ni mocks de animaciones: pasan en JSDOM y fallan en Chromium. Los unitarios, para lógica de negocio.
- **Localizar** por rol o etiqueta; `getByTestId`, si no hay otra forma.
- **Esperar una condición,** no un tiempo fijo: `waitForTimeout` hace los tests lentos e inestables.
- **Mocks** solo en la frontera del sistema, como una API externa.
- **Capturas de referencia:** se regeneran si el cambio visual es intencionado. Si fallan sin haber tocado nada visual, hay un bug.
