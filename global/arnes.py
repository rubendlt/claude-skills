#!/usr/bin/env python3
"""Avisos de diseño: recuerdan qué skill usar, sin bloquear la respuesta.

  arnes.py aviso      hook UserPromptSubmit: reconoce el encargo y dice qué leer antes de responder
  arnes.py historial  clasifica los mensajes ya escritos, para ver qué se escapa y qué sobra
  arnes.py comprobar  hook Stop: pone al día en segundo plano las capturas compartidas (.shots/) que hayan cambiado
  arnes.py capturas   hook PreToolUse: si el agente va a sacar sus propias capturas del proyecto, le enseña las que hay

Tipos: «decision» (qué pondrías, cómo transmitir, valora…), «opinion» (el usuario propone algo y pregunta qué opinas),
«ux» (pasada de UX), «web» (web o app entera), «seccion» (hero o sección nueva), «pieza» (construir un componente) y «quiza» (habla de diseño sin
encajar en lo anterior: no se avisa, solo sirve para `historial`).
Los patrones salen de mensajes reales, con sus erratas; al cambiarlos, volver a pasar `arnes.py historial`.
Ante cualquier fallo no hace nada: nunca debe bloquear una sesión por un error propio.
"""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile

SIN = re.compile(r'sin investigar|sin leer nada|r[aá]pid[oa]\b|--rapido|de memoria', re.I)
# Trabajo técnico o sobre el propio agente: no es una decisión de diseño aunque nombre una web o una tabla.
TECNICO = re.compile(
    r'\b(hooks?|harness|arn[eé]s|claude|bugs?|supabase|firebase|firestore|sql|postgres|migraci[oó]n|'
    r'deploy\w*|despl[ei]e?g\w*|vercel|git|github|commit\w*|merge\w*|pr|rama|api|endpoint|typescript|tsc|eslint|tests?|godot|'
    r'dominio|dns|hosting|servidor|backend|librer[ií]a|dependencias?|seo|seguridad|rendimi\w+|localhost|puerto|script)\b', re.I)
SOBRE_EL_AGENTE = re.compile(r'\b(skills?|agentes?)\b', re.I)
LUGAR = (r'secc?i[oó]?n(es)?|hero|home|landing|webs?|p[aá]ginas?|pantallas?|bot[oó]n(es)?|cta|formularios?|modal(es)?|'
         r'tooltips?|men[uú]s?|tablas?|dashboards?|panel(es)?|cards?|tarjetas?|footer|header|cabecera|navbar|sidebar|'
         r'popovers?|toasts?|dropdowns?|buscador|filtros?|onboarding|paywall|carrito|checkout|ficha|cat[aá]logo|banner|'
         r'testimonios|precios|faq|acorde[oó]n|pesta[nñ]as|tabs|titular|bandeja|listas?|iconos?|logos?|im[aá]gen(es)?|fotos?|textos?|colores|'
         r'tama[nñ]os?|espaciados?|c[oó]mod[oa]s?|fricci[oó]n|dise[nñ]o|layout|app|interfaz|flujo|inicio|perfil')
DISENO = re.compile(rf'\b({LUGAR})\b', re.I)
PONDRIA = r'p(?=\w*n)(?=\w*d)\w{2,6}r[ií]a'  # pondria, podnria, poidnria…; no «podria»
PREGUNTA = re.compile(
    r'\b(qu[eé]|q|k)\s+(\w+\s+){0,2}?(' + PONDRIA + r'|pongo|poner|har[ií]as|hago|meter|meto|cambiar[ií]as|quitar[ií]as|'
    r'a[nñ]adir|recom|mejorar|ense[nñ]ar|mostrar|falta|sobra)|'
    r'\bc[oó]mo\s+(\w+\s+){0,3}(har[ií]as|mejor|transmit|enfoc|plante|deber[ií]a|organiz|ense[nñ]|' + PONDRIA + r')|'
    r'\bc[oó]mo\s+(\w+\s+){0,3}?(suelen?|hacen|resuelven|solucionan|lo hace)\b|\b(qu[eé]|q)\s+(se\s+(suele|recomienda)|es\s+mejor)|'
    r'\bcu[aá]l(es)?\b.*\b(mejor|elegir|prefier|usar)|\b(recomi[eé]nda|recomiendas|acons[eé]ja)\w*|'
    r'(^|[.,;¿]\s*|\by\s+)' + PONDRIA + r's\b|'
    r'\b(valora\w*|investiga\w*|refe?re?ncias?|nng|ponle una nota|dale una nota)\b', re.I)
