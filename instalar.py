#!/usr/bin/env python3
"""Deja las skills listas para usar. Se puede repetir: no duplica nada y guarda copia de lo que cambia.

  python3 ~/.claude/skills/instalar.py               instala lo que falte
  python3 ~/.claude/skills/instalar.py --actualizar  además vuelve a descargar las guías de Apple y Google
  python3 ~/.claude/skills/instalar.py --sin-ajustes no toca CLAUDE.md ni settings.json

Qué hace: descarga las skills de Emil Kowalski, las guías de Apple y Material y el navegador de las capturas;
añade una línea a ~/.claude/CLAUDE.md y cinco hooks a ~/.claude/settings.json.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time

AQUI = pathlib.Path(__file__).resolve().parent
CLAUDE = pathlib.Path.home() / '.claude'
LINEA = '@~/.claude/skills/global/CLAUDE.md'
HOOKS = {'UserPromptSubmit': ('aviso', 5, None), 'Stop': ('comprobar', 10, None), 'PreToolUse': ('capturas', 10, 'Bash|Write'),
         'PostToolUse': ('archivo', 5, 'Edit|Write'), 'SessionStart': ('olvidar', 5, 'compact')}
problemas = []


def di(bien, texto, arreglo=''):
    print(('✔ ' if bien else '✗ ') + texto + (f'\n    → {arreglo}' if arreglo else ''), flush=True)
    if not bien:
        problemas.append(texto)


def ejecuta(orden, bien, mal, segundos=300):
    """Lanza una orden; si falla lo cuenta y sigue con lo demás."""
    if not shutil.which(orden[0]):
        return di(False, mal, f'Falta {orden[0]}. Instálalo y repite.')
    try:
        r = subprocess.run(orden, cwd=AQUI, capture_output=True, text=True, timeout=segundos)
    except subprocess.TimeoutExpired:
        return di(False, mal, f'Ha tardado más de {segundos} s. Repite: {" ".join(orden)}')
    salida = (r.stdout + r.stderr).strip().splitlines()
    di(r.returncode == 0, bien if r.returncode == 0 else mal, '' if r.returncode == 0 else (salida[-1] if salida else ' '.join(orden)))


def guarda(p, texto):
    if p.exists():
        copia = p.with_name(f'{p.name}.copia-{time.strftime("%Y%m%d-%H%M%S")}')
        shutil.copy2(p, copia)
        print(f'  copia de seguridad: {copia}')
    p.write_text(texto, encoding='utf-8')


def reglas():
    p = CLAUDE / 'CLAUDE.md'
    t = p.read_text(encoding='utf-8') if p.exists() else ''
    if LINEA in t or 'skills/mi-claude/CLAUDE.md' in t:
        return di(True, 'Reglas del flujo: ya estaban en CLAUDE.md')
    guarda(p, (t.rstrip() + '\n\n' if t.strip() else '') + LINEA + '\n')
    di(True, 'Reglas del flujo: añadidas a CLAUDE.md')


def avisos():
    p = CLAUDE / 'settings.json'
    try:
        d = json.loads(p.read_text(encoding='utf-8')) if p.exists() and p.read_text(encoding='utf-8').strip() else {}
        hooks = d.setdefault('hooks', {})
        cambia = False
        for evento, (accion, seg, filtro) in HOOKS.items():
            grupos = hooks.setdefault(evento, [])
            if not any('arnes.py' in h.get('command', '') for g in grupos for h in g.get('hooks', [])):
                grupos.append({**({'matcher': filtro} if filtro else {}), 'hooks': [{'type': 'command', 'command': f'python3 ~/.claude/skills/global/arnes.py {accion}', 'timeout': seg}]})
                cambia = True
        if 'best-of-n' not in d.setdefault('skillOverrides', {}):
            d['skillOverrides']['best-of-n'] = 'off'
            cambia = True
    except (ValueError, AttributeError, TypeError) as e:
        return di(False, 'Avisos automáticos: no entiendo tu settings.json y no lo he tocado', f'{e}. Corrígelo y repite.')
    if cambia:
        guarda(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    di(True, 'Avisos automáticos: ' + ('añadidos a settings.json' if cambia else 'ya estaban en settings.json'))


def main():
    if {'-h', '--help'} & set(sys.argv):
        sys.exit(__doc__)
    if AQUI != (CLAUDE / 'skills').resolve():
        sys.exit(f'✗ El repositorio tiene que estar en {CLAUDE / "skills"} y está en {AQUI}. Muévelo y repite.')
    otra_vez = '--actualizar' in sys.argv
    print('Preparando las skills. La primera vez puede tardar unos minutos.\n')

    if (AQUI / 'vendor/emil/skills').is_dir():
        di(True, 'Skills de Emil Kowalski: ya estaban')
    else:
        ejecuta(['git', 'submodule', 'update', '--init'], 'Skills de Emil Kowalski: descargadas', 'Skills de Emil Kowalski: no se han descargado')
    if (AQUI / 'hig/hig-index.md').exists() and not otra_vez:
        di(True, 'Guía de Apple: ya estaba')
    else:
        ejecuta([sys.executable, str(AQUI / 'hig/scripts/update.py')], 'Guía de Apple: descargada de developer.apple.com', 'Guía de Apple: no se ha descargado')
    if (AQUI / 'm3/INDEX.md').exists() and not otra_vez:
        di(True, 'Guía de Material: ya estaba')
    else:
        ejecuta(['node', str(AQUI / 'm3/scripts/update.mjs')], 'Guía de Material: descargada de m3.material.io', 'Guía de Material: no se ha descargado')
    ejecuta(['npx', '-y', 'playwright', 'install', 'chromium'], 'Navegador para las capturas: listo', 'Navegador para las capturas: no se ha instalado', 900)
    if '--sin-ajustes' not in sys.argv:
        reglas()
        avisos()

    if problemas:
        sys.exit(f'\nFalta por resolver: {len(problemas)}. Lo demás ya funciona. Cuando lo arregles, repite este comando.')
    print('\nListo. Abre una sesión nueva de Claude Code en tu proyecto y pregunta: «¿qué pondrías en esta sección?»')


if __name__ == '__main__':
    main()
