#!/usr/bin/env python3
"""Rio Grande do Norte: a lei recortada da página do Diário Oficial.

De 1995 a 1999 o PDF de cada lei no site da Assembleia é a página inteira do Diário Oficial, em três colunas e com várias leis. O texto corrido
desse PDF mistura as colunas. Aqui as palavras são lidas pela posição: as calhas entre as colunas são as faixas verticais que quase nenhuma linha
atravessa, os parágrafos saem do recuo e da linha que não chega à margem, e a lei vai da própria epígrafe até o ato seguinte.

A lei que não se prova fica com o texto que tinha e ganha um aviso no alto. Só sai o recorte que se prova: uma epígrafe só com o número da lei, a fórmula ou um artigo, o fecho e as palavras da ementa da listagem.

Na página escaneada, as linhas vêm da leitura dupla do Vision (ocr.swift --dupla): a página inteira em duas resoluções e, por fim, cada coluna
recortada da imagem, porque na página de três colunas o Vision pula linhas. Fica a leitura com mais palavras conhecidas.

    python3 -I scripts/estados/rn_diario.py <pasta dos PDFs> [--vocabulario ARQ] [--saida PASTA | --gravar]
    cada PDF tem o nome do arquivo da norma; as leituras do Vision ficam na pasta ocr/, ao lado
"""
import argparse
import collections
import datetime as dt
import difflib
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
import unicodedata
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import comum  # noqa: E402
import leiaute_ocr  # noqa: E402
import leitura_dupla  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

MAIOR_LETRA = 13.5   # pontos: acima disso é o nome do jornal ou o título da seção
MENOR_CALHA = 5
MAIS_PAGINAS = 12
LINHAS_DA_COLUNA = 8
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
ATO = re.compile(r"(?i)^[^\w]*(lei(?:\s+complementar|\s+promulgada)?|decreto(?:\s+legislativo)?|resolu[çc][ãa]o|portaria|emenda\s+constitucional|mensagem|ato|edital|extrato|aviso|"
                 r"raz[õo]es\s+d[eo]\s+veto|errata|termo|contrato|despacho|conv[êe]nio)(?:\s*n|\b)[\s:.,_-]*(?:[nae]?\s*[.ºo°ª®\"'*_:-]*\s*)*(\d{1,3}(?:[.,\s]\s?\d{3})+|\d+)?")
EPIGRAFE = re.compile(r"(?i)^\W*(?:lei|decreto)\s*(?:complementar)?\s*n?\S{0,3}\s?\d{1,2}\.\d{3}\W.{0,30}\d{4}\W*$")
RUIDO = [(re.compile(p), c) for p, c in (
    (r"^\W*(?:LEI|[IL][BE]I|2EI|LIN?|RT|I)\s?[NHM][O0ºeª°®.:\"'_]*\s*(?=\d\.\d{3})", "LEI Nº "), (r"(?<=\d)-(?=\d{3}\b)", "."),
    (r"^\W*(?:Ar[tilr]?|[dr]?rt?|Ап|An)[.,;:]*\s?(?=[\dIl]{1,2}\s?[ºª°\"'’.,]|\d{1,2} )", "Art. "), (r"^(Art\. )[Il](?=\s?[ºª°\"'’.,])", r"\g<1>1"),
    (r"^(Art\. \d{1,2})\s?[ª\"'’,]+\.?", r"\1º"))]
SECAO = re.compile(r"^(?:PODER\s+(?:EXECUTIVO|LEGISLATIVO|JUDICI[ÁA]RIO)|SECRETARIA\s+D|GABINETE\s+|PROCURADORIA|TRIBUNAL|MINIST[ÉE]RIO|ASSEMBL[ÉE]IA\s+LEGISLATIVA\s*$|POL[ÍI]CIA\s+MILITAR|DEPARTAMENTO|FUNDA[ÇC][ÃA]O|INSTITUTO|COMPANHIA|PREFEITURA|LICITA)")
FECHO = re.compile(r"(?i)pal[áa]cio\b.{0,60}\bnatal\b.{0,60}\d{4}|\bda rep[úu]blica\b")
FORMULA = re.compile(r"(?i)fa[çc]o\s+saber|decreta|promulg|sanciono")
PENDENTE = re.compile(r"(?:[^;,]\s(?:e|ou)|\b(?:d[aeo]s?|n[ao]s?|em|que|com|para|por|pel[ao]s?|ao?s?|à|os?|sua|seu)|\bNatal,)$")
ROTULO = re.compile(r"(?i)^\W*(?:art\b|§|par[áa]grafo|[IVXL]+\s*[-–)]|[a-z]\))")
OUTRO_COMECA = re.compile(r"(?i)^\W*(?:republicad|processo\b|o governador do estado|grande do norte, no uso|resolve\b|reconhece como|dispõe sobre|\S{1,4}\s?n\S{0,3}\s*\d{1,2}[.,]\d{3}\b)|^\*")
COMECO_DA_EMENTA = re.compile(r"(?i)^\W*(?:reconhece|disp[õo]e|altera|autoriza|institui|cria|abre|modifica|concede|d[áa] nova|revoga|fixa|estabelece|declara|acrescenta|denomina|transforma|regulamenta|torna|proíbe|obriga|considera)\b")
CLITICO = re.compile(r"^(?:lo|la|los|las|se|lhe|lhes|me|nos|vos|o|a|os|as|á|ão)\b", re.I)


