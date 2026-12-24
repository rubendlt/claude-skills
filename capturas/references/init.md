# Preparar un proyecto (`/capturas init`)

1. Detecta el stack y escribe `shots.config.json` en la raíz:

| Stack | `baseUrl` | `start` |
|---|---|---|
| Next.js | `http://localhost:3000` | `pnpm dev` (o el gestor del lockfile) |
| Vite | `http://localhost:5173` | `pnpm dev` |
| Astro | `http://localhost:4321` | `pnpm dev` |
| HTML estático | `http://localhost:4173` | `npx -y serve -l 4173 .` |
| Expo | `http://localhost:8081` | `npx expo start --web --port 8081` |
| Shopify (Liquid) | `http://127.0.0.1:9292` | sin `start`: `shopify theme dev` pide login, que lo arranque el usuario (`! shopify theme dev`) |

2. **Páginas clave**: 6-10, las que más se preguntan y las que llevan al objetivo (home, listados, un detalle de cada tipo, contacto o conversión), con rutas y slugs reales del código. Las de `"key": true` se capturan por defecto; el resto, bajo demanda.
3. **Viewports**: dos `key` (móvil y escritorio). Si el `CLAUDE.md` del proyecto define una matriz, usa todas sus medidas; `key`, solo esos dos.
4. Añade `.shots/` al `.gitignore`.
5. Añade al `CLAUDE.md` del proyecto, en Pruebas: «Para ver la web, skill `capturas`: consultar `.shots/` antes de capturar; al cerrar una tarea visual, `shots.mjs`».
6. **Vite con rutas (React Router):** en cada página, `"entry": "src/modulos/clientes/Clientes.tsx"`: su componente, cargado con `lazy`. Sin `entry`, cualquier cambio las deja viejas todas. En Next.js se deduce de la ruta.
7. Primera pasada: `shots.mjs` sin argumentos: todas las principales, aunque se pregunte por una, porque son para todos los agentes. Comprueba en `.shots/index.md` que no hay fallos.

Ejemplo:

```json
{
  "baseUrl": "http://localhost:3000",
  "start": "pnpm dev",
  "pages": [
    { "name": "home", "path": "/", "key": true },
    { "name": "contacto", "path": "/contacto", "key": true },
    { "name": "legal", "path": "/aviso-legal" }
  ],
  "viewports": {
    "movil": { "width": 375, "height": 812, "mobile": true, "browser": "webkit", "key": true },
    "desk": { "width": 1366, "height": 768, "key": true },
    "tablet": { "width": 820, "height": 1180, "mobile": true }
  },
  "hideSelectors": []
}
```

`hideSelectors`: lo que ensucia la captura (chat flotante, distintivo de entorno). `browser`: `chromium` (por defecto) o `webkit`, que es Safari de iPhone; sin WebKit instalado se usa Chromium.
