#!/usr/bin/env python3
"""Avisos de diseño: recuerdan qué skill usar, sin bloquear la respuesta.

  arnes.py aviso      hook UserPromptSubmit: reconoce el encargo y dice qué leer antes de responder
  arnes.py archivo    hook PostToolUse: lo mismo si el agente edita un archivo de interfaz sin que el mensaje hablara de diseño
  arnes.py olvidar    hook SessionStart (compact): al resumirse la conversación, la base y las guías se vuelven a entregar
  arnes.py historial  clasifica los mensajes ya escritos, para ver qué se escapa y qué sobra
  arnes.py comprobar  hook Stop: pone al día en segundo plano las capturas compartidas (.shots/) que hayan cambiado
  arnes.py capturas   hook PreToolUse: si el agente va a sacar sus propias capturas del proyecto, le enseña las que hay

La base (base.md) y la guía de la pantalla (guias.md) llegan escritas, una vez por sesión: así no depende de que el agente las abra.

Tipos: «negocio» (competencia, mercado, viabilidad, brief), «decision» (qué pondrías, cómo transmitir, valora…), «opinion» (el usuario propone algo y pregunta qué opinas),
«retoque» (algo ya hecho no le convence), «ux» (pasada de UX), «web» (web o app entera), «seccion» (pantalla, hero o sección nueva), «pieza» (construir un componente) y «quiza» (habla de diseño sin
encajar en lo anterior: solo recibe la base y la guía).
Los patrones salen de mensajes reales, con sus erratas; al cambiarlos, volver a pasar `arnes.py historial`.
Ante cualquier fallo no hace nada: nunca debe bloquear una sesión por un error propio.
"""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tema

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
         r'tiendas?|registro|login|ajustes|suscripci[oó]n|tama[nñ]os?|espaciados?|c[oó]mod[oa]s?|fricci[oó]n|dise[nñ]o|layout|app|interfaz|flujo|inicio|perfil')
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
    r'(web|landing|p[aá]gina web|app|tienda|ecommerce)\b(?!\s+(x\d|m[aá]s))', re.I)
# Trae su idea de qué poner y espera que se contraste: «quiero poner X arriba», «yo pondria Y, es importante».
IDEA = re.compile(
    r'\bquiero\s+(poner|meter|ense[nñ]ar|mostrar|destacar)\b|(^|[.,;¿]\s*|\by\s+|\b(yo|en \w+ \w+)\s+)(tambi[eé]n\s+)?' + PONDRIA + r'\b|'
    r'\bquiero\s+(hacer|dise[nñ]ar|plantear)\b.*\b(pantalla|inicio|home|perfil)\b', re.I)
SECCION = re.compile(
    r'\b(haz|hazme|hacer|crea|cr[eé]ame|a[nñ][aá]de|a[nñ]adir|pon|monta|dise[nñ]a|quiero|necesito)\s+(una?|otra|la|nueva)\s+'
    r'(nueva\s+|versi[oó]n\s+de\s+(la\s+)?)?(hero|secc?i[oó]?n|home|portada)\b(?!\s+(un poco\s+)?m[aá]s)|\b(rehacer|rehaz|redise[nñ]\w+)\s+(la|esta)\s+'
    r'(hero|secc?i[oó]?n|home|portada)\b', re.I)
# Una pantalla nueva con nombre: «haz la pantalla de pedidos», «quiero hacer el onboarding». No un retoque («haz la tabla más ancha»).
PANTALLA = re.compile(
    r'\b(haz|hazme|hagas|hacer|crea|cr[eé]ame|a[nñ][aá]de(me)?|monta|dise[nñ]a|dise[nñ]ame|construye|implementa|plantea|rehacer|rehaz|redise[nñ]\w+)\s+'
    r'(una?|otra|el|la|las|los|este|esta)\s+(nuev[oa]s?\s+)?(pantallas?|p[aá]ginas?|vistas?|onboarding|dashboard|panel|bandeja|ficha|carrito|checkout|'
    r'login|registro|paywall|cat[aá]logo|buscador|perfil|portfolio|blog|calendario|tienda|landing|ajustes|sobre nosotros|inicio)\b'
    r'(?!\s+(un poco\s+)?(m[aá]s|menos)\b)', re.I)
