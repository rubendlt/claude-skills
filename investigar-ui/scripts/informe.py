#!/usr/bin/env python3
"""Informe .md con capturas -> una página HTML con las imágenes incrustadas, y la abre.

Uso: informe.py <informe.md> [<salida.html>] [--no-abrir]
Las capturas van como ![en qué fijarse](/ruta/captura.png), solas en su línea; varias seguidas salen en fila.
Las que estén fuera de la carpeta del informe se copian a capturas/ y el .md pasa a citarlas desde ahí.
El informe no puede estar en /tmp, que se borra: va en docs/investigacion/ del proyecto.
"""
import base64, html, pathlib, re, shutil, subprocess, sys

CSS = """:root{color-scheme:light dark;--t:light-dark(#1b1d1f,#e9eaeb);--s:light-dark(#5b6167,#a3a9af);--l:light-dark(#dcdfe2,#33373b);--f:light-dark(#fff,#141618)}
body{font:17px/1.55 system-ui,sans-serif;color:var(--t);background:var(--f);margin:0;padding:3rem 1.25rem 6rem}
main{max-width:68rem;margin:auto}p,ul,ol,h1,h2,h3{max-width:44rem}h1{font-size:2rem;line-height:1.15}h2{font-size:1.45rem;margin-top:3rem}h3{margin-top:2.25rem}
a{color:inherit;text-underline-offset:.2em}.tabla{overflow-x:auto}table{border-collapse:collapse;font-size:.95rem;width:100%}th,td{text-align:left;vertical-align:top;padding:.6rem .9rem .6rem 0;border-bottom:1px solid var(--l)}
.fila{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin:1.25rem 0}figure{margin:0}figure img{max-width:100%;max-height:34rem;border:1px solid var(--l);display:block}figcaption{color:var(--s);font-size:.9rem;margin-top:.4rem;max-width:40rem}
@media(min-width:64rem){.fila figure img{height:27rem;max-height:none;width:auto;max-width:none}.fila figure{width:min-content}}
code{font-size:.9em;overflow-wrap:anywhere}"""


def linea(t):
    t = html.escape(t, quote=True)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)


def imagen(alt, ruta, base):
    p = (base / pathlib.Path(ruta).expanduser()).resolve()
    if not p.is_file():
        sys.exit(f'✗ no existe la captura: {p}')
    datos, tipo = p.read_bytes(), p.suffix.lstrip('.').replace('jpg', 'jpeg')
    try:
        datos = subprocess.run(['magick', str(p), '-resize', '1400x>', '-quality', '82', 'jpg:-'], capture_output=True, check=True).stdout
        tipo = 'jpeg'
    except (OSError, subprocess.CalledProcessError):
        pass
    src = f'data:image/{tipo};base64,{base64.b64encode(datos).decode()}'
    a = html.escape(alt, quote=True)
    return f'<figure><img src="{src}" alt="{a}"><figcaption>{linea(alt)}</figcaption></figure>'


def recoger(md, base):
    """Copia a capturas/ las imágenes de fuera, para que el informe no dependa de una carpeta temporal."""
    def una(m):
        p = (base / pathlib.Path(m[2]).expanduser()).resolve()
        if not p.is_file() or base in p.parents:
            return m[0]
        d = base / 'capturas' / p.name
        n = 2
        while d.exists() and d.read_bytes() != p.read_bytes():
            d = d.with_name(f'{p.stem}-{n}{p.suffix}')
            n += 1
        d.parent.mkdir(exist_ok=True)
        shutil.copyfile(p, d)
        return f'![{m[1]}](capturas/{d.name})'
    return re.sub(r'^!\[(.*)\]\((.+)\)[ \t]*$', una, md, flags=re.M)


def convertir(md, base):
    out = []
    for b in re.split(r'\n\s*\n', md.strip()):
        ls = b.strip().split('\n')
        if m := re.fullmatch(r'(#{1,3}) (.+)', ls[0]):
            out.append(f'<h{len(m[1])}>{linea(m[2])}</h{len(m[1])}>')
            ls = ls[1:]
        if not ls:
            continue
        im = [re.fullmatch(r'!\[(.*)\]\((.+)\)', x.strip()) for x in ls]
        if all(im):
            out.append('<div class="fila">' + ''.join(imagen(m[1], m[2], base) for m in im) + '</div>')
        elif ls[0].startswith('|'):
            fs = [[linea(c.strip()) for c in x.strip().strip('|').split('|')] for x in ls]
            fs = [f for f in fs if not all(re.fullmatch(r':?-+:?', c) for c in f)]
            cab = ''.join(f'<th>{c}</th>' for c in fs[0])
            out.append(f'<div class="tabla"><table><thead><tr>{cab}</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in fs[1:]) + '</tbody></table></div>')
        elif all(re.match(r'(- |\d+\. )', x) for x in ls):
            t = 'ul' if ls[0].startswith('-') else 'ol'
            out.append(f'<{t}>' + ''.join('<li>' + linea(re.sub(r'^(- |\d+\. )', '', x)) + '</li>' for x in ls) + f'</{t}>')
        else:
            out.append('<p>' + linea(' '.join(ls)) + '</p>')
    return '\n'.join(out)


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not a:
        sys.exit(__doc__)
    f = pathlib.Path(a[0]).resolve()
    if f.is_relative_to('/tmp'):
        sys.exit('✗ /tmp se borra: guarda el informe en docs/investigacion/ del proyecto y repite')
    original = f.read_text(encoding='utf-8')
    md = recoger(original, f.parent)
    if md != original:
        f.write_text(md, encoding='utf-8')
    sal = pathlib.Path(a[1]).resolve() if len(a) > 1 else f.with_suffix('.html')
    t = re.search(r'^# (.+)$', md, re.M)
    sal.write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(t[1] if t else f.stem)}</title><style>{CSS}</style><main>{convertir(md, f.parent)}</main></html>', encoding='utf-8')
    print(sal)
    if '--no-abrir' not in sys.argv:
        subprocess.Popen(['open' if sys.platform == 'darwin' else 'xdg-open', str(sal)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
