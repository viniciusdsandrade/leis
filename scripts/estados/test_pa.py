"""Atos do Pará: a data (epígrafe com as letras separadas ou coladas, fecho, e o que não dá data), a listagem e o arquivo
que a ALEPA troca por outro."""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pa  # noqa: E402


class Epigrafe(unittest.TestCase):
    def confere(self, pasta, linha, esperado):
        self.assertEqual(pa.epigrafe("ASSEMBLÉIA LEGISLATIVA - ASSESSORIA TÉCNICA\n\n" + linha, pasta), esperado, linha)

    def test_formas(self):
        self.confere("leis-ordinarias", "LEI N° 9.016, DE 30 DE JANEIRO DE 2020", ("9016", "2020-01-30"))
        self.confere("decretos", "D E C R E T O Nº 2.640, DE 9 DE DEZEMBRO DE 2010.", ("2640", "2010-12-09"))
        self.confere("leis-ordinarias", "L E I Nº 6.569, DE 6 DE AGOSTO DE 2003.", ("6569", "2003-08-06"))
        self.confere("leis-ordinarias", "LEI N° 1.369, DE 13 DE AGÔSTO DE 1956. Fica o Poder Executivo autorizado", ("1369", "1956-08-13"))
        self.confere("leis-ordinarias", "LEI N° 3.084, DE 11DE NOVEMBRO DE 1964", ("3084", "1964-11-11"))
        self.confere("leis-ordinarias", "LEI N. 990, DE 28 DE JANEIRO DE1955", ("990", "1955-01-28"))
        self.confere("leis-ordinarias", "LEI N. 1.418, 04 DE DEZEMBRO DE 2009.", ("1418", "2009-12-04"))
        self.confere("leis-ordinarias", "LEI N. 1.162-A, DE 20 DE JUNHO DE 1953", ("1162", "1953-06-20"))
        self.confere("decretos", "DECRETO N.º 320, DE 23/05/95 \\*Este Decreto foi ALTERADO pelo Decreto nº 403 de 29 de junho de 1995",
                     ("320", "1995-05-23"))
        self.confere("decretos-legislativos", "DECRETO LEGISLATIVO N° 15/85 – 11 DE JUNHO DE 1985", ("15", "1985-06-11"))
        self.confere("decretos-legislativos", "DECRETO LEGISLATIVO N. 11/76 DE 08 DE 04 DE 1976", ("11", "1976-04-08"))
        self.confere("decretos-legislativos", "DECRETO LEGISLATIVO Nº 08, DE 27 DE MAI0 DE 1996.", ("08", "1996-05-27"))
        self.confere("decretos", "DECRETO Nº 1.930, DE 07 DE DEZEMBROO DE 2005.\\*", ("1930", "2005-12-07"))

    def test_chamada_de_nota_mes_torto_e_ano_com_ponto(self):
        self.confere("leis-ordinarias", "(\\*) LEI N° 801, DE 31 DE AGOSTO DE 1954 Autoriza o Poder Executivo", ("801", "1954-08-31"))
        self.confere("leis-ordinarias", "LEI N° 4.448, DE 20 DE DEZMBRO DE 1972", ("4448", "1972-12-20"))
        self.confere("leis-ordinarias", "LEI N° 4.562, DE 16 DE DEZEMBRIO DE 1.974", ("4562", "1974-12-16"))

    def test_na_mesma_linha_do_cabecalho(self):
        self.assertEqual(pa.epigrafe("ASSEMBLEIA LEGISLATIVA – ASSESSORIA TÉCNICA L E I Nº 6.995, DE 23 DE JULHO DE 2007.", "leis-ordinarias"),
                         ("6995", "2007-07-23"))

    def test_em_duas_linhas(self):
        self.confere("leis-ordinarias", "LEI Nº 384,\n\nDE 9 DE JULHO DE 1951", ("384", "1951-07-09"))

    def test_sem_dia_nao_e_epigrafe_com_data(self):
        self.confere("decretos", "DECRETO Nº 3.586 DE DEZEMBRO DE 1984.", None)

    def test_lei_citada_no_decreto_legislativo(self):
        self.confere("decretos-legislativos", "Lei nº 5.207 de 18.12.84 e Resolução nº 05/85 de 07.01.85, para ocupar o cargo", None)


