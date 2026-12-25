"""python3 global/test_tema.py — lo que un agente necesita de tema.py: que la salida quepa, que las citas abran y que los errores guíen."""
import pathlib, re, subprocess, sys, unittest

sys.dont_write_bytecode = True
AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI))
import tema


def correr(*a):
    r = subprocess.run([sys.executable, '-B', str(AQUI / 'tema.py'), *a], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


class Tema(unittest.TestCase):
    def test_una_pasada_de_ux_cabe_en_una_salida(self):
        cod, out, _ = correr('claridad', 'slop', 'copy', 'conversion', 'formularios', 'accesibilidad')
        self.assertEqual(cod, 0)
        self.assertLess(len(out.encode()), 15000)
        self.assertNotIn('NO HA CABIDO', out)

    def test_lo_que_no_cabe_se_dice_y_se_puede_pedir(self):
        todas = [i for i in tema.ids() if i.startswith('ux-craft/')]
        vistas, pendientes, vueltas = set(), todas, 0
        while pendientes:
            _, out, _ = correr('ver', *pendientes)
            self.assertLess(len(out.encode()), 15000)
            nuevas = set(re.findall(r'^<!-- (\S+) · ', out, re.M))
            self.assertTrue(nuevas - vistas, 'no avanza')
            vistas |= nuevas
            falta = re.search(r'^NO HA CABIDO TODO\. Falta: .*tema\.py ver (.+)$', out, re.M)
            pendientes = falta[1].split() if falta else []
        self.assertEqual(vistas, set(todas))

    def test_cada_seccion_tiene_un_id_que_la_abre_entera(self):
        ids = tema.ids()
        self.assertEqual(len(ids), len(tema.asignar()[0]))
        for i in ('conversion/3-cta', 'sajid:5', 'apps-moviles:1'):
            _, out, _ = correr('ver', i)
            self.assertIn(ids[i][2].strip(), out)

    def test_guia_da_la_base_y_la_pantalla(self):
        cod, out, _ = correr('guia', 'tienda', 'ficha')
        self.assertEqual(cod, 0)
        for x in ('# Base de diseño', '## tienda\n', '## ficha\n'):
            self.assertIn(x, out)
        cod, out, _ = correr('guia')
        self.assertEqual(cod, 0)
        self.assertIn('onboarding', out)
        cod, _, err = correr('guia', 'tiendas')
        self.assertEqual(cod, 1)
        self.assertIn('¿Querías tienda', err)

    def test_los_errores_dicen_que_hacer(self):
        cod, _, err = correr('formulario')
        self.assertEqual(cod, 1)
        self.assertIn('¿Querías formularios', err)
        cod, out, err = correr('ver', 'conversion/3-ct', 'sajid:5')
        self.assertEqual(cod, 1)
        self.assertIn('conversion/3-cta', err)
        self.assertIn('<!-- sajid:5', out)  # un id mal escrito no pierde los demás

    def test_buscar_ignora_acentos_y_da_el_id(self):
        _, out, _ = correr('buscar', 'boton', 'cta')
        self.assertIn('conversion/3-cta (', out)
        self.assertLess(len(out.encode()), 15000)

    def test_buscar_admite_varios_textos_y_sin_resultados_no_falla(self):
        _, uno, _ = correr('buscar', 'placeholder', 'formularios')
        for a in (['placeholder', 'chips'], ['placeholder|chips'], ['placeholder\\|chips']):
            _, dos, _ = correr('buscar', *a, 'formularios')
            self.assertIn('uxpeak:10', dos)
        self.assertNotEqual(uno, dos)
        _, out, _ = correr('buscar', 'tacto')  # no «contacto»
        self.assertNotRegex(out, r'(?i)contacto')
        cod, out, _ = correr('buscar', 'zzzz')
        self.assertEqual(cod, 0)
        self.assertIn('Nada con', out)


if __name__ == '__main__':
    unittest.main()