OPINION = re.compile(r'\b(q|qu[eé])\s+(te\s+)?(opina\w*|parece)|\b(op[ií]na\w*|crees)\b|\b(est[aá] bien|buena idea|vale la pena|'
                     r'merece la pena|tiene sentido|me recomiendas)\b', re.I)
TRANSMITIR = re.compile(r'\btransmit|\bque (parezca|se sienta|se vea|d[eé] (confianza|sensaci))', re.I)
UX = re.compile(
    r'\b(ux|ui)\b|usabilidad|interfaz|microinterac|animaci|transici|hover|f[aá]cil de usar|experiencia de usuario|'
    r'\b(mejora|revisa|pule|pulir)\w*\s+(la |el |esta |este |las |los )?(pantalla|dise[nñ]o|formulario|panel|vista)', re.I)
WEB_ENTERA = re.compile(
    r'\b(haz|hazme|hagas|hacer|crea|cr[eé]ame|dise[nñ]a|dise[nñ]ame|monta)\s+(me\s+)?(una?|la|otra?)\s+(nueva\s+)?'
    r'(web|landing|p[aá]gina web|app)\b(?!\s+(x\d|m[aá]s))', re.I)
# Trae su idea de qué poner y espera que se contraste: «quiero poner X arriba», «yo pondria Y, es importante».
IDEA = re.compile(
    r'\bquiero\s+(poner|meter|ense[nñ]ar|mostrar|destacar)\b|(^|[.,;¿]\s*|\by\s+|\b(yo|en \w+ \w+)\s+)(tambi[eé]n\s+)?' + PONDRIA + r'\b|'
    r'\bquiero\s+(hacer|dise[nñ]ar|plantear)\b.*\b(pantalla|inicio|home|perfil)\b', re.I)
SECCION = re.compile(
    r'\b(haz|hazme|hacer|crea|cr[eé]ame|a[nñ][aá]de|a[nñ]adir|pon|monta|dise[nñ]a|quiero|necesito)\s+(una?|otra|la|nueva)\s+'
    r'(nueva\s+|versi[oó]n\s+de\s+(la\s+)?)?(hero|secc?i[oó]?n|home|portada)\b(?!\s+(un poco\s+)?m[aá]s)|\b(rehacer|rehaz|redise[nñ]\w+)\s+(la|esta)\s+'
    r'(hero|secc?i[oó]?n|home|portada)\b', re.I)
# Construir algo nuevo: verbo + artículo indefinido + pieza («hazme un tooltip»), o rehacer una zona entera.
CONSTRUIR = re.compile(
    r'\b(haz|hazme|hacer|crea|cr[eé]ame|a[nñ][aá]de(me)?|a[nñ]adir|pon|ponme|mete|monta|construye|dise[nñ]a|implementa|quiero|'
    r'necesito)\s+(un|una|otro|otra)\s+(\w+\s+){0,2}(' + LUGAR + r')\b|\b(rehacer|rehaz|redise[nñ]\w+)\b', re.I)

ESTRATEGIA = re.compile(r'(estrateg|brief|(?<!re)visi[oó]n|posicionamiento|marca|brand|strategy|audiencia|buyer|propuesta)', re.I)
NO_ENTRAR = {'node_modules', '.git', '.next', 'dist', 'build', '.shots', '.expo', 'vendor', 'public', 'src'}
AQUI = '~/.claude/skills'


def tipo(p, interfaz=False):
    """interfaz: si se está en un proyecto con interfaz. Fuera de uno solo cuentan los encargos claros."""
    p = p.strip()
    if not p or p.startswith(('/', '<', '!')) or SIN.search(p):
        return None
    ux, lugar = UX.search(p), DISENO.search(p)
    imagen = '[Image' in p
    if WEB_ENTERA.search(p) and not re.search(r'\b(arregla|error|bug)', p, re.I):
        return 'web'
    # Una palabra técnica suelta («no hagas deploy») no convierte en técnico un encargo que habla sobre todo de diseño.
    if TECNICO.search(p) and not ux and len({m.group(0).lower() for m in DISENO.finditer(p)}) < 3:
        return None
    if SOBRE_EL_AGENTE.search(p) and not interfaz:
        return None
    if (lugar or ux or imagen) and PREGUNTA.search(p) or lugar and TRANSMITIR.search(p):
        return 'decision'
    if lugar and IDEA.search(p):
        return 'decision'
    if (lugar or ux or imagen) and OPINION.search(p):
        return 'opinion'
    if ux and re.search(r'\b(mejora|revisa|rehac|pul[ei]|haz|vamos a)', p, re.I):
        return 'ux'
    if SECCION.search(p):
        return 'seccion'
    if CONSTRUIR.search(p) and lugar:
        return 'pieza'
    if interfaz and (lugar or ux or imagen or PREGUNTA.search(p) or OPINION.search(p)):
        return 'quiza'
    return None