def palavras_do_pdf(pdf):
    """[(largura da página, [(x0, y0, x1, y1, texto), ...]), ...]"""
    bruto = subprocess.run(["pdftotext", "-bbox-layout", "-enc", "UTF-8", pdf, "-"], check=True, capture_output=True).stdout
    raiz, ns = ET.fromstring(re.sub(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]", b"", bruto)), "{http://www.w3.org/1999/xhtml}"
    return [(float(p.get("width")), [tuple(float(w.get(k)) for k in ("xMin", "yMin", "xMax", "yMax")) + (w.text or "",) for w in p.iter(ns + "word") if (w.text or "").strip()])
            for p in raiz.iter(ns + "page")]


def copia_da_leitura(pdf, marca, ler):
    """A leitura do Vision guardada em ocr/, ao lado da pasta dos PDFs; feita na primeira vez."""
    copia = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(pdf))), "ocr", os.path.basename(pdf)[:-4] + marca + ".json")
    if not os.path.exists(copia):
        lido = ler()
        os.makedirs(os.path.dirname(copia), exist_ok=True)
        with open(copia + ".tmp", "w", encoding="utf-8") as f:
            json.dump(lido, f, ensure_ascii=False)
        os.replace(copia + ".tmp", copia)
    with open(copia, encoding="utf-8") as f:
        return json.load(f)


def em_pontos(pagina, largura, altura, vocabulario):
    """As linhas da leitura dupla de uma página, ou de um recorte dela, nas medidas do PDF e com a folha torta no escâner endireitada."""
    caixas = leitura_dupla.fundir(leitura_dupla.de_pe(pagina), vocabulario)[0] if pagina else []
    longas = [c for c in caixas if c.largura > .15]
    giro = statistics.median(c.inclinacao * altura / (c.largura * largura) for c in longas) if longas else 0
    saida = []
    for c in caixas:
        if c.altura > 1.5 * c.largura and len(c.texto) > 2:
            continue
        x, y = (c.x + c.largura / 2) * largura, (c.y + c.altura / 2) * altura
        x, y = x + y * giro, y - x * giro
        saida.append((x - c.largura * largura / 2, y - c.letra * altura / 2, x + c.largura * largura / 2, y + c.letra * altura / 2, c.texto))
    return saida


def medidas_do_pdf(pdf):
    return [tuple(map(float, m)) for m in re.findall(r"size:\s+([\d.]+) x ([\d.]+)", subprocess.run(
        ["pdfinfo", "-l", "999", pdf], capture_output=True, text=True, errors="replace").stdout)]


def linhas_lidas_da_imagem(pdf, vocabulario, dpi=None):
    """O mesmo das páginas escaneadas, com a linha que o Vision leu no lugar da palavra."""
    def ler():
        with open(pdf, "rb") as f:
            return comum.ocr_dupla(f.read(), dpi)
    paginas = copia_da_leitura(pdf, f"@{dpi}" if dpi else "", ler)
    return [(largura, em_pontos(pagina, largura, altura, vocabulario)) for (largura, altura), pagina in zip(medidas_do_pdf(pdf), paginas)]


def colunas_da_pagina(linhas_da_pagina, largura):
    """[(x0, x1)] das colunas, pelas zonas com muitas linhas."""
    zs = [(min(c[0] for c in z), max(c[2] for c in z)) for z in zonas([w for w in linhas_da_pagina if w[3] - w[1] <= MAIOR_LETRA], largura) if len(z) >= 15]
    colunas = []
    for a, b in sorted(zs, key=lambda z: z[1] - z[0]):
        if all(min(b, d) - max(a, c) < .3 * (b - a) for c, d in colunas):
            colunas.append((a, b))
    # a margem direita engana, porque é a da linha mais longa que se leu: o corte vai até junto da coluna seguinte
    esquerdas = sorted(a for a, _ in colunas)
    maior = max((b - a for a, b in colunas), default=0)
    return [(a - 4, min(largura, seguinte - 3 if seguinte else a + maior + 12)) for a, seguinte in zip(esquerdas, [*esquerdas[1:], None])]


