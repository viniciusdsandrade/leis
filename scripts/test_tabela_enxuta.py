import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tabela_enxuta import tabelas_enxutas  # noqa: E402

HTML = "<table> <tr> <td> <p><strong>Classe</strong></p> </td> <td> <p>Valor</p> </td> </tr> <tr> <td><p>A</p></td> <td><p>1,00</p></td> </tr> </table>"
MD = "| **Classe** | Valor |\n| --- | --- |\n| A | 1,00 |"


class TabelaEnxuta(unittest.TestCase):
    def test_vira_tabela_de_markdown(self):
        self.assertEqual(tabelas_enxutas(f"Antes.\n\n{HTML}\n\nDepois."), f"Antes.\n\n{MD}\n\nDepois.")

    def test_linha_em_branco_em_volta(self):
        self.assertEqual(tabelas_enxutas(f"Antes.\n    {HTML}\nDepois."), f"Antes.\n\n{MD}\n\nDepois.")
        self.assertEqual(tabelas_enxutas(HTML + HTML), f"{MD}\n\n{MD}")

    def test_com_mescla_fica_em_html(self):
        mesclada = '<table> <tr> <td colspan="2"><p>Quadro</p></td> </tr> <tr> <td>A</td> <td>1</td> </tr> </table>'
        self.assertEqual(tabelas_enxutas(f"Antes.\n{mesclada}\nDepois."),
                         'Antes.\n<table>\n<tr><td colspan="2">Quadro</td></tr>\n<tr><td>A</td><td>1</td></tr>\n</table>\nDepois.')

    def test_a_de_dentro_fica_com_a_de_fora(self):
        fora = f"<table> <tr> <td>{HTML}</td> <td>{HTML}</td> </tr> </table>"
        saida = tabelas_enxutas(f"{fora}\n\n{HTML}")
        self.assertEqual(saida.count("<table"), 3)
        self.assertTrue(saida.endswith(f"</table>\n\n{MD}"))
        self.assertNotIn("---", saida[:-len(MD)])

    def test_a_que_nao_fecha_fica_como_esta(self):
        self.assertEqual(tabelas_enxutas("<table> <tr> <td> <p>a</p>"), "<table> <tr> <td> <p>a</p>")


if __name__ == "__main__":
    unittest.main()