def raiz_de(cwd):
    """Raíz del proyecto, o None en la carpeta personal o en ~/.claude."""
    r, casa = pathlib.Path(cwd).resolve(), pathlib.Path.home()
    if r == casa or r in casa.parents or (casa / '.claude') in (r, *r.parents):
        return None
    for d in (r, *r.parents):
        if d == casa:
            break
        if (d / '.git').exists() or (d / 'CLAUDE.md').exists():
            return d
    return r


def con_interfaz(cwd):
    r = raiz_de(cwd)
    if not r:
        return False
    for pk in [r / 'package.json', *r.glob('*/package.json'), *r.glob('*/*/package.json')]:
        if 'node_modules' in pk.parts:
            continue
        try:
            if re.search(r'"(react|next|vite|expo|astro|vue|svelte)"\s*:', pk.read_text()):
                return True
        except OSError:
            pass
    return (r / 'index.html').exists() or (r / 'sections').is_dir()


def documentos(cwd):
    """Documentos de estrategia del proyecto (hasta 3 niveles)."""
    raiz = raiz_de(cwd)
    if not raiz:
        return []
    out = []
    for base, dirs, files in os.walk(raiz):
        rel = pathlib.Path(base).relative_to(raiz)
        dirs[:] = [] if len(rel.parts) >= 2 else [d for d in dirs if d not in NO_ENTRAR and not d.startswith('.')]
        out += [str(rel / f) for f in files if f.endswith('.md') and ESTRATEGIA.search(f)]
    return sorted(out)[:6]


def aviso(e):
    cwd = e.get('cwd') or '.'
    t = tipo(e.get('prompt') or '', con_interfaz(cwd))
    if t in (None, 'quiza'):
        return
    docs = documentos(cwd)
    brief = ('el documento de estrategia que toque, entero (' + ', '.join(docs) + ')') if docs else \
        'el brief o la estrategia del proyecto; si no hay, el público y el objetivo que se saquen de la web, diciéndolo'
    if t == 'decision':
        m = (f'[ARNÉS] Parece una decisión de diseño. Al usuario le gusta que se investigue antes de recomendar (skill investigar), '
             f'aunque ya se decidiera o se investigara, y que se parta de esto: {brief}. Para mejorar una pantalla entera, prefiere ux-craft.')
    elif t == 'opinion':
        m = (f'[ARNÉS] El usuario quiere tu juicio sobre algo de diseño, no que le des la razón. Le sirve una opinión que '
             f'parta de esto: {brief}; de la página real y de la skill nng, o de investigar si la decisión pesa. Quiere saber si estás de acuerdo, por qué y qué harías.')
    elif t in ('web', 'seccion'):
        m = (f'[ARNÉS] Parece el encargo de una web, una hero o una sección. El usuario suele querer primero la investigación, no el código: '
             f'el informe de la skill investigar, partiendo de esto: {brief}. Se construye si dice «sin investigar» o «constrúyela '
             f'directamente», si ya vio el informe, o si es retocar algo que existe.')
    elif t == 'ux':
        m = (f'[UX] Parece trabajo de UI/UX. El usuario lo suele hacer con la skill ux-craft, que dice qué temas de tema.py leer, partiendo de esto: {brief}. '
             f'Le gusta saber en la respuesta qué temas y skills usaste.')
    else:
        m = (f'[ARNÉS] Parece un encargo de construir una pieza de interfaz. El usuario suele seguir {AQUI}/investigar/references/pieza.md, '
             f'partiendo de esto: {brief}. Lo que no haya dicho de cómo responde al usarla '
             f'(pulsar fuera, recargar a medias, borrar) lo decide él: skill comportamiento antes de programar. No hace falta para un cambio trivial.')
    m += ' Si el mensaje no va de diseño, ignora este aviso.'
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': m}}, ensure_ascii=False))


SHOTS = pathlib.Path(__file__).resolve().parent.parent / 'capturas/scripts/shots.mjs'


def con_capturas(cwd):
    """Carpetas con shots.config.json: la de trabajo o una de arriba y, si no, las que cuelgan de ella (monorepos)."""
    c = pathlib.Path(cwd).resolve()
    for d in (c, *c.parents):
        if (d / 'shots.config.json').is_file():
            return [d]
        if (d / '.git').exists() or d == pathlib.Path.home():
            break
    if c == pathlib.Path.home() or not raiz_de(cwd):
        return []
    return sorted({f.parent for p in ('*/shots.config.json', '*/*/shots.config.json') for f in c.glob(p) if 'node_modules' not in f.parts})


