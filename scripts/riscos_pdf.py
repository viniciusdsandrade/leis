"""Marca com "~~" o texto que o PDF traz riscado.

A casa que compila a lei no próprio PDF risca a redação antiga e escreve a nova logo depois ("(Redação dada pela Lei n. 927,
de 05 de janeiro de 2006)"). O risco é um desenho, um retângulo fino sobre a linha, e o pdftotext não o lê: sem a marca, o
artigo substituído sairia igual ao vigente. Aqui os traços vêm do PDF passado para PostScript (pdftocairo -ps, um processo para
o arquivo todo), as palavras com a posição vêm do pdftotext -bbox, e as riscadas são achadas no Markdown pela ordem do texto."""
import html
import os
import re
import subprocess
import tempfile
from pathlib import Path

_N = r"(-?\d+(?:\.\d+)?)\s+"
# o cairo escreve o preenchimento já nas coordenadas da página, do alto para o pé, e o retângulo sempre com "re"; a linha pode
# vir com a sua própria transformação antes ("q 0.24 0 0 0.24 0 0 cm")
RETANGULO = re.compile(_N * 4 + r"re\s+f\*?(?=\s)")
LINHA = re.compile(r"(?:q\s+" + _N * 6 + r"cm\s+)?" + _N * 2 + r"m\s+" + _N * 2 + r"l\s+S(?=\s)")
PALAVRA = re.compile(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>')
# a altura do traço dentro da caixa da palavra, do alto para o pé: o risco fica perto do meio (0,47 a 0,55 nas leis de Manaus);
# o sublinhado, no pé (0,96); a borda da tabela, fora da caixa
ALTURA_DO_RISCO = (0.33, 0.78)
PEDACO = re.compile(r"[^\W_]+")


def _rodar(comando):
    r = subprocess.run(comando, capture_output=True, timeout=300)
    if r.returncode:
        raise RuntimeError(f"o {comando[0]} não leu o PDF: {r.stderr.decode('utf-8', 'replace')[:120]}")
    return r.stdout.decode("utf-8", "replace")


def tracos(postscript):
    """[(x0, y0, x1, y1)] dos retângulos cheios e das linhas retas de uma página do PostScript do cairo."""
    achados = []
    for x, y, largura, altura in RETANGULO.findall(postscript):
        x, y, largura, altura = float(x), float(y), float(largura), float(altura)
        achados.append((min(x, x + largura), min(y, y + altura), max(x, x + largura), max(y, y + altura)))
    for a, b, c, d, e, f, *pontos in LINHA.findall(postscript):
        a, b, c, d, e, f = map(float, (a, b, c, d, e, f)) if a else (1, 0, 0, 1, 0, 0)
        xs = [a * float(x) + c * float(y) + e for x, y in (pontos[:2], pontos[2:])]
        ys = [b * float(x) + d * float(y) + f for x, y in (pontos[:2], pontos[2:])]
        achados.append((min(xs), min(ys), max(xs), max(ys)))
    return achados


def horizontais(achados):
    """Os traços deitados e finos, com até 2 pontos de altura: o risco, o sublinhado e o fio da tabela."""
    return [(x0, x1, (y0 + y1) / 2) for x0, y0, x1, y1 in achados if y1 - y0 <= 2 and x1 - x0 >= 3]


def _em_linhas(palavras):
    """As palavras [(x0, y0, x1, y1, texto)] na ordem do pdftotext -layout: por linha, da esquerda para a direita."""
    linhas = []
    for p in sorted(palavras, key=lambda p: (p[1] + p[3]) / 2):
        meio = (p[1] + p[3]) / 2
        if linhas and linhas[-1][0][1] < meio < linhas[-1][0][3]:
            linhas[-1].append(p)
        else:
            linhas.append([p])
    return [p for linha in linhas for p in sorted(linha)]


def _riscada(palavra, tracos):
    x0, y0, x1, y1, _ = palavra
    alto, baixo = (y0 + parte * (y1 - y0) for parte in ALTURA_DO_RISCO)
    return sum(max(0, min(x1, b) - max(x0, a)) for a, b, y in tracos if alto < y < baixo) >= 0.6 * (x1 - x0)


def palavras_do_pdf(bruto):
    """[(palavra, se está riscada)] na ordem do texto, ou [] quando o PDF não tem nada riscado."""
    saida = []
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        Path(pdf).write_bytes(bruto)
        paginas = _rodar(["pdftotext", "-q", "-bbox", "-enc", "UTF-8", pdf, "-"]).split("<page ")[1:]
        desenhos = re.split(r"(?m)^%%Page: .*$", _rodar(["pdftocairo", "-ps", pdf, "-"]))[1:]
        if len(desenhos) != len(paginas):
            raise RuntimeError(f"o pdftocairo desenhou {len(desenhos)} das {len(paginas)} páginas")
        for pagina, desenho in zip(paginas, desenhos):
            palavras = [(float(a), float(b), float(c), float(d), html.unescape(texto)) for a, b, c, d, texto in PALAVRA.findall(pagina)]
            fios = horizontais(tracos(desenho))
            saida += [(p[4], _riscada(p, fios)) for p in _em_linhas(palavras)]
    return saida if any(risco and PEDACO.search(texto) for texto, risco in saida) else []


def _alinhar(a, b, janela=400):
    """{índice em b: índices em a} dos pedaços iguais, andando nas duas listas na mesma ordem. Dois pedaços de a valem um de b
    na palavra que o PDF quebrou com hífen. O número da página e o cabeçalho, que só o PDF tem, são pulados: a retomada é onde
    três pedaços seguidos (ou os que faltam) voltam a bater."""
    pares, i, j = {}, 0, 0
    while i < len(a) and j < len(b):
        partes = next((n for n in (1, 2) if "".join(a[i:i + n]) == b[j]), 0)
        if partes:
            pares[j] = range(i, i + partes)
            i, j = i + partes, j + 1
            continue
        for salto in range(1, janela):
            volta = next(((i + x, j + salto - x) for x in range(salto, -1, -1)
                          if i + x < len(a) and j + salto - x < len(b) and a[i + x:i + x + 3] == b[j + salto - x:j + salto - x + 3]), None)
            if volta:
                i, j = volta
                break
        else:
            return pares
    return pares


def _juntar_soltos(pares, a, b, janela=400):
    """Acrescenta a `pares` os pedaços que ficaram sem par porque a célula de várias linhas sai em outra ordem no Markdown: o
    mesmo pedaço, também sem par, a no máximo `janela` posições de onde a ordem do texto o põe."""
    usados, soltos = {i for indices in pares.values() for i in indices}, {}
    for i, pedaco in enumerate(a):
        if i not in usados:
            soltos.setdefault(pedaco, []).append(i)
    perto = 0
    for j, pedaco in enumerate(b):
        if j in pares:
            perto = pares[j][0]
            continue
        candidatos = soltos.get(pedaco, [])
        i = min(candidatos, key=lambda i: abs(i - perto), default=None)
        if i is not None and abs(i - perto) <= janela:
            candidatos.remove(i)
            pares[j] = range(i, i + 1)
    return pares


def _sem_cabecalho(pedacos, cabecalho):
    """Os [(pedaço, risco)] sem as repetições do cabeçalho da página, comparado sem os espaços."""
    saida, i = [], 0
    while i < len(pedacos):
        junto, j = "", i
        while cabecalho and j < len(pedacos) and len(junto) < len(cabecalho) and cabecalho.startswith(junto + pedacos[j][0]):
            junto += pedacos[j][0]
            j += 1
        if cabecalho and junto == cabecalho:
            i = j
        else:
            saida.append(pedacos[i])
            i += 1
    return saida


def _antes_do_trecho(corpo, fim, a):
    while a > fim and not corpo[a - 1].isspace() and corpo[a - 1] != "|":
        a -= 1
    return a


def riscar(corpo, palavras, cabecalho=""):
    """O corpo em Markdown com o texto riscado entre "~~", por parágrafo e por célula de tabela.

    `palavras`: as de palavras_do_pdf, dos mesmos PDF e texto; `cabecalho`: o da página, que o Markdown não tem, em minúsculas
    e sem espaços. RuntimeError quando mais de 2% dos pedaços riscados (e mais de
    dois) não são achados no corpo: o risco no lugar errado esconderia o texto vigente. A norma riscada por inteiro (a Lei 6.531/2015 de
    Natal, declarada inconstitucional) fica sem as marcas: nela o risco não distingue mais nada, e a situação vai no cabeçalho."""
    if not palavras:
        return corpo
    do_pdf = [(pedaco.lower(), risco) for texto, risco in palavras for pedaco in PEDACO.findall(texto)]
    do_pdf = _sem_cabecalho(do_pdf, cabecalho)
    if len(do_pdf) > 100 and sum(risco for _, risco in do_pdf) > 0.85 * len(do_pdf):
        return corpo
    no_corpo = list(PEDACO.finditer(corpo))
    listas = [p for p, _ in do_pdf], [m.group().lower() for m in no_corpo]
    pares = _juntar_soltos(_alinhar(*listas), *listas)
    riscados = sum(risco for _, risco in do_pdf)
    achados = sum(do_pdf[i][1] for indices in pares.values() for i in indices)
    if riscados - achados > max(2, 0.02 * riscados) or not achados:
        raise RuntimeError(f"só {achados} das {riscados} palavras riscadas no PDF foram achadas no texto convertido; conferir os riscos")
    marca = [do_pdf[pares[j][0]][1] if j in pares else None for j in range(len(no_corpo))]
    j = 0
    while j < len(marca):
        fim = next((x for x in range(j, len(marca)) if marca[x] is not None), len(marca))
        if fim > j:  # a palavra que o conversor mudou vale pela vizinhança; mais de duas seguidas, só com a prova do PDF
            marca[j:fim] = [fim - j <= 2 and (j == 0 or marca[j - 1]) and (fim == len(marca) or marca[fim])] * (fim - j)
        j = fim + 1
    if sum(marca) > riscados + max(2, 0.02 * riscados):
        raise RuntimeError(f"{sum(marca)} palavras sairiam riscadas, e o PDF risca {riscados}; conferir os riscos")
    trechos = []
    for m, risco in zip(no_corpo, marca):
        entre = corpo[trechos[-1][1]:m.start()] if trechos else ""
        if not risco:
            if trechos:
                trechos[-1][2] = True  # fechado
        elif trechos and not trechos[-1][2] and not re.search(r"\n\s*\n|\||\n#", entre):
            trechos[-1][1] = m.end()
        else:
            trechos.append([m.start(), m.end(), False])
    partes, fim = [], 0
    for a, b, _ in trechos:
        # a pontuação colada entra no risco: as aspas e o negrito de antes, o ponto e as aspas de depois
        while b < len(corpo) and not corpo[b].isspace() and corpo[b] != "|" and not corpo[b].isalnum():
            b += 1
        a = _antes_do_trecho(corpo, fim, a)
        negrito = re.search(r"\*\*[^\w\n]*$", corpo[fim:a])  # "**§ 1.º**": o sinal não é palavra, e o negrito começa nele
        if negrito and corpo[a:b].count("**") % 2:
            a = _antes_do_trecho(corpo, fim, a - len(negrito.group()))
        rotulo = re.search(r"\*\*(?:Art\.?|§|Parágrafo) *$", corpo[fim:a])  # riscado só a partir do número do artigo
        if rotulo and corpo[a:b].count("**") % 2:
            a -= len(rotulo.group())
        dentro = corpo[a:b]
        if dentro.count("**") % 2:
            raise RuntimeError(f"o risco começa ou termina no meio do negrito (\"{dentro[:60]}\"); conferir")
        partes += [corpo[fim:a], "~~", dentro, "~~"]
        fim = b
    return "".join(partes) + corpo[fim:]
