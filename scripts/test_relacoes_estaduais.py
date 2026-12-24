#!/usr/bin/env python3
"""Testes de relacoes_estaduais.py. Rode: python3 scripts/test_relacoes_estaduais.py"""
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import relacoes_estaduais as r  # noqa: E402


class NaEmenta(unittest.TestCase):
    def test_o_que_a_ementa_diz(self):
        for ementa, esperado in (
                ("Altera o art. 5º da Lei nº 1.234, de 5 de maio de 1990, que dispõe sobre a Lei nº 9, de 1 de maio de 1980.", [("altera", "lei", "1234", "1990-05-05", ["Art. 5"])]),
                ("REVOGA A LEI N. 6.577/96", [("revoga", "lei", "6577", "", [""])]),
                ("Dispõe sobre a extinção do Fundo, revoga a Lei nº 3.333, de 10 de maio de 1993, e dá providências correlatas.", [("revoga", "lei", "3333", "1993-05-10", [""])]),
                # o primeiro verbo tem o objeto do segundo, e quem perde um parágrafo não é revogado
                ("Altera os artigos 6o e 9o e revoga os parágrafos 1º e 2º do art. 8º, do Decreto n.° 19.791, de 25 de junho de 2001.",
                 [("altera", "decreto", "19791", "2001-06-25", ["Art. 6", "Art. 9"]), ("altera", "decreto", "19791", "2001-06-25", ["Art. 8"])]),
                # a segunda da lista não repete o tipo
                ("Altera as Leis nº 1.234, de 5 de maio de 1990, e nº 1.300, de 6 de junho de 1991, e dá outras providências", [("altera", "lei", "1234", "1990-05-05", []), ("altera", "lei", "1300", "1991-06-06", [])]),
                # o artigo é do regulamento, não do decreto que o aprovou
                ("Altera o art. 7º do Regulamento do ICMS – RICMS –, aprovado pelo Decreto nº 43.080, de 13 de dezembro de 2002.", [("altera", "decreto", "43080", "2002-12-13", [])]),
                ("DA NOVA REDACAO AO INCISO VII, DO ARTIGO 1º, DO DECRETO 34.184, DE 28.01.92.", [("altera", "decreto", "34184", "1992-01-28", ["Art. 1, Inciso VII"])]),
                ("Acrescenta o § 3º ao art. 10 da Lei Complementar nº 7, de 1 de julho de 1999.", [("acrescenta", "lei complementar", "7", "1999-07-01", ["Art. 10, § 3"])]),
                ("Acrescenta dispositivo ao art. 10 da Lei Complementar nº 7, de 1 de julho de 1999.", [("altera", "lei complementar", "7", "1999-07-01", ["Art. 10"])]),
                ("Regulamenta a Lei nº 77-A, de 2 de abril de 1964.", [("regulamenta", "lei", "77-A", "1964-04-02", [])]),
                ("Altera os arts. 3º a 5º da Constituição do Estado.", [("altera", "constituicao", "", "", ["Art. 3", "Art. 4", "Art. 5"])])):
            with self.subTest(ementa):
                self.assertEqual([(a, t, n, d, onde) for a, t, n, d, _ano, onde in r.da_frase(ementa)], esperado)

    def test_a_norma_de_outra_historia_fica_de_fora(self):
        for ementa in ("Prorroga o prazo do programa que altera a Lei nº 5, de 1 de maio de 1990.", "Altera o prazo previsto na Lei nº 5, de 1 de maio de 1990.",
                       "Altera a destinação do imóvel de que trata a Lei nº 22.473, de 28 de dezembro de 2016.", "Homologa a Resolução nº 4, por intermédio da qual a Comissão revoga o Decreto nº 5.116, de 27 de dezembro de 2001",
                       "Altera a Lei Federal, nos termos da Lei nº 5, de 1 de maio de 1990.", "Dispõe sobre a Lei nº 5, de 1 de maio de 1990."):
            with self.subTest(ementa):
                self.assertEqual(r.da_frase(ementa), [])

    def test_a_ementa_citada_nao_e_desta_norma(self):
        for ementa in ('Altera a Lei nº 5, de 1 de maio de 1990, que "Dispõe sobre o fundo, revoga a Lei nº 4, de 1 de maio de 1980, e dá outras providências".',
                       "Altera a Lei nº 5, de 1 de maio de 1990 (Cria o fundo, revoga a Lei nº 4, de 1 de maio de 1980).",
                       "Altera a Lei nº 5, de 1 de maio de 1990, que “Cria o fundo, revoga a Lei nº 4, de 1 de maio de 1980",
                       "Altera a Lei nº 5, de 1 de maio de 1990, que cria o fundo, revoga a Lei nº 4, de 1 de maio de 1980, e dá outras providências."):
            with self.subTest(ementa):
                self.assertEqual(r.o_que_faz(ementa, "Art. 1º Aplica-se o disposto na Lei nº 4, de 1980."), [("altera", "lei", "5", "1990-05-01", "1990", [])])
        self.assertEqual(r.da_frase('"Altera a Lei nº 5, de 1 de maio de 1990."'), [("altera", "lei", "5", "1990-05-01", "1990", [])])

    def test_depois_de_que_os_artigos_decidem(self):
        ementa = "Altera a Lei nº 5, de 1 de maio de 1990, que cria o fundo, revoga a Lei nº 4, de 1 de maio de 1980, e dá outras providências."
        self.assertIn(("revoga", "lei", "4", "1980-05-01", "1980", [""]), r.o_que_faz(ementa, "Art. 1º O fundo muda.\n\nArt. 2º Deixa de vigorar, por revogação, a Lei nº 4, de 1980."))
        self.assertIn("revoga", [x[0] for x in r.o_que_faz(ementa.replace("o fundo, revoga", "o fundo e revoga"), "Art. 1º O fundo muda.\n\nArt. 2º Deixa de vigorar, por revogação, a Lei nº 4, de 1980.")])
        self.assertEqual(r.o_que_faz("Altera a Lei nº 5, de 1 de maio de 1990, que altera e acrescenta dispositivos da Lei nº 4, de 1 de maio de 1980.", "Art. 1º O art. 2º da lei que altera a Lei nº 4, de 1980, muda."),
                         [("altera", "lei", "5", "1990-05-01", "1990", [])])
        self.assertNotIn("revoga", [x[0] for x in r.o_que_faz(ementa, "Art. 1º O fundo muda.\n\nArt. 2º Revogam-se as disposições em contrário.")])

    def test_os_colchetes_de_dentro_contam_outra_norma(self):
        for ementa in ("[Altera a Lei nº 5, de 1 de maio de 1990.]", "[Altera a Lei nº 5, de 1 de maio de 1990].", "[Altera a Lei nº 5, de 1 de maio de 1990 [que cria o fundo]].", "[Altera a Lei nº 5, de 1 de maio de 1990 [que cria o fundo]", "[Altera a Lei nº 5, de 1 de maio de 1990, [que cria o fundo]], e dá outras providências."):
            self.assertEqual(r.da_frase(ementa), [("altera", "lei", "5", "1990-05-01", "1990", [])], ementa)
        self.assertEqual(r.da_frase("[Revoga a Portaria nº 436, de 1 de maio de 2019 [que altera a de nº 9, revoga os arts. 9º a 14 da Portaria nº 250, de 29 de agosto de 2017], e restabelece a de nº 250.]"),
                         [("revoga", "portaria", "436", "2019-05-01", "2019", [""])])

        self.assertEqual(r.da_frase("Altera o Decreto nº 9, de 1 de maio de 2008, [que altera a Lei nº 4, de 4 de janeiro de 2008 [que cria o fundo]], revoga a Lei n] 5, de 1 de maio de 1990 (DODF 3 [extra]), e dá outras providências."),
                         [("altera", "decreto", "9", "2008-05-01", "2008", []), ("revoga", "lei", "5", "1990-05-01", "1990", [""])])

    def test_revogar_uma_parte_nao_e_revogar_a_norma(self):
        ementa = "Designa servidor e revoga a Resolução nº 160, de 1 de maio de 2023."
        self.assertEqual(r.o_que_faz(ementa, "Art. 1º Fica designada a servidora, ficando revogada a designação efetivada pela alínea c do inciso XXI da Resolução nº 160, de 2023."), [("altera", "resolucao", "160", "2023-05-01", "2023", [])])
        self.assertEqual(r.o_que_faz(ementa, "Art. 1º Fica designada a servidora, ficando revogada sua designação, efetivada pela Resolução nº 160, de 2023."), [("altera", "resolucao", "160", "2023-05-01", "2023", [])])
        self.assertEqual(r.o_que_faz(ementa, "Art. 1º Fica designada a servidora.\n\nArt. 2º Fica revogada a designação feita em 2022; revoga-se a Resolução nº 160, de 2023."), [("revoga", "resolucao", "160", "2023-05-01", "2023", [""])])

    def test_a_ementa_que_e_de_outro_ato_nao_conta(self):
        ementa = "DECRETO Nº 2.273, DE 3 DE MAIO DE 2010. Revoga o Decreto nº 8, de 1 de maio de 1990."
        self.assertEqual(r.o_que_faz(ementa, "Art. 1º Fica declarada de utilidade pública a área.", "2275"), [])
        self.assertEqual(r.o_que_faz(ementa.replace("DECRETO Nº", "D E C R E T O N°"), "Art. 1º Fica declarada de utilidade pública a área.", "2275"), [])
        self.assertEqual(len(r.o_que_faz(ementa, "Art. 1º Fica revogado o benefício.", "2.273")), 1)
        self.assertEqual(len(r.o_que_faz("LEI Nº 7. 026, DE 2007. Revoga a Lei nº 8, de 1 de maio de 1990.", "", "7026")), 1)

    def test_sem_ementa_vale_a_rubrica(self):
        corpo = "# DECRETO Nº 9\n\n**Revoga o Decreto nº 8, de 1 de maio de 1990.**\n\nO GOVERNADOR\n\nArt. 1º Fica."
        self.assertEqual(r.o_que_faz("", corpo), [("revoga", "decreto", "8", "1990-05-01", "1990", [""])])
        self.assertEqual(r.rubrica("# LEI Nº 9\n\nArt. 1º Altera a Lei nº 8, de 1990.\n\nAltera a Lei nº 7, de 1990."), "")

    def test_ementa_em_maiusculas_nao_prende_o_programa(self):
        antes = time.monotonic()
        r.da_frase("Cria o fundo que " + "adit" * 4000 + " e revoga a Lei nº 5, de 1990")
        r.da_frase("REVOGA DECRETOS QUE CONCEDEM INCENTIVO FINANCEIRO DO FUNDO OPERACAO EMPRESA DO ESTADO DO RIO GRANDE DO SUL - FUNDOPEM/RS E DECRETOS " + "CONCEDENTES DE INCENTIVOS " * 40)
        self.assertLess(time.monotonic() - antes, 2)


