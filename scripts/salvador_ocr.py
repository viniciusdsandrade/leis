"""Salvador: as leis e os decretos de 2011 e 2012, lidos por OCR das edições do Diário Oficial que só existem como imagem.

Até 2012 o Diário era escaneado. A camada de texto do PDF troca letras e até o número do ato ("LEI N" 8.1&412012"), e por isso a coleta
antiga (`baixar_dioly.py`) perdeu a maior parte deles ou colou um no fim do outro. Aqui a página é endireitada e partida em colunas
(`pagina_escaneada.py`), cada peça é lida três vezes pelo Vision, e a camada do PDF vota junto, palavra a palavra (`votacao_ocr.py`).

O ato vai da epígrafe às assinaturas. Entra se tem o número e a data plausíveis, os artigos em sequência, a assinatura do prefeito e o
texto legível; o que não passa fica em `municipais/BA/salvador/_falhas-ocr.jsonl`. O anexo depois das assinaturas não é transcrito, e o
texto diz isso. Todos vão para o registro de pendências, no estado `texto_por_ocr_sem_revisao`.

    python3 -I scripts/salvador_ocr.py --pasta PASTA --ler      # faz as leituras que faltam (só no macOS)
    python3 -I scripts/salvador_ocr.py --pasta PASTA            # confere e conta
    python3 -I scripts/salvador_ocr.py --pasta PASTA --gravar   # e grava os que ainda não estão no acervo

`--pasta` tem os PDFs, o `manifesto.jsonl` (título, número, data, endereço e SHA-256 de cada edição) e as leituras, em `ocr/`."""
import argparse
import collections
import concurrent.futures
import datetime as dt
import difflib
import functools
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum  # noqa: E402
import leiaute_ocr  # noqa: E402
import leitura_dupla  # noqa: E402
import pendencias_integralidade  # noqa: E402
import votacao_ocr  # noqa: E402
from datas import mes_do_nome  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACERVO = os.path.join("municipais", "BA", "salvador")
LEITURAS = ((400, 9), (600, 9), (300, 6))  # (resolução, quantas vezes suavizar): as três que, juntas, mais acertam no trecho de tinta carregada
TIMBRE = ("Diário Oficial do Município", "Atos do Poder Executivo", "Decretos Numerados", "Leis")
# espécie: (pasta, tipo, sigla do código, algarismos do número)
ESPECIES = {"LEI COMPLEMENTAR": ("leis-complementares", "Lei Complementar", "LC", 2), "LEI": ("leis-ordinarias", "Lei Ordinária", "LO", 4),
            "DECRETO": ("decretos", "Decreto", "DEC", 5)}
FIM = "\x1e"  # onde as assinaturas de um ato acabam
# a camada do PDF pode errar tudo menos o nome do ato
EPIGRAFE_NA_CAMADA = re.compile(r"(?m)^\W{0,3}(?:LEI(?: COMPLEMENTAR)?|DECRETO)\b[^\n]{0,8}\d")
EPIGRAFE = re.compile(r"(?m)^\W{0,3}(LEI COMPLEMENTAR|LEI|DECRETO) *[NM][^\d\n]{0,5}(\d\d?\. \d{3}|\d[\d.,]{1,6})(?=\D|$)([^\n]*)")
PREFEITO = re.compile(r"(?mi)^\W{0,3}(?:Vice-)?Prefeit[oa](?:,? em exerc[íi]cio)?\W{0,3}$")
FECHO = re.compile(r"(?i)\bGABINETE D[OE] PREFEITO\b.{0,60}?\bem\b(.{8,60}?\d{4})")
DATA = re.compile(r"(?i)(\d(?: ?\d)?)\s?[ºo°ª]?[\s.,_-]*de[\s.,_-]*(?:[Il|] )?([a-zç]{4,9})[\s.,_-]*de[\s.,_-]*(20\d\d)")
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
# em maiúsculas depois da assinatura, mas não é nome de gente
NAO_E_NOME = re.compile(r"\b(?:CASA CIVIL|DECRETOS?|LEIS?|ANEXOS?|TABELAS?|QUADROS?|SECRETARIA|GABINETE|PORTARIAS?|RESOLU|ATOS?|PODER|EXTRATOS?|AVISOS?|CONSELHO|"
                        r"REGULAMENTO|REGIMENTO|ESTATUTO|RETIFICA|ERRATA|MUNICIPAL|MUNIC[IÍ]PIO|EXERC[IÍ]CIO|OR[CÇ]AMENTO|PLANO|PREFEITURA|DI[ÁA]RIO OFICIAL|LOCALIZA|"
                        r"INFRAESTRUTURA|DEFESA CIVIL|DESENVOLVIMENTO|URBANISMO|SECRET[ÁA]RI[AO])")
CARGO_MAIUSCULO = re.compile(r"(?:SECRETÁRI[OA]|SECRETARIO|CHEFE D|PROCURADORA? |CONTROLADORA? |SUPERINTENDENTE )")
TEM_ANEXO = re.compile(r"(?i)\banexos?\b[^.;]{0,40}\b(?:deste|desta|a este|a esta|do presente|da presente|ao presente|[àa] presente|que (?:a|o|com))|"
                       r"\b(?:constantes? d[oe]s?|na forma d[oe]s?|conforme|nos termos d[oe]s?) anexos?\b|\banexos? (?:[úu]nico|[IVX1l]{1,4})\b")
SEM_ANEXO = "> O anexo deste ato não foi transcrito. Está na edição do Diário Oficial indicada na fonte.\n"


def data_por_extenso(texto):
    """A primeira data do trecho, em AAAA-MM-DD; o OCR pode ter errado uma letra do mês."""
    for m in DATA.finditer(texto):
        mes = mes_do_nome(m[2], aproximado=True)
        dia = int(m[1].replace(" ", ""))
        if mes and 1 <= dia <= 31:
            return f"{m[3]}-{mes:02d}-{dia:02d}"
    return None


def camada(pdf):
    """O texto que o escâner pôs em cada página."""
    saida = subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    return saida.split("\f")[:-1]


def escaneada(pdf):
    """Se as páginas são imagens inteiras: de junho de 2012 em diante o Diário já nasceu digital."""
    lista = subprocess.run(["pdfimages", "-list", "-l", "8", pdf], capture_output=True, check=True, text=True).stdout.splitlines()[2:]
    inteiras = sum(int(x.split()[3]) > 1500 and int(x.split()[4]) > 2000 for x in lista)
    return inteiras >= 3 or inteiras > 0 and len(camada(pdf)) <= 3


# --- a leitura da imagem ---