def linhas_lidas_por_coluna(pdf, vocabulario):
    """Cada coluna recortada da imagem e lida à parte: na página de três colunas inteira, o Vision pula linhas."""
    medidas = medidas_do_pdf(pdf)
    base = linhas_lidas_da_imagem(pdf, vocabulario)

    def ler():
        paginas = []
        with tempfile.TemporaryDirectory() as tmp:
            for k, (largura, linhas_da_pagina) in enumerate(base, 1):
                recortes = []
                for a, b in colunas_da_pagina(linhas_da_pagina, largura):
                    a = max(0, a)
                    raiz, escala = os.path.join(tmp, f"{k}-{int(a)}"), 300 / 72
                    subprocess.run(["pdftoppm", "-r", "300", "-f", str(k), "-l", str(k), "-x", str(int(a * escala)), "-y", "0", "-W", str(int((b - a) * escala)),
                                    "-H", str(int(medidas[k - 1][1] * escala)), "-png", "-singlefile", pdf, raiz], check=True, capture_output=True)
                    lido = comum._servidor_ocr.ler(raiz + ".png", "--dupla", 600)
                    if not lido or lido[1]:
                        raise RuntimeError(f"leitura da coluna: {lido and lido[1]}")
                    recortes.append([a, b, json.loads(lido[0].splitlines()[0])])
                paginas.append(recortes)
        return paginas
    saida = []
    for (largura, altura), recortes in zip(medidas, copia_da_leitura(pdf, "@col", ler)):
        for a, b, pagina in recortes:
            saida.append((b - a, em_pontos(pagina, b - a, altura, vocabulario)))  # cada coluna vale por uma página
    return saida


def calhas(palavras, largura):
    """O meio de cada faixa vertical que quase nenhuma linha do corpo atravessa, da esquerda para a direita."""
    miudas = [w for w in palavras if w[3] - w[1] <= MAIOR_LETRA]
    if len(miudas) < 40:
        return []
    cobre = [0] * (int(largura) + 2)
    for x0, _, x1, _, _ in miudas:
        for x in range(max(0, int(x0)), min(len(cobre), int(x1) + 1)):
            cobre[x] += 1
    e, d = min(w[0] for w in miudas), max(w[2] for w in miudas)
    teto = max(2, .036 * len({round(w[1]) for w in miudas}))
    saida, ini = [], None
    for x in range(int(e), int(d) + 2):
        if cobre[x] <= teto:
            ini = x if ini is None else ini
        elif ini is not None:
            if x - ini >= MENOR_CALHA and e + 60 < ini and x < d - 60:
                saida.append((ini + x) / 2)
            ini = None
    return saida


def zonas(caixas, largura):
    """As caixas da página escaneada separadas em colunas, na ordem de leitura.

    A calha não atravessa a página inteira: o cabeçalho e o quadro de preços do jornal ficam no meio dela. Vale a vertical que, num trecho
    da página, deixa mais linhas inteiras de cada lado. O que está acima, à esquerda, à direita e abaixo desse trecho é separado de novo."""
    if len(caixas) < 2 * LINHAS_DA_COLUNA:
        return [caixas] if caixas else []
    melhor = None
    e, d = min(c[0] for c in caixas), max(c[2] for c in caixas)
    for x in range(int(e + .18 * largura), int(d - .18 * largura) + 1):
        cruzam = sorted((c[1], c[3]) for c in caixas if c[0] < x - 1 and c[2] > x + 1)
        y = float("-inf")
        for y0, y1 in [*cruzam, (float("inf"), 0)]:
            if y0 > y:
                dentro = [c for c in caixas if c[1] >= y - 2 and c[3] <= y0 + 2]
                esq, dir_ = [c for c in dentro if c[2] <= x + 1], [c for c in dentro if c[0] >= x - 1]
                n = min(len({round(c[1] / 4) for c in l}) for l in (esq, dir_))
                if n >= LINHAS_DA_COLUNA and all(max(c[2] for c in l) - min(c[0] for c in l) > .17 * largura for l in (esq, dir_)):
                    vao = min(c[0] for c in dir_) - max(c[2] for c in esq)
                    if melhor is None or (n, vao) > melhor[0]:
                        melhor = (n, vao), y, y0, esq, dir_
            y = max(y, y1)
    if melhor is None:
        return [caixas]
    _, y0, y1, esq, dir_ = melhor
    dentro = {id(c) for c in esq + dir_}
    resto = [c for c in caixas if id(c) not in dentro]
    meio = (max(y0, min(c[1] for c in esq + dir_)) + min(y1, max(c[3] for c in esq + dir_))) / 2
    return (zonas([c for c in resto if c[1] < meio], largura) + zonas(esq, largura) + zonas(dir_, largura)
            + zonas([c for c in resto if c[1] >= meio], largura))


def linhas(palavras):
    """As linhas de uma coluna: [(x0, x1, y, texto), ...]"""
    grupos = []
    for w in sorted(palavras, key=lambda w: ((w[1] + w[3]) / 2, w[0])):
        meio = (w[1] + w[3]) / 2
        if grupos and abs(grupos[-1][0] - meio) < .45 * (w[3] - w[1]):
            grupos[-1][1].append(w)
        else:
            grupos.append([meio, [w]])
    saida = []
    for meio, ws in grupos:
        ws.sort()
        saida.append((ws[0][0], ws[-1][2], meio, " ".join(w[4] for w in ws), statistics.median(w[3] - w[1] for w in ws)))
    return saida


def emendar(a, b):
    """Junta duas linhas do mesmo parágrafo; o hífen da translineação sai."""
    if re.search(r"[a-zà-ú]-$", a) and re.match(r"[a-zà-ú]", b) and not CLITICO.match(b):
        return a[:-1] + b
    return a + ("" if re.search(r"[A-Za-zÀ-ú]-$", a) else " ") + b


