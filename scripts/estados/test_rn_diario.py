"""rn_diario: a lei recortada da página do Diário Oficial em colunas."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rn_diario as rn  # noqa: E402

ESQUERDA = """Lei nº 7.445 de 24 de fevereiro de 1999.
>Reconhece como de Utilidade Pública
>a entidade que especifica.
+O GOVERNADOR DO ESTADO DO RIO GRANDE DO NORTE:
FAÇO SABER que o Poder Legislativo decreta e eu sanciono
a seguinte Lei:
+Art. 1º. Fica reconhecida como de Utilidade Pública a
CAIXA ESCOLAR DANIEL GURGEL, com sede em Janduís.
+Art. 2º.Esta Lei entra em vigor na data de sua publica-
ção, revogadas as disposições em contrário.
+Palácio de Despachos de Lagoa Nova, em Natal, 24 de
fevereiro de 1999, 111º da República.
+GARIBALDI ALVES FILHO
+Carlos Eduardo Nunes Alves
Lei nº 7.446 de 24 de fevereiro de 1999.
>Reconhece como de Utilidade Pública
>a entidade que especifica.
+O GOVERNADOR DO ESTADO DO RIO GRANDE DO NORTE:""".split("\n")
DIREITA = """FAÇO SABER que o Poder Legislativo decreta e eu sanciono
a seguinte Lei:
+Art. 1º. Fica reconhecida como de Utilidade Pública a
CAIXA ESCOLAR NORMALISTA, com sede em Mossoró.
+Art. 2º. Esta Lei entra em vigor na data de sua publica-
ção, revogadas as disposições em contrário.
+Palácio de Despachos de Lagoa Nova, em Natal, 24 de
fevereiro de 1999, 111º da República.
+GARIBALDI ALVES FILHO
+Carlos Eduardo Nunes Alves
Decreto nº 14.331 de 24 de fevereiro de 1999.
>Abre crédito suplementar no valor
>que especifica.
+O GOVERNADOR DO ESTADO DO RIO GRANDE DO NORTE,
no uso de suas atribuições constitucionais, decreta o que
segue, com base no que dispõe a lei do orçamento e nas
normas gerais de direito financeiro em vigor.""".split("\n")
EMENTA_7446 = "Reconhece como de Utilidade Pública a CAIXA ESCOLAR NORMALISTA, com sede em Mossoró."


def coluna(linhas, x, por_linha=False, largura=250, y=100):
    """As palavras das linhas, justificadas até a margem quando a linha é cheia. '+' é o recuo do parágrafo, '>' o da ementa."""
    saida = []
    for k, linha in enumerate(linhas):
        recuo = {"+": 30, ">": 90}.get(linha[0], 0)
        ementa = linha[0] == ">"
        linha = linha.lstrip("+>")
        palavras, passo = linha.split(), 4.0
        letras = sum(map(len, palavras))
        cheia = k + 1 < len(linhas) and (linhas[k + 1][0] not in "+>" or ementa and linhas[k + 1][0] == ">") and not linhas[k + 1].startswith(("Lei nº", "Decreto nº")) and not linha.endswith(":")
        letra = min(4.4, (largura - recuo - passo * (len(palavras) - 1)) / letras) if not cheia else (largura - recuo - passo * (len(palavras) - 1)) / letras
        a, topo = x + recuo, y + 9 * k
        fim = a + letras * letra + passo * (len(palavras) - 1)
        if por_linha:
            saida.append((a, topo, fim, topo + 7, linha))
            continue
        for p in palavras:
            saida.append((a, topo, a + len(p) * letra, topo + 7, p))
            a += len(p) * letra + passo
    return saida


class DuasColunas(unittest.TestCase):
    def setUp(self):
        self.pagina = [(560, coluna(ESQUERDA, 20) + coluna(DIREITA, 290))]

    def test_a_lei_que_muda_de_coluna_sai_inteira_e_so_ela(self):
        for por_zonas in (False, True):
            ato = rn.recortar(rn.paragrafos(self.pagina, por_zonas), "7.446")
            rn.confere(ato, EMENTA_7446)
            texto = rn.em_markdown(ato)
            self.assertTrue(texto.startswith("**Lei nº 7.446 de 24 de fevereiro de 1999**\n\nReconhece como de Utilidade Pública a entidade que especifica.\n\n"), texto)
            self.assertIn("O GOVERNADOR DO ESTADO DO RIO GRANDE DO NORTE:", texto)
            self.assertIn("\n\n**Art. 1º.** Fica reconhecida como de Utilidade Pública a CAIXA ESCOLAR NORMALISTA, com sede em Mossoró.\n\n", texto)
            self.assertIn("na data de sua publicação, revogadas", texto)
            self.assertTrue(texto.endswith("111º da República.\n\nGARIBALDI ALVES FILHO\n\nCarlos Eduardo Nunes Alves"), texto)
            self.assertNotIn("GURGEL", texto)

    def test_o_rotulo_colado_ao_texto_do_artigo(self):
        self.assertIn("**Art. 2º.** Esta Lei", rn.em_markdown(rn.recortar(rn.paragrafos(self.pagina), "7.445")))

    def test_o_cabecalho_do_jornal_no_meio_da_calha_nao_junta_as_colunas(self):
        titulo = [(100, 40, 470, 52, "ADMINISTRAÇÃO DO EXMO. SR. GOVERNADOR"), (150, 60, 420, 70, "NATAL, 25 DE FEVEREIRO DE 1999 - QUINTA-FEIRA"),
                  (200, 300, 400, 309, "TABELA DE PREÇOS")]
        pagina = [(560, titulo + coluna(ESQUERDA, 20, True) + coluna(DIREITA, 290, True))]
        ato = rn.recortar(rn.paragrafos(pagina, True), "7.446", escaneado=True)
        rn.confere(ato, EMENTA_7446, True)
        self.assertEqual(ato[-2:], ["GARIBALDI ALVES FILHO", "Carlos Eduardo Nunes Alves"])


class Recusas(unittest.TestCase):
    ATO = ["Lei nº 7.206 de 19 de maio de 1998.", "Reconhece como de Utilidade Pública a entidade.", "O GOVERNADOR DO ESTADO: FAÇO SABER que decreta a seguinte Lei:",
           "Art. 1º. Fica reconhecido o Conselho do Bairro.", "Art. 2º. Esta Lei entra em vigor hoje.", "Palácio de Despachos, em Natal, 19 de maio de 1998, 110º da República.",
           "GARIBALDI ALVES FILHO"]

    def recusa(self, motivo, ato, ementa=""):
        with self.assertRaisesRegex(ValueError, motivo):
            rn.confere(ato, ementa)

    def test_o_ato_inteiro_passa(self):
        rn.confere(self.ATO, "Reconhece o Conselho do Bairro")

    def test_colunas_misturadas_e_texto_incompleto(self):
        a = self.ATO
        self.recusa("falta um artigo", a[:5] + ["Art. 4º. Revoga-se."] + a[5:])
        self.recusa("não começa pelo art. 1º", a[:3] + a[4:])
        self.recusa("duas fórmulas", a[:4] + a[2:])
        self.recusa("de um decreto", a[:3] + ["Art. 1º. O pagamento será dividido, em DECRETA"] + a[4:])
        self.recusa("de um decreto", a[:4] + ["Art. 2º. Este Decreto entra em vigor hoje."] + a[5:])
        self.recusa("entre a fórmula e o art. 1º", a[:3] + ["Anexo ao Decreto"] + a[3:])
        rn.confere(a[:3] + ["CAPÍTULO I", "DAS DISPOSIÇÕES GERAIS"] + a[3:], "")
        self.recusa("palavras de outro ato", a[:5] + ["Palácio de Despachos, em Natal. Reconhece como de Utilidade Pública 19 de maio de 1998, 110º da República. GARIBALDI ALVES FILHO providências."])
        self.recusa("fecho no meio de uma frase", a[:4] + ["Art. 2º. Esta Lei entra em vigor na data de sua Palácio de Despachos de Lagoa Nova, em Natal, 19 de maio de 1998, 110º da República."] + a[6:])
        self.recusa("frase cortada", a[:1] + ["Reconhece como de Utilidade Pública a"] + a[2:])
        self.recusa("faltam palavras da ementa", a, "Institui o Plano de Cargos dos Servidores da Saúde")
        self.recusa("anexo próprio", a[:4] + ["Art. 2º. Os cargos constam do Anexo I desta Lei."] + a[5:])

    def test_artigos_fora_de_ordem(self):
        self.assertTrue(rn.em_ordem([1, 2, 3], False))
        self.assertFalse(rn.em_ordem([1, 2, 8, 9, 3, 10], False))
        self.assertFalse(rn.em_ordem([1, 2, 8, 9, 3, 10], True))
        self.assertTrue(rn.em_ordem([1, 29, 2], True))  # "Art. 29" é o da lei alterada, sem as aspas
        self.assertFalse(rn.em_ordem([1, 29, 2], False))

    def test_a_frase_partida_volta_a_uma_so_e_a_cortada_e_recusada(self):
        a = self.ATO
        partida = a[:3] + ["Art. 1º. Fica reconhecido o Conselho", "do Bairro.", "02 DIÁRIO OFICIAL Sexta-Feira, 22/05/1998"] + a[4:]
        self.assertEqual(rn.com_as_frases_inteiras(partida), a)
        with self.assertRaisesRegex(ValueError, "frase cortada"):
            rn.com_as_frases_inteiras(a[:3] + ["Art. 1º. O Estado obriga-se a vincular, como", "159, complementadas pelas receitas próprias."] + a[4:])
        self.recusa("sobrou coisa do jornal", a[:4] + ["Horário de recebimento do expediente para publicação"] + a[4:])

    def test_a_epigrafe_que_o_ocr_nao_leu_direito(self):
        resto = self.ATO[2:]
        self.assertEqual(rn.com_a_epigrafe_limpa(["Lei n°. 7.548 de 29 de março de Reconhece como de Utilidade Pública a entidade.", *resto], "7.548"),
                         ["Lei n°. 7.548 de 29 de março", "Reconhece como de Utilidade Pública a entidade.", *resto])
        self.assertEqual(rn.com_a_epigrafe_limpa(["_de. - junho _do 1885.", "Autoriza a operação.", *resto], "6.783"), ["Autoriza a operação.", *resto])
        self.assertFalse(rn.em_markdown(["Autoriza a operação.", *resto], False).startswith("**"))

    def test_a_pagina_inteira_se_reconhece(self):
        self.assertFalse(rn.traz_outros_atos("\n\n".join(self.ATO)))
        self.assertTrue(rn.traz_outros_atos("\n\n".join(self.ATO * 2)))
        self.assertTrue(rn.traz_outros_atos("SUMÁRIO\n\n" + "\n\n".join(self.ATO)))

    def test_a_tabela_depois_da_assinatura_nao_se_perde_calada(self):
        with self.assertRaisesRegex(ValueError, "depois da assinatura"):
            rn.recortar(self.ATO + ["1. Nas causas de valor até R$ 3.000,00 ou 30,00"], "7.206")
        self.assertEqual(rn.recortar(self.ATO + ["Decreto nº 13.967 de 19 de maio de 1998."], "7.206"), self.ATO)

    def test_a_lei_sem_epigrafe_legivel_sai_pela_ementa_unica(self):
        def lei(n, nome):
            return [n, "Reconhece como de Utilidade Pública a entidade.", "O GOVERNADOR DO ESTADO: FAÇO SABER que decreta a seguinte Lei:", f"Art. 1º. Fica reconhecida a {nome}.",
                    "Palácio de Despachos, em Natal, 19 de maio de 1998, 110º da República.", "GARIBALDI ALVES FILHO"]
        pagina = lei("Lei nº 7.681 de 21 de junho", "CAIXA ESCOLAR WILSON ROCHA, de Tibau") + lei("7.68. 4e 21 de junho", "CAIXA ESCOLAR AUGUSTO VARELA, de Galinhos")
        ato = rn.recortar(pagina, "7.682", escaneado=True, ementa="Reconhece como de Utilidade Pública a CAIXA ESCOLAR AUGUSTO VARELA, com sede em Galinhos")
        self.assertIn("VARELA", ato[3])
        with self.assertRaisesRegex(ValueError, "0 epígrafes"):
            rn.recortar(pagina, "7.690", escaneado=True, ementa="Reconhece como de Utilidade Pública a CAIXA ESCOLAR NESTOR LIMA, de Natal")


if __name__ == "__main__":
    unittest.main()
