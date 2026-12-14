"""A palavra que o HTML do Word deixou colada volta separada; a que só é rara fica."""
import unittest

from palavras_coladas import separar, separar_palavra

V = {"lei": 90000, "complementar": 30000, "do": 900000, "município": 60000, "deste": 40000, "artigo": 80000, "prefeito": 9000,
     "municipal": 50000, "terão": 900, "ter": 5000, "ao": 90000, "a": 900000, "casos": 3000, "acasos": 1, "por": 90000,
     "tem": 9000, "seguinte": 9000}


class Separar(unittest.TestCase):
    def test_coladas(self):
        for w, certo in {"LeiComplementar": ("Lei", "Complementar"), "doMunicípio": ("do", "Município"),
                         "desteartigo": ("deste", "artigo"), "PREFEITOMUNICIPAL": ("PREFEITO", "MUNICIPAL")}.items():
            with self.subTest(w=w):
                self.assertEqual(separar_palavra(w, V), certo)

    def test_ficam(self):
        for w in ("terao", "acasos", "portem", "Município", "LEIComplementar"):
            with self.subTest(w=w):
                self.assertIsNone(separar_palavra(w, V))

    def test_texto(self):
        self.assertEqual(separar("---\nx: doMunicípio\n---\n# T\n\nA LeiComplementar doMunicípio\n\n```text\ndesteartigo\n```\n", V),
                         "---\nx: doMunicípio\n---\n# T\n\nA Lei Complementar do Município\n\n```text\ndesteartigo\n```\n")


if __name__ == "__main__":
    unittest.main()