def paragrafos(paginas, por_zonas=False):
    """Os parágrafos de todas as páginas, na ordem das colunas."""
    saida, aberta = [], None  # aberta: a linha anterior chegou à margem, e a coluna ou a página acabou nela
    for largura, palavras in paginas:
        cortes = [0] + calhas(palavras, largura) + [largura + 1]
        colunas = (zonas([w for w in palavras if w[3] - w[1] <= MAIOR_LETRA], largura) if por_zonas else
                   [[w for w in palavras if a <= (w[0] + w[2]) / 2 < b] for a, b in zip(cortes, cortes[1:])])
        for coluna in colunas:
            coluna = sem_o_jornal([l for l in linhas(coluna) if l[4] <= MAIOR_LETRA])
            if not coluna:
                continue
            cheias = [l for l in coluna if l[1] - l[0] > .6 * (max(x[1] for x in coluna) - min(x[0] for x in coluna))] or coluna
            esq = collections.Counter(round(l[0]) for l in cheias).most_common(1)[0][0]
            dirs = collections.Counter(round(l[1]) for l in cheias).most_common(1)[0][0]
            ant = None
            for x0, x1, y, texto, alt in coluna:
                if ant is None:
                    novo = not (aberta and x0 < esq + 6 and not ATO.match(texto))
                else:
                    novo = (ant[1] < dirs - 5 or x0 > ant[0] + 6 or y - ant[2] > 2.2 * alt
                            or EPIGRAFE.match(texto) and not re.search(r"(?i)\b(?:[dn]?[aeo]s?|à|pela|que|com|sobre)$", saida[-1]))
                if novo and saida and ant and PENDENTE.search(saida[-1]) and not ATO.match(texto) and not ROTULO.match(texto):
                    novo = False  # a linha curta que acaba em "de" continua na seguinte
                if novo or not saida:
                    saida.append(texto)
                else:
                    saida[-1] = emendar(saida[-1], texto)
                ant = (x0, x1, y)
            aberta = ant[1] >= dirs - 5
    return saida


# o que é do jornal e não do ato: o cabeçalho que se repete em cada página, as linhas de pontos e os quadros de preços e do expediente
DO_JORNAL = re.compile(r"(?i)^\W*(?:[.…·_\s-]{20,}|(?:\d{1,3}\s+)?di[áa]rio\s+oficial(?:\s+\d{1,3})?|(?:estado do )?rio grande do norte|\d{1,2}\s+de\s+[a-zç]+\s+de\s+\d{4}|"
                       r"administra[çc][ãa]o do ex.*|.{0,40}governador(?: em exerc[íi]cio)?\s+n[úu]mero\W.*|ano\s+\d+\W.*\d{4}.*|n[úu]mero\W*[\d.]+|natal, \d{1,2} de [a-zç]+ de \d{4}\W+\w+-feira.*)\W*$")
QUADRO = re.compile(r"(?i)tabela de pre[çc]os|assinatura (?:semestral|anual)|caixa postal \d+")
ANEXO_PROPRIO = re.compile(r"(?i)\b(?:em anexo|anexos? (?:[IVX]+,? )?(?:d|a )?esta lei|anex[ao]s? (?:à|a|da) presente|tabelas? anexas?|quadros? anexos?|constantes? d[oe]s? anexos?|na forma do anexo)")
SOBROU_DO_JORNAL = re.compile(r"(?i)[.·_-]{40,}|di[áa]rio oficial\s+rio grande|n[úu]mero:\s*\d\.\d{3}\b|\bexpediente\b(?=.{0,200}(?:assinatura|departamento))|assinatura semestral|devidamente identificadas|"
                              r"---|\bD E C R E T A\b|(?:\b\w ){6,}|-feira,? ?\d|di[áa]rio o(?:fi|\b)|hor[áa]rio de recebimento|entrelinhamento|reclama[çc][õo]es relativas|especifica[çc][õo]es t[ée]cnicas\W*$", re.M)
CABECALHO_DA_PAGINA = re.compile(r"(?i)^(?=.{0,75}$)(?=.*(?:di[áa]rio|oficial|feira|s[áa]bado|domingo)).*\d\d/\d\d/\d{4}\W*(?:di[áa]rio)?\W*(?:oficial)?\W*\d{0,2}\W*$")
ARTIGO = re.compile(r"(?i)^\W*art(?:igo)?\b")
AVISO_DA_PAGINA = "> O PDF da fonte é a página inteira do Diário Oficial: o texto abaixo traz também outros atos e pode ter as colunas misturadas.\n\n"
DE_OUTRO_ATO = re.compile(r"\bDECRETA\b\W*$|\bRESOLVE\b|\b(?i:est[ea] (?:decreto|portaria|resolu[çc][ãa]o) entra|no uso (?:de|das) (?:suas )?atribui[çc][õo]es .{0,80}resolve)", re.M)
FRASE_ACABA = re.compile(r"[.;:,\"”’')!?*»-]\s*$")


