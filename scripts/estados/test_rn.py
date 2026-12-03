"""Cabeçalho dos atos do Rio Grande do Norte: o título da listagem, a epígrafe do próprio número e o fecho."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rn  # noqa: E402


class Titulo(unittest.TestCase):
    def confere(self, titulo, esperado, ementa=""):
        self.assertEqual(rn.do_titulo(titulo, ementa)[:2], esperado, titulo)

    def test_formas(self):
        self.confere("Lei Ord. nº 7.742, de 03/09/1999", ("7.742", "1999-09-03"))
        self.confere("Lei Comp. nº 069 de 22/08/1989", ("069", "1989-08-22"))
        self.confere("Lei Ordinária 12.617, de 24.12.2025", ("12.617", "2025-12-24"))
        self.confere("Lei Ordinária 10.988,de 23.09.2021", ("10.988", "2021-09-23"))
        self.confere("Lei Complementar nº 736 de 30.05.2023", ("736", "2023-05-30"))
        self.confere("RESOLUÇÃO Nº 181, DE 18 DE SETEMBRO DE 2025.", ("181", "2025-09-18"))
        self.confere("RESOLUÇÃO Nº 188, de 09 dezembro de 2025.", ("188", "2025-12-09"))
        self.confere("Lei Ord. nº 7.144, de 08/041998", ("7.144", "1998-04-08"))
        self.confere("Lei Ord. nº 8.000, de 1Âº/02/2002", ("8.000", "2002-02-01"))
        self.confere("Lei Ordinária 11.952 de 11.11.24 - Promulgada pela ALRN", ("11.952", "2024-11-11"))
        self.confere("Emenda Constitucional - 20", ("20", ""))

    def test_data_impossivel(self):
        self.confere("Lei Ord. nº 7.098, de 16/112/1997", ("7.098", ""))
        self.confere("Lei Ord. nº 7.740, de 30/18/1999", ("7.740", ""))
        self.confere("Lei Ordinária 11.455, de 12.06.20323", ("11.455", ""))
        self.confere("Lei Ordinária 11.389 de 31.03.3023", ("11.389", ""))

    def test_anexo_publicado_a_parte(self):
        self.confere("Lei Comp. nº 333 - anexo III de 29/06/2006", ("333", "2006-06-29"))
        self.confere("Lei Ordinária 12.853 - LDO - ANEXOS.", ("12.853", "2026-08-07"), "Anexo a Lei Ordinária nº 12.853, 07.08.2026")


class Data(unittest.TestCase):
    def confere(self, esperado, titulo, corpo, lista="leis-ordinarias"):
        _, _, _, _, data, na_fonte = rn.identidade(titulo, "", "https://www.al.rn.leg.br/storage/legislacao/x.pdf", corpo, lista)
        self.assertEqual((data, na_fonte), esperado)

    def test_epigrafe_da_assinatura(self):
        self.confere(("2013-05-29", "2013-05-30"), "Lei Ord. nº 9.718, de 30/05/2013",
                     "LEI Nº 9.718, DE 29 DE MAIO DE 2013.\n\nPalácio de Despachos de Lagoa Nova, em Natal, 29 de maio de 2013.")
        self.confere(("2023-03-31", "3023-03-31"), "Lei Ordinária 11.389 de 31.03.3023", "LEI Nº 11.389, DE 31 DE MARÇO DE 2023.")

    def test_fecho_desmente_a_epigrafe(self):
        self.confere(("2025-12-24", ""), "Lei Ordinária 12.617, de 24.12.2025",
                     "LEI Nº 12.617, DE 25 DE DEZEMBRO DE 2025.\n\nPalácio de Despachos de Lagoa Nova, em Natal/RN, 24 de dezembro de 2025, 204º")

    def test_sequencia_da_numeracao(self):
        self.confere(("2025-06-30", ""), "Lei Ordinária 12.231 de 30.06.2025", "LEI Nº 12.231, DE 30 DE JUNHO DE 2024.\n\nNatal/RN, 30 de junho de 2024")

    def test_lei_citada_nao_da_data(self):
        self.confere(("1995-06-09", ""), "Lei Comp. nº 133 de 09/06/1995",
                     "LEI COMPLEM NTAR N° l33 DE 9\n\nAltera a Lei Complementar nº 122, de 30 de junho de 1994", "leis-complementares")

    def test_epigrafe_de_outra_lei_da_pagina(self):
        self.confere(("1996-08-06", ""), "Lei Ord. nº 6.943, de 06/08/1996", "LEI Nº 6.942, DE 5 DE AGOSTO DE 1996.\n\nLEI Nº 6.943, DE 06 DE AGOSTO DE 1996.")


class Destino(unittest.TestCase):
    def test_lei_listada_entre_as_complementares(self):
        pasta, prefixo, tipo, numero, data, _ = rn.identidade("Lei Ord. nº 6.924, de 01/08/1996", "", "https://x/legislacao//6.924.pdf", "", "leis-complementares")
        self.assertEqual((pasta, tipo), ("leis-ordinarias", "Lei Ordinária"))
        self.assertEqual(rn.destino(pasta, prefixo, numero, data, "https://x/legislacao//6.924.pdf"),
                         ("leis-ordinarias", "1996", "lei-6924-1996-08-01-6.924"))

    def test_endereco(self):
        self.assertEqual(rn.endereco("https://x/storage/legislacao//Lei nº 9.427.pdf"), "https://x/storage/legislacao//Lei%20n%C2%BA%209.427.pdf")
        self.assertEqual(rn.endereco("https://x/storage/legislacao/legislacao/2024/a.pdf"), "https://x/storage/legislacao/2024/a.pdf")
        self.assertEqual(rn.endereco("https://x/Lei%20Ord.%209.pdf"), "https://x/Lei%20Ord.%209.pdf")

    def test_sem_data(self):
        self.assertEqual(rn.destino("leis-ordinarias", "lei", "", "", "https://x/legislacao/2019/07/abc.pdf"), ("leis-ordinarias", "2019", "lei-sn-2019-abc"))


if __name__ == "__main__":
    unittest.main()
