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


if __name__ == "__main__":
    unittest.main()
