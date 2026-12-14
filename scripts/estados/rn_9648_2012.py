"""Lei 9.648/2012 do Rio Grande do Norte (diretrizes orçamentárias de 2013): projeções atuariais sem mapa de caracteres.

O anexo da avaliação atuarial (folhas 22 a 41 do relatório) vem em fontes sem ToUnicode cujos glifos se chamam /gNN: as
fontes Type 3 em bitmap que o driver de impressão gerou e as TrueType "TTE…" do rodapé. O pdftotext devolvia pontuação
("!"! "# $ %&") ou caracteres de controle no lugar das letras. NN é o índice do glifo na fonte da Microsoft de origem:
3 a 97 são o ASCII (NN + 29) e, a partir de 98, as fontes Type 3 seguem o Latin-1 (NN + 62: g165 = "ã") e a TTE15EA130t00
do rodapé segue a ordem dos glifos da própria Arial (g109 = "ã"). A escolha foi conferida pelo vocabulário do acervo:
98,5% das palavras acentuadas do arquivo inteiro existem nele, e o restante são erros do próprio original.

Aqui o PDF ganha esses mapas, o documento é extraído de novo com comum.documento_para_md, e só os parágrafos do trecho
que mudou substituem os do acervo (o resto do .md já teve outras correções). Na mesma passada, o visto da Wingdings
(/checkbld) vira "✔". As fontes em bitmap posicionam letra a letra e o pdftotext parte algumas palavras e números
("Receit as", "116. 798.277,50"): os números se juntam quando só assim formam o milhar, e as palavras pela lista PARTIDAS.

    uv run --no-project --with pikepdf --with fonttools python scripts/estados/rn_9648_2012.py arq50507bee2819c.pdf
"""
import difflib
import hashlib
import json
import os
import re
import sys
import tempfile

import pikepdf
from fontTools.ttLib import TTFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import comum  # noqa: E402
import pendencias_integralidade  # noqa: E402

SHA256_PDF = "de68545b082f7e2d774715575969a36eb10723ada838af76459cb96f1b572549"
MD = "estaduais/RN/leis-ordinarias/2012/lei-9648-2012-08-01-07bee2819c.md"
RAIZ = os.path.dirname(comum.RAIZ_ESTADUAIS)
ORDEM_DA_ARIAL = ("TTE15EA130t00",)
ARIAL = TTFont("/System/Library/Fonts/Supplemental/Arial.ttf")
GLIFOS, UNICODE = ARIAL.getGlyphOrder(), {nome: u for u, nome in ARIAL.getBestCmap().items()}
CONTROLE = re.compile(r"[\x00-\x08\x0e-\x1f]")
PARTIDAS = {"Receit as": "Receitas", "Reversã o": "Reversão", "Projeç ão": "Projeção", "Flux o": "Fluxo",
            "R ec eitas": "Receitas", "Fu ndo": "Fundo", "Financ ei ro": "Financeiro", "Previdenciári o": "Previdenciário",
            "P rev idenc iário": "Previdenciário", "3.1. 10 Projeção": "3.1.10 Projeção", "3. 2 . 8 Projeção": "3.2.8 Projeção"}


def caractere(nome, ordem_da_arial):
    if nome == "/checkbld":
        return "✔"
    m = re.fullmatch(r"/g(\d+)", nome)
    if not m:
        return None
    g = int(m[1])
    if 3 <= g <= 97:
        return chr(g + 29)
    if ordem_da_arial:
        u = UNICODE.get(GLIFOS[g]) if g < len(GLIFOS) else None
        return chr(u) if u else None
    return chr(g + 62) if 98 <= g <= 193 else None


