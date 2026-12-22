"""O item de lista numerada leva o número, a letra ou o romano que a página mostra."""
import unittest

from html2md import convert


class ListaNumerada(unittest.TestCase):
    def test_tipos_e_inicio(self):
        self.assertEqual(convert('<ol><li>um;</li><li>dois.</li></ol>'), "1\\. um;\n\n2\\. dois.\n")
        self.assertEqual(convert('<ol type="I" start="3"><li>três;</li><li>quatro.</li></ol>'), "III. três;\n\nIV. quatro.\n")
        self.assertEqual(convert('<ol style="list-style-type&#58;lower-alpha;"><li><p>a;</p></li><li value="5">e.</li></ol>'),
                         "a. a;\n\ne. e.\n")

    def test_lista_dentro_de_lista(self):
        self.assertEqual(convert('<ol type="a"><li>a<ol type="i"><li>sub</li></ol></li><li>b</li></ol>'), "a. a\n\ni. sub\n\nb. b\n")

    def test_item_que_ja_traz_o_numero(self):
        self.assertEqual(convert('<ol><li>1) armas;</li><li>b) perfumes;</li><li>III - fumo.</li><li>outro.</li></ol>'),
                         "1) armas;\n\nb) perfumes;\n\nIII - fumo.\n\n4\\. outro.\n")

    def test_sem_numero(self):
        self.assertEqual(convert('<ul><li>x</li></ul><ol style="list-style-type:none"><li>y</li></ol>'), "x\n\ny\n")
        self.assertEqual(convert('<ol><li> </li></ol><p>depois</p>'), "depois\n")  # item vazio não numera o parágrafo seguinte


class RotuloInterno(unittest.TestCase):
    def test_marcas_do_sistema_do_senado(self):
        self.assertEqual(convert('<p>###LEI-000001-0-000-08-12-2011-PUB-01@@@</p><p>RET01+++</p><p><b>REP01+++</b></p><p><b>VET01+++ Lei</b></p>'
                                 '<p>C+++ e RET</p>'), "**Lei**\n\nC+++ e RET\n")


if __name__ == "__main__":
    unittest.main()