def sem_o_jornal(coluna):
    """As linhas da coluna sem as do próprio jornal. `coluna`: a saída de linhas()."""
    if len(coluna) < 30 and QUADRO.search(" ".join(l[3] for l in coluna)):
        return []
    saida, dentro = [], False
    for l in coluna:
        dentro = dentro or bool(re.match(r"(?i)^\W*expediente\W*$", l[3]))
        if not dentro and not DO_JORNAL.match(l[3]):
            saida.append(l)
        if dentro and re.search(r"(?i)identificadas\W*$", l[3]):
            dentro = False
    return coluna if dentro else saida


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()


def algarismos(s):
    return re.sub(r"\D", "", s or "").lstrip("0")


def nome_de_quem_assina(p):
    return len(p) < 70 and not re.search(r"\d", p) and len(re.findall(r"[A-ZÀ-Ú]", p)) >= 2 and not SECAO.match(p) and not ATO.match(p) and p[-1:] not in ".;:"


def depois_da_assinatura(pars, fecho):
    """Onde o ato acaba: depois de quem assina. ValueError, se o que vem em seguida pode ser dele (um anexo, uma tabela)."""
    fim = fecho + 1
    while fim < len(pars) and (nome_de_quem_assina(pars[fim]) or re.match(r"(?i)^\W*(?:p?residente|governador)", pars[fim]) or len(re.sub(r"[\W\d]", "", pars[fim])) < 6 and not re.search(r"\d", pars[fim])):
        fim += 1
    if fim < len(pars) and not (ATO.match(pars[fim]) or SECAO.match(pars[fim]) or OUTRO_COMECA.match(pars[fim])):
        raise ValueError(f"não se reconhece o que vem depois da assinatura: {pars[fim][:50]}")
    return fim


def com_a_republica(pars):
    """O fecho partido ("... 09 de dezembro de 1999," / "111º da República.") numa linha só."""
    saida = []
    for p in pars:
        if saida and FECHO.search(saida[-1]) and re.match(r"(?i)^\W*(?:\d+\W{0,3})?(?:da )?rep[úu]blica\W*$", p):
            saida[-1] += " " + p
        else:
            saida.append(p)
    return saida


def recortar(pars, numero, especie="lei", escaneado=False, ementa=""):
    """Os parágrafos do ato `numero`, da epígrafe ao fim da assinatura; ValueError, se ele não se prova."""
    pars = com_a_republica(pars)
    atos = [(i, sem_acento(m[1]), algarismos(m[2])) for i, p in enumerate(pars) for m in [ATO.match(p)] if m]
    alvo = algarismos(numero)
    meus = [i for i, e, n in atos if n == alvo and e.startswith(especie) and re.search(r"(?i)\bd[eo]\b" if escaneado else r"\d{4}", pars[i][:160])]
    if escaneado and not meus:
        return pela_ementa(pars, ementa)
    if len(meus) != 1:
        raise ValueError(f"{len(meus)} epígrafes com o número")
    ini = meus[0]
    fecho = next((i for i in range(ini, len(pars)) if FECHO.search(pars[i])), None)
    if fecho is None:
        raise ValueError("sem o fecho")
    outro = next((i for i, _, n in atos if ini < i < fecho and n and re.search(r"(?i)\bde\s+\d{4}", pars[i][:90]) and len(pars[i]) < 120), None)
    if outro:
        raise ValueError(f"outro ato antes do fecho: {pars[outro][:60]}")
    return pars[ini:depois_da_assinatura(pars, fecho)]


def pela_ementa(pars, ementa):
    """O ato cuja epígrafe o OCR não leu: o único da página com as palavras que distinguem a ementa da listagem."""
    blocos, ini = [], 0
    for i, p in enumerate(pars):
        if i >= ini and FECHO.search(p):
            try:
                fim = depois_da_assinatura(pars, i)
            except ValueError:
                fim = i + 1
            formula = next((k for k in range(ini, i) if FORMULA.search(pars[k])), None)
            comeco = formula and next((k for k in range(formula, ini - 1, -1) if COMECO_DA_EMENTA.match(pars[k])), None)
            if comeco is not None:
                if comeco > ini and len(pars[comeco - 1]) < 60 and len(re.findall(r"\d", pars[comeco - 1])) >= 2:
                    comeco -= 1
                blocos.append((comeco, i))
            ini = fim
    ditas = [set(re.findall(r"[a-z]{4,}", sem_acento(" ".join(pars[a:b + 1])))) for a, b in blocos]
    proprias = {p for p in re.findall(r"[a-z]{4,}", sem_acento(ementa)) if sum(p in d for d in ditas) == 1}
    donos = {k for k, d in enumerate(ditas) if proprias & d}
    if len(blocos) < 2 or len(proprias) < 3 or len(donos) != 1:
        raise ValueError("0 epígrafes com o número")
    a, b = blocos[donos.pop()]
    return pars[a:depois_da_assinatura(pars, b)]