def cmap(mapa):
    linhas = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap", "/CMapName /gnn def", "/CMapType 2 def",
              "1 begincodespacerange", "<00> <FF>", "endcodespacerange", f"{len(mapa)} beginbfchar"]
    linhas += [f"<{c:02X}> <{ord(u):04X}>" for c, u in sorted(mapa.items())]
    linhas += ["endbfchar", "endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
    return "\n".join(linhas).encode()


def com_mapa(origem, destino):
    """Grava em `destino` o PDF com ToUnicode nas fontes de glifos /gNN; devolve quantas fontes ganharam mapa."""
    pdf, feitas = pikepdf.open(origem), set()
    for pagina in pdf.pages:
        for fonte in pagina.Resources.get("/Font", {}).values():
            enc = fonte.get("/Encoding")
            if fonte.objgen in feitas or "/ToUnicode" in fonte or not isinstance(enc, pikepdf.Dictionary) or "/Differences" not in enc:
                continue
            arial = any(n in str(fonte.get("/BaseFont", "")) for n in ORDEM_DA_ARIAL)
            mapa, codigo, nomes = {}, 0, 0
            for v in enc.Differences:
                if isinstance(v, int):
                    codigo = v
                    continue
                nomes += 1
                ch = caractere(str(v), arial)
                if ch:
                    mapa[codigo] = ch
                codigo += 1
            if nomes and len(mapa) >= 0.9 * nomes:
                fonte.ToUnicode = pdf.make_stream(cmap(mapa))
                feitas.add(fonte.objgen)
    pdf.save(destino)
    return len(feitas)


def juntar_partes(paragrafo):
    """Junta o número partido em dois ("116. 798.277,50", "176,9 7", "1.157, 22", "76 5.840,77") quando só a junção o completa."""
    saida = []
    for t in paragrafo.split(" "):
        if saida and (re.fullmatch(r"\d{1,3}(?:\.\d{3})*,\d", saida[-1]) and re.fullmatch(r"\d", t)
                      or re.fullmatch(r"\d{1,3}(?:\.\d{3})*,", saida[-1]) and re.fullmatch(r"\d{1,2}", t)):
            saida[-1] += t
            continue
        if (saida and re.fullmatch(r"\d{1,3}", saida[-1]) and re.fullmatch(r"\.?\d[\d.]*,\d{2}", t)
                and re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d{2}", saida[-1] + t)):
            saida[-1] += t
            continue
        if saida and re.fullmatch(r"\d{1,3}(?:\.\d{3})*\.\d{0,2}", saida[-1]) and re.fullmatch(r"\d[\d.]*,\d{1,2}", t):
            junto = saida[-1] + t
            if (len(saida[-1].rsplit(".", 1)[1]) + len(re.match(r"\d+", t)[0]) == 3
                    and re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d{1,2}", junto)):
                saida[-1] = junto
                continue
        saida.append(t)
    paragrafo = " ".join(saida)
    for partida, inteira in PARTIDAS.items():
        paragrafo = paragrafo.replace(partida, inteira)
    return paragrafo


def main():
    bruto = open(sys.argv[1], "rb").read()
    assert hashlib.sha256(bruto).hexdigest() == SHA256_PDF, "o PDF não é o conferido em 13/12/2026"
    destino = os.path.join(RAIZ, MD)
    atual = open(destino, encoding="utf-8").read()
    cabecalho = re.match(r"---\n.*?\n---\n\n?# [^\n]*\n\n", atual, re.S)[0]
    publicado = atual[len(cabecalho):].rstrip("\n").split("\n\n")
    antes = comum.documento_para_md(bruto, "x.pdf", "application/pdf")[0].split("\n\n")
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        print("fontes com mapa:", com_mapa(sys.argv[1], pdf))
        depois = comum.documento_para_md(open(pdf, "rb").read(), "x.pdf", "application/pdf")[0].split("\n\n")
    assert len(publicado) == len(antes), "o .md publicado não acompanha mais a extração do PDF"
    trocas = [op for op in difflib.SequenceMatcher(None, antes, depois, autojunk=False).get_opcodes() if op[0] != "equal"]
    for tag, a0, a1, b0, b1 in reversed(trocas):
        assert publicado[a0:a1] == antes[a0:a1], f"parágrafos {a0}-{a1} do .md diferem da extração"
        publicado[a0:a1] = [juntar_partes(p) for p in depois[b0:b1]]
    publicado = [p.replace("\x01 ", "✔ ") for p in publicado]
    texto = cabecalho + "\n\n".join(publicado) + "\n"
    assert not CONTROLE.search(texto), "sobrou caractere de controle"
    with open(destino, "w", encoding="utf-8") as f:
        f.write(texto)
    registro = os.path.join(RAIZ, pendencias_integralidade.fatia(MD))
    dados = json.load(open(registro, encoding="utf-8"))
    dados["pendentes"] = [p for p in dados["pendentes"] if p["path"] != MD]
    with open(registro, "w", encoding="utf-8") as f:
        f.write(pendencias_integralidade.formatar(dados))
    print("trechos trocados:", [(a0, a1, b0, b1) for _, a0, a1, b0, b1 in trocas])


if __name__ == "__main__":
    main()
