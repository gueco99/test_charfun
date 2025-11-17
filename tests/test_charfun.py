"""
test_charfun.py
Pruebas unitarias para verificar el correcto funcionamiento
de la función esPalindromo definida en charfun.py.

Incluye pruebas simples, mixtas, con mayúsculas, unicode,
números, acentos y casos límite.

Autor: Diego Pacheco
Última modificación: 21/11/2024
"""

import unittest
from app.charfun import esPalindromo


class TestPalindromos(unittest.TestCase):
    #Diego Pacheco
    def test_palindromos_basicos(self):
        casos = [
            ("ana", True),
            ("oso", True),
            ("reconocer", True),
            ("hola", False),
            ("python", False),
        ]

        for texto, esperado in casos:
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), esperado)

    def test_espacios_y_mayusculas(self):
        casos = [
            ("AnA", True),
            ("NeuQuEn", True),
            ("anita lava la tina", True),
            ("la ruta natural", True),
            ("Esto No Es", False),
        ]

        for texto, esperado in casos:
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), esperado)

    def test_unicode_acentos_y_emojis(self):
        casos = [
            ("ÁnA", True),
            ("ÄnÄ", True),
            ("😀abccba😀", True),
            ("😀abccba", True),
            ("ありがとう", False),
            ("しんぶんし", True),
        ]

        for texto, esperado in casos:
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), esperado)

    def test_numeros_y_cadenas_minimas(self):
        casos = [
            ("", True),
            ("a", True),
            ("7", True),
            ("1221", True),
            ("1 2 2 1", True),
            ("12345", False),
        ]

        for texto, esperado in casos:
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), esperado)

    def test_caracteres_raros_y_nulos(self):
        casos = [
            ("a!!!a", True),
            ("¿?A?? a¿?", True),
            ("\x00\x00aaa\x00\x00", True),
            ("\x00a\x01", True),
            ("a!b", False),
            ("👨‍👩‍👧‍👦abc👨‍👩‍👧‍👦", False),
        ]

        for texto, esperado in casos:
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), esperado)

    def test_ataque_dos(self):
        self.assertTrue(esPalindromo("a" * 100))


if __name__ == "__main__":
    unittest.main()
#Diego Pacheco