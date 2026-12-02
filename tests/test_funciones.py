"""Pruebas unitarias de la función esPalindromo."""

import unittest

from src.modulo1.funciones import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """Comprueba los casos normales, límites y entradas no válidas."""

    def test_palindromos_conocidos(self):
        """Las frases palíndromas habituales deben devolver True."""
        casos = [
            "Anita lava la tina",
            "Dábale arroz a la zorra el abad",
            "A mamá Roma le aviva el amor a mamá",
            "Luz azul",
        ]
        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_ignora_mayusculas_tildes_y_dieresis(self):
        """La normalización debe ignorar el uso de mayúsculas y diacríticos."""
        casos = [
            "Áé-éá",
            "Üu",
            "A man, a plan, a canal: Panamá",
            "No subas, abusón",
        ]
        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_ignora_espacios_puntuacion_y_simbolos(self):
        """Los caracteres que no son alfanuméricos no afectan al resultado."""
        casos = [
            "¿Acaso hubo búhos acá?",
            "A-b!a",
            "12321",
            "1 2-3, 2.1",
        ]
        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_no_palindromos(self):
        """Las cadenas asimétricas deben devolver False."""
        casos = ["Python", "Hola mundo", "12345", "casa"]
        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), False)

    def test_cadena_vacia_y_sin_caracteres_significativos(self):
        """La cadena vacía y el texto filtrado por completo se consideran palíndromos."""
        casos = ["", "   ", "...!!!", "¿? - _"]
        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    def test_un_solo_caracter(self):
        """Una cadena con un único carácter significativo es palíndroma."""
        self.assertEqual(esPalindromo("A"), True)
        self.assertEqual(esPalindromo("  ñ  "), True)

    def test_conserva_la_distincion_entre_n_y_enie(self):
        """La ñ se mantiene como letra propia del alfabeto español."""
        self.assertEqual(esPalindromo("ñn"), False)
        self.assertEqual(esPalindromo("ñxñ"), True)

    def test_acepta_marcas_combinadas_unicode(self):
        """Las letras con marcas Unicode combinadas se normalizan correctamente."""
        frase = "A n\u0303 a"
        self.assertEqual(esPalindromo(frase), True)

    def test_rechaza_tipos_que_no_son_cadenas(self):
        """Los argumentos que no son str deben producir un TypeError claro."""
        casos = [None, 123, 12.5, True, ["a", "b"], {"texto": "ana"}]
        for valor in casos:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)


if __name__ == "__main__":
    unittest.main(verbosity=2)
