"""Testes de juntar_letras.py."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from juntar_letras import CURTAS, dividir, juntar, vocabulario  # noqa: E402

VOCAB = {**{p: 9000 for p in CURTAS}, "decreta": 9000, "creta": 30, "secretaria": 8000, "estado": 9000, "governo": 7000, "sergipe": 9000,
         "independência": 5000, "disposições": 6000, "civil": 900, "orçamento": 4000, "vigente": 3000}


class JuntarLetras(unittest.TestCase):
    def junta(self, texto):
        return juntar(texto, VOCAB)[0]

    def test_palavras_separadas_letra_a_letra(self):
        self.assertEqual(self.junta("em favor da S e c r e t a r i a de E s t a d o"), "em favor da Secretaria de Estado")
        self.assertEqual(self.junta("no v i g e n t e o r ç a m e n t o."), "no vigente orçamento.")
        self.assertEqual(self.junta("**D E C R E T A:**"), "**DECRETA:**")

    def test_a_divisao_mais_provavel(self):
        self.assertEqual(dividir("DECRETA", VOCAB), ["DECRETA"])
        self.assertEqual(dividir("asdisposições", VOCAB), ["as", "disposições"])

    def test_resto_cortado_fica_solto(self):
        self.assertEqual(self.junta("G O V E R N O D E S E R G"), "GOVERNO D E S E R G")
        self.assertEqual(self.junta("c i v i l i s"), "c i v i l i s")

    def test_o_que_nao_e_palavra_fica_como_esta(self):
        for t in ("a v f l H", "itens a b c d e", "x C i v", "J O M H O", "1 1 5 da", "o e a o e"):
            self.assertEqual(self.junta(t), t)

    def test_minuscula_seguida_de_maiuscula_separa(self):
        self.assertEqual(self.junta("C i v i l E s t a d o"), "Civil Estado")

    def test_so_mudam_os_espacos(self):
        t = "da I n d e p e n d ê n c i a e 1 1 5 - da R e p ú b l i c a"
        self.assertEqual(self.junta(t).replace(" ", ""), t.replace(" ", ""))
        self.assertEqual(self.junta(t), "da Independência e 1 1 5 - da R e p ú b l i c a")

    def test_vocabulario_pede_vinte_normas(self):
        v = vocabulario(["Estado raro"] + ["Estado"] * 19 + ["texto obtido por OCR: DECRETON"] * 30)
        self.assertIn("estado", v)
        self.assertNotIn("raro", v)
        self.assertNotIn("decreton", v)


if __name__ == "__main__":
    unittest.main()
