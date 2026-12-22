---
paths:
  - "**/firebase/**"
  - "**/supabase/**"
  - "**/lib/firebase*"
  - "**/lib/supabase*"
  - "**/services/**"
  - "**/utils/supabase/**"
  - "functions/**"
  - "firestore.rules"
  - "storage.rules"
  - "supabase/migrations/**"
---

# Firebase y Supabase

No hay servidor propio delante, así que las reglas de la base de datos son la única protección: lo que valide solo el frontend se lo salta cualquiera con la consola del navegador.

- **Supabase:** RLS activado en cada tabla nueva, con políticas por `auth.uid()`. `SUPABASE_SERVICE_ROLE_KEY` se salta RLS, así que solo vive en servidor.
- **Firestore y Storage:** cada regla comprueba quién es y si el dato es suyo; `request.auth != null` a solas deja a cualquier usuario leer lo de los demás. En Storage, también tipo y tamaño del archivo.
- **Admin SDK y claves privadas:** Server Actions, rutas API o funciones. La configuración web de Firebase y la clave anónima de Supabase son públicas.
- **Validar en servidor** antes de escribir, y sin datos de usuarios ni claves en los logs.
- **Coste:** Firestore cobra por documento leído. Limita las consultas y cierra cada `onSnapshot` al desmontar. En Supabase, pide las columnas que uses.
- **Consultas independientes,** en paralelo.
