"""Cabeçalho dos atos de Santa Catarina: catálogo da ALESC, epígrafe, fecho e ficha de decreto sem o texto."""
import gzip
import hashlib
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sc  # noqa: E402


def pagina(og):
    return f'<html><head><meta property="og:title" content="{og}"></head><body></body></html>'


class Epigrafe(unittest.TestCase):
    def confere(self, linha, numero, data, sufixo="", ano=None):
        self.assertEqual(sc.epigrafe(linha), (numero, sufixo, data, data[:4] if ano is None else ano), linha)

    def test_forma_comum(self):
        self.confere("LEI Nº 16.121, DE 13 DE SETEMBRO DE 2013", "16121", "2013-09-13")
        self.confere("**DECRETO No 5.979, de 5 de dezembro de2002**", "5979", "2002-12-05")
        self.confere("DECRETO N0 3.898, de 01 de dezembro de 1977", "3898", "1977-12-01")
        self.confere("DECRETO N° 1757-A, de 17 de novembro de 1975", "1757", "1975-11-17", "A")
        self.confere("LEI Nº 16.516, DE 5 DEZEMBRO DE 2014", "16516", "2014-12-05")

    def test_numero_com_espaco_ou_letra(self):
        self.confere("LEI Nº 4 998, de 17 de maio de 1974", "4998", "1974-05-17")
        self.confere("LEI Nº 1 .414, de 24 de janeiro de 1956", "1414", "1956-01-24")
        self.confere("LEI Nº l.45l, de 4 de abril de 1956", "1451", "1956-04-04")
        self.confere("DECRETO Nº 14.048, de2l de maio de 1981", "14048", "1981-05-21")

    def test_tipo_com_erro_de_digitacao(self):
        self.confere("LEI PROMULGADANº 8.549, de 29 de março de 1992", "8549", "1992-03-29")
        self.confere("LEI COMPLEMENTAR POMULGADA Nº 77, de 12 de janeiro de 1993", "77", "1993-01-12")
        self.confere("LEI COMPLEMENAR Nº 377, de 17 de abril de 2007", "377", "2007-04-17")
        self.confere("LEIº 5.854, de 15 de abril de 1981", "5854", "1981-04-15")

    def test_decreto_com_a_sigla_da_secretaria(self):
        self.confere("DECRETO N/SEF – 28-08-75/n° 848", "848", "1975-08-28")
        self.confere("DECRETO E/SEA – 20 – 10/75/N. 1171.", "1171", "1975-10-20")
        self.confere("DECRETO N/ST0/ 31-12-75/ n° 1663", "1663", "1975-12-31")
        self.confere("DECRETO GE – 1.234 de 5-6-62", "1234", "1962-06-05")

    def test_resolucao_de_orgao_traz_so_o_ano(self):
        self.confere("RESOLUÇÃO GGG Nº 012/2023", "12", "", ano="2023")
        self.confere("RESOLUÇÃO CTIC Nº 02/06", "2", "", ano="2006")
        self.confere("RESOLUÇÃO DP Nº 1190, de 15 de setembro de 1993", "1190", "1993-09-15")

    def test_numero_que_caiu_para_a_linha_de_baixo(self):
        self.confere("DECRETO N\n\no\n\n4.160, de 29 de março de 2006", "4160", "2006-03-29")

    def test_sem_epigrafe(self):
        self.assertIsNone(sc.epigrafe("Procedência: Governamental\n\nNatureza: PL 201/05"))


class Fecho(unittest.TestCase):
    def test_datas_na_ordem_do_texto(self):
        texto = "Florianópolis, 1º de junho de 1993\n\nPalácio do Governo, em Florianópolis, 5 de dezembro de 1.975"
        self.assertEqual(sc.fecho(texto), ["1993-06-01", "1975-12-05"])


