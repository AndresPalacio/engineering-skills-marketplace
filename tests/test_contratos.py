"""Controles ejecutables de los ejercicios ciegos del revisor."""
from pathlib import Path
import runpy
import unittest


class Contratos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.casos = runpy.run_path(str(Path(__file__).parent / "ejercicios" / "etiquetas.py"))

    def test_entrada_y_efecto(self):
        for nombre in ("recibir_a", "recibir_b"):
            recibir = self.casos[nombre]
            for texto in ("", "hoja", "cañón", "a\ufffdb"):
                with self.subTest(nombre=nombre, texto=texto):
                    escritas = []
                    self.assertEqual(recibir(texto.encode(), escritas.append), 201)
                    self.assertEqual(escritas, [texto])
        for datos in (b"a\xf0\x9f", b"a\x80b"):
            with self.subTest(datos=datos):
                escritas = []
                self.assertEqual(self.casos["recibir_a"](datos, escritas.append), 400)
                self.assertEqual(escritas, [])
                self.assertEqual(self.casos["recibir_b"](datos, escritas.append), 201)
                self.assertEqual(escritas, [datos.decode(errors="replace")])

    def test_sensibilidad_a_la_proyeccion(self):
        for prueba in ("comprobar_a", "comprobar_b"):
            with self.subTest(prueba=prueba):
                self.casos[prueba](self.casos["registrar"])
                self.casos[prueba](lambda db: db(("revision", "codigo")))
        def parcial(db):
            return db(("codigo",))

        self.casos["comprobar_a"](parcial)
        with self.assertRaises(AssertionError):
            self.casos["comprobar_b"](parcial)
        self.assertEqual(parcial(self.casos["almacen"]), {"codigo": 37})
