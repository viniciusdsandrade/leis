"""Testes do coletor do Amapá (ap.py): recorte da página, data, epígrafe de outro ato e releitura."""
import gzip
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ap  # noqa: E402
from releitura import Retida  # noqa: E402

PAGINA = ('<html><body><nav>Institucional</nav><section class="app"><div><div><div><div class="container-impressao">\n'
          "<p>Referente ao Projeto de Lei nº 0001/20-AL</p><p><strong>LEI Nº 2.500, DE 10 DE MARÇO DE 2020</strong></p>"
          "<p>Institui o Dia do Extrativista.</p><p>Art. 1&ordm; Fica instituído o dia.</p>"
          "<table><tr><td>a</td><td>b</td></tr></table><p>Macapá, 10 de março de 2020.</p>\n"
          "</div>\n</div>\n</div>\n</div>\n</section><footer>INSTITUCIONAL/SERVIÇOS</footer></body></html>")


class Recorte(unittest.TestCase):
    def test_so_o_bloco_do_texto(self):
        md = ap.converter(PAGINA)
        self.assertTrue(md.startswith("Referente ao Projeto de Lei nº 0001/20-AL"), md)
        self.assertTrue(md.endswith("Macapá, 10 de março de 2020."), md)
        self.assertNotIn("Institucional", md)

    def test_pagina_sem_o_bloco_e_retida(self):
        with self.assertRaises(Retida):
            ap.converter("<html><body><p>Servidor indisponível</p></body></html>")

    def test_sem_moldura(self):
        corpo = "Institucional\n\nA História\n\nLei nº 1 - Texto Integral\n\n🖨️\n\nArt. 1º Fica.\n\nINSTITUCIONAL/SERVIÇOS\n\nContatos"
        self.assertEqual(ap.sem_moldura(corpo), "Art. 1º Fica.")
        self.assertEqual(ap.sem_moldura("Art. 1º Fica."), "Art. 1º Fica.")


class Titulo(unittest.TestCase):
    def test_formas_da_listagem(self):
        for titulo, esperado in {
                "Lei Ordinária nº 1029, de 13/07/06": ("1029", "2006-07-13", "2006"),
                "Lei Ordinária nº 2969, 14/12/2023": ("2969", "2023-12-14", "2023"),
                "Resolução nº 0143, de 02.09.2015": ("0143", "2015-09-02", "2015"),
                "Decreto Legislativo nº 0505, de 13/02;2012": ("0505", "2012-02-13", "2012"),
                "Decreto Legislativo nº 0847, de 0910/18": ("0847", "2018-10-09", "2018"),
                "Lei Ordinária nº 0849, de 3O/08/04": ("0849", "2004-08-30", "2004"),
                "Lei Ordinária nº 3421, de 08/012026": ("3421", "2026-01-08", "2026"),
                "Decreto Legislativo nº 1160/18/04/2023": ("1160", "2023-04-18", "2023"),
                "Decreto Legislativo nº Nº0100/1999": ("0100", "", "1999"),
                "Resolução nº 0159": ("0159", "", ""),
                "Lei Ordinária nº 0411 de 31/03/98": ("0411", "1998-03-31", "1998"),
                "Decreto Legislativo nº 0052, de 31/09/95": ("0052", "1995-09-31", "1995")}.items():
            self.assertEqual(ap.numero_e_data_do_titulo(titulo), esperado, titulo)

    def test_data_impossivel_ou_futura_nao_vale(self):
        self.assertEqual(ap.valida("1995-09-31"), "")
        self.assertEqual(ap.valida("2999-01-01"), "")
        self.assertEqual(ap.valida("2000-02-29"), "2000-02-29")


