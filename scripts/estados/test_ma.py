"""Cabeçalho dos atos do Maranhão: a epígrafe própria, o fecho e a resolução legislativa servida entre as leis."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ma  # noqa: E402

TIMBRE = "ESTADO DO MARANHÃO ASSEMBLEIA LEGISLATIVA INSTALADA EM 16 DE FEVEREIRO DE 1835 DIRETORIA LEGISLATIVA\n\n"
FECHO = "\n\nPALÁCIO DO GOVERNO DO ESTADO DO MARANHÃO, EM SÃO LUÍS, 17 DE SETEMBRO DE 1987, 166º DA INDEPENDÊNCIA E 99º DA REPÚBLICA."


class Cabecalho(unittest.TestCase):
    def data(self, epigrafe, numero, prefixo="LEI", fecho="", ementa="\n\nDispõe sobre utilidade pública."):
        return ma.cabecalho_proprio(TIMBRE + epigrafe + ementa + "\n\nArt. 1º - Fica criado." + fecho, prefixo, numero)["data"]

    def test_data_da_epigrafe(self):
        self.assertEqual(self.data("LEI N. 2.136 DE 12 DE AGÔSTO DE 1961", 2136), "1961-08-12")
        self.assertEqual(self.data("LEI Nº 3590 DE 28 DE NOVEMBRODE 1974", 3590), "1974-11-28")
        self.assertEqual(self.data("LEI Nº 3955 DE 04 JULHO DE 1978", 3955), "1978-07-04")
        self.assertEqual(self.data("LEI Nº 5.088 DE 08 DE JANERO DE 1991", 5088), "1991-01-08")
        self.assertEqual(self.data("LEI Nº 9. 992, DE 13 DE FEVEREIRODE 2014", 9992), "2014-02-13")
        self.assertEqual(self.data("LEI Nº 8.542 DE 26 DE DEZEMBRO 2006", 8542), "2006-12-26")
        self.assertEqual(self.data("EI Nº 6.085 DE 19 DE JULHO DE 1994", 6085), "1994-07-19")
        self.assertEqual(self.data("LEI ORDINÁRIA Nº 11.648 DE 17 JANEIRO DE 2022", 11648), "2022-01-17")
        self.assertEqual(self.data("LEI COMPLEMENTAR Nº 152, DE 12 DEMARÇO DE 2013", 152, "LC",
                                   ementa="\n\nAcrescenta o art. 78-A à Lei Complementar nº 14, de 17 de dezembro de 1991"), "2013-03-12")

    def test_data_do_fecho_quando_a_epigrafe_nao_a_traz_inteira(self):
        self.assertEqual(self.data("LEI Nº 4.804, DE 17 DE SETEMBRO OUTUBRO DE 1987", 4804, fecho=FECHO), "1987-09-17")
        self.assertEqual(self.data("LEI Nº 4.804, DE 17 DE 1987", 4804, fecho=FECHO), "1987-09-17")
        self.assertEqual(self.data("EMENDA CONSTITUCIONAL Nº 102/2025", 102, "EC",
                                   fecho="\n\nPlenário Dep. Nagib Haickel do Palácio Manuel Beckman, 11 de dezembro de 2025."), "2025-12-11")

    def test_fecho_de_outro_ano_ou_desencontrado_nao_da_data(self):
        self.assertEqual(self.data("LEI Nº 4.804, DE 17 DE 1990", 4804, fecho=FECHO), "")
        self.assertEqual(self.data("LEI Nº 4.804, DE 17 DE 1987", 4804, fecho=FECHO + FECHO.replace("17 DE SET", "18 DE SET")), "")

    def test_nomes_no_ged_com_tres_algarismos(self):
        self.assertEqual(ma.codigos("LC", 101)[:2] + ma.codigos("LC", 101)[-2:], ["101", "100", "002", "001"])
        self.assertIn("14", ma.codigos("LC", 101))
        self.assertIn("014", ma.codigos("LC", 101))
        self.assertEqual(ma.codigos("LEI", 3), ["3", "2", "1"])

    def test_epigrafe_de_outro_numero(self):
        self.assertIsNone(ma.cabecalho_proprio(TIMBRE + "LEI Nº 4.822, DE 19 DE NOVEMBRO DE 1987\n\nDispõe sobre a redução de multa.", "LEI", 4823))

    def test_resolucao_legislativa_entre_as_leis(self):
        corpo = TIMBRE + ("A MESA DA ASSEMBLEIA LEGISLATIVA RESOLVE promulgar a seguinte:\n\nRESOLUÇÃO LEGISLATIVA Nº 1.076/2022\n\n"
                          "Concede a Medalha do Mérito Legislativo “Manuel Beckman”.\n\n**Art. 1º** - Fica concedida.\n\n"
                          "PLENÁRIO DEPUTADO “NAGIB HAICKEL” DO PALÁCIO “MANUEL BECKMAN”, em 28 de abril de 2022.")
        info = ma.cabecalho_proprio(corpo, "LEI", 1076)
        self.assertEqual((info["pasta"], info["sigla"], info["data"]), ("resolucoes", "res", "2022-04-28"))
        self.assertEqual(ma.titulo_do_ato(info, 1076), "Resolução Legislativa nº 1076, de 28/04/2022")
        self.assertEqual(info["ementa"], "Concede a Medalha do Mérito Legislativo “Manuel Beckman”.")


class Ementa(unittest.TestCase):
    def ementa(self, corpo, numero=5022):
        return ma.cabecalho_proprio(corpo, "LEI", numero)["ementa"]

    def test_na_linha_da_epigrafe(self):
        self.assertEqual(self.ementa("LEI Nº 5.022 DE 02 DEJULHO DE 1990 Dispõe sobre utilidade pública.\n\nO GOVERNADOR DO ESTADO"),
                         "Dispõe sobre utilidade pública.")

    def test_em_dois_paragrafos(self):
        self.assertEqual(self.ementa("LEI Nº 5.022 DE 2 DE JULHO DE 1990\n\nDispõe sobre as diretrizes para elaboração da\n\nlei orçamentária "
                                     "para 2001.\n\nA GOVERNADORA"), "Dispõe sobre as diretrizes para elaboração da lei orçamentária para 2001.")

    def test_sem_ementa(self):
        self.assertEqual(self.ementa("LEI Nº 5.022 DE 2 DE JULHO DE 1990\n\nO GOVERNADOR DO ESTADO DO MARANHÃO,\n\nFaço saber a todos os seus "
                                     "habitantes\n\nArt. 1º - Fica aberto o crédito suplementar de Cr$ 1.500.000."), "")


if __name__ == "__main__":
    unittest.main()