class Data(unittest.TestCase):
    def test_epigrafe_do_numero(self):
        self.assertEqual(pa.data_da_norma("LEI Nº 384, DE 9 DE JULHO DE 1951\n\nBelém, 3 de julho de 1951", "leis-ordinarias", "384", "1951"),
                         ("1951-07-09", "epígrafe"))

    def test_epigrafe_de_outro_numero_nao_da_data(self):
        self.assertEqual(pa.data_da_norma("DECRETO Nº 346, DE 3 DE FEVEREIRO DE 2012.\n\nPALÁCIO DO GOVERNO, 3 de fevereiro de 2012.",
                                          "decretos", "347", "2012"), ("", "epígrafe de outro número"))

    def test_fecho_do_ano(self):
        corpo = "DECRETO LEGISLATIVO Nº 466/85.\n\na partir de 01 de fevereiro de 1985.\n\nBelém, 30 de janeiro de 1985."
        self.assertEqual(pa.data_da_norma(corpo, "decretos-legislativos", "466", "1985"), ("1985-01-30", "fecho"))

    def test_fechos_diferentes_nao_dao_data(self):
        corpo = "DECRETO LEGISLATIVO Nº 466/85.\n\nBelém, 30 de janeiro de 1985.\n\nBelém, 2 de março de 1985."
        self.assertEqual(pa.data_da_norma(corpo, "decretos-legislativos", "466", "1985"), ("", "nenhuma"))

    def test_ano_da_epigrafe(self):
        fecho = "\n\nPalácio do Governo, 14 de janeiro de 2005."
        self.assertEqual(pa.data_da_norma("L E I Nº 6.712, DE 14 DE JANEIRO DE 2004." + fecho, "leis-ordinarias", "6712", "2005"),
                         ("2005-01-14", "fecho"))
        corpo = "DECRETO N. 6.494-A, DE 31 DE DEZEMBRO DE 1968\n\nPalácio do Governo, 31 de dezembro de 1968"
        self.assertEqual(pa.data_da_norma(corpo, "decretos", "6494A", "1969"), ("1968-12-31", "epígrafe"))

    def test_conferida_nos_atos_vizinhos(self):
        corpo = "LEI N° 4.115, DE 17 DE JUNHO DE 1986 Autoriza\n\nDOE N° 21.327, DE 20/06/1968"
        self.assertEqual(pa.data_da_norma(corpo, "leis-ordinarias", "4115", "1968"), ("1968-06-17", "conferida"))

    def test_numero_como_a_listagem_escreve(self):
        self.assertTrue(pa.mesmo_numero("5810", "5810"))
        self.assertTrue(pa.mesmo_numero("08", "08 - 2"))
        self.assertTrue(pa.mesmo_numero("06", "06_1"))
        self.assertFalse(pa.mesmo_numero("549", "548B"))



class Listagem(unittest.TestCase):
    def test_linha_com_e_sem_arquivo(self):
        html = """<tbody id="tbody-leis"><tr><td class="td-num">Nº 11.380<small>2026</small></td>
        <td><span class="badge bg-primary">Lei Ordinária</span></td><td><div class="td-ementa-txt" title="">Denomina a
        ponte &amp; dá <b>outras</b> providências.</div></td><td></td></tr>
        <tr><td class="td-num"> Nº 08<small>1972</small></td><td><span class="badge">Resoluções</span></td>
        <td><div class="td-ementa-txt">Disciplina a audiência.</div></td><td><a href="arquivos/lei08_1972_88592.pdf">PDF</a></td></tr>
        </tbody>"""
        self.assertEqual(pa.linhas(html), [
            {"numero": "11.380", "ano": "2026", "tipo": "Lei Ordinária", "pdf": "",
             "ementa": "Denomina a ponte & dá outras providências."},
            {"numero": "08", "ano": "1972", "tipo": "Resoluções", "pdf": "arquivos/lei08_1972_88592.pdf",
             "ementa": "Disciplina a audiência."}])

    def test_linha_sem_arquivo_vai_para_as_falhas(self):
        it = {"numero": "11380", "ano": "2026", "tipo": "Lei Ordinária", "pdf": "", "ementa": "Denomina a ponte."}
        self.assertEqual(pa.processar(it), ("sem_texto", {"norma": "Lei Ordinária 11380/2026", "ementa": "Denomina a ponte.",
                                                          "motivo": "a listagem não traz o arquivo"}))


