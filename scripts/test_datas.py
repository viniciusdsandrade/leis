import unittest

from datas import data_do_texto, mes_do_nome


class DataDaEpigrafe(unittest.TestCase):
    def casos(self, *pares):
        for linha, numero, data in pares:
            with self.subTest(linha):
                self.assertEqual(data_do_texto(linha, numero=numero), data)

    def test_data_por_extenso(self):
        self.casos(("EMENDA CONSTITUCIONAL Nº 38, DE 16 DE DEZEMBRO DE 2013", "38", "2013-12-16"),
                   ("LEI Nº 07, 29 de dezembro de 1993", "7", "1993-12-29"),
                   ("PORTARIA Nº 1.033, DE 22 outubro DE 2026", "1033", "2026-10-22"))

    def test_sem_o_de_antes_do_ano(self):
        self.casos(("**LEI Nº 18.204, DE 3 DE JULHO 2023.**", "18204", "2023-07-03"),
                   ("DECRETO-LEI N° 59 DE 26 DE JULHO 1969.", "59", "1969-07-26"))

    def test_de_colado_ou_trocado(self):
        self.casos(("LEI Nº 11.911 DE 22 DEDEZEMBRO DE 2000.", "11911", "2000-12-22"),
                   ("LEI Nº 12.392, DE 20 DEJUNHODE 2003.", "12392", "2003-06-20"),
                   ("LEI Nº 9.349, DE 5 DE DEOUTUBRO DE 1983.", "9349", "1983-10-05"),
                   ("DECRETO-LEI N° 6, DE 28 DE MARCODE 1969.", "6", "1969-03-28"),
                   ("LEI Nº 11.445, DE 7 DE JULHO DE1997.", "11445", "1997-07-07"),
                   ("LEI Nº 5.969, DE 5 DE MAIO E 1967.", "5969", "1967-05-05"),
                   ("LEI Nº 10, 22 DEZEMBRO DE 2000", "10", "2000-12-22"))

    def test_numero_com_espaco_virgula_ou_letra(self):
        self.casos(("DECRETO Nº 57. 600, DE 29 DE OUTUBRO DE 2024.", "57600", "2024-10-29"),
                   ("LEI Nº 11,220 DE 27 DE JUNHO DE 1995.", "11220", "1995-06-27"),
                   ("LEI Nº 11 632, DE 28 DE JANEIRO DE 1999.", "11632", "1999-01-28"),
                   ("LEI Nº 5.534- A, DE 11 DE MAIO DE 1965.", "5534-A", "1965-05-11"))

    def test_numero_de_outro_ato_nao_da_data(self):
        self.casos(("DECRETO Nº 59.546, DE 7 DE OUTUBRO DE 2025.", "59545", None),
                   ("LEI Nº 1, 2 DE JANEIRO DE 1990", "12", None))

    def test_mes_com_uma_letra_errada_so_se_pedido(self):
        for nome, mes in (("SETEMRO", 9), ("DEZERMBRO", 12), ("NOVEMBR", 11), ("outubto", 10)):
            self.assertEqual(mes_do_nome(nome, aproximado=True), mes)
            self.assertIsNone(mes_do_nome(nome))
        epigrafe = "LEI Nº 6.001, DE 6 DE SETEMRO DE 1967."
        self.assertIsNone(data_do_texto(epigrafe, numero="6001"))
        self.assertEqual(data_do_texto(epigrafe, numero="6001", mes_aproximado=True), "1967-09-06")

    def test_mes_duvidoso_nao_da_data(self):
        for nome in ("JUHO", "jumho", "mai", "artigos", "de"):
            self.assertIsNone(mes_do_nome(nome, aproximado=True))
        self.assertIsNone(data_do_texto("LEI Nº 5.564, DE 16 DE JUHO DE 1965.", numero="5564", mes_aproximado=True))


if __name__ == "__main__":
    unittest.main()