# Construir algo nuevo: verbo + artículo indefinido + pieza («hazme un tooltip»), o rehacer una zona entera.
CONSTRUIR = re.compile(
    r'\b(haz|hazme|hacer|crea|cr[eé]ame|a[nñ][aá]de(me)?|a[nñ]adir|pon|ponme|mete|monta|construye|dise[nñ]a|implementa|quiero|'
    r'necesito)\s+(un|una|otro|otra)\s+(\w+\s+){0,2}(' + LUGAR + r')\b|\b(rehacer|rehaz|redise[nñ]\w+)\b', re.I)

ESTRATEGIA = re.compile(r'(estrateg|brief|(?<!re)visi[oó]n|posicionamiento|marca|brand|strategy|audiencia|buyer|propuesta)', re.I)
NO_ENTRAR = {'node_modules', '.git', '.next', 'dist', 'build', '.shots', '.expo', 'vendor', 'public', 'src'}
AQUI = '~/.claude/skills'

# Cómo se nombra cada pantalla de guias.md, en un mensaje o en la ruta de un archivo.
GUIAS = {n: re.compile(rf'(?<![a-zá-ú])({r})(?![a-zá-ú])', re.I) for n, r in {
    'landing': r'landings?|heros?|home|portada|p[aá]ginas? de servicios?|web (para|de) (un|una|mi|empresa)|(haz|hazme|crea|dise[nñ]a) (una|la) web',
    'sobre-nosotros': r'sobre[- ]?nosotros|qui[eé]nes[- ]somos|about([- ]us)?',
    'contacto': r'contacto|contact([- ]us)?|pedir presupuesto',
    'formulario': r'formularios?|forms?|inputs?',
    'registro': r'registro|registrarse|login|log[- ]?in|sign[- ]?(in|up)|inici(o|ar) (de )?sesi[oó]n|contrase[nñ]as?',
    'onboarding': r'onboarding|primera sesi[oó]n|bienvenida|primer uso',
    'tienda': r'tiendas?|cat[aá]logos?|e-?commerce|shop|store|listado de productos',
    'ficha': r'fichas?( de producto)?|p[aá]gina de producto|product[- ]?(page|detail)|products?/\[\w+\]',
    'carrito': r'carritos?|cart|checkout|pasarela|p[aá]gina de pago|cesta',
    'precios': r'precios|planes|pricing|tarifas',
    'paywall': r'paywalls?|suscripci[oó]n(es)?|prueba gratis',
    'app': r'apps? m[oó]vil(es)?|app (de|para)|expo|react native|android|ios|tab ?bar|barra inferior',
    'panel': r'panel(es)?|admin|erp|crm|saas|back-?office|programa|sidebar|barra lateral',
    'tabla': r'tablas?|bandejas?|tables?|data-?table|inbox|filas?',
    'dashboard': r'dashboards?|gr[aá]fic[oa]s?|kpis?|m[eé]tricas|charts?',
    'buscador': r'buscador(es)?|b[uú]squedas?|search|filtros?|filters?',
    'ajustes': r'ajustes|settings|preferencias',
    'reserva': r'reservas?|reservar|citas?|calendarios?|agenda|bookings?|appointments?|disponibilidad',
    'comentarios': r'comentarios?|comments?|hilos?|threads?|mensajes',
    'avisos': r'notificacion(es)?|notifications?|centro de avisos',
    'portfolio': r'portfolios?|portafolio|porfolio|case[- ]stud(y|ies)',
    'ia': r'chat( [\wáéíóú]+){0,3} ia|chatbot|asistente|ia|copilot',
}.items()}
MAX_GUIAS = 3
# Un hook puede añadir hasta 10.000 caracteres; lo que pase de ahí, Claude Code lo guarda en un archivo y no lo enseña.
LIMITE_AVISO = 9500
ARCHIVO_UI = re.compile(r'\.(tsx|jsx|vue|svelte|astro|html|css|scss|liquid)$', re.I)
NO_UI = re.compile(r'(^|/)(tests?|__tests__|e2e|node_modules|emails?)/|\.(test|spec|stories)\.', re.I)


# Preguntas de negocio: se responden en texto con la skill investigar, sin base ni capturas.
NEGOCIO = re.compile(
    r'\b(competencia|competidor(es)?|brief(ing)?|nichos?|rentab\w+|viab\w+(?!\s+(t[eé]c|tenc))|modelo de negocio|idea de negocio|estudio de mercado|(hay|hueco (de|en el)) mercado|'
    r'clientes? potencial(es)?|cu[aá]nto (cobrar\w*|cobro)|a qui[eé]n (se lo )?vend\w+)\b', re.I)
