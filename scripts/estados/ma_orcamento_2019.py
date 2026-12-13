"""Lei 10.988/2018 do Maranhão (orçamento de 2019), a partir do PDF do GED da Assembleia.

Os quadros do Diário Oficial usam a Arial sem mapa de caracteres, e o pdftotext devolve o número do glifo ("*DELQHWH" por "Gabinete").
Aqui o mapa é refeito com a Arial do sistema, depois de conferir que o desenho de cada glifo usado é igual ao da fonte embutida no PDF.
As folhas do Diário empilham quadros recortados: só entram as palavras visíveis, alinhadas como na página.

    uv run --no-project --with pikepdf --with fonttools --with pymupdf python scripts/estados/ma_orcamento_2019.py LEI_10988.pdf
"""
import collections
import hashlib
import io
import os
import re
import statistics
import subprocess
import sys
import tempfile

import pikepdf
import pymupdf
from fontTools.ttLib import TTFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import comum  # noqa: E402

SHA256_PDF = "ba7ab37650b9d0cbfef1abd58c416b8ea4b70be49085fa69d689b39ae70907fb"
MD = "leis-ordinarias/2018/lei-10988-2018.md"
ARIAL = "/System/Library/Fonts/Supplemental/"
FONTES = {"ArialMT": "Arial.ttf", "Arial-BoldMT": "Arial Bold.ttf", "Arial-ItalicMT": "Arial Italic.ttf", "Arial-BoldItalicMT": "Arial Bold Italic.ttf"}
FOLHAS_DA_LEI = 5  # as folhas 6 a 8 são a capa do suplemento e a mesma lei no Diário; a 8 termina com o primeiro quadro
NOTA = ("*(Anexos conforme o suplemento do Diário Oficial do Poder Executivo nº 245, de 31/12/2018, folhas 3 a 368, com as colunas alinhadas como na "
        "página. A capa do suplemento e a segunda cópia do texto da lei, nas folhas 1 a 3, não são repetidas aqui.)*")


def forma(fonte, glifo):
    g = fonte["glyf"][glifo]
    if g.isComposite():
        return [(forma(fonte, c.glyphName), getattr(c, "x", None), getattr(c, "y", None)) for c in g.components]
    return (list(g.coordinates), list(g.endPtsOfContours)) if g.numberOfContours > 0 else None


def com_mapa(origem, destino):
    """Grava o PDF com /ToUnicode nas fontes que não o têm. Para no primeiro glifo que não seja igual ao da Arial."""
    pdf, usados, fontes, vistos, conferidos = pikepdf.open(origem), collections.defaultdict(set), {}, set(), set()

    def codigos(fluxo, recursos):
        fonte = None
        for operandos, op in pikepdf.parse_content_stream(fluxo):
            op = str(op)
            if op == "Tf":
                fonte = recursos["/Font"].get(str(operandos[0]))
            elif op in ("Tj", "TJ", "'", '"') and fonte is not None and fonte.get("/Subtype") == "/Type0" and "/ToUnicode" not in fonte:
                fontes[fonte.objgen] = fonte
                for s in operandos[0] if op == "TJ" else [operandos[-1]]:
                    if isinstance(s, pikepdf.String):
                        b = bytes(s)
                        usados[fonte.objgen].update(int.from_bytes(b[i:i + 2], "big") for i in range(0, len(b), 2))
            elif op == "Do":
                x = recursos["/XObject"][str(operandos[0])]
                if x.get("/Subtype") == "/Form" and x.objgen not in vistos:
                    vistos.add(x.objgen)
                    codigos(x, x.get("/Resources", recursos))

    for pagina in pdf.pages:
        codigos(pagina, pagina.Resources)
    arial = {}
    for nome, arquivo in FONTES.items():
        t = TTFont(ARIAL + arquivo)
        arial[nome] = t, {g: cp for cp, g in sorted(t.getBestCmap().items(), reverse=True)}
    for chave, fonte in fontes.items():
        nome = re.sub("-Identity-H$", "", str(fonte["/BaseFont"]).split("+")[-1].lstrip("/"))
        t, letra = arial[nome]
        dados = fonte["/DescendantFonts"][0]["/FontDescriptor"]["/FontFile2"]
        embutida, pares = TTFont(io.BytesIO(dados.read_bytes())), []
        for c in sorted(usados[chave]):
            a, b = embutida.getGlyphOrder()[c], t.getGlyphOrder()[c]
            if (dados.objgen, c) not in conferidos:
                assert forma(embutida, a) == forma(t, b), f"glifo {c} de {nome} difere da Arial do sistema"
                conferidos.add((dados.objgen, c))
            pares.append(f"<{c:04X}> <{letra[b]:04X}>")
        mapa = ("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n"
                "1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n")
        for i in range(0, len(pares), 100):
            mapa += f"{len(pares[i:i + 100])} beginbfchar\n" + "\n".join(pares[i:i + 100]) + "\nendbfchar\n"
        fonte["/ToUnicode"] = pdf.make_stream((mapa + "endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend\n").encode())
    pdf.save(destino)
    return len(conferidos)