def ler_pagina(pdf, n, tmp):
    """{medidas, leituras: [[(nome da peça, JSON do ocr --dupla)] de cada resolução]}."""
    import pagina_escaneada as pe
    medidas, leituras = pe.medir(pe.pagina(pdf, n)), []
    for dpi, vezes in LEITURAS:
        lidas = []
        for nome, peca in pe.recortar(pe.pagina(pdf, n, dpi), medidas):
            arquivo = os.path.join(tmp, "peca.png")
            with open(arquivo, "wb") as f:
                f.write(pe.png(pe.preparar(peca, dpi, vezes)))
            lido = comum._servidor_ocr.ler(arquivo, "--dupla", 600)
            if lido is None or lido[1]:
                raise RuntimeError(f"{pdf}, página {n}: {lido}")
            lidas.append((nome, json.loads(lido[0])))
        leituras.append(lidas)
    return {"medidas": medidas, "leituras": leituras}


DE_ATO = re.compile(r"(?i)D ?E ?C ?R ?E ?T ?A ?[:;.]|fa[çcg]o saber|anexo\s+ao\s+dec|prefeito\s+municipal\s+d[oe]\s+salvador|decretos (?:numerados|financeiros)")


def paginas_de_atos(textos):
    """As páginas em que a camada do PDF deixa ver um ato do prefeito, e as que ficam entre a primeira e a última delas, até 14 adiante: a
    camada erra tanto que a epígrafe sozinha não basta."""
    achadas = [n for n, texto in enumerate(textos, 1) if DE_ATO.search(texto) or EPIGRAFE_NA_CAMADA.search(texto)]
    return sorted(set(achadas) | set(range(achadas[0], min(achadas[-1], achadas[0] + 14) + 1))) if achadas else []


def ler_edicao(edicao, pasta):
    """Lê as páginas de atos da edição que ainda não foram lidas; devolve quantas."""
    pdf, destino = os.path.join(pasta, edicao["titulo"] + ".pdf"), os.path.join(pasta, "ocr", edicao["titulo"] + ".json.gz")
    if not escaneada(pdf):
        return 0
    paginas = {}
    if os.path.exists(destino):
        with gzip.open(destino, "rt", encoding="utf-8") as f:
            paginas = {int(n): p for n, p in json.load(f)["paginas"].items()}
    faltam = [n for n in paginas_de_atos(camada(pdf)) if n not in paginas]
    if not faltam and os.path.exists(destino):
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        for n in faltam:
            paginas[n] = ler_pagina(pdf, n, tmp)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with gzip.open(destino + ".parte", "wt", encoding="utf-8") as f:
        json.dump({"sha256": edicao["sha256"], "paginas": dict(sorted(paginas.items()))}, f, ensure_ascii=False)
    os.replace(destino + ".parte", destino)
    return len(faltam)


# --- o texto da edição ---

def linhas_votadas(leituras, da_camada, lexico):
    """As linhas (leiaute_ocr.Linha) da primeira leitura da peça, com as palavras mais votadas."""
    em_ordem = [[c for linha in leiaute_ocr.linhas_da_pagina(leitura_dupla.fundir(lida, lexico)[0]) for c in linha.caixas] for lida in leituras]
    textos = ["\n".join(" ".join(c.texto.split()) or "." for c in caixas) for caixas in em_ordem]
    votado = votacao_ocr.votar(textos[0], textos[1:] + [da_camada], lexico).split("\n")
    return leiaute_ocr.linhas_da_pagina([c._replace(texto=t) for c, t in zip(em_ordem[0], votado)])


def pedacos(linha):
    """[(x, texto)] da linha, partida onde há um branco maior que o de entre palavras."""
    partes = []
    for c in linha.caixas:
        if partes and c.x - partes[-1][1] < 0.02:
            partes[-1][1:] = [c.x1, partes[-1][2] + " " + c.texto]
        else:
            partes.append([c.x, c.x1, c.texto])
    return [(x, texto.strip(" *_|")) for x, _, texto in partes]


def e_nome(texto):
    letras = re.sub(r"[^\w\s]", "", texto)
    return len(letras.split()) >= 2 and letras == letras.upper() and len(letras) > 7 and not re.search(r"\d", letras) and not NAO_E_NOME.search(texto)


def e_cargo(texto):
    return len(texto) <= 90 and not re.search(r"\d", texto) and re.match(r"[A-Za-zÀ-ú]", texto) and texto != texto.upper()


def assinaturas_em_texto(linhas):
    """Os nomes, cada um com o seu cargo embaixo, mesmo quando há dois lado a lado, com as colunas fora da mesma altura."""
    grupos = []  # [[(x, x1, [nome, cargo])]]: os nomes lado a lado
    for linha in linhas:
        partes, lado_a_lado = [], bool(grupos) and len(grupos[-1]) > 1
        for c in linha.caixas:
            if partes and c.x - partes[-1][1] < (0.004 if lado_a_lado else 0.02) and not (e_nome(partes[-1][2]) and e_nome(c.texto)):
                partes[-1][1:] = [c.x1, partes[-1][2] + " " + c.texto]
            else:
                partes.append([c.x, c.x1, c.texto])
        for x, x1, bruto in partes:
            texto = bruto.strip(" *_|")
            if e_nome(texto):
                if grupos and all((x > b or x1 < a) and not par[1] for a, b, par in grupos[-1]):
                    grupos[-1].append((x, x1, [texto, ""]))
                else:
                    grupos.append([(x, x1, [texto, ""])])
            elif grupos:
                dono = min(grupos[-1], key=lambda g: abs(g[0] + g[1] - x - x1))
                dono[2][1] = f"{dono[2][1]} {texto}".strip()
    return "\n\n".join(p for grupo in grupos for _, _, par in sorted(grupo, key=lambda g: g[0]) for p in par if p)


def texto_da_edicao(lida, textos, lexico):
    """`montar_texto` das páginas lidas da imagem; `textos` é a camada do PDF, página a página."""
    return montar_texto([linhas_votadas([p[1] for p in pecas], textos[int(n) - 1], lexico) for pecas in zip(*lida["paginas"][n]["leituras"])]
                        for n in sorted(lida["paginas"], key=int))


