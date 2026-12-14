"""Lei 6.131/2011 e Lei Complementar 179/2011 do Piauí: o arquivo do SAPL é a edição do Diário Oficial de 23/11/2011.

As duas normas apontam para o mesmo PDF (6131_lc179.pdf), as folhas 3 a 19 do Diário nº 219, e o acervo guarda a
edição inteira. Da folha 15 em diante (extratos do IAPEP e da UESPI, avisos de licitação, resolução da ANA), o texto
vem em subconjuntos Type 1C da Arial sem ToUnicode, de glifos /gNN, e o acervo trazia caracteres de controle no lugar.

Aqui cada glifo do CFF é desenhado e comparado com a Arial da mesma variante (normal, negrito, Black), pelo
reconhecimento de scripts/municipios/salvador/anexos_type3.py. "I" e "l" da Arial Bold têm o mesmo desenho e a mesma
largura, e o Á, o Õ e o apóstrofo ficaram sem margem segura: esses, só quando o desenho não decide, saem de ESCOLHAS, decididas pelas palavras em que
aparecem ("PIAUÍ", "ORÇAMENTÁRIA", "INFORMAÇÕES", "DVD’s"). O PDF ganha os mapas, a edição é extraída de novo com
comum.documento_para_md, e o trecho da folha 15 em diante substitui o do acervo. O .md veio de uma versão anterior do
extrator e os parágrafos de antes da folha 15 não mudam.

    uv run --no-project --with pikepdf --with fonttools --with pdfminer.six --with pillow --with numpy --with pymupdf \\
        python scripts/estados/pi_6131_2011.py 6131_lc179.pdf
"""
import hashlib
import io
import json
import os
import re
import sys
import tempfile

import numpy as np
import pikepdf
from fontTools.cffLib import CFFFontSet
from fontTools.pens.recordingPen import RecordingPen

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
sys.path.insert(0, os.path.join(AQUI, "..", "municipios", "salvador"))
import anexos_type3 as reconhecimento  # noqa: E402
import comum  # noqa: E402
import pendencias_integralidade  # noqa: E402

SHA256_PDF = "5e793ed5d9b289b33952c10c317357298b7728391490095712e717635d4cf706"
RAIZ = os.path.dirname(comum.RAIZ_ESTADUAIS)
MDS = ["estaduais/PI/leis-ordinarias/2011/lei-6131-2011-id6494.md",
       "estaduais/PI/leis-complementares/2011/lei-complementar-179-2011-id6495.md"]
FOLHA_15 = "Teresina(PI) - Quarta-feira, 23 de novembro de 2011 • No 219 15 IAPEP"
SUP = "/System/Library/Fonts/Supplemental/"
ESCOLHAS = {("Arial-BoldMT", "g13"): "I", ("Arial-BoldMT", "g3"): "I", ("Arial-BoldMT", "g46"): "Á",
            ("Arial-BoldMT", "g47"): "Õ", ("ArialMT", "g58"): "’"}
CONTROLE = re.compile(r"[\x00-\x08\x0e-\x1f]")


def variante(base):
    return [SUP + ("Arial Black.ttf" if "Black" in base else "Arial Bold.ttf" if "Bold" in base else "Arial.ttf")]


def contornos(charstring, escala):
    pen = RecordingPen()
    charstring.draw(pen)
    saida, atual = [], []
    for op, args in pen.value:
        if op == "moveTo":
            if len(atual) > 1:
                saida.append(atual)
            atual = [args[0]]
        elif op == "lineTo":
            atual.append(args[0])
        elif op == "curveTo":
            p0, (p1, p2, p3) = np.array(atual[-1]), (np.array(a) for a in args[-3:])
            for k in range(1, 9):
                s = k / 8
                atual.append(tuple((1 - s) ** 3 * p0 + 3 * (1 - s) ** 2 * s * p1 + 3 * (1 - s) * s ** 2 * p2 + s ** 3 * p3))
        elif op in ("closePath", "endPath"):
            if len(atual) > 1:
                saida.append(atual)
            atual = []
    return [[(x * escala, y * escala) for x, y in p] for p in saida]


