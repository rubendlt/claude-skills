#!/usr/bin/env python3
"""Descarga las Human Interface Guidelines de developer.apple.com a markdown local.

El texto es de Apple y no se publica en este repositorio: cada persona se baja su copia.
Uso: python3 ~/.claude/skills/hig/scripts/update.py     (sin dependencias, menos de un minuto)
"""
import concurrent.futures as cf
import json
import pathlib
import re
import sys
import time
import urllib.request

SKILL = pathlib.Path(__file__).resolve().parent.parent
WEB = 'https://developer.apple.com'
RAIZ = 'human-interface-guidelines'
MINIMO = 120  # con menos páginas, algo ha cambiado en la web: no se toca la copia que haya


def bajar(ruta, intentos=3):
    url = f'{WEB}/tutorials/data/design/{ruta}.json'
    for i in range(intentos):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'hig-skill-update'}), timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if i == intentos - 1:
                return f'{e}'
            time.sleep(2 * (i + 1))


def url_de(ref):
    u = ref.get('url', '')
    return WEB + u if u.startswith('/') else u


def hijas(d):
    for s in d.get('topicSections', []):
        for i in s['identifiers']:
            u = d['references'].get(i, {}).get('url', '')
            if u.startswith(f'/design/{RAIZ}'):
                yield u[len('/design/'):]


def linea(nodos, refs):
    out = []
    for n in nodos or []:
        t = n.get('type')
        if t == 'text':
            out.append(n['text'])
        elif t == 'codeVoice':
            out.append(f"`{n['code']}`")
        elif t in ('strong', 'emphasis'):
            m = '**' if t == 'strong' else '*'
            x = linea(n['inlineContent'], refs)
            out.append(f'{m}{x.strip()}{m}' + (' ' if x.endswith(' ') else '') if x.strip() else x)
        elif t == 'reference':
            r = refs.get(n['identifier'], {})
            titulo, u = r.get('title') or n.get('title') or n['identifier'].rsplit('/', 1)[-1], url_de(r)
            out.append(f'[{titulo}]({u})' if u else titulo)
        elif t in ('image', 'video'):
            alt = refs.get(n['identifier'], {}).get('alt') or ''
            pie = linea((n.get('metadata') or {}).get('abstract'), refs).strip()
            x = ' — '.join(p for p in (alt, pie) if p)
            if x:
                out.append(f"[{'imagen' if t == 'image' else 'vídeo'}: {x}]")
        elif 'inlineContent' in n:
            out.append(linea(n['inlineContent'], refs))
    return ''.join(out)


def bloques(nodos, refs):
    out = []
    for n in nodos or []:
        t = n.get('type')
        if t == 'heading':
            out.append('#' * n['level'] + ' ' + n['text'])
        elif t in ('paragraph', 'small'):
            out.append(linea(n['inlineContent'], refs))
        elif t in ('image', 'video'):
            out.append(linea([n], refs))
        elif t in ('unorderedList', 'orderedList'):
            ls = []
            for i, it in enumerate(n['items'], 1):
                cuerpo = '\n'.join(bloques(it['content'], refs)).replace('\n', '\n  ')
                ls.append(('- ' if t[0] == 'u' else f'{i}. ') + cuerpo)
            out.append('\n'.join(ls))
        elif t == 'aside':
            tit = n.get('name') or n.get('style') or 'Note'
            out.append(f'> **{tit}:** ' + '\n'.join(bloques(n['content'], refs)).replace('\n', '\n> '))
        elif t == 'table':
            fs = [[' '.join(bloques(c, refs)).replace('\n', ' ').replace('|', '\\|') for c in f] for f in n['rows']]
            if fs:
                ancho = max(map(len, fs))
                fs = ['| ' + ' | '.join(f + [''] * (ancho - len(f))) + ' |' for f in fs]
                out.append('\n'.join([fs[0], '|' + ' --- |' * ancho] + fs[1:]))
        elif t == 'row':
            for c in n['columns']:
                out += bloques(c['content'], refs)
        elif t == 'tabNavigator':
            for p in n['tabs']:
                out += [f"**{p['title']}**"] + bloques(p['content'], refs)
        elif t == 'links':
            out.append('\n'.join(f"- [{refs[i].get('title', i)}]({url_de(refs[i])})" for i in n['items'] if i in refs))
        elif 'content' in n:
            out += bloques(n['content'], refs)
        elif 'inlineContent' in n:
            out.append(linea(n['inlineContent'], refs))
    return [x for x in out if x.strip()]


def pagina(ruta, d):
    refs = d['references']
    cuerpo = [b for s in d.get('primaryContentSections', []) for b in bloques(s.get('content'), refs)]
    resumen = linea(d.get('abstract'), refs)
    titulo = d['metadata']['title']
    return '\n\n'.join([f'---\ntitle: {json.dumps(titulo, ensure_ascii=False)}\nsource: {WEB}/design/{ruta}\n---', f'# {titulo}', f'> {resumen}' if resumen else ''] + cuerpo) + '\n'


def main():
    paginas, cola, fallos, indice = {}, [RAIZ], [], []
    with cf.ThreadPoolExecutor(6) as ex:
        while cola:
            siguiente = []
            for ruta, d in zip(cola, ex.map(bajar, cola)):
                if isinstance(d, str):
                    fallos.append(f'{ruta}: {d}')
                    continue
                paginas[ruta] = d
                siguiente += hijas(d)
            cola = [r for r in dict.fromkeys(siguiente) if r not in paginas]
    if len(paginas) < MINIMO:
        sys.exit(f'✗ Solo {len(paginas)} páginas; no se ha cambiado nada. {"; ".join(fallos[:3])}')
    textos = {r.rsplit('/', 1)[-1]: pagina(r, d) for r, d in paginas.items() if r != RAIZ}
    if not fallos:  # las páginas que Apple ha retirado se borran solo si la descarga está completa
        for f in SKILL.glob('*.md'):
            if f.name not in ('SKILL.md', 'INSTALAR.md') and f.stem not in textos:
                f.unlink()
    for nombre, t in textos.items():
        (SKILL / f'{nombre}.md').write_text(t, encoding='utf-8')

    vistos = set()

    def rama(ruta, nivel):
        for h in hijas(paginas.get(ruta, {})):
            if h in vistos or h not in paginas:
                continue
            vistos.add(h)
            n = h.rsplit('/', 1)[-1]
            indice.append('  ' * nivel + f"- [{paginas[h]['metadata']['title']}]({n}.md) · {linea(paginas[h].get('abstract'), paginas[h]['references'])}")
            rama(h, nivel + 1)
    rama(RAIZ, 0)
    (SKILL / 'hig-index.md').write_text('# Índice de las Human Interface Guidelines\n\n' + '\n'.join(indice) + '\n', encoding='utf-8')
    (SKILL / 'VERSION').write_text(f"{time.strftime('%Y-%m-%d')} · {len(textos)} páginas\n", encoding='utf-8')
    print(f'Apple HIG: {len(textos)} páginas' + (f' · {len(fallos)} con fallo: {"; ".join(fallos[:3])}' if fallos else ''))


if __name__ == '__main__':
    main()
