#!/usr/bin/env python3
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import df  # noqa: E402


class LugarTests(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = pasta.name
        caminhos = lambda uf, tipo, ano, slug: (os.path.join(self.raiz, slug + ".md"), os.path.join(self.raiz, slug + ".html.gz"))  # noqa: E731
        for alvo in (patch.object(df, "caminhos", caminhos), patch.dict(df.DONOS, clear=True)):
            alvo.start()
            self.addCleanup(alvo.stop)

    def nome(self, ch):
        return os.path.basename(df.lugar("portarias", "2020", "port-10-2020-05-04", ch)[0])

    def test_a_segunda_portaria_do_mesmo_numero_e_dia_leva_o_codigo(self):
        self.assertEqual(self.nome("aaaaaaaabbbb"), "port-10-2020-05-04.md")
        self.assertEqual(self.nome("ccccccccdddd"), "port-10-2020-05-04-idcccccccc.md")
        self.assertEqual(self.nome("aaaaaaaabbbb"), "port-10-2020-05-04.md")

    def test_quem_ja_esta_no_disco_fica_com_o_nome(self):
        with open(os.path.join(self.raiz, "port-10-2020-05-04.md"), "w", encoding="utf-8") as f:
            f.write('---\ntitulo: "Portaria"\nfonte: "https://www.sinj.df.gov.br/sinj/Norma/eeeeeeeeffff/portaria.html"\n---\n')
        self.assertEqual(self.nome("aaaaaaaabbbb"), "port-10-2020-05-04-idaaaaaaaa.md")
        self.assertEqual(self.nome("eeeeeeeeffff"), "port-10-2020-05-04.md")


class ArquivoDeOutraNorma(unittest.TestCase):
    def test_numero_do_arquivo_e_da_epigrafe_contra_o_da_ficha(self):
        texto = "**DECRETO N° 21.586, DE 5 DE OUTUBRO DE 2000**\n\nAbre crédito suplementar."
        self.assertEqual(df.numero_de_outra("21856", "exec_dec_21586_2000.html", texto), "21.586")
        self.assertIsNone(df.numero_de_outra("21586", "exec_dec_21586_2000.html", texto))
        # o nome do arquivo errado, sozinho, não prova nada; nem a epígrafe com erro de digitação
        self.assertIsNone(df.numero_de_outra("21586", "exec_dec_21856_2000.html", texto))
        self.assertIsNone(df.numero_de_outra("20766", "exec_dec_20766_1999.html", "DECRETO N.° 20.706, DE 29 DE OUTUBRO DE 1999"))
        self.assertIsNone(df.numero_de_outra("", "exec_prt_sn_1985.html", "PORTARIA DE 23 DE JULHO DE 1985"))

if __name__ == "__main__":
    unittest.main()
