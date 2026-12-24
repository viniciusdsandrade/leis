"""Salvador: as leis e os decretos de 2011 e 2012, lidos por OCR das edições do Diário Oficial que só existem como imagem.

Até 2012 o Diário era escaneado. A camada de texto do PDF troca letras e até o número do ato ("LEI N" 8.1&412012"), e por isso a coleta
antiga (`baixar_dioly.py`) perdeu a maior parte deles ou colou um no fim do outro. Aqui a página é endireitada e partida em colunas
(`pagina_escaneada.py`), cada peça é lida três vezes pelo Vision, e a camada do PDF vota junto, palavra a palavra (`votacao_ocr.py`).

O ato vai da epígrafe às assinaturas. Entra se tem o número e a data plausíveis, os artigos em sequência, a assinatura do prefeito e o
texto legível; o que não passa fica em `municipais/BA/salvador/_falhas-ocr.jsonl`. O anexo depois das assinaturas não é transcrito, e o
texto diz isso. Todos vão para o registro de pendências, no estado `texto_por_ocr_sem_revisao`.

    python3 -I scripts/salvador_ocr.py --pasta PASTA --ler      # faz as leituras que faltam (só no macOS)
    python3 -I scripts/salvador_ocr.py --pasta PASTA            # confere e conta

`--pasta` tem os PDFs, o `manifesto.jsonl` (título, número, data, endereço e SHA-256 de cada edição) e as leituras, em `ocr/`."""
import argparse
import collections
import concurrent.futures
import datetime as dt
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
EPIGRAFE = re.compile(r"(?m)^\W{0,3}(LEI COMPLEMENTAR|LEI|DECRETO) +[NM][^\d\n]{0,5}(\d\d?\. \d{3}|\d[\d.,]{1,6})(?=\D|$)([^\n]*)")
PREFEITO = re.compile(r"(?mi)^\W{0,3}(?:Vice-)?Prefeit[oa](?:,? em exerc[íi]cio)?\W{0,3}$")
FECHO = re.compile(r"(?i)\bGABINETE D[OE] PREFEITO\b.{0,60}?\bem\b(.{8,60}?\d{4})")
DATA = re.compile(r"(?i)(\d{1,2})\s?[ºo°ª]?\s*de\s*([a-zç]{4,9})\s*de\s*(20\d\d)")
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
# em maiúsculas depois da assinatura, mas não é nome de gente
NAO_E_NOME = re.compile(r"\b(?:CASA CIVIL|DECRETOS?|LEIS?|ANEXOS?|TABELAS?|QUADROS?|SECRETARIA|GABINETE|PORTARIAS?|RESOLU|ATOS?|PODER|EXTRATOS?|AVISOS?|CONSELHO|"
                        r"REGULAMENTO|REGIMENTO|ESTATUTO|RETIFICA|ERRATA|MUNICIPAL|MUNIC[IÍ]PIO|EXERC[IÍ]CIO|OR[CÇ]AMENTO|PLANO)")
TEM_ANEXO = re.compile(r"(?i)\banexos?\b[^.;]{0,40}\b(?:deste|desta|a este|a esta|do presente|da presente|ao presente|[àa] presente|que (?:a|o|com))|"
                       r"\b(?:constantes? d[oe]s?|na forma d[oe]s?|conforme|nos termos d[oe]s?) anexos?\b|\banexos? (?:[úu]nico|[IVX1l]{1,4})\b")
SEM_ANEXO = "> O anexo deste ato não foi transcrito. Está na edição do Diário Oficial indicada na fonte.\n"


def data_por_extenso(texto):
    """A primeira data do trecho, em AAAA-MM-DD; o OCR pode ter errado uma letra do mês."""
    for m in DATA.finditer(texto):
        mes = mes_do_nome(m[2], aproximado=True)
        if mes and 1 <= int(m[1]) <= 31:
            return f"{m[3]}-{mes:02d}-{int(m[1]):02d}"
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