def cmap(mapa):
    linhas = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap", "/CMapName /cff def", "/CMapType 2 def",
              "1 begincodespacerange", "<00> <FF>", "endcodespacerange", f"{len(mapa)} beginbfchar"]
    linhas += [f"<{c:02X}> <{ord(u):04X}>" for c, u in sorted(mapa.items())]
    linhas += ["endbfchar", "endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
    return "\n".join(linhas).encode()


def com_mapa(origem, destino):
    """Grava em `destino` o PDF com ToUnicode nos subconjuntos da Arial de glifos /gNN; recusa glifo sem leitura segura."""
    pdf, vistas = pikepdf.open(origem), set()
    for pagina in pdf.pages:
        for fonte in pagina.Resources.get("/Font", {}).values():
            enc, desc = fonte.get("/Encoding"), fonte.get("/FontDescriptor")
            if (fonte.objgen in vistas or "/ToUnicode" in fonte or not isinstance(enc, pikepdf.Dictionary)
                    or "/Differences" not in enc or desc is None or "/FontFile3" not in desc):
                continue
            nomes = [str(v) for v in enc.Differences if not isinstance(v, int)]
            if not all(re.fullmatch(r"/g\d+", n) for n in nomes):
                continue
            vistas.add(fonte.objgen)
            cff = CFFFontSet()
            cff.decompile(io.BytesIO(desc.FontFile3.read_bytes()), None)
            programa = cff[0]
            escala = programa.FontMatrix[0] if hasattr(programa, "FontMatrix") else 0.001
            base = str(fonte.get("/BaseFont", "")).split("+")[-1]
            reconhecimento.FONTES = variante(base)
            mapa, codigo = {}, 0
            for v in enc.Differences:
                if isinstance(v, int):
                    codigo = v
                    continue
                nome = str(v)[1:]
                ch, s, s2 = reconhecimento.reconhecer(reconhecimento.raster(contornos(programa.CharStrings[nome], escala)))
                if s < reconhecimento.SEGURO or s - s2 < reconhecimento.FOLGA:
                    if (base, nome) not in ESCOLHAS:
                        raise SystemExit(f"glifo {nome} de {base} sem leitura segura ({ch}, {s:.2f} contra {s2:.2f})")
                    ch = ESCOLHAS[base, nome]
                mapa[codigo] = ch or " "
                codigo += 1
            fonte.ToUnicode = pdf.make_stream(cmap(mapa))
    pdf.save(destino)
    return len(vistas)


def main():
    bruto = open(sys.argv[1], "rb").read()
    assert hashlib.sha256(bruto).hexdigest() == SHA256_PDF, "o PDF não é o conferido em 13/12/2026"
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        print("fontes com mapa:", com_mapa(sys.argv[1], pdf))
        novo = comum.documento_para_md(open(pdf, "rb").read(), "x.pdf", "application/pdf")[0].split("\n\n")
    inicio_novo = [i for i, p in enumerate(novo) if p.startswith(FOLHA_15)]
    assert len(inicio_novo) == 1, "folha 15 não achada uma única vez na extração nova"
    for md in MDS:
        destino = os.path.join(RAIZ, md)
        atual = open(destino, encoding="utf-8").read()
        cabecalho = re.match(r"---\n.*?\n---\n\n?# [^\n]*\n\n", atual, re.S)[0]
        publicado = atual[len(cabecalho):].rstrip("\n").split("\n\n")
        inicio = [i for i, p in enumerate(publicado) if p.startswith(FOLHA_15)]
        assert len(inicio) == 1, "folha 15 não achada uma única vez no .md"
        assert not any(CONTROLE.search(p) for p in publicado[:inicio[0]]), "texto ilegível antes da folha 15"
        texto = cabecalho + "\n\n".join(publicado[:inicio[0]] + novo[inicio_novo[0]:]) + "\n"
        assert not CONTROLE.search(texto), "sobrou caractere de controle"
        with open(destino, "w", encoding="utf-8") as f:
            f.write(texto)
    registro = os.path.join(RAIZ, pendencias_integralidade.fatia(MDS[0]))
    dados = json.load(open(registro, encoding="utf-8"))
    dados["pendentes"] = [p for p in dados["pendentes"] if p["path"] not in MDS]
    with open(registro, "w", encoding="utf-8") as f:
        f.write(pendencias_integralidade.formatar(dados))


if __name__ == "__main__":
    main()
