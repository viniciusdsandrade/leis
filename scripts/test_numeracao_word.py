"""A numeração automática do Word (numeracao_word) e a entrada dela no HTML do textutil (comum.com_numeracao)."""
import io
import struct
import sys
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (DocWordRetido, _abrir_doc_word, com_numeracao, extrair_texto, html_para_md,  # noqa: E402
                   texto_do_rtf, texto_do_word)
from numeracao_word import (ALGARISMO, COM_ZERO, LETRA_MINUSCULA, ROMANO, SEM_NUMERO, SIMBOLO, Contagem,  # noqa: E402
                            Nivel, NumeracaoIlegivel, Paragrafo, escrever_numero, paragrafos_do_doc,
                            paragrafos_do_docx, paragrafos_do_rtf)
from test_comum_campos_word import doc_word, textutil  # noqa: E402
from test_comum_retencao_word import rtf  # noqa: E402

VAZIO = Nivel(0, SEM_NUMERO, "", False, 0)


def niveis(*dados):
    """Os nove níveis de uma lista, dos primeiros (início, formato, texto)."""
    lista = [Nivel(inicio, formato, texto, False, k) for k, (inicio, formato, texto) in enumerate(dados)]
    return lista + [VAZIO] * (9 - len(lista))


class NumeroTest(unittest.TestCase):
    def test_formatos(self):
        self.assertEqual([escrever_numero(n, LETRA_MINUSCULA) for n in (1, 26, 27, 54)], ["a", "z", "aa", "bbb"])
        self.assertEqual([escrever_numero(n, ROMANO) for n in (1, 4, 9, 14, 40, 1994)],
                         ["I", "IV", "IX", "XIV", "XL", "MCMXCIV"])
        self.assertEqual((escrever_numero(7, COM_ZERO), escrever_numero(7, ALGARISMO)), ("07", "7"))
        self.assertEqual((escrever_numero(7, SEM_NUMERO), escrever_numero(7, SIMBOLO)), ("", ""))
        for n, formato in ((1, 6), (0, ROMANO), (0, LETRA_MINUSCULA), (1, "ordinalText")):  # o que o Word escreveria
            with self.subTest(n=n, formato=formato), self.assertRaises(NumeracaoIlegivel):
                escrever_numero(n, formato)

    def test_o_nivel_de_cima_recomeca_o_de_baixo(self):
        lista = niveis((1, ROMANO, "\x00 -"), (1, LETRA_MINUSCULA, "\x01)"), (1, ALGARISMO, "\x00.\x01.\x02"))
        conta = Contagem()
        self.assertEqual([conta.numero("L", 1, k, lista, {}) for k in (0, 1, 1, 2, 0, 1, 2)],
                         ["I -", "a)", "b)", "I.b.1", "II -", "a)", "II.a.1"])
        # o nível que não recomeça, e o que só recomeça depois do primeiro
        lista[1], lista[2], conta = lista[1]._replace(reinicio=0), lista[2]._replace(reinicio=1), Contagem()
        self.assertEqual([conta.numero("L", 1, k, lista, {}) for k in (0, 1, 2, 1, 2, 0, 1, 2)],
                         ["I -", "a)", "I.a.1", "b)", "I.b.2", "II -", "c)", "II.c.1"])

    def test_nivel_de_cima_sem_uso_vale_o_inicio(self):
        # Lei 319/1970 do Acre: a despesa só usa o quarto nível da lista
        codigo = niveis((3, ALGARISMO, ""), (1, ALGARISMO, ""), (4, ALGARISMO, ""),
                        (0, ALGARISMO, "\x00.\x01.\x02.\x03"))
        conta = Contagem()
        self.assertEqual([conta.numero("L", 1, 3, codigo, {}) for _ in range(2)], ["3.1.4.0", "3.1.4.1"])

    def test_duas_referencias_a_mesma_lista(self):
        alineas, conta = niveis((1, LETRA_MINUSCULA, "\x00)")), Contagem()
        # a troca só do formato continua a conta (Lei 6.169/2000 de Alagoas: "a)", "b)", "c)", com um LFO em cada)
        self.assertEqual([conta.numero("L", lfo, 0, alineas, {}) for lfo in (14, 15, 16)], ["a)", "b)", "c)"])
        # a do número inicial recomeça, só no primeiro parágrafo dela
        self.assertEqual([conta.numero("L", lfo, 0, alineas, {0: 1} if lfo == 17 else {}) for lfo in (17, 17, 14)],
                         ["a)", "b)", "c)"])

    def test_simbolo(self):
        for texto, marcador in (("\uf0b7", "•"), ("\uf0d8", "•"), ("o", "•"), ("-", "-"), ("\uf02d", "-"), ("–", "–"),
                                ("", "")):
            with self.subTest(texto=texto):
                self.assertEqual(Contagem().numero("L", 1, 0, niveis((1, SIMBOLO, texto)), {}), marcador)

    def test_algarismos_nos_niveis_de_cima(self):
        lista = niveis((4, ROMANO, "\x00"), (2, ROMANO, "\x00.\x01"))
        lista[1] = lista[1]._replace(legal=True)
        self.assertEqual(Contagem().numero("L", 1, 1, lista, {}), "4.II")