def montar_texto(paginas):
    """(o texto, com FIM depois das assinaturas de cada ato, e as tabelas) das páginas, cada uma a lista das suas peças em ordem, e cada
    peça a lista das suas linhas (leiaute_ocr.Linha)."""
    blocos, assinam, antes = [("texto", [])], False, None
    for pecas in paginas:
        no_alto = 0
        for linhas in pecas:
            corpo = []
            for linha in linhas:
                texto = linha.texto.strip()
                if no_alto < 3 and texto == texto.upper() and leiaute_ocr.do_timbre(texto, TIMBRE):
                    continue
                no_alto += 1
                if re.fullmatch(r"(?:ANEXO\s*AO\s*)?DECRETO\s*N[º°o.]*\s*(?:/?\s*20\d\d)?", texto):  # sobra do modelo, sem o número
                    continue
                if EPIGRAFE.match(texto) or re.match(r"ANEXO\s*AO\s*DECRETO\b|QUADRO\u27e6", texto):  # a tabela de cima não passa daqui
                    if not assinam:
                        blocos[-1][1].append(corpo)
                    blocos.append(("texto", []))
                    corpo, assinam = [], False
                if assinam:
                    primeiro = pedacos(linha)[0][1]
                    if len(votacao_ocr.chave(texto)) < 3:
                        continue
                    if not re.match(r"PMS\b", texto) and (e_nome(primeiro) or blocos[-1][1] and (e_cargo(primeiro) or CARGO_MAIUSCULO.match(primeiro)
                                                                                                 or antes and CARGO_MAIUSCULO.match(antes.texto) and len(texto) < 60)):
                        blocos[-1][1].append(linha)
                        antes = linha
                        continue
                    assinam = False
                    blocos.append(("texto", []))
                if PREFEITO.search(texto) and antes and e_nome(antes.texto):
                    assinam = True
                    if corpo:  # o nome do prefeito vai com as assinaturas
                        corpo = corpo[:-len(antes.caixas)]
                    elif blocos[-1][1]:
                        blocos[-1][1][-1] = blocos[-1][1][-1][:-len(antes.caixas)]
                    blocos[-1][1].append(corpo)
                    blocos.append(("assinaturas", [antes, linha]))
                    corpo = []
                else:
                    corpo += linha.caixas
                antes = linha
                if texto.startswith("QUADRO\u27e6"):
                    blocos[-1][1].append(corpo)
                    blocos.append(("texto", []))
                    corpo = []
            if corpo:
                blocos[-1][1].append(corpo)
    saida, tabelas = [], []
    for especie, conteudo in blocos:
        if especie == "assinaturas" and conteudo:
            conteudo = [c for c in conteudo if c]
            saida.append(assinaturas_em_texto(conteudo) + f"\n{FIM}\n")
        elif any(conteudo):
            texto, novas, _ = leiaute_ocr.montar([c for c in conteudo if c])
            for i in reversed(range(len(novas))):
                texto = texto.replace(leiaute_ocr.MARCA_DA_TABELA.format(i), leiaute_ocr.MARCA_DA_TABELA.format(i + len(tabelas)))
            tabelas += novas
            saida.append(texto.replace("\f", "\n"))
    return "\n\n".join(saida), tabelas


def numero_de(especie, lido):
    """O número da epígrafe, só com algarismos: "8.3171" (do "8.317/2012" mal lido) é 8317, "10.001" é 10001 e "059" é 59."""
    algarismos, tamanho = re.sub(r"\D", "", lido), ESPECIES[especie][3]
    if especie == "LEI" and re.match(r"\W*1\d[., ]+\d{3}(?!\d)", lido):
        return algarismos
    return algarismos.lstrip("0") if len(algarismos.lstrip("0")) == tamanho else algarismos[:tamanho]


def atos(texto):
    """[(espécie, número, data da epígrafe, texto)] do texto da edição."""
    achadas = [m for m in EPIGRAFE.finditer(texto) if re.search(r"(?i)\bPREFEIT[OA]\b|\bC[ÂA]MARA\b", texto[m.end():m.end() + 1500])]
    lista = []
    for m, seguinte in zip(achadas, achadas[1:] + [None]):
        bloco = texto[m.start():seguinte.start() if seguinte else len(texto)]
        ato = re.sub(r"\A\W+", "", bloco)
        lista.append((m[1], numero_de(m[1], m[2]), data_por_extenso(m[3]), ato))
    return lista


def pela_ordem(lista):
    """Os atos com o número mal lido em um algarismo corrigido pela ordem da edição: entre a Lei 7.958 e a 7.961, a "1.959" e a "1.960" são a 7.959
    e a 7.960. Só vale quando os dois vizinhos dão exatamente a conta e o número lido está a 10 ou mais do certo: perto dele, pode ser só o ato que
    saiu fora de ordem na página."""
    certos = list(lista)
    for especie in {a[0] for a in lista}:
        postos = [i for i, a in enumerate(lista) if a[0] == especie]
        numeros = [lista[i][1] for i in postos]
        for p, antes in enumerate(numeros):
            for q in range(p + 2, len(numeros)):
                if antes and numeros[q] and int(numeros[q]) - int(antes) == q - p:
                    esperados = [str(int(antes) + k) for k in range(1, q - p)]
                    lidos = numeros[p + 1:q]
                    if all(e == n or len(e) == len(n) and sum(x != y for x, y in zip(e, n)) == 1 and abs(int(e) - int(n)) >= 10 for e, n in zip(esperados, lidos)):
                        for k, e in enumerate(esperados, p + 1):
                            certos[postos[k]] = (especie, e, *lista[postos[k]][2:])
                    break
    return certos


# --- o Markdown ---

ROMANO = re.compile(r"(?m)^(\W{0,2})([IVXLCl1|]{1,6})(?= ?[-–—] ?\S)")


def valor(rotulo):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    n = [v[c] for c in re.sub(r"[l1|]", "I", rotulo)]
    return sum(-a if a < b else a for a, b in zip(n, n[1:] + [0]))


def romanos(texto):
    """"1 - ... 11 - ... III -" é I, II, III; "Il" e "XXIl" no meio da frase são II e XXII. A lista "1 - ... 2 -" fica como está."""
    achados = [m for m in ROMANO.finditer(texto)]
    valores = [valor(m[2]) for m in achados]
    for i in reversed(range(len(achados))):
        m, vizinhos = achados[i], (valores[i - 1] if i else None, valores[i + 1] if i + 1 < len(achados) else None)
        if not m[2].isdigit() or valores[i] - 1 == vizinhos[0] or valores[i] + 1 == vizinhos[1]:
            certo = re.sub(r"[l1|]", "I", m[2])
            if "IIII" in certo and vizinhos[0] == 2:
                certo = "III"
            texto = texto[:m.start(2)] + certo + texto[m.end(2):]
    texto = re.sub(r"\b(?=[IVXLCl]*I[IVXLCl]*l|[VXI]*l[l]*I)[IVXLCl]{2,6}\b", lambda m: m[0].replace("l", "I"), texto)
    return re.sub(r"(?i)\b(tabelas?|anexos?|t[íi]tulos?|cap[íi]tulos?|incisos?|se[çc][ãa]o) l\b", r"\1 I", texto)


def separar_preambulo(texto):
    """Põe em parágrafos separados a ementa, a nota de republicação e o preâmbulo."""
    texto = re.sub(r"\s+(?=(?:O|A) PREFEIT[OA] MUNICIPAL D[OE] SALVADOR, CAPITAL)", "\n\n", texto)
    texto = re.sub(r"(?i)\s*(publicad[oa] no DOM de [\d/.]+)\s+(republicad[oa] por ter sa[ií]do com incorre[çc][õãoea]+s?)\.?\s*", r"\n\n\1\n\n\2\n\n", texto)
    return texto


