"""Lei 11.671/2024 do Rio Grande do Norte (PPA 2024-2027): a introdução do Anexo I sem mapa de caracteres.

As folhas 18 a 57 e 64 a 68 do PDF da Assembleia vêm em fontes Type 3 vetoriais, sem ToUnicode, desenhadas na Vinila,
que não tem desenho próximo de Arial ou Times para comparar. O mapa de cada fonte (objeto do PDF → código → caractere)
está em MAPA. Foi montado por votos: cada linha dessas folhas foi lida pelo OCR do acervo (scripts/ocr.swift) e,
quando a linha lida tinha tantos caracteres quanto códigos desenhados, cada posição votou no caractere do código (759
das 867 linhas). As 41 fontes são recortes da mesma família e repetem os desenhos: os 2.591 códigos têm 395 desenhos
distintos, e os votos são somados por desenho. Ganhou o caractere com pelo menos 2 votos e 80% deles: 274 desenhos,
98,8% dos caracteres do trecho.

Todos os 395 desenhos foram conferidos um a um, ampliados e ao lado do lugar em que aparecem na folha. Os 115 sem
votos suficientes só foram lidos assim: quase todos são algarismos e maiúsculas de títulos, e as ligaduras "fi" e
"fl", que nunca alinham com a leitura. Dos que os votos decidiram, 6 ficaram com o caractere tipográfico que o OCR
simplifica (aspas curvas e meia-risca). A chave "desenhos" de MAPA traz, por desenho, o caractere, os votos e a origem
da decisão.

Essas fontes declaram largura 1 para todos os glifos, e a folha põe cada glifo no lugar com um Td próprio. O pdftotext
mede a palavra pela largura declarada e colava as palavras ("Oplanejamentogovernamentaléumaestratégia"). Por isso cada
código ganha também a largura real, na chave "larguras" de MAPA: a mediana do avanço até o glifo seguinte, somada por
desenho e limitada pelo contorno dele, ou só o contorno quando o desenho tem menos de 5 medidas. E os Tj de mais de um
glifo, cuja posição dependia da largura declarada, viram um Tj por glifo.

O PDF ganha esses mapas e larguras, o documento é extraído de novo com comum.documento_para_md, e só o trecho entre os
parágrafos legíveis que cercam essas folhas (iguais no .md e na extração nova) substitui o do acervo. O resto do .md,
que veio de uma versão anterior do extrator, não muda.

    uv run --no-project --with pikepdf python scripts/estados/rn_11671_2024.py a63xgc5p3ul3gmrb7dp2i4tns9ok9l.pdf
"""
import hashlib
import json
import os
import re
import sys
import tempfile

import pikepdf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import comum  # noqa: E402
import pendencias_integralidade  # noqa: E402

SHA256_PDF = "015b8fa212cf7bce1d882233aa8c9f32e1cc860abf763cb235d19616822674c8"
RAIZ = os.path.dirname(comum.RAIZ_ESTADUAIS)
MD = "estaduais/RN/leis-ordinarias/2024/lei-11671-2024-01-10-i4tns9ok9l.md"
MAPA = os.path.join(RAIZ, "scripts", "dados", "rn-11671-2024-type3.json")
CONTROLE = re.compile(r"[\x00-\x08\x0e-\x1f]")


