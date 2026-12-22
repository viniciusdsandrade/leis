"""Testes do recorte da transcrição nos PDFs do SAPL de Manaus (transcricao_da_camara).

O PDF anexado traz a transcrição do ato pela Diretoria Legislativa, fechada pela nota "Este texto não substitui o
publicado no DOM..." ou, nas leis antigas, pela data e pelas assinaturas, e depois as páginas do Diário Oficial, com os atos
vizinhos, ou a digitalização do original. O anexo do ato, quando há, vem depois do fecho, ainda nas páginas da transcrição. Os
PDFs são montados aqui mesmo; os testes de PDF precisam do poppler-utils (pdftotext, pdfseparate e pdfunite).
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_organicas_sapl as sapl  # noqa: E402
import transcricao_da_camara as casa  # noqa: E402

TRANSCRICAO_1 = [
    "DIRETORIA LEGISLATIVA",
    "LEI N. 3.728, DE 16 DE NOVEMBRO DE 2026",
    "(DOM 16.11.2026 - N. 6437, ANO XXVII)",
    "INSTITUI o Programa Municipal de Prevenção e Redução de Acidentes com Motociclistas.",
    "O PREFEITO DE MANAUS, no uso das atribuições que lhe são conferidas pela Lei Orgânica do Município,",
    "FAÇO SABER que o Poder Legislativo decretou e eu sanciono a seguinte",
    "LEI:",
    "Art. 1.º Institui-se, no âmbito do município de Manaus, o Programa Municipal de Prevenção e Redução",
    "de Acidentes com Motociclistas, com o objetivo de reduzir o número de acidentes e de mortes no trânsito.",
    "Art. 2.º São diretrizes do Programa a educação permanente para motociclistas e a melhoria da",
    "infraestrutura urbana voltada à segurança dos motociclistas e dos pedestres do município.",
    "1",
]
TRANSCRICAO_2 = [
    "DIRETORIA LEGISLATIVA",
    "Art. 3.º Fica o Poder Executivo autorizado a celebrar convênios e termos de cooperação com órgãos",
    "públicos e entidades privadas para a realização de cursos, oficinas e campanhas de segurança viária.",
    "Art. 4.º Esta Lei entra em vigor na data de sua publicação, revogadas as disposições em contrário.",
    "Manaus, 16 de novembro de 2026.",
    "FULANO DE TAL",
    "Prefeito de Manaus",
    "Este texto não substitui o publicado no DOM, de 16.11.2026 - Edição n. 6437, Ano XXVII.",
    "2",
]
DIARIO = [
    "Manaus, segunda-feira, 16 de novembro de 2026. Ano XXVII, Edição 6437",
    "Poder Executivo",
    "LEI N. 3.727, DE 16 DE NOVEMBRO DE 2026",
    "INSTITUI a campanha permanente de valorização dos servidores públicos municipais.",
    "Art. 1.º Fica instituída a campanha permanente de valorização dos servidores públicos municipais.",
    "Art. 2.º Esta Lei entra em vigor na data de sua publicação.",
    "DOM | Edição 6437 | Página 2",
]
# o anexo que começa na página da nota (Lei 3.716/2026) e o que vem na página seguinte (Lei 3.605/2025)
ANEXO_NA_PAGINA_DA_NOTA = TRANSCRICAO_2[:-1] + [
    "ANEXO ÚNICO",
    "QUADRO DE CARGOS EM COMISSÃO",
    "CARGO SIMBOLOGIA QUANTIDADE",
    "Secretário Municipal de Segurança Viária - 1",
    "2",
]
ANEXO_NA_PAGINA_SEGUINTE = [
    "DIRETORIA LEGISLATIVA",
    "ANEXO I",
    "QUADRO DE CARGO DE PROVIMENTO EM COMISSÃO",
    "CARGO SIMBOLOGIA QUANTIDADE",
    "Diretor-Presidente - 1",
    "3",
]


def texto(linhas):
    """Página como a devolve o pdftotext -layout: linhas com recuo."""
    return "\n".join(" " + linha for linha in linhas) + "\n"


def pdf(paginas):
    """PDF A4 de várias páginas, cada uma com as suas linhas em Helvetica 10, de cima para baixo."""
    def esc(t):
        return t.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    n = len(paginas)
    objetos = [b"<< /Type /Catalog /Pages 2 0 R >>",
               ("<< /Type /Pages /Kids [" + " ".join(f"{4 + 2 * i} 0 R" for i in range(n)) + f"] /Count {n} >>").encode(),
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"]
    for i, linhas in enumerate(paginas):
        partes = ["BT /F1 10 Tf"]
        for j, linha in enumerate(linhas):
            partes.append(f"1 0 0 1 40 {780 - 16 * j} Tm ({esc(linha)}) Tj")
        partes.append("ET")
        fluxo = "\n".join(partes).encode("cp1252")
        objetos.append(("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.32 841.92] "
                        f"/Resources << /Font << /F1 3 0 R >> >> /Contents {5 + 2 * i} 0 R >>").encode())
        objetos.append(b"<< /Length " + str(len(fluxo)).encode() + b" >>\nstream\n" + fluxo + b"\nendstream")
    saida = bytearray(b"%PDF-1.4\n")
    posicoes = []
    for k, obj in enumerate(objetos, 1):
        posicoes.append(len(saida))
        saida += f"{k} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(saida)
    saida += f"xref\n0 {len(objetos) + 1}\n0000000000 65535 f \n".encode()
    for p in posicoes:
        saida += f"{p:010d} 00000 n \n".encode()
    saida += f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(saida)


class PaginasDaTranscricao(unittest.TestCase):
    def test_corta_na_pagina_da_nota_de_fecho(self):
        paginas = [texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(DIARIO)]
        self.assertEqual(casa.recorte_da_transcricao(paginas).paginas, 2)

    def test_nota_na_primeira_pagina(self):
        paginas = [texto(TRANSCRICAO_1[:-1] + TRANSCRICAO_2[-2:]), texto(DIARIO), texto(DIARIO)]
        self.assertEqual(casa.recorte_da_transcricao(paginas).paginas, 1)

    def test_sem_nota_e_so_com_a_transcricao_fica_inteiro(self):
        paginas = [texto(TRANSCRICAO_1), texto(TRANSCRICAO_2[:-2])]
        self.assertEqual(casa.recorte_da_transcricao(paginas).paginas, 2)

    def test_cabecalho_antigo_e_nota_com_erro_de_grafia(self):
        antiga = (["Câmara Municipal de Manaus", "Diretoria Legislativa"] + TRANSCRICAO_1[1:-1]
                  + ["Ester texto não substitui o publicado no D.O.E. 30.12.1998 - Edição n. 29.075, Ano CV."])
        self.assertEqual(casa.recorte_da_transcricao([texto(antiga), ""]).paginas, 1)

    def test_cabecalho_da_camara_e_da_diretoria_na_mesma_linha(self):
        pagina = ["CÂMARA MUNICIPAL DE MANAUS   DIRETORIA LEGISLATIVA"] + TRANSCRICAO_2[1:]
        self.assertEqual(casa.recorte_da_transcricao([texto(pagina), texto(DIARIO)]).paginas, 1)

    def test_pagina_sem_cabecalho_antes_da_nota_retem(self):
        with self.assertRaisesRegex(RuntimeError, "página 2 do PDF não abre com o cabeçalho"):
            casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(DIARIO), texto(TRANSCRICAO_2)])

    def test_pagina_que_e_so_imagem_no_meio_da_transcricao(self):
        # Lei 772/2004: o organograma fica na página 2, sem camada de texto
        recorte = casa.recorte_da_transcricao([texto(TRANSCRICAO_1), "\n\n", texto(TRANSCRICAO_2), texto(DIARIO)])
        self.assertEqual(recorte.paginas, 3)
        self.assertEqual(recorte.falta, ("conteudo_visual_sem_transcricao",
                                         "A transcrição da Câmara traz como imagem a página 2: o arquivo traz só o texto das outras."))

    def test_texto_depois_da_nota_na_mesma_pagina_retem(self):
        pagina = TRANSCRICAO_2[:-1] + ["LEI N. 3.729, DE 16 DE NOVEMBRO DE 2026", "3"]
        with self.assertRaisesRegex(RuntimeError, "texto depois do fecho"):
            casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(pagina)])

    def test_cabecalho_no_meio_da_pagina_nao_basta(self):
        pagina = ["Manaus, segunda-feira, 16 de novembro de 2026", "DIRETORIA LEGISLATIVA"] + TRANSCRICAO_2[1:]
        with self.assertRaisesRegex(RuntimeError, "página 1 do PDF não abre com o cabeçalho"):
            casa.recorte_da_transcricao([texto(pagina)])

    def test_anexo_depois_da_nota_na_mesma_pagina(self):
        paginas = [texto(TRANSCRICAO_1), texto(ANEXO_NA_PAGINA_DA_NOTA), texto(DIARIO)]
        self.assertEqual(casa.recorte_da_transcricao(paginas).paginas, 2)

    def test_anexo_nas_paginas_seguintes_da_transcricao(self):
        paginas = [texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(ANEXO_NA_PAGINA_SEGUINTE), texto(DIARIO)]
        self.assertEqual(casa.recorte_da_transcricao(paginas).paginas, 3)

    def test_titulo_de_anexo_depois_de_outro_titulo(self):
        # Lei 3.665/2026: o "GRUPO I" e o título da tabela vêm antes do "ANEXO II"
        pagina = TRANSCRICAO_2[:-1] + ["GRUPO I", "SUBSÍDIO DOS SERVIDORES DA SAÚDE", "ANEXO II", "TABELA FINANCEIRA",
                                       "PADRÃO A B C", "1 2.673,34 2.836,13 3.327,63", "2"]
        self.assertEqual(casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(pagina), texto(DIARIO)]).paginas, 2)

    def test_texto_sem_titulo_de_anexo_nas_paginas_seguintes_retem(self):
        outra = ["DIRETORIA LEGISLATIVA", "LEI N. 3.729, DE 16 DE NOVEMBRO DE 2026",
                 "Art. 1.º Fica instituída a Semana Municipal do Ciclista.", "3"]
        with self.assertRaisesRegex(RuntimeError, "texto depois do fecho .*na página 2, sem título de anexo"):
            casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(outra), texto(DIARIO)])

    def test_pagina_da_transcricao_so_com_imagem(self):
        # LDO de 2027 (Lei 3.685/2026): os anexos digitalizados, com o cabeçalho e o número na camada de texto
        so_imagem = ["DIRETORIA LEGISLATIVA", "3", "3"]
        recorte = casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(so_imagem), texto(so_imagem), texto(DIARIO)])
        self.assertEqual(recorte.paginas, 4)
        self.assertEqual(recorte.falta, ("conteudo_visual_sem_transcricao",
                                         "A transcrição da Câmara traz como imagem as páginas 3, 4: o arquivo traz só o texto das outras."))

    def test_pagina_do_anexo_sem_o_cabecalho(self):
        # a que continua a numeração do pé é do anexo; sem o número, não há como saber
        tabela = ["QUADRO DE VAGAS", "CARGO QUANTIDADE", "Professor de Educação Infantil 10"]
        paginas = [texto(TRANSCRICAO_1), texto(ANEXO_NA_PAGINA_DA_NOTA)]
        self.assertEqual(casa.recorte_da_transcricao(paginas + [texto(tabela + ["3"])]).paginas, 3)
        with self.assertRaisesRegex(RuntimeError, "página 3 do PDF, depois da transcrição, não abre com o cabeçalho"):
            casa.recorte_da_transcricao(paginas + [texto(tabela)])

    def test_data_do_diario_sem_a_edicao(self):
        diario = ["Manaus, quinta-feira, 23 de abril de 2026"] + DIARIO[1:]
        self.assertEqual(casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(diario)]).paginas, 2)

    def test_diario_oficial_eletronico_do_legislativo(self):
        diario = ["Diário Oficial Eletrônico", "Legislativo Municipal",
                  "Manaus, sexta-feira, 25 de setembro de 2026 Ano XIV, Edição 2439 - R$ 1,00",
                  "RESOLUÇÃO N. 100, DE 25 DE SETEMBRO DE 2026"]
        self.assertEqual(casa.recorte_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(diario)]).paginas, 2)


def lei_antiga(*fecho):
    """A transcrição das leis até os anos 2000, de uma página, sem a nota: acaba na data e nas assinaturas."""
    return ["CÂMARA MUNICIPAL DE MANAUS", "DIRETORIA LEGISLATIVA", "LEI N. 1.137, DE 13 DE JUNHO DE 1972",
            "(DOE 22.06.1972 – N. 22.539 – ANO LXXVIII)", "ACRESCE série de classes ao Grupo Ocupacional Magistério.",
            "O PREFEITO MUNICIPAL DE MANAUS, usando das atribuições que lhe são conferidas,",
            "FAÇO SABER que o Poder Legislativo decretou e eu sanciono a presente LEI:",
            "Art. 1.º Fica criada a série de classes de Professor Distrital.",
            "Art. 2.º Esta Lei entrará em vigor na data de sua publicação, revogadas as disposições em contrário.",
            *(fecho or ("Manaus, 13 de junho de 1972.", "PAULO PINTO NERY", "Prefeito Municipal de Manaus")), "1"]


class LeisSemANotaDeFecho(unittest.TestCase):
    def paginas(self, *paginas):
        return casa.recorte_da_transcricao([texto(p) for p in paginas])

    def test_data_e_assinaturas_antes_da_digitalizacao(self):
        self.assertEqual(self.paginas(lei_antiga(), [], []), casa.Recorte(1))

    def test_formas_da_data(self):
        for data in ("Paço da Liberdade, em Manaus, 13 de junho de 1972.", "Manaus, 31 dejulhode 1970.", "Manaus, 22 setembro de 1972",
                     "Manaus, de dezembro de 1988.", "Manaus, 11 de mar de 2003"):
            with self.subTest(data):
                self.assertEqual(self.paginas(lei_antiga(data, "FULANO DE TAL", "Prefeito"), []).paginas, 1)
        self.assertEqual(self.paginas(lei_antiga("Prefeitura Municipal de Manaus, 13 de setembro de", "1971.", "FULANO DE TAL"), []).paginas, 1)

    def test_sem_data_vale_o_cargo_de_quem_assinou(self):
        self.assertEqual(self.paginas(lei_antiga("Dr. PAULO PINTO NERY", "Prefeito Municipal", "MÁRIO BARBOSA", "Secretário de Finanças"), []).paginas, 1)

    def test_sem_fecho_nenhum_retem(self):
        with self.assertRaisesRegex(RuntimeError, "não tem a nota nem a data que a fecham, e a página 2"):
            self.paginas(lei_antiga("parágrafo que segue na outra página"), [])

    def test_cabecalho_com_o_nome_do_poder(self):
        # nas leis de 1961, com o erro de digitação
        lei = ["ESTADO DO AMAZONAS", "CÂMARA MUNICIPAL DE MANAUS", "PODER LEGISALTIVO"] + lei_antiga()[2:]
        self.assertEqual(self.paginas(lei).paginas, 1)

    def test_poder_legislativo_sozinho_e_a_pagina_do_diario(self):
        # Lei 146/2007: a página do Diário, em colunas, abre com o nome do Poder e tem o número 3 no pé
        diario = ["PODER LEGISLATIVO Art. 2º A instituição de ensino que violar os", "ditames desta Lei estará sujeita à multa.", "3"]
        lei = lei_antiga()[:-1] + ["Este texto não substitui o publicado no D.O.M. de 12.03.2007, edição n. 1682, Ano VIII.", "1"]
        self.assertEqual(self.paginas(lei, diario).paginas, 1)

    def test_diario_antigo_com_a_camada_de_texto_de_um_ocr_ruim(self):
        diario = ["'ESTADQ000404ft2IONAS", "Mario GOVERNO HENOCH DA SILVA REIS", "ANO - LXXXV MANAUS, QUINTA-FEIRA, 21 DE DEZEMBRO DE 1978 NÚMERO -24.171",
                  "ATOS De) PCX053", "LEI N.o 1.431 DE 18 DE DEZEMBRO"]
        self.assertEqual(self.paginas(lei_antiga(), diario).paginas, 1)

    def test_pagina_que_nao_se_reconhece_retem(self):
        with self.assertRaisesRegex(RuntimeError, "página 2 do PDF, depois da transcrição"):
            self.paginas(lei_antiga(), ["RELAÇÃO DOS IMÓVEIS", "Rua Ramos Ferreira, casa de número doze", "Rua Lobo d'Almada, casa de número nove"])

    def test_assinaturas_da_mesa_em_pagina_sem_o_cabecalho(self):
        # leis promulgadas de 2009 e 2010
        primeira = lei_antiga("Manaus, 30 de março de 2010.", "Ver. LUIZ ALBERTO CARIJÓ DE GOSZTONYI", "Presidente")
        mesa = ["Ver. PAULO NASSER", "1.º Vice-Presidente", "Ver. HISSA NAGIB ABRAHÃO FILHO", "Ouvidor-Geral",
                "Este texto não substitui o publicado no D. O. M. de 31.03.2010 edição n. 2416, Ano XI", "2"]
        self.assertEqual(self.paginas(primeira, mesa, DIARIO).paginas, 2)
        continua = ["Art. 6.° Esta Lei entra em vigor na data de sua publicação.", "Manaus, 24 de agosto de 2010.", *mesa]
        self.assertEqual(self.paginas(lei_antiga("consignada no orçamento."), continua, DIARIO).paginas, 2)

    def test_notas_da_camara_depois_do_fecho(self):
        notas = ["Este texto não substitui o publicado no D.O.E. de 22.06.1972, edição n. 22.539, Ano", "LXXVIII.",
                 "Alterada pela Lei n. 1.154, de 23.12.1972.", "Revogada pela Lei n. 2.416, de 29.01.2019. Publicada no DOM de 29.01.2019."]
        self.assertEqual(self.paginas(lei_antiga()[:-1] + notas, []), casa.Recorte(1))

    def test_errata_transcrita_depois_das_assinaturas(self):
        errata = ["ERRATA", "ONDE SE LÊ:", "LEI N. 095, DE 03 DE SETEMBRO DE 1991", "LEIA-SE:", "LEI N. 085, DE 03 DE SETEMBRO DE 1991"]
        self.assertEqual(self.paginas(lei_antiga()[:-1] + errata, []).paginas, 1)

    def test_mensagem_de_veto_fica_fora(self):
        lei, veto = lei_antiga()[:-1], ["MENSAGEM Nº 17/2022", "Senhor Presidente,", "Comunico a Vossa Excelência o veto parcial ao Art. 3º do Projeto de Lei."]
        nota = ["Este texto não substitui o publicado no DOM de 22.06.2022 – Edição n. 5.360, Ano XXIII."]
        self.assertEqual(self.paginas(lei + nota + veto, ["DIRETORIA LEGISLATIVA", "do projeto."], DIARIO), casa.Recorte(1, "MENSAGEM Nº 17/2022"))
        self.assertEqual(self.paginas(lei + nota, ["DIRETORIA LEGISLATIVA"] + veto, DIARIO), casa.Recorte(1))

    def test_segunda_copia_da_transcricao_fica_fora(self):
        self.assertEqual(self.paginas(lei_antiga(), lei_antiga(), []), casa.Recorte(1))

    def test_epigrafe_repetida_antes_do_anexo(self):
        anexo = ["CÂMARA MUNICIPAL DE MANAUS", "DIRETORIA LEGISLATIVA", "LEI N. 1.137, DE 13 DE JUNHO DE 1972", "ANEXO I", "CARGO QUANTIDADE",
                 "Professor 10", "Diretor 1", "Inspetor 2"]
        self.assertEqual(self.paginas(lei_antiga(), anexo, []).paginas, 2)


class AnexoQueFalta(unittest.TestCase):
    def falta(self, *artigos, titulo="INSTITUI o quadro do magistério."):
        lei = lei_antiga()
        return casa.recorte_da_transcricao([texto(lei[:4] + [titulo] + lei[5:8] + list(artigos) + lei[8:]), ""]).falta

    def test_anexo_da_propria_lei(self):
        for artigo in ("Art. 2.º Os cargos são os constantes do Anexo Único desta Lei.", "Art. 2.º Os vencimentos obedecerão à tabela anexa.",
                       "Art. 2.º O orçamento é discriminado pelos anexos integrantes desta Lei.", "Art. 2.º Ficam fixados na forma do anexo I."):
            with self.subTest(artigo):
                estado, motivo = self.falta(artigo)
                self.assertEqual(estado, "suplemento_ausente_na_transcricao")
                self.assertIn("pode estar nas páginas seguintes do PDF", motivo)

    def test_anexo_que_nao_e_da_lei(self):
        for artigo in ("Art. 2.º O pedido será anexo ao processo.", "Art. 2.º O imposto e as taxas anexas serão cobrados em cotas.",
                       "Art. 2.º A elaboração de demonstrativos e anexos, sem prejuízo de outros requisitos.",
                       "Art. 2.º Balanços orçamentário (anexo 12) e financeiro (anexo 13).",
                       "Art. 2.º Fica revogado o Anexo Único da Lei n. 1.296, de 2 de dezembro de 1975."):
            with self.subTest(artigo):
                self.assertEqual(self.falta(artigo), ())

    def test_anexo_da_lei_alterada(self):
        titulo = "ALTERA dispositivos da Lei n. 591, de 23 de março de 2001."
        self.assertEqual(self.falta("Art. 2.º O Anexo IV, relativo às atribuições do cargo, passa a ter esta redação.", titulo=titulo), ())
        self.assertTrue(self.falta("Art. 2.º O Anexo IV passa a vigorar na forma do Anexo Único desta Lei.", titulo=titulo))

    def test_anexo_transcrito_em_pagina_sem_titulo(self):
        lei = lei_antiga()[:-1] + ["Este texto não substitui o publicado no D.O.E. de 22.06.1972, edição n. 22.539, Ano LXXVIII."]
        lei[7] = "Art. 1.º As especificações dos cargos são as constantes dos anexos à presente Lei."
        ficha = ["CÂMARA MUNICIPAL DE MANAUS", "DIRETORIA LEGISLATIVA", "PROFESSOR DISTRITAL I", "I – OBJETIVO", "Preparar e ministrar o ensino."]
        self.assertEqual(casa.recorte_da_transcricao([texto(lei), texto(ficha), ""]), casa.Recorte(2))


class TextoDaLei(unittest.TestCase):
    def test_tira_o_cabecalho_da_casa(self):
        lei = "LEI N. 1.137, DE 13 DE JUNHO DE 1972\n\n**Art. 1.º** Fica criada.\n"
        self.assertEqual(casa.so_a_lei("CÂMARA MUNICIPAL DE MANAUS DIRETORIA LEGISLATIVA\n\n" + lei), lei)
        self.assertEqual(casa.so_a_lei("ESTADO DO AMAZONAS CÂMARA MUNICIPAL DE MANAUS PODER LEGISALTIVO " + lei), lei)

    def test_corta_na_mensagem_de_veto(self):
        lei = "LEI N. 2.900, DE 1.º DE JUNHO DE 2022\n\n**Art. 1.º** Fica criada.\n"
        self.assertEqual(casa.so_a_lei(lei + "\nMENSAGEM N. 18/2022 Senhor Presidente,\n\nComunico o veto.\n", "MENSAGEM N. 18/2022"), lei)
        with self.assertRaisesRegex(RuntimeError, "mensagem de veto"):
            casa.so_a_lei(lei, "MENSAGEM N. 18/2022")

    def test_situacao_depois_de_virgula(self):
        notas = "Alterada pela Lei n. 347, de 19 de junho de 1951, Ver Lei n. 547, de 19 de outubro de 1955, Revogada pela Lei n. 2416, de 29.01.2019. Publicada no DOM"
        self.assertEqual(casa.situacao(f"**Art. 1.º** Fica criada.\n\nManaus, 2 de dezembro de 1949.\n\n{notas}\n"), "Revogada pela Lei n. 2416, de 29.01.2019")

    def test_situacao(self):
        nota = "Este texto não substitui o publicado no DOM de 02.07.2019 – Edição n. 4629, Ano XX."
        for depois, situacao in (
                ("Revogada pela Lei n. 2.416, de 29.01.2019. Publicada no DOM de 29.01.2019.", "Revogada pela Lei n. 2.416, de 29.01.2019"),
                ("Vide Lei n. 1.126, de 05.06.2007. Publicada no DOM de 06.06.2007. Revogada pela Lei 1314 de 04.03.2009 publicada no DOM de 04.03.2009.",
                 "Revogada pela Lei 1314 de 04.03.2009"),
                ("A partir de 01.01.2018, fica revogada pela Lei n. 2.251, de 02.10.2017, Publicada no DOM de 02.10.2017", "Revogada pela Lei n. 2.251, de 02.10.2017"),
                ("Revogada pelas Leis:\nLei n. 2290, de 28.12.2017, Publicada no DOM de 28.12.2017. Edição n. 4.273.\nLei n. 2292, de 28.12.2017, Publicada no DOM.",
                 "Revogada pelas Leis n. 2290, de 28.12.2017 e n. 2292, de 28.12.2017"),
                ("Alterada pela Lei n. 566, de 20.03.2024.", ""),
                ("Revogada parcialmente pela Lei n. 566, de 20.03.2024.", ""),
                ("Revogada pela Lei n. 566, de 20.03.2024.\n\nRepristinada pela Lei n. 590, de 13.12.2024.", "")):
            with self.subTest(depois):
                for junta in ("\n\n", " "):  # o conversor junta as notas num parágrafo
                    self.assertEqual(casa.situacao(f"**Art. 1.º** Fica revogada pela Lei n. 1.\n\n{nota}{junta}{depois}\n"), situacao)


class RecorteDoPdf(unittest.TestCase):
    def test_tira_as_paginas_do_diario(self):
        recorte, nota, _ = casa.recortar(pdf([TRANSCRICAO_1, TRANSCRICAO_2, DIARIO]))
        paginas = casa.textos_das_paginas(recorte)
        self.assertEqual(len(paginas), 2)
        self.assertIn("Este texto não substitui", paginas[1])
        self.assertNotIn("3.727", "".join(paginas))
        self.assertEqual(nota, "transcrição da Câmara nas 2 primeiras páginas do PDF anexado no SAPL; a página "
                               "seguinte, do Diário Oficial em que o ato saiu, ficou fora do texto; o PDF inteiro "
                               "está em fonte_texto")

    def test_recorte_de_uma_pagina(self):
        primeira = TRANSCRICAO_1[:-1] + TRANSCRICAO_2[1:-1]
        recorte, nota, _ = casa.recortar(pdf([primeira, DIARIO, DIARIO]))
        self.assertEqual(len(casa.textos_das_paginas(recorte)), 1)
        self.assertTrue(nota.startswith("transcrição da Câmara na primeira página do PDF anexado no SAPL; as 2 "
                                        "páginas seguintes, do Diário Oficial em que o ato saiu, ficaram fora"))

    def test_recorte_leva_o_anexo_das_paginas_seguintes(self):
        bruto = pdf([TRANSCRICAO_1, TRANSCRICAO_2, ANEXO_NA_PAGINA_SEGUINTE, DIARIO])
        recorte, nota, _ = casa.recortar(bruto)
        paginas = casa.textos_das_paginas(recorte)
        self.assertEqual(len(paginas), 3)
        self.assertIn("Diretor-Presidente", paginas[2])
        self.assertTrue(nota.startswith("transcrição da Câmara nas 3 primeiras páginas do PDF anexado no SAPL; a "
                                        "página seguinte, do Diário Oficial"))
        corpo, motivo = sapl.corpo_de_fonte(recorte, "https://sapl.cmm.am.gov.br/media/lei.pdf")
        self.assertIsNone(motivo)
        self.assertIn("QUADRO DE CARGO DE PROVIMENTO EM COMISSÃO", corpo)
        self.assertNotIn("3.727", corpo)

    def test_pdf_so_com_a_transcricao_passa_igual(self):
        bruto = pdf([TRANSCRICAO_1, TRANSCRICAO_2])
        self.assertEqual(casa.recortar(bruto), (bruto, None, casa.Recorte(2)))

    def test_pagina_em_imagem_sai_do_pdf(self):
        # com ela, o conversor tomaria o PDF por digitalizado e leria por OCR até as páginas que têm texto
        so_imagem = ["DIRETORIA LEGISLATIVA", "3"]
        recorte, nota, dados = casa.recortar(pdf([TRANSCRICAO_1, TRANSCRICAO_2, so_imagem, DIARIO]))
        self.assertEqual(dados.imagens, (3,))
        self.assertEqual(len(casa.textos_das_paginas(recorte)), 2)
        self.assertTrue(nota.startswith("transcrição da Câmara nas 3 primeiras páginas"))
        sem_diario, nota, _ = casa.recortar(pdf([TRANSCRICAO_1, TRANSCRICAO_2, so_imagem]))
        self.assertEqual((len(casa.textos_das_paginas(sem_diario)), nota), (2, None))

    def test_texto_convertido_sem_o_ato_vizinho(self):
        recorte, _, _ = casa.recortar(pdf([TRANSCRICAO_1, TRANSCRICAO_2, DIARIO]))
        corpo, motivo = sapl.corpo_de_fonte(recorte, "https://sapl.cmm.am.gov.br/media/lei.pdf")
        self.assertIsNone(motivo)
        self.assertIn("Art. 4.º", corpo)
        self.assertIn("Este texto não substitui o publicado no DOM", corpo)
        self.assertNotIn("3.727", corpo)
        self.assertNotIn("segunda-feira", corpo)


class OutroAto(unittest.TestCase):
    def test_citacao_nao_e_outro_ato(self):
        lei = "LEI N. 1.955, DE 29 DE DEZEMBRO DE 2014\n\nALTERA a\n\n{}FAÇO SABER que decretou\n\n**Art. 1.º** Fica criado o cargo.\n\n"
        def outros(resto, antes=lei.format("")):
            return len(casa.de_outro_ato(antes + resto, [{"posicao_no_corpo": len(antes)}]))
        self.assertEqual(outros("Lei n. 2.404, de 16 de janeiro de 2019. Publicada no DOM de 16.01.2019 – Edição n. 4.518, Ano XX.\n"), 0)
        self.assertEqual(outros("LEI N. 1.223, DE 26 DE MARÇO DE 2008\n\nANEXO II\n"), 0)
        self.assertEqual(outros("LEI N. 1.956, DE 29 DE DEZEMBRO DE 2014\n\nO PREFEITO DE MANAUS, FAÇO SABER que o Poder Legislativo decretou\n"), 1)
        self.assertEqual(outros("LEI N. 3.732, DE 4 DE DEZEMBRO DE 2026 (DOM 04.12.2026 – N. 6451)\n\n**Art. 1.º** Fica.\n", ""), 1)
        citada = lei.format("Lei n. 175, de 10.3.93, e dá outras providências.\n\n")  # na ementa, antes da fórmula da própria lei
        self.assertEqual(casa.de_outro_ato(citada, [{"posicao_no_corpo": citada.index("Lei n. 175") + 20}]), [])


if __name__ == "__main__":
    unittest.main()
