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
                                    ("Altera a Lei nº 7, de 3 de maio de 2019", "7", None)):
            self.assertEqual(d.data_da_epigrafe(corpo, numero), data, corpo)

    def test_so_a_data_da_publicacao_da_lugar_a_da_epigrafe(self):
        self.assertEqual(d.data_da_norma("2021-07-05", LEI, "5509"), "2021-07-01")
        for data in ("2021-07-01", "2021-06-30", "2021-08-01", "2020-07-02", "", None):
            self.assertIsNone(d.data_da_norma(data, LEI, "5509"), data)
        self.assertIsNone(d.data_da_norma("2021-07-05", "> Texto obtido por OCR a partir de PDF escaneado.\n\n" + LEI, "5509"))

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


if __name__ == "__main__":
    unittest.main()
