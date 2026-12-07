"""Testes do recorte da transcrição nos PDFs do SAPL de Manaus (baixar_organicas_sapl.paginas_da_transcricao).

O PDF anexado traz a transcrição do ato pela Diretoria Legislativa, fechada pela nota "Este texto não substitui o
publicado no DOM...", e depois as páginas do Diário Oficial, com os atos vizinhos. O anexo do ato, quando há, vem
depois da nota, ainda nas páginas da transcrição. Os PDFs são montados aqui mesmo; os testes de PDF precisam do
poppler-utils (pdftotext, pdfseparate e pdfunite).
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_organicas_sapl as sapl  # noqa: E402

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
        self.assertEqual(sapl.paginas_da_transcricao(paginas), 2)

    def test_nota_na_primeira_pagina(self):
        paginas = [texto(TRANSCRICAO_1[:-1] + TRANSCRICAO_2[-2:]), texto(DIARIO), texto(DIARIO)]
        self.assertEqual(sapl.paginas_da_transcricao(paginas), 1)

    def test_sem_nota_e_so_com_a_transcricao_fica_inteiro(self):
        paginas = [texto(TRANSCRICAO_1), texto(TRANSCRICAO_2[:-2])]
        self.assertEqual(sapl.paginas_da_transcricao(paginas), 2)

    def test_cabecalho_antigo_e_nota_com_erro_de_grafia(self):
        antiga = (["Câmara Municipal de Manaus", "Diretoria Legislativa"] + TRANSCRICAO_1[1:-1]
                  + ["Ester texto não substitui o publicado no D.O.E. 30.12.1998 - Edição n. 29.075, Ano CV."])
        self.assertEqual(sapl.paginas_da_transcricao([texto(antiga), ""]), 1)

    def test_cabecalho_da_camara_e_da_diretoria_na_mesma_linha(self):
        pagina = ["CÂMARA MUNICIPAL DE MANAUS   DIRETORIA LEGISLATIVA"] + TRANSCRICAO_2[1:]
        self.assertEqual(sapl.paginas_da_transcricao([texto(pagina), texto(DIARIO)]), 1)

    def test_pagina_sem_cabecalho_antes_da_nota_retem(self):
        with self.assertRaisesRegex(RuntimeError, "página 2 do PDF não abre com o cabeçalho"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(DIARIO), texto(TRANSCRICAO_2)])

    def test_pagina_sem_texto_antes_da_nota_retem(self):
        with self.assertRaisesRegex(RuntimeError, "página 2 do PDF sem camada de texto"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), "\n\n", texto(TRANSCRICAO_2)])

    def test_texto_depois_da_nota_na_mesma_pagina_retem(self):
        pagina = TRANSCRICAO_2[:-1] + ["LEI N. 3.729, DE 16 DE NOVEMBRO DE 2026", "3"]
        with self.assertRaisesRegex(RuntimeError, "texto depois da nota"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(pagina)])

    def test_cabecalho_no_meio_da_pagina_nao_basta(self):
        pagina = ["Manaus, segunda-feira, 16 de novembro de 2026", "DIRETORIA LEGISLATIVA"] + TRANSCRICAO_2[1:]
        with self.assertRaisesRegex(RuntimeError, "página 1 do PDF não abre com o cabeçalho"):
            sapl.paginas_da_transcricao([texto(pagina)])

    def test_anexo_depois_da_nota_na_mesma_pagina(self):
        paginas = [texto(TRANSCRICAO_1), texto(ANEXO_NA_PAGINA_DA_NOTA), texto(DIARIO)]
        self.assertEqual(sapl.paginas_da_transcricao(paginas), 2)

    def test_anexo_nas_paginas_seguintes_da_transcricao(self):
        paginas = [texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(ANEXO_NA_PAGINA_SEGUINTE), texto(DIARIO)]
        self.assertEqual(sapl.paginas_da_transcricao(paginas), 3)

    def test_titulo_de_anexo_depois_de_outro_titulo(self):
        # Lei 3.665/2026: o "GRUPO I" e o título da tabela vêm antes do "ANEXO II"
        pagina = TRANSCRICAO_2[:-1] + ["GRUPO I", "SUBSÍDIO DOS SERVIDORES DA SAÚDE", "ANEXO II", "TABELA FINANCEIRA",
                                       "PADRÃO A B C", "1 2.673,34 2.836,13 3.327,63", "2"]
        self.assertEqual(sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(pagina), texto(DIARIO)]), 2)

    def test_texto_sem_titulo_de_anexo_nas_paginas_seguintes_retem(self):
        outra = ["DIRETORIA LEGISLATIVA", "LEI N. 3.729, DE 16 DE NOVEMBRO DE 2026",
                 "Art. 1.º Fica instituída a Semana Municipal do Ciclista.", "3"]
        with self.assertRaisesRegex(RuntimeError, "texto depois da nota .*na página 2, sem título de anexo"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(outra), texto(DIARIO)])

    def test_pagina_da_transcricao_so_com_imagem_retem(self):
        # LDO de 2027 (Lei 3.685/2026): os anexos digitalizados, com o cabeçalho e o número na camada de texto
        so_imagem = ["DIRETORIA LEGISLATIVA", "3", "3"]
        with self.assertRaisesRegex(RuntimeError, "página 3 da transcrição só com o cabeçalho e o número"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(so_imagem), texto(DIARIO)])

    def test_pagina_depois_da_transcricao_fora_do_diario_retem(self):
        # uma página do anexo cujo cabeçalho o pdftotext não pusesse na primeira linha sairia como Diário Oficial
        tabela = ["QUADRO DE VAGAS", "CARGO QUANTIDADE", "Professor de Educação Infantil 10", "3"]
        with self.assertRaisesRegex(RuntimeError, "página 3 do PDF, depois da transcrição, não abre com o cabeçalho"):
            sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(ANEXO_NA_PAGINA_DA_NOTA), texto(tabela)])

    def test_data_do_diario_sem_a_edicao(self):
        diario = ["Manaus, quinta-feira, 23 de abril de 2026"] + DIARIO[1:]
        self.assertEqual(sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(diario)]), 2)

    def test_diario_oficial_eletronico_do_legislativo(self):
        diario = ["Diário Oficial Eletrônico", "Legislativo Municipal",
                  "Manaus, sexta-feira, 25 de setembro de 2026 Ano XIV, Edição 2439 - R$ 1,00",
                  "RESOLUÇÃO N. 100, DE 25 DE SETEMBRO DE 2026"]
        self.assertEqual(sapl.paginas_da_transcricao([texto(TRANSCRICAO_1), texto(TRANSCRICAO_2), texto(diario)]), 2)


class RecorteDoPdf(unittest.TestCase):
    def test_tira_as_paginas_do_diario(self):
        recorte, nota = sapl.recortar_transcricao(pdf([TRANSCRICAO_1, TRANSCRICAO_2, DIARIO]))
        paginas = sapl.textos_das_paginas(recorte)
        self.assertEqual(len(paginas), 2)
        self.assertIn("Este texto não substitui", paginas[1])
        self.assertNotIn("3.727", "".join(paginas))
        self.assertEqual(nota, "transcrição da Câmara nas 2 primeiras páginas do PDF anexado no SAPL; a página "
                               "seguinte, do Diário Oficial em que o ato saiu, ficou fora do texto; o PDF inteiro "
                               "está em fonte_texto")

    def test_recorte_de_uma_pagina(self):
        primeira = TRANSCRICAO_1[:-1] + TRANSCRICAO_2[1:-1]
        recorte, nota = sapl.recortar_transcricao(pdf([primeira, DIARIO, DIARIO]))
        self.assertEqual(len(sapl.textos_das_paginas(recorte)), 1)
        self.assertTrue(nota.startswith("transcrição da Câmara na primeira página do PDF anexado no SAPL; as 2 "
                                        "páginas seguintes, do Diário Oficial em que o ato saiu, ficaram fora"))

    def test_recorte_leva_o_anexo_das_paginas_seguintes(self):
        bruto = pdf([TRANSCRICAO_1, TRANSCRICAO_2, ANEXO_NA_PAGINA_SEGUINTE, DIARIO])
        recorte, nota = sapl.recortar_transcricao(bruto)
        paginas = sapl.textos_das_paginas(recorte)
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
        self.assertEqual(sapl.recortar_transcricao(bruto), (bruto, None))

    def test_texto_convertido_sem_o_ato_vizinho(self):
        recorte, _ = sapl.recortar_transcricao(pdf([TRANSCRICAO_1, TRANSCRICAO_2, DIARIO]))
        corpo, motivo = sapl.corpo_de_fonte(recorte, "https://sapl.cmm.am.gov.br/media/lei.pdf")
        self.assertIsNone(motivo)
        self.assertIn("Art. 4.º", corpo)
        self.assertIn("Este texto não substitui o publicado no DOM", corpo)
        self.assertNotIn("3.727", corpo)
        self.assertNotIn("segunda-feira", corpo)


if __name__ == "__main__":
    unittest.main()
