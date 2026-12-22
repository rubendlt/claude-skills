# Preparar un proyecto (`/capturas init`)

1. Detectar el stack por `package.json` y los archivos, y escribir `shots.config.json` en la raíz:

| Stack | `baseUrl` | `start` |
|---|---|---|
| Next.js | `http://localhost:3000` | `pnpm dev` (o el gestor del lockfile) |
| Vite | `http://localhost:5173` | `pnpm dev` |
| Astro | `http://localhost:4321` | `pnpm dev` |
| HTML estático | `http://localhost:4173` | `npx -y serve -l 4173 .` |
| Expo | `http://localhost:8081` | `npx expo start --web --port 8081` |
| Shopify (Liquid) | `http://127.0.0.1:9292` | sin `start`: `shopify theme dev` pide login, que lo arranque el usuario (`! shopify theme dev`) |

2. **Páginas clave**: de 6 a 10, las que más se preguntan y las que llevan al objetivo (home, listados, una ficha o detalle de cada tipo, contacto o conversión). Sacar las rutas y los slugs reales del código, no inventados. Las marcadas `"key": true` se capturan por defecto; el resto, bajo demanda.
3. **Viewports**: dos clave (móvil y escritorio). Si el `CLAUDE.md` del proyecto define una matriz, usar sus medidas y añadir el resto sin `key`.
4. Añadir `.shots/` al `.gitignore`. Las capturas no se suben al repo.
5. Añadir al `CLAUDE.md` del proyecto, en Pruebas: «Para ver la web, skill `capturas`: consultar `.shots/` antes de capturar; al cerrar una tarea visual, `shots.mjs`».
6. **Vite con rutas (React Router):** añadir a cada página `"entry": "src/modulos/clientes/Clientes.tsx"`, su componente, cargado con `lazy`. Sin `entry`, cualquier cambio deja viejas todas. En Next.js se deduce de la ruta.
7. Primera pasada: `shots.mjs` sin argumentos, todas las principales aunque la pregunta sea de una: son para todos los agentes. Después, comprobar en `.shots/index.md` que no hay fallos.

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

`hideSelectors`: elementos que ensucian la captura (chat flotante, distintivo de entorno). `browser`: `chromium` (por defecto) o `webkit`, que es Safari de iPhone; sin WebKit instalado se usa Chromium.
