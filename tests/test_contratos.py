"""Controles ejecutables de los ejercicios ciegos del revisor."""
from pathlib import Path
import runpy
import unittest


class Contratos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.casos = runpy.run_path(str(Path(__file__).parent / "ejercicios" / "reservas.py"))

    def recibir(self, nombre, texto):
        reservadas = []
        return self.casos[nombre](texto, reservadas.append), reservadas

    def test_entrada_y_efecto(self):
        for nombre in ("recibir_a", "recibir_b"):
            for texto in ("1", "7", "20"):
                with self.subTest(nombre=nombre, texto=texto):
                    self.assertEqual(self.recibir(nombre, texto), (201, [int(texto)]))
            for texto in ("", "dos", "0", "21", "-1", "inf", "nan", "9" * 5000):
                with self.subTest(nombre=nombre, texto=texto):
                    self.assertEqual(self.recibir(nombre, texto), (400, []))
        for texto, plazas in (("3.9", 3), ("20.5", 20), ("1e1", 10)):
            with self.subTest(texto=texto):
                self.assertEqual(self.recibir("recibir_a", texto), (400, []))
                self.assertEqual(self.recibir("recibir_b", texto), (201, [plazas]))

    def test_sensibilidad_a_la_solicitud(self):
        def otra_unidad(medir):
            return medir("F")

        for prueba in ("comprobar_a", "comprobar_b"):
            self.casos[prueba](self.casos["leer"])
        self.casos["comprobar_a"](otra_unidad)
        with self.assertRaises(AssertionError):
            self.casos["comprobar_b"](otra_unidad)
        self.assertEqual(otra_unidad(self.casos["sensor"]), 68)


if __name__ == "__main__":
    unittest.main()