# Si nombra dónde va algo en la pantalla, es diseño aunque hable de clientes o de nicho; no si pide la competencia, el mercado o un brief.
EN_PANTALLA = re.compile(r'\b(hero|secc?i[oó]?n|pantalla|bot[oó]n|formulario|tabla|cta)\b', re.I)
NEGOCIO_CLARO = re.compile(r'\b(competencia|competidor(es)?|brief(ing)?|mercado)\b', re.I)
NEGOCIO_PIDE = re.compile(r'\b(investig\w*|analiza\w*|estudia\w*|haz(me)?|hacer|crea|busca\w*|mira|crees|ves|opinas|es|hay|c[oó]mo|qu[eé]|q|cu[aá]nto|a qui[eé]n)\b', re.I)


# No le convence algo ya hecho: suele querer la causa y versiones, no un informe.
NO_CONVENCE = re.compile(r'\bno (me|nos) (est[aá]n? )?(gust\w*|ugta|conven?c\w*)|\bno queda (muy )?bien|\bqueda (muy )?mal\b|\bes muy mal[ao]\b', re.I)


def tipo(p, interfaz=False):
    """interfaz: si se está en un proyecto con interfaz. Fuera de uno solo cuentan los encargos claros."""
    p = p.strip()
    if not p or p.startswith(('/', '<', '!')) or SIN.search(p):
        return None
    if NEGOCIO.search(p) and NEGOCIO_PIDE.search(p) and '[Image' not in p and (NEGOCIO_CLARO.search(p) or not EN_PANTALLA.search(p)):
        return 'negocio'
    ux, lugar = UX.search(p), DISENO.search(p)
    imagen = '[Image' in p
    if WEB_ENTERA.search(p) and not re.search(r'\b(arregla|error|bug)', p, re.I):
        return 'web'
    # Una palabra técnica suelta («no hagas deploy») no convierte en técnico un encargo que habla sobre todo de diseño.
    if TECNICO.search(p) and not ux and len({m.group(0).lower() for m in DISENO.finditer(p)}) < 3:
        return None
    if SOBRE_EL_AGENTE.search(p) and not interfaz:
        return None
    if NO_CONVENCE.search(p) and (interfaz or lugar or ux or imagen):
        return 'retoque'
    if (lugar or ux or imagen) and PREGUNTA.search(p) or lugar and TRANSMITIR.search(p):
        return 'decision'
    if lugar and IDEA.search(p):
        return 'decision'
    if (lugar or ux or imagen) and OPINION.search(p):
        return 'opinion'
    if ux and re.search(r'\b(mejora|revisa|rehac|pul[ei]|haz|vamos a)', p, re.I):
        return 'ux'
    if SECCION.search(p) or PANTALLA.search(p):
        return 'seccion'
    if CONSTRUIR.search(p) and lugar:
        return 'pieza'
    if interfaz and (lugar or ux or imagen or PREGUNTA.search(p) or OPINION.search(p)):
        return 'quiza'
    return None


# Encargos de hacer algo que se ve, aunque no usen palabras de diseño («haz un blog», «the settings screen»). Solo decide si llega la base.
HACER = re.compile(r'\b(haz(me|lo|la)?|hagas|hacer|crea\w*|a[nñ]ad\w+|pon(me)?|monta\w*|construye\w*|dise[nñ]\w+|implementa\w*|quiero|necesito|'
                   r'build|make|create|add|design)\b', re.I)
SE_VE = re.compile(r'\b(front-?end|blog|portfolio|portafolio|calendario|agenda|reservas?|kanban|tablero|chat|comentarios?|notificacion(es)?|crud|'
                   r'arrastra\w*|subir (archivos|fotos|im[aá]genes)|mapa|galer[ií]a|404|screens?|pages?|buttons?|empty state|sidebar|forms?)\b', re.I)
SE_VE_MAL = re.compile(r'\bse ven? (muy )?(mal|raro|feo|cortad\w|peque\w+)|\bqueda (mal|raro|feo)', re.I)
# Lo que se instala, se prueba o se programa por detrás, aunque nombre algo que se ve.
POR_DETRAS = re.compile(r'\b(instala(r|me|lo|la)?|tests?|scripts?|renombra\w*|consulta|query|base de datos)\b', re.I)

