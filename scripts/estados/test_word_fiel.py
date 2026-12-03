"""Leitura de DOC, DOCX e ODT sem programa externo, com arquivos montados aqui mesmo."""
import io
import os
import struct
import sys
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import word_fiel as w  # noqa: E402

FIM, LIVRE, FAT = 0xFFFFFFFE, 0xFFFFFFFF, 0xFFFFFFFD


def composto(grande, pequeno, nome_pequeno):
    """Arquivo composto com o fluxo WordDocument (em setores) e outro no mini fluxo."""
    assert len(grande) >= 4096 and len(pequeno) < 4096
    setores, fat = [], []

    def por(dados):
        inicio = len(setores)
        partes = [dados[i : i + 512].ljust(512, b"\0") for i in range(0, len(dados), 512)]
        setores.extend(partes)
        fat.extend([inicio + k + 1 for k in range(len(partes) - 1)] + [FIM])
        return inicio

    inicio_grande = por(grande)
    minis = [pequeno[i : i + 64].ljust(64, b"\0") for i in range(0, len(pequeno), 64)]
    inicio_container = por(b"".join(minis))
    inicio_minifat = por(struct.pack(f"<{len(minis)}I", *[k + 1 for k in range(len(minis) - 1)], FIM).ljust(512, b"\xff"))

    def entrada(nome, tipo, esquerda, direita, filho, inicio, tamanho):
        n = nome.encode("utf-16-le") + b"\0\0"
        return (n.ljust(64, b"\0") + struct.pack("<HBB", len(n), tipo, 1) + struct.pack("<III", esquerda, direita, filho) + b"\0" * 36
                + struct.pack("<IQ", inicio, tamanho))

    inicio_dir = por(entrada("Root Entry", 5, LIVRE, LIVRE, 1, inicio_container, len(minis) * 64)
                     + entrada("WordDocument", 2, LIVRE, 2, LIVRE, inicio_grande, len(grande))
                     + entrada(nome_pequeno, 2, LIVRE, LIVRE, LIVRE, 0, len(pequeno)))
    inicio_fat = len(setores)
    fat.append(FAT)
    setores.append(struct.pack(f"<{len(fat)}I", *fat).ljust(512, b"\xff"))
    cab = w.OLE + b"\0" * 16 + struct.pack("<HHHHH6xIIIIIIIIII", 0x3E, 3, 0xFFFE, 9, 6, 0, 1, inicio_dir, 0, 4096, inicio_minifat, 1, FIM, 0, inicio_fat)
    return cab.ljust(512, b"\xff") + b"".join(setores)


def sprm(codigo, operando):
    return struct.pack("<H", codigo) + operando


NA_TABELA = sprm(0x2416, b"\x01")


def fim_de_linha(limites, juncoes):
    celulas = b"".join(struct.pack("<H", j) + b"\0" * 18 for j in juncoes)
    dados = bytes([len(limites) - 1]) + struct.pack(f"<{len(limites)}h", *limites) + celulas
    return NA_TABELA + sprm(0x2417, b"\x01") + sprm(0xD608, struct.pack("<H", len(dados) + 1) + dados)


