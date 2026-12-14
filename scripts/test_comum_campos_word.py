"""Instruções de campo do .doc do Word que o textutil deixa no texto (comum.sem_instrucoes_de_campo) e o texto do Word
lido do binário (comum.texto_do_word)."""
import os
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (DocWordRetido, documento_para_md, extrair_texto, faixas_de_instrucao,  # noqa: E402
                   html_do_doc_word, html_para_md, sem_campo_pagina_word, sem_instrucoes_de_campo, texto_do_word)

LIVRE, FIM, SETOR_DA_FAT = 0xFFFFFFFF, 0xFFFFFFFE, 0xFFFFFFFD


def cfb(fluxos):
    """Arquivo OLE (MS-CFB, versão 3, setores de 512 bytes) com até três fluxos na raiz: o de 4096 bytes ou mais em
    setores, o menor no mini fluxo. Setor 0: FAT; 1: diretório; 2: mini FAT; depois o mini fluxo e os fluxos."""
    mini, minifat, inicios = b"", [], {}
    for nome, dados in fluxos.items():
        if len(dados) < 4096:
            n = -(-len(dados) // 64)
            inicios[nome] = len(minifat)
            minifat += list(range(len(minifat) + 1, len(minifat) + n)) + [FIM]
            mini += dados.ljust(n * 64, b"\0")
    setores, fat = [], [SETOR_DA_FAT, FIM, FIM]

    def gravar(dados):
        n = -(-len(dados) // 512)
        inicio = len(fat)
        fat.extend(list(range(inicio + 1, inicio + n)) + [FIM])
        setores.append(dados.ljust(n * 512, b"\0"))
        return inicio

    raiz = gravar(mini) if mini else FIM
    for nome, dados in fluxos.items():
        if len(dados) >= 4096:
            inicios[nome] = gravar(dados)

    def entrada(nome, tipo, inicio, tamanho, esquerda=LIVRE, direita=LIVRE, filho=LIVRE):
        n = (nome + "\0").encode("utf-16-le")
        return (n.ljust(64, b"\0") + struct.pack("<HBB3I", len(n), tipo, 1, esquerda, direita, filho) + b"\0" * 36
                + struct.pack("<IQ", inicio, tamanho))

    # a árvore dos irmãos: o do meio no alto, os de antes à esquerda e os de depois à direita
    esquerda, direita = {}, {}

    def arvore(ids):
        if not ids:
            return LIVRE
        meio = len(ids) // 2
        esquerda[ids[meio]], direita[ids[meio]] = arvore(ids[:meio]), arvore(ids[meio + 1:])
        return ids[meio]

    diretorio = entrada("Root Entry", 5, raiz, len(mini), filho=arvore(list(range(1, len(fluxos) + 1))))
    for k, nome in enumerate(fluxos, 1):
        diretorio += entrada(nome, 2, inicios[nome], len(fluxos[nome]), esquerda[k], direita[k])
    cabecalho = (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\0" * 16 + struct.pack("<5H", 0x3E, 3, 0xFFFE, 9, 6)
                 + b"\0" * 6 + struct.pack("<9I", 0, 1, 1, 0, 4096, 2, 1, FIM, 0)
                 + struct.pack("<109I", 0, *[LIVRE] * 108))
    return (cabecalho + struct.pack("<128I", *fat, *[LIVRE] * (128 - len(fat))) + diretorio.ljust(512, b"\0")
            + struct.pack("<128I", *minifat, *[LIVRE] * (128 - len(minifat))) + b"".join(setores))


def doc_word(*pecas, opcoes=0x0200, nfib=0x00C1, ccp=None, contagens=None, na_tabela=None, paginas=b""):
    """.doc mínimo do Word 97: o FIB, o texto nas peças dadas, (texto, comprimido), e no 1Table a tabela de peças,
    depois de um Prc (propriedades), como o Word grava às vezes. Na árvore do diretório, o WordDocument fica à
    esquerda do SummaryInformation e o 1Table à direita. `contagens`, {posição no FIB: inteiro}, grava outros
    campos do FIB, como o tamanho das notas e dos comentários. `na_tabela`, {número do par no FIB: bytes}, grava
    outras estruturas no 1Table, depois da tabela de peças, e a posição e o tamanho de cada uma no par dela. `paginas`
    são as páginas de 512 bytes que ficam no WordDocument a partir da 8, como as das propriedades de parágrafo."""
    texto, cps, pcds = b"", [0], b""
    for parte, comprimido in pecas:
        fc = 0x400 + len(texto)
        pcds += struct.pack("<HIH", 0, fc * 2 | 0x40000000 if comprimido else fc, 0)
        texto += parte.encode("cp1252") if comprimido else parte.encode("utf-16-le")
        cps.append(cps[-1] + len(parte.encode("utf-16-le")) // 2)
    plc = struct.pack(f"<{len(cps)}I", *cps) + pcds
    clx = b"\x01" + struct.pack("<h", 2) + b"\0\0" + b"\x02" + struct.pack("<I", len(plc)) + plc
    fib = bytearray(0x400)
    struct.pack_into("<HH", fib, 0, 0xA5EC, nfib)
    struct.pack_into("<H", fib, 0x0A, opcoes)
    struct.pack_into("<H", fib, 0x20, 14)
    struct.pack_into("<H", fib, 0x3E, 22)
    struct.pack_into("<I", fib, 0x4C, cps[-1] if ccp is None else ccp)
    struct.pack_into("<H", fib, 0x98, 93)
    struct.pack_into("<II", fib, 0x9A + 33 * 8, 0, len(clx))
    for posicao, valor in (contagens or {}).items():
        struct.pack_into("<i", fib, posicao, valor)
    tabela = clx
    for par, dados in (na_tabela or {}).items():
        struct.pack_into("<II", fib, 0x9A + par * 8, len(tabela), len(dados))
        tabela += dados
    return cfb({"WordDocument": (bytes(fib) + texto).ljust(4096, b"\0") + paginas,
                "\x05SummaryInformation": b"\xfe\xff" * 24,
                "1Table": tabela})


def textutil(html, txt):
    """Simula o textutil: a saída de -convert html ou de -convert txt."""
    def run(args, **_):
        formato = args[args.index("-convert") + 1]
        return mock.Mock(returncode=0, stdout=(html if formato == "html" else txt).encode("utf-8"))
    return run


class TextoDoWordTest(unittest.TestCase):
    def test_le_as_pecas_comprimida_e_em_utf16(self):
        bruto = doc_word(('Art. 1º “Fica” – ação \x13 HYPERLINK "u" \x14', True), ("≥ 60 anos\x15\r", False))
        self.assertEqual(texto_do_word(bruto), ('Art. 1º “Fica” – ação \x13 HYPERLINK "u" \x14≥ 60 anos\x15\r', None))

    def test_caractere_fora_do_plano_basico_conta_duas_posicoes(self):
        self.assertEqual(texto_do_word(doc_word(("a 𝑥 b\r", False))), ("a 𝑥 b\r", None))

    def test_recusa_o_que_nao_le(self):
        self.assertEqual(texto_do_word(b"%PDF-1.4"), (None, "OLE sem o fluxo WordDocument legível"))
        planilha = cfb({"Workbook": b"\x09\x08" * 3000})
        self.assertEqual(texto_do_word(planilha), (None, "OLE sem o fluxo WordDocument legível"))
        self.assertEqual(texto_do_word(doc_word(("a", True), opcoes=0x0300)), (None, "documento do Word criptografado"))
        self.assertEqual(texto_do_word(doc_word(("a", True), nfib=0x65)), (None, "FIB que não é do Word 97 em diante"))
        self.assertEqual(texto_do_word(doc_word(("a", True), opcoes=0)), (None, "sem o fluxo de tabela do Word"))
        self.assertEqual(texto_do_word(doc_word(("Art. 1º", True))[:2048]),
                         (None, "OLE sem o fluxo WordDocument legível"))
        self.assertEqual(texto_do_word(doc_word(("Art. 1º", True), ccp=9)),
                         (None, "tabela de peças do Word sem o texto inteiro"))


class FaixasDeInstrucaoTest(unittest.TestCase):
    def test_do_inicio_ao_separador_ou_ao_fim_sem_resultado(self):
        texto = 'a \x13 PAGE \x141\x15 b \x13 XE "x" \x15 c'
        self.assertEqual(faixas_de_instrucao(texto), [(2, 9), (texto.index("\x13", 3), texto.index("\x15", 12))])

    def test_vale_o_primeiro_separador_e_o_fim_avulso_nao_conta(self):
        texto = "a \x15 b \x13 PAGE \x14 1 \x14 2\x15"
        self.assertEqual(faixas_de_instrucao(texto), [(texto.index("\x13"), texto.index("\x14"))])

    def test_campo_na_instrucao_de_outro_se_une_e_o_do_resultado_fica_a_parte(self):
        texto = ('\x13 IF \x13 MERGEFIELD x \x14v\x15 = "v" "um" \x14um\x15 \x13 TOC \x14\x13 PAGEREF _Toc1 \x141'
                 '\x15\x15')
        se, toc, pageref = texto.index("\x13"), texto.index("\x13 TOC"), texto.index("\x13 PAGEREF")
        self.assertEqual(faixas_de_instrucao(texto), [(se, texto.index("\x14um")), (toc, texto.index("\x14", toc)),
                                                      (pageref, texto.index("\x14", pageref))])


class SemInstrucoesDeCampoTest(unittest.TestCase):
    def test_hyperlink_sai_e_o_resultado_fica(self):
        # Lei 11.134/2018 de Belo Horizonte; o título e o estilo do <head> não contam como texto
        texto = 'Lei nº \x13 HYPERLINK "https://x.br/l?a=1&b=2" \x146.939\x15, de 1995.\r'
        estilo = "p.p1 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Arial}\n" * 8
        html = (f'<html><head><title>Lei</title><style>{estilo}</style></head><body>'
                '<p class="p1">Lei nº  HYPERLINK "https://x.br/l?a=1&amp;b=2" 6.939, de 1995.</p></body></html>')
        novo_html, novo_txt, motivo = sem_instrucoes_de_campo(
            html, 'Lei nº  HYPERLINK "https://x.br/l?a=1&b=2" 6.939, de 1995.\n', texto)
        self.assertIsNone(motivo)
        self.assertEqual(html_para_md(novo_html), "Lei nº 6.939, de 1995.\n")
        self.assertEqual(novo_txt, "Lei nº   6.939, de 1995.\n")

    def test_instrucao_partida_por_tags_sai_e_as_tags_ficam(self):
        # Lei 11.070/2017: a legenda numerada pelo campo SEQ
        texto = "Tabela \x13 SEQ Tabela \\* ARABIC \x141\x15 – Conjunto\r"
        novo_html, novo_txt, _ = sem_instrucoes_de_campo("<p>Tabela <b>SEQ Tab</b>ela \\* ARABIC 1 – Conjunto</p>",
                                                         "Tabela  SEQ Tabela \\* ARABIC 1 – Conjunto\n", texto)
        self.assertEqual(novo_html, "<p>Tabela <b></b> 1 – Conjunto</p>")
        self.assertEqual(novo_txt, "Tabela   1 – Conjunto\n")

    def test_sumario_com_campos_no_resultado_do_toc(self):
        # anexos da Lei 11.190/2019: HYPERLINK e PAGEREF dentro do resultado do TOC
        texto = ('SUMÁRIO\r\x13 TOC \\o "3-3" \\h \x14\x13 HYPERLINK \\l "_Toc1" \x14SUMÁRIO EXECUTIVO\t\x13 PAGEREF '
                 '_Toc1 \\h \x1417\x15\x15\r\x15Art. 1º\r')
        html = ('<p>SUMÁRIO</p><p>TOC \\o "3-3" \\h HYPERLINK \\l "_Toc1" SUMÁRIO EXECUTIVO\tPAGEREF _Toc1 \\h 17</p>'
                '<p>Art. 1º</p>')
        txt = 'SUMÁRIO\nTOC \\o "3-3" \\h HYPERLINK \\l "_Toc1" SUMÁRIO EXECUTIVO\tPAGEREF _Toc1 \\h 17\nArt. 1º\n'
        novo_html, novo_txt, motivo = sem_instrucoes_de_campo(html, txt, texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>SUMÁRIO</p><p>  SUMÁRIO EXECUTIVO\t 17</p><p>Art. 1º</p>")
        self.assertEqual(novo_txt, "SUMÁRIO\n  SUMÁRIO EXECUTIVO\t 17\nArt. 1º\n")

    def test_instrucoes_iguais_saem_cada_uma_no_seu_lugar(self):
        # Lei 11.130/2018: duas fórmulas no mesmo parágrafo; a imagem delas o textutil não traz
        texto = "formulação:\r\x13 EMBED Equation.3 \x14\x01\x15, sendo \x13 EMBED Equation.3 \x14\x01\x15,\rOnde\r"
        novo_html, _, _ = sem_instrucoes_de_campo(
            "<p>formulação:</p><p> EMBED Equation.3 , sendo  EMBED Equation.3 ,</p><p>Onde</p>",
            "formulação:\n EMBED Equation.3 , sendo  EMBED Equation.3 ,\nOnde\n", texto)
        self.assertEqual(novo_html, "<p>formulação:</p><p>  , sendo   ,</p><p>Onde</p>")

    def test_campo_na_instrucao_de_outro_e_campo_sem_resultado(self):
        texto = 'Valor: \x13 IF \x13 MERGEFIELD x \x14v\x15 = "v" "um" \x14um\x15 real\x13 XE "real" \x15.\r'
        saida = 'Valor:  IF  MERGEFIELD x v = "v" "um" um real XE "real" .'
        novo_html, _, motivo = sem_instrucoes_de_campo(f"<p>{saida}</p>", saida + "\n", texto)
        self.assertIsNone(motivo)
        self.assertEqual(html_para_md(novo_html), "Valor: um real .\n")

    def test_caixa_alta_e_hifen_inseparavel_que_o_textutil_aplica(self):
        texto = 'Dá nova redação \x13 HYPERLINK "u" \x14à Lei\x15 do Meio\x1eambiente\r'
        novo_html, _, motivo = sem_instrucoes_de_campo('<p>DÁ NOVA REDAÇÃO HYPERLINK "U" À LEI do Meio‑ambiente</p>',
                                                       'DÁ NOVA REDAÇÃO HYPERLINK "U" À LEI do Meio‑ambiente\n', texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>DÁ NOVA REDAÇÃO  À LEI do Meio‑ambiente</p>")

    def test_hifen_inseparavel_nos_dois_lados_de_instrucao_curta(self):
        texto = "do Meio\x1eambiente \x13 PAGE \x141\x15 Meio\x1eambiente\r"
        novo_html, _, motivo = sem_instrucoes_de_campo("<p>do Meio‑ambiente PAGE 1 Meio‑ambiente</p>",
                                                       "do Meio‑ambiente PAGE 1 Meio‑ambiente\n", texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>do Meio‑ambiente  1 Meio‑ambiente</p>")

    # o símbolo do Word: "(" no binário, o caractere do símbolo na saída (Fundação −FEPPS−, numa lei do RS)
    def test_contexto_que_nao_bate_antes(self):
        texto = "Fundação (FEPPS( \x13 PAGE \x141\x15 Lei nº 1\r"
        novo_html, _, motivo = sem_instrucoes_de_campo("<p>Fundação −FEPPS− PAGE 1 Lei nº 1</p>",
                                                       "Fundação −FEPPS− PAGE 1 Lei nº 1\n", texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>Fundação −FEPPS−  1 Lei nº 1</p>")

    def test_contexto_que_nao_bate_depois(self):
        texto = "Lei nº 1 \x13 PAGE \x142\x15 (FEPPS(\r"
        novo_html, _, motivo = sem_instrucoes_de_campo("<p>Lei nº 1 PAGE 2 −FEPPS−</p>", "Lei nº 1 PAGE 2 −FEPPS−\n",
                                                       texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>Lei nº 1  2 −FEPPS−</p>")

    def test_contexto_que_nao_bate_dos_dois_lados(self):
        # a instrução longa basta; a curta, sem contexto, fica retida
        texto = '(FEPPS( \x13 HYPERLINK "http://al.rs.gov.br" \x14(x(\x15\r'
        novo_html, _, motivo = sem_instrucoes_de_campo('<p>−FEPPS− HYPERLINK "http://al.rs.gov.br" −x−</p>',
                                                       '−FEPPS− HYPERLINK "http://al.rs.gov.br" −x−\n', texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>−FEPPS−  −x−</p>")
        _, _, motivo = sem_instrucoes_de_campo("<p>−FEPPS− PAGE 1−x−</p>", "−FEPPS− PAGE 1−x−\n",
                                               "(FEPPS( \x13 PAGE \x141\x15(x(\r")
        self.assertIn("(PAGE)", motivo)

    def test_repeticao_exata_sai_cada_uma_no_seu_lugar(self):
        texto = "aaaaaaaaaaaaaa \x13 PAGE \x141\x15 bbbbbbbbbbbbbb\r" * 2
        novo_html, _, _ = sem_instrucoes_de_campo("<p>aaaaaaaaaaaaaa PAGE 1 bbbbbbbbbbbbbb</p>" * 2,
                                                  "aaaaaaaaaaaaaa PAGE 1 bbbbbbbbbbbbbb\n" * 2, texto)
        self.assertEqual(novo_html, "<p>aaaaaaaaaaaaaa  1 bbbbbbbbbbbbbb</p>" * 2)

    def test_mesma_instrucao_longe_do_lugar_nao_conta(self):
        # a saída sem a instrução do campo, e as mesmas letras como texto, depois da folga
        texto = "x \x13 SEQ Tabela \\* ARABIC \x141\x15 – A" + " texto" * 100 + " x SEQ Tabela \\* ARABIC 1 – A\r"
        saida = "x 1 – A" + " texto" * 100 + " x SEQ Tabela \\* ARABIC 1 – A"
        self.assertEqual(sem_instrucoes_de_campo(f"<p>{saida}</p>", saida + "\n", texto),
                         (f"<p>{saida}</p>", saida + "\n", None))

    def test_depois_da_instrucao_ausente_a_busca_segue_do_lugar_dela(self):
        # a saída sem o SEQ; o "PAGE 2 fim" de antes dele é texto, e fica
        texto = "PAGE 2 fim \x13 SEQ x \x14\x15 \x13 PAGE \x142\x15 fim\r"
        novo_html, _, motivo = sem_instrucoes_de_campo("<p>PAGE 2 fim  PAGE 2 fim</p>", "PAGE 2 fim  PAGE 2 fim\n",
                                                       texto)
        self.assertIsNone(motivo)
        self.assertEqual(novo_html, "<p>PAGE 2 fim   2 fim</p>")

    def test_campo_de_instrucao_vazia_fica_como_esta(self):
        self.assertEqual(sem_instrucoes_de_campo("<p>b c</p>", "b c\n", "\x13 \x14b\x15 c\r"),
                         ("<p>b c</p>", "b c\n", None))

    def test_instrucao_que_a_saida_nao_traz_fica_de_fora(self):
        texto = 'Lei nº \x13 HYPERLINK "u" \x146.939\x15.\r'
        self.assertEqual(sem_instrucoes_de_campo("<p>Lei nº 6.939.</p>", "Lei nº 6.939.\n", texto),
                         ("<p>Lei nº 6.939.</p>", "Lei nº 6.939.\n", None))

    def test_retem_a_instrucao_sem_lugar(self):
        texto = 'Lei nº \x13 HYPERLINK "u" \x146.939\x15.\r'
        self.assertEqual(sem_instrucoes_de_campo('<p>Lei nº HYPERLINK "v" 6.939.</p>', 'Lei nº HYPERLINK "v" 6.939.\n',
                                                 texto),
                         (None, None, "instrução de campo do Word (HYPERLINK) sem lugar na saída do textutil; conferir "
                                      "o documento"))

    def test_sem_campo_devolve_a_saida_como_veio(self):
        self.assertEqual(sem_instrucoes_de_campo("<p>Art. 1º</p>", "Art. 1º\n", "Art. 1º\r"),
                         ("<p>Art. 1º</p>", "Art. 1º\n", None))


class DocDoWordTest(unittest.TestCase):
    def converter(self, bruto, html, txt):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "a.doc")
            with open(src, "wb") as f:
                f.write(bruto)
            with mock.patch("comum.subprocess.run", side_effect=textutil(html, txt)):
                return html_do_doc_word(src)

    def test_tira_a_instrucao_e_separa_as_celulas(self):
        # Lei 11.887/2025: o HYPERLINK no inciso, antes da tabela com a linha colada
        bruto = doc_word(('I - \x13 HYPERLINK "https://siom.br/" \x14Secretaria\x15:\r8\x079\x07\x07\r', True))
        novo, motivo = self.converter(bruto, '<p>I - HYPERLINK "https://siom.br/" Secretaria:</p><p>89</p>',
                                      'I - HYPERLINK "https://siom.br/" Secretaria:\n8\x079\x07\x07\n')
        self.assertIsNone(motivo)
        self.assertEqual(html_para_md(novo), "I - Secretaria:\n\n8 | 9\n")

    def test_retem_o_doc_e_extrair_texto_levanta(self):
        bruto = doc_word(('Lei nº \x13 HYPERLINK "u" \x146.939\x15.\r', True))
        html, txt = '<p>Lei nº HYPERLINK "v" 6.939.</p>', 'Lei nº HYPERLINK "v" 6.939.\n'
        self.assertEqual(self.converter(bruto, html, txt)[0], None)
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(html, txt)):
            with self.assertRaises(DocWordRetido):
                extrair_texto(bruto, "https://exemplo.leg.br/a.doc")
            corpo, motivo = documento_para_md(bruto, "https://exemplo.leg.br/a.doc")
        self.assertIsNone(corpo)
        self.assertIn("instrução de campo do Word (HYPERLINK)", motivo)

    def test_ole_que_nao_e_do_word_passa_como_antes(self):
        self.assertEqual(self.converter(cfb({"Workbook": b"\x09\x08" * 3000}), "<p>Planilha</p>", "\x00Planilha\n"),
                         ("<p>Planilha</p>", None))


class CabecalhoNoFimTest(unittest.TestCase):
    """O cabeçalho e o rodapé do Word, que o textutil põe depois do texto, lidos da parte 2 do .doc (ccpHdd)."""
    CABECALHO = 0x54  # ccpHdd no FIB do Word 97

    def doc(self, cabecalho):
        texto = "LEI Nº 6.567, DE 5 DE JANEIRO DE 2005\rArt. 1º Texto.\r"
        return doc_word((texto, True), (cabecalho, True), ccp=len(texto), contagens={self.CABECALHO: len(cabecalho)})

    def test_tira_o_timbre_e_o_rodape_do_fim(self):
        # Lei 6.567/2005 de Alagoas: o brasão, o timbre e o número de página, no cabeçalho e no rodapé
        cabecalho = ("\x13 EMBED Word.Picture.8  \x14\x01\x15\rESTADO DE ALAGOAS\rGABINETE DO GOVERNADOR\r\r"
                     "\x13PAGE  \x15\r\r\x13PAGE  \x145\x15\r\r")
        corpo = ("Art. 2º Revogam-se as disposições em contrário.\n\n***RONALDO LESSA***\n\nGovernador\n\n"
                 "Publicada no DOE de 06 / 01 / 2005.\n\nEMBED Word.Picture.8\n\n**ESTADO DE ALAGOAS**\n\n"
                 "**GABINETE DO GOVERNADOR**\n\nPAGE\n\nPAGE 5\n")
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc(cabecalho)),
                         "Art. 2º Revogam-se as disposições em contrário.\n\n***RONALDO LESSA***\n\nGovernador\n\n"
                         "Publicada no DOE de 06 / 01 / 2005.\n")

    def test_o_fecho_igual_a_linha_do_timbre_fica(self):
        # a linha do fecho que repete uma do cabeçalho fica quando o cabeçalho já saiu: cada linha sai uma vez
        cabecalho = "GABINETE DO GOVERNADOR\rESTADO DE ALAGOAS\r"
        corpo = "Art. 1º Texto.\n\nGABINETE DO GOVERNADOR\n\nGABINETE DO GOVERNADOR\n\nESTADO DE ALAGOAS\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc(cabecalho)),
                         "Art. 1º Texto.\n\nGABINETE DO GOVERNADOR\n")
        # a nota de publicação do cabeçalho fica, como a do fim do ato
        corpo = "Art. 1º Texto.\n\n**PUBLICADA NO DOE DE 09/11/2015**\n\n**ESTADO DE ALAGOAS**\n\nEMBED MSPhotoEd.3\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("PUBLICADA NO DOE DE 09/11/2015\rESTADO DE ALAGOAS\r")),
                         "Art. 1º Texto.\n\n**PUBLICADA NO DOE DE 09/11/2015**\n")
        # sem a instrução da imagem colada nela (Emenda Constitucional 41/2016 de Alagoas)
        corpo = "Art. 1º Texto.\n\nPUBLICADA NO DOE DE 07/04/2016 EMBED Word.Picture.8\n\nESTADO DE ALAGOAS\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("PUBLICADA NO DOE DE 07/04/2016\rESTADO DE ALAGOAS\r")),
                         "Art. 1º Texto.\n\nPUBLICADA NO DOE DE 07/04/2016\n")
        corpo = "Art. 1º Texto.\n\nPUBLICADA NO DOE DE 07/04/2016 EMBED Word.Picture.8\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("PUBLICADA NO DOE DE 07/04/2016\r")),
                         "Art. 1º Texto.\n\nPUBLICADA NO DOE DE 07/04/2016\n")
        # a nota que não é do cabeçalho fica como está
        corpo = "Art. 1º Texto.\n\nPublicada no DOE de 1º/1/2000 EMBED Word.Picture.8\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("ESTADO DE ALAGOAS\r")), corpo)
        # e o timbre acima dela sai também (Resolução 984/2026 de Alagoas)
        corpo = ("Art. 1º Texto.\n\n**Presidente**\n\nE **ESTADO DE ALAGOAS**\n\n**PODER LEGISLATIVO**\n\n"
                 "***Publicada no Diário Oficial Eletrônico da Assembleia Legislativa***\n\nEMBED MSPhotoEd.3\n")
        cabecalho = "E ESTADO DE ALAGOAS\rPODER LEGISLATIVO\rPublicada no Diário Oficial Eletrônico da Assembleia Legislativa\r"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc(cabecalho)),
                         "Art. 1º Texto.\n\n**Presidente**\n\n"
                         "***Publicada no Diário Oficial Eletrônico da Assembleia Legislativa***\n")
        # o fim que não é do cabeçalho fica, ainda que tenha letras dele ("Governador" em "GABINETE DO GOVERNADOR")
        corpo = "Art. 1º Texto.\n\nFULANO DE TAL\n\nGovernador\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("GABINETE DO GOVERNADOR\r")), corpo)

    def test_a_instrucao_da_imagem_do_timbre_sai_com_ele(self):
        # Lei 7.841/2016 de Alagoas: o brasão é objeto desenhado no cabeçalho, e a instrução não está no texto dele
        corpo = ("Art. 1º Texto.\n\nPAGE \\\\\\* MERGEFORMAT 23\n\n**ESTADO DE ALAGOAS**\n\nEMBED MSPhotoEd.3\n\n"
                 "EMBED MSPhotoEd.3\n")
        cabecalho = "\x13PAGE \\* MERGEFORMAT \x1423\x15\r\x08ESTADO DE ALAGOAS\r"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc(cabecalho)), "Art. 1º Texto.\n")
        # a instrução sozinha, sem o cabeçalho, fica
        corpo = "Art. 1º Texto.\n\nEMBED Excel.Sheet.8\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("ESTADO DE ALAGOAS\r")), corpo)

    def test_a_nota_do_asterisco_fica(self):
        # Lei 6.856/1995 de Belo Horizonte: o rodapé diz quais dispositivos a Câmara promulgou, que o texto marca com *
        nota = "\\* Dispositivos promulgados pela Câmara Municipal, em 2 de junho de 1995."
        corpo = "Art. 1º Texto.\n\nPrefeito de Belo Horizonte\n\n" + nota + "\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc(nota.replace("\\", "") + "\r")), corpo)

    def test_sem_cabecalho_ou_sem_o_word_como_antes(self):
        corpo = "Art. 1º Texto.\n\nESTADO DE ALAGOAS\n\nPAGE 5\n"
        self.assertEqual(sem_campo_pagina_word(corpo, self.doc("")), "Art. 1º Texto.\n\nESTADO DE ALAGOAS\n")
        self.assertEqual(sem_campo_pagina_word(corpo, b"PK\x03\x04"), "Art. 1º Texto.\n\nESTADO DE ALAGOAS\n")
        self.assertEqual(sem_campo_pagina_word(corpo), "Art. 1º Texto.\n\nESTADO DE ALAGOAS\n")
        # não esvazia o texto que fosse só o cabeçalho
        self.assertEqual(sem_campo_pagina_word("ESTADO DE ALAGOAS\n", self.doc("ESTADO DE ALAGOAS\r")),
                         "ESTADO DE ALAGOAS\n")


if __name__ == "__main__":
    unittest.main()
