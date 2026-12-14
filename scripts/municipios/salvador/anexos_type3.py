"""Anexos de decretos de Salvador desenhados numa fonte Type 3 sem mapa Unicode (Diário Oficial do Município, 2020 a 2022).

O quadro do anexo de crédito adicional vem numa fonte Type 3 cujos glifos se chamam /0, /1, ..., sem ToUnicode, e o
baixar_dioly.py o marcava como "[trecho ilegível no PDF: fonte sem mapa Unicode]". Aqui cada glifo é reconhecido pelo
desenho: o procedimento do glifo é rasterizado e comparado com a Arial e a Helvetica do sistema (macOS). O código de cada
caractere vem do pdfminer (código → nome do glifo pela /Differences → desenho), e não do texto do MuPDF, que devolve o
número do nome do glifo.

O quadro vai do título "ANEXO AO DECRETO Nº" até a linha do "TOTAL GERAL", com as colunas alinhadas como na página.
O próprio PDF omite algumas letras e algarismos ("REFEITURA", "10.  00,00"): o código some do fluxo de conteúdo e fica só
o avanço do TJ. Esses vãos ficam em branco, como na página, e uma nota diz isso no documento.

Ficam de fora, e seguem como pendência de integralidade, os atos em que o parágrafo ilegível não é só o anexo, o título
não aparece uma única vez no PDF, falta o "TOTAL GERAL" ou algum glifo não tem reconhecimento seguro.
Conferência de 2026-12-13: os 1.237 valores dos 145 anexos gravados coincidem com o OCR das mesmas regiões, exceto onde
o PDF não desenha o algarismo.

    uv run --no-project --with pikepdf --with pdfminer.six --with pillow --with numpy --with pymupdf \\
        python scripts/municipios/salvador/anexos_type3.py PASTA_DOS_PDFS municipais/BA/salvador/decretos/2021/x.md ...
"""
import hashlib
import json
import os
import re
import statistics
import sys

import numpy as np
import pikepdf
import pymupdf
from pdfminer.converter import PDFPageAggregator
from pdfminer.pdffont import PDFType3Font
from pdfminer.pdfinterp import PDFPageInterpreter, PDFResourceManager
from pdfminer.pdfpage import PDFPage
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import pendencias_integralidade  # noqa: E402

ILEGIVEL = "[trecho ilegível no PDF: fonte sem mapa Unicode]"
SUP = "/System/Library/Fonts/Supplemental/"
FONTES = [SUP + "Arial.ttf", SUP + "Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"]
AVANCO = ImageFont.truetype(SUP + "Arial.ttf", 1000)
CANDIDATOS = list("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.,;:-/()%$&*+=ºª°'\"ÁÀÂÃÉÊÍÓÔÕÚÜÇáàâãéêíóôõúüç–—")
E = 160  # pixels por em na comparação dos desenhos
SEGURO, FOLGA = 0.8, 0.04  # semelhança mínima com o melhor candidato e vantagem mínima sobre o segundo
TOKEN = re.compile(rb"[-+]?\d*\.?\d+|[A-Za-z*'\"][A-Za-z0-9*'\"]*|/[^\s/\[\]()<>]+")
TITULO_SEGUINTE = re.compile(r"^(DECRETO|ANEXO|PORTARIA|LEI|RESOLU|EDITAL|ATO |INSTRU|AVISO|EXTRATO|SECRETARIA|GABINETE|"
                             r"CONTROLADORIA|PROCURADORIA|COMUNICADO)", re.I)
NOTA = ("*(Quadro lido do desenho dos caracteres no PDF do Diário Oficial do Município, cuja fonte não traz mapa Unicode, "
        "com as colunas alinhadas como na página. Onde o PDF não desenha uma letra ou um algarismo, o espaço fica em branco, "
        "como no original.)*")