# ---- .doc: as estruturas do MS-DOC, montadas à mão
def lvl(inicio, formato, texto, sem_reinicio=None):
    """LVL: o LVLF, sem propriedades de letra nem de parágrafo, e o texto do nível."""
    marcas, limite = (8, sem_reinicio) if sem_reinicio is not None else (0, 0)
    return (struct.pack("<iBB", inicio, formato, marcas) + b"\0" * 18 + bytes([0, 0, limite, 0])
            + struct.pack("<H", len(texto)) + texto.encode("utf-16-le"))


def sprm(codigo, operando):
    return struct.pack("<H", codigo) + operando


def na_lista(lfo, nivel=None):
    return sprm(0x460B, struct.pack("<H", lfo)) + (sprm(0x260A, bytes([nivel])) if nivel is not None else b"")


EM_TABELA, FIM_DE_LINHA = sprm(0x2416, b"\x01"), sprm(0x2416, b"\x01") + sprm(0x2417, b"\x01")


def estilo(nome, base, grpprl, numero=0):
    """STD de um estilo de parágrafo (tipo 1), com a base de dez bytes do Word 97."""
    upx = struct.pack("<H", numero) + grpprl
    std = (struct.pack("<5H", 0, 1 | base << 4, 1, 0, 0) + struct.pack("<H", len(nome)) + nome.encode("utf-16-le")
           + b"\0\0" + struct.pack("<H", len(upx)) + upx)
    return struct.pack("<H", len(std)) + std + b"\0" * (len(std) % 2)


