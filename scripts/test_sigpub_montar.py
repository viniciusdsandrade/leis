import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sigpub_montar as montar  # noqa: E402

b = montar.b
b.MUNICIPIOS.update({"PE": {"olinda": "OLINDA", "nazare da mata": "NAZARÉ DA MATA", "cabo de santo agostinho": "CABO DE SANTO AGOSTINHO", "moreno": "MORENO"}})
CHEIA = montar.CHEIA


class Montar(unittest.TestCase):
    def test_paragrafos(self):
        bloco = (f"LEI Nº 2.813/2026\nDispõe sobre a concessão de está-{CHEIA}\ngios a estudantes.\nArt. 1º Fica criado o{CHEIA}\nprograma.\n"
                 f"§ 1º Texto que enche a linha{CHEIA}\n§ 2º Outro.\nCARGO   VAGAS{CHEIA}\nPUBLICADO\nPublicado por:{CHEIA}\nFulana de Tal\n")
        self.assertEqual(montar.paragrafos(bloco), ["LEI Nº 2.813/2026", "Dispõe sobre a concessão de estágios a estudantes.", "Art. 1º Fica criado o programa.",
                                                    "§ 1º Texto que enche a linha", "§ 2º Outro.", "CARGO   VAGAS", "PUBLICADO", "Publicado por: Fulana de Tal"])

    def test_a_quebra_de_pagina_nao_fecha_o_paragrafo(self):
        self.assertEqual(montar.paragrafos(f"O prazo é de{CHEIA}\n\f\nPernambuco , 27 de Março de 2026 • Diário Oficial dos Municípios do Estado\ndez dias."),
                         ["O prazo é de dez dias."])

    def test_cidades_que_o_texto_cita(self):
        texto = "A Prefeita Municipal de Olinda, no uso\nPalácio dos Governadores, Olinda, em 21 de janeiro de 2026.\n"
        self.assertEqual(set(montar.cidades("PE", texto)), {"OLINDA"})
        self.assertFalse(montar.cidades("PE", "sem cidade nenhuma"))

    def test_data_do_fecho(self):
        def data(linha, cidade="CABO DE SANTO AGOSTINHO"):
            return montar.data_do_fecho(cidade, "PE", "Art. 1º Vale.\n" + linha)
        self.assertEqual(data("Cabo de Santo Agostinho-PE, 31 de março de 2026."), "2026-03-31")
        self.assertEqual(data("CABO DE SANTO AGOSTINHO, 05/05/2026."), "2026-05-05")
        self.assertEqual(data("Gabinete do Prefeito do Município de Olinda, aos 14 (quatorze) dias do mês de outubro de 2026. FULANO", "OLINDA"), "2026-10-14")
        self.assertEqual(data("Olinda, 1º de abril de 2026.\nOlinda, 2 de abril de 2026.", "OLINDA"), "")  # duas: não dá para saber
        self.assertEqual(data("Moreno, 2 de abril de 2026.", "OLINDA"), "")
        self.assertEqual(data("Art. 7º - Este Decreto entra em vigor na data de sua publicação. Gabinete do Prefeito Municipal de Guaíba, 13 de Março de 2026. FULANO DE TAL Prefeito", "GUAÍBA"), "2026-03-13")
        self.assertEqual(data("Edifício da Prefeitura Municipal de MUNICIPIO DE PONTAL DO PARANA, Estado do PR, em 13 de Outubro de 2026.", "PONTAL DO PARANÁ"), "2026-10-13")
        self.assertEqual(data("São José do Belmonte-PE, Gabinete do Prefeito, 08 de dezembro de 2025.", "SÃO JOSÉ DO BELMONTE"), "2025-12-08")
        self.assertEqual(data("Casa Bernardo Vieira de Melo, Olinda-PE, 12 de fevereiro de 2026.\nCASA DE JUSTIÇA E 19/08/2026 AGOSTO", "OLINDA"), "2026-02-12")
        self.assertEqual(data("Art. 2º Retroage a 1º de março. Prefeitura Municipal, a contar de 2 de abril de 2026.", "OLINDA"), "")
        self.assertEqual(data("Prefeitura Municipal, conforme a Lei nº 3, de 2 de abril de 2026.", "OLINDA"), "")

    def test_secao(self):
        def cidade(secao):
            return [m for _, m, _, _ in b.atos(f"ESTADO DE PERNAMBUCO\n{secao}\nLEI Nº 1/2026\nTexto\nCódigo Identificador:AB12CD34\n")]
        self.assertEqual(cidade("CÂMARA MUNICIPAL DE VEREADORES DO MORENO"), ["MORENO"])
        self.assertEqual(cidade("CÂMARA DOS VEREADORES DO MUNICÍPIO DE\nNAZARÉ DA MATA"), ["NAZARÉ DA MATA"])
        self.assertEqual(cidade("PREFEITURA MUNICIPAL DO CABO DE SANTO\nAGOSTINHO"), ["CABO DE SANTO AGOSTINHO"])
        self.assertEqual(cidade("CÂMARA MUNICIPAL DE VEREADORES"), [None])  # não diz de onde é

    def test_numero(self):
        for titulo, n in {"LEI Nº 2.354, DE 3 DE MAIO DE 2026": "2354", "DECRETO N° 9A - HOMOLOGA RESULTADO": "9-A", "DECRETO Nº 642.2026": "642", "LEI 1.541/2026": "1541",
                          "DECRETO N˚ 58, DE 9 DE JUNHO DE 2026": "58", "DECRETO Nº: 27/2026": "27", "DECRETO Nº , 06 DE ABRIL DE 2026": "", "LEI ORGÂNICA MUNICIPAL": ""}.items():
            self.assertEqual(montar.numero(titulo), n, titulo)
        self.assertTrue(montar.outro_numero("DECRETO N. 02", "DECRETO MUNICIPAL Nº 12, DE 20 DE FEVEREIRO DE 2026."))
        for a, z in (("DECRETO Nº 002/2026", "DECRETO Nº 02, DE 2 DE JANEIRO DE 2026"), ("LEI 3.046/2026", "LEI MUNICIPAL Nº 3.04 DE 03 DE SETEMBRO DE 2026"),
                     ("DECRETO Nº 033/2026", "DECRETO Nº 332026, de 15 de abril de 2026"), ("DECRETO Nº 1.685", "DECRETO Nº , 06 DE ABRIL DE 2026")):
            self.assertFalse(montar.outro_numero(a, z), z)  # o mesmo número, ou erro de digitação

    def test_tipos_sem_o_n(self):
        for linha, tipo in {"DECRETO EXECUTIVO N° 5402/2026, DE 19 DE MARÇO DE 2026.": "decreto", "LEI 1.905/2026": "lei ordinaria", "LEI COMPLEMENTAR MUNICIPAL 1.499/2025": "lei complementar",
                            "LEI ORDINÁRIA DO EXECUTIVO Nº 688/2026": "lei ordinaria", "RESOLUÇÃO NATIVA - FULL HD (1080P)": "resolucao"}.items():
            self.assertEqual(b.epigrafe(linha + "\nArt. 1º Vale.")[1], tipo, linha)

    def test_epigrafe_do_proprio_ato(self):
        # a lei citada na ementa do alto; o título com outro número; a norma citada depois da epígrafe não troca nada
        self.assertEqual(montar.epigrafe_do_ato("ALTERA O ART. 10 DA\nLEI MUNICIPAL Nº 6.204, DE 19 DE DEZEMBRO DE 2025.\nLEI MUNICIPAL N° 6.216, DE 22 DE JANEIRO DE 2026.\nArt. 1º Fica.")[0],
                         "LEI MUNICIPAL N° 6.216, DE 22 DE JANEIRO DE 2026.")
        titulo, _, _, no_diario = montar.epigrafe_do_ato("LEI Nº 5.536\nLEI Nº 3.536/2026\nEmenta: Concede reajuste.\nArt. 1º Fica.")
        self.assertEqual((titulo, no_diario), ("LEI Nº 3.536/2026", "LEI Nº 5.536"))
        self.assertEqual(montar.epigrafe_do_ato("DECRETO Nº 7/2026\nRegulamenta a\nLEI Nº 10, DE 5 DE MAIO DE 2020\nArt. 1º Fica.")[0], "DECRETO Nº 7/2026")

    def test_o_extrato_que_traz_a_norma_inteira(self):
        inteiro = "EXTRATO DE DECRETO\nDECRETO Nº 33/2026\nO PREFEITO, no uso de suas atribuições, DECRETA:\nArt. 1º É aberto um crédito.\n"
        off = inteiro.index("DECRETO Nº")
        self.assertEqual(montar.o_que_e(inteiro, off), "")
        self.assertNotEqual(montar.o_que_e("EXTRATO DE DECRETO\nDECRETO Nº 33/2026\nObjeto: abertura de crédito.\n", off), "")
        errata = "ERRATA\nDECRETO Nº 33/2026\nDECRETA:\nOnde se lê: Art. 1º; leia-se:\nArt. 1º Outro.\n"
        self.assertNotEqual(montar.o_que_e(errata, errata.index("DECRETO Nº")), "")

    def test_aviso_com_varias_normas(self):
        aviso = (f"LEI N.º 7.808, DE 06 DE MAIO DE 2026 - Autoriza o Poder Executivo a contratar pedreiros para a{CHEIA}\nSecretaria de Obras.{CHEIA}\n"
                 f"LEI N.º 7.809, DE 06 DE MAIO DE 2026 - Institui o “Dia{CHEIA}\nMunicipal do Jiu-Jitsu”.\nErechim/RS, 06 de maio de 2026.\nALINE DA COSTA\n")
        N = montar.avisos(montar.paragrafos(aviso))
        self.assertEqual([(t, k) for t, k, _ in N], [("LEI N.º 7.808, DE 06 DE MAIO DE 2026", "lei ordinaria"), ("LEI N.º 7.809, DE 06 DE MAIO DE 2026", "lei ordinaria")])
        self.assertEqual(N[1][2], ["LEI N.º 7.809, DE 06 DE MAIO DE 2026 - Institui o “Dia Municipal do Jiu-Jitsu”.", "Erechim/RS, 06 de maio de 2026.", "ALINE DA COSTA"])
        N = montar.avisos(["DECRETO N.° 6.131, DE 05 DE MARÇO DE 2026 – Permite, a", "título precário, o uso de bens móveis.", "ALINE DA COSTA"])
        self.assertEqual(N[0][2][0], "DECRETO N.° 6.131, DE 05 DE MARÇO DE 2026 – Permite, a título precário, o uso de bens móveis.")
        # no meio da frase, a lei citada no começo da linha não abre parágrafo
        self.assertEqual(montar.paragrafos(f"Altera o art. 2º da{CHEIA}\nLei nº 405, de 15 de dezembro de 1998, e dá outras providências."), ["Altera o art. 2º da Lei nº 405, de 15 de dezembro de 1998, e dá outras providências."])

    def test_a_cidade_provada_por_quem_assina(self):
        self.assertEqual(montar.prefeitos(["Art. 2º Vale.", "Sinimbu, 5 de maio de 2026.", "WILSON MOLZ", "Prefeito Municipal", "Publicado por: Fulana"]), {"wilson molz"})
        self.assertEqual(montar.prefeitos(["ANA DE SÁ Prefeita Municipal", "Registre-se.", "JOÃO SILVA", "Secretário de Administração"]), {"ana de sa"})
        def ato(cod, mun, quem):
            return dict(cod=cod, uf="RS", mun=mun, tit="DECRETO Nº 1", corpo=["Art. 1º Vale.", quem, "Prefeito Municipal"])
        N = [ato(str(i), "SINIMBU", "WILSON MOLZ") for i in range(9)] + [ato("sem", None, "WILSON MOLZ"), ato("trocada", "VERA CRUZ", "WILSON MOLZ"), ato("outra", "VERA CRUZ", "RUI REIS"), ato("nada", None, "RUI REIS")]
        S = {"u": dict(normas=N), "v": None}
        self.assertEqual([t[:3] for t in montar.cidade_de_quem_assina(S)[1]], [("sem", None, "SINIMBU"), ("trocada", "VERA CRUZ", "SINIMBU")])
        self.assertEqual([(n["cod"], n["mun"]) for n in S["u"]["normas"][9:]], [("sem", "SINIMBU"), ("trocada", "SINIMBU"), ("outra", "VERA CRUZ")])  # um ato só não prova

    def test_ato_de_consorcio(self):
        for p in ("O PRESIDENTE DO CONSÓRCIO PÚBLICO DE SANEAMENTO BÁSICO DA BACIA HIDROGRÁFICA DO RIO DOS SINOS", "A Assembleia Geral do Consórcio Público Intermunicipal Centro Sul, nos termos"):
            self.assertTrue(montar.CONSORCIO.match(p))
        self.assertFalse(montar.CONSORCIO.match("O PREFEITO MUNICIPAL autoriza a adesão ao consórcio público."))

    def test_sinais_que_so_parecem_letras(self):
        for a, z in (("DECRET\u0410: para ﬁns, os nomes \u0435 trajetórias", "DECRETA: para fins, os nomes e trajetórias"), ("será\u0301 e C\u0327O\u0303ES", "será e ÇÕES"), ("Constitucional n \u030a 31/2008", "Constitucional nº 31/2008"),
                     ("§ 2˚. Os fundos, art. 9˚ da Lei, N˚ 58, N⁰ 14, a 15˚11'", "§ 2º. Os fundos, art. 9º da Lei, Nº 58, Nº 14, a 15°11'"),
                     ("preservaça˜o das aço˜es e reunio˜es realizara´ no a^ mbito E' tnico, de cara´ter pu´ blico", "preservação das ações e reuniões realizará no âmbito Étnico, de caráter público"), ("copo d´água, 30˜40", "copo d´água, 30˜40")):
            self.assertEqual(montar.sinais(a), z)
        self.assertEqual(montar.sinais("a transpare^ ncia das Relações E'\ntnico-Raciais, com pa´ s e o cafe´ quente; Lei Orga^ nica; APREENSA˜ O", True), "a transparência das Relações Étnico-Raciais, com pá s e o café quente; Lei Orgânica; APREENSÃO")

    def test_titulo_limpo(self):
        for tit, linha, ementa, certo in (
                ("LEI 2.045/2026 - DENOMINADA DE CENTRO MUNICIPAL", "", "", "LEI 2.045/2026"),
                ("DECRETO N.° 39, DE 23 DE MARÇO DE 2026. ABRE", "", "Abre crédito especial.", "DECRETO N.° 39, DE 23 DE MARÇO DE 2026"),
                ("DECRETO N° 9A - HOMOLOGA RESULTADO FINAL DOS", "", "", "DECRETO N° 9A"),
                ("LEI N° 3.454, DE 19 DE FEVEREIRO DE 2026. (ORIGEM", "", "", "LEI N° 3.454, DE 19 DE FEVEREIRO DE 2026"),
                ("DECRETO MUNICIPAL Nº 49/2026, DE 15 DE SETEMBRO", "DECRETO MUNICIPAL Nº 49/2026, DE 15 DE SETEMBRO DE 2026", "", "DECRETO MUNICIPAL Nº 49/2026, DE 15 DE SETEMBRO DE 2026"),
                ("DECRETO MUNICIPAL Nº 05/2026, E DÁ", "", "", "DECRETO MUNICIPAL Nº 05/2026")):
            self.assertEqual(montar.titulo_limpo(tit, linha, ementa), certo)
        for tit in ("RESOLUÇÃO Nº 020/2026 – CMAS/MORENO", "DECRETO Nº 49 , DE 01 DE DEZEMBRO DE 2025 - LEI N.942", "DECRETO N.º 201/GP-PMT DE 11 DE MAIO DE 2026", "LEI N.º 7.791, DE 1.º DE ABRIL DE 2026",
                    "DECRETO MUNICIPAL Nº3807/2025, DE 18/12/2025.", "DECRETO Nº 016/2026 – REPUBLICADO POR INCORREÇÃO", "DECRETO Nº 9-A, DE 2 DE MAIO DE 2026", "DECRETO Nº 005/2026, DE 20 DE JANEIRO."):
            self.assertEqual(montar.titulo_limpo(tit, tit, "Institui o Dia do Livro."), tit)

    def test_ementa(self):
        prefeito = "O PREFEITO MUNICIPAL, no uso de suas atribuições legais, faz saber:"
        for corpo, e in ((["LEI Nº 5/2026", "Ementa: Institui o Dia do Livro e dá outras providências.", prefeito], "Institui o Dia do Livro e dá outras providências."),
                         (["LEI Nº 5, DE 4 DE MAIO DE 2026 ATUALIZA O VALOR DO AUXÍLIO-ALIMENTAÇÃO.", prefeito], "ATUALIZA O VALOR DO AUXÍLIO-ALIMENTAÇÃO."),
                         (["DECRETO Nº 7/2026", "REGULAMENTA O INCISO VII DO CAPUT DO", "ART. 75 DA LEI Nº 14.133, DE 2021.", "DECRETA:"], "REGULAMENTA O INCISO VII DO CAPUT DO ART. 75 DA LEI Nº 14.133, DE 2021."),
                         (["DECRETO Nº 7/2026", "Abre crédito no valor de R$ 10.000,00. SERGIO LUÍS NEUBERGER, PREFEITO MUNICIPAL DE AUGUSTO PESTANA, no uso de suas atribuições,"],
                          "Abre crédito no valor de R$ 10.000,00."),
                         (["DECRETO Nº 7/2026", "DECRETO Nº 7, DE 5 DE MAIO DE 2026", "“Decreta ponto facultativo”.", prefeito], "Decreta ponto facultativo"),
                         (["DECRETO Nº 7/2026", prefeito, "Autoriza o uso do salão."], ""),
                         (["DECRETO Nº 7/2026", "O PREFEITO DE PELOTAS EXONERA o servidor Fulano."], "")):
            self.assertEqual(montar.ementa(corpo), e, corpo)


if __name__ == "__main__":
    unittest.main()
