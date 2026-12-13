"""Texto de PDF em duas colunas, na ordem de leitura.

`pdftotext -layout` copia a página linha a linha: no diário oficial em duas colunas, a linha sai com a metade da esquerda e a
metade da direita, e os dois atos (ou os dois artigos) se intercalam no texto. Este módulo acha a calha, a faixa vertical sem
palavras perto do meio da página, e extrai cada lado por vez; a linha que atravessa a calha separa uma zona da outra.

- `zonas` serve a qualquer PDF: só aceita prosa, com as duas margens alinhadas à calha, para não partir tabelas nem o quadro de
  assinaturas;
- `zonas_de_diario` serve ao PDF que se sabe ser recorte de um diário em duas colunas: basta a faixa livre abaixo do cabeçalho.

As palavras e as posições vêm de `pdftotext -bbox`. O OCR de PDF digitalizado tem a sua própria leitura (comum.detectar_colunas).
"""
import html
import re
import subprocess

ALTURA_MINIMA = 230  # da zona em duas colunas, em pontos
TEXTO_MINIMO = 150  # do primeiro ao último traço da coluna mais comprida
LINHAS_MINIMAS = 8  # de cada lado
DESVIO = 15  # o quanto a calha pode variar entre as páginas do documento
FOLGA_DA_MARGEM = 22
CABECALHO_DO_DIARIO = 200
VAOS_DE_PROSA, VAOS_DE_QUADRO = .2, .6  # ver com_vao
ASSIMETRIA = .06  # o quanto a largura das duas colunas pode diferir, em relação à do texto
PALAVRA = re.compile(r"[^\W\d_]{2,}")


def ler_caixas(saida):
    """A saída de `pdftotext -bbox`: por página, (largura, altura, [(x0, y0, x1, y1, palavra)])."""
    paginas = []
    for pg in re.split("<page ", saida)[1:]:
        largura, altura = map(float, re.match(r'width="([\d.]+)" height="([\d.]+)"', pg).groups())
        achadas = re.findall(r'<word xMin="([-\d.]+)" yMin="([-\d.]+)" xMax="([-\d.]+)" yMax="([-\d.]+)">(.*?)</word>', pg)
        paginas.append((largura, altura, [(*map(float, c[:4]), html.unescape(c[4])) for c in achadas]))
    return paginas


def linhas(palavras):
    """As palavras reunidas em linhas: [x0, y0, x1, y1, altura do meio da primeira palavra]."""
    saida = []
    for x0, y0, x1, y1, *_ in sorted(palavras, key=lambda p: (p[1] + p[3]) / 2):
        meio = (y0 + y1) / 2
        if saida and meio - saida[-1][4] < 0.5 * (y1 - y0):
            ln = saida[-1]
            ln[:4] = min(ln[0], x0), min(ln[1], y0), max(ln[2], x1), max(ln[3], y1)
        else:
            saida.append([x0, y0, x1, y1, meio])
    return saida


def com_vao(palavras):
    """Que parte das linhas tem um vão de mais de duas alturas de letra entre palavras vizinhas, como as de uma tabela."""
    fileiras = []
    for p in sorted(palavras, key=lambda p: (p[1] + p[3]) / 2):
        meio = (p[1] + p[3]) / 2
        if fileiras and meio - fileiras[-1][0] < 0.5 * (p[3] - p[1]):
            fileiras[-1][1].append(p)
        else:
            fileiras.append((meio, [p]))
    com = 0
    for _, f in fileiras:
        f.sort()
        com += any(b[0] - a[2] > 2 * (a[3] - a[1]) for a, b in zip(f, f[1:]))
    return com / len(fileiras)


