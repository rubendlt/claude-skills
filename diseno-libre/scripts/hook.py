#!/usr/bin/env python3
"""Hook UserPromptSubmit: si el mensaje da libertad creativa para diseñar, recuerda usar la skill diseno-libre."""
import json
import re
import sys

try:
    prompt = json.load(sys.stdin).get("prompt", "")
except Exception:  # noqa: BLE001
    sys.exit(0)

p = prompt.lower()
if p.lstrip().startswith("/diseno-libre"):
    sys.exit(0)  # ya la invoca el usuario

LIBERTAD = re.compile(
    r"libertad creativa|carta blanca|sorpr[eé]ndeme|a tu (criterio|gusto|rollo)|"
    r"como t[uú] (veas|quieras|prefieras|lo ver[ií]as)|lo que t[uú] veas|"
    r"prop[oó]n(me)? (un|el|una|otro|otra)? ?(dise[ñn]o|layout|pantalla|interfaz|ui|ux|landing|web|home)|"
    r"(dis[eé][ñn]a(lo|la|me)?|red[ie]s[eé][ñn]a(lo|la)?) (t[uú]|como|a tu)|"
    r"creative freedom|surprise me|up to you|your call"
)
DISENO = re.compile(
    r"dise[ñn]|ui\b|ux\b|pantalla|interfaz|landing|web\b|p[aá]gina|app\b|home\b|layout|onboarding|"
    r"dashboard|panel|componente|mockup|maqueta|screen|flujo"
)

if LIBERTAD.search(p) and DISENO.search(p):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": (
                "El usuario da libertad creativa para diseñar UI/UX. Si el encargo es diseñar o rediseñar "
                "una pantalla, flujo, app o web, invoca la skill diseno-libre antes de proponer ni escribir "
                "código: primero referentes reales mirados en captura, luego direcciones, luego construir. "
                "Si el mensaje no va de diseñar UI, ignora este aviso."
            ),
        }
    }))