def palavras_visiveis(pagina):
    """As palavras da folha, sem a letra branca em fundo branco, a tarja do Diário no alto e o "SUPLEMENTO" do pé."""
    meio = lambda w: (w[1] + w[3]) / 2  # noqa: E731
    brancos = [s["bbox"] for b in pagina.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["color"] >= 0xFAFAFA]
    ws = [w[:5] for w in pagina.get_text("words")]
    if brancos:
        imagem = pagina.get_pixmap(dpi=144, colorspace=pymupdf.csGRAY)
        pontos = imagem.samples

        def apagada(w):
            if not any(q[0] - 1 <= w[0] and w[2] <= q[2] + 1 and q[1] - 1 <= meio(w) <= q[3] + 1 for q in brancos):
                return False
            xs, ys = range(max(int(w[0] * 2), 0), min(int(w[2] * 2), imagem.width)), range(max(int(w[1] * 2), 0), min(int(w[3] * 2), imagem.height))
            tons = [pontos[y * imagem.stride + x] for y in ys for x in xs]
            return not tons or statistics.median(tons) > 128

        ws = [w for w in ws if not apagada(w)]
    tarja = [meio(w) for w in ws if w[4] == "EXECUTIVO" and w[1] < 110]
    return [w for w in ws if not (tarja and abs(meio(w) - tarja[0]) < 9) and not (w[4] == "SUPLEMENTO" and w[1] > 700)]


def alinhar(ws):
    """As linhas da folha, com cada palavra na coluna em que está na página."""
    linhas = []
    for a, b, c, e, w in sorted(ws, key=lambda t: ((t[1] + t[3]) / 2, t[0])):
        for l in reversed(linhas[-6:]):
            if abs(l[0] - (b + e) / 2) < .35 * max(e - b, l[1]):
                l[2].append((a, c, w))
                break
        else:
            linhas.append([(b + e) / 2, e - b, [(a, c, w)]])
    largura = statistics.median((c - a) / len(w) for a, b, c, e, w in ws if len(w) > 3) * .92
    x0, saida, anterior = min(w[0] for w in ws), [], None
    for m, altura, itens in sorted(linhas):
        s, fim = "", None
        for a, c, w in sorted(itens):
            s += " " if s and a - fim < .6 * altura else " " * max(round((a - x0) / largura) - len(s), 2 if s else 0)
            s, fim = s + w, c
        if anterior is not None and m - anterior > 2.1 * altura:
            saida.append("")
        saida.append(re.sub(r"\b([Dd][aeo]s?|e)(?=[A-ZÀ-Ú][a-zà-ú])", r"\1 ", s.rstrip()))
        anterior = m
    return saida


def corpo(pdf):
    lei = subprocess.run(["pdftotext", "-q", "-layout", "-enc", "UTF-8", "-l", str(FOLHAS_DA_LEI), pdf, "-"], capture_output=True, check=True)
    partes = [comum.texto_pdf_para_md(lei.stdout.decode()).strip(), NOTA]
    for n, pagina in enumerate(pymupdf.open(pdf), 1):
        if n <= 7:
            continue
        ws = palavras_visiveis(pagina)
        if n == 8:
            y = next(w[1] for w in ws if w[4] == "QUADROS")
            ws = [w for w in ws if w[1] > y - 4]
        partes.append("```text\n" + "\n".join(alinhar(ws)) + "\n```")
    return "\n\n".join(partes) + "\n"


def main():
    bruto = open(sys.argv[1], "rb").read()
    assert hashlib.sha256(bruto).hexdigest() == SHA256_PDF, "o PDF não é o conferido em 12/12/2026"
    destino = os.path.join(comum.RAIZ_ESTADUAIS, "MA", MD)
    atual = open(destino, encoding="utf-8").read()
    cabecalho = re.match(r"---\n.*?\n---\n\n?# [^\n]*\n\n", atual, re.S)[0]
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        print("glifos conferidos:", com_mapa(sys.argv[1], pdf))
        texto = corpo(pdf)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(cabecalho + texto)


if __name__ == "__main__":
    main()