def doc_com_listas(paragrafos, listas=None, lfos=(), estilos=(), secoes=None, ocultos=()):
    """.doc com os `paragrafos` (texto com a marca que o fecha, estilo, grpprl), as `listas` {lsid: [LVL]} e os `lfos`
    [(lsid, [(nível, número inicial ou None, LVL ou None)])]. `ocultos`, [(início, fim)], são as letras que o Word esconde."""
    listas = listas or {}
    texto = "".join(p[0] for p in paragrafos)
    posicoes, dados, onde, fim = [0x400], b"", [], 510
    for conteudo, numero, grpprl in paragrafos:
        posicoes.append(posicoes[-1] + len(conteudo.encode("cp1252")))
        papx = struct.pack("<H", numero) + grpprl
        # o tamanho em palavras: no byte do começo, com ele, ou no seguinte, quando o do começo é zero
        papx = bytes([(len(papx) + 1) // 2]) + papx if len(papx) % 2 else bytes([0, len(papx) // 2]) + papx
        fim -= len(papx) + len(papx) % 2
        onde.append(fim // 2)
        dados = papx.ljust(len(papx) + len(papx) % 2, b"\0") + dados
    fkp = struct.pack(f"<{len(posicoes)}I", *posicoes) + b"".join(bytes([i]) + b"\0" * 12 for i in onde)
    fkp = fkp.ljust(fim, b"\0") + dados + b"\0" + bytes([len(paragrafos)])
    assert len(fkp) == 512, len(fkp)
    plf_lst = struct.pack("<H", len(listas)) + b"".join(
        struct.pack("<ii", lsid, 0) + b"\0" * 18 + bytes([len(nv) == 1, 0]) for lsid, nv in listas.items())
    plf_lfo = struct.pack("<I", len(lfos)) + b"".join(
        struct.pack("<i", lsid) + b"\0" * 8 + bytes([len(trocas), 0, 0, 0]) for lsid, trocas in lfos)
    for _, trocas in lfos:
        plf_lfo += b"\xff" * 4
        for nivel, inicio, novo in trocas:
            marcas = nivel | (inicio is not None) << 4 | (novo is not None) << 5
            plf_lfo += struct.pack("<iI", inicio or 0, marcas) + (novo or b"")
    stsh = struct.pack("<3H", 18, len(estilos), 10) + b"\0" * 14 + b"".join(estilos)
    # o LVL de cada lista vem depois do PlfLst, sem contar no tamanho dele: aqui, no par seguinte, que não se usa
    tabela = {73: plf_lst, 72: b"".join(b"".join(nv) for nv in listas.values()), 74: plf_lfo, 1: stsh,
              13: struct.pack("<3I", posicoes[0], posicoes[-1], 8)}
    if secoes:
        tabela[6] = struct.pack(f"<{len(secoes)}I", *secoes) + b"\0" * 12 * (len(secoes) - 1)
    if ocultos:  # a página das propriedades de letra, com os trechos ocultos e os outros
        cortes = sorted({0, len(texto), *(i for faixa in ocultos for i in faixa)})
        chpx = b"\x03" + sprm(0x083C, b"\x01")
        pagina = struct.pack(f"<{len(cortes)}I", *(0x400 + i for i in cortes)) + bytes(
            255 - 2 if any(de <= i < ate for de, ate in ocultos) else 0 for i in cortes[:-1])
        fkp += pagina.ljust(506, b"\0") + chpx + b"\0" + bytes([len(cortes) - 1])
        tabela[12] = struct.pack("<3I", posicoes[0], posicoes[-1], 9)
    if not lfos:
        del tabela[74]
    return doc_word((texto, True), na_tabela=tabela, paginas=fkp)


def numeros(bruto):
    return [(p.texto, p.numero) for p in paragrafos_do_doc(_abrir_doc_word(bruto)[0], texto_do_word(bruto)[0])]


ALINEAS = [lvl(1, LETRA_MINUSCULA, "\x00)")]


class NumeracaoDoDocTest(unittest.TestCase):
    def test_numero_do_paragrafo(self):
        bruto = doc_com_listas([("Art. 1º São membros:\r", 0, b""), ("um do Estado;\r", 0, na_lista(1, 0)),
                                ("um do Município.\r", 0, na_lista(1, 0)), ("Art. 2º Vigora hoje.\r", 0, b"")],
                               {77: ALINEAS}, [(77, [])])
        self.assertEqual(numeros(bruto), [("Art. 1º São membros:", ""), ("um do Estado;", "a)"),
                                          ("um do Município.", "b)"), ("Art. 2º Vigora hoje.", "")])

    def test_documento_sem_lista(self):
        self.assertEqual(numeros(doc_word(("Art. 1º Texto.\r", True))), [])

    def test_lista_do_estilo_e_do_estilo_de_base(self):
        estilos = [estilo("Normal", 0xFFF, b""), estilo("Item", 0, na_lista(1)),
                   estilo("Subitem", 1, sprm(0x260A, b"\1"))]
        lista = [lvl(1, ALGARISMO, "\x00."), lvl(1, ALGARISMO, "\x00.\x01.")] + [lvl(0, SEM_NUMERO, "")] * 7
        bruto = doc_com_listas([("A\r", 1, b""), ("B\r", 2, b""), ("C\r", 2, b""), ("D\r", 1, na_lista(0xF801)),
                                ("E\r", 1, na_lista(0)), ("F\r", 1, b""), ("G\r", 0, na_lista(0x10000 - 1, 1))],
                               {5: lista}, [(5, [])], estilos)
        # 0xF801 e 0 tiram o parágrafo da lista do estilo; o LFO negativo é o mesmo LFO, com o recuo do parágrafo
        self.assertEqual([n for _, n in numeros(bruto)], ["1.", "1.1.", "1.2.", "", "", "2.", "2.1."])

    def test_lfo_troca_o_formato_e_o_inicio(self):
        trocado = lvl(5, LETRA_MINUSCULA, "(\x00)")
        lfos = [(5, []), (5, [(0, None, trocado)]), (5, [(0, 9, None)]), (5, [(0, 9, trocado)])]
        bruto = doc_com_listas([(f"{letra}\r", 0, na_lista(lfo)) for letra, lfo in zip("ABCDE", (1, 2, 3, 3, 4))],
                               {5: ALINEAS}, lfos)
        # com as duas trocas, o número inicial é o do nível trocado
        self.assertEqual([n for _, n in numeros(bruto)], ["a)", "(b)", "i)", "j)", "(e)"])

    def test_tabela_quebra_de_pagina_e_secao(self):
        item = [lvl(1, ALGARISMO, "\x00.")]
        bruto = doc_com_listas([("\x07", 0, EM_TABELA + na_lista(1)), ("REFLETORES\x07", 0, EM_TABELA),
                                ("\x07", 0, FIM_DE_LINHA), ("um\x0cdois\r", 0, na_lista(1)),
                                ("três\x0c", 0, na_lista(1)), ("quatro\r", 0, na_lista(1))],
                               {5: item}, [(5, [])], secoes=[0, 26, 33])
        doc, texto = _abrir_doc_word(bruto)[0], texto_do_word(bruto)[0]
        # a marca de fim de linha da tabela não é parágrafo; o 0x0C só fecha o parágrafo no fim da seção
        self.assertEqual(paragrafos_do_doc(doc, texto), [
            Paragrafo("", "1.", True, 0), Paragrafo("REFLETORES", "", True, 1), Paragrafo("um\x0cdois", "2.", False, 3),
            Paragrafo("três", "3.", False, 4), Paragrafo("quatro", "4.", False, 5)])

    def test_propriedade_de_tamanho_variavel_antes_da_lista(self):
        tabulacoes = sprm(0xC60D, bytes([5, 0, 1]) + struct.pack("<h", 720) + b"\0")
        bordas = sprm(0xD608, struct.pack("<H", 4) + b"\0\0\0")
        bruto = doc_com_listas([("A\r", 0, tabulacoes + bordas + na_lista(1, 0))], {5: ALINEAS}, [(5, [])])
        self.assertEqual(numeros(bruto), [("A", "a)")])

    def test_propriedades_de_um_byte(self):
        # Lei 1.104/1993 do Acre: o tamanho não alcança o estilo, que está lá
        bruto = doc_com_listas([("A\r", 0, b""), ("B\r", 0, na_lista(1))], {5: ALINEAS}, [(5, [])])
        fkp = bruto.index(struct.pack("<3I", 0x400, 0x402, 0x404))
        i = fkp + 2 * bruto[fkp + 12]
        self.assertEqual(bruto[i:i + 4], b"\0\1\0\0")
        self.assertEqual(numeros(bruto[:i] + b"\1\0\0\0" + bruto[i + 4:]), [("A", ""), ("B", "a)")])

    def test_lista_quebrada_retem(self):
        bruto = doc_com_listas([("A\r", 0, na_lista(1))], {5: ALINEAS}, [(5, [])])
        doc, texto = _abrir_doc_word(bruto)[0], texto_do_word(bruto)[0]
        with self.assertRaises(NumeracaoIlegivel):
            paragrafos_do_doc(doc._replace(wd=doc.wd[:4096]), texto)


# ---- .docx
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def p(texto, numero="", estilo=""):
    num = f'<w:numPr><w:ilvl w:val="{numero[0]}"/><w:numId w:val="{numero[1]}"/></w:numPr>' if numero else ""
    estilo = f'<w:pStyle w:val="{estilo}"/>' if estilo else ""
    corpo = texto if texto.startswith("<") else f"<w:r><w:t>{texto}</w:t></w:r>"
    return f"<w:p><w:pPr>{estilo}{num}</w:pPr>{corpo}</w:p>"


def nivel_docx(k, formato, texto, inicio=1, extra=""):
    return (f'<w:lvl w:ilvl="{k}"><w:start w:val="{inicio}"/><w:numFmt w:val="{formato}"/>{extra}'
            f'<w:lvlText w:val="{texto}"/></w:lvl>')


def docx(corpo, numeracao=None, estilos=""):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", f"<w:document {W}><w:body>{corpo}</w:body></w:document>")
        z.writestr("word/styles.xml", f"<w:styles {W}>{estilos}</w:styles>")
        if numeracao:
            z.writestr("word/numbering.xml", f"<w:numbering {W}>{numeracao}</w:numbering>")
    return buf.getvalue()


INCISOS = ('<w:abstractNum w:abstractNumId="3">' + nivel_docx(0, "upperRoman", "%1 -")
           + nivel_docx(1, "lowerLetter", "%2)") + nivel_docx(2, "bullet", "\uf0b7") + "</w:abstractNum>"
           '<w:num w:numId="1"><w:abstractNumId w:val="3"/></w:num>')


class NumeracaoDoDocxTest(unittest.TestCase):
    def numeros(self, *args):
        return [(q.texto, q.numero) for q in paragrafos_do_docx(docx(*args))]

    def test_niveis_e_simbolo(self):
        corpo = p("Seguintes:") + "".join(p(*par) for par in zip("ABCDEF", ("01", "11", "11", "21", "01", "11")))
        self.assertEqual(self.numeros(corpo, INCISOS), [
            ("Seguintes:", ""), ("A", "I -"), ("B", "a)"), ("C", "b)"), ("D", "•"), ("E", "II -"), ("F", "a)")])
        self.assertEqual(self.numeros(corpo), [])  # sem numbering.xml, sem lista
        self.assertEqual(paragrafos_do_docx(b"PK\x03\x04 quebrado"), [])

    def test_troca_do_inicio_e_do_nivel(self):
        numeracao = INCISOS + (
            '<w:num w:numId="2"><w:abstractNumId w:val="3"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/>'
            '</w:lvlOverride></w:num><w:num w:numId="4"><w:abstractNumId w:val="3"/><w:lvlOverride w:ilvl="0">'
            + nivel_docx(0, "decimal", "%1.") + "</w:lvlOverride></w:num>")
        corpo = p("A", "01") + p("B", "01") + p("C", "02") + p("D", "02") + p("E", "04")
        self.assertEqual([n for _, n in self.numeros(corpo, numeracao)], ["I -", "II -", "I -", "II -", "3."])

    def test_lista_do_estilo(self):
        na_lista_1 = '<w:pPr><w:numPr><w:numId w:val="1"/></w:numPr></w:pPr>'
        estilos = ('<w:style w:type="paragraph" w:default="1" w:styleId="Normal"/>'
                   f'<w:style w:type="paragraph" w:styleId="Inciso">{na_lista_1}</w:style>'
                   '<w:style w:type="paragraph" w:styleId="Outro"><w:basedOn w:val="Inciso"/></w:style>'
                   f'<w:style w:type="paragraph" w:styleId="Alinea">{na_lista_1}</w:style>')
        letra = '<w:numFmt w:val="lowerLetter"/>'
        numeracao = INCISOS.replace(letra, letra + '<w:pStyle w:val="Alinea"/>')
        corpo = (p("A", estilo="Inciso") + p("B", estilo="Outro") + p("C", "00", "Inciso") + p("D", estilo="Alinea")
                 + p("E"))
        # o estilo de título não diz o nível: é o que traz o nome dele; o num 0 tira da lista
        self.assertEqual([n for _, n in self.numeros(corpo, numeracao, estilos)], ["I -", "II -", "", "a)", ""])

    def test_lista_pelo_nome_de_um_estilo_de_lista(self):
        estilos = ('<w:style w:type="numbering" w:styleId="Alineas"><w:pPr><w:numPr><w:numId w:val="1"/></w:numPr>'
                   '</w:pPr></w:style>')
        numeracao = INCISOS + ('<w:abstractNum w:abstractNumId="8"><w:numStyleLink w:val="Alineas"/></w:abstractNum>'
                               '<w:num w:numId="5"><w:abstractNumId w:val="8"/></w:num>')
        self.assertEqual(self.numeros(p("A", "05"), numeracao, estilos), [("A", "I -")])

    def test_texto_do_paragrafo(self):
        corpo = p('<w:r><w:t>Fa</w:t></w:r><w:del><w:r><w:delText>não </w:delText></w:r></w:del><w:r><w:t>ço</w:t>'
                  '<w:tab/><w:instrText>PAGE</w:instrText><w:t>saber</w:t></w:r>', "01")
        tabela = "<w:tbl><w:tr><w:tc>" + p("<w:r/>", "01") + "</w:tc></w:tr></w:tbl>"
        self.assertEqual(paragrafos_do_docx(docx(corpo + tabela, INCISOS)),
                         [Paragrafo("Faço saber", "I -"), Paragrafo("", "II -", True)])

    def test_formato_nao_previsto_retem(self):
        bruto = docx(p("A", "01"), INCISOS.replace("upperRoman", "ordinalText"))
        with self.assertRaises(NumeracaoIlegivel):
            paragrafos_do_docx(bruto)
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil("<body><p>A</p></body>", "")), \
                self.assertRaises(DocWordRetido):
            extrair_texto(bruto, "x.docx")


class NumeracaoDoRtfTest(unittest.TestCase):
    def test_numero_por_extenso(self):
        # Lei Complementar 55/1997 do Acre: o RTF traz o número para o leitor que não conta a lista
        bruto = rtf(r"III - nas opera\'e7\'f5es internas:",
                    r"{\pntext\pard\plain\b 1)\tab}{\*\pn \pnlvlbody{\pntxta )}}armas;",
                    r"{\listtext\pard\plain 2)\tab}perfumes;", r"{\listtext\pard\plain\f3 \'b7\tab}j\'f3ias.",
                    r"{\listtext\pard\plain\f2 o\tab}cigarros.")
        paragrafos = paragrafos_do_rtf(texto_do_rtf(bruto))
        self.assertEqual([(q.texto.strip(), q.numero) for q in paragrafos if q.texto.strip()], [
            ("III - nas operações internas:", ""), ("armas;", "1)"), ("perfumes;", "2)"), ("jóias.", "•"),
            ("cigarros.", "•")])
        html = ("<body><p>III - nas operações internas:</p><ol><li>armas;</li><li>perfumes;</li></ol>"
                "<ul><li>jóias.</li><li>cigarros.</li></ul></body>")
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(html, "")):
            saida, _ = extrair_texto(bruto, "x.rtf")
        self.assertEqual(html_para_md(saida), "III - nas operações internas:\n\n1) armas;\n\n2) perfumes;\n\n"
                                              "• jóias.\n\n• cigarros.\n")


class NumeroNoHtmlTest(unittest.TestCase):
    def por(self, html, *paragrafos):
        saida, motivo = com_numeracao(f"<head><title>a) b)</title></head><body>{html}</body>",
                                      [q if isinstance(q, Paragrafo) else Paragrafo(*q) for q in paragrafos])
        return saida and saida.split("<body>")[1].removesuffix("</body>"), motivo

    def test_antes_da_formatacao_do_texto(self):
        html = ('<p class="p1">São:</p>\n<p class="p2">{}<b></b><span class="s1"> </span><b>um</b> do Estado;</p>\n'
                '<p>{}outro.</p>')
        self.assertEqual(self.por(html.format("", ""), ("São:", ""), ("um do Estado;", "a)"), ("outro.", "b)")),
                         (html.format("a) ", "b) "), None))

    def test_sem_numero_o_html_volta_como_veio(self):
        self.assertEqual(com_numeracao("<p>qualquer coisa", [Paragrafo("outra", "")]), ("<p>qualquer coisa", None))

    def test_paragrafos_iguais_em_seguida(self):
        # Lei 184/1968 do Acre: "a) Raça - GIR" e "b) Raça - GIR"
        html = "<p>Animais:</p>" + "<p>Raça - GIR</p>" * 4
        self.assertEqual(self.por(html, ("Animais:", ""), *[("Raça - GIR", n) for n in ("a)", "b)", "", "c)")])[0],
                         "<p>Animais:</p><p>a) Raça - GIR</p><p>b) Raça - GIR</p><p>Raça - GIR</p><p>c) Raça - GIR</p>")

    def test_simbolo_diferente_e_trecho_a_mais(self):
        # o símbolo sai como o caractere dele, e o HTML traz letras que o texto do Word não tem
        html = "<p>CABEÇALHO DO DOCUMENTO</p><p>São exigidos:</p><p>área ≥ 10 m²</p><p>recuo ≤ 3 m</p>"
        paragrafos = ("São exigidos:", ""), ("área \uf0b3 10 m²", "1."), ("recuo \uf0a3 3 m", "2.")
        self.assertEqual(self.por(html, *paragrafos)[0],
                         "<p>CABEÇALHO DO DOCUMENTO</p><p>São exigidos:</p><p>1. área ≥ 10 m²</p><p>2. recuo ≤ 3 m</p>")

    def test_celula_vazia(self):
        # Lei 1.715/2006 do Acre: a coluna "ITEM" só tem o número automático
        linha = '<tr><td><p class="p1">{}<br></p></td><td><p>{}</p></td><td><p class="p1"><br></p></td></tr>'
        html = "<table><tr><td><p>ITEM</p></td></tr>{}{}</table>"
        paragrafos = [("ITEM", ""), Paragrafo("", "1.", True), ("REFLETOR", ""), ("", ""), Paragrafo("", "2.", True),
                      ("CADEIRA", ""), ("", "")]
        self.assertEqual(self.por(html.format(linha.format("", "REFLETOR"), linha.format("", "CADEIRA")), *paragrafos),
                         (html.format(linha.format("1.", "REFLETOR"), linha.format("2.", "CADEIRA")), None))

    def test_linha_de_tabela_colada(self):
        # Decreto 11.601/2004 de Belo Horizonte: a linha irregular vira um parágrafo, sem a célula vazia do número
        html = "<p>TÍTULO I</p><p>Não manter o DML | Art. 9º | 50,00</p>"
        paragrafos = [("TÍTULO I", ""), Paragrafo("", "1.", True), Paragrafo("", "", True),
                      Paragrafo("Não manter o DML", "", True), Paragrafo("Art. 9º", "a)", True),
                      Paragrafo("50,00", "", True)]
        self.assertEqual(self.por(html, *paragrafos)[0],
                         "<p>TÍTULO I</p><p>1. | Não manter o DML | a) Art. 9º | 50,00</p>")
        # fora de tabela, o número sem parágrafo correspondente retém
        paragrafos[1] = Paragrafo("", "1.")
        saida, motivo = self.por(html, *paragrafos)
        self.assertIsNone(saida)
        self.assertIn("número automático do Word (1.) sem lugar", motivo)

    def test_paragrafo_que_o_html_nao_traz_retem(self):
        # o número não vai para o parágrafo seguinte, que tem as mesmas letras antes dele
        saida, motivo = self.por("<p>Art. 1º São membros do conselho:</p><p>Art. 2º Vigora hoje.</p>",
                                 ("Art. 1º São membros do conselho:", ""), ("um representante do Estado;", "a)"),
                                 ("Art. 2º Vigora hoje.", ""))
        self.assertIsNone(saida)
        self.assertIn("número automático do Word (a)) sem lugar", motivo)

    def test_titulo_numerado_sem_texto_fora_de_tabela(self):
        # Lei 11.130/2018 de Belo Horizonte: o documento tem mais parágrafos vazios que o HTML
        self.assertEqual(self.por("<p>Pensão por Morte</p>\n<p>Plano de custeio</p>", ("Pensão por Morte", ""),
                                  ("", ""), ("", "3."), ("Plano de custeio", "3.1."))[0],
                         "<p>Pensão por Morte</p>\n<p>3.</p>\n<p>3.1. Plano de custeio</p>")

    def test_caractere_de_html_no_numero(self):
        self.assertEqual(self.por("<p>texto</p>", ("texto", "<1>"))[0], "<p>&lt;1&gt; texto</p>")


class ConversaoDoDocTest(unittest.TestCase):
    def test_numero_no_texto_convertido(self):
        # a instrução de campo não conta como letra, e o número do parágrafo do campo também entra
        bruto = doc_com_listas([("São membros:\r", 0, b""),
                                ('\x13 HYPERLINK "http://x" \x14um do Estado;\x15\r', 0, na_lista(1)),
                                ("um do Município.\r", 0, na_lista(1))], {77: ALINEAS}, [(77, [])])
        html = ('<body><p>São membros:</p><p><span>HYPERLINK "http://x" um do Estado;</span></p>'
                '<p>um do Município.</p></body>')
        txt = 'São membros:\nHYPERLINK "http://x" um do Estado;\num do Município.\n'
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(html, txt)):
            saida, _ = extrair_texto(bruto, "x.doc")
        self.assertEqual(html_para_md(saida), "São membros:\n\na) um do Estado;\n\nb) um do Município.\n")


if __name__ == "__main__":
    unittest.main()
