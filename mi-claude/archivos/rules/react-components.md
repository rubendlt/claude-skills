---
paths:
  - "**/*.tsx"
  - "**/*.jsx"
  - "src/components/**"
  - "src/app/**"
  - "src/pages/**"
  - "components/**"
---

# Componentes React

Manda el estilo del proyecto. Si no lo hay:

- `useEffect`, para sincronizar con algo de fuera de React. Lo que se pueda calcular al renderizar no va en estado.
- `useMemo` y `useCallback`, con un motivo medible. Si el proyecto usa React Compiler, sobran casi todos.
- Tipos explícitos en las props, sin `any`.
- En Next.js, `next/image` para las imágenes.
- Nombres: `handleX` para manejadores, `isX`/`hasX`/`canX` para booleanos.
