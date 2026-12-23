import re
import unittest

import situacao_federal as s

URN = "urn:lex:br:federal:decreto:2010-09-10;7298"
TEXTO = '---\ntitulo: "Decreto nº 7.298 de 10/09/2010"\nementa: "Cria a embaixada."\nrevogada: {}\nversao_texto: "original"\n---\n# Decreto\n\nrevogada: false\n'


class SituacaoFederal(unittest.TestCase):
    def test_o_false_que_a_fonte_nao_afirma_vira_null(self):
        for forca, antes, depois in (([], "false", "null"), (["NotInForce"], "false", "null"), (["NotInForce"], "null", "null"),
                                     ([], "true", "true"), (["InForce"], "false", "false")):
            with self.subTest(forca=forca, antes=antes):
                novo = s.com_a_situacao(TEXTO.format(antes), forca, URN, "a" * 64)
                cabecalho, corpo = novo.split("\n---\n", 1)
                self.assertEqual(re.findall(r"(?m)^(\w+): ", cabecalho),
                                 ["titulo", "ementa", "revogada", "forca_legal_fonte", "fonte_metadados", "sha256_metadados_fonte", "versao_texto"])
                self.assertIn(f"\nrevogada: {depois}\n", cabecalho)
                self.assertEqual("NotInForce" in cabecalho, "NotInForce" in forca)
                self.assertIn(URN + "&tipo_documento=maior-detalhe", cabecalho)
                self.assertEqual(corpo, "# Decreto\n\nrevogada: false\n")

    def test_nao_mexe_no_que_ja_tem_a_situacao(self):
        novo = s.com_a_situacao(TEXTO.format("false"), ["NotInForce"], URN, "a" * 64)
        self.assertIsNone(s.com_a_situacao(novo, [], URN, "b" * 64))
        self.assertIsNone(s.com_a_situacao("sem cabeçalho", [], URN, "b" * 64))
        self.assertIsNone(s.com_a_situacao('---\ntitulo: "x"\n---\nrevogada: false\n', [], URN, "b" * 64))


if __name__ == "__main__":
    unittest.main()
