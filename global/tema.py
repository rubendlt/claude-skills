#!/usr/bin/env python3
"""Consejos por tema, de todas las skills y fuentes: primero el resumen y después solo las secciones que hagan falta.

  tema.py guia tienda ficha    la base de cualquier diseño y la guía de esas pantallas; sin nombre, la base y la lista
  tema.py claridad copy        resumen de cada tema: las reglas que más pesan y la sección de donde sale cada una
  tema.py ver conversion/3-cta sajid:5   esas secciones enteras
  tema.py indice claridad      todas las secciones del tema, con su tamaño
  tema.py buscar etiqueta label formularios   secciones con alguno de esos textos; sin tema, en todas
  tema.py temas                lista de temas
  tema.py todo claridad        el tema entero, en archivos (miles de palabras)
  tema.py huecos               para mantener las skills: secciones sin tema, resúmenes que faltan o citas rotas

El reparto está en temas.tsv (archivo, principio del título de la sección o *, temas) y los resúmenes, en resumenes/<tema>.md.
"""
import difflib, pathlib, re, sys, tempfile, unicodedata

H = pathlib.Path.home() / '.claude/skills'
TSV = H / 'global/temas.tsv'
RESUMENES = H / 'global/resumenes'
BASE = H / 'global/base.md'
GUIAS = H / 'global/guias.md'
YO = 'python3 ~/.claude/skills/global/tema.py'
OUT = pathlib.Path(tempfile.gettempdir()) / 'claude-temas'
PARTE = 40000  # caracteres por parte: cabe entera en una lectura
LIMITE = 14000  # bytes por salida: a partir de unos 15 KB, Claude Code la corta y solo enseña el principio
LIMITE_BUSCAR = 6000  # bytes: se suelen encadenar varias búsquedas en una llamada
LIMITE_RESUMEN = 2300  # bytes: así caben seis temas en una salida
LIMITE_BASE, LIMITE_GUIA = 3500, 1500  # bytes: arnes.py los mete solos en la conversación, así que se pagan siempre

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

EXCLUIR = ('vendor/', 'hig/', 'm3/', 'govuk/', 'nng/', '.trash/', 'global/', 'capturas/', 'comportamiento/', 'spec/', 'swarm/', 'mi-claude/', 'best-of-n/',
           'investigar/', 'investigar-ui/', 'normas/', 'synced/', 'docs/', '.git/', 'README')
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


def clave(rel):
    """Nombre corto y legible de un archivo: «conversion/2-hero», «sajid», «emil/gestures»."""
    r = re.sub(r'\.md$', '', rel)
    r = re.sub(r'^vendor/emil/skills/', 'emil/', r)
    r = re.sub(r'^(fuentes|global)/', '', r)
    r = r.replace('/references/', '/')
    if r.startswith('emil/'):
        return r.removesuffix('/SKILL')
    return re.sub(r'/(criterio|guia)$', '', r)


def slug(titulo):
    t = unicodedata.normalize('NFKD', titulo).encode('ascii', 'ignore').decode().lower()
    return re.findall(r'[a-z0-9]+', t)


def ids():
    """{id: (archivo, título, texto)} de cada sección con tema. «archivo:N» si va numerada; si no, sus primeras palabras."""
    asig, _ = asignar()
    out = {}
    for f in dict.fromkeys(f for f, _ in asig):
        secs = [(t, txt) for t, txt in secciones(f) if (f, t) in asig]
        for t, txt in secs:
            num = re.match(r'(\d+)\.', t)
            if len(secs) == 1:
                base = clave(f)
            elif num:
                base = f'{clave(f)}:{num[1]}'
            else:
                base = f'{clave(f)}:{"-".join(slug(t)[:3])}'
            i, n = base, 2
            while i in out:
                i, n = f'{base}-{n}', n + 1
            out[i] = (f, t, txt)
    return out


def comprobar_temas(temas):
    for t in temas:
        if t not in TEMAS:
            cerca = difflib.get_close_matches(t, TEMAS, 3, 0.5)
            sys.exit(f'Tema desconocido: {t}.' + (f' ¿Querías {" o ".join(cerca)}?' if cerca else '') + f' Lista: {YO} temas')


def del_tema(temas):
    asig, _ = asignar()
    return {i: v for i, v in ids().items() if any(x in asig[v[:2]] for x in temas)}