def com_as_frases_inteiras(ato):
    """Junta o parágrafo que o recuo partiu no meio da frase. ValueError, se a frase para diante de um número ou se há tabela."""
    ato = [ato[0], *(p for p in ato[1:] if not CABECALHO_DA_PAGINA.match(p) and not re.match(r"(?i)^\W*(?:di[áa]rio|o?f?icial)\W*$|^\W{1,4}$", p))]
    ini = next((i for i, p in enumerate(ato) if re.match(r"(?i)^\W*art\b", p)), len(ato))
    fim = next((i for i, p in enumerate(ato) if FECHO.search(p)), len(ato))
    saida, juntas = ato[:ini], 0
    for p in ato[ini:fim]:
        anterior = saida[-1] if len(saida) > ini else ""
        titulo = len(anterior) < 90 and anterior.upper() == anterior or anterior.startswith(("CAP", "SEÇ", "TÍT"))
        if not anterior or titulo or FRASE_ACABA.search(anterior) or ROTULO.match(p):
            saida.append(p)  # diante de um rótulo, falta só o ponto; a frase que pede continuação, confere() recusa
        elif re.match(r"\W*\d", p):
            raise ValueError("frase cortada: o OCR pulou uma linha")
        else:
            saida[-1] += " " + p
            juntas += 1
    if juntas > 3:
        raise ValueError("texto partido demais: pode ser tabela")
    return saida + ato[fim:]


def em_ordem(artigos, escaneado):
    """Se os artigos vão de 1 ao último sem falta. Fora da conta fica o artigo citado, que o OCR deixa sem as aspas da abertura."""
    proximo, fora = 1, []
    for n in artigos:
        if n == proximo:
            proximo += 1
        else:
            fora.append(n)
    return not fora or bool(escaneado) and artigos[-1] == proximo - 1


def confere(ato, ementa, escaneado=False):
    """ValueError, se o recorte não é um ato inteiro e só ele."""
    corpo = "\n".join(ato)
    if not FORMULA.search(corpo):
        raise ValueError("sem a fórmula")
    if len(re.findall(r"(?i)fa[çc]o\s+saber", corpo)) > 1 or len(re.findall(r"(?i)pal[áa]cio\b.{0,60}\bnatal\b", corpo)) > 1:
        raise ValueError("duas fórmulas ou dois fechos: colunas misturadas")
    if SOBROU_DO_JORNAL.search(corpo):
        raise ValueError("sobrou coisa do jornal no texto")
    if DE_OUTRO_ATO.search(corpo):
        raise ValueError("traz a fórmula ou o fecho de um decreto: colunas misturadas")
    if ANEXO_PROPRIO.search(corpo):
        raise ValueError("cita anexo próprio, que o recorte pode perder")
    if any(EPIGRAFE.match(p) for p in ato[1:]):
        raise ValueError("a epígrafe de outro ato ficou dentro")
    if re.search(r"(?i)\S.{12,}pal[áa]cio de despachos", corpo):
        raise ValueError("o fecho no meio de uma frase: colunas misturadas")
    assinatura = " ".join(ato[next((i for i, p in enumerate(ato) if FECHO.search(p)), len(ato)):])
    if re.search(r"(?i)reconhece|provid[êe]ncias|\bfica\b|\bart\b|especifica|fa[çc]o saber|autoriza", assinatura):
        raise ValueError("o fecho tem palavras de outro ato: colunas misturadas")
    if re.search(r"\b(?:a|de|que|d[ao]|e|à|ao)\s+(?:O GOVERNADOR DO|Pal[áa]cio de D)", corpo) or any(
            PENDENTE.search(p) and (ROTULO.match(q) or q.startswith("O GOVERNADOR") or COMECO_DA_EMENTA.match(p) and q.startswith("prov")) for p, q in zip(ato, ato[1:])):
        raise ValueError("frase cortada: o OCR pulou uma linha")
    primeiro = next((i for i, p in enumerate(ato) if ARTIGO.match(p)), 0)
    formula = max((i for i, p in enumerate(ato[:primeiro]) if FORMULA.search(p)), default=primeiro)
    if any(len(p) > 8 and not re.match(r"T[ÍI]TULO|CAP[ÍI]TULO|SE[ÇC][ÃA]O|DISPOSI|D[AO]S? ", p) for p in ato[formula + 1:primeiro]):
        raise ValueError("outro texto entre a fórmula e o art. 1º: colunas misturadas")
    artigos = [int(n) for n in re.findall(r"(?mi)^art(?:igo)?\b\.?\s*(\d+)", corpo)]
    unico = re.search(r"(?mi)^art(?:igo)?\b\.?\s*[úu]nico", corpo)
    if not unico and artigos[:1] != [1]:
        raise ValueError("não começa pelo art. 1º")
    if not unico and not em_ordem(artigos, escaneado and re.search(r"(?i)reda[çc]|vigorar|acrescid|acrescenta|altera", corpo)):
        raise ValueError("falta um artigo no meio, ou estão fora de ordem")
    if ato[-1] == next(p for p in ato if FECHO.search(p)) and re.search(r"(?i)(?:rep\w{3,8}|\d)\W*$", ato[-1]):
        raise ValueError("sem a assinatura")
    da_ementa = set(re.findall(r"[a-z]{4,}", sem_acento(ementa)))
    tem = set(re.findall(r"[a-z]{4,}", sem_acento(corpo)))
    faltam = {p for p in da_ementa - tem if not (escaneado and difflib.get_close_matches(p, tem, 1, .8))}
    if len(faltam) > .2 * len(da_ementa):
        raise ValueError(f"faltam palavras da ementa: {sorted(faltam)[:6]}")