class Catalogo(unittest.TestCase):
    def test_lei_e_decreto(self):
        c = sc.catalogo(pagina("Lei Promulgada nº 310, de 18 de setembro de 1957"))
        self.assertEqual((c["tipo"][2], c["numero"], c["data"]), ("leip", "310", "1957-09-18"))
        c = sc.catalogo(pagina("DEC-001182 21/10/1975"))
        self.assertEqual((c["tipo"][2], c["numero"], c["data"]), ("dec", "1182", "1975-10-21"))
        c = sc.catalogo(pagina("RES-000001 23/01/2025"))
        self.assertEqual((c["tipo"][2], c["numero"], c["data"]), ("res", "1", "2025-01-23"))

    def test_sem_data(self):
        c = sc.catalogo(pagina("Lei nº 1285, de sem data"))
        self.assertEqual((c["numero"], c["data"]), ("1285", ""))


class Cabecalho(unittest.TestCase):
    def test_o_catalogo_manda_sobre_o_resto_do_modelo_do_word(self):
        # o dc:title e o Emissao do documento são os da lei 19.493, de que ele foi copiado
        d = sc.cabecalho(pagina("LEI Nº 19.510, DE 22 DE OUTUBRO DE 2025"), "LEI Nº 19.510, DE 22 DE OUTUBRO DE 2025\n\nArt. 1º",
                         "LEI Nº 19.493, DE 21 DE OUTUBRO DE 2025")
        self.assertEqual((d["titulo"], d["numero"], d["data"]), ("LEI Nº 19.510, DE 22 DE OUTUBRO DE 2025", "19510", "2025-10-22"))

    def test_epigrafe_com_erro_de_digitacao(self):
        # a epígrafe diz 1902; o catálogo e o fecho, 1992
        d = sc.cabecalho(pagina("DEC-002046 22/06/1992"), "DECRETO nº 2.046, de 22 de junho de 1902.", "DECRETO nº 2.046, de 22 de junho de 1902.")
        self.assertEqual((d["titulo"], d["data"]), ("Decreto nº 2.046, de 22 de junho de 1992", "1992-06-22"))

    def test_sem_catalogo_vale_a_epigrafe(self):
        d = sc.cabecalho("<html></html>", "DECRETO N/SEF – 28-08-75/n° 848\n\nO GOVERNADOR", "DECRETO N/SEF – 28-08-75/n° 848")
        self.assertEqual((d["numero"], d["data"], d["titulo"]), ("848", "1975-08-28", "DECRETO N/SEF – 28-08-75/n° 848"))

    def test_resolucao_sem_dia_fica_no_ano_da_epigrafe(self):
        d = sc.cabecalho("<html></html>", "RESOLUÇÃO GGG Nº 012/2023\n\nFlorianópolis, data da assinatura eletrônica.", "RESOLUÇÃO GGG Nº 012/2023")
        self.assertEqual((d["numero"], d["data"], d["ano"]), ("12", "", "2023"))

    def test_lei_promulgada_que_o_catalogo_diz_lei(self):
        linha = "LEI PROMULGADA Nº 991, de 11 de novembro de 1964"
        d = sc.cabecalho(pagina("Lei nº 991, de 11 de novembro de 1964"), linha, linha)
        self.assertEqual((d["tipo"][0], d["titulo"]), ("leis-promulgadas", linha))

    def test_lei_promulgada_nao_e_lei_ordinaria(self):
        d = sc.cabecalho(pagina("Lei Promulgada nº 310, de 18 de setembro de 1957"), "LEI PROMULGADA Nº 310, de 18 setembro de 1957", "LEI Nº 310")
        self.assertEqual(d["tipo"][0], "leis-promulgadas")


class Data(unittest.TestCase):
    def test_o_fecho_decide_entre_o_catalogo_e_a_epigrafe(self):
        self.assertEqual(sc.data_do_ato("1994-06-24", "1994-06-23", ["1994-06-23"]), "1994-06-23")
        self.assertEqual(sc.data_do_ato("1961-12-19", "1961-12-12", ["1961-12-19"]), "1961-12-19")

    def test_sem_fecho_manda_o_catalogo(self):
        self.assertEqual(sc.data_do_ato("1992-06-22", "1902-06-22", []), "1992-06-22")
        self.assertEqual(sc.data_do_ato("", "1964-07-02", ["1964-09-11"]), "1964-07-02")
        self.assertEqual(sc.data_do_ato("", "", ["1962-06-05"]), "1962-06-05")
        self.assertEqual(sc.data_do_ato("", "", ["1962-06-05", "1962-07-05"]), "")

    def test_ano_anterior_em_janeiro(self):
        self.assertEqual(sc.data_do_ato("2008-01-11", "2007-01-11", ["2007-01-11"]), "2008-01-11")


