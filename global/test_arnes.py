"""python3 global/test_arnes.py — que la base y las guías lleguen solas cuando tocan, una vez, y no cuando no tocan."""
import contextlib, io, json, os, pathlib, subprocess, sys, tempfile, unittest
from unittest import mock

sys.dont_write_bytecode = True
AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI))
import arnes, tema

BASE, UNA = '# Base de diseño', '## '


class Entrega(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = pathlib.Path(t.name)
        self.web = self.tmp / 'web'
        self.web.mkdir()
        (self.web / 'index.html').write_text('')
        (self.web / '.git').mkdir()

    def hook(self, accion, **e):
        """Llama al hook sin arrancar otro Python; que funcione desde fuera lo mira test_desde_fuera."""
        salida = io.StringIO()
        with mock.patch.object(tempfile, 'tempdir', str(self.tmp)), contextlib.redirect_stdout(salida):
            getattr(arnes, accion)({'session_id': 's1', 'cwd': str(self.web), **e})
        return json.loads(salida.getvalue())['hookSpecificOutput']['additionalContext'] if salida.getvalue() else ''

    def test_desde_fuera(self):
        """Como lo llama Claude Code; con una entrada rota calla y no bloquea la sesión."""
        entrada = json.dumps({'session_id': 's1', 'cwd': str(self.web), 'prompt': 'hazme una tienda'})
        for texto, sale in ((entrada, True), ('esto no es json', False)):
            r = subprocess.run([sys.executable, '-B', str(AQUI / 'arnes.py'), 'aviso'], input=texto, capture_output=True, text=True,
                               env={**os.environ, 'TMPDIR': str(self.tmp)})
            self.assertEqual((r.returncode, r.stderr, BASE in r.stdout), (0, '', sale))

    def edita(self, ruta, **e):
        return self.hook('archivo', tool_input={'file_path': f'{self.web}/{ruta}'}, **e)

    def test_un_encargo_trae_la_base_y_su_guia(self):
        for mensaje, guia in (('hazme una tienda de zapatillas', 'tienda'), ('mejora el onboarding', 'onboarding'),
                              ('haz una landing para un fontanero', 'landing'), ('revisa estos filtros, hazlos comodos', 'buscador'),
                              ('revisa las tablas del erp', 'tabla')):
            with self.subTest(mensaje):
                out = self.hook('aviso', prompt=mensaje, session_id=guia)
                self.assertIn(BASE, out)
                self.assertIn(f'{UNA}{guia}\n', out)

    def test_aguanta_erratas_y_el_ingles(self):
        for mensaje, guia in (('hazme una tineda de ropa', 'tienda'), ('haz el chekout', 'carrito'), ('haz el onbording de la app', 'onboarding'),
                              ('revisa estos giltros', 'buscador'), ('build me a pricing page', 'precios'), ('make the settings screen', 'ajustes')):
            with self.subTest(mensaje):
                self.assertIn(f'{UNA}{guia}\n', self.hook('aviso', prompt=mensaje, session_id=guia))

    def test_corregir_erratas_no_cambia_palabras_buenas(self):
        for bien in ('la foto sale cortada', 'contacta con el cliente', 'un comentario y un precio', 'la sesión y las instalaciones'):
            self.assertEqual(arnes.sin_erratas(bien), bien)

    def test_hacer_algo_que_se_ve_trae_la_base_aunque_no_hable_de_diseno(self):
        for mensaje in ('haz un blog', 'haz un crud de productos', 'crea un calendario para reservar cita', 'se ve mal en el movil', 'haz el frontend de este modulo'):
            self.assertTrue(arnes.toca_diseno(mensaje, True), mensaje)
        for mensaje in ('haz los tests del carrito', 'crea la tabla pedidos en supabase', 'instala el paquete de iconos', 'haz un script para renombrar fotos',
                        'explicame este codigo'):
            self.assertFalse(arnes.toca_diseno(mensaje, True), mensaje)

    def test_una_pantalla_nueva_pide_investigar_con_referentes(self):
        for i, mensaje in enumerate(('haz la pantalla de pedidos', 'quiero hacer el onboarding', 'vamos a hacer la pantalla de clientes', 'hazme una tienda',
                                     'crea la pagina de login')):
            out = self.hook('aviso', prompt=mensaje, session_id=f'p{i}')
            self.assertIn('capturas de referentes', out, mensaje)
            self.assertIn(BASE, out)
        for i, mensaje in enumerate(('haz la tabla más ancha', 'haz la ficha un poco más pequeña', 'sin investigar, haz la pantalla de pedidos')):
            self.assertNotIn('capturas de referentes', self.hook('aviso', prompt=mensaje, session_id=f'r{i}'), mensaje)

    def test_negocio_y_diseno_van_a_skills_distintas(self):
        for i, mensaje in enumerate(('investiga la competencia', 'haz un brief para esta empresa', 'investiga si esta idea es rentable', 'crees que hay mercado para esto?')):
            out = self.hook('aviso', prompt=mensaje, session_id=f'n{i}')
            self.assertIn('skill investigar:', out, mensaje)
            self.assertNotIn(BASE, out, mensaje)
        for i, mensaje in enumerate(('investiga referencias para la hero', 'que pondrias en esta seccion?', 'debajo de la hero, que pondrias para nuestros clientes potenciales?', 'haz la pantalla de pedidos')):
            out = self.hook('aviso', prompt=mensaje, session_id=f'd{i}')
            self.assertIn('investigar-ui', out, mensaje)
            self.assertIn(BASE, out, mensaje)

    def test_si_algo_no_convence_se_proponen_versiones_y_no_un_informe(self):
        for i, mensaje in enumerate(('este boton no me convence', 'no me gusta la tabla, mira linear', 'no me convence nada', 'esto no queda bien')):
            out = self.hook('aviso', prompt=mensaje, session_id=f'c{i}')
            self.assertIn('2-3 versiones', out, mensaje)
            self.assertNotIn('investigar-ui)', out, mensaje)
            self.assertIn(BASE, out, mensaje)
        for mensaje in ('no me gusta esta migracion de supabase', 'me gusta la tabla'):
            self.assertNotEqual(arnes.tipo(mensaje, True), 'retoque', mensaje)

    def test_pedir_rapidez_no_quita_la_base(self):
        self.assertIn(BASE, self.hook('aviso', prompt='sin investigar, construyela directamente: hazme una tienda. rapido'))

    def test_se_entrega_una_vez_y_luego_solo_la_guia_nueva(self):
        self.hook('aviso', prompt='hazme una tienda')
        out = self.hook('aviso', prompt='ahora mejora el carrito de la tienda')
        self.assertNotIn(BASE, out)
        self.assertNotIn(f'{UNA}tienda\n', out)
        self.assertIn(f'{UNA}carrito\n', out)

    def test_al_resumirse_la_conversacion_se_vuelve_a_entregar(self):
        self.hook('aviso', prompt='hazme una tienda')
        self.edita('a.tsx', session_id='s2')
        self.hook('olvidar')
        self.assertIn(BASE, self.hook('aviso', prompt='hazme una tienda'))
        self.assertEqual(self.edita('b.tsx', session_id='s2'), '')  # la otra sesión no se entera

    def test_tocar_interfaz_la_trae_aunque_el_mensaje_no_hable_de_diseno(self):
        self.assertEqual(self.hook('aviso', prompt='ok hazlo'), '')
        out = self.edita('app/onboarding/page.tsx')
        self.assertIn(BASE, out)
        self.assertIn(f'{UNA}onboarding\n', out)
        self.assertEqual(self.edita('app/onboarding/page.tsx'), '')

    def test_cada_subagente_recibe_la_suya(self):
        self.edita('a.tsx')
        self.assertIn(BASE, self.edita('a.tsx', agent_id='x1'))

    def test_lo_que_no_es_interfaz_no_la_trae(self):
        for ruta in ('lib/db.ts', 'README.md', 'tests/boton.test.tsx', 'emails/alta.tsx'):
            self.assertEqual(self.edita(ruta), '', ruta)
        for mensaje in ('arregla la migracion de supabase', 'haz commit y push', 'hola'):
            self.assertEqual(self.hook('aviso', prompt=mensaje), '', mensaje)

    def test_cabe_en_lo_que_admite_un_hook(self):
        for mensaje in ('hazme una ' + ' '.join(['tienda', 'landing', 'ficha', 'carrito', 'tabla', 'onboarding', 'registro']),):
            self.assertLess(len(self.hook('aviso', prompt=mensaje)), 10000)

    def test_cada_guia_se_reconoce(self):
        self.assertEqual(set(arnes.GUIAS), set(tema.guias()))


if __name__ == '__main__':
    unittest.main()