class NoCorpo(unittest.TestCase):
    def ler(self, *paragrafos):
        return [(a, t, n, onde) for a, t, n, _dia, _ano, onde in r.do_corpo("\n\n".join(paragrafos))]

    def test_o_artigo_que_altera(self):
        for artigo, esperado in (
                ("**Art. 1º** O art. 5º da Lei nº 1.234, de 5 de maio de 1990, alterado pela Lei nº 2, de 3 de abril de 1992, passa a vigorar com a seguinte redação:", [("altera", "lei", "1234", ["Art. 5"])]),
                ("**Artigo 1º -** Passam a vigorar, com a redação que se segue, os dispositivos adiante indicados da Lei n° 10.261, de 28 de outubro de 1968:", [("altera", "lei", "10261", [])]),
                ("Art. 2º Fica acrescentado o § 3º ao art. 7º da Lei nº 1.234, de 5 de maio de 1990:", [("acrescenta", "lei", "1234", ["Art. 7, § 3"])]),
                ("Art. 1º Acrescenta-se o art. 5º-A à Lei nº 10.261, de 28 de outubro de 1968.", [("acrescenta", "lei", "10261", ["Art. 5-A"])]),
                ("Art. 3º O inciso IV do artigo 8.º do Decreto n.º 33.829, de 1991, na redação dada pelo artigo 2.º do Decreto n.º 34.844, de 1992, passa a vigorar assim:", [("altera", "decreto", "33829", ["Art. 8, Inciso IV"])]),
                ("Art. 1º O Estado, nos termos da Lei nº 10.261, de 28 de outubro de 1968, passa a ter novo hino.", []),
                ("Art. 4º Aplica-se o disposto na Lei nº 10.261, de 28 de outubro de 1968.", [])):
            with self.subTest(artigo):
                self.assertEqual(self.ler(artigo), esperado)

    def test_a_clausula_revogatoria(self):
        self.assertEqual(self.ler("Art. 3º Revogam-se as disposições em contrário, especialmente os Decretos nº 2.109, de 22 de outubro de 1946 e nº 17.499, de 17 de setembro de 1965."),
                         [("revoga", "decreto", "2109", [""]), ("revoga", "decreto", "17499", [""])])
        self.assertEqual(self.ler("Art. 4º Ficam revogados:", "I – o art. 3º da Lei nº 77, de 5 de maio de 1977;", "II – a Lei nº 78, de 6 de maio de 1977, exceto o art. 2º;", "III - o Decreto nº 79, de 7 de maio de 1978.",
                                  "Palácio, 3 de maio de 2000.", "IV - a Lei nº 80, de 8 de maio de 1977."),
                         [("revoga", "lei", "77", ["Art. 3"]), ("revoga", "decreto", "79", [""])])
        self.assertEqual(self.ler("Art. 8º Ficam revogados: I - a Lei nº 5, de 6 de maio de 1977; II - o art. 6º da Lei nº 6, de 6 de maio de 1977, e a Lei nº 7, de 6 de maio de 1977."),
                         [("revoga", "lei", "5", [""]), ("revoga", "lei", "6", ["Art. 6"]), ("revoga", "lei", "7", [""])])
        self.assertEqual(self.ler("Art. 1º É revogado o art. 4º da Lei nº 4.762, de 1964, instalando-se os municípios após as eleições a que se refere a Lei nº 4.054, de 1960."), [("revoga", "lei", "4762", ["Art. 4"])])
        self.assertEqual(self.ler("Art. 9º Fica revogado, a partir de 31 de dezembro de 1998, o § 9º do art. 47 do Regulamento do ICMS, aprovado pelo Decreto n° 17.037, de 1997."), [("altera", "decreto", "17037", [])])
        self.assertEqual(self.ler("Art. 9º Revogam-se as disposições em contrário.", "Brasília, 1 de maio de 1990.", "Anexo da Lei nº 5, de 1990."), [])

    def test_o_texto_novo_da_outra_norma_nao_revoga(self):
        self.assertEqual(self.ler("Art. 1º O art. 5º da Lei nº 1.234, de 1990, passa a vigorar com a seguinte redação:", "“Art. 5º Fica revogada a Lei nº 9, de 1980.", "Art. 6º Fica revogada a Lei nº 8, de 1980.”",
                                  "Art. 2º Fica revogada a Lei nº 7, de 1980."), [("altera", "lei", "1234", ["Art. 5"]), ("revoga", "lei", "7", [""])])
        self.assertEqual(self.ler("~~Art. 2º Fica revogada a Lei nº 7, de 1980.~~"), [])

    def test_a_aspa_que_o_ocr_poe_no_lugar_do_ordinal_nao_abre_citacao(self):
        corpo = ('LEI foi publicada "no DOE\n\n**Art. 1"** O Conselho é órgão colegiado.\n\n§ 2" Nos locais de espera, conforme a Lei n" 8.691.\n\n'
                 "**Art. 17.** Revoga-se a Lei 7.387, de 08 de setembro de 2003.\n")
        self.assertEqual([(x[0], x[2], x[5]) for x in r.do_corpo(corpo)], [("revoga", "7387", [""])])
        novo = '**Art. 1º** O art. 9º da Lei nº 5, de 1990, passa a vigorar:\n\n"Art. 9º Nos termos do art. 5" (NR)\n\n**Art. 2º** Revoga-se a Lei nº 6, de 1991.\n'
        self.assertEqual([(x[0], x[2]) for x in r.do_corpo(novo)], [("altera", "5"), ("revoga", "6")])

    def test_o_artigo_que_continua_a_numeracao_e_desta_norma_mesmo_sem_a_aspa_que_fecha(self):
        corpo = ('**Art. 1º** O art. 9º da Lei nº 5, de 1990, passa a vigorar com a seguinte redação:\n\n"Art. 9º O órgão terá sede na capital\n\n'
                 "**Art. 10.** Revoga-se a Lei nº 4, de 1980.\n\n**Art. 2º** Revoga-se a Lei nº 6, de 1991.\n")
        self.assertEqual([(x[0], x[2]) for x in r.do_corpo(corpo)], [("altera", "5"), ("revoga", "6")])
        # o texto citado traz os arts. 1º e 2º da outra: a revogação do art. 2º é dela
        corpo = ('**Art. 1º** A Lei nº 5, de 1990, passa a vigorar com a seguinte redação:\n\n"Art. 1º O órgão terá sede na capital.\n\n'
                 'Art. 2º Revoga-se a Lei nº 4, de 1980."\n\n**Art. 2º** Revoga-se a Lei nº 6, de 1991.\n')
        self.assertEqual([(x[0], x[2]) for x in r.do_corpo(corpo)], [("altera", "5"), ("revoga", "6")])

    def test_a_letra_entre_aspas_nao_e_citacao(self):
        self.assertEqual(r.da_frase("Altera a alínea “e” do inciso II do art. 14B da Lei nº 19.173, de 18 de outubro de 2017, que dispõe sobre a política da criança"),
                         r.da_frase("Altera a alínea e do inciso II do art. 14B da Lei nº 19.173, de 18 de outubro de 2017, que dispõe sobre a política da criança"))
        self.assertEqual([x[:3] for x in r.da_frase("Altera a alínea “e” do inciso II do art. 14B da Lei nº 19.173, de 18 de outubro de 2017")], [("altera", "lei", "19173")])
        self.assertEqual([x[:3] for x in r.da_frase("Revoga os itens \"1\" e \"2.1\" do inciso 'XI-A' do art. 3º do Decreto nº 50, de 2 de maio de 2001")], [("altera", "decreto", "50")])
        self.assertEqual(r.sem_citacao("Altera a Lei nº 5, que \"Dispõe sobre X e revoga a Lei nº 4\""), 'Altera a Lei nº 5, que ""')