class Ficha(unittest.TestCase):
    TEXTO = ("**ORIGEM** EXECUTIVO DEC-000778 12/04/1996 **STATUS** REVOGADO **FONTE PUB** DOE - 15.407 - 15/04/1996 "
             "**EMENTA** APROVA O REGULAMENTO. **OBSERVACOES** NADA")

    def test_campos(self):
        f = sc.ficha(self.TEXTO)
        self.assertEqual((f["numero"], f["data"], f["ementa"], f["revogada"], f["data_publicacao"]),
                         ("778", "1996-04-12", "APROVA O REGULAMENTO.", True, "1996-04-15"))

    def test_ano_trocado_na_digitacao(self):
        f = sc.ficha("ORIGEM EXECUTIVO. DEC-003348 10/11/1198 VIG 10/11/1998 STATUS VIGENTE FONTE PUB DOSC 10/11/1998 PAG 002. EMENTA X")
        self.assertEqual((f["data"], f["data_publicacao"]), ("1998-11-10", "1998-11-10"))
        f = sc.ficha("ORIGEM EXECUTIVO. DEC-000635 26/6/2023 STATUS VIGENTE FONTE PUB DOSC 26/6/2026 PAG 002 EMENTA X")
        self.assertEqual((f["data"], f.get("data_publicacao")), ("2023-06-26", None))

    def test_texto_de_lei_nao_e_ficha(self):
        self.assertEqual(sc.ficha("DECRETO Nº 778, de 12 de abril de 1996\n\nArt. 1º Fica aprovado"), {})


class Releitura(unittest.TestCase):
    def test_imagens_da_pagina(self):
        html = "<img src='https://leis.alesc.sc.gov.br/anexo-documento/41'><img alt='' src=\"data:image/png;base64,AAAA\">"
        achadas = sc.imagens_da_pagina(html + html)
        self.assertEqual(achadas[0], "https://leis.alesc.sc.gov.br/anexo-documento/41")
        self.assertEqual(achadas[1], "data:image/png;base64, sha256 " + hashlib.sha256(b"\0\0\0").hexdigest())
        self.assertEqual(len(achadas), 2)
        with mock.patch.object(sc, "IMAGENS_DE_LEIAUTE", {hashlib.sha256(b"\0\0\0").hexdigest()}):
            self.assertEqual(sc.imagens_da_pagina(html), achadas[:1])

    def test_relida_ganha_o_tachado_e_guarda_o_cabecalho(self):
        with tempfile.TemporaryDirectory() as raiz:
            pasta = os.path.join(raiz, "SC", "_fonte", "respostas")
            os.makedirs(pasta)
            with gzip.open(os.path.join(pasta, "9.html.gz"), "wb") as f:
                f.write("<html><body><p>LEI Nº 1</p><p>Art. 1<s>º</s> Texto do primeiro artigo da lei estadual.</p>"
                        "<p><s>Art. 2º Redação anterior.</s></p></body></html>".encode())
            md = os.path.join(raiz, "lei-1-2000-id9.md")
            with open(md, "w", encoding="utf-8") as f:
                f.write('---\ntitulo: "LEI Nº 1"\nrevogada: null\nversao_texto: "v"\nbaixado_em: 2026-10-12\n---\n# LEI Nº 1\n\n'
                        "LEI Nº 1\n\nArt. 1º Texto do primeiro artigo da lei estadual.\n")
            with mock.patch.object(sc, "RAIZ_ESTADUAIS", raiz):
                situacao, texto, imagens, _ = sc.reler_ato(md, "9", "2026-12-03")
                self.assertEqual(sc.reler_ato(md, "10", "2026-12-03")[0], "sem página")
        self.assertEqual((situacao, imagens), ("com texto novo", []))
        self.assertIn("**Art. 1º** Texto", texto)
        self.assertIn("~~Art. 2º Redação anterior.~~", texto)
        self.assertIn("baixado_em: 2026-12-03\n---\n# LEI Nº 1\n\n", texto)


if __name__ == "__main__":
    unittest.main()