def poligonos(proc):
    """Contornos do procedimento de um glifo Type 3, em unidades de em, e a caixa do operador d1 (llx, lly, urx, ury)."""
    pilha, ctm, salvas, contornos, atual, caixa = [], np.array([1, 0, 0, 1, 0, 0], float), [], [], [], None

    def ponto(x, y):
        a, b, c, d, e, f = ctm
        return (a * x + c * y + e, b * x + d * y + f)

    for t in TOKEN.findall(proc):
        try:
            pilha.append(float(t))
            continue
        except ValueError:
            pass
        op = t.decode("latin-1")
        if op.startswith("/"):
            continue
        if op == "d1":
            caixa = pilha[-4:]
        elif op == "cm":
            a, b, c, d, e, f = pilha[-6:]
            m = np.array([[a, b, 0], [c, d, 0], [e, f, 1]]) @ np.array([[ctm[0], ctm[1], 0], [ctm[2], ctm[3], 0], [ctm[4], ctm[5], 1]])
            ctm = np.array([m[0, 0], m[0, 1], m[1, 0], m[1, 1], m[2, 0], m[2, 1]])
        elif op == "q":
            salvas.append(ctm.copy())
        elif op == "Q" and salvas:
            ctm = salvas.pop()
        elif op == "m":
            if len(atual) > 1:
                contornos.append(atual)
            atual = [ponto(*pilha[-2:])]
        elif op == "l":
            atual.append(ponto(*pilha[-2:]))
        elif op == "c":
            p0 = np.array(atual[-1] if atual else (0, 0))
            p1, p2, p3 = (np.array(ponto(pilha[i], pilha[i + 1])) for i in (-6, -4, -2))
            for k in range(1, 9):
                s = k / 8
                atual.append(tuple((1 - s) ** 3 * p0 + 3 * (1 - s) ** 2 * s * p1 + 3 * (1 - s) * s ** 2 * p2 + s ** 3 * p3))
        elif op == "h" and len(atual) > 1:
            contornos.append(atual)
            atual = [atual[0]]
        elif op == "re":
            x, y, w, h = pilha[-4:]
            contornos.append([ponto(x, y), ponto(x + w, y), ponto(x + w, y + h), ponto(x, y + h)])
        elif op in ("f", "F", "f*", "B", "b", "S", "n"):
            if len(atual) > 1:
                contornos.append(atual)
            atual = []
        pilha = []
    return contornos, caixa


def raster(contornos):
    """Bitmap do glifo com a regra par/ímpar, na mesma grade das referências."""
    w, h = int(E * 1.2), int(E * 1.3)
    acc = np.zeros((h, w), bool)
    for p in contornos:
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).polygon([(x * E + E * 0.1, h - (y * E + E * 0.3)) for x, y in p], fill=255)
        acc ^= np.array(im) > 0
    return acc


_REFERENCIAS = {}


def referencia(ch, fonte):
    if (ch, fonte) not in _REFERENCIAS:
        w, h = int(E * 1.2), int(E * 1.3)
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).text((E * 0.1, h - E * 0.3), ch, font=ImageFont.truetype(fonte, E), fill=255, anchor="ls")
        _REFERENCIAS[ch, fonte] = np.array(im) > 127
    return _REFERENCIAS[ch, fonte]


def reconhecer(bitmap):
    """(caractere, semelhança, semelhança do segundo colocado); None para glifo vazio."""
    if bitmap.sum() < 3:
        return None, 1.0, 0.0
    melhor = {}
    for ch in CANDIDATOS:
        for fonte in FONTES:
            b = referencia(ch, fonte)
            uniao = (bitmap | b).sum()
            melhor[ch] = max(melhor.get(ch, 0), (bitmap & b).sum() / uniao if uniao else 0)
    ordem = sorted(melhor.items(), key=lambda kv: -kv[1])
    return ordem[0][0], ordem[0][1], ordem[1][1]


_MAPAS = {}


def mapa_da_fonte(pdf, caminho, objid):
    """{código: (caractere, semelhança, segunda)} da fonte Type 3 `objid` do arquivo `caminho`."""
    if (caminho, objid) not in _MAPAS:
        fonte = pdf.get_object((objid, 0))
        nomes, codigo = {}, 0
        for v in fonte.Encoding.Differences:
            if isinstance(v, int):
                codigo = v
            else:
                nomes[codigo] = str(v)
                codigo += 1
        desenhos = {str(n): reconhecer(raster(poligonos(p.read_bytes())[0])) for n, p in fonte.CharProcs.items()}
        _MAPAS[caminho, objid] = {c: desenhos.get(n, (None, 1.0, 0.0)) for c, n in nomes.items()}
    return _MAPAS[caminho, objid]


class _Recursos(PDFResourceManager):
    def get_font(self, objid, spec):
        fonte = super().get_font(objid, spec)
        fonte.objid_no_pdf = objid
        return fonte


