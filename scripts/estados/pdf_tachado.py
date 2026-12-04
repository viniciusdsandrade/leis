"""PDF de texto corrido -> Markdown, com o trecho riscado entre ~~ ~~ e o negrito entre **.

O riscado do PDF é um traço desenhado por cima das letras, que o pdftotext não vê: o texto revogado sai como se valesse. Aqui
quem o acha é o texto estruturado do MuPDF (mutool draw -F stext -O collect-styles). Serve a texto em uma coluna, com as linhas
do parágrafo justificadas; linhas lado a lado (tabelas) saem em uma só, com as células separadas por " | "."""
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

RISCADO, NEGRITO = 1, 8  # bits de flags de cada letra
PASSO = 1.45  # distância entre o topo de duas linhas, em corpos de letra, a partir da qual há parágrafo novo
MARCA = re.compile(r"""[\W_]*(?:Art(?:igo)?\b\.?\s*\d|§|Par[áa]grafo\s+[úu]nico|[IVXLC]+\s*(?:-\s*[A-Z]\b\s*)?[-–—.)]|[a-z]{1,2}\)|\d{1,3}(?:\.\d+)*\s*[-–.)]
                       |T[ÍI]TULO\b|CAP[ÍI]TULO\b|SE[ÇC][ÃA]O\b|SUBSE[ÇC][ÃA]O\b|LIVRO\b|ANEXO\b|Se[çc][ãa]o\b|Subse[çc][ãa]o\b|Cap[íi]tulo\b)""", re.X)
FIM = re.compile(r"[.;:!?)”\"]\s*$")


def estruturado(pdf):
    """O XML do texto estruturado de um arquivo PDF."""
    binario = shutil.which("mutool") or "/opt/homebrew/bin/mutool"
    return subprocess.run([binario, "draw", "-F", "stext", "-O", "collect-styles", pdf], capture_output=True, check=True, timeout=300).stdout


def _linhas(pagina):
    """As linhas com texto, de cima para baixo: [topo, base, esquerda, direita, corpo da letra, [(letra, riscada, negrita)]]."""
    saida = []
    for linha in pagina.iter("line"):
        letras, corpo = [], 0.0
        for fonte in linha.iter("font"):
            corpo = max(corpo, float(fonte.get("size") or 0))
            forte = "bold" in (fonte.get("name") or "").lower()
            for c in fonte.iter("char"):
                estilo = int(c.get("flags") or 0)
                letras.append((c.get("c"), bool(estilo & RISCADO), forte or bool(estilo & NEGRITO)))
        if not "".join(c for c, _, _ in letras).strip():
            continue
        x0, y0, x1, y1 = (float(v) for v in linha.get("bbox").split())
        if saida and abs(saida[-1][1] - y1) < 3:  # a mesma linha, em outra coluna ou depois de um espaço largo
            anterior = saida[-1]
            longe, numeral = x0 - anterior[3] > 18 or x0 < anterior[2], len(_texto(anterior[5]).strip()) < 9 and MARCA.match(_texto(anterior[5]).strip())
            separador = " | " if longe and not numeral else " "
            if x0 < anterior[2]:
                anterior[5] = letras + [(c, False, False) for c in separador] + anterior[5]
            else:
                anterior[5] += [(c, False, False) for c in separador] + letras
            anterior[0], anterior[2], anterior[3] = min(anterior[0], y0), min(anterior[2], x0), max(anterior[3], x1)
            continue
        saida.append([y0, y1, x0, x1, corpo or y1 - y0, letras])
    return saida


def _texto(letras):
    return "".join(c for c, _, _ in letras)


def _marcar(letras):
    """Markdown de um parágrafo: o negrito e o riscado por palavras inteiras, sem espaço junto da marca."""
    palavras, atual = [], []
    for letra in letras:
        if letra[0] == "\xad":  # hífen de separação de sílabas, que o PDF guarda e não mostra
            continue
        if letra[0].isspace() or letra[0] == "\xa0":
            if atual:
                palavras.append(atual)
            atual = []
        else:
            atual.append(letra)
    if atual:
        palavras.append(atual)
    trechos = []
    for palavra in palavras:
        pedacos = []
        for c, riscada, forte in palavra:
            if pedacos and pedacos[-1][1:] == [riscada, forte]:
                pedacos[-1][0] += c
            else:
                pedacos.append([c, riscada, forte])
        trechos.append(pedacos)
    saida = []  # [texto, riscado, forte]: junta as palavras vizinhas de mesmo estilo
    for i, pedacos in enumerate(trechos):
        for j, (t, riscado, forte) in enumerate(pedacos):
            espaco = " " if i and not j else ""
            if saida and saida[-1][1:] == [riscado, forte]:
                saida[-1][0] += espaco + t
            else:
                saida.append([espaco + t, riscado, forte])
    texto = ""
    for t, riscado, forte in saida:
        espaco, miolo = (" ", t[1:]) if t.startswith(" ") else ("", t)
        miolo = re.sub(r"([*~\\`])", r"\\\1", miolo)
        marcado = f"**{miolo}**" if forte else miolo
        texto += espaco + (f"~~{marcado}~~" if riscado else marcado)
    return texto.replace("~~ ~~", " ").replace("** **", " ")


def converter(xml):
    """Markdown do texto estruturado: um parágrafo por bloco de linhas."""
    paragrafos, atual, anterior = [], [], None
    for n, pagina in enumerate(ET.fromstring(xml).iter("page")):
        linhas = _linhas(pagina)
        if not linhas:
            continue
        esquerda = min(x[2] for x in linhas)
        direita = max(x[3] for x in linhas)
        for k, linha in enumerate(linhas):
            topo, _, x0, x1, corpo, letras = linha
            texto = _texto(letras).strip()
            novo = anterior is None
            if not novo:
                antes = _texto(anterior[5]).strip()
                curta = anterior[3] < direita - 5 * corpo
                fecha, abre = bool(FIM.search(antes)), bool(MARCA.match(texto))
                if k and topo - anterior[0] > PASSO * max(corpo, anterior[4]):
                    novo = True
                elif x0 > esquerda + 2.5 * corpo:  # recuo da primeira linha, ou título centrado
                    novo = not (k and abs(x0 - anterior[2]) < 2 and not curta and not abre)
                elif abre and (fecha or curta):
                    novo = True
                elif curta:
                    novo = fecha or not texto[:1].islower()
                elif anterior[2] > esquerda + 2.5 * corpo and anterior[3] < direita - 2.5 * corpo:  # o título centrado acaba
                    novo = True
            if novo and atual:
                paragrafos.append(atual)
                atual = []
            hifen = (len(atual) > 1 and atual[-1][0] == "-" and atual[-2][0].islower() and letras[:1] and letras[0][0].isalpha()
                     and (k == 0 or topo > anterior[0] + corpo / 2))
            if atual and not hifen:  # a palavra composta partida no fim da linha ("Vice-" / "Presidente") fica inteira
                atual.append((" ", False, False))
            atual += letras
            anterior = linha
    if atual:
        paragrafos.append(atual)
    return "\n\n".join(x for x in map(_marcar, paragrafos) if x)
