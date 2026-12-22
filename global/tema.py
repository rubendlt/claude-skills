#!/usr/bin/env python3
"""Junta todos los consejos de un tema, de todas las skills y fuentes, en partes que se leen enteras.

  python3 ~/.claude/skills/global/tema.py temas            lista de temas, con qué cubren y su tamaño
  python3 ~/.claude/skills/global/tema.py micro [cta ...]  escribe las partes y dice cuáles leer
  python3 ~/.claude/skills/global/tema.py huecos           secciones con consejos que no están en ningún tema

El índice es temas.tsv (mismo directorio): archivo, principio del título de la sección (o *), temas.
"""
import pathlib, re, sys, tempfile

H = pathlib.Path.home() / '.claude/skills'
TSV = H / 'global/temas.tsv'
OUT = pathlib.Path(tempfile.gettempdir()) / 'claude-temas'
PARTE = 40000  # caracteres por parte: cabe entera en una lectura

TEMAS = {
    'micro': 'microinteracciones: estados de cada control, feedback al pulsar, hover, foco, toasts, el detalle que «se siente bien»',
    'movimiento': 'animación y transiciones: cuándo animar, curvas, duraciones, interrupción, movimiento reducido',
    'gestos': 'táctil: arrastrar, deslizar, sheets, muelles, inercia, que se sienta físico o nativo',
    'estados': 'carga, vacío, error, esperas, datos extremos, contenido que salta',
    'velocidad': 'velocidad percibida y real, rendimiento de animaciones',
    'formularios': 'formularios, campos, validación, botón de enviar, errores',
    'componentes': 'botones, tarjetas, menús, popovers, pestañas, carruseles, controles',
    'navegacion': 'menús, arquitectura, navegación web y móvil',
    'movil': 'web y apps en el móvil: ergonomía, notch, 100vh, zoom, PWA',
    'accesibilidad': 'contraste, teclado, foco, lectores de pantalla, movimiento reducido, inclusión',
    'claridad': 'jerarquía, agrupación, escaneo, legibilidad, densidad, que se entienda sin pensar',
    'layout': 'layout, rejilla, espaciado, ritmo entre secciones, densidad',
    'tipografia': 'fuentes, escala, interlineado, pesos',
    'color': 'paleta, contraste, acento, modo oscuro',
    'profundidad': 'iconos, sombras, degradados, materiales, separadores',
    'imagenes': 'fotos, imágenes, texto sobre foto',
    'copy': 'textos de interfaz y microcopia, nombres, titulares',
    'slop': 'que no parezca plantilla ni hecho con IA',
    'premium': 'que parezca caro, cuidado y de fiar',
    'estilo': 'estilo visual, marca, tendencias, emoción',
    'proceso': 'proceso de diseño: referentes, moodboard, prototipos, revisiones, diseñar con IA',
    'revisar': 'listas para revisar una pantalla o una web',
    'conversion': 'conversión de una web de captación: todo (decisión, hero, CTA, prueba, información, texto, páginas, medir, casos)',
    'hero': 'la hero: qué va, titular, imagen, primera pantalla',
    'cta': 'botones de acción: texto, número, sitio, vías de contacto',
    'prueba-social': 'prueba social y confianza: logos, casos, testimonios, garantías',
    'landing': 'estructura de una home o landing, orden de secciones, páginas de captación',
    'precios': 'precios, planes, ofertas',
    'tiendas': 'tiendas y catálogos: ficha, listados, carrito, catálogo B2B',
    'busqueda-filtros': 'buscador, filtros, listados',
    'apps': 'apps de consumo: todo (onboarding, retención, paywalls, navegación, estados, IA)',
    'onboarding': 'onboarding, primera sesión, permisos',
    'paywalls': 'paywalls, suscripciones, pruebas gratis, baja',
    'retencion': 'retención, hábito, rachas, gamificación',
    'producto-ia': 'producto con IA',
    'paneles': 'paneles y herramientas de trabajo: todo',
    'tablas': 'tablas de datos',
    'dashboards': 'dashboards y gráficos',
    'maya': 'cuánto avanzar frente a lo que el usuario conoce (MAYA)',
}

EXCLUIR = ('vendor/', 'hig/', 'm3/', 'govuk/', 'nng/', '.trash/', 'global/', 'capturas/', 'spec/', 'swarm/', 'mi-claude/', 'best-of-n/',
           'investigar/', 'normas/', 'synced/', 'docs/', '.git/', 'README')
EXCLUIR_FIN = ('references/fuentes.md', 'ux-craft/references/fuentes-claridad.md')
SIN_CONTENIDO = ('índice', 'contents', 'fuentes')


