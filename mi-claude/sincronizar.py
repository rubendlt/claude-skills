#!/usr/bin/env python3
"""Lleva la configuración de Claude Code entre equipos usando este repositorio.

  sincronizar.py estado                     qué ha cambiado en este equipo
  sincronizar.py actualiza [--primera-vez]  baja el repositorio y lo aplica aquí
  sincronizar.py guarda                     pasa los cambios de aquí al repositorio (sin commit)

actualiza admite --sin-descargar, para aplicar lo que ya hay en el repositorio sin git ni instalador.
"""
import copy
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parent
CLAUDE = pathlib.Path(os.environ.get('CLAUDE_CONFIG_DIR') or pathlib.Path.home() / '.claude')
ARCHIVOS = AQUI / 'archivos'
AJUSTES = AQUI / 'settings.json'
BASE = CLAUDE / '.mi-claude'  # lo último sincronizado en este equipo
LINEA = '@~/.claude/skills/mi-claude/CLAUDE.md'
VIEJA = '@~/.claude/skills/global/CLAUDE.md'  # la que pone instalar.py; mi-claude/CLAUDE.md ya la importa
# Depende de la cuenta o de cuánto se confíe en el equipo: no se comparte
SOLO_LOCAL = ['model', 'effortLevel', 'modelSettings', 'autoMode', 'skipDangerousModePermissionPrompt',
              'extraKnownMarketplaces', 'permissions.defaultMode', 'permissions.allow',
              'permissions.additionalDirectories', 'env.ENABLE_CLAUDEAI_MCP_SERVERS']
NADA = object()


def lee(p, si_no=None):
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() and p.read_text(encoding='utf-8').strip() else si_no


def vuelca(d):
    return json.dumps(d, indent=2, ensure_ascii=False) + '\n'


def compartible(d):
    """Los ajustes de este equipo sin lo que no viaja y sin los hooks que ya pone instalar.py."""
    d = copy.deepcopy(d)
    for ruta in SOLO_LOCAL:
        *padres, clave = ruta.split('.')
        x = d
        for p in padres:
            x = x.get(p, {})
        x.pop(clave, None)
    hooks = {}
    for evento, grupos in d.get('hooks', {}).items():
        buenos = [g for g in grupos if not any('arnes.py' in h.get('command', '') for h in g.get('hooks', []))]
        if buenos:
            hooks[evento] = buenos
    if 'hooks' in d:
        d['hooks'] = hooks
    return json.loads(json.dumps(d, ensure_ascii=False).replace(str(pathlib.Path.home()) + '/', '~/'))


def une(base, local, repo, ruta, avisos):
    """Mezcla de tres versiones: gana quien haya cambiado; si han cambiado las dos, la del repositorio, y se avisa."""
    if local == repo or repo == base:
        return local
    if local == base or local is NADA:
        return repo
    if isinstance(local, dict) and isinstance(repo, dict):
        b = base if isinstance(base, dict) else {}
        r = {}
        for k in [*local, *(k for k in repo if k not in local)]:
            v = une(b.get(k, NADA), local.get(k, NADA), repo.get(k, NADA), f'{ruta}.{k}'.strip('.'), avisos)
            if v is not NADA:
                r[k] = v
        return r
    if isinstance(local, list) and isinstance(repo, list):
        b = base if isinstance(base, list) else []
        return [x for x in local if x in repo or x not in b] + [x for x in repo if x not in local and x not in b]
    if base is NADA and repo is NADA:
        return local
    avisos.append(ruta)
    return local if repo is NADA else repo


def rutas(raiz):
    return {p.relative_to(raiz) for p in raiz.rglob('*') if p.is_file() and '__pycache__' not in p.parts} if raiz.exists() else set()


def igual(a, b):
    return a.exists() and b.exists() and a.read_bytes() == b.read_bytes()


def situacion():
    """Cada archivo compartido, clasificado según quién lo ha cambiado desde la última vez."""
    s = {'nuevo': [], 'aqui': [], 'repo': [], 'ambos': [], 'quitado': []}
    base = BASE / 'archivos'
    for r in sorted(rutas(ARCHIVOS) | rutas(base)):
        a, b, c = CLAUDE / r, base / r, ARCHIVOS / r
        if not c.exists():
            s['quitado'].append(r)
        elif not a.exists():
            s['nuevo' if not b.exists() else 'repo' if not igual(b, c) else 'aqui'].append(r)
        elif not igual(a, c):
            s['repo' if igual(a, b) else 'aqui' if igual(b, c) else 'ambos'].append(r)
    return s