# Palabras que deciden qué se entrega y se escriben mal a menudo («tineda», «chekout»).
CLAVE = ('tienda catalogo carrito checkout onboarding dashboard landing formulario registro ajustes paywall buscador filtros portada '
         'pantalla seccion interfaz pestañas notificaciones comentarios suscripcion precios contacto portfolio calendario').split()


BIEN_ESCRITAS = {'cortada', 'contacta', 'contacte', 'contacté', 'registra', 'registre', 'registró', 'comentarlo', 'comentaros'}


def a_un_error(a, b):
    """Si dos palabras se diferencian en una letra de más, de menos, cambiada o en dos vecinas al revés."""
    if abs(len(a) - len(b)) > 1:
        return False
    i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return a[i + 1:] == b[i:] or a[i:] == b[i + 1:] or a[i + 1:] == b[i + 1:] or a[i + 2:] == b[i + 2:] and a[i:i + 2] == b[i:i + 2][::-1]


def sin_erratas(p):
    """El mensaje con las palabras clave mal escritas corregidas. Si la palabra ya está bien o es corta, se deja."""
    def corrige(m):
        w = m[0].lower()
        return m[0] if w in CLAVE or w + 's' in CLAVE or w.rstrip('s') in CLAVE or w in BIEN_ESCRITAS else next((c for c in CLAVE if a_un_error(w, c)), m[0])
    return re.sub(r'[a-záéíóúñ]{6,}', corrige, p, flags=re.I)


def toca_diseno(p, interfaz):
    """Si el mensaje trata de diseño, aunque pida ir rápido o sin investigar: eso quita pasos, no la base."""
    p = SIN.sub(' ', p)
    t = tipo(p, interfaz)
    if t == 'negocio':
        return False
    if t and t != 'quiza':
        return True
    if t and (UX.search(p) or '[Image' in p):
        return True
    if TECNICO.search(p) or POR_DETRAS.search(p) or p.startswith(('/', '<', '!')):
        return False
    if t or not interfaz:
        return bool(t and DISENO.search(p)) or bool(HACER.search(p) and WEB_ENTERA.search(p))
    return bool(SE_VE_MAL.search(p) or HACER.search(p) and (SE_VE.search(p) or DISENO.search(p)))


def marca(e):
    quien = re.sub(r'[^A-Za-z0-9-]', '', f"{e.get('session_id')}-{e.get('agent_id') or 'principal'}")
    return pathlib.Path(tempfile.gettempdir()) / f'arnes-base-{quien}'


def entrega(e, texto, libre=LIMITE_AVISO):
    """La base y las guías que nombra el texto, sin repetir lo ya entregado a este agente en esta sesión."""
    m = marca(e)
    dadas = set(m.read_text().split()) if m.exists() else set()
    todas, piezas = tema.guias(), []
    if 'base' not in dadas:
        piezas.append(('base', tema.BASE.read_text().strip() + f'\n\nGuías por pantalla: {", ".join(todas)}. Si trabajas en una y no '
                       f'está aquí debajo: `{tema.YO} guia <nombre>`.'))
    tocan = [g for g, r in GUIAS.items() if r.search(texto) and g not in dadas]
    piezas += [(g, todas[g]) for g in tocan[:MAX_GUIAS]]
    out = []
    for nombre, txt in piezas:
        if len(txt) + 2 > libre:
            break
        out.append(txt)
        dadas.add(nombre)
        libre -= len(txt) + 2
    if out:
        m.write_text(' '.join(sorted(dadas)))
    return '\n\n'.join(out)


def responde(evento, texto):
    print(json.dumps({'hookSpecificOutput': {'hookEventName': evento, 'additionalContext': texto}}, ensure_ascii=False))


def archivo(e):
    ruta = (e.get('tool_input') or {}).get('file_path') or ''
    if not ARCHIVO_UI.search(ruta) or NO_UI.search(ruta):
        return
    if txt := entrega(e, ruta.removeprefix(str(e.get('cwd') or ''))):
        responde('PostToolUse', f'[BASE] Has tocado un archivo de interfaz. Si cambia lo que se ve o cómo responde, comprueba que cumple esto:\n\n{txt}')