def com_a_epigrafe_limpa(ato, numero):
    """A ementa colada à epígrafe vai para o parágrafo dela; a epígrafe que o OCR não leu sai, porque o título já traz o número e a data."""
    m = re.match(r"(?i)^(.{8,70}?\bde\b\W*)((?:reconhece|disp[õo]e|altera|autoriza|institui|cria|abre|d[áa] nova|revoga|estabelece|denomina)\b.*)$", ato[0])
    if m:
        ato = [re.sub(r"(?i)\W+de\W*$", "", m[1]), m[2], *ato[1:]]
    if algarismos(numero) not in re.sub(r"\D", "", ato[0]) and len(ato[0]) < 80:
        ato = ato[1:]
    return ato


def em_markdown(ato, com_epigrafe=True):
    saida = []
    for i, p in enumerate(ato):
        p = re.sub(r"\s+", " ", p).strip()
        p = re.sub(r"([\\*_`~])", r"\\\1", p)
        p = re.sub(r"\s+([,;:.])(?=\s|$)", r"\1", p)
        if i == 0 and com_epigrafe:
            m = re.match(r"(?i)(.*?\bde\s+\d{4})\s*\.?\s*(.*)$", p)
            saida.append(f"**{m[1]}**" if m else f"**{p}**")
            if m and m[2]:
                saida.append(m[2])
            continue
        p = re.sub(r"(?i)^(art(?:igo)?\.?\s*(?:\d+|[úu]nico)\s*(?:[ºo°ª]|\.o)?[.:,]?)(?:(?=[\s–-])|(?=[A-ZÀ-Ú][a-zà-ú\s]))", lambda m: f"**{m[1]}**", p)
        p = re.sub(r"^(\*\*Art[^*]+\*\*)(?=\w)", r"\1 ", p)
        p = re.sub(r"^([-+])(?=\s)", r"\\\1", p)
        saida.append(re.sub(r"^(\d+)([.)])(?=\s)", r"\1\\\2", p))
    return "\n\n".join(saida)


def leituras(pdf, vocabulario):
    """(escaneado, os parágrafos do PDF) em cada leitura: a do texto, pela projeção e por zonas; a da imagem, em duas resoluções
    e com cada coluna recortada."""
    paginas = palavras_do_pdf(pdf)
    if len(paginas) > MAIS_PAGINAS:
        raise LongaDemais
    if sum(len(p) for _, p in paginas) >= 150:
        yield False, paragrafos(paginas)
        yield False, paragrafos(paginas, por_zonas=True)
        return
    if not vocabulario:
        raise ValueError("escaneado, e falta o --vocabulario")
    for dpi in (None, 300):
        yield True, paragrafos(linhas_lidas_da_imagem(pdf, vocabulario, dpi), por_zonas=True)
    yield True, paragrafos(linhas_lidas_por_coluna(pdf, vocabulario))


class LongaDemais(Exception):
    """O PDF é o da lei com os anexos, não uma página do diário."""


def sem_ruido(p):
    for padrao, certo in RUIDO:
        p = padrao.sub(certo, p, count=1)
    return p


def legibilidade(ato, vocabulario):
    """Palavras conhecidas menos as desconhecidas: a leitura que pula linha ou troca letras perde."""
    ditas = re.findall(r"[^\W\d_]{2,}", " ".join(ato).lower())
    return sum(1 if p in vocabulario else -1 for p in ditas)


def traz_outros_atos(corpo):
    """Se o texto guardado é o da página inteira: duas fórmulas, dois fechos ou o cabeçalho do jornal."""
    conta = [len(re.findall(r, corpo)) for r in (r"(?i)da rep[úu]blica\b", r"(?i)fa[çc]o\s+saber|decreta\s*:")]
    return max(conta) > 1 or bool(re.search(r"(?i)sum[áa]rio|administra[çc][ãa]o do ex|di[áa]rio oficial|tabela de pre", corpo))


