#!/usr/bin/env python3
"""Baja las capturas de iPhone de la App Store, para mirar apps como referentes.

Uso: apps.py [--pais es] [--max 4] <carpeta> "<nombre o id>" ["<nombre o id>"...]
Con un nombre coge el primer resultado: comprobar que la app impresa es la que se buscaba y, si no, repetir con su id.
Son capturas de tienda: las elige la empresa, a veces retocadas y con lemas. Enseñan qué destaca, no la pantalla entera.
"""
import argparse, concurrent.futures as cf, json, pathlib, re, unicodedata, urllib.parse, urllib.request


def pedir(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read()


def bajar(app, a):
    q = f'lookup?id={app}&country={a.pais}' if app.isdigit() else f'search?term={urllib.parse.quote(app)}&entity=software&limit=1&country={a.pais}'
    try:
        r = json.loads(pedir('https://itunes.apple.com/' + q))['results']
        if not r:
            return f'✗ {app}: no está en la App Store ({a.pais})'
        r, out = r[0], []
        slug = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', r['trackName']).encode('ascii', 'ignore').decode().lower()).strip('-')[:30]
        for i, u in enumerate(r.get('screenshotUrls', [])[:a.max], 1):
            f = a.carpeta / f'{slug}-{i}.jpg'
            f.write_bytes(pedir(re.sub(r'/\d+x\d+bb\.\w+$', '/800x1800bb.jpg', u)))
            out.append(str(f))
        url = r['trackViewUrl'].split('?')[0]
        cab = f'{app} → {r["trackName"]} ({r["sellerName"]}), versión del {r["currentVersionReleaseDate"][:10]}\n  {url}'
        return cab + ('\n  ' + '\n  '.join(out) if out else '\n  ✗ sin capturas de iPhone')
    except (OSError, ValueError, KeyError) as e:
        return f'✗ {app}: {e}'


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--pais', default='es')
    p.add_argument('--max', type=int, default=4)
    p.add_argument('carpeta', type=pathlib.Path)
    p.add_argument('apps', nargs='+')
    a = p.parse_args()
    a.carpeta.mkdir(parents=True, exist_ok=True)
    with cf.ThreadPoolExecutor(6) as ex:
        print('\n'.join(ex.map(lambda x: bajar(x, a), a.apps)))
