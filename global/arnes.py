#!/usr/bin/env python3
"""Arnés de diseño: que ninguna decisión de diseño se responda sin leer nada.

  arnes.py aviso      hook UserPromptSubmit: reconoce el encargo y dice qué leer antes de responder
  arnes.py historial  clasifica los mensajes ya escritos, para ver qué se escapa y qué sobra
  arnes.py comprobar  hook Stop: mira en la transcripción si se leyó; si no, devuelve el turno una vez

Tipos: «decision» (qué pondrías, cómo transmitir, valora…), «opinion» (el usuario propone algo y pregunta qué opinas),
«ux» (pasada de UX), «web» (web o app entera), «seccion» (hero o sección nueva), «pieza» (construir un componente) y «quiza» (en un proyecto con interfaz, habla de diseño sin
encajar en lo anterior: decide el agente). Al terminar solo se comprueban «decision» y «opinion».
Los patrones salen de mensajes reales, con sus erratas; al cambiarlos, volver a pasar `arnes.py historial`.
Ante cualquier fallo no hace nada: nunca debe bloquear una sesión por un error propio.
"""
import json, os, pathlib, re, sys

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
    if not t:
        return
    docs = documentos(cwd)
    brief = ('lee entero el documento de estrategia que toque (' + ', '.join(docs) + ')') if docs else \
        'busca el brief o la estrategia del proyecto; si no hay, saca público y objetivo de la web y dilo'
    if t == 'decision':
        m = (f'[ARNÉS] Parece una decisión de diseño. Antes de recomendar nada, invoca la skill investigar y sigue sus pasos: '
             f'(0) si hay una duda que cambiaría la recomendación y no puedes averiguarla, pregúntala antes de buscar (de 0 a 3, juntas); lo demás, asúmelo; '
             f'(1) {brief}, mira la página real de hoy y qué se probó antes; '
             f'(2) NN/g con la skill nng y, si toca un componente, un patrón o el móvil, HIG, Material y GOV.UK con normas; '
             f'(3) referentes capturados y mirados; (4) di cómo se suele solucionar, qué recomiendan las guías, referencias con '
             f'enlace y qué recomiendas para este proyecto. Si trae su propia lista de lo que quiere poner, contesta pieza por '
             f'pieza y busca quién tuvo el mismo problema, aunque sea de otro sector. En una app, lee HIG y Material 3. '
             f'Si ya se decidió o se investigó, se investiga igual: el usuario pregunta porque quiere que se mire otra vez, y lo '
             f'decidido es contexto con fecha, no la respuesta. Si piden mejorar la UX de una pantalla entera, el método es ux-craft, con esta misma información delante.')
    elif t == 'opinion':
        m = (f'[ARNÉS] El usuario propone o pregunta por algo de diseño y quiere tu juicio, no que le des la razón. Antes de '
             f'opinar: {brief} (si no lo has leído ya), mira la página real y consulta la evidencia con la skill nng. Si la '
             f'decisión pesa (una sección, un patrón, algo que se repite en toda la web), sigue la skill investigar con '
             f'referentes; si es un ajuste menor, basta con lo anterior. Lo decidido antes es contexto, no la respuesta. Di si estás de acuerdo, por qué y qué harías.')
    elif t in ('web', 'seccion'):
        m = (f'[ARNÉS] Parece el encargo de una web, una hero o una sección. El usuario quiere la investigación, no que la '
             f'construyas: qué hay que poner en este sector y por qué, qué dice NN/g y capturas de referentes. Invoca la skill '
             f'investigar: (1) {brief}, y si queda una duda que cambiaría la recomendación, pregúntala antes de buscar (de 0 a 3, '
             f'juntas; lo demás, asúmelo); (2) 6-8 webs del sector capturadas y contadas; (3) NN/g y, si busca que contacten o '
             f'compren, los temas conversion y prueba-social; (4) entrega el informe con las capturas a la vista y no escribas '
             f'código. Construye solo si dice «sin investigar» o «constrúyela directamente», si ya vio el informe, o si es '
             f'mover o retocar algo que ya existe.')
    elif t == 'quiza':
        m = ('[ARNÉS] Si este mensaje pide decidir algo de diseño, contenido o textos, usa la skill investigar antes de '
             'recomendar o de construir. Si es una orden concreta, una duda técnica o de funcionamiento, sigue sin más.')
    elif t == 'ux':
        m = (f'[UX] Este mensaje pide trabajo de UI/UX. Antes de leer el código o sacar capturas: (1) {brief}; (2) junta los '
             f'consejos con python3 {AQUI}/global/tema.py <temas> (siempre claridad y slop; el del producto: captación → '
             f'conversion, tienda → tiendas, panel → paneles, app → apps; y los de lo que se toca; lista con tema.py temas) y '
             f'lee cada parte entera con Read; (3) invoca la skill ux-craft y sigue su «Pasada de UX completa». '
             f'En la respuesta, di qué temas y skills usaste.')
    else:
        m = (f'[ARNÉS] Parece un encargo de construir una pieza de interfaz. Antes de escribir código: (1) {brief}; '
             f'(2) decide si es la pieza correcta y en qué sitios hace falta de verdad: donde ya hay una etiqueta '
             f'visible o no aporta nada, no se pone y se dice; (3) mira si hay ficha en {AQUI}/investigar/fichas/; si no la hay, busca la pieza en nng y normas y sigue el '
             f'apartado «Construir una pieza» de la skill investigar. Usa los componentes y tokens que ya hay, pero no te saltes los pasos 2 y 3. '
             f'No hace falta para un cambio trivial.')
    if t != 'quiza':
        m += ' Si el mensaje no va de diseño, ignora este aviso.'
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': m}}, ensure_ascii=False))