def _duas_colunas(palavras, calha):
    """A parte das linhas com vão, se as palavras da zona são prosa em duas colunas de mesma largura, com as linhas da
    esquerda encostadas na calha e as da direita começando na mesma margem; senão, None."""
    esquerda, direita = linhas([p for p in palavras if p[2] <= calha]), linhas([p for p in palavras if p[0] >= calha])
    if min(len(esquerda), len(direita)) < LINHAS_MINIMAS or max(c[-1][3] - c[0][1] for c in (esquerda, direita)) < TEXTO_MINIMO:
        return None
    fim = sorted(ln[2] for ln in esquerda)[int(len(esquerda) * .9)]
    comeco = sorted(ln[0] for ln in direita)[int(len(direita) * .1)]
    encostam = sum(ln[2] >= fim - FOLGA_DA_MARGEM for ln in esquerda) / len(esquerda)
    alinham = max(sum(m <= ln[0] <= m + FOLGA_DA_MARGEM for ln in direita) for m in {ln[0] for ln in direita}) / len(direita)
    cheia_e = sum(ln[2] - ln[0] for ln in esquerda) / len(esquerda) / (fim - min(ln[0] for ln in esquerda) + 1)
    cheia_d = sum(ln[2] - ln[0] for ln in direita) / len(direita) / (max(ln[2] for ln in direita) - comeco + 1)
    por_linha = len(palavras) / (len(esquerda) + len(direita))
    de_letras = sum(bool(PALAVRA.search(p[4])) for p in palavras) / len(palavras)
    inicio, termino = min(ln[0] for ln in esquerda), max(ln[2] for ln in direita)
    if abs((fim - inicio) - (termino - comeco)) > ASSIMETRIA * (termino - inicio):
        return None
    serve = (comeco - fim <= 70 and min(encostam, alinham) >= .4 and min(cheia_e, cheia_d) >= .5
            and por_linha >= 3.5 and de_letras >= .6)
    vaos = max(com_vao([p for p in palavras if p[2] <= calha]), com_vao([p for p in palavras if p[0] >= calha]))
    return vaos if serve and vaos <= VAOS_DE_QUADRO else None