def cmap(mapa):
    linhas = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap", "/CMapName /t3 def",
              "/CMapType 2 def", "1 begincodespacerange", "<00> <FF>", "endcodespacerange", f"{len(mapa)} beginbfchar"]
    for codigo, texto in sorted(mapa.items(), key=lambda kv: int(kv[0])):  # "fi" e "fl": um código, dois caracteres
        linhas.append(f"<{int(codigo):02X}> <{''.join(f'{ord(ch):04X}' for ch in texto)}>")
    linhas += ["endbfchar", "endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
    return "\n".join(linhas).encode()


def um_tj_por_glifo(pdf, pagina, nomes):
    """Reescreve o conteúdo da folha com um Tj por glifo das fontes Type 3.

    A posição de cada glifo passa a vir só dos Td, que partem da origem da linha: num Tj de vários glifos ou num TJ, o
    seguinte ficava em 1 + Tc (a largura declarada mais o espaçamento), e aqui recebe esse deslocamento num Td próprio.
    """
    saida, pilha, fonte, tc = [], [], None, 0.0
    for instrucao in pikepdf.parse_content_stream(pagina):
        op = str(instrucao.operator)
        if op == "q":
            pilha.append((fonte, tc))
        elif op == "Q" and pilha:
            fonte, tc = pilha.pop()
        elif op == "Tf":
            fonte = nomes.get(str(instrucao.operands[0]))
            assert fonte is None or float(instrucao.operands[1]) == 1, "fonte Type 3 fora do tamanho 1"
        elif op == "Tc":
            tc = float(instrucao.operands[0])
        elif op in ("Tj", "TJ") and fonte:
            partes = instrucao.operands[0] if op == "TJ" else [instrucao.operands[0]]
            alvo, posto = 0.0, 0.0
            for parte in partes:
                if not isinstance(parte, pikepdf.String):
                    alvo -= float(parte) / 1000
                    continue
                for codigo in bytes(parte):
                    if alvo != posto:
                        saida.append(([round(alvo - posto, 5), 0], pikepdf.Operator("Td")))
                        posto = alvo
                    saida.append(([pikepdf.String(bytes([codigo]))], pikepdf.Operator("Tj")))
                    alvo += 1 + tc
            if posto:
                saida.append(([round(-posto, 5), 0], pikepdf.Operator("Td")))
            continue
        saida.append(instrucao)
    pagina.Contents = pdf.make_stream(pikepdf.unparse_content_stream(saida))


def com_mapa(origem, destino, mapas, larguras):
    pdf = pikepdf.open(origem)
    tipo3 = {int(objid) for objid in mapas}
    for pagina in pdf.pages:
        fontes = pagina.obj.get("/Resources", {}).get("/Font", {})
        nomes = {nome: f.objgen[0] for nome, f in fontes.items() if f.objgen[0] in tipo3}
        if nomes:
            um_tj_por_glifo(pdf, pagina, nomes)
    for objid, mapa in mapas.items():
        fonte = pdf.get_object((int(objid), 0))
        assert fonte.get("/Subtype") == "/Type3" and "/ToUnicode" not in fonte, f"{objid}: não é a fonte conferida"
        assert all(float(w) in (0, 1) for w in fonte.Widths), f"a fonte {objid} já traz larguras"
        fonte.ToUnicode = pdf.make_stream(cmap(mapa))
        primeiro = int(fonte.FirstChar)
        fonte.Widths = pikepdf.Array([larguras[objid].get(str(primeiro + k), 0.5) for k in range(len(fonte.Widths))])
    pdf.save(destino)


def main():
    bruto = open(sys.argv[1], "rb").read()
    assert hashlib.sha256(bruto).hexdigest() == SHA256_PDF, "o PDF não é o conferido em 13/12/2026"
    dados_do_mapa = json.load(open(MAPA, encoding="utf-8"))
    mapas, larguras = dados_do_mapa["mapas"], dados_do_mapa["larguras"]
    destino = os.path.join(RAIZ, MD)
    atual = open(destino, encoding="utf-8").read()
    cabecalho = re.match(r"---\n.*?\n---\n\n?# [^\n]*\n\n", atual, re.S)[0]
    publicado = atual[len(cabecalho):].rstrip("\n").split("\n\n")
    ilegiveis = [i for i, p in enumerate(publicado) if CONTROLE.search(p)]
    assert ilegiveis, "o .md já não traz trecho ilegível"
    antes, depois = publicado[ilegiveis[0] - 2:ilegiveis[0]], publicado[ilegiveis[-1] + 1]
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        com_mapa(sys.argv[1], pdf, mapas, larguras)
        novo = comum.documento_para_md(open(pdf, "rb").read(), "x.pdf", "application/pdf")[0].split("\n\n")
    inicio = [i + 2 for i in range(len(novo) - 1) if novo[i:i + 2] == antes]
    fim = [i for i, p in enumerate(novo) if p == depois]
    assert len(inicio) == 1 and len(fim) == 1 and inicio[0] < fim[0], "âncoras do trecho não achadas uma única vez"
    corpo = publicado[:ilegiveis[0]] + novo[inicio[0]:fim[0]] + publicado[ilegiveis[-1] + 1:]
    texto = cabecalho + "\n\n".join(corpo) + "\n"
    assert not CONTROLE.search(texto), "sobrou caractere de controle"
    with open(destino, "w", encoding="utf-8") as f:
        f.write(texto)
    registro = os.path.join(RAIZ, pendencias_integralidade.fatia(MD))
    dados = json.load(open(registro, encoding="utf-8"))
    dados["pendentes"] = [p for p in dados["pendentes"] if p["path"] != MD]
    with open(registro, "w", encoding="utf-8") as f:
        f.write(pendencias_integralidade.formatar(dados))
    print("parágrafos trocados:", ilegiveis[0], ilegiveis[-1], "→", inicio[0], fim[0])


if __name__ == "__main__":
    main()
