import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ce_antigo as c  # noqa: E402
import releitura  # noqa: E402

PAGINA = """<html><head><title>x</title></head><body><p>VOLTAR</p><p>O texto desta Lei não substitui o publicado no Diário Oficial.</p>
<p><b>LEI N.° 8.892, DE 31 DE AGÔSTO DE 1967 (D.O. 05.09.1967)</b></p>
<p><b>DISPÕE SÔBRE ALIENAÇÃO DE TER&shy;RAS.</b></p>
<p>O GOVERNADOR DO ESTADO DO CEARÁ</p><p>Art. <b>1</b> <b>°</b> É alienada a área de terra do Distrito Industrial.</p>%s
<p>PALÁCIO DO GOVÊRNO DO ESTADO DO CEARÁ, em Fortaleza, aos 31 de agôsto de 1967.</p></body></html>"""
ENDERECO = c.B + "legislacao5/leis67/8892.htm"


def ler(html, n=8892):
    return c.ler("lei", n, ENDERECO, html.encode("utf-8"))


class TestCeAntigo(unittest.TestCase):
    def test_enderecos(self):
        self.assertEqual(c.enderecos("lei", 9826, [1974]), ["legislacao5/leis74/9826.htm", "legislacao5/leis1974/9826.htm"])
        self.assertEqual(c.enderecos("lei", 14533, [2009]), ["legislacao5/leis2009/14533.htm"])
        self.assertEqual(c.enderecos("lc", 8, [])[:3], ["ementario/lc8.htm", "ementario/lc08.htm", "ementario/lc008.htm"])

    def test_anos_provaveis_vem_das_vizinhas(self):
        self.assertEqual(c.anos_provaveis(5, {1: 1966, 4: 1967, 9: 1968}), [1967, 1968, 1966, 1969])
        self.assertEqual(c.anos_provaveis(2, {1: 1966, 4: 1966}), [1966, 1965, 1967])

    def test_ano_da_pasta(self):
        self.assertEqual(c.ano_da_pasta(ENDERECO), 1967)
        self.assertEqual(c.ano_da_pasta(c.B + "legislacao5/leis2018/16826.htm"), 2018)
        self.assertIsNone(c.ano_da_pasta(c.B + "ementario/lc58.htm"))

    def test_le_a_pagina(self):
        lei = ler(PAGINA % "")
        self.assertEqual((lei["ato"]["ato"], lei["ato"]["fecho"], lei["ato"]["diario"]), ("1967-08-31", "1967-08-31", "1967-09-05"))
        self.assertEqual(lei["ementa"], "DISPÕE SÔBRE ALIENAÇÃO DE TERRAS.")  # sem o hífen invisível
        self.assertTrue(lei["corpo"].startswith("**LEI N.° 8.892"))  # sem o aviso da Casa
        self.assertIn("1°", lei["corpo"].replace("*", ""))  # o ordinal solto fica junto do número
        self.assertEqual(lei["imagens"], [])

    def test_imagem_entra_na_nota_e_o_traco_nao(self):
        quadro, traco = '<img width=443 height=433 src="8892_arquivos/image001.jpg">', '<img width=700 height=2 src="8892_arquivos/b.gif">'
        lei = ler(PAGINA % f"<p>{quadro}{traco}</p>")
        self.assertEqual(lei["imagens"], [c.B + "legislacao5/leis67/8892_arquivos/image001.jpg"])
        meta = dict(c.cabecalho(lei, "1967-08-31"))
        self.assertEqual(meta["observacao_fonte"], "A página traz um trecho em imagem, que falta neste texto.")
        self.assertEqual((meta["numero"], meta["tipo"], meta["data"]), ("8.892", "Lei Ordinária", "1967-08-31"))

    def test_pagina_de_outra_lei_fica_retida(self):
        with self.assertRaisesRegex(releitura.Retida, "outra lei"):
            ler(PAGINA % "", 8976)

    def test_numero_que_nao_existe(self):
        self.assertIsNone(ler("<body><p>NÃO EXISTE LEI COM ESTE NÚMERO, conforme informação do setor de arquivo.</p></body>"))

    def test_para_ler(self):
        self.assertEqual(c.para_ler("LEI N.e 9.128, DE 16 DFE AGÔSTO DE 1968"), "LEI N.º 9.128, DE 16 DE agosto DE 1968")

    def test_ementa_ausente(self):
        md = "**LEI N.° 9.080, DE 23 DE JULHO DE 1968**\n\n**O GOVERNADOR DO ESTADO DO CEARÁ**\n\nFaço saber"
        self.assertEqual(c.ementa_de(md, c.EPIGRAFE.search(md)), "")


if __name__ == "__main__":
    unittest.main()