def acertos(texto):
    """As trocas do OCR que só têm uma leitura possível."""
    texto = re.sub(r"\b([Aa]rts?\. ?)g ?[°º]", r"\g<1>9º", texto)
    texto = re.sub(r"\b([Aa]rts?\. ?\d)[ª°]", r"\1º", texto)
    texto = re.sub(r"(?:5\$|\$5|\$\$|\bSS|§5|5§|§\$|\$§|\b55|\b5S|\bS5) ?(?=\d{1,2} ?[°ºª])", "§§ ", texto)
    texto = re.sub(r"(?<!\w)\$ ?(?=\d{1,2} ?[°ºª])", "§ ", texto)
    texto = re.sub(r"(?<=\d)°(?=[\s,.;:)–-]|$)", "º", texto)
    texto = re.sub(r"\b([Nn])[°ª*](?=\s?\d)", r"\1º", texto)
    texto = re.sub(r"(?m)^(DECRETO|LEI|LEI COMPLEMENTAR) M[º°]", r"\1 Nº", texto)
    texto = re.sub(r"\b8os\b", "aos", texto)
    texto = re.sub(r"(?i)\b(lei(?: complementar)?|decreto|processo|portaria) [an] ?[°º'’•\"*]+ ?(?=\d)", lambda m: f"{m[1]} {'Nº' if m[1].isupper() else 'nº'} ", texto)  # "Lei a' 7.980"
    texto = re.sub(r"\b([Aa]rt(?:\.|igo) ?\d{1,2}) ?[°ª]", r"\1º", texto)
    texto = re.sub(r"\bR[S5] ?(?=\d{1,3}(?:\.\d{3})*,\d\d)", "R$ ", texto)
    texto = re.sub(r"(?<=\bde )[13-9]0(?=1[012]\b)", "20", texto)  # "1º de novembro de 3011"
    texto = re.sub(r" (?=GABINETE D[OE] PREFEITO MUNICIPAL\b)", "\n\n", texto)
    texto = re.sub(r"(?<=[a-zà-ú,;] )0(?= [a-zà-ú]{3,})", "o", texto)
    texto = re.sub(r"(?m)(?<![\w|])[!|_\\]+(?=\s|$)|(?<=[\w,;:.])[!|]+(?=\s|$)|^[•·]\W*$", "", romanos(texto))  # sujeira da página
    return re.sub(r"(?<=\S)[ \t]{2,}", " ", texto)