def refrescar(e):
    """Rehace en segundo plano las capturas de lo que haya cambiado. Solo si el servidor del proyecto ya está abierto."""
    node = shutil.which('node')
    for d in con_capturas(e.get('cwd') or '.') if node else []:
        if (d / '.shots').is_dir():
            with open(d / '.shots/.auto.log', 'w') as log:
                subprocess.Popen([node, str(SHOTS), '--auto'], cwd=d, stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)


def capturas(e):
    """Una vez por sesión: antes de un script propio de capturas del proyecto, decir cuáles hay ya hechas."""
    i = e.get('tool_input') or {}
    x, ruta = f"{i.get('command', '')}\n{i.get('content', '')}", i.get('file_path', '')
    if (not re.search(r'\.screenshot\(|playwright\s+screenshot|--screenshot', x) or not re.search(r'localhost|127\.0\.0\.1|baseURL', x)
            or re.search(r'(shots|variantes)\.mjs', x) or re.search(r'(^|/)(e2e|tests?)/|\.(spec|test)\.', ruta)):
        return
    cwd = e.get('cwd') or '.'
    if m := re.search(r'\bcd\s+["\']?([^\s"\';&|]+)', i.get('command', '')):
        otro = pathlib.Path(cwd, os.path.expanduser(m[1]))
        cwd = str(otro) if otro.is_dir() else cwd
    ds = con_capturas(cwd)
    if not ds and not (raiz_de(cwd) and con_interfaz(cwd)):
        return
    marca = pathlib.Path(tempfile.gettempdir()) / f"arnes-capturas-{re.sub(r'[^A-Za-z0-9-]', '', str(e.get('session_id')))}"
    if marca.exists():
        return
    marca.touch()
    if ds:
        hay = []
        for d in ds:
            r = subprocess.run(['node', str(SHOTS), '--status', '--all'], cwd=d, capture_output=True, text=True, timeout=8)
            hay.append(f'{d}:\n{r.stdout.strip()}')
        que = ('Este proyecto ya tiene capturas compartidas por todos los agentes:\n' + '\n'.join(hay) + '\nLee con Read las que estén al '
               f'día. Si la que necesitas está vieja o falta: `node {SHOTS} <pagina> [--vp …]`, que sustituye la anterior y sirve a los '
               f'demás. Para un estado (menú abierto, error) o un antes y después, variantes.mjs de la skill capturas.')
    else:
        que = ('Este proyecto no tiene capturas compartidas. Prepáralas con '
               '~/.claude/skills/capturas/references/init.md, para que este agente y los siguientes usen las mismas.')
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny', 'permissionDecisionReason':
          f'[CAPTURAS] {que} Si de verdad necesitas algo que esto no cubre, repite la orden: no se volverá a parar.'}}, ensure_ascii=False))


def historial():
    import collections
    vistos, r = set(), collections.defaultdict(list)
    for f in (pathlib.Path.home() / '.claude/projects').glob('*/*.jsonl'):
        cwd = None
        for l in open(f, encoding='utf-8', errors='replace'):
            if '"type":"user"' not in l:
                continue
            try:
                o = json.loads(l)
            except ValueError:
                continue
            c = (o.get('message') or {}).get('content')
            if isinstance(c, list):
                c = ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
            if o.get('isMeta') or o.get('isSidechain') or not isinstance(c, str):
                continue
            c = ' '.join(c.split())
            if not c or c in vistos or len(c) > 600 or 'Es una prueba' in c:
                continue
            vistos.add(c)
            if o.get('cwd') != cwd:
                cwd = o.get('cwd')
                ui = bool(cwd) and pathlib.Path(cwd).exists() and con_interfaz(cwd)
            r[tipo(c, ui) or 'nada'].append(c[:200])
    for k in ('decision', 'opinion', 'ux', 'pieza', 'quiza', 'nada'):
        print(f'\n##### {k}: {len(r[k])}')
        print('\n'.join(r[k]))


if __name__ == '__main__':
    if sys.argv[1:] == ['historial']:
        sys.exit(historial())
    try:
        entrada = json.load(sys.stdin)
        {'aviso': aviso, 'comprobar': refrescar, 'capturas': capturas}[sys.argv[1]](entrada)
    except Exception:  # noqa: BLE001
        pass