class NoAcervo(unittest.TestCase):
    def test_so_liga_a_que_so_uma_norma_pode_ser(self):
        def n(caminho, numero, data, *faz):
            return caminho, numero, data, list(faz)
        normas = [n("SP/leis-ordinarias/1990/lei-5", "5", "1990-05-01"), n("SP/leis-ordinarias/1991/lei-6-a", "6", "1991-05-01"), n("SP/leis-ordinarias/1991/lei-6-b", "6", "1991-05-01"),
                  n("SP/portarias/2021/port-9", "9", "2021-07-30"), n("SP/leis-ordinarias/2001/lei-8", "8", "2001-01-01"),
                  n("SP/leis-ordinarias/2000/lei-7", "7", "2000-01-01", ("altera", "lei", "5", "", "1990", ["Art. 1"]), ("altera", "lei", "5", "1990-05-02", "1990", ["Art. 2", "Art. 1"]),
                    ("altera", "lei", "6", "1991-05-01", "1991", []), ("revoga", "portaria", "9", "2021-08-27", "2021", [""]), ("revoga", "lei", "8", "2001-01-01", "2001", [""]), ("revoga", "lei", "7", "2000-01-01", "2000", [""]))]
        registros, conta, faltam = r.ligar("SP", normas)
        # a data difere um dia, mas a Lei 5 de 1990 é uma só; das duas Leis 6 não se sabe qual; a portaria de outro dia pode ser de outro órgão; a Lei 8 é mais nova; a 7 é ela mesma
        self.assertEqual(registros, [{"norma": "SP/leis-ordinarias/2000/lei-7", "altera": {"SP/leis-ordinarias/1990/lei-5": ["Art. 1", "Art. 2"]}}])
        self.assertEqual((conta["fora do acervo"], conta["ela mesma ou mais nova"], sorted(faltam)), (2, 2, [("lei", "6", "1991-05-01"), ("portaria", "9", "2021-08-27")]))

    def test_lei_promulgada_e_decreto_lei_complementar(self):
        def liga(uf, alvo, tipo, numero, dia, ano):
            normas = [(f"{uf}/{alvo}/x", numero, "2010-04-26", []), (f"{uf}/leis-ordinarias/2015/lei-9", "9", "2015-01-01", [("altera", tipo, numero, dia, ano, [])])]
            return bool(r.ligar(uf, normas)[0])
        self.assertTrue(liga("SC", "leis-promulgadas/2010", "lei", "15156", "", "2010"))  # em Santa Catarina a numeração é uma só
        self.assertFalse(liga("AM", "leis-promulgadas/2010", "lei", "70", "", "2010"))  # no Amazonas, a promulgada tem a sua
        self.assertTrue(liga("SP", "decretos-lei-complementares/2010", "lei complementar", "9", "2010-04-26", "2010"))
        self.assertFalse(liga("SP", "decretos-lei-complementares/2010", "lei complementar", "9", "", "2010"))

    def test_o_mesmo_ato_em_dois_cadastros_vale_nos_dois(self):
        lei = "Art. 1º Fica criado o Código Estadual da Mulher Paranaense, que consolida a legislação. Art. 2º Esta Lei entra em vigor na data da publicação."
        textos = {"PR/leis-ordinarias/2024/lei-1-id1": lei, "PR/leis-ordinarias/2024/lei-1-id2": lei + " Reproduzida por ter saído com incorreção.",
                  "PR/leis-ordinarias/2024/lei-2-id3": lei, "PR/leis-ordinarias/2024/lei-2-id4": "Art. 1º Declara de utilidade pública a associação dos moradores do bairro.",
                  "PR/leis-ordinarias/2024/lei-3-id5": lei, "PR/leis-ordinarias/2024/lei-3-id6": "CORRIGENDA. Na Lei nº 3, onde se lê X, leia-se Y."}
        abre = "Lei 4 - 11 de Abril de 2024. Súmula: Cria a Agência Reguladora de Serviços Públicos do Paraná. A Assembleia Legislativa decretou e eu sanciono a seguinte lei: " + "Capítulo I. Da agência e das suas competências. " * 18
        textos |= {"PR/leis-ordinarias/2024/lei-4-id7": "# Lei 4\n\n" + abre + "Art. 1º Um texto.", "PR/leis-ordinarias/2024/lei-4-id8": "# Lei 4\n\n> Aviso.\n\n" + abre + "Outro texto, republicado. " * 1 + " ".join(f"Item {i} do anexo {i}." for i in range(400)),
                   "PR/leis-ordinarias/2024/lei-5-id9": lei, "PR/leis-ordinarias/2024/lei-5-id10": "Dispositivos vetados pelo Senhor Governador e mantidos pela Assembleia Legislativa: Art. 7º Vale."}
        normas = [(c, c.split("/")[-1].split("-")[1], "2024-04-11", []) for c in textos] + [("PR/leis-ordinarias/2026/lei-9", "9", "2026-01-01", [
            ("altera", "lei", n, "2024-04-11", "2024", ["Art. 1"]) for n in "12345"])]
        esperado = {"PR/leis-ordinarias/2024/lei-1-id1": ["Art. 1"], "PR/leis-ordinarias/2024/lei-1-id2": ["Art. 1"], "PR/leis-ordinarias/2024/lei-3-id5": ["Art. 1"],
                    "PR/leis-ordinarias/2024/lei-4-id7": ["Art. 1"], "PR/leis-ordinarias/2024/lei-4-id8": ["Art. 1"], "PR/leis-ordinarias/2024/lei-5-id9": ["Art. 1"]}
        self.assertEqual(r.ligar("PR", normas, textos.get)[0], [{"norma": "PR/leis-ordinarias/2026/lei-9", "altera": esperado}])
        self.assertEqual(r.ligar("PR", normas)[0], [])  # sem os textos, não há como saber

    def test_o_orgao_desempata_as_portarias_de_mesmo_numero(self):
        orgaos = {"port-7-see": "see", "port-7-ses": "ses", "port-8-ses": "ses", "port-9-sef": "sef", "port-1-see": "see", "port-2-sefp": "sefp", "port-3-tcdf": "tcdf"}
        def liga(quem, numero, dia):
            normas = [(c, c.split("-")[1], "2020-01-13", []) for c in ("DF/portarias/2020/" + o for o in ("port-7-see", "port-7-ses", "port-8-ses", "port-9-sef"))]
            normas.append((quem, "99", "2021-01-01", [("altera", "portaria", numero, dia, "2020", [])]))
            achado = r.ligar("DF", normas, orgao=lambda c: orgaos.get(c.split("/")[-1]))[0]
            return [c.split("/")[-1] for c in achado[0]["altera"]] if achado else []
        see, sefp, tcdf = "DF/portarias/2021/port-1-see", "DF/portarias/2021/port-2-sefp", "DF/portarias/2021/port-3-tcdf"
        self.assertEqual((liga(see, "7", "2020-01-13"), liga(see, "7", "")), (["port-7-see"], ["port-7-see"]))
        self.assertEqual((liga(tcdf, "7", "2020-01-13"), liga(tcdf, "7", "")), ([], []))
        self.assertEqual(liga(sefp, "9", "2020-01-13"), ["port-9-sef"])  # o mesmo dia e número: a Secretaria de Fazenda mudou de nome
        self.assertEqual(liga(see, "8", ""), [])  # só o ano, e a única Portaria 8 do acervo é da Saúde
        self.assertEqual(r.ORGAO_NO_ARQUIVO.search('fonte: "https://www.sinj.df.gov.br/sinj/Norma/7eb6/see_secex_prt_16_2023.html"')[1], "see_secex")

    def test_quem_revoga_a_norma_inteira_nao_a_altera(self):
        normas = [("SP/decretos/1990/dec-5", "5", "1990-05-01", []), ("SP/decretos/2000/dec-7", "7", "2000-01-01", [("altera", "decreto", "5", "", "1990", ["Art. 1"]), ("revoga", "decreto", "5", "", "1990", [""])])]
        self.assertEqual(r.ligar("SP", normas)[0], [{"norma": "SP/decretos/2000/dec-7", "revoga": {"SP/decretos/1990/dec-5": [""]}}])

    def test_do_arquivo_a_relacao(self):
        with tempfile.TemporaryDirectory() as tmp:
            for caminho, texto in (("SP/leis-ordinarias/1990/lei-5.md", '---\nnumero: "5"\ndata: 1990-05-01\nementa: "Cria o \\"Dia\\"."\n---\n# Lei 5\n'),
                                   ("SP/leis-ordinarias/2000/lei-7.md", '---\nnumero: "7"\ndata: 2000-01-01\nementa: "Altera a Lei nº 5, de 1 de maio de 1990."\n---\n# Lei 7\n'),
                                   ("SP/_indice/lei-9.md", '---\nnumero: "9"\n---\n')):
                arquivo = Path(tmp, "estaduais", caminho)
                arquivo.parent.mkdir(parents=True, exist_ok=True)
                arquivo.write_text(texto, encoding="utf-8")
            r.main(["--raiz", tmp, "--gravar"])
            linhas = Path(tmp, "estaduais/_relacoes/SP.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual([json.loads(x) for x in linhas], [{"norma": "SP/leis-ordinarias/2000/lei-7", "altera": {"SP/leis-ordinarias/1990/lei-5": []}}])


if __name__ == "__main__":
    unittest.main()