def fica_aberto(pagina):
    """Se o último ato que começa na página não chega nela à assinatura do prefeito; None quando nenhum começa."""
    texto = "\n".join(c[-1] for _, peca in pagina["leituras"][0] for c in map(tuple, leitura_dupla._caixas(peca["t"])))
    achados = list(EPIGRAFE.finditer(texto))
    return not PREFEITO.search(texto, achados[-1].end() if achados else 0), bool(achados)


def ler_edicao(edicao, pasta):
    """Lê as páginas em que começa uma lei ou decreto, e as seguintes até a assinatura do prefeito."""
    pdf, destino = os.path.join(pasta, edicao["titulo"] + ".pdf"), os.path.join(pasta, "ocr", edicao["titulo"] + ".json.gz")
    if os.path.exists(destino) or not escaneada(pdf):
        return 0
    textos, paginas = camada(pdf), {}
    with tempfile.TemporaryDirectory() as tmp:
        for n in (n for n, texto in enumerate(textos, 1) if EPIGRAFE_NA_CAMADA.search(texto)):
            while n <= len(textos) and n not in paginas:
                paginas[n] = ler_pagina(pdf, n, tmp)
                aberto, comeca = fica_aberto(paginas[n])
                # a página seguinte continua o ato se traz artigo ou assinatura: o anexo longo não se lê
                if not aberto or not (comeca or re.search(r"(?m)^\W{0,3}Art", textos[n - 1])):
                    break
                n += 1
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with gzip.open(destino + ".parte", "wt", encoding="utf-8") as f:
        json.dump({"sha256": edicao["sha256"], "paginas": paginas}, f, ensure_ascii=False)
    os.replace(destino + ".parte", destino)
    return len(paginas)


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
    """Os nomes, cada um com o seu cargo embaixo, mesmo quando há dois lado a lado."""
    blocos = []  # [[(x, [nome, cargo])]] de cada fileira
    for linha in linhas:
        partes = pedacos(linha)
        if e_nome(partes[0][1]):
            blocos.append([(x, [t, ""]) for x, t in partes])
        elif blocos:
            for x, t in partes:
                dono = max((b for b in blocos[-1] if b[0] <= x + 0.12), key=lambda b: b[0], default=blocos[-1][0])
                dono[1][1] = f"{dono[1][1]} {t}".strip()
    return "\n\n".join(p for bloco in blocos for _, par in bloco for p in par if p)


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
                    if not re.match(r"PMS\b", texto) and (e_nome(primeiro) or blocos[-1][1] and e_cargo(primeiro)):
                        blocos[-1][1].append(linha)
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


def atos(texto):
    """[(espécie, número, data da epígrafe, texto)] do texto da edição."""
    achadas = [m for m in EPIGRAFE.finditer(texto) if re.search(r"(?i)\bPREFEIT[OA]\b|\bC[ÂA]MARA\b", texto[m.end():m.end() + 1500])]
    lista = []
    for m, seguinte in zip(achadas, achadas[1:] + [None]):
        bloco = texto[m.start():seguinte.start() if seguinte else len(texto)]
        ato = re.sub(r"\A\W+", "", bloco)
        lista.append((m[1], re.sub(r"\D", "", m[2])[:ESPECIES[m[1]][3]], data_por_extenso(m[3]), ato))
    return lista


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
    texto = re.sub(r"(?<=[a-zà-ú,;] )0(?= [a-zà-ú]{3,})", "o", texto)
    return romanos(texto)


ROTULO = re.compile(r"\W{0,6}(?:Art\.? ?[\dúÚ]|§ ?\d{1,2}[º°.]?(?! ?[,d]\w?)|Par[áa]grafo|[IVXLC]{1,6} ?[-–—.)]|[a-z] ?\)|\d{1,3} ?[-–—.)]|[•·|>#])")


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


