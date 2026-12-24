"""A data da epígrafe no lugar da data da publicação que a ficha traz."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import data_da_epigrafe as d  # noqa: E402

LEI = "PODER LEGISLATIVO\n\nLEI N. 5.509, DE 1.º DE JULHO DE 2021.\n\n**Art. 1.º** Fica criado o Selo.\n"


class DataDaEpigrafe(unittest.TestCase):
    def test_grafias(self):
        for corpo, numero, data in ((LEI, "5509", "2021-07-01"), ("LEI Nº 11.071, DE 26 DE DEZEMBRO DE 2019 - D.O. 27.12.19.", "11071", "2019-12-26"),
                                    ("**DECRETO LEGISLATIVO N° 772, DE 6 DE DEZEMBRO DE 2017.**", "772", "2017-12-06"),
                                    ("Lei nº 2, de 31 de fevereiro de 2019", "2", None), (LEI, "5510", None), (LEI, "", None),
                                    ("Altera a Lei nº 7, de 3 de maio de 2019", "7", None),
                                    ("DECRETO MUNICIPAL Nº3831/2026, DE 25/03/2026.", "3831", "2026-03-25"), ("DECRETO N° 13.728/2026 DE 13/10/2026", "13728", "2026-10-13"),
                                    ("LEI MUNICIPAL Nº 4.255, DE DEZOITO DE MARÇO DE 2026.", "4255", "2026-03-18"), ("LEI Nº 8, DE VINTE E TRÊS DE ABRIL DE 2026", "8", "2026-04-23"),
                                    ("DECRETO Nº 10/12/2025", "10", None), ("DECRETO Nº 5, DE 31/02/2026", "5", None), ("LEI Nº 9/2026\nPublicada em 05/05/2026", "9", None)):
            self.assertEqual(d.data_da_epigrafe(corpo, numero), data, corpo)

    def test_so_a_data_da_publicacao_da_lugar_a_da_epigrafe(self):
        self.assertEqual(d.data_da_norma("2021-07-05", LEI, "5509"), "2021-07-01")
        for data in ("2021-07-01", "2021-06-30", "2021-08-01", "2020-07-02", "", None):
            self.assertIsNone(d.data_da_norma(data, LEI, "5509"), data)
        self.assertIsNone(d.data_da_norma("2021-07-05", "> Texto obtido por OCR a partir de PDF escaneado.\n\n" + LEI, "5509"))

    def test_a_data_da_ficha_que_esta_no_fecho_vence_a_epigrafe(self):
        corpo = ("DECRETO Nº 48.012, DE 1 DE MAIO DE 2011.\n\n" + "**Art. 1º** Fica aberto o crédito suplementar. " * 12 +
                 "\n\nPALÁCIO PIRATINI, em Porto Alegre, 11 de maio de 2011.\n")
        self.assertIsNone(d.data_da_norma("2011-05-11", corpo, "48012"))
        self.assertEqual(d.data_da_norma("2011-05-12", corpo, "48012"), "2011-05-01")

    def test_titulo(self):
        self.assertEqual(d.titulo_com_a_data("Lei nº 5.509, de 05 de julho de 2021", "2021-07-05", "2021-07-01"), "Lei nº 5.509, de 01 de julho de 2021")
        self.assertEqual(d.titulo_com_a_data("Lei nº 11071, de 27/12/2019", "2019-12-27", "2019-12-26"), "Lei nº 11071, de 26/12/2019")
        self.assertIsNone(d.titulo_com_a_data("Lei nº 5.509", "2021-07-05", "2021-07-01"))

    def test_campos_do_coletor(self):
        meta = [("titulo", "Lei nº 5.509, de 05 de julho de 2021"), ("numero", 5509), ("data", "2021-07-05"), ("ementa", "")]
        titulo, novos = d.corrigir(meta[0][1], meta, LEI)
        self.assertEqual(titulo, "Lei nº 5.509, de 01 de julho de 2021")
        self.assertEqual(novos, [("titulo", titulo), ("numero", 5509), ("data", "2021-07-01"), ("data_da_ficha", "2021-07-05"), ("ementa", "")])
        self.assertEqual(d.corrigir("Outra", meta, "texto"), ("Outra", meta))

    def test_arquivo(self):
        antigo = ('---\ntitulo: "Lei nº 5.509, de 05 de julho de 2021"\nnumero: "5509"\ndata: 2021-07-05\nbaixado_em: 2026-10-13\n---\n'
                  "# Lei nº 5.509, de 05 de julho de 2021\n\n" + LEI)
        novo = d.arquivo_corrigido(antigo)
        self.assertEqual(novo, antigo.replace("05 de julho", "01 de julho").replace("data: 2021-07-05", "data: 2021-07-01\ndata_da_ficha: 2021-07-05"))
        self.assertIsNone(d.arquivo_corrigido(novo))

    def test_pelo_fecho(self):
        corpo = "RESOLUÇÃO Nº 3.116, DE 26 DE MAIO DE 2013.\n\n" + "Concede título. " * 30 + "\n\nAssembleia Legislativa do Estado, em Cuiabá, 26 de maio de 2013.\n"
        self.assertEqual(d.data_pelo_fecho("2013-06-28", corpo, "3116"), "2013-05-26")
        self.assertIsNone(d.data_pelo_fecho("2014-05-26", corpo, "3116"))  # o ano fica com a ficha
        self.assertIsNone(d.data_pelo_fecho("2013-06-28", corpo.replace("26 de maio de 2013.\n", "28 de junho de 2013.\n"), "3116"))
        self.assertIsNone(d.data_pelo_fecho("2013-06-28", corpo + "\nCuiabá, 28 de junho de 2013.\n", "3116"))
        arquivo = f'---\ntitulo: "Resolução nº 3116/2013"\nnumero: "3116"\ndata: 2013-06-28\n---\n# Resolução nº 3116/2013\n\n{corpo}'
        self.assertIn("\ndata: 2013-05-26\ndata_da_ficha: 2013-06-28\n", d.arquivo_corrigido(arquivo, d.data_pelo_fecho))

    def test_sem_data(self):
        lei = "LEI Nº 2.813/2026\n" + "Dispõe sobre a concessão de estágios. " * 12 + "\nProrrogar, a contar de 01 de janeiro de 2026\n"
        fecho = "Gabinete do Prefeito de Goiana, 09 de março de 2026.\n"
        self.assertEqual(d.data_que_falta(lei + fecho, "2813", "2026", "2026-03-12"), ("2026-03-09", "fecho"))
        self.assertIsNone(d.data_que_falta(lei, "2813", "2026", "2026-03-12"))  # "a contar de" não é fecho
        self.assertIsNone(d.data_que_falta(lei + fecho, "2813", "2026", None))  # só o fecho, sem a publicação para conferir
        self.assertIsNone(d.data_que_falta(lei + fecho, "2813", "2026", "2026-03-08"))  # assinada depois de publicada
        self.assertIsNone(d.data_que_falta(lei + fecho, "2813", "2025", "2026-03-12"))
        self.assertIsNone(d.data_que_falta(lei + fecho + "Goiana, 10 de março de 2026\n", "2813", "2026", "2026-03-12"))
        for rodape in ("DOE Nº 25.462, DE 12/03/2026.", "DOE Nº 25.462-A, DE 12 DE MARÇO DE 2026.\n\n\\* Este texto não substitui o publicado."):  # no Pará
            self.assertEqual(d.data_que_falta(lei + fecho + rodape, "2813", "2026", None), ("2026-03-09", "fecho"))
        for rodape in ("DOE Nº 25.462, DE 12/07/2026.", "DOE Nº 25.462, DE 12/03/2026.\nDOE Nº 25.470, DE 20/03/2026.", "DOE ....", "DOE Nº 9, DE 31/02/2026."):
            self.assertIsNone(d.data_que_falta(lei + fecho + rodape, "2813", "2026", None))
        self.assertIsNone(d.data_que_falta(lei + fecho, "2814", "2026", "2026-03-12"))  # o texto é o da 2.813
        com = lei.replace("Nº 2.813/2026", "Nº 2.813, DE 9 DE MARÇO DE 2026")
        self.assertEqual(d.data_que_falta(com + fecho, "2813", "2026", None), ("2026-03-09", "epígrafe"))
        self.assertIsNone(d.data_que_falta(com + fecho.replace("09", "08"), "2813", "2026", "2026-03-12"))
        arquivo = f'---\ntitulo: "LEI Nº 2.813/2026"\nnumero: "2813"\ndata: \nano: "2026"\ndata_publicacao: 2026-03-12\n---\n# LEI Nº 2.813/2026\n\n{lei}{fecho}'
        novo = d.arquivo_datado(arquivo)
        self.assertEqual(novo, arquivo.replace("data: \nano", 'data: 2026-03-09\ndata_obtida_de: "fecho"\nano'))
        self.assertIsNone(d.arquivo_datado(novo))
        for dia, vale in (("9", True), ("10", False)):  # a ementa da ficha traz a epígrafe
            ficha = arquivo.replace("---\n# LEI", f'ementa: "LEI Nº 2.813, DE {dia} DE MARÇO DE 2026. Dispõe sobre estágios."\n---\n# LEI')
            self.assertEqual(bool(d.arquivo_datado(ficha)), vale)

    def test_a_data_ja_conferida_vence_a_epigrafe(self):
        nota = 'observacao_fonte: "A fonte dá a data 1963-09-16; o fecho do texto dá 1963-09-20, e a epígrafe, outra data."\n'
        arquivo = ('---\ntitulo: "Lei Ordinária nº 1962-A, de 20/09/1963"\nnumero: "1962-A"\ndata: 1963-09-20\n{}---\n# Lei Ordinária nº 1962-A, de 20/09/1963\n\n'
                   'LEI Nº 1.962-A DE 16 DE SETEMBRO DE 1963\n\n**Art. 1º** O ensino.\n')
        self.assertIn("data: 1963-09-16\ndata_da_ficha: 1963-09-20\n", d.arquivo_corrigido(arquivo.format("")))
        self.assertIsNone(d.arquivo_corrigido(arquivo.format(nota)))

    def test_a_data_nova_cabe_entre_as_vizinhas(self):
        serie = {111: [{"1998-01-12"}], 112: [{"1998-01-12", "1998-04-12"}], 126: [{"1998-07-30"}], 127: [{"1998-08-03", "1998-01-03"}], 128: [{"1998-09-25"}]}
        self.assertFalse(d.cabe_na_sequencia(127, "1998-08-03", "1998-01-03", serie))
        self.assertTrue(d.cabe_na_sequencia(127, "1998-08-03", "1998-08-13", serie))
        self.assertTrue(d.cabe_na_sequencia(5, "1998-08-03", "1998-01-03", serie))


if __name__ == "__main__":
    unittest.main()
