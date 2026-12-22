#!/usr/bin/env bash
# optimize-assets.sh — auditar y comprimir assets antes de deploy
# TEMPLATE — adaptar: PUBLIC_DIR al proyecto (Next.js: public/, Vite: public/, etc.)
set -e

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PUBLIC_DIR="$ROOT/public"   # cambiar si el proyecto usa otro directorio

VIDEO_MAX_BYTES=3145728   # 3MB
IMAGE_MAX_BYTES=204800    # 200KB

echo "── 3D Models (GLB/GLTF) ──────────────────────────"
find "$PUBLIC_DIR" -name "*.glb" -o -name "*.gltf" 2>/dev/null | while read f; do
  size=$(du -sh "$f" | cut -f1)
  echo "  $size  $(basename $f)"
  # Requiere @gltf-transform/cli instalado
  if command -v gltf-transform &>/dev/null; then
    npx gltf-transform optimize "$f" "$f" --compress draco --texture-compress webp 2>/dev/null \
      && echo "    → optimized" || echo "    → ya optimizado"
  fi
done

echo ""
echo "── Vídeos (warn >3MB) ────────────────────────────"
find "$PUBLIC_DIR" -name "*.webm" -o -name "*.mp4" 2>/dev/null | while read f; do
  bytes=$(stat -c%s "$f" 2>/dev/null || stat -f%z "$f")
  size=$(du -sh "$f" | cut -f1)
  name=$(basename "$f")
  [ "$bytes" -gt "$VIDEO_MAX_BYTES" ] \
    && echo "  ⚠  $size  $name  (>3MB — reducir bitrate)" \
    || echo "  ✓  $size  $name"
done

echo ""
echo "── Imágenes (warn >200KB) ────────────────────────"
find "$PUBLIC_DIR" -name "*.webp" -o -name "*.avif" -o -name "*.jpg" -o -name "*.png" 2>/dev/null | while read f; do
  bytes=$(stat -c%s "$f" 2>/dev/null || stat -f%z "$f")
  size=$(du -sh "$f" | cut -f1)
  name=$(basename "$f")
  [ "$bytes" -gt "$IMAGE_MAX_BYTES" ] \
    && echo "  ⚠  $size  $name  (>200KB — convertir a avif/webp)" \
    || echo "  ✓  $size  $name"
done

echo ""
echo "Done."