def para_md(ato, tabelas, digital=False):
    texto = separar_preambulo(ato) if digital else leiaute_ocr.rotulos_em_sequencia(leiaute_ocr.separar_artigos(separar_preambulo(acertos(ato))))
    corpo = juntar_partidas(comum.texto_pdf_para_md(texto, manter_numeros=True).strip())
    corpo = re.sub(r"(?<=\S) (?=Artigo \d{1,2} ?º ?[-–])", "\n\n", corpo)
    corpo = re.sub(r"(?m)^(Artigo (?:\d{1,3} ?[º°]?|[úÚ]nico)) ?[-–—.]* *(?=\S)", r"**\1** - ", corpo)
    return leiaute_ocr.com_tabelas(corpo, tabelas).strip()


def legivel(corpo, lexico):
    palavras = [p for p in map(votacao_ocr.chave, re.split(r"[\s/-]+", corpo)) if len(p) > 3 and not re.search(r"\d", p)]
    return sum(p in lexico for p in palavras) / max(1, len(palavras))


def falta_cargo(corpo):
    """No bloco das assinaturas há mais nomes que cargos: a leitura perdeu uma linha dele."""
    ps, nomes, cargos = corpo.split("\n\n"), 0, 0
    for p in ps[next((i for i, p in enumerate(ps) if PREFEITO.search(p)), len(ps)) + 1:]:
        if re.match(r"\W*A ?N ?E ?X ?O\b", p):
            break
        if e_nome(p):
            nomes += 1
        elif e_cargo(p) or re.match(r"Secret[áa]ri[oa]\b|Chefe da|Procurador|Controlador|Superintendente|Presidente|Diretor", p):
            cargos += 1
        else:
            break
    return nomes > cargos


def conferir(especie, numero, na_epigrafe, corpo, edicao, lexico):
    """(data do ato, motivo de reter)."""
    if len(numero) != ESPECIES[especie][3]:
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
    dias = (dt.date.fromisoformat(edicao["data"]) - dt.date.fromisoformat(data)).days
    if not (0 if lexico else -7) <= dias <= (45 if lexico or not REPUBLICADO.search(corpo[:1200]) else 1500):
        return None, f"a data {data} não combina com a da edição, {edicao['data']}"
    if not re.search(r"(?m)^\*\*Art(?:\.|igo) ?(?:1(?!\d)|[úÚ]nico)", corpo):
        return None, "sem o art. 1º"
    ausente = leiaute_ocr.artigo_ausente(corpo)
    if ausente:
        return None, f"o art. {ausente} não aparece"
    if not PREFEITO.search(corpo):
        return None, "sem a assinatura do prefeito"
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
    for especie, numero, na_epigrafe, ato in atos(texto):
        corpo = para_md(ato.split(FIM)[0], tabelas)
        saida.append((especie, numero, *conferir(especie, numero, na_epigrafe, corpo, edicao, lexico), corpo))
    return saida


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pasta", required=True)
    p.add_argument("--edicoes", help="só estas, pelo número, separadas por vírgula")
    p.add_argument("--ler", action="store_true")
    p.add_argument("--mostrar", action="store_true")
    a = p.parse_args(argv)
    edicoes = [e for e in manifesto(a.pasta) if not a.edicoes or str(e["numero"]) in a.edicoes.split(",")]
    if a.ler:
        paginas = 0
        with concurrent.futures.ProcessPoolExecutor(8) as ex:
            for i, n in enumerate(ex.map(functools.partial(ler_edicao, pasta=a.pasta), edicoes), 1):
                paginas += n
                if i % 20 == 0 or i == len(edicoes):
                    print(dt.datetime.now().strftime("%H:%M:%S"), i, "de", len(edicoes), "edições;", paginas, "páginas lidas", flush=True)
        return
    conta, motivos, falhas, aceitos = collections.Counter(), collections.Counter(), [], collections.defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(8) as ex:
        for e, achados in zip(edicoes, ex.map(functools.partial(da_edicao, pasta=a.pasta, lexico=lexico_da_cidade()), edicoes)):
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


if __name__ == "__main__":
    main()
