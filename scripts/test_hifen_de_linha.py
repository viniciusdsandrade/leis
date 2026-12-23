"""A palavra hifenizada no fim da linha volta inteira, e o hífen que é dela fica."""
import unittest

import comum
from hifen_de_linha import juntar, unir

V = {"publicação": 900, "inciso": 900, "estado": 5000, "coordenadas": 90, "coordena": 30, "como": 9000, "com": 9000, "para": 9000, "pa": 300, "ra": 20,
     "apresentar": 500, "exercidas": 60, "graduação": 300, "secretaria": 900, "campinas": 900, "estabelecimento": 300, "montepio": 60}
H = {"pós-graduação": 80, "decreto-lei": 900}


class Juntar(unittest.TestCase):
    def ler(self, t):
        return juntar(t, V, H)

    def test_palavra_partida(self):
        for lido, certo in {"a publi- cação do in- ciso": "a publicação do inciso", "o Esta- do": "o Estado", "as coordena- das": "as coordenadas",
                            "e- xercidas": "e- xercidas", "são e- xercidas": "são exercidas", "a SECRE- TARIA": "a SECRETARIA",
                            "estabeleci-mento": "estabelecimento"}.items():
            with self.subTest(lido=lido):
                self.assertEqual(self.ler(lido), certo)

    def test_composta(self):
        self.assertEqual(self.ler("de pós- graduação, do Decreto- lei"), "de pós-graduação, do Decreto-lei")

    def test_o_que_nao_e_palavra_partida_fica(self):
        for t in ("II- a publicação", "I- para o", "com- o prazo", "Campinas- continuação", "; a- presentar o plano", "Art- lo", "V- as", "Monte-pio",
                  "```text\npubli- cação\n```", "www.x.com/publi-cação"):
            with self.subTest(t=t):
                self.assertEqual(self.ler(t), t)


class Unir(unittest.TestCase):
    def test_quebra_de_linha(self):
        for (a, b), certo in {("a publi-", "cação do ato"): "a publicação do ato", ("curso de pós-", "graduação"): "curso de pós-graduação",
                              ("o Decreto-", "lei nº 1"): "o Decreto-lei nº 1", ("aplica-", "se a regra"): "aplica-se a regra",
                              ("mantê-", "los em dia"): "mantê-los em dia", ("a SECRE-", "TARIA de"): "a SECRETARIA de",
                              ("inciso II-", "a multa"): "inciso II- a multa", ("Campinas-", "São Paulo"): "Campinas- São Paulo",
                              ("sem hífen", "no fim"): "sem hífen no fim", ("a mão-de-", "obra local"): "a mão-de-obra local",
                              ("aplicando-se-", "lhes o disposto"): "aplicando-se-lhes o disposto", ("as pré-", "condições"): "as pré-condições",
                              ("o pré-", "dio"): "o prédio"}.items():
            with self.subTest(a=a):
                self.assertEqual(unir(a, b), certo)

    def test_no_conversor_de_pdf(self):
        self.assertIn("a publicação do inciso II aplica-se ao Decreto-lei", comum.texto_pdf_para_md("Art. 1º a publi-\ncação do inciso II aplica-\nse ao Decreto-\nlei nº 2.\n"))


if __name__ == "__main__":
    unittest.main()
