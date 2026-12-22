#!/usr/bin/env bash
# Renderiza cualquier proyecto Godot en un display virtual y guarda un PNG legible
# por Claude. No usa el monitor del user (Wayland): Xvfb + Vulkan software (llvmpipe).
# Copia el proyecto a /tmp para no chocar con el editor de Godot abierto.
#
# Uso:  godot-preview.sh <ruta_proyecto> [escena_res] [segundos_espera]
#   ruta_proyecto  : carpeta con project.godot
#   escena_res     : escena a cargar (default: la main_scene del proyecto)
#   segundos_espera: tiempo antes de capturar (default 3.5)
# Salida: /tmp/shot.png
#
# Requiere: ~/tools/Godot/Godot_v4.6.3-stable_linux.x86_64, xvfb-run, lavapipe ICD.
# Detalle: la versión del binario puede cambiar; ajustar GODOT si hace falta.

set -euo pipefail

SRC="$(cd "$1" && pwd)"
SCENE="${2:-}"
WAIT="${3:-3.5}"
RUN=/tmp/godot-preview-run
GODOT="$(ls "$HOME"/Godot/Godot_*_linux.x86_64 2>/dev/null | head -1)"
ICD=/usr/share/vulkan/icd.d/lvp_icd.json

[ -n "$GODOT" ] || { echo "No encuentro binario Godot en ~/tools/Godot/"; exit 1; }
[ -f "$SRC/project.godot" ] || { echo "No hay project.godot en $SRC"; exit 1; }

# Escena por defecto: la main_scene declarada en project.godot
if [ -z "$SCENE" ]; then
	SCENE="$(grep -oP 'run/main_scene="\K[^"]+' "$SRC/project.godot" || true)"
	[ -n "$SCENE" ] || { echo "No hay main_scene; pásala como 2º argumento"; exit 1; }
fi

rm -rf "$RUN"; cp -r "$SRC" "$RUN"; rm -rf "$RUN/.godot"

cat > "$RUN/capture.gd" <<EOF
extends Node
func _ready() -> void:
	var packed := load("$SCENE") as PackedScene
	add_child(packed.instantiate())
	await get_tree().create_timer($WAIT).timeout
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png("/tmp/shot.png")
	get_tree().quit()
EOF
cat > "$RUN/capture.tscn" <<EOF
[gd_scene load_steps=2 format=3 uid="uid://bcapture0001"]
[ext_resource type="Script" path="res://capture.gd" id="1"]
[node name="Capture" type="Node"]
script = ExtResource("1")
EOF

rm -f /tmp/shot.png
timeout 120 "$GODOT" --headless --path "$RUN" --import >/dev/null 2>&1 || true
timeout 120 xvfb-run -a -s "-screen 0 1280x720x24" \
  env VK_ICD_FILENAMES="$ICD" \
  "$GODOT" --path "$RUN" res://capture.tscn >/tmp/godot-preview.log 2>&1

[ -f /tmp/shot.png ] && echo "OK -> /tmp/shot.png" || { echo "FALLO"; tail -20 /tmp/godot-preview.log; exit 1; }