def tentar(pdf, md, vocabulario):
    """(resultado, corpo novo ou None, motivo) da norma `md`, cujo PDF é `pdf`."""
    texto = open(md, encoding="utf-8").read()
    cab, corpo = texto.split("\n---\n", 1)
    if re.search(r"DOE\s+N\S{0,3}\s*\d{1,2}\.\d{3}\b[\s\S]{0,400}P[áa]g\. ?\d", corpo) and not re.search(r"(?i)sum[áa]rio|administra[çc][ãa]o do ex", corpo):
        return "folha datilografada só com a lei", None, ""
    numero, ementa = (re.search(rf'(?m)^{c}: "?(.*?)"?$', cab) for c in ("numero", "ementa"))
    achados, motivo = [], ""
    try:
        for escaneado, pars in leituras(pdf, vocabulario):
            try:
                if escaneado:
                    pars = [sem_ruido(p) for p in pars]
                ato = recortar(pars, numero[1], "lei complementar" if "/leis-complementares/" in md else "lei", escaneado, ementa[1] if ementa else "")
                if escaneado:
                    ato = leiaute_ocr.rotulos_em_sequencia("\n\n".join(ato)).split("\n\n")
                ato = com_as_frases_inteiras(ato)
                confere(ato, ementa[1] if ementa else "", escaneado)
            except ValueError as e:
                motivo = motivo or str(e)
                continue
            achados.append(ato)
    except LongaDemais:
        return "longa demais para ser página do diário", None, ""
    except (ValueError, RuntimeError, subprocess.CalledProcessError, ET.ParseError) as e:
        motivo = str(e)
    if not achados:
        velho = re.sub(r"\A\s*# [^\n]*\n+", "", corpo).strip()
        return "não se prova", AVISO_DA_PAGINA + velho if traz_outros_atos(velho) and not velho.startswith(AVISO_DA_PAGINA) else None, motivo
    # na digital, a leitura mais longa é a que traz palavras da coluna vizinha
    ato = max(achados, key=lambda x: legibilidade(x, vocabulario)) if escaneado else min(achados, key=lambda x: len("".join(x)))
    if escaneado:
        ato = com_a_epigrafe_limpa(ato, numero[1])
        novo = comum.AVISO_OCR + em_markdown(ato, algarismos(numero[1]) in re.sub(r"\D", "", ato[0]))
    else:
        novo = em_markdown(ato)
    letras = [len(re.sub(r"\W", "", re.sub(r"\A\s*# [^\n]*\n", "", x))) for x in (corpo, novo)]
    if letras[0] < 1.15 * letras[1]:
        return "o arquivo já trazia só a lei", None, ""
    return "escaneada, recortada" if escaneado else "digital, recortada", novo, ""


def vocabulario_do_acervo(arquivo):
    """As palavras de 12 leis ou mais dos estados vizinhos, sem as lidas por OCR. Fica em `arquivo` para a próxima vez."""
    if os.path.exists(arquivo):
        with open(arquivo, encoding="utf-8") as f:
            return set(json.load(f))
    conta = collections.Counter()
    for p in sorted(p for uf in ("RN", "PB", "CE", "PE", "SE") for p in glob.glob(os.path.join(RAIZ, "estaduais", uf, "leis-*", "*", "*.md")))[::3]:
        with open(p, encoding="utf-8") as f:
            texto = f.read()
        if "OCR" not in texto[:1500]:
            conta.update(set(re.findall(r"[^\W\d_]{2,}", texto.lower())))
    palavras = sorted(p for p, n in conta.items() if n >= 12)
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(palavras, f, ensure_ascii=False)
    return set(palavras)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdfs")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--saida", help="grava os recortes nesta pasta, sem tocar no acervo")
    ap.add_argument("--vocabulario", help="JSON com as palavras conhecidas, para as páginas escaneadas; se não existe, sai do acervo")
    a = ap.parse_args()
    vocabulario = vocabulario_do_acervo(a.vocabulario) if a.vocabulario else None
    mds = {os.path.basename(p)[:-3]: p for p in glob.glob(os.path.join(RAIZ, "estaduais/RN/*/*/*.md"))}
    pares = [(p, mds[n]) for p in sorted(glob.glob(os.path.join(a.pdfs, "*.pdf"))) if (n := os.path.basename(p)[:-4]) in mds]
    conta, motivos = collections.Counter(), collections.defaultdict(list)
    with ProcessPoolExecutor(8) as ex:
        for (pdf, md), (resultado, novo, motivo) in zip(pares, ex.map(tentar, *zip(*pares), [vocabulario] * len(pares), chunksize=4)):
            conta[resultado] += 1
            if motivo:
                motivos[re.sub(r":.*", "", motivo)].append(f"{os.path.basename(md)}: {motivo}")
            if not novo:
                continue
            cab, corpo = open(md, encoding="utf-8").read().split("\n---\n", 1)
            if not novo.startswith(AVISO_DA_PAGINA):
                cab = re.sub(r"(?m)^versao_texto: .*$", 'versao_texto: "PDF da Assembleia Legislativa; a lei recortada da página do Diário Oficial"', cab)
                cab = re.sub(r"(?m)^baixado_em: .*$", "baixado_em: " + dt.date.fromtimestamp(os.path.getmtime(pdf)).isoformat(), cab)
            saida = md if a.gravar else a.saida and os.path.join(a.saida, os.path.basename(md))
            titulo = re.match(r"\s*(# [^\n]*)", corpo)[1]
            if saida:
                with open(saida, "w", encoding="utf-8") as f:
                    f.write(cab + "\n---\n" + titulo + "\n\n" + novo + "\n")
    print(dict(conta))
    for k, v in sorted(motivos.items(), key=lambda q: -len(q[1])):
        print(len(v), k, *v[:6], sep="\n   ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