def imprimir(bloques, resto):
    """Imprime los bloques [(nombre, texto)] que caben enteros y dice cómo pedir los demás."""
    usado, fuera = 0, []
    for nombre, txt in bloques:
        n = len(txt.encode()) + 2
        if fuera or (usado and usado + n > LIMITE):
            fuera.append(nombre)
            continue
        print(txt + '\n')
        usado += n
    if fuera:
        print(f'NO HA CABIDO TODO. Falta: {YO} {resto}{" ".join(fuera)}')
    return fuera


def cmd_resumen(temas):
    comprobar_temas(temas)
    temas = list(dict.fromkeys(temas))
    bloques = []
    for t in temas:
        f = RESUMENES / f'{t}.md'
        bloques.append((t, f.read_text().strip() if f.exists() else f'# {t}\n\nSin resumen: {YO} indice {t}'))
    if not imprimir(bloques, ''):
        print(f'Entre corchetes, la sección de donde sale cada regla. Antes de aplicarla o citarla, abre las que toquen a este '
              f'encargo: {YO} ver <id> [<id>…]. Todas las del tema: {YO} indice {temas[0]}')


def sin_acentos(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def guias():
    """{nombre: texto} de cada tipo de pantalla."""
    return {t: txt.strip() for t, txt in secciones('global/guias.md')}


def cmd_guia(pedidas):
    todas = guias()
    for g in pedidas:
        if g not in todas:
            cerca = difflib.get_close_matches(g, todas, 3, 0.5)
            sys.exit(f'No hay guía «{g}».' + (f' ¿Querías {" o ".join(cerca)}?' if cerca else '') + f' Hay: {", ".join(todas)}')
    imprimir([('', BASE.read_text().strip())] + [(g, todas[g]) for g in dict.fromkeys(pedidas)], 'guia ')
    if not pedidas:
        print(f'Guías por pantalla: {", ".join(todas)}. {YO} guia <nombre>…')


def cmd_indice(temas):
    comprobar_temas(temas)
    bloques = []
    for t in dict.fromkeys(temas):
        lineas = [f'{i}  ({len(txt.split())})  {"archivo entero" if tit == "*" else tit}'[:150] for i, (_, tit, txt) in del_tema([t]).items()]
        bloques.append((t, f'# {t}: id (palabras) título\n' + '\n'.join(lineas)))
    if not imprimir(bloques, 'indice '):
        print(f'Leer: {YO} ver <id> [<id>…]')


def cmd_ver(pedidos):
    todos = ids()
    bloques, malos = [], []
    for p in dict.fromkeys(pedidos):
        hit = [p] if p in todos else [i for i in todos if i.startswith(p + ':')]
        if not hit:
            cerca = difflib.get_close_matches(p, todos, 4, 0.5)
            malos.append(f'No existe la sección {p}.' + (f' ¿Querías {", ".join(cerca)}?' if cerca else ''))
        for i in hit:
            f, _, txt = todos[i]
            bloques.append((i, f'<!-- {i} · {f} -->\n{txt.strip()}'))
    imprimir(bloques, 'ver ')
    if malos:
        sys.exit('\n'.join(malos) + f'\nBúscala con {YO} buscar <texto>')


def cmd_buscar(args):
    """Cada argumento es un tema, si existe, o un texto. Primero, las secciones que contienen más textos distintos."""
    temas = [x for x in args[1:] if x in TEMAS]
    textos = [t.strip() for x in args[:1] + [x for x in args[1:] if x not in TEMAS] for t in re.split(r'\\?\|', x) if t.strip()]
    if not textos:
        sys.exit(f'Falta el texto. Ejemplo: {YO} buscar "etiqueta" "label" formularios')
    llano = sin_acentos
    buscados = [re.compile(r'(?<![a-z0-9])' + re.escape(llano(t))) for t in textos]  # desde el principio de una palabra
    hits = []
    for i, (_, _, txt) in (del_tema(temas) if temas else ids()).items():
        ls = [(sum(bool(b.search(llano(l))) for b in buscados), l.strip()) for l in txt.split('\n')]
        ls = sorted((x for x in ls if x[0]), key=lambda x: -x[0])
        if ls:
            hits.append((sum(bool(b.search(llano(txt))) for b in buscados), len(ls), i, [l for _, l in ls]))
    dicho = ' o '.join(f'«{t}»' for t in textos)
    if not hits:
        print(f'Nada con {dicho}' + (f' en {", ".join(temas)}; prueba sin tema' if temas else '') +
              '. Busca texto literal: usa una raíz corta, un sinónimo o la palabra en inglés (varias secciones lo están).')
        return
    hits.sort(key=lambda h: (-h[0], -h[1]))
    usado, fuera = 0, 0
    for _, n, i, ls in hits:
        txt = f'{i} ({n})\n' + '\n'.join('  ' + (l if len(l) <= 260 else l[:260] + '…') for l in ls[:2])
        if fuera or usado + len(txt.encode()) > LIMITE_BUSCAR:
            fuera += 1
            continue
        print(txt)
        usado += len(txt.encode()) + 1
    print(f'\n{len(hits)} secciones con {dicho}' + (f'; faltan {fuera}, las que menos coinciden: acota con un tema o un texto más concreto' if fuera else '') + f'. Leer entera: {YO} ver <id>')


def cmd_temas():
    asig, _ = asignar()
    for t, d in TEMAS.items():
        n = sum(len(txt.split()) for f in {f for (f, _) in asig}
                for (tt, txt) in secciones(f) if t in asig.get((f, tt), []))
        print(f'{t:17s} {n:6d} palabras  {d}')
    print(f'\nResumen: {YO} <tema> [<tema>…]')


def citas(txt):
    return [c.strip() for g in re.findall(r'\[([^\]\n]+)\]', txt) for c in g.split(',')]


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
    todos = ids()
    for t in TEMAS:
        r = RESUMENES / f'{t}.md'
        if not r.exists():
            print(f'SIN RESUMEN  global/resumenes/{t}.md'); malos += 1
            continue
        txt = r.read_text()
        if len(txt.encode()) > LIMITE_RESUMEN:
            print(f'RESUMEN LARGO  {t}: {len(txt.encode())} bytes, máximo {LIMITE_RESUMEN}'); malos += 1
        for c in citas(txt):
            if c not in todos:
                print(f'CITA ROTA  {c} en global/resumenes/{t}.md'); malos += 1
    if len(BASE.read_text().encode()) > LIMITE_BASE:
        print(f'BASE LARGA  global/base.md, máximo {LIMITE_BASE} bytes'); malos += 1
    articulos = {l.split('\t')[0] for l in (H / 'nng/index.tsv').read_text().splitlines()}
    for g, txt in guias().items():
        if len(txt.encode()) > LIMITE_GUIA:
            print(f'GUÍA LARGA  {g}: {len(txt.encode())} bytes, máximo {LIMITE_GUIA}'); malos += 1
        for c in citas(txt):
            if c not in todos:
                print(f'CITA ROTA  {c} en global/guias.md § {g}'); malos += 1
        m = re.search(r'^- \*\*Consulta:\*\* (.+)\.$', txt, re.M)
        for s in re.findall(r'`([^`]+)`', m[1]) if m else ['(falta la línea «Consulta»)']:
            # hig/ y m3/ no se publican: solo se comprueban donde están descargados.
            if (H / s.split('/')[0]).is_dir() and not (H / f'{s}.md').exists() if '/' in s else s not in articulos:
                print(f'CONSULTA ROTA  {s} en global/guias.md § {g}'); malos += 1
        m = re.search(r'^- \*\*Temas:\*\* (.+)\.$', txt, re.M)
        for t in m[1].split(', ') if m else ['(falta la línea «Temas»)']:
            if t not in TEMAS:
                print(f'TEMA DESCONOCIDO  {t} en global/guias.md § {g}'); malos += 1
    print('Sin huecos.' if not malos else f'{malos} problemas.')
    return malos


def cmd_todo(temas):
    comprobar_temas(temas)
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
    print(f'{len(bloques)} secciones, {pal} palabras, {len(partes)} partes:')
    for r in rutas:
        print(f'  {r}')


if __name__ == '__main__':
    a = sys.argv[1:]
    con_temas = {'indice': cmd_indice, 'todo': cmd_todo, 'ver': cmd_ver}
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
    elif a[0] == 'temas':
        cmd_temas()
    elif a[0] == 'guia':
        cmd_guia([sin_acentos(g) for g in a[1:]])
    elif a[0] == 'huecos':
        sys.exit(1 if cmd_huecos() else 0)
    elif a[0] in con_temas or a[0] == 'buscar':
        if len(a) < 2:
            sys.exit(f'Falta qué {a[0]}. Ayuda: {YO} --help')
        cmd_buscar(a[1:]) if a[0] == 'buscar' else con_temas[a[0]](a[1:])
    else:
        cmd_resumen(a)