def copia(de, a):
    a.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(de, a)


def anota(ajustes):
    """Guarda lo del repositorio como última versión sincronizada, y los ajustes de aquí, para que al guardar solo viaje lo que cambie después."""
    BASE.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(BASE / 'archivos', ignore_errors=True)
    shutil.copytree(ARCHIVOS, BASE / 'archivos')
    shutil.copy2(AJUSTES, BASE / 'settings.json')
    (BASE / 'ajustes-de-aqui.json').write_text(vuelca(ajustes), encoding='utf-8')


def git(*orden, ok=True):
    r = subprocess.run(['git', '-C', str(REPO), *orden], capture_output=True, text=True)
    if ok and r.returncode:
        sys.exit(f'✗ git {" ".join(orden)}\n{(r.stderr or r.stdout).strip()}')
    return r.stdout.rstrip()


def estado():
    if not BASE.exists():
        return print('Este equipo aún no tiene la configuración: actualiza --primera-vez')
    s = situacion()
    textos = {'aqui': 'Cambiado aquí, sin guardar', 'repo': 'Más nuevo en el repositorio', 'ambos': 'Cambiado en los dos sitios',
              'nuevo': 'Falta aquí', 'quitado': 'Quitado del repositorio'}
    algo = False
    for k, t in textos.items():
        if s[k]:
            algo = True
            print(f'{t}: ' + ', '.join(map(str, s[k])))
    for t, x, b in (('Ajustes cambiados aquí, sin guardar', compartible(lee(CLAUDE / 'settings.json', {})), lee(BASE / 'ajustes-de-aqui.json', {})),
                    ('Ajustes más nuevos en el repositorio', lee(AJUSTES, {}), lee(BASE / 'settings.json', {}))):
        k = sorted(k for k in {*x, *b} if x.get(k) != b.get(k))
        if k:
            algo = True
            print(f'{t}: ' + ', '.join(k))
    sucio = git('status', '--short', ok=False)
    if sucio:
        algo = True
        print(f'En el repositorio, sin commit: {len(sucio.splitlines())} archivos')
    if not algo:
        print('Todo igual que en el repositorio.')