NUMERAIS = ("zero um hum dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove").split()
VALE = {**{n: i for i, n in enumerate(n for n in NUMERAIS if n != "hum")}, "hum": 1, "uma": 1, "catorze": 14, "cem": 100, "cento": 100,
        **{n: 10 * i for i, n in enumerate("vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split(), 2)},
        **{n: 100 * i for i, n in enumerate("duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split(), 2)}}
GRANDES = {"mil": 1000, "milhao": 10 ** 6, "milhoes": 10 ** 6, "bilhao": 10 ** 9, "bilhoes": 10 ** 9}
COM_ACENTO = {"tres": "três", "milhao": "milhão", "milhoes": "milhões", "bilhao": "bilhão", "bilhoes": "bilhões"}
VALOR = re.compile(r"(R\$ ?)(\d[\d.]*,\d\d)( ?\()([^()]{6,220})(\))")


def valor_do_extenso(palavras):
    """O valor, em centavos, de ["oito", "milhões", "e", "vinte", "mil", "reais"]; None se alguma palavra não é de número."""
    total = grupo = centavos = 0
    for w in map(votacao_ocr.chave, palavras):
        if w in VALE:
            grupo += VALE[w]
        elif w in GRANDES:
            total, grupo = total + (grupo or 1) * GRANDES[w], 0
        elif w in ("reais", "real"):
            centavos, total, grupo = (total + grupo) * 100, 0, 0
        elif w in ("centavos", "centavo"):
            centavos, grupo = centavos + grupo, 0
        elif w not in ("e", "de", ""):
            return None
    return centavos + (total + grupo) * 100


def extensos_certos(texto):
    """Os valores por extenso com as palavras de número que o OCR errou ("Oaze milhões") trocadas pela única parecida."""
    def certo(m):
        saida = []
        for w in m[4].split():
            k = votacao_ocr.chave(w)
            if k and k not in VALE and k not in GRANDES and k not in ("e", "de", "reais", "real", "centavos", "centavo"):
                perto = difflib.get_close_matches(k, [*VALE, *GRANDES, "reais", "centavos"], 1, 0.7) or (["e"] if len(k) == 1 else [])
                if perto:
                    novo = COM_ACENTO.get(perto[0], perto[0])
                    w = (novo.capitalize() if w[:1].isupper() else novo) + (w[-1] if w[-1] in ",." else "")
            saida.append(w)
        return m[1] + m[2] + m[3] + " ".join(saida) + m[5]
    return VALOR.sub(certo, texto)


def valor_que_nao_bate(corpo):
    """O primeiro valor em que os algarismos e o extenso dizem coisas diferentes, ou None."""
    for m in VALOR.finditer(corpo):
        dito = valor_do_extenso(m[4].split())
        if dito is not None and dito != int(re.sub(r"\D", "", m[2])):
            return m[0]
    return None


ROTULO = re.compile(r"\W{0,6}(?:Art\.? ?[\dúÚ]|§ ?\d{1,2}[º°.]?(?! ?[,d]\w?)|Par[áa]grafo|(?!CIVI[LS]\b)[IVXLC]{1,6} ?[-–—.)]|[a-z] ?\)|\d{1,3} ?[-–—.)]|[•·|>#])")


def juntar_partidas(corpo):
    """Junta o parágrafo que a montagem partiu no meio da frase: "aos limites fixados neste" e "Decreto, inclusive"."""
    saida = []
    for p in corpo.split("\n\n"):
        antes = saida[-1] if saida else ""
        comeco = re.findall(r"[^\W\d_]+", p)[:2]
        if (len(antes) >= 30 and re.search(r"[\wºª,]$", antes) and not re.search(r"[|>#]", antes[:2]) and antes != antes.upper() and p[:1] not in "\"“*"
                and not ROTULO.match(p) and comeco and not all(w == w.upper() and len(w) > 1 for w in comeco)
                and not EPIGRAFE.match(antes) and not re.match(r"(?i)gabinete|decreta|considerando", p)
                or re.match(r"§ ?\d{1,2}[º°]?,? d[aeo]s? ", p) and re.search(r"\d[º°]?[.,]?$", antes)):
            saida[-1] = f"{antes} {p}"
        else:
            saida.append(p)
    return "\n\n".join(saida)


def alineas(corpo):
    """As alíneas "f)" e "g)", que o OCR lê "1)" e "9)", quando vêm logo depois da "e)" e da "f)"."""
    ps, antes = corpo.split("\n\n"), ""
    for i, p in enumerate(ps):
        m = re.match(r"([a-z1-9]) ?\) ", p)
        if not m:
            continue
        letra = {("e", "1"): "f", ("f", "9"): "g"}.get((antes, m[1]), m[1])
        ps[i], antes = letra + p[1:], letra
    return "\n\n".join(ps)


def para_md(ato, tabelas, digital=False, lexico=frozenset()):
    texto = separar_preambulo(ato) if digital else leiaute_ocr.rotulos_em_sequencia(leiaute_ocr.separar_artigos(separar_preambulo(acertos(ato))))
    corpo = juntar_partidas(comum.texto_pdf_para_md(texto, manter_numeros=True).strip())
    corpo = re.sub(r"(?m)^([A-ZÀ-Ü]{3,}(?: [A-ZÀ-Ü]{2,})+)\n\n([A-ZÀ-Ü]{4,}) (?=Secret[áa]ri|Chefe )", r"\1 \2\n\n", corpo)  # o nome em duas linhas
    corpo = re.sub(r"(?<=\S) (?=Artigo \d{1,2} ?º ?[-–])", "\n\n", corpo)
    corpo = re.sub(r"(?m)^(Artigo (?:\d{1,3} ?[º°]?|[úÚ]nico)) ?[-–—.]* *(?=\S)", r"**\1** - ", corpo)
    if not digital:
        corpo = extensos_certos(re.sub(r"(?m)^\*\*(Art(?:igo|\.)) ?([1-9]) ?[°º.]*\*\*((?: ?[-–'’`ª.]+)*) ?",
                                       lambda m: f"**{m[1]} {m[2]}º** " + ("- " if "-" in m[3] or "–" in m[3] else ""), corpo))  # "**Artigo 1** - '- Fica"
        corpo = alineas(re.sub(r"(?m)^• (?=§|\*\*Art)", "", corpo))
        corpo = "\n\n".join(p if "TABELA\u27e6" in p else pelo_modelo(p, frases_feitas(), lexico) for p in corpo.split("\n\n"))
    return leiaute_ocr.com_tabelas(corpo, tabelas).strip()


# --- as frases de modelo ---

ROTULO_MD = re.compile(r"\*\*[^*]{2,30}\*\*(?: ?[-–.]+)? *")


@functools.lru_cache(None)
def frases_feitas(raiz=RAIZ, vezes=4):
    """[(chaves, palavras)] das frases que se repetem nos atos de 2012 lidos do texto digital, com os algarismos trocados por #. Os decretos
    de crédito e de plano de aplicação são quase só isso."""
    conta = collections.Counter()
    for pasta in ("decretos", "leis-ordinarias"):
        onde = os.path.join(raiz, ACERVO, pasta, "2012")
        for nome in sorted(os.listdir(onde)) if os.path.isdir(onde) else ():
            with open(os.path.join(onde, nome), encoding="utf-8") as f:
                cabecalho, _, corpo = f.read().partition("\n---\n")
            if 'extrator: "dom-salvador-v1"' in cabecalho:
                conta.update(re.sub(r"\d", "#", ROTULO_MD.sub("", p, 1)) for p in corpo.split("\n\n")[2:] if "|" not in p and len(p) < 900)
    prontas = [p.split() for p, n in conta.items() if n >= vezes]
    return [([chave_do_modelo(w) for w in p], p) for p in prontas if len(p) >= 3]


def chave_do_modelo(palavra):
    """A palavra sem acento, caixa nem sinal, e o número com os algarismos trocados por #."""
    return re.sub(r"\d", "#", palavra).strip(",.;:()") if re.search(r"[\d#]", palavra) else votacao_ocr.chave(palavra) or palavra


def pelo_modelo(paragrafo, frases, lexico):
    """O parágrafo do OCR com as palavras que não existem ("pablicação", "atribaições") trocadas pelas da frase de modelo mais parecida. A palavra
    que existe fica, ainda que a frase traga outra ali: "28 de janeiro" não pode virar "28 de maio"."""
    rotulo = ROTULO_MD.match(paragrafo)
    rotulo = rotulo[0] if rotulo else ""
    lidas = paragrafo[len(rotulo):].split()
    chaves = [chave_do_modelo(w) for w in lidas]
    if len(lidas) < 3:
        return paragrafo
    juntas, melhor, modelo = set(chaves), 0.0, None
    for c, p in frases:
        if len(juntas & set(c)) >= 0.35 * max(len(juntas), len(set(c))):
            nota = votacao_ocr.parecidas(chaves, c)
            if nota > melhor:
                melhor, modelo = nota, (c, p)
    if melhor < 0.6:
        return paragrafo

    def cercada(i, j):
        """As duas palavras de cada lado são as do modelo."""
        lados = [chaves[i + d] == modelo[0][j + d] for d in (-2, -1, 1, 2) if 0 <= i + d < len(chaves) and 0 <= j + d < len(modelo[0])]
        return len(lados) >= 3 and all(lados)

    def certa(i, j):
        """A palavra `i` da leitura à vista da `j` do modelo."""
        x, y = lidas[i], modelo[1][j]
        a, b = votacao_ocr.chave(x), votacao_ocr.chave(y)
        if FIXA.search(x) or FIXA.search(y) or a in MESES_SEM_ACENTO or b in MESES_SEM_ACENTO:
            return x
        if a == b:
            return y if x.isupper() == y.isupper() else x
        if a in lexico:  # "ao uso de suas atribuições", "na data de ana publicação"
            return y if (a, b) in CONFUNDIDAS or len(a) <= 4 and len(b) <= 4 and not SIGLA.search(x) and cercada(i, j) else x
        if SIGLA.search(x):  # "SEPLAG" não vira "SETAD"
            return y if votacao_ocr.parecidas(a, b) >= 0.7 else x
        return y if votacao_ocr.parecidas(a, b) >= 0.5 or len(a) <= 5 and b in PARTICULAS else x

    saida = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, chaves, modelo[0], False).get_opcodes():
        a, b = lidas[i1:i2], modelo[1][j1:j2]
        if len(a) == len(b):
            saida += map(certa, range(i1, i2), range(j1, j2))
        elif (op == "replace" and len(b) < len(a) and not any(FIXA.search(w) or SIGLA.search(w) for w in a + b) and any(votacao_ocr.chave(w) not in lexico for w in a)
              and votacao_ocr.parecidas("".join(chaves[i1:i2]), "".join(modelo[0][j1:j2])) >= 0.75):  # "Exe cução"
            saida += b
        else:
            saida += [x for x in a if votacao_ocr.chave(x) or op != "delete"]  # sem as sujeiras: "|", ")", "'"
    return rotulo + " ".join(saida)


FIXA = re.compile(r"[\d#]|^\W*[IVXLC]{2,}\W*$")  # número, inclusive romano
SIGLA = re.compile(r"[A-ZÀ-Ü]{2}")
MESES_SEM_ACENTO = {votacao_ocr.chave(m) for m in MESES}
CONFUNDIDAS = {("so", "no"), ("ana", "sua")}  # "so uso de suas atribuições", "na data de ana publicação"
PARTICULAS = frozenset("a o as os e de da do das dos em no na nos nas ao aos à às que se sua seu suas seus por".split())
E_CARGO = re.compile(r"(?i)(?:sub-?)?secret[áa]ri[oa]\b|chefe d|(?:vice-)?prefeit[oa]\b|procurador|controlador|superintendente|president|diretor|coordenador|assessor|"
                     r"ouvidor|gestor|comandante")


def pares_de_assinatura(ps):
    """[(posição do nome, posição do cargo)] nos parágrafos do ato, do prefeito em diante."""
    i = next((i for i, p in enumerate(ps) if PREFEITO.search(p)), len(ps))
    return [(k, k + 1) for k in range(max(0, i - 1), len(ps) - 1) if e_nome(ps[k]) and not e_nome(ps[k + 1]) and len(ps[k + 1]) <= 110 and "|" not in ps[k + 1]]


def assinaturas_certas(corpos, lexico):
    """[(corpo, cargo que não se lê ou None)]: nomes e cargos na forma mais comum entre todos ("ABBEHUSEM", "Cbefe da Casa Civil"). Só muda
    palavra que não existe; o cargo todo ilegível ("Cheio de Cana Chril") vira o que a mesma pessoa tem nos outros atos."""
    textos, nomes, cargos = [corpo.split("\n\n") for corpo in corpos], collections.Counter(), collections.defaultdict(collections.Counter)
    for ps in textos:
        for n, c in pares_de_assinatura(ps):
            nomes[ps[n]] += 1
            cargos[ps[n]][ps[c]] += 1
    comuns = [n for n, vezes in nomes.items() if vezes >= 8]
    partes_de_nome = {w for n in comuns for w in n.split()}
    todos = collections.Counter(c for por_nome in cargos.values() for c in por_nome.elements())
    cargos_comuns = [c for c, vezes in todos.items() if vezes >= 8 and E_CARGO.match(c)]

    def mais_parecido(lido, certos, minimo, trocavel):
        """O de `certos` mais parecido com `lido` em que só mudam palavras de `trocavel`."""
        def so_muda_a_ilegivel(c):
            a, b = lido.split(), c.split()
            return len(a) == len(b) and all(x == y or votacao_ocr.chave(x) == votacao_ocr.chave(y) or trocavel(x, y) for x, y in zip(a, b))
        nota, certo = max(((votacao_ocr.parecidas(lido, c), c) for c in certos if so_muda_a_ilegivel(c)), default=(0, lido))
        return certo if nota >= minimo else lido

    def troca_no_cargo(x, y):
        """"Case" por "Casa" e "resistência" por "Assistência", mas não "Saúde" por "Fazenda" nem "Secretária" por "Secretário"."""
        a, b = votacao_ocr.chave(x), votacao_ocr.chave(y)
        return a not in lexico or a in PARTICULAS and b in PARTICULAS or a[:-1] != b[:-1] and votacao_ocr.parecidas(a, b) >= 0.7

    saida = []
    for ps in textos:
        ilegivel = None
        for n, c in pares_de_assinatura(ps):
            if ps[n] not in comuns:
                ps[n] = mais_parecido(ps[n], comuns, 0.8, lambda x, y: x not in partes_de_nome)
            if ps[c] not in cargos_comuns:
                ps[c] = mais_parecido(ps[c], cargos_comuns, 0.7, troca_no_cargo)
            if not E_CARGO.match(ps[c]):
                do_nome = [k for k, vezes in cargos.get(ps[n], {}).items() if vezes >= 8 and votacao_ocr.parecidas(k, ps[c]) >= 0.55]
                if len(do_nome) == 1:
                    ps[c] = do_nome[0]
                else:
                    ilegivel = ps[c]
        saida.append(("\n\n".join(ps), ilegivel))
    return saida


def fora_da_sequencia(aceitos):
    """Os (espécie, número) longe dos números das edições vizinhas: a leitura errou um algarismo. `aceitos` é {(espécie, número): [(edição, data, corpo)]}."""
    erradas = set()
    for especie in ESPECIES:
        pontos = sorted((v[0]["numero"], int(n), n) for (e, n), versoes in aceitos.items() if e == especie for v in versoes)
        for edicao, valor, numero in pontos:
            perto = sorted(b for a, b, _ in pontos if abs(a - edicao) <= 8)
            versao = next(v for v in aceitos[especie, numero] if v[0]["numero"] == edicao)
            if len(perto) >= 5 and abs(valor - perto[len(perto) // 2]) > 90 and not REPUBLICADO.search(versao[2][:1200]):
                erradas.add((especie, numero))
    return erradas


def legivel(corpo, lexico):
    palavras = [p for p in map(votacao_ocr.chave, re.split(r"[\s/-]+", corpo)) if len(p) > 3 and not re.search(r"\d", p)]
    return sum(p in lexico for p in palavras) / max(1, len(palavras))


# o decreto de um dispositivo só, sem "Art. 1º": "DECRETA: Fica aprovado o Regimento", "RESOLVE: Tornar sem efeito"
SEM_ARTIGOS = r"(?:\bDECRETA:|\bR ?E ?S ?O ?L ?V ?E ?:?)\s+(?:1º )?(?:Fica|[A-Z][a-z]+[aei]r )"


def falta_cargo(corpo):
    """No bloco das assinaturas há mais nomes que cargos: a leitura perdeu uma linha dele."""
    ps, nomes, cargos = corpo.split("\n\n"), 0, 0
    for p in ps[next((i for i, p in enumerate(ps) if PREFEITO.search(p)), len(ps)) + 1:]:
        if re.match(r"\W*A ?N ?E ?X ?O\b", p):
            break
        if e_nome(p):
            nomes += 1
        elif e_cargo(p) or CARGO_MAIUSCULO.match(p) or re.match(r"Secret[áa]ri[oa]\b|Chefe da|Procurador|Controlador|Superintendente|Presidente|Diretor", p):
            cargos += 1
        else:
            break
    return nomes > cargos


def conferir(especie, numero, na_epigrafe, corpo, edicao, lexico):
    """(data do ato, motivo de reter)."""
    if len(numero) != ESPECIES[especie][3] and not (especie == "LEI" and re.fullmatch(r"10\d{3}", numero)):
        return None, "o número da epígrafe não se lê"
    fecho = FECHO.search(re.sub(r"\s+", " ", corpo))
    no_fecho = data_por_extenso(fecho[1]) if fecho else None
    data = na_epigrafe or no_fecho
    if not data:
        return None, "sem data"
    if lexico and na_epigrafe and no_fecho and na_epigrafe != no_fecho:  # no texto digital, a diferença é da própria publicação
        return None, f"a epígrafe diz {na_epigrafe}, e o fecho, {no_fecho}"
    if not lexico and no_fecho and data > edicao["data"] >= no_fecho:
        data = no_fecho
    if not lexico and no_fecho and data[:4] != no_fecho[:4] == edicao["data"][:4]:  # "24 de maio de 2012" na epígrafe e 2013 no fecho
        data = no_fecho
    dias = (dt.date.fromisoformat(edicao["data"]) - dt.date.fromisoformat(data)).days
    if lexico and not (na_epigrafe and no_fecho) and dias > 10:
        return None, f"só se lê uma data, {data}, e ela está longe da edição, {edicao['data']}"
    if not (0 if lexico else -7) <= dias <= (45 if lexico or not REPUBLICADO.search(corpo[:1200]) else 1500):
        return None, f"a data {data} não combina com a da edição, {edicao['data']}"
    if not re.search(r"(?m)^\*\*Art(?:\.|igo) ?(?:1(?!\d)|[úÚ]nico)", corpo) and (lexico or re.search(r"(?m)^\*\*Art", corpo) or not re.search(SEM_ARTIGOS, corpo)):
        return None, "sem o art. 1º"
    ausente = leiaute_ocr.artigo_ausente(corpo)
    if ausente:
        return None, f"o art. {ausente} não aparece"
    if not PREFEITO.search(corpo):
        return None, "sem a assinatura do prefeito"
    if lexico and len(re.findall(r"(?m)^[OA] PREFEIT[OA] MUNICIPAL D", corpo)) > 1:
        return None, "dois atos no mesmo texto"
    if lexico and valor_que_nao_bate(corpo):
        return None, "o valor em algarismos não é o por extenso"
    if lexico and falta_cargo(corpo):
        return None, "falta o cargo de uma assinatura"
    parte = legivel(corpo, lexico) if lexico else 1
    if parte < 0.92:
        return None, f"pouco legível: {parte:.0%} das palavras estão no léxico"
    return data, None


def lexico_da_cidade(raiz=RAIZ):
    """As palavras, sem acento, de três ou mais leis e decretos de Salvador publicados em texto (de 2013 em diante)."""
    conta = collections.Counter()
    for pasta in ("leis-ordinarias", "leis-complementares", "decretos"):
        for ano in range(2013, 2027):
            for onde, _, nomes in os.walk(os.path.join(raiz, ACERVO, pasta, str(ano))):
                for nome in nomes:
                    with open(os.path.join(onde, nome), encoding="utf-8") as f:
                        conta.update({votacao_ocr.chave(p) for p in re.split(r"[\s/-]+", f.read().partition("\n---\n")[2])})
    return frozenset(p for p, n in conta.items() if n >= 3 and p)


def manifesto(pasta):
    """As edições baixadas, em ordem de data."""
    with open(os.path.join(pasta, "manifesto.jsonl"), encoding="utf-8") as f:
        edicoes = {e["titulo"]: e for e in map(json.loads, f)}
    for e in edicoes.values():
        e["baixado_em"] = dt.date.fromtimestamp(os.path.getmtime(os.path.join(pasta, e["titulo"] + ".pdf"))).isoformat()
    return sorted(edicoes.values(), key=lambda e: (e["data"], e["titulo"]))


REPUBLICADO = re.compile(r"(?i)\brepublicad[oa]s? (?:por|para|em virtude|integralmente|na [íi]ntegra)")


def escolher_versao(versoes):
    """De várias publicações do mesmo ato, a última que se diz republicação; sem ela, a primeira. Cada versão é (edição, data, corpo)."""
    return next((v for v in reversed(versoes) if REPUBLICADO.search(v[2][:1200])), versoes[0])


def documento(edicao, especie, numero, data, corpo, digital=False):
    """(caminho, texto) do Markdown do ato."""
    pasta, tipo, sigla, _ = ESPECIES[especie]
    codigo = f"DOM-{edicao['numero']}-{sigla}-{numero}"
    caminho = f"municipais/BA/salvador/{pasta}/{data[:4]}/{pasta}-{numero}-{data[:4]}-{codigo.lower()}.md"
    titulo = f"{tipo.replace(' Ordinária', '')} nº {numero}, de {int(data[8:])} de {MESES[int(data[5:7]) - 1]} de {data[:4]}"
    republicado = "; republicada por incorreção" if REPUBLICADO.search(corpo[:1200]) else ""
    if not digital:
        corpo = comum.AVISO_OCR + corpo + ("\n\n" + SEM_ANEXO.strip() if TEM_ANEXO.search(corpo) else "")
    corpo += "\n"
    campos = [("titulo", f'"{titulo}"'), ("tipo", f'"{tipo}"'), ("tipo_na_fonte", f'"{tipo}"'), ("numero", f'"{numero}"'), ("data", data),
              ("ano", f'"{data[:4]}"'), ("municipio", '"Salvador"'), ("uf", '"BA"'), ("codigo_ibge", '"2927408"'), ("revogada", "null"),
              ("versao_texto", f'"publicação original no Diário Oficial do Município{"" if digital else ", lida da imagem por OCR"}{republicado}"'),
              ("extrator", '"dom-salvador-v1"' if digital else '"salvador-ocr-v1"'), ("sha256_pdf", f'"{edicao["sha256"]}"'), ("sha256_texto", f'"{hashlib.sha256(corpo.encode()).hexdigest()}"'),
              ("publicacao", f'"DOM nº {edicao["numero"]} de {"/".join(reversed(edicao["data"].split("-")))}"'), ("data_publicacao", edicao["data"]),
              ("codigo_identificador", f'"{codigo}"'), ("fonte", f'"{edicao["url"]}"'), ("baixado_em", edicao["baixado_em"])]
    return caminho, "---\n" + "".join(f"{k}: {v}\n" for k, v in campos) + f"---\n\n# {titulo}\n\n{corpo}"


def gravar(documentos, detectado_por, estado=None, motivo=None):
    """Grava os Markdown [(edição, caminho, texto)] e põe no registro de pendências os que têm `estado` (todos) ou o aviso SEM_ANEXO."""
    registro = {e["path"]: e for e in pendencias_integralidade.ler(RAIZ)}
    for edicao, caminho, texto in documentos:
        destino = os.path.join(RAIZ, caminho)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "w", encoding="utf-8") as f:
            f.write(texto)
        sem_anexo = SEM_ANEXO.strip() in texto
        if estado or sem_anexo:
            registro[caminho] = {
                "path": caminho, "sha256_md": hashlib.sha256(texto.encode()).hexdigest(),
                "estado": estado or "suplemento_ausente_na_transcricao",
                "motivo": motivo or "O anexo do ato está na edição do Diário Oficial, e a leitura não o reproduz por inteiro: o arquivo avisa que ele falta.",
                "evidencia": {"fonte": edicao["url"], "sha256_fonte": edicao["sha256"],
                              "regra": "o ato cita um anexo que a leitura não achou ou não fechou" if not estado else "página escaneada, lida por OCR e conferida por regras",
                              "detectado_por": detectado_por, "trecho": {"anexo_transcrito": not sem_anexo}}}
    pendencias_integralidade.gravar(RAIZ, list(registro.values()), dt.date.today().isoformat())


def da_edicao(edicao, pasta, lexico):
    """[(espécie, número, data, corpo, motivo de reter)] dos atos da edição, ou None se falta a leitura."""
    leitura = os.path.join(pasta, "ocr", edicao["titulo"] + ".json.gz")
    if not os.path.exists(leitura):
        return None
    with gzip.open(leitura, "rt", encoding="utf-8") as f:
        lida = json.load(f)
    if not lida["paginas"]:
        return []
    texto, tabelas = texto_da_edicao(lida, camada(os.path.join(pasta, edicao["titulo"] + ".pdf")), lexico)
    saida = []
    for especie, numero, na_epigrafe, ato in pela_ordem(atos(texto)):
        corpo = para_md(ato.split(FIM)[0], tabelas, lexico=lexico)
        saida.append((especie, numero, *conferir(especie, numero, na_epigrafe, corpo, edicao, lexico), corpo))
    return saida


def epigrafe_limpa(corpo, chave, data):
    """A epígrafe por extenso quando o OCR a deixou ilegível ("DECRETO N° \\_21.293 de\\_.2.de.002 de 2011 '"): o número e a data já foram conferidos."""
    primeira, _, resto = corpo.partition("\n\n")
    especie, numero = chave
    colada = re.match(r"((?:DECRETO|LEI(?: COMPLEMENTAR)?) N.{3,60}?20\d\d)\b[\s.,'’\"\\_-]*(?=[A-ZÀ-Ü])(.+)", primeira, re.S)
    if colada:
        primeira, resto = colada[1], f"{colada[2]}\n\n{resto}"
        corpo = f"{primeira}\n\n{resto}"
    primeira = re.sub(r" de[ .,_\\'’-]+(?=\d)| de[.,_\\'’-]+ *(?=[a-zç])", " de ", re.sub(r"(?<=\d)[ .,_\\'’-]{2,}(?=de )", " ", primeira)).strip(" '\"’|")
    corpo = f"{primeira}\n\n{resto}"
    if re.match(r"DECRETO Nº \d\d\.\d{3},? de \d{1,2}º? de [a-zç]+ de \d{4}\.?$|LEI(?: COMPLEMENTAR)? Nº [\d.]+ ?/ ?\d{4}\.?$", primeira) and re.sub(r"\D", "", primeira).startswith(numero):
        return corpo
    com_ponto = f"{int(numero):,}".replace(",", ".") if len(numero) > 3 else numero
    limpa = (f"DECRETO Nº {com_ponto} de {data[8:]} de {MESES[int(data[5:7]) - 1]} de {data[:4]}" if especie == "DECRETO" else f"{especie} Nº {com_ponto}/{data[:4]}")
    return f"{limpa}\n\n{resto}" if len(primeira) < 75 else corpo


def numeros_publicados(pasta):
    achados = set()
    for _, _, nomes in os.walk(os.path.join(RAIZ, ACERVO, pasta)):
        achados |= {int(m[1]) for nome in nomes for m in [re.match(rf"{pasta}-(\d+)-", nome)] if m}
    return achados


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pasta", required=True)
    p.add_argument("--edicoes", help="só estas, pelo número, separadas por vírgula")
    p.add_argument("--ler", action="store_true")
    p.add_argument("--ate", default="2012-05-17", help="a última edição escaneada")
    p.add_argument("--mostrar", action="store_true")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    edicoes = [e for e in manifesto(a.pasta) if e["data"] <= a.ate and (not a.edicoes or str(e["numero"]) in a.edicoes.split(","))]
    if a.ler:
        paginas = 0
        with concurrent.futures.ProcessPoolExecutor(8) as ex:
            for i, n in enumerate(ex.map(functools.partial(ler_edicao, pasta=a.pasta), edicoes), 1):
                paginas += n
                if i % 20 == 0 or i == len(edicoes):
                    print(dt.datetime.now().strftime("%H:%M:%S"), i, "de", len(edicoes), "edições;", paginas, "páginas lidas", flush=True)
        return
    conta, motivos, falhas, aceitos, lexico = collections.Counter(), collections.Counter(), [], collections.defaultdict(list), lexico_da_cidade()
    with concurrent.futures.ProcessPoolExecutor(8) as ex:
        for e, achados in zip(edicoes, ex.map(functools.partial(da_edicao, pasta=a.pasta, lexico=lexico), edicoes)):
            if achados is None:
                conta["edição sem leitura"] += 1
                continue
            for especie, numero, data, motivo, corpo in achados:
                conta["retido" if motivo else especie] += 1
                if motivo:
                    motivos[re.sub(r"\d+", "#", motivo)] += 1
                    falhas.append({"edicao": e["titulo"], "especie": especie, "numero": numero, "motivo": motivo})
                else:
                    aceitos[especie, numero].append((e, data, corpo))
                if a.mostrar:
                    print(f"\n######## {e['titulo']} {especie} {numero} {data} {motivo or ''}\n{corpo}")
    print(dict(conta), len(aceitos), "atos distintos")
    for motivo, n in motivos.most_common():
        print(f"  {n:5d}  {motivo}")
    publicados = {pasta: numeros_publicados(pasta) for pasta, *_ in ESPECIES.values()}
    erradas = fora_da_sequencia(aceitos)
    print(len(erradas), "com número fora da sequência:", *(n for _, n in sorted(erradas)))
    for k in erradas:
        falhas += [{"edicao": e["titulo"], "especie": k[0], "numero": k[1], "motivo": "o número não combina com os das edições vizinhas"} for e, _, _ in aceitos.pop(k)]
    novos = {k: escolher_versao(v) for k, v in sorted(aceitos.items()) if int(k[1]) not in publicados[ESPECIES[k[0]][0]]}
    for (k, (e, data, _)), (corpo, ilegivel) in zip(list(novos.items()), assinaturas_certas([v[2] for v in novos.values()], lexico)):
        novos[k] = (e, data, epigrafe_limpa(corpo, k, data))
        if ilegivel:
            print("cargo ilegível", e["titulo"], *k, ilegivel)
            falhas.append({"edicao": e["titulo"], "especie": k[0], "numero": k[1], "motivo": "o cargo de uma assinatura não se lê"})
            del novos[k], aceitos[k]
    print(len(novos), "ainda não estão no acervo")
    if a.gravar:
        gravar([(e, *documento(e, *k, data, corpo)) for k, (e, data, corpo) in novos.items()], f"scripts/salvador_ocr.py, {dt.date.today().isoformat()}",
               "texto_por_ocr_sem_revisao", "O Diário desta data é uma imagem: o texto saiu do OCR, conferido por regras, sem revisão humana.")
        falhas = [f for f in falhas if (f["especie"], f["numero"]) not in aceitos and int(f["numero"] or 0) not in publicados[ESPECIES[f["especie"]][0]]]
        with open(os.path.join(RAIZ, ACERVO, "_falhas-ocr.jsonl"), "w", encoding="utf-8") as f:
            f.write("".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in falhas))


if __name__ == "__main__":
    main()