class Epigrafe(unittest.TestCase):
    def test_formas(self):
        for texto, esperado in {
                "**LEI Nº. 1.306 DE 18 DE FEVEREIRO DE 2009.**": ("1306", "2009-02-18"),
                "LEI N. º 0398, DE 18 DE DEZEMBRO DE 1997.": ("398", "1997-12-18"),
                "LEI N. 1.418, 04 DE DEZEMBRO DE 2009.": ("1418", "2009-12-04"),
                "DECRETO LEGISLATIVO Nº 0691, DE 1º DE NOVEMBRO DE 2017": ("691", "2017-11-01"),
                "DECRETO LEGISLATIVO N.º 0052, DE 31 DE SETEMBRO DE 1994": ("52", ""),
                "Referente ao Projeto de Decreto Legislativo n.º 0002/01-AL DECRETO LEGISLATIVO Nº 0126, DE 08 DE JULHO DE 2002":
                    ("126", "2002-07-08")}.items():
            self.assertEqual(ap.epigrafe(texto)[:2], esperado, texto)

    def test_lei_citada_no_meio_nao_e_epigrafe(self):
        self.assertIsNone(ap.epigrafe("Altera a Lei nº 0892, de 12 de maio de 2005, e dá outras providências."))
        self.assertIsNone(ap.epigrafe("Referente ao Projeto de Lei nº 0001/20-AL"))

    def test_projeto(self):
        self.assertTrue(ap.do_projeto("**PROJETO DE LEI Nº 0040/15-AL**\n\nArt. 1º"))
        self.assertTrue(ap.do_projeto("REDAÇÃO FINAL\n\nPROJETO DE LEI"))
        self.assertFalse(ap.do_projeto("Referente ao Projeto de Lei nº 0040/15-AL"))


class Data(unittest.TestCase):
    def test_epigrafe_que_cabe_na_publicacao_corrige_o_titulo(self):
        self.assertEqual(ap.data_da_norma("1998-08-09", "1999-08-09", "1999-08-09"), "1999-08-09")
        self.assertEqual(ap.data_da_norma("2003-08-28", "2003-08-27", "2003-08-28"), "2003-08-27")

    def test_epigrafe_que_nao_cabe_na_publicacao_nao_vale(self):
        self.assertEqual(ap.data_da_norma("2002-01-02", "2001-01-02", "2002-01-02"), "2002-01-02")
        self.assertEqual(ap.data_da_norma("2005-03-08", "2005-03-09", "2005-03-08"), "2005-03-08")

    def test_sem_publicacao_vale_a_epigrafe_do_mesmo_ano(self):
        self.assertEqual(ap.data_da_norma("2005-11-28", "2005-11-23", ""), "2005-11-23")
        self.assertEqual(ap.data_da_norma("2006-02-22", "1997-02-22", ""), "2006-02-22")

    def test_sem_epigrafe_a_publicacao_corrige_o_mes_ou_o_ano(self):
        self.assertEqual(ap.data_da_norma("2012-11-28", "", "2011-11-28"), "2011-11-28")
        self.assertEqual(ap.data_da_norma("2027-05-16", "", "2017-05-16"), "2017-05-16")
        self.assertEqual(ap.data_da_norma("2017-08-10", "", "2017-05-10"), "2017-05-10")
        self.assertEqual(ap.data_da_norma("2016-04-29", "", "2016-04-20"), "2016-04-29")
        self.assertEqual(ap.data_da_norma("2015-06-31", "", "2015-07-15"), "")
        self.assertEqual(ap.data_da_norma("", "", "2015-07-15"), "")


class OutroAto(unittest.TestCase):
    TEXTO = ("DECRETO LEGISLATIVO Nº 0691, DE 1º DE NOVEMBRO DE 2017\n\nConcede Título Mérito Legislativo à Sra. MARIA OTÁLIA DE LIMA "
             "SANTOS, e dá outras providências.")

    def test_epigrafe_do_modelo_com_o_texto_certo(self):
        ementa = "Concede o Título de Mérito Legislativo, à Sra. MARIA OTALIA DE LIMA SANTOS e dá outras providências."
        alheia, outro = ap.de_outro_ato("0695", ementa, self.TEXTO)
        self.assertEqual((alheia, outro), ("DECRETO LEGISLATIVO Nº 0691, DE 1º DE NOVEMBRO DE 2017", False))
        quem = ap.identidade("1", "Decreto Legislativo nº 0695, de 09/03/18", "DOE nº 6638, 09/03/2018", ementa, self.TEXTO)
        self.assertEqual((quem["data"], quem["ano"]), ("2018-03-09", "2018"))
        self.assertIn("a de outro ato", ap.observacao(quem))

    def test_texto_de_outro_homenageado(self):
        ementa = "Concede Título de Cidadão Amapaense ao Sr. Francisco Napoleão Ximenes Neto."
        self.assertEqual(ap.de_outro_ato("0691", ementa, self.TEXTO), ("", True))

    def test_lei_de_outro_numero_e_outra_ementa(self):
        texto = "LEI Nº 1.634, DE 29 DE MARÇO DE 2012.\n\nConsidera de interesse público a Liga dos Conselhos Comunitários."
        ementa = "Considera bem histórico, para fins de tombamento, a Festa de São Tiago."
        self.assertTrue(ap.de_outro_ato("1734", ementa, texto)[1])
        self.assertFalse(ap.de_outro_ato("1634", ementa, texto)[1])  # a listagem resume a ementa a seu modo