def transcripcion(ruta):
    """(turnos, herramientas de toda la sesión). Cada turno: mensaje del usuario, sus herramientas y el último texto."""
    turnos, todas = [{'msg': '', 'tools': [], 'texto': ''}], []
    with open(ruta, encoding='utf-8', errors='replace') as fh:
        for linea in fh:
            try:
                o = json.loads(linea)
            except ValueError:
                continue
            if o.get('isSidechain') or o.get('isCompactSummary') or 'This session is being continued from a previous' in linea[:3000]:
                continue  # el resumen de una conversación compactada no es un mensaje del usuario
            c = (o.get('message') or {}).get('content')
            if o.get('type') == 'user' and not o.get('isMeta'):
                if isinstance(c, list):
                    if any(b.get('type') == 'tool_result' for b in c if isinstance(b, dict)):
                        continue
                    c = ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
                c = re.sub(r'<system-reminder>.*?</system-reminder>', '', c or '', flags=re.S).strip()
                if c:  # un aviso automático o un comando abre turno, pero no pide decidir nada
                    turnos.append({'msg': '' if c.startswith('<') else c, 'tools': [], 'texto': ''})
            elif o.get('type') == 'assistant' and isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get('type') == 'tool_use':
                        x = f"{b.get('name')} {json.dumps(b.get('input'), ensure_ascii=False)}"
                        todas.append(x)
                        turnos[-1]['tools'].append(x)
                    elif isinstance(b, dict) and b.get('type') == 'text' and b.get('text', '').strip():
                        turnos[-1]['texto'] = b['text']
    return turnos, todas


def pregunta_previa(t):
    """El turno cierra con las preguntas de «Preguntar antes de empezar»: skill cargada, nada investigado y una pregunta."""
    u = '\n'.join(t['tools'])
    return ('"skill": "investigar"' in u and not re.search(r'WebSearch|capture\.mjs|apps\.py', u)
            and bool(re.search(r'¿[^?]{8,}\?', t['texto'])))


def comprobar(e):
    if e.get('stop_hook_active'):
        return  # ya se devolvió una vez: no insistir
    if not raiz_de(e.get('cwd') or '.'):
        return  # carpeta personal o ~/.claude: no hay proyecto que mirar
    turnos, sesion = transcripcion(e['transcript_path'])
    ui, turno, piden = con_interfaz(e.get('cwd') or '.'), turnos[-1], ('decision', 'opinion', 'web', 'seccion')
    t = tipo(turno['msg'], ui)
    if t not in piden and turno['msg'] and len(turnos) > 1 and pregunta_previa(turnos[-2]):
        t = tipo(turnos[-2]['msg'], ui)  # contesta a las preguntas: el encargo es el del mensaje anterior
    if t not in piden or pregunta_previa(turno):
        return
    s, u = '\n'.join(sesion), '\n'.join(turno['tools'])
    falta = []
    docs = documentos(e.get('cwd') or '.')
    if docs and not any(pathlib.Path(d).name in s for d in docs):
        falta.append('leer la estrategia del proyecto (' + ', '.join(docs) + ')')
    nng = re.search(r'nng/(fichas|index|temas|scripts)|fichas/|index\.tsv|nngroup\.com|leer\.py', u)
    if t != 'opinion':
        if not nng:
            falta.append('consultar NN/g (skill nng: fichas e índice local)')
        if not (re.search(r'capture\.mjs|apps\.py', u) and re.search(r'^Read .*\.(png|jpe?g|webp)"', u, re.M)):
            falta.append('capturar referentes con capture.mjs y mirarlos con Read')
    elif not (nng or 'capture.mjs' in u or re.search(r'skills/(hig|m3|govuk|normas|vendor/emil)|"skill": "(normas|investigar|ux-craft)"|claude-temas/', u)):
        falta.append('consultar NN/g, normas o referentes')
    if falta:
        print(json.dumps({'decision': 'block', 'reason':
              '[ARNÉS] Has cerrado una decisión de diseño sin: ' + '; '.join(falta) + '. Hazlo ahora y escribe otra vez la '
              'respuesta completa, porque el usuario leerá solo la última. Que ya esté decidido, implementado o estudiado no es '
              'motivo para saltártelo. Solo si el mensaje no pedía decidir nada de diseño, o estabas haciendo una pregunta '
              'imprescindible al usuario, repite tu respuesta tal cual y termina, sin mencionar este aviso.'},
              ensure_ascii=False))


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
        {'aviso': aviso, 'comprobar': comprobar}[sys.argv[1]](json.load(sys.stdin))
    except Exception:  # noqa: BLE001
        pass