class _Coletor(PDFPageAggregator):
    def render_char(self, matrix, font, fontsize, scaling, rise, cid, ncs, graphicstate):
        avanco = super().render_char(matrix, font, fontsize, scaling, rise, cid, ncs, graphicstate)
        self.registro.append((self.cur_item._objs[-1], font, cid))
        return avanco


def caracteres(caminho, indice):
    """[(x0, topo, x1, base, caractere, em, duvidoso)] da página `indice`, com os glifos Type 3 reconhecidos."""
    pdf = pikepdf.open(caminho)
    recursos = _Recursos()
    coletor = _Coletor(recursos, laparams=None)
    coletor.registro = []
    with open(caminho, "rb") as f:
        for i, pagina in enumerate(PDFPage.get_pages(f)):
            if i == indice:
                PDFPageInterpreter(recursos, coletor).process_page(pagina)
                altura = pagina.mediabox[3]
                break
    saida = []
    for item, fonte, cid in coletor.registro:
        x0, y0, x1, y1 = item.bbox
        if isinstance(fonte, PDFType3Font):
            ch, s, s2 = mapa_da_fonte(pdf, caminho, fonte.objid_no_pdf).get(cid, (None, 1.0, 0.0))
            em, origem = item.matrix[0], item.matrix[4]
            largura = AVANCO.getlength(ch) / 1000 if ch else 0.278
            saida.append((origem, altura - y1, origem + largura * em, altura - y0, ch or " ", em, bool(ch) and (s < SEGURO or s - s2 < FOLGA)))
        else:
            saida.append((x0, altura - y1, x1, altura - y0, item.get_text(), item.size, False))
    return saida


def palavras(cs):
    ws, anterior = [], None
    for x0, topo, x1, base, ch, em, _ in sorted(cs, key=lambda c: (round((c[1] + c[3]) / 2), c[0])):
        if ch.isspace():
            anterior = None
            continue
        if (anterior and abs((anterior[1] + anterior[3]) / 2 - (topo + base) / 2) < .3 * (base - topo)
                and -0.2 * em < x0 - anterior[2] < 0.22 * em):
            anterior[2] = x1
            anterior[4] += ch
        else:
            anterior = [x0, topo, x1, base, ch]
            ws.append(anterior)
    return ws


def alinhar(ws):
    """Linhas do quadro, com cada palavra na coluna em que está na página (como em scripts/estados/ma_orcamento_2019.py)."""
    linhas = []
    for a, b, c, e, w in sorted(ws, key=lambda t: ((t[1] + t[3]) / 2, t[0])):
        for linha in reversed(linhas[-6:]):
            if abs(linha[0] - (b + e) / 2) < .35 * max(e - b, linha[1]):
                linha[2].append((a, c, w))
                break
        else:
            linhas.append([(b + e) / 2, e - b, [(a, c, w)]])
    larguras = [(c - a) / len(w) for a, b, c, e, w in ws if len(w) > 3] or [(c - a) / len(w) for a, b, c, e, w in ws]
    largura = statistics.median(larguras) * .92
    x0, saida, anterior = min(w[0] for w in ws), [], None
    for meio, altura, itens in sorted(linhas):
        s, fim = "", None
        for a, c, w in sorted(itens):
            s += " " if s and a - fim < .6 * altura else " " * max(round((a - x0) / largura) - len(s), 2 if s else 0)
            s, fim = s + w, c
        if anterior is not None and meio - anterior > 2.1 * altura:
            saida.append("")
        saida.append(s.rstrip())
        anterior = meio
    return saida