class Releitura(unittest.TestCase):
    CABECALHO = ('---\ntitulo: "Lei Ordinária nº 2500, 10/03/2020"\nuf: "AP"\ntipo: "Lei Ordinária"\nnumero: ""\ndata: ""\n'
                 'ementa: "Institui o Dia do Extrativista."\nversao_texto: "texto integral do e-Legis"\n'
                 'publicacao: "DOE nº 7123, 11/03/2020"\n'
                 'fonte: "https://elegis.al.ap.leg.br/portal/proposicao/77/texto-integral"\nbaixado_em: 2026-10-13\n---\n'
                 "# Lei Ordinária nº 2500, 10/03/2020\n\n")

    def reler(self, corpo, pagina=PAGINA):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "AP", "leis-ordinarias", "sem-ano", "lei-sn-sem-ano-p77.md")
            os.makedirs(os.path.dirname(caminho))
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(self.CABECALHO + corpo + "\n")
            cache = os.path.join(pasta, "AP", "_fonte", "respostas")
            os.makedirs(cache)
            with gzip.open(os.path.join(cache, "77.html.gz"), "wb") as f:
                f.write(pagina.encode())
            with mock.patch.object(ap, "RAIZ_ESTADUAIS", pasta):
                situacao, md, texto, quem = ap.reler_ato(caminho, "2026-12-03")
            return situacao, os.path.relpath(md, pasta), texto

    def test_tira_o_portal_da_o_numero_a_data_e_o_caminho(self):
        situacao, md, texto = self.reler("Institucional\n\n🖨️\n\n" + ap.converter(PAGINA) + "\n\nINSTITUCIONAL/SERVIÇOS\n\nContatos")
        self.assertEqual(situacao, "igual")
        self.assertEqual(md, "AP/leis-ordinarias/2020/lei-2500-2020-p77.md")
        self.assertIn('numero: "2500"\ndata: 2020-03-10\n', texto)
        self.assertIn("baixado_em: 2026-10-13\n---\n# Lei Ordinária nº 2500, 10/03/2020\n\nReferente ao Projeto", texto)
        self.assertNotIn("Institucional", texto)
        self.assertNotIn("SERVIÇOS", texto)

    def test_texto_que_a_pagina_acrescenta(self):
        situacao, _, texto = self.reler("🖨️\n\nReferente ao Projeto de Lei nº 0001/20-AL\n\nINSTITUCIONAL/SERVIÇOS")
        self.assertEqual(situacao, "com texto novo")
        self.assertIn("Fica instituído o dia.", texto)
        self.assertIn("baixado_em: 2026-12-03", texto)

    def test_texto_que_a_pagina_nao_traz_fica(self):
        a_mais = "\n\n".join(f"Art. {n}º Dispositivo que só o arquivo gravado traz, de número {n}." for n in range(2, 12))
        situacao, _, texto = self.reler("🖨️\n\n" + ap.converter(PAGINA) + "\n\n" + a_mais + "\n\nINSTITUCIONAL/SERVIÇOS")
        self.assertTrue(situacao.startswith("a página não traz"), situacao)
        self.assertIn("de número 11.", texto)

    def test_pagina_sem_texto_vira_ficha(self):
        vazia = PAGINA[:PAGINA.index("<p>Referente")] + PAGINA[PAGINA.index("\n</div>"):]
        _, _, texto = self.reler("Institucional\n\n🖨️\n\nINSTITUCIONAL/SERVIÇOS", vazia)
        self.assertIn(f'versao_texto: "{ap.VERSAO_FICHA}"', texto)
        self.assertTrue(texto.endswith(ap.SEM_TEXTO + "\n"))

    def test_texto_do_projeto(self):
        pagina = PAGINA.replace("<p>Referente ao Projeto de Lei nº 0001/20-AL</p><p><strong>LEI Nº 2.500, DE 10 DE MARÇO DE 2020</strong></p>",
                                "<p>PROJETO DE LEI Nº 0001/20-AL</p>")
        _, md, texto = self.reler("🖨️\n\n" + ap.converter(pagina) + "\n\nINSTITUCIONAL/SERVIÇOS", pagina)
        self.assertIn(ap.VERSAO_DO_PROJETO, texto)
        self.assertIn("data: 2020-03-10\n", texto)  # a data do título, que é a da lei
        self.assertEqual(md, "AP/leis-ordinarias/2020/lei-2500-2020-p77.md")


if __name__ == "__main__":
    unittest.main()
