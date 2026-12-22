#!/usr/bin/env bash
# Statusline: modelo · dir · git branch · medidor de límites Max (5h + semanal).
# El cap semanal (7d) es el peligroso en Max 5x → se colorea: >80% rojo, >60% amarillo.
input=$(cat)

j() { echo "$input" | jq -r "$1 // empty" 2>/dev/null; }

MODEL=$(j '.model.display_name')
DIR=$(j '.workspace.current_dir'); [ -z "$DIR" ] && DIR=$(j '.cwd')
BASE=$(basename "${DIR:-$PWD}")

# git branch (silencioso si no es repo)
BR=$(git -C "${DIR:-$PWD}" rev-parse --abbrev-ref HEAD 2>/dev/null)

# colores ANSI
R='\033[31m'; Y='\033[33m'; G='\033[32m'; DIM='\033[2m'; X='\033[0m'

meter() { # used%  resets_at-epoch  label
  local pct=$1 reset=$2 label=$3
  [ -z "$pct" ] || [ "$pct" = "null" ] && return
  local col=$G
  awk "BEGIN{exit !($pct>80)}" && col=$R || { awk "BEGIN{exit !($pct>60)}" && col=$Y; }
  local rt=""
  [ "$reset" -gt 0 ] 2>/dev/null && rt=" ${DIM}↻$(date -d "@$reset" '+%H:%M' 2>/dev/null || date -r "$reset" '+%H:%M' 2>/dev/null)${X}"
  printf "${col}%s %.0f%%${X}%b" "$label" "$pct" "$rt"
}

H5P=$(j '.rate_limits.five_hour.used_percentage');  H5R=$(j '.rate_limits.five_hour.resets_at')
WKP=$(j '.rate_limits.seven_day.used_percentage');  WKR=$(j '.rate_limits.seven_day.resets_at')

# ventana de contexto (llenado → compactación). null antes de la 1ª respuesta / tras /compact
ctxseg() {
  local pct=$1
  [ -z "$pct" ] || [ "$pct" = "null" ] && return
  local col=$G
  awk "BEGIN{exit !($pct>90)}" && col=$R || { awk "BEGIN{exit !($pct>70)}" && col=$Y; }
  printf "${col}ctx %.0f%%${X}" "$pct"
}
CTXP=$(j '.context_window.used_percentage')

OUT="${DIM}◆${X} ${MODEL:-?}  ${DIM}·${X} ${BASE}"
[ -n "$BR" ] && OUT="$OUT  ${DIM}·${X} ${BR}"
CTX=$(ctxseg "$CTXP"); [ -n "$CTX" ] && OUT="$OUT  ${DIM}·${X} $CTX"
M5=$(meter "$H5P" "${H5R:-0}" "5h"); [ -n "$M5" ] && OUT="$OUT  ${DIM}·${X} $M5"
MW=$(meter "$WKP" "${WKR:-0}" "7d"); [ -n "$MW" ] && OUT="$OUT  ${DIM}·${X} $MW"

printf "%b" "$OUT"