def documento(paragrafos, caracteres=(), contagens=(), marcas=0x0200, nfib=0xC1):
    """DOC com os parágrafos [(texto com o caractere final, propriedades)] e as corridas [(trecho, propriedades)]."""
    texto = "".join(t for t, _ in paragrafos).encode("cp1252")
    base = 0x400
    p0 = 4096

    def pagina(corridas, papx):
        rgfc = [corridas[0][0]] + [b for _, b, _ in corridas]
        pg, topo = bytearray(512), 510
        passo = 13 if papx else 1
        struct.pack_into(f"<{len(rgfc)}I", pg, 0, *rgfc)
        for j, (_, _, prop) in enumerate(corridas):
            if papx:
                dado = b"\0\0" + prop
                dado = (b"" if len(dado) % 2 else b"\0") + (bytes([(len(dado) + 1) // 2]) if len(dado) % 2 else bytes([len(dado) // 2])) + dado
            else:
                dado = bytes([len(prop)]) + prop
            topo -= len(dado) + (len(dado) & 1)
            pg[topo : topo + len(dado)] = dado
            pg[4 * len(rgfc) + passo * j] = topo // 2 if papx or prop else 0
        pg[511] = len(corridas)
        return bytes(pg)

    corridas_p, pos = [], base
    for t, prop in paragrafos:
        corridas_p.append((pos, pos + len(t), prop))
        pos += len(t)
    paginas = [pagina([c], True) for c in corridas_p]
    tudo, corridas_c, pos = texto.decode("cp1252"), [], 0
    for trecho, prop in caracteres:
        i = tudo.index(trecho)
        if i > pos:
            corridas_c.append((base + pos, base + i, b""))
        corridas_c.append((base + i, base + i + len(trecho), prop))
        pos = i + len(trecho)
    corridas_c.append((base + pos, base + len(tudo), b""))
    pagina_c = pagina(corridas_c, False)
    doc = bytearray(base)
    struct.pack_into("<HH", doc, 0, 0xA5EC, nfib)
    struct.pack_into("<H", doc, 0x0A, marcas)
    struct.pack_into("<I", doc, 0x4C, len(texto))
    for k, v in contagens:
        struct.pack_into("<I", doc, k, v)
    doc += texto
    doc = bytes(doc).ljust(p0, b"\0") + b"".join(paginas) + pagina_c
    clx = b"\x02" + struct.pack("<I", 16) + struct.pack("<II", 0, len(texto)) + struct.pack("<HIH", 0, 0x40000000 | base * 2, 0)
    bte_p = struct.pack(f"<{len(paginas) + 1}I", *[c[0] for c in corridas_p], corridas_p[-1][1]) + struct.pack(
        f"<{len(paginas)}I", *[p0 // 512 + k for k in range(len(paginas))])
    bte_c = struct.pack("<III", base, base + len(texto), p0 // 512 + len(paginas))
    tabela = b"\0" * 16
    doc = bytearray(doc)
    for fib, dados in ((0x1A2, clx), (0x102, bte_p), (0xFA, bte_c)):
        struct.pack_into("<II", doc, fib, len(tabela), len(dados))
        tabela += dados
    return composto(bytes(doc), tabela, "1Table" if marcas & 0x200 else "0Table")


class LeituraDoDoc(unittest.TestCase):
    def test_paragrafos_e_marcas(self):
        html, imagem = w.html_fiel(documento([("Anexo da Lei\r", b""), ("Texto velho e novo\r", b"")],
                                             [("Anexo", sprm(0x0835, b"\x01")), ("velho", sprm(0x0837, b"\x01"))]))
        self.assertEqual(html, "<p><b>Anexo </b>da Lei</p><p>Texto <s>velho </s>e novo</p>")  # o espaço não fecha a marca
        self.assertFalse(imagem)

    def test_tabela_com_celulas_juntadas(self):
        linhas = [("Classe\x07", NA_TABELA), ("Nível\x07", NA_TABELA), ("\x07", fim_de_linha([0, 1000, 3000], [0x60, 0])),
                  ("\x07", NA_TABELA), ("I\x07", NA_TABELA), ("II\x07", NA_TABELA), ("\x07", fim_de_linha([0, 1000, 2000, 3000], [0x20, 0, 0])),
                  ("A\x07", NA_TABELA), ("1,00\x07", NA_TABELA), ("2,00\x07", NA_TABELA), ("\x07", fim_de_linha([5, 1004, 2000, 3001], [0, 0, 0])),
                  ("fim\r", b"")]
        html, _ = w.html_fiel(documento(linhas))
        self.assertEqual(html, '<table><tr><td rowspan="2">Classe</td><td colspan="2">Nível</td></tr><tr><td>I</td><td>II</td></tr>'
                               "<tr><td>A</td><td>1,00</td><td>2,00</td></tr></table><p>fim</p>")

    def test_celula_com_mais_de_um_paragrafo_e_codigo_de_campo(self):
        linhas = [("Receita\r", NA_TABELA), ("Total\x07", NA_TABELA), ("\x13 PAGE \x1410\x15\x07", NA_TABELA), ("\x07", fim_de_linha([0, 900, 1800], [0, 0])), ("\r", b"")]
        html, _ = w.html_fiel(documento(linhas))
        self.assertEqual(html, "<table><tr><td>Receita<br>Total</td><td>10</td></tr></table>")

    def test_imagem_e_informada(self):
        html, imagem = w.html_fiel(documento([("Mapa\r", b""), ("\x01\r", b"")]))
        self.assertEqual((html, imagem), ("<p>Mapa</p>", True))

    def test_recusas(self):
        casos = {
            "caixa de texto": documento([("a\r", b"")], contagens=[(0x64, 3)]),
            "nota de rodapé": documento([("a\r", b"")], contagens=[(0x50, 3)]),
            "cifrado": documento([("a\r", b"")], marcas=0x0300),
            "anterior ao Word 97": documento([("a\r", b"")], nfib=0x68),
            "numeração automática": documento([("Primeiro item\r", sprm(0x460B, b"\x01\0"))]),
            "texto oculto": documento([("segredo\r", b"")], [("segredo", sprm(0x083C, b"\x01"))]),
            "texto em revisão": documento([("apagado\r", b"")], [("apagado", sprm(0x0800, b"\x01"))]),
            "tabela dentro de tabela": documento([("x\x07", NA_TABELA + sprm(0x6649, struct.pack("<I", 2)))]),
            "sem texto": documento([("\x01\r", b"")]),
            "não é DOC": b"%PDF-1.4",
        }
        for motivo, bruto in casos.items():
            with self.subTest(motivo), self.assertRaisesRegex(w.NaoTranscrito, motivo):
                w.html_fiel(bruto)


def docx(corpo, estilos=""):
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    saida = io.BytesIO()
    with zipfile.ZipFile(saida, "w") as z:
        z.writestr("word/document.xml", f"<w:document {ns}><w:body>{corpo}</w:body></w:document>")
        z.writestr("word/styles.xml", f"<w:styles {ns}>{estilos}</w:styles>")
    return saida.getvalue()


def par(texto, rpr="", ppr=""):
    return f"<w:p><w:pPr>{ppr}</w:pPr><w:r><w:rPr>{rpr}</w:rPr><w:t>{texto}</w:t></w:r></w:p>"


class LeituraDoDocx(unittest.TestCase):
    def test_tabela_e_tachado(self):
        celula = lambda t, pr="": f"<w:tc><w:tcPr>{pr}</w:tcPr>{par(t)}</w:tc>"  # noqa: E731
        corpo = (par("velho", "<w:strike/>") + "<w:tbl><w:tr>" + celula("Classe", '<w:vMerge w:val="restart"/>') + celula("Nível", '<w:gridSpan w:val="2"/>')
                 + "</w:tr><w:tr>" + celula("", "<w:vMerge/>") + celula("I") + celula("II") + "</w:tr></w:tbl>")
        html, _ = w.html_fiel(docx(corpo))
        self.assertEqual(html, '<p><s>velho</s></p><table><tr><td rowspan="2">Classe</td><td colspan="2">Nível</td></tr>'
                               "<tr><td>I</td><td>II</td></tr></table>")

    def test_recusas(self):
        numerado = '<w:style w:styleId="L"><w:pPr><w:numPr><w:numId w:val="3"/></w:numPr></w:pPr></w:style>'
        casos = {
            "numeração automática": docx(par("item", ppr='<w:pStyle w:val="L"/>'), numerado),
            "nota de rodapé": docx(par("x") + '<w:p><w:r><w:footnoteReference w:id="1"/></w:r></w:p>'),
            "texto em revisão": docx("<w:p><w:del><w:r><w:delText>x</w:delText></w:r></w:del></w:p>" + par("y")),
            "texto oculto": docx(par("x", "<w:vanish/>")),
            "ZIP que não é": b"PK\x03\x04nada",
        }
        for motivo, bruto in casos.items():
            with self.subTest(motivo), self.assertRaisesRegex(w.NaoTranscrito, motivo):
                w.html_fiel(bruto)


def odt(corpo, automaticos="", comuns="", antes=""):
    ns = " ".join(f'xmlns:{k}="urn:oasis:names:tc:opendocument:xmlns:{v}:1.0"' for k, v in (
        ("office", "office"), ("text", "text"), ("table", "table"), ("style", "style"), ("draw", "drawing"), ("fo", "xsl-fo-compatible")))
    saida = io.BytesIO()
    with zipfile.ZipFile(saida, "w") as z:
        z.writestr("mimetype", "application/vnd.oasis.opendocument.text")
        z.writestr("content.xml", f"<office:document-content {ns}><office:automatic-styles>{automaticos}</office:automatic-styles>"
                                  f"<office:body><office:text>{antes}{corpo}</office:text></office:body></office:document-content>")
        z.writestr("styles.xml", f"<office:document-styles {ns}><office:styles>{comuns}</office:styles></office:document-styles>")
    return saida.getvalue()


def estilo(nome, familia, propriedades, de=""):
    pai = f' style:parent-style-name="{de}"' if de else ""
    return f'<style:style style:name="{nome}" style:family="{familia}"{pai}><style:text-properties {propriedades}/></style:style>'


class LeituraDoOdt(unittest.TestCase):
    def test_marcas_do_estilo_e_do_trecho(self):
        automaticos = (estilo("P1", "paragraph", "", "Titulo") + estilo("T1", "text", 'style:text-line-through-style="solid"')
                       + estilo("T2", "text", 'fo:font-weight="normal"'))
        html, imagem = w.html_fiel(odt(
            '<text:sequence-decls><text:sequence-decl text:name="Table"/></text:sequence-decls>'
            '<text:p text:style-name="P1">CAPÍTULO I <text:span text:style-name="T2">(vigente)</text:span></text:p>'
            '<text:p>Art. 1º <text:span text:style-name="T1">velho</text:span><text:s text:c="2"/>novo<text:soft-page-break/><text:line-break/>fim</text:p><text:p/>',
            automaticos, estilo("Titulo", "paragraph", 'fo:font-weight="bold"')))
        self.assertEqual(html, "<p><b>CAPÍTULO I </b>(vigente)</p><p>Art. 1º <s>velho  </s>novo<br>fim</p>")
        self.assertFalse(imagem)

    def test_tabela_com_celulas_juntadas_e_repetidas(self):
        celula = lambda t, a="": f"<table:table-cell{a}><text:p>{t}</text:p></table:table-cell>"  # noqa: E731
        corpo = ('<table:table><table:table-column table:number-columns-repeated="3"/><table:table-header-rows><table:table-row>'
                 + celula("Classe", ' table:number-columns-spanned="2"') + "<table:covered-table-cell/>" + celula("Nível")
                 + "</table:table-row></table:table-header-rows><table:table-row>" + celula("", ' table:number-columns-repeated="2"') + celula("II")
                 + "</table:table-row></table:table>")
        html, _ = w.html_fiel(odt(corpo))
        self.assertEqual(html, '<table><tr><td colspan="2">Classe</td><td>Nível</td></tr><tr><td></td><td></td><td>II</td></tr></table>')

    def test_imagem_e_informada(self):
        html, imagem = w.html_fiel(odt('<text:p>Mapa<draw:frame><draw:image/></draw:frame></text:p>'))
        self.assertEqual((html, imagem), ("<p>Mapa</p>", True))

    def test_recusas(self):
        casos = {
            "caixa de texto": odt("<text:p>x<draw:frame><draw:text-box><text:p>y</text:p></draw:text-box></draw:frame></text:p>"),
            "nota de rodapé": odt("<text:p>x<text:note/></text:p>"),
            "numeração automática": odt("<text:list><text:list-item><text:p>x</text:p></text:list-item></text:list>"),
            "texto em revisão": odt("<text:p>x</text:p>", antes="<text:tracked-changes/>"),
            "texto oculto": odt('<text:p><text:span text:style-name="T">x</text:span></text:p>', estilo("T", "text", 'text:display="none"')),
            "tabela dentro de tabela": odt("<table:table><table:table-row><table:table-cell><table:table/></table:table-cell></table:table-row></table:table>"),
            "documento com text:alphabetical-index": odt("<text:alphabetical-index/>"),
            "sem texto": odt("<text:p><draw:frame><draw:image/></draw:frame></text:p>"),
        }
        for motivo, bruto in casos.items():
            with self.subTest(motivo), self.assertRaisesRegex(w.NaoTranscrito, motivo):
                w.html_fiel(bruto)


class Markdown(unittest.TestCase):
    def test_quadro_desenhado_guarda_os_espacos(self):
        linhas = ["+" + "-" * 24 + "+", "|CÓDIGO|  ESPECIFICAÇÃO  |", "+" + "-" * 24 + "+", "| 2300 |SECRETARIA       |", "+" + "-" * 24 + "+"]
        md, _ = w.markdown_fiel(documento([(l + "\r", b"") for l in linhas]))
        self.assertEqual(md, "```text\n" + "\n".join(linhas) + "\n```")
        md, _ = w.markdown_fiel(documento([("Nome: " + "_" * 30 + "\r", b"")] * 4))
        self.assertNotIn("```", md)

    def test_texto_e_tachado(self):
        md, imagem = w.markdown_fiel(docx(par("velho", "<w:strike/>") + par("novo")))
        self.assertEqual((md, imagem), ("~~velho~~\n\nnovo", False))


if __name__ == "__main__":
    unittest.main()
