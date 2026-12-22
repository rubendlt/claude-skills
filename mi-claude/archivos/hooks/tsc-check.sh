#!/bin/bash
# PostToolUse hook — corre tsc --noEmit tras editar .ts/.tsx
# Claude ve los errores automáticamente sin que nadie se lo pida

FILE=$(jq -r '.tool_input.file_path // empty' 2>/dev/null)

# Solo archivos TypeScript
[[ "$FILE" =~ \.(ts|tsx)$ ]] || exit 0

# Busca el tsconfig.json más cercano subiendo el árbol
DIR=$(dirname "$FILE")
while [ "$DIR" != "/" ] && [ "$DIR" != "$HOME" ]; do
  [ -f "$DIR/tsconfig.json" ] && break
  DIR=$(dirname "$DIR")
done
[ -f "$DIR/tsconfig.json" ] || exit 0

# Corre tsc
ERRORS=$(cd "$DIR" && npx --yes tsc --noEmit 2>&1)
[ -z "$ERRORS" ] && exit 0

# Limita el volcado para no inflar el contexto
TOTAL=$(printf '%s\n' "$ERRORS" | rg -c 'error TS' || echo "?")
ERRORS="$(printf '%s\n' "$ERRORS" | head -30)
... ($TOTAL errores en total, mostrando las primeras 30 líneas)"

# Devuelve errores a Claude
jq -n --arg e "$ERRORS" '{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "[TSC] Errores TypeScript — corregir antes de continuar:\n\($e)"
  }
}'
