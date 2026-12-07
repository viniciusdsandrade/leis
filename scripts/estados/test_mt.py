"""O coletor de MT segue o robots.txt da ALMT: o caminho vedado não é pedido, e o permitido é."""
import os
import sys
import unittest
from unittest import mock

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.path.dirname(os.path.abspath(__file__))]
import mt  # noqa: E402
import robots_txt  # noqa: E402

ROBOTS = "User-agent: *\nDisallow: /norma-juridica?\n"


class RobotsTests(unittest.TestCase):
    def test_coletor_usa_a_rede_que_segue_o_robots(self):
        self.assertIsInstance(mt.rede, robots_txt.RedeConformeRobots)

    def test_listagem_paginada_vedada_nao_e_pedida(self):
        rede = robots_txt.RedeConformeRobots(rps=3)  # sem o robots.txt lido por outro teste
        with mock.patch.object(mt, "rede", rede), mock.patch.object(robots_txt, "ler_robots", return_value=ROBOTS), \
                mock.patch.object(robots_txt.Rede, "get", return_value=(200, b"%PDF-", "application/pdf")) as get:
            with self.assertRaisesRegex(RuntimeError, r"veda /norma-juridica\?page=2"):
                mt.rede.get(f"{mt.B}/norma-juridica?page=2")
            get.assert_not_called()
            pdf = f"{mt.B}/norma-juridica/urn:lex:br;mato.grosso:estadual:lei:2026-01-02;1/gerar-pdf-redacao"
            self.assertEqual(mt.rede.get(pdf)[0], 200)
            get.assert_called_once()


if __name__ == "__main__":
    unittest.main()