def olvidar(e):
    sesion = marca(e).name.removesuffix('principal')
    for f in pathlib.Path(tempfile.gettempdir()).glob(f'{sesion}*'):
        f.unlink(missing_ok=True)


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
    p, cwd = sin_erratas(e.get('prompt') or ''), e.get('cwd') or '.'
    ui = con_interfaz(cwd)
    m = consejo(tipo(p, ui), cwd)
    if toca_diseno(p, ui) and (base := entrega(e, p, LIMITE_AVISO - len(m))):
        m += ('\n\n' if m else '') + base
    if m:
        responde('UserPromptSubmit', m)


def consejo(t, cwd):
    """Qué skill conviene y de qué documentos partir, según el tipo de encargo."""
    if t in (None, 'quiza'):
        return ''
    docs = documentos(cwd)
    brief = ('el documento de estrategia que toque, entero (' + ', '.join(docs) + ')') if docs else \
        'el brief o la estrategia del proyecto; si no hay, el público y el objetivo que se saquen de la web, diciéndolo'
    if t == 'negocio':
        return ('[ARNÉS] Parece una pregunta de negocio. El usuario quiere la skill investigar: respuesta en texto, honesta y con fuentes, partiendo '
                f'de lo que haya en el proyecto ({", ".join(docs) or "sin documentos de estrategia"}). Si en realidad pide diseñar algo, investigar-ui.')
    if t == 'decision':
        m = (f'[ARNÉS] Parece una decisión de diseño. Al usuario le gusta que se investigue antes de recomendar (skill investigar-ui), '
             f'aunque ya se decidiera o se investigara, y que se parta de esto: {brief}. Para mejorar una pantalla entera, prefiere ux-craft.')
    elif t == 'retoque':
        m = ('[ARNÉS] Parece que algo ya hecho no le convence. Si dice qué cambiar, le gusta que se haga directamente. Si no, mirar la pantalla, decir la '
             'causa probable y enseñar 2-3 versiones ahí mismo con la recomendada; si nombra una referencia, mirarla al detalle. Un informe suele sobrar.')
    elif t == 'opinion':
        m = (f'[ARNÉS] El usuario quiere tu juicio sobre algo de diseño, no que le des la razón. Le sirve una opinión que '
             f'parta de esto: {brief}; de la página real y de la skill nng, o de investigar-ui si la decisión pesa. Quiere saber si estás de acuerdo, por qué y qué harías.')
    elif t in ('web', 'seccion'):
        m = (f'[ARNÉS] Parece el encargo de una web, una pantalla o una sección. El usuario suele querer primero la investigación, no el código: '
             f'el informe de la skill investigar-ui, con capturas de referentes parecidos y lo que recomiendan NN/g, Apple, Material y GOV.UK, '
             f'partiendo de esto: {brief}. La guía de la pantalla dice qué comparar y qué consultar; la base se aplica al construir y no se debate. Se construye si dice «sin investigar» o «constrúyela '
             f'directamente», si ya vio el informe, o si es retocar algo que existe.')
    elif t == 'ux':
        m = (f'[UX] Parece trabajo de UI/UX. El usuario lo suele hacer con la skill ux-craft, que dice qué temas de tema.py leer, partiendo de esto: {brief}. '
             f'Le gusta saber en la respuesta qué temas y skills usaste.')
    else:
        m = (f'[ARNÉS] Parece un encargo de construir una pieza de interfaz. El usuario suele seguir {AQUI}/investigar-ui/references/pieza.md, '
             f'partiendo de esto: {brief}. Los edge cases sin un estándar claro '
             f'(pulsar fuera, recargar a medias, borrar) los decide él, con referencias delante: skill comportamiento. No hace falta para un cambio trivial.')
    return m + ' Si el mensaje no va de diseño, ignora este aviso.'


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
    for k in ('negocio', 'decision', 'opinion', 'ux', 'pieza', 'quiza', 'nada'):
        print(f'\n##### {k}: {len(r[k])}')
        print('\n'.join(r[k]))


if __name__ == '__main__':
    if sys.argv[1:] == ['historial']:
        sys.exit(historial())
    try:
        entrada = json.load(sys.stdin)
        {'aviso': aviso, 'archivo': archivo, 'olvidar': olvidar, 'comprobar': refrescar, 'capturas': capturas}[sys.argv[1]](entrada)
    except Exception:  # noqa: BLE001
        pass
