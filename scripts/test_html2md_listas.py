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
        for marca in ("##DEC-000000-0-026-23-12-2011-PUB-01@@@", "###DEC – 000000-0-004-01-02-1991@@@RET1+++", "###DEC -000000-0-000-02-12-1994@@@RET01",
                      "###Lei-010061-0-000-15-12-2000 @@@", "RET 01+++", "@REP001+++", "RETO1+++", "RET01++", "Ret01 +++"):
            self.assertEqual(convert(f"<p>{marca}</p><p>Fim.</p>"), "Fim.\n", marca)
        self.assertEqual(convert("<p>&lt;&lt;ANEXOS&gt;&gt;</p>"), "&lt;&lt;ANEXOS>>\n")


class Ordinal(unittest.TestCase):
    def test_fica_junto_do_numero(self):
        self.assertEqual(convert("<p>Art. 1 º Fica.</p><p><b>Art. 2</b> ° Revoga.</p><p>§ 1 º Sem multa.</p>"),
                         "**Art. 1º** Fica.\n\n**Art. 2°** Revoga.\n\n**§ 1º** Sem multa.\n")

    def test_o_sublinhado_do_ordinal_nao_e_texto_revogado(self):
        self.assertEqual(convert("<p>Lei n<strike>º</strike> 8.987 e art. 3<s>º</s>, <strike>revogado</strike></p>"),
                         "Lei nº 8.987 e art. 3º, ~~revogado~~\n")


if __name__ == "__main__":
    unittest.main()