def quadro(caminho, numero):
    """Linhas do anexo do decreto `numero` (ex. "34.541/2021"), ou (None, motivo)."""
    doc = pymupdf.open(caminho)
    achados = [(pg, r) for pg in doc for r in pg.search_for(numero)
               if "ANEXO" in pg.get_textbox(pymupdf.Rect(0, r.y0 - 1, pg.rect.width, r.y1 + 1)).upper()]
    if len(achados) != 1:
        return None, f"título do anexo achado {len(achados)} vezes"
    pg, r = achados[0]
    meio = pg.rect.width / 2
    x0, x1 = (0, meio) if (r.x0 + r.x1) / 2 < meio else (meio, pg.rect.width)
    fim = pg.rect.height - 25
    for bloco in pg.get_text("dict")["blocks"]:
        for linha in bloco.get("lines", []):
            span, bb = linha["spans"][0], pymupdf.Rect(linha["bbox"])
            texto = "".join(s["text"] for s in linha["spans"]).strip()
            if (r.y1 + 4 < bb.y0 < fim and x0 <= (bb.x0 + bb.x1) / 2 <= x1 and "Bold" in span["font"] and "DIN" in span["font"]
                    and TITULO_SEGUINTE.match(texto)):
                fim = bb.y0 - 2
    cs = [c for c in caracteres(caminho, pg.number) if x0 <= (c[0] + c[2]) / 2 <= x1 and r.y1 + 1 <= (c[1] + c[3]) / 2 <= fim]
    if not cs:
        return None, "anexo sem caracteres"
    duvidosos = sum(c[6] for c in cs)
    if duvidosos:
        return None, f"{duvidosos} glifos sem reconhecimento seguro"
    linhas = alinhar(palavras(cs))
    totais = [i for i, ln in enumerate(linhas) if "TOTAL GERAL" in ln]
    if not totais:
        return None, "anexo sem TOTAL GERAL"
    linhas = linhas[:totais[-1] + 1]
    recuo = min(len(ln) - len(ln.lstrip()) for ln in linhas if ln.strip())
    return [ln[recuo:] for ln in linhas], None


def reescrever(texto, pdfs):
    """Documento com o anexo legível, ou (None, motivo)."""
    meta, corpo = texto.split("\n---\n", 1)
    paragrafos = corpo.split("\n\n")
    ilegiveis = [i for i, p in enumerate(paragrafos) if ILEGIVEL in p]
    if len(ilegiveis) != 1 or not paragrafos[ilegiveis[0]].startswith("ANEXO AO DECRETO Nº "):
        return None, "texto ilegível fora de um único parágrafo de anexo"
    i = ilegiveis[0]
    titulo = re.match(r"ANEXO AO DECRETO Nº ([\d.]+/\d{4})", paragrafos[i])
    sha_pdf = re.search(r'^sha256_pdf: "([0-9a-f]{64})"', meta, re.M)
    if not titulo or not sha_pdf or sha_pdf[1] not in pdfs:
        return None, "sem número do anexo ou sem o PDF"
    linhas, motivo = quadro(pdfs[sha_pdf[1]], titulo[1])
    if motivo:
        return None, motivo
    novo = "\n".join(linhas).lower()
    prosa = [w for w in re.findall(r"\b[a-zà-ú]{4,}\b", paragrafos[i].replace(ILEGIVEL, " ")) if w not in novo]
    if len(prosa) > 3 or i != len(paragrafos) - 1 and any(p.strip() for p in paragrafos[i + 1:]):
        return None, "o parágrafo ilegível traz texto além do anexo"
    paragrafos[i] = "\n\n".join([titulo[0], NOTA, "```text\n" + "\n".join(linhas) + "\n```"])
    corpo = "\n\n".join(paragrafos).rstrip("\n") + "\n"
    texto_novo = re.sub(r"^\n?# [^\n]*\n\n", "", corpo)
    meta = re.sub(r'^sha256_texto: "[0-9a-f]{64}"', 'sha256_texto: "%s"' % hashlib.sha256(texto_novo.encode()).hexdigest(), meta, flags=re.M)
    return meta + "\n---\n" + corpo, None


def main():
    pasta, atos = sys.argv[1], sys.argv[2:]
    pdfs = {}
    for nome in sorted(os.listdir(pasta)):
        with open(os.path.join(pasta, nome), "rb") as f:
            pdfs[hashlib.sha256(f.read()).hexdigest()] = os.path.join(pasta, nome)
    gravados, recusados = set(), {}
    for ato in atos:
        with open(os.path.join(RAIZ, ato), encoding="utf-8") as f:
            novo, motivo = reescrever(f.read(), pdfs)
        if motivo:
            recusados[ato] = motivo
            continue
        with open(os.path.join(RAIZ, ato), "w", encoding="utf-8") as f:
            f.write(novo)
        gravados.add(ato)
    for registro in sorted({pendencias_integralidade.fatia(a) for a in gravados}):
        with open(os.path.join(RAIZ, registro), encoding="utf-8") as f:
            dados = json.load(f)
        dados["pendentes"] = [p for p in dados["pendentes"] if p["path"] not in gravados]
        with open(os.path.join(RAIZ, registro), "w", encoding="utf-8") as f:
            f.write(pendencias_integralidade.formatar(dados))
    print(json.dumps({"gravados": len(gravados), "recusados": recusados}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