def actualiza():
    primera = '--primera-vez' in sys.argv
    if '--sin-descargar' not in sys.argv:
        antes = git('rev-parse', 'HEAD')
        r = subprocess.run(['git', '-C', str(REPO), 'pull', '--ff-only', '--recurse-submodules'], capture_output=True, text=True)
        if r.returncode:
            sesion = any(x in r.stderr for x in ('could not read', 'Authentication failed', 'not found', '403'))
            print('✗ No se ha podido bajar: ' + ('GitHub no da acceso al repositorio. Si vuelve a ser privado, entra con una cuenta que lo tenga: '
                  'gh auth login, y después gh auth setup-git.' if sesion else 'puede haber cambios de este equipo sin guardar o sin subir.')
                  + f'\n{r.stderr.strip()}')
            if not primera:
                sys.exit(1)
            print('Sigo con la copia que ya hay en este equipo.')
        print(git('log', '--oneline', f'{antes}..HEAD') or 'El repositorio ya estaba al día.')
        # El script puede haberse actualizado: se sigue con el nuevo
        orden = [sys.executable, __file__, 'actualiza', '--sin-descargar'] + (['--primera-vez'] if primera else [])
        fallo = subprocess.run(orden).returncode
        # stdout sin búfer: el instalador tarda y cuenta lo que hace
        sys.exit(subprocess.run([sys.executable, str(REPO / 'instalar.py')]).returncode or fallo)
    if not primera and not BASE.exists():
        return print('Configuración personal: no aplicada. Si es tu equipo, repite con --primera-vez.')

    seguro = CLAUDE / 'backups' / f'mi-claude-{time.strftime("%Y%m%d-%H%M%S")}'
    for f in ('CLAUDE.md', 'settings.json'):
        if (CLAUDE / f).exists():
            copia(CLAUDE / f, seguro / f)
    s = situacion()
    chocan = [] if primera else s['ambos']
    for r in s['nuevo'] + s['repo'] + (s['ambos'] + s['aqui'] if primera else []):
        if (CLAUDE / r).exists():
            copia(CLAUDE / r, seguro / r)
        copia(ARCHIVOS / r, CLAUDE / r)
        print(f'✔ {r}')
    for r in s['quitado']:
        if (CLAUDE / r).exists() and igual(CLAUDE / r, BASE / 'archivos' / r):
            copia(CLAUDE / r, seguro / r)
            (CLAUDE / r).unlink()
            print(f'✔ {r}: quitado')

    avisos, p = [], CLAUDE / 'settings.json'
    local = lee(p, {})
    nuevo = une(lee(BASE / 'settings.json', NADA), compartible(local), lee(AJUSTES, {}), '', avisos)
    # Lo que no viaja se vuelve a poner tal como estaba aquí
    final = copy.deepcopy(nuevo)
    for ruta in SOLO_LOCAL:
        *padres, clave = ruta.split('.')
        x, y = local, final
        for q in padres:
            x = x.get(q, {})
        if clave in x:
            for q in padres:
                y = y.setdefault(q, {})
            y[clave] = x[clave]
    for evento, grupos in local.get('hooks', {}).items():
        mios = [g for g in grupos if any('arnes.py' in h.get('command', '') for h in g.get('hooks', []))]
        if mios:
            final.setdefault('hooks', {}).setdefault(evento, []).extend(mios)
    if final != local:
        p.write_text(vuelca(final), encoding='utf-8')
        print('✔ settings.json: ' + ', '.join(sorted(k for k in {*final, *local} if final.get(k) != local.get(k))))

    p = CLAUDE / 'CLAUDE.md'
    t = p.read_text(encoding='utf-8') if p.exists() else ''
    if LINEA not in t:
        resto = '\n'.join(l for l in t.splitlines() if l.strip() != VIEJA).strip()
        p.write_text(LINEA + '\n' + (f'\n{resto}\n' if resto else ''), encoding='utf-8')
        print('✔ CLAUDE.md: importa el común' + (f'. Debajo quedan {len(resto.split())} palabras que ya había: revisa si se repiten' if resto else ''))

    de_aqui = compartible(final) if primera else une(lee(BASE / 'settings.json', NADA), lee(BASE / 'ajustes-de-aqui.json', {}), lee(AJUSTES, {}), '', [])
    anterior = {r: (BASE / 'archivos' / r).read_bytes() for r in chocan if (BASE / 'archivos' / r).exists()}
    anota(de_aqui)
    for r, contenido in anterior.items():  # sin resolver: seguirá saliendo como conflicto
        (BASE / 'archivos' / r).write_bytes(contenido)
    if primera and avisos:
        print('  Tenían otro valor aquí y ahora llevan el del repositorio: ' + ', '.join(avisos))
    elif avisos:
        print('✗ Ajustes cambiados en los dos sitios (queda el del repositorio): ' + ', '.join(avisos))
    if chocan:
        print('✗ Cambiados en los dos sitios, sin tocar: ' + ', '.join(map(str, chocan)))
    print(f'Copia de lo anterior: {seguro}')


def guarda():
    if not BASE.exists():
        sys.exit('✗ Este equipo aún no está sincronizado: actualiza --primera-vez')
    git('fetch', ok=False)
    detras = git('rev-list', '--count', 'HEAD..@{u}', ok=False)
    if detras not in ('', '0'):
        sys.exit(f'✗ El repositorio tiene {detras} cambios más nuevos. Primero, actualiza.')
    s = situacion()
    if s['ambos']:
        sys.exit('✗ Cambiados en los dos sitios. Decide cuál vale y copia esa versión en ambos: ' + ', '.join(map(str, s['ambos'])))
    for r in s['aqui']:
        if (CLAUDE / r).exists():
            copia(CLAUDE / r, ARCHIVOS / r)
        else:
            (ARCHIVOS / r).unlink()
    # Los nuevos no se copian solos: pueden ser del trabajo
    nuevos = [f'{d}/{r}' for d in ('rules', 'agents', 'commands', 'hooks') for r in sorted(rutas(CLAUDE / d)) if not (ARCHIVOS / d / r).exists()]
    if nuevos:
        print('Solo en este equipo (si valen para todos, cópialos a mi-claude/archivos/): ' + ', '.join(nuevos) + '\n')
    avisos = []
    de_aqui = compartible(lee(CLAUDE / 'settings.json', {}))
    AJUSTES.write_text(vuelca(une(lee(BASE / 'ajustes-de-aqui.json', {}), de_aqui, lee(AJUSTES, {}), '', avisos)), encoding='utf-8')
    anota(de_aqui)
    print(git('status', '--short') or 'Nada que guardar.')
    print('\nRevisa el diff antes de subir: es público. Sin claves ni nada del trabajo.')


if __name__ == '__main__':
    que = next((a for a in sys.argv[1:] if not a.startswith('-')), '')
    {'estado': estado, 'actualiza': actualiza, 'guarda': guarda}.get(que, lambda: sys.exit(__doc__))()