def sem_marca_dagua(altura, palavras):
    """As palavras sem as da marca-d'água ("SEM VALOR LEGAL" atravessado na página), que a extração dá em pedaços
    muito mais altos que o texto. O título do diário, no alto da página, fica."""
    if not palavras:
        return palavras
    comum = sorted(p[3] - p[1] for p in palavras)[len(palavras) // 2]
    return [p for p in palavras if p[3] - p[1] <= 3 * comum or p[1] < .15 * altura]


def _calhas_da_pagina(largura, altura, palavras, folga=3):
    """{x da calha: [(y inicial, y final, linhas com vão) de cada zona em duas colunas]}."""
    saida, palavras = {}, sem_marca_dagua(altura, palavras)
    for x in range(int(largura * .42), int(largura * .58)):
        zonas_, y = [], 0
        for a, b in sorted((p[1], p[3]) for p in palavras if p[0] < x + folga and p[2] > x - folga) + [(altura, altura)]:
            if a - y > ALTURA_MINIMA:
                vaos = _duas_colunas([p for p in palavras if p[1] >= y - 1 and p[3] <= a + 1], x)
                if vaos is not None:
                    zonas_.append((y, a, vaos))
            y = max(y, b)
        if zonas_:
            saida[x] = zonas_
    return saida


def zonas(paginas):
    """Por página, (x da calha, zonas em duas colunas) ou (None, []). A calha é do documento: cada página fica com a posição
    válida mais próxima da que serve à maior altura somada. A zona com muitos vãos pode ser um quadro no meio do diário ou a
    tabela de um texto em uma coluna: só vale se o documento tem outra zona, de prosa, com a mesma calha."""
    def altura(z):
        return sum(b - a for a, b, _ in z)
    por_pagina = [_calhas_da_pagina(*p) for p in paginas]
    total = {}
    for calhas in por_pagina:
        for x, z in calhas.items():
            total[x] = total.get(x, 0) + altura(z)
    if not total:
        return [(None, [])] * len(paginas)
    melhores = sorted(x for x in total if total[x] >= .98 * max(total.values()))
    alvo = melhores[len(melhores) // 2]
    if not any(v <= VAOS_DE_PROSA for calhas in por_pagina for x, z in calhas.items() if abs(x - alvo) <= DESVIO for *_, v in z):
        return [(None, [])] * len(paginas)
    saida = []
    for calhas in por_pagina:
        perto = {x: altura(z) for x, z in calhas.items() if abs(x - alvo) <= DESVIO}
        if not perto:
            saida.append((None, []))
            continue
        x = min((x for x in perto if perto[x] >= .98 * max(perto.values())), key=lambda x: abs(x - alvo))
        saida.append((x, [(a, b) for a, b, _ in calhas[x]]))
    return saida


def zonas_de_diario(paginas, faixa=6):
    """Como `zonas`, para o recorte de diário: a maior faixa livre (de ao menos `faixa` pontos) perto do meio, do fim do
    cabeçalho ao pé da página."""
    saida = []
    for largura, altura, palavras in paginas:
        melhor, palavras = None, sem_marca_dagua(altura, palavras)
        for a in range(int(largura * .45), int(largura * .55) - faixa):
            y = max((p[3] for p in palavras if p[0] < a + faixa and p[2] > a), default=0)
            if y > CABECALHO_DO_DIARIO:
                continue
            corpo = [p for p in palavras if p[1] >= y - 1]
            if min(len(linhas([p for p in corpo if p[2] <= a])), len(linhas([p for p in corpo if p[0] >= a + faixa]))) < LINHAS_MINIMAS:
                continue
            b = a + faixa
            while b < largura * .6 and not any(p[0] < b + 1 and p[2] > b for p in corpo):
                b += 1
            if melhor is None or b - a > melhor[2]:
                melhor = ((a + b) // 2, y, b - a)
        saida.append((melhor[0], [(melhor[1] + .5, altura)]) if melhor else (None, []))
    return saida


def recortes(largura, altura, calha, zonas_da_pagina):
    """Os retângulos (x, y, largura, altura) da página na ordem de leitura."""
    if not zonas_da_pagina:
        return [(0, 0, largura + 1, altura + 1)]
    saida, y = [], 0
    for a, b in [*zonas_da_pagina, (altura, altura)]:
        if a - y > 1:
            saida.append((0, y, largura + 1, a - y))
        if b > a:
            saida += [(0, a, calha, b - a), (calha, a, largura - calha + 1, b - a)]
        y = b
    return saida


def _pdftotext(*args):
    return subprocess.run(["pdftotext", "-q", "-enc", "UTF-8", *args, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def texto(pdf, diario=False):
    """(o texto do arquivo, com \\f entre as páginas; quantas páginas foram lidas coluna a coluna)."""
    paginas = ler_caixas(_pdftotext("-bbox", str(pdf)))
    saida, em_colunas = [], 0
    for n, (pagina, (calha, z)) in enumerate(zip(paginas, (zonas_de_diario if diario else zonas)(paginas)), 1):
        em_colunas += bool(z)
        partes = []
        for recorte in recortes(*pagina[:2], calha, z):
            x, y, larg, alt = (str(int(v)) for v in recorte)
            partes.append(_pdftotext("-layout", "-f", str(n), "-l", str(n), "-x", x, "-y", y, "-W", larg, "-H", alt, str(pdf)).strip("\n\f"))
        saida.append("\n\n".join(p for p in partes if p.strip()))
    return "\f".join(saida), em_colunas


if __name__ == "__main__":
    import argparse
    import sys

    ap = argparse.ArgumentParser(description="Extrai o texto de um PDF em duas colunas na ordem de leitura.")
    ap.add_argument("pdf")
    ap.add_argument("--diario", action="store_true", help="o PDF é recorte de um diário em duas colunas")
    a = ap.parse_args()
    lido, quantas = texto(a.pdf, a.diario)
    print(lido)
    print(f"{quantas} páginas em duas colunas", file=sys.stderr)