def reglas():
    out = []
    for l in TSV.read_text().splitlines():
        if not l.strip() or l.startswith('#'):
            continue
        f, pref, ts = l.split('\t')
        out.append((f, pref, [t.strip() for t in ts.split(',')]))
    return out


def secciones(rel):
    """[(título, texto)] de un archivo; sin secciones ## → [('*', texto entero)]."""
    lines = (H / rel).read_text().split('\n')
    heads = [i for i, l in enumerate(lines) if l.startswith('## ')]
    if not heads:
        return [('*', '\n'.join(lines))]
    out = []
    for k, i in enumerate(heads):
        end = heads[k + 1] if k + 1 < len(heads) else len(lines)
        out.append((lines[i][3:].strip(), '\n'.join(lines[i:end])))
    return out


def asignar():
    """{(archivo, título): temas} para cada sección, con la regla más concreta; también las reglas que no casan."""
    rs = reglas()
    por_archivo = {}
    for f, p, ts in rs:
        por_archivo.setdefault(f, []).append((p, ts))
    asig, usadas = {}, set()
    for f, lista in por_archivo.items():
        if not (H / f).exists():
            continue
        for t, _ in secciones(f):
            if t.lower().startswith(SIN_CONTENIDO) and t != '*':
                continue
            hit = next(((p, ts) for p, ts in lista if p != '*' and t.startswith(p)), None) \
                or next(((p, ts) for p, ts in lista if p == '*'), None)
            if hit:
                asig[(f, t)] = hit[1]
                usadas.add((f, hit[0]))
    sobran = [(f, p) for f, p, _ in rs if (f, p) not in usadas]
    return asig, sobran


def corpus():
    for f in sorted(H.rglob('*.md')):
        r = str(f.relative_to(H))
        if r.startswith(EXCLUIR) or r.endswith(EXCLUIR_FIN):
            continue
        yield r


def cmd_temas():
    asig, _ = asignar()
    for t, d in TEMAS.items():
        n = sum(len(txt.split()) for f in {f for (f, _) in asig}
                for (tt, txt) in secciones(f) if t in asig.get((f, tt), []))
        print(f'{t:17s} {n:6d} palabras  {d}')


def cmd_huecos():
    asig, sobran = asignar()
    malos = 0
    for r in corpus():
        for t, txt in secciones(r):
            if t.lower().startswith(SIN_CONTENIDO) and t != '*':
                continue
            if (r, t) not in asig:
                print(f'SIN TEMA  {r} § {t[:60]} ({len(txt.split())} palabras)'); malos += 1
    for (f, t), ts in asig.items():
        for x in ts:
            if x != 'meta' and x not in TEMAS:
                print(f'TEMA DESCONOCIDO «{x}» en {f} § {t[:50]}'); malos += 1
    for f, p in sobran:
        print(f'REGLA QUE NO CASA  {f}\t{p}'); malos += 1
    print('Sin huecos.' if not malos else f'{malos} problemas.')
    return malos


def cmd_juntar(temas):
    for t in temas:
        if t not in TEMAS:
            sys.exit(f'Tema desconocido: {t}. Lista: python3 {__file__} temas')
    asig, _ = asignar()
    orden = []
    for f, _, _ in reglas():
        if f not in orden and (H / f).exists():
            orden.append(f)
    bloques = []
    for f in orden:
        for t, txt in secciones(f):
            ts = asig.get((f, t), [])
            if any(x in ts for x in temas):
                bloques.append(f'<!-- {f} § {t} -->\n{txt.strip()}\n')
    OUT.mkdir(exist_ok=True)
    nombre = '+'.join(temas)
    for old in OUT.glob(f'{nombre}-*.md'):
        old.unlink()
    partes, cur = [], ''
    for b in bloques:
        if cur and len(cur) + len(b) > PARTE:
            partes.append(cur); cur = ''
        cur += b + '\n'
    if cur:
        partes.append(cur)
    rutas = []
    for i, p in enumerate(partes, 1):
        ruta = OUT / f'{nombre}-{i}.md'
        ruta.write_text(f'# Tema {nombre}: parte {i} de {len(partes)}\n\n' + p)
        rutas.append(ruta)
    pal = sum(len(p.split()) for p in partes)
    print(f'{len(bloques)} secciones, {pal} palabras, {len(partes)} partes. Lee CADA parte entera con Read (sin offset ni limit):')
    for r in rutas:
        print(f'  {r}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
    elif a[0] == 'temas':
        cmd_temas()
    elif a[0] == 'huecos':
        sys.exit(1 if cmd_huecos() else 0)
    else:
        cmd_juntar(a)