class Acervo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.raiz = tmp.name
        p = mock.patch.object(pa, "RAIZ_ESTADUAIS", self.raiz)
        p.start()
        self.addCleanup(p.stop)

    def ato(self, caminho, numero, data, pdf, corpo):
        arq = os.path.join(self.raiz, "PA", caminho)
        os.makedirs(os.path.dirname(arq), exist_ok=True)
        with open(arq, "w", encoding="utf-8") as f:
            f.write(f'---\nnumero: "{numero}"\ndata: {data}\nfonte: "{pa.BASE}/{pdf}"\n---\n# Decreto\n\n{corpo}\n')
        return arq

    def test_ano_truncado_ja_gravado_e_pulado(self):
        self.ato("decretos/2020/dec-800-202-lei800_202_24516.md", "800", "2020-05-31", "arquivos/lei800_202_24516.pdf", "texto")
        it = {"numero": "800", "ano": "202", "tipo": "Decreto Estadual", "pdf": "arquivos/lei800_202_24516.pdf", "ementa": ""}
        self.assertEqual(pa.processar(it), ("pulado", None))

    def test_arquivo_trocado(self):
        texto = "Abre crédito suplementar no valor que especifica " * 20
        velho = self.ato("decretos/2026/dec-5253-2026-lei5253_2026_17914.md", "5253", "2026-03-11", "arquivos/lei5253_2026_17914.pdf", texto)
        novo = self.ato("decretos/2026/dec-5253-2026-3_DECRETO.md", "5253", "2026-03-11", "arquivos/3_DECRETO.pdf", texto + "fim")
        com_anexo = self.ato("decretos/2026/dec-5503-2026-lei_1.md", "5503", "2026-07-02", "arquivos/lei_1.pdf", texto * 3)
        sem_anexo = self.ato("decretos/2026/dec-5503-2026-2_DECRETO.md", "5503", "2026-07-02", "arquivos/2_DECRETO.pdf", texto)
        outra_data = self.ato("decretos/2026/dec-5300-2026-lei5300_1.md", "5300", "2026-04-01", "arquivos/lei5300_1.pdf", texto)
        self.ato("decretos/2026/dec-5300-2026-lei5300_2.md", "5300", "2026-04-02", "arquivos/lei5300_2.pdf", texto)
        listados = [{"pdf": p} for p in ("arquivos/3_DECRETO.pdf", "arquivos/2_DECRETO.pdf", "arquivos/lei5300_2.pdf")]
        with mock.patch("builtins.print"):
            pa.substituidos(listados, aplicar=True)
        self.assertFalse(os.path.exists(velho))
        for fica in (novo, com_anexo, sem_anexo, outra_data):
            self.assertTrue(os.path.exists(fica), fica)

    def test_data_conferida_nao_volta_para_a_da_epigrafe(self):
        corpo = ("L E I N° 7.490, DE 3 DE NOVEMBRO DE 2010.\n\nEstabelece a obrigatoriedade de serviço de segurança.\n\n"
                 "PALÁCIO CABANAGEM, GABINETE DA PRESIDÊNCIA DA ASSEMBLÉIA LEGISLATIVA DO ESTADO DO PARÁ, EM 27 DE DEZEMBRO DE 2010.")
        conferido = self.ato("leis-ordinarias/2010/lei-7490-2010-a.md", "7490", "2010-12-27", "arquivos/a.pdf", corpo)
        livre = self.ato("leis-ordinarias/2010/lei-7490-2010-b.md", "7490", "2010-12-27", "arquivos/b.pdf", corpo)
        conferidas = {"PA/leis-ordinarias/2010/lei-7490-2010-a.md": {"data": "2010-12-27"}}
        with mock.patch.object(pa, "datas_conferidas", return_value=({}, conferidas)), mock.patch("builtins.print"):
            pa.conferir_datas(aplicar=True)
        with open(conferido, encoding="utf-8") as f:
            self.assertIn("data: 2010-12-27\n", f.read())
        with open(livre, encoding="utf-8") as f:
            self.assertIn("data: 2010-11-03\n", f.read())


if __name__ == "__main__":
    unittest.main()
