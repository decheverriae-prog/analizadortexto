"""
Pruebas mínimas para el Analizador de Texto.
Cubre: normalización, tokenización y conteo correcto en un caso pequeño.
"""

import unittest
from analizador import normalize_text, tokenize, TextAnalyzer


class TestNormalizacion(unittest.TestCase):
    """Pruebas de la función normalize_text."""

    def test_minusculas_y_espacios(self):
        """Convierte a minúsculas y elimina espacios extra."""
        entrada = "  Hola   Mundo  "
        self.assertEqual(normalize_text(entrada), "hola mundo")

    def test_quita_puntuacion(self):
        """Remueve puntuación común y mantiene letras y números."""
        entrada = "Hola, Mundo!! Python 3."
        self.assertEqual(normalize_text(entrada), "hola mundo python 3")

    def test_texto_vacio(self):
        """Texto vacío o solo espacios devuelve cadena vacía."""
        self.assertEqual(normalize_text(""), "")
        self.assertEqual(normalize_text("   "), "")


class TestTokenizacion(unittest.TestCase):
    """Pruebas de la función tokenize."""

    def test_tokenize_basico(self):
        """Tokeniza por espacios y devuelve lista de strings."""
        texto = "hola mundo python"
        self.assertEqual(tokenize(texto), ["hola", "mundo", "python"])

    def test_tokenize_vacio(self):
        """Texto vacío devuelve lista vacía."""
        self.assertEqual(tokenize(""), [])
        self.assertEqual(tokenize("   "), [])


class TestConteoCorrecto(unittest.TestCase):
    """Prueba que el conteo en un caso pequeño sea correcto (dict + set)."""

    def test_conteo_y_unicos(self):
        """Analizador produce conteo total, únicos y frecuencias correctas."""
        analyzer = TextAnalyzer()
        analyzer._texto_original = "uno dos uno tres uno dos"
        analyzer.analyze()
        self.assertEqual(len(analyzer._tokens), 6, "Total de tokens debe ser 6")
        self.assertEqual(len(analyzer._tokens_unicos), 3, "Debe haber 3 tokens únicos")
        self.assertEqual(analyzer._conteos["uno"], 3)
        self.assertEqual(analyzer._conteos["dos"], 2)
        self.assertEqual(analyzer._conteos["tres"], 1)


if __name__ == "__main__":
    unittest.main()
