"""Sergipe: os decretos numerados do LegisOn, o Portal da Legislação do Governo de Sergipe, da PGE-SE.

Fonte: https://legislacao.se.gov.br, com a API pública em https://api.legislacao.se.gov.br/api/v1/. Em dezembro de 2026,
o índice tinha 29.517 decretos numerados (29.519 linhas: duas se repetem por inteiro), quase todos de 1978 em diante. A
Assembleia (spl_agape.py) não tem decreto do Executivo.

Índice: a exportação em CSV (/public/acts/export/Csv?TypeAct=4), numa requisição, com o número, a ementa, as tags, a
data do ato e a de publicação de cada decreto, separados por "|". O CSV não traz o id do ato.
Texto: o detalhe (/public/act/details?Number=N&ActTypeId=4) traz o id do ato e a URL do PDF original no MinIO
(api.staging.pge.se.gov.br), pré-assinada e válida por 1 hora; o PDF se baixa logo depois. São 2 pedidos por decreto.
O detalhe se pede pelo número, e não pelo id. Dos números repetidos (os 1 a 10, que existem em 1951, em 1955 e em 2022,
e 7 pares), a rota devolve um só, e os outros ficam retidos.

robots.txt, lido em 7/12/2026: legislacao.se.gov.br devolve o index.html do SPA no lugar do arquivo, e os dois hosts da
API dão 404. Nenhum veda caminho nem pede intervalo. Os pedidos passam pelo RedeConformeRobots, a 0,5 por segundo em
cada um dos dois hosts da coleta: os dois são da PGE-SE, e juntos não passam de 1 pedido por segundo. A recusa (HTTP
401, 403 ou 429) e a página (de desafio, de captcha) no lugar do JSON ou do PDF param a coleta.

O texto é o do PDF original, o ato como publicado. Dos 588 decretos consolidados, a fonte tem também o compilado, que
aqui não se usa: ele pode trazer a redação revogada riscada. O `versao_texto` desses avisa que o compilado existe.
- PDF nascido do Word (de ~2014 em diante): o texto do PDF, sem o carimbo que o portal põe em cada página ("Extraído do
  Portal de Legislação..."). Entra se, no começo, o número do decreto vem depois de "DECRETO", se a data do ato aparece
  por extenso no começo ou no fim, se não há a epígrafe de outro decreto e se nada está riscado no PDF.
- PDF escaneado (página coberta por imagem, quase tudo até ~2013): o texto é a camada de OCR que a fonte pôs no PDF,
  com o aviso de OCR. Na amostra, a camada trazia a página inteira, e o OCR do Vision ora lia melhor, ora pulava linhas.
  - Legibilidade: ao menos 85% das palavras de quatro letras ou mais da camada, sem acento, têm de estar no léxico de
    3.000 decretos estaduais de outras UFs sem OCR (LEXICO, da etapa lexico). Na amostra, os escaneados que se leem
    ficaram de 85,4% a 94,9%, e os nascidos do Word, de 89,6% a 98,0%.
  - Identidade: o OCR erra justamente o número e a data, que no original vêm muitas vezes carimbados ou à mão; na
    amostra, a camada não trouxe o número de nenhum escaneado. O que confere a identidade é o OCR do Vision da primeira
    página, que lê a epígrafe e não entra no texto. O escaneado entra se o número do decreto aparece depois de
    "DECRETO", na camada ou no Vision, ou se aparecem a data do ato e a ementa do índice (semelhança de 0,8 com o
    começo do texto). A data sozinha não distingue os decretos do mesmo dia.
  - Fica retido também o PDF com página escaneada sem camada de OCR e o de camada com as letras separadas
    ("S e c r e t a r i a").
  - A camada lê o "º" dos títulos de artigo como 0, 2 ou 9 ("Art. 12", "Art. 20", "Art. 39"). O corrigir_ocr.py devolve
    o 1º, o 2º e o 3º quando os títulos, do primeiro ao último, formam a sequência 1, 2, 3... (corrigir_titulos); senão,
    corrige só a corrida 19, 29, 39... (corrigir).
Em todos, alguma linha do texto tem de começar com artigo. O que não passa fica retido, com o motivo, em
estaduais/SE/_falhas.jsonl, e o PDF fica no cache.

O escaneado que passa ganha o texto, com o aviso, mas entra no registro de pendências, no estado
texto_por_ocr_sem_revisao, e fica fora do progresso até alguém conferir: é o que o go_ocr.py faz com os atos de Goiás
por OCR (opção 3 do piloto de 6/12/2026). O manifesto estaduais/SE/_ocr_sem_revisao.jsonl traz, de cada um, o PDF, o
hash dele e as medidas da trava, e a pendência aponta o manifesto pelo hash. O nascido do Word conta no progresso.

Etapas, retomáveis pelo cache (estaduais/SE/_fonte/legison/):
    python3 -I scripts/estados/se.py indice                 # o CSV, para estaduais/SE/_indice/
    python3 -I scripts/estados/se.py lexico                 # o léxico da trava de legibilidade, do acervo no Git
    python3 -I scripts/estados/se.py baixar [filtros]       # o detalhe e o PDF de cada decreto, para o cache
    python3 -I scripts/estados/se.py converter [filtros]    # do cache para o Markdown, sem rede
    python3 -I scripts/estados/se.py coletar [filtros]      # baixar e converter, decreto a decreto
    python3 -I scripts/estados/se.py pendencias             # refaz o manifesto e as pendências dos escaneados
Filtros: --anos 1990-1999, --numeros 1622,13630 e --limite N. O decreto que já tem Markdown fica como está.
"""
import argparse
import collections
import csv
import datetime as dt
import difflib
import glob
import hashlib
import io
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unicodedata
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum import (OCR_BIN, RAIZ_ESTADUAIS, caminhos, executar, gravar, ocr_disponivel, ocr_pdf,  # noqa: E402
                   texto_pdf_para_md)
from corrigir_ocr import corrigir, corrigir_titulos, numeros, quantos_converter  # noqa: E402
import pendencias_integralidade  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

UF = "SE"
API = "https://api.legislacao.se.gov.br/api/v1/public"
CSV_URL = f"{API}/acts/export/Csv?TypeAct=4"
PAGINA = "https://legislacao.se.gov.br/decreto-numerado/{numero}"
PASTA, TIPO, PREFIXO = "decretos", "Decreto", "dec"
INDICE = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "legison-decretos.csv")
CACHE = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "legison")
COLUNAS = ["Tipo de Ato", "Número", "Ementa", "Tags", "Consolidado", "Data do Ato", "Data de Publicação",
           "Data de Cadastro"]
RITMO = 0.5  # pedidos por segundo em cada host; os dois hosts da coleta somam no máximo 1
VERSAO = "original (PDF do ato no LegisOn)"
VERSAO_CONSOLIDADO = "original (PDF do ato no LegisOn; a fonte tem também o texto compilado)"
AVISO = ("> Texto obtido por OCR a partir de PDF escaneado, da camada de texto que a fonte pôs no PDF, sem revisão; "
         "pode conter erros de reconhecimento. O número e a data do cabeçalho vêm do índice da fonte.\n\n")
CARIMBO = re.compile(r"[ \t]*Extraído do Portal de Legislação do Governo de Sergipe\s*-\s*LegisOn\s+"
                     r"https?://legislacao\.se\.gov\.br/?[ \t]*")
MESES = ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
         "novembro", "dezembro"]
NUMERO = re.compile(r"(\d+)\s*[-/]?\s*([a-z]?)")
EPIGRAFE = re.compile(r"(?m)^[ \t\f]*DECRETO\s+N\s*[º°oO.]{0,3}\s*(\d[\d.]*\d|\d)\s*(?:[-/]\s*[A-Z]\b)?\s*,?\s*DE\s+"
                      r"(\d{1,2})\s*[º°O]?\s+DE\s+([A-ZÇ]+)\s+DE\s+(\d{4})")
ARTIGO = re.compile(r"(?m)^\s*(?:art(?:igo)?\b\s*\.?\s*\d|artigo\s+unico\b)")
COBERTURA_ESCANEADA = 0.3  # imagem que cobre 30% da página ou mais: página escaneada (o brasão fica em ~1%)
SEMELHANCA_EMENTA = 0.8
LETRAS_SOLTAS = 0.4  # na amostra, de 9% a 29% nas camadas que se leem; 62% na que separa as letras
LEXICO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados",
                      "lexico-decretos-estaduais-20261207.txt")
LEXICO_ATOS, LEXICO_SEMENTE, LEXICO_MINIMO_DE_ATOS = 3000, 7, 3
DECRETO_DE_OUTRA_UF = re.compile(rf"estaduais/(?!{UF}/)[A-Z]{{2}}/decretos/.+\.md")
LEGIBILIDADE_MINIMA = 0.85
PALAVRA_LONGA = re.compile(r"[a-z]{4,}")
ESTADO = "texto_por_ocr_sem_revisao"
MOTIVO_PENDENCIA = ("O texto do decreto veio da camada de OCR que a fonte pôs no PDF escaneado, sem revisão: pode ter erro "
                    "de reconhecimento, inclusive nos números.")
REGRA = ("scripts/estados/se.py: o decreto escaneado cujo OCR passa na trava entra com o texto e o aviso de OCR, e fica "
         "fora do progresso até ser conferido, como os atos de Goiás por OCR (go_ocr.py, piloto de 6/12/2026)")
MOTIVO_DA_IMAGEM = ("O texto do decreto veio do OCR da imagem do PDF escaneado, sem revisão: pode ter erro de reconhecimento, "
                    "inclusive nos números e nos nomes de quem assina.")
REGRA_DA_IMAGEM = ("scripts/estados/se_ocr.py: o decreto cuja camada de OCR não se lê entra com a leitura dupla da imagem, se ela se lê e traz "
                   "dois destes dados do índice (o número, a data e a ementa), e fica fora do progresso até ser conferido")


class Recusa(RuntimeError):
    """A fonte recusou o pedido ou devolveu outra coisa no lugar do conteúdo: a coleta para."""


_rede = None
_lexico = None
_trava_rede = threading.Lock()
_trava_manifesto = threading.Lock()
_travas = {}
PARAR = threading.Event()


def rede():
    global _rede
    with _trava_rede:
        if _rede is None:
            _rede = RedeConformeRobots(rps=RITMO)
        return _rede


# --- índice -------------------------------------------------------------------------------------------------------

def data_iso(texto, hoje=None):
    """'02/12/2026' -> '2026-12-02'; None quando não é data, é anterior a 1890 ou é futura."""
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", (texto or "").strip())
    if not m:
        return None
    try:
        data = dt.date(int(m[3]), int(m[2]), int(m[1]))
    except ValueError:
        return None
    return data.isoformat() if 1890 <= data.year and data <= (hoje or dt.date.today()) else None


# (número, data do ato no índice): a data certa. O texto do decreto e os de número vizinho a confirmam; a ficha repete o erro do índice.
DATA_ERRADA = {
    ("6846", "14/05/1985"): "1985-02-14", ("7630", "13/12/1986"): "1986-02-13", ("8020", "18/12/1986"): "1986-09-18",
    ("8102", "17/02/1986"): "1986-10-17", ("8204", "04/05/1986"): "1986-12-04",
    ("5897", "30/09/1893"): "1983-09-30", ("6511", "17/12/1984"): "1984-09-17", ("7029", "17/12/1985"): "1985-06-17",
    ("7896", "04/01/1986"): "1986-07-04", ("10378", "07/10/1989"): "1989-04-07", ("13547", "19/09/1993"): "1993-03-19",
    ("13625", "30/01/1993"): "1993-04-30", ("14864", "23/04/1994"): "1994-08-23", ("14866", "23/04/1994"): "1994-08-23",
    ("14867", "23/04/1994"): "1994-08-23", ("30823", "21/09/1992"): "2017-09-21", ("30877", "19/10/2018"): "2017-10-19",
    ("40675", "21/09/2021"): "2020-09-21",
    ("29030", "05/02/2023"): "2013-02-05",  # o decreto escreve "5 de janeiro de 2013", mas os de número 29.028 a 29.031 são de 5 de fevereiro
}


def ler_indice(dados):
    """Os decretos do CSV do LegisOn (os bytes do arquivo), na ordem dele."""
    linhas = list(csv.reader(io.StringIO(dados.decode("utf-8-sig"), newline=""), delimiter="|", quotechar='"'))
    if not linhas or linhas[0] != COLUNAS:
        raise RuntimeError(f"cabeçalho inesperado no CSV do LegisOn: {linhas[0] if linhas else None}")
    itens = []
    for n, campos in enumerate(linhas[1:], 2):
        if len(campos) != len(COLUNAS):
            raise RuntimeError(f"linha {n} do CSV do LegisOn com {len(campos)} campos")
        tipo, numero, ementa, tags, consolidado, data, publicacao, cadastro = (c.strip() for c in campos)
        if tipo != "Decreto Numerado":
            raise RuntimeError(f"linha {n} do CSV do LegisOn com o tipo {tipo!r}")
        itens.append({
            "numero": numero, "ementa": " ".join(ementa.split()), "tags": [t.strip() for t in tags.split(",") if t.strip()],
            "consolidado": consolidado == "SIM", "data_no_indice": data, "data": DATA_ERRADA.get((numero, data)) or data_iso(data),
            "publicacao": data_iso(publicacao), "cadastro": data_iso(cadastro),
        })
    return itens


def baixar_indice():
    status, dados, ctype = pedir(CSV_URL, "text/csv, */*")
    if status != 200 or not ctype.startswith("text/csv"):
        raise Recusa(f"o CSV do LegisOn não veio (HTTP {status}, {ctype or 'sem tipo'})")
    ler_indice(dados)  # confere o formato antes de trocar o índice guardado
    gravar_bytes(INDICE, dados)
    return dados


def indice():
    if not os.path.exists(INDICE):
        raise SystemExit(f"falta o índice {INDICE}: rode a etapa indice")
    with open(INDICE, "rb") as f:
        return ler_indice(f.read())


def selecionar(itens, anos=None, numeros_=(), limite=0):
    """Os decretos do índice sem repetição de número e data, filtrados pelo ano do ato e pelo número."""
    vistos, escolhidos = set(), []
    for it in itens:
        if (it["numero"], it["data_no_indice"]) in vistos:
            continue
        vistos.add((it["numero"], it["data_no_indice"]))
        if anos and not (it["data"] and anos[0] <= int(it["data"][:4]) <= anos[1]):
            continue
        if numeros_ and it["numero"] not in numeros_:
            continue
        escolhidos.append(it)
    return escolhidos[:limite] if limite else escolhidos


def retido_sem_pedido(it):
    """O motivo de reter o decreto antes de qualquer pedido, ou None."""
    if not it["data"]:
        return f"data do ato inválida no índice: {it['data_no_indice']}"
    if not NUMERO.fullmatch(normalizar(it["numero"])):
        return f"número fora do padrão no índice (registro de anexo?): {it['numero']}"
    return None


# --- rede e cache -------------------------------------------------------------------------------------------------

def chave(numero):
    """O número como pedaço de nome de arquivo: '26007/A' -> '26007-a'."""
    return re.sub(r"[^0-9a-z]+", "-", numero.lower()).strip("-")


def caminho_detalhe(numero):
    return os.path.join(CACHE, "detalhes", chave(numero) + ".json")


def caminho_pdf(id_ato, arquivo):
    nome = re.sub(r"[^\w.-]+", "_", arquivo.get("nomeArquivo") or "arquivo.pdf")
    return os.path.join(CACHE, "pdf", f"{id_ato}-{nome}")


def gravar_bytes(caminho, dados):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho + ".tmp", "wb") as f:
        f.write(dados)
    os.replace(caminho + ".tmp", caminho)


def pedir(url, accept):
    """(status, bytes, content-type) do pedido; Recusa quando a fonte recusa ou limita o acesso."""
    try:
        status, dados, ctype = rede().get(url, accept=accept, tentativas=3, timeout=300)
    except RuntimeError as e:
        if re.search(r"HTTP Error (?:401|403|429)\b", str(e)):
            raise Recusa(f"a fonte recusou o acesso: {url.split('?')[0]}: {e}") from e
        raise
    if status in (401, 403, 429):
        raise Recusa(f"a fonte recusou o acesso (HTTP {status}): {url.split('?')[0]}")
    return status, dados, ctype


def arquivo_original(det):
    arquivo = det.get("arquivo") or None
    return arquivo if arquivo and arquivo.get("caminho") else None


def baixar_detalhe(numero):
    """O detalhe do decreto, pelo número, e o PDF original que ele aponta, para o cache. A URL do PDF vale 1 hora: o PDF
    se baixa logo depois do detalhe, e o detalhe só vai para o cache depois do PDF, para que nunca se use URL vencida."""
    arq = caminho_detalhe(numero)
    if os.path.exists(arq):
        return
    url = f"{API}/act/details?Number={quote(numero, safe='')}&ActTypeId=4"
    status, dados, ctype = pedir(url, "application/json")
    if status in (400, 404, 410):
        gravar_bytes(arq, json.dumps({"_http": status}).encode())
        return
    if status != 200 or "json" not in ctype:
        raise Recusa(f"o detalhe do decreto {numero} não veio em JSON (HTTP {status}, {ctype or 'sem tipo'})")
    det = json.loads(dados).get("data") or {}
    arquivo = arquivo_original(det) if det.get("disponivel") else None
    if arquivo and not os.path.exists(destino := caminho_pdf(det.get("id"), arquivo)):
        status, pdf, ctype = pedir(arquivo["caminho"], "application/pdf")
        if status == 200 and pdf.startswith(b"%PDF"):
            gravar_bytes(destino, pdf)
        elif status == 200 and ("html" in ctype or b"<html" in pdf[:2000].lower()):
            raise Recusa(f"o MinIO devolveu uma página no lugar do PDF do decreto {numero}")
        elif status == 404:
            gravar_bytes(destino + ".http404", b"")  # o MinIO não tem o objeto que o detalhe aponta
        else:
            raise RuntimeError(f"PDF do decreto {numero}: HTTP {status}, {ctype or 'sem tipo'}, {len(pdf)} bytes")
    gravar_bytes(arq, dados)


def trava_do(numero):
    """Uma trava por número: os decretos com o mesmo número dividem o detalhe, que se pede uma vez só."""
    with _trava_rede:
        return _travas.setdefault(numero, threading.Lock())


# --- conversão ----------------------------------------------------------------------------------------------------

def normalizar(s):
    """Minúsculas e sem acento; o º e o ° somem."""
    return unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()


def cobertura_de_imagens(lista, info):
    """{página: fração da área coberta por imagens}, da saída do `pdfimages -list` e do `pdfinfo -f 1 -l 99999`. A área
    vem da resolução com que a imagem foi posta (colunas x-ppi e y-ppi)."""
    linhas = lista.splitlines()
    if not linhas or linhas[0].split()[:3] != ["page", "num", "type"]:
        raise RuntimeError("saída do pdfimages -list sem o cabeçalho esperado")
    tamanhos = {int(n): (float(w), float(h)) for n, w, h in
                re.findall(r"^Page\s+(\d+)\s+size:\s+([\d.]+)\s+x\s+([\d.]+)", info, re.M)}
    cobertura = {}
    for linha in linhas[2:]:
        c = linha.split()
        if len(c) < 14 or not c[0].isdigit() or c[2] != "image":  # máscaras (smask, stencil) acompanham a imagem
            continue
        pagina = int(c[0])
        w, h = tamanhos.get(pagina, (595.0, 842.0))
        try:
            fracao = (int(c[3]) / float(c[12])) * (int(c[4]) / float(c[13])) / ((w / 72) * (h / 72))
        except (ValueError, ZeroDivisionError):
            fracao = 1.0  # sem a resolução não dá para medir: conta como página escaneada
        cobertura[pagina] = cobertura.get(pagina, 0.0) + fracao
    return cobertura


def ler_pdf(pdf):
    """(texto do `pdftotext -layout`, com as páginas separadas por \\f; páginas escaneadas; letras riscadas)."""
    with tempfile.TemporaryDirectory() as tmp:
        arq = os.path.join(tmp, "a.pdf")
        with open(arq, "wb") as f:
            f.write(pdf)

        def rodar(*args):
            r = subprocess.run(args, capture_output=True, timeout=300)
            if r.returncode != 0:
                raise RuntimeError(f"{args[0]} falhou ({r.returncode}): {r.stderr.decode('utf-8', 'replace')[:200]}")
            return r.stdout.decode("utf-8", "replace")

        texto = rodar("pdftotext", "-q", "-layout", "-enc", "UTF-8", arq, "-")
        cobertura = cobertura_de_imagens(rodar("pdfimages", "-list", arq), rodar("pdfinfo", "-f", "1", "-l", "99999", arq))
        escaneadas = sorted(p for p, f in cobertura.items() if f >= COBERTURA_ESCANEADA)
        riscadas = 0
        if not escaneadas:  # o riscado é traço desenhado sobre a letra; no escaneado ele está na imagem
            stext = rodar("mutool", "draw", "-F", "stext", "-O", "collect-styles", arq)
            riscadas = sum(1 for f in re.findall(r'flags="(\d+)"', stext) if int(f) & 1)
    return texto, escaneadas, riscadas


def padrao_numero(numero):
    """O número no texto normalizado: '13630' casa '13630' e '13.630'; '7678-A' casa '7.678-a' e '7678/a'."""
    m = NUMERO.fullmatch(normalizar(numero))
    if not m:
        return None
    digitos, sufixo = m.groups()
    grupos = [digitos[max(0, i - 3):i] for i in range(len(digitos), 0, -3)][::-1]
    fim = rf"\s*[-/]?\s*{sufixo}(?![a-z])" if sufixo else r"(?!\d)(?!\.\d)"
    return re.compile(r"(?<!\d)(?<!\d\.)" + r"[.\s]?".join(grupos) + fim)


def padrao_data(data):
    """A data ISO por extenso no texto normalizado, com ou sem os espaços: '05 de setembro de 1985', '5desetembrode1985'."""
    ano, mes, dia = data.split("-")
    return re.compile(rf"(?<!\d)0?{int(dia)}\s*o?\s*de\s*{MESES[int(mes) - 1]}\s*de\s*{ano}(?!\d)")


def palavras(s):
    return re.findall(r"[a-z0-9]+", normalizar(s))


def semelhanca_com_a_ementa(ementa, texto, maximo=60, alcance=600):
    """A maior semelhança entre as palavras da ementa (até `maximo`) e uma janela do começo do texto."""
    alvo = palavras(ementa)[:maximo]
    inicio = palavras(texto)[:alcance]
    if not alvo or not inicio:
        return 0.0
    m = difflib.SequenceMatcher(autojunk=False)
    m.set_seq2(alvo)
    melhor = 0.0
    for i in range(0, max(1, len(inicio) - len(alvo) + 1)):
        m.set_seq1(inicio[i:i + len(alvo)])
        if m.real_quick_ratio() > melhor and m.quick_ratio() > melhor:
            melhor = max(melhor, m.ratio())
    return melhor


def sinais(texto, numero, data, ementa):
    """Os sinais de que o texto é o do decreto: 'número' (depois de "DECRETO", no começo), 'data' (por extenso, no
    começo ou no fim) e 'ementa' (a do índice, no começo)."""
    norm = normalizar(texto)
    achados = []
    rx = padrao_numero(numero)
    for m in re.finditer(r"decreto[^0-9a-z]{0,4}(?:numero[^0-9a-z]{0,4}|n[^0-9a-z]{0,4})?", norm[:1500]):
        if rx and rx.match(norm, m.end()):
            achados.append("número")
            break
    data_rx = padrao_data(data)
    if data_rx.search(norm[:1500]) or data_rx.search(norm[-1500:]):
        achados.append("data")
    if ementa and semelhanca_com_a_ementa(ementa, texto) >= SEMELHANCA_EMENTA:
        achados.append("ementa")
    return achados


def outras_epigrafes(texto, numero):
    """Os números das epígrafes de outros decretos no texto ("DECRETO Nº 7.209, DE 05 DE SETEMBRO DE 1985")."""
    proprio = re.sub(r"\D", "", NUMERO.fullmatch(normalizar(numero))[1])
    outros = []
    for m in EPIGRAFE.finditer(texto):
        n = re.sub(r"\D", "", m[1])
        if n != proprio and normalizar(m[3]) in MESES and n not in outros:
            outros.append(n)
    return outros


def ocr_da_primeira_pagina(pdf):
    """O texto da primeira página do PDF pelo OCR do Vision (comum.ocr_pdf), só para conferir a epígrafe."""
    with tempfile.TemporaryDirectory() as tmp:
        arq, pagina = os.path.join(tmp, "a.pdf"), os.path.join(tmp, "p1.pdf")
        with open(arq, "wb") as f:
            f.write(pdf)
        r = subprocess.run(["pdfseparate", "-f", "1", "-l", "1", arq, pagina], capture_output=True, timeout=300)
        if r.returncode != 0 or not os.path.exists(pagina):
            raise RuntimeError(f"pdfseparate falhou ({r.returncode}): {r.stderr.decode('utf-8', 'replace')[:200]}")
        with open(pagina, "rb") as f:
            return ocr_pdf(f.read())


def palavras_longas(texto):
    """As palavras de quatro letras ou mais, em minúsculas e sem acento: "Justiça" e "Justica" dão "justica"."""
    sem_acento = "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))
    return PALAVRA_LONGA.findall(sem_acento)


def legibilidade(texto, lexico_):
    """A fração das palavras de quatro letras ou mais do texto que estão no léxico, sem acento dos dois lados (a camada
    de 1989 perdeu os acentos, "Justica", "dotacao", e se lê bem); None com menos de 20 delas."""
    palavras_ = palavras_longas(texto)
    if len(palavras_) < 20:
        return None
    return sum(1 for p in palavras_ if p in lexico_) / len(palavras_)


def lexico_de(textos, minimo=LEXICO_MINIMO_DE_ATOS):
    """As palavras longas presentes em `minimo` textos ou mais, em ordem."""
    em = collections.Counter()
    for texto in textos:
        em.update(set(palavras_longas(texto)))
    return sorted(p for p, n in em.items() if n >= minimo)


def ler_do_git(raiz, commit, nomes):
    """(nome, bytes) de cada arquivo de `nomes` no `commit`, por um git cat-file só."""
    saida = subprocess.run(["git", "cat-file", "--batch"], cwd=raiz, capture_output=True, check=True,
                           input="".join(f"{commit}:{n}\n" for n in nomes).encode()).stdout
    pos = 0
    for nome in nomes:
        fim = saida.index(b"\n", pos)
        cabecalho = saida[pos:fim].split()  # "<objeto> blob <tamanho>"
        if cabecalho[1:2] != [b"blob"]:
            raise RuntimeError(f"o Git não tem {nome} no commit {commit}")
        tamanho = int(cabecalho[2])
        yield nome, saida[fim + 1:fim + 1 + tamanho]
        pos = fim + 1 + tamanho + 1


def montar_lexico(commit="HEAD"):
    """Grava o LEXICO: as palavras de 3.000 decretos estaduais de outras UFs, sem OCR, do `commit`."""
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    commit = subprocess.run(["git", "rev-parse", "--verify", f"{commit}^{{commit}}"], cwd=raiz, capture_output=True,
                            check=True, text=True).stdout.strip()
    def listar(pasta):
        return subprocess.run(["git", "ls-tree", "-r", "-z", "--name-only", commit, "--", pasta], cwd=raiz,
                              capture_output=True, check=True).stdout.decode().split("\0")

    registrados = set()  # o registro de pendências do mesmo commit
    for _, bruto in ler_do_git(raiz, commit, [n for n in listar(pendencias_integralidade.PASTA + "/") if n.endswith(".json")]):
        registrados.update(item["path"] for item in json.loads(bruto)["pendentes"])
    candidatos = sorted(n for n in listar("estaduais/") if DECRETO_DE_OUTRA_UF.fullmatch(n) and n not in registrados)
    random.Random(LEXICO_SEMENTE).shuffle(candidatos)
    textos = []
    for i in range(0, len(candidatos), 2000):
        for _, bruto in ler_do_git(raiz, commit, candidatos[i:i + 2000]):
            corpo = bruto.decode("utf-8", "replace").split("\n---\n", 1)[-1]
            if "Texto obtido por OCR" not in corpo:
                textos.append(corpo)
            if len(textos) == LEXICO_ATOS:
                break
        if len(textos) == LEXICO_ATOS:
            break
    palavras_ = lexico_de(textos)

    def mil(n):
        return f"{n:,}".replace(",", ".")

    cabecalho = [
        "# Léxico da trava de legibilidade do OCR dos decretos de Sergipe (scripts/estados/se.py): as palavras de quatro",
        f"# letras ou mais, em minúsculas e sem acento, presentes em {LEXICO_MINIMO_DE_ATOS} ou mais de {mil(len(textos))} "
        "decretos estaduais de outras UFs, sem OCR.",
        f"# Gerado por `python3 -I scripts/estados/se.py lexico` no commit {commit}:",
        f"# dos {mil(len(candidatos))} decretos de estaduais/<UF>/decretos/ fora do registro de pendências, os primeiros "
        f"sem o aviso de OCR na ordem do sorteio com a semente {LEXICO_SEMENTE}.",
        f"# {mil(len(palavras_))} palavras.",
    ]
    gravar_bytes(LEXICO, ("\n".join(cabecalho + palavras_) + "\n").encode("utf-8"))
    return commit, len(candidatos), len(textos), len(palavras_)


def lexico():
    """O léxico do LEXICO, lido uma vez."""
    global _lexico
    with _trava_rede:
        if _lexico is None:
            if not os.path.exists(LEXICO):
                raise SystemExit(f"falta o léxico {LEXICO}: rode a etapa lexico")
            with open(LEXICO, encoding="utf-8") as f:
                _lexico = frozenset(linha.strip() for linha in f if linha.strip() and not linha.startswith("#"))
        return _lexico


def sem_carimbo(texto):
    """O texto sem o carimbo que o LegisOn põe em cada página do PDF."""
    return CARIMBO.sub("", texto)


def letras_soltas(texto):
    """A fração das palavras com uma letra só: ~10% a 20% no texto corrido; muito mais na camada de OCR que separa as
    letras ("S e c r e t a r i a")."""
    tokens = re.findall(r"[^\W\d_]+", texto)
    return sum(1 for t in tokens if len(t) == 1) / len(tokens) if tokens else 0.0


def corpo_do_texto(texto, escaneadas, numero, data, ementa, ocr=lambda: "", medidas=None):
    """(corpo em Markdown, None) ou (None, motivo da retenção). `texto` é o do pdftotext, uma página por \\f;
    `escaneadas`, as páginas em imagem; `ocr`, o que dá o texto da primeira página pelo OCR do Vision, pedido quando a
    camada da fonte não traz o número do decreto. No escaneado, `medidas` (um dict) recebe as medidas da trava."""
    medidas = {} if medidas is None else medidas
    paginas = [sem_carimbo(p) for p in texto.split("\f")]
    texto = sem_carimbo(texto)
    if "extraido do portal de legislacao" in re.sub(r"\s+", " ", normalizar(texto)):
        return None, "sobrou parte do carimbo do LegisOn no texto"
    if len(re.sub(r"\W", "", texto)) < 200:
        return None, "PDF sem texto" + (" (escaneado, sem camada de OCR)" if escaneadas else "")
    if escaneadas:
        if vazias := [p for p in escaneadas if p > len(paginas) or len(re.sub(r"\W", "", paginas[p - 1])) < 30]:
            return None, f"página escaneada sem camada de OCR: {', '.join(map(str, vazias))}"
        if (soltas := letras_soltas(texto)) > LETRAS_SOLTAS:
            return None, f"camada de OCR com as letras separadas: {soltas:.0%} das palavras têm uma letra só"
        conhecidas = legibilidade(texto, lexico())
        medidas.update(letras_soltas=round(soltas, 3),
                       palavras_conhecidas=None if conhecidas is None else round(conhecidas, 3))
        if conhecidas is not None and conhecidas < LEGIBILIDADE_MINIMA:
            fracao = f"{int(conhecidas * 1000) / 10:.1f}".replace(".", ",")
            return None, (f"camada de OCR pouco legível: {fracao}% das palavras de quatro letras ou mais estão no léxico "
                          f"dos decretos estaduais, abaixo de {LEGIBILIDADE_MINIMA:.0%}")
        camada = sinais(texto, numero, data, ementa)
        vision = None if "número" in camada else sinais(ocr(), numero, data, ementa)  # o Vision, só sem o número
        medidas.update(sinais_da_camada=camada, sinais_do_vision=vision)
        achados = set(camada) | set(vision or [])
        # a data sozinha não distingue os decretos do mesmo dia; com a ementa, sim
        if "número" not in achados and not {"data", "ementa"} <= achados:
            return None, ("OCR sem o número do decreto e sem a data com a ementa do índice, na camada da fonte e no OCR "
                          "do Vision da primeira página")
    else:
        achados = sinais(texto, numero, data, ementa)
        if faltam := [s for s in ("número", "data") if s not in achados]:
            return None, "o texto não traz " + " nem ".join({"número": "o número", "data": "a data"}[s] for s in faltam) + \
                " do índice"
        # no escaneado, o OCR erra o próprio número da epígrafe, e esta conferência daria epígrafe de outro decreto
        if outros := outras_epigrafes(texto, numero):
            return None, f"o texto traz a epígrafe de outro decreto: {', '.join(outros[:3])}"
    if not ARTIGO.search(normalizar(texto)):
        return None, "nenhuma linha do texto começa com artigo"
    titulos = 0
    if escaneadas:  # o "º" dos títulos lido como 0, 2 ou 9, conferido no documento inteiro, antes de virar Markdown
        texto, titulos = corrigir_titulos(texto)
    corpo = texto_pdf_para_md(texto)
    if escaneadas:
        if not titulos:  # senão, a corrida 19, 29, 39..., que o corrigir_ocr confere também fora dos títulos
            nums = numeros(corpo)
            if limite := (quantos_converter(nums) if nums else 0):
                corpo = corrigir(corpo, limite)
                titulos = limite
        medidas["titulos_corrigidos"] = titulos
        corpo = AVISO + corpo
    return corpo, None


def titulo_do(it):
    return f"{TIPO} nº {it['numero']}/{it['data'][:4]}"


def publicacao_plausivel(it):
    """A data de publicação do índice, quando cai entre a data do ato e um ano depois; o índice usa 01/01/1901 e outras
    datas impossíveis no lugar da que falta."""
    if not it["publicacao"]:
        return None
    dias = (dt.date.fromisoformat(it["publicacao"]) - dt.date.fromisoformat(it["data"])).days
    return it["publicacao"] if 0 <= dias <= 365 else None


def metadados(it, arquivo):
    meta = [
        ("titulo", titulo_do(it)),
        ("uf", UF),
        ("tipo", TIPO),
        ("numero", it["numero"]),
        ("data", it["data"]),
    ]
    if publicacao := publicacao_plausivel(it):
        meta.append(("data_publicacao", publicacao))
    meta += [
        ("ementa", it["ementa"]),
        ("versao_texto", VERSAO_CONSOLIDADO if it["consolidado"] else VERSAO),
        ("fonte", PAGINA.format(numero=quote(it["numero"], safe=""))),
        ("arquivo", arquivo["caminho"].split("?")[0]),
    ]
    return meta


def destino_md(it, id_ato):
    ano = it["data"][:4]
    return caminhos(UF, PASTA, ano, f"{PREFIXO}-{chave(it['numero'])}-{ano}-id{id_ato}")


def ja_gravado(it):
    ano = it["data"][:4]
    return bool(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, PASTA, ano, f"{PREFIXO}-{chave(it['numero'])}-{ano}-id*.md")))


def retencao(it, motivo, det=None):
    return "sem_texto", {"numero": it["numero"], "data": it["data"] or it["data_no_indice"],
                         **({"id": det.get("id")} if det else {}), "motivo": motivo}


def caminho_manifesto():
    return os.path.join(RAIZ_ESTADUAIS, UF, "_ocr_sem_revisao.jsonl")


def anotar_no_manifesto(md, it, arquivo, pdf, medidas, leitura="camada"):
    """Anota o escaneado que ganha o texto por OCR: o da "camada" da fonte ou o da "imagem", lida pelo se_ocr.py. Vem antes de gravar o Markdown: o Markdown sem a anotação contaria
    no progresso, e a anotação sem o Markdown o registrar_pendencias() descarta."""
    linha = {"path": os.path.relpath(md, os.path.dirname(RAIZ_ESTADUAIS)).replace(os.sep, "/"),
             "fonte": PAGINA.format(numero=quote(it["numero"], safe="")), "arquivo": arquivo["caminho"].split("?")[0],
             "sha256_arquivo": hashlib.sha256(pdf).hexdigest(), "medidas": medidas,
             "aplicado_em": dt.date.today().isoformat(), **({"leitura": leitura} if leitura != "camada" else {})}
    with _trava_manifesto:
        os.makedirs(os.path.dirname(caminho_manifesto()), exist_ok=True)
        with open(caminho_manifesto(), "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False, sort_keys=True) + "\n")


def sha256_de(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def registrar_pendencias(hoje=None):
    """Arruma o manifesto, com uma linha por escaneado que tem o Markdown, em ordem, e põe cada um no registro de
    pendências, no estado texto_por_ocr_sem_revisao: fora do progresso até ser conferido. Devolve quantos são."""
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    manifesto = {}
    if os.path.exists(caminho_manifesto()):
        with open(caminho_manifesto(), encoding="utf-8") as f:
            for linha in f:
                if linha.strip():
                    x = json.loads(linha)
                    manifesto[x["path"]] = x  # a última anotação de cada decreto vale
    manifesto = {p: x for p, x in sorted(manifesto.items()) if os.path.exists(os.path.join(raiz, p))}
    with _trava_manifesto:
        if manifesto:
            gravar_bytes(caminho_manifesto(), "".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n"
                                                      for x in manifesto.values()).encode("utf-8"))
        elif os.path.exists(caminho_manifesto()):
            os.remove(caminho_manifesto())
    relativo = os.path.relpath(caminho_manifesto(), raiz).replace(os.sep, "/")
    sha_manifesto = sha256_de(caminho_manifesto()) if manifesto else None
    registro = [e for e in pendencias_integralidade.ler(raiz)
                if not (e["path"].startswith(f"estaduais/{UF}/") and e["estado"] == ESTADO)]
    for p, x in manifesto.items():
        da_imagem = x.get("leitura") == "imagem"
        registro.append({
            "path": p, "sha256_md": sha256_de(os.path.join(raiz, p)), "estado": ESTADO,
            "motivo": MOTIVO_DA_IMAGEM if da_imagem else MOTIVO_PENDENCIA,
            "evidencia": {"manifesto": relativo, "sha256_manifesto": sha_manifesto, "fonte": x["fonte"],
                          "arquivo": x["arquivo"], "sha256_arquivo": x["sha256_arquivo"],
                          "regra": REGRA_DA_IMAGEM if da_imagem else REGRA,
                          "detectado_por": (f"leitura da imagem do PDF por scripts/estados/se_ocr.py, {x['aplicado_em']}" if da_imagem else
                                            f"camada de OCR do PDF, conferida por scripts/estados/se.py, {x['aplicado_em']}"),
                          "trecho": {"medidas": x["medidas"]}}})
    pendencias_integralidade.gravar(raiz, registro, hoje or dt.date.today().isoformat())
    return len(manifesto)


def converter(it):
    """Do cache para o Markdown. ("ok"|"pulado"|"sem_texto", registro de falha ou None), como pede o comum.executar."""
    if motivo := retido_sem_pedido(it):
        return retencao(it, motivo)
    if ja_gravado(it):
        return "pulado", None
    arq = caminho_detalhe(it["numero"])
    if not os.path.exists(arq):
        return "pulado", None  # ainda não baixado
    with open(arq, encoding="utf-8") as f:
        bruto = json.load(f)
    if "_http" in bruto:
        return retencao(it, f"o LegisOn não tem o detalhe do decreto (HTTP {bruto['_http']})")
    det = bruto.get("data") or {}
    if (det.get("numero") or "").strip() != it["numero"] or (det.get("dataAto") or "")[:10] != data_iso(it["data_no_indice"]):
        return retencao(it, f"a rota de detalhe devolve outro decreto com o mesmo número: o de "
                            f"{(det.get('dataAto') or '?')[:10]}, id {det.get('id')}", det)
    if not det.get("disponivel"):
        return retencao(it, "o LegisOn marca o decreto como indisponível", det)
    if not (arquivo := arquivo_original(det)):
        return retencao(it, "o detalhe não aponta o PDF do decreto", det)
    pdf_path = caminho_pdf(det.get("id"), arquivo)
    if os.path.exists(pdf_path + ".http404"):
        return retencao(it, "o MinIO não tem o PDF que o detalhe aponta (HTTP 404)", det)
    if not os.path.exists(pdf_path):
        return "pulado", None  # ainda não baixado
    with open(pdf_path, "rb") as f:
        pdf = f.read()
    texto, escaneadas, riscadas = ler_pdf(pdf)
    if riscadas:
        return retencao(it, f"{riscadas} letras riscadas no PDF", det)
    medidas = {}
    corpo, motivo = corpo_do_texto(texto, escaneadas, it["numero"], it["data"], it["ementa"],
                                   ocr=lambda: ocr_da_primeira_pagina(pdf), medidas=medidas)
    if motivo:
        return retencao(it, motivo, det)
    md, fonte = destino_md(it, det.get("id"))
    if escaneadas:
        anotar_no_manifesto(md, it, arquivo, pdf, medidas)
    gravar(md, fonte, pdf, metadados(it, arquivo), f"# {titulo_do(it)}\n\n{corpo}")
    return "ok", None


def baixar(it):
    if PARAR.is_set() or retido_sem_pedido(it) or ja_gravado(it):
        return "pulado", None
    try:
        with trava_do(it["numero"]):
            baixar_detalhe(it["numero"])
    except Recusa:
        PARAR.set()
        raise
    return "ok", None


def coletar(it):
    status, extra = baixar(it)
    if PARAR.is_set():
        return status, extra
    return converter(it)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("etapa", choices=("indice", "lexico", "baixar", "converter", "coletar", "pendencias"))
    ap.add_argument("--anos", help="AAAA-AAAA: só os decretos com a data do ato nesses anos")
    ap.add_argument("--numeros", help="números separados por vírgula, como estão no índice")
    ap.add_argument("--limite", type=int, default=0, help="no máximo N decretos")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args(argv)
    if a.etapa == "indice":
        itens = ler_indice(baixar_indice())
        print(f"[{UF}] {len(itens)} decretos no índice", flush=True)
        return 0
    if a.etapa == "lexico":
        commit, candidatos, atos, palavras_ = montar_lexico()
        print(f"[{UF}] léxico do commit {commit}: {palavras_} palavras de {atos} dos {candidatos} decretos", flush=True)
        return 0
    if a.etapa == "pendencias":
        print(f"[{UF}] {registrar_pendencias()} escaneados no registro de pendências", flush=True)
        return 0
    anos = None
    if a.anos:
        m = re.fullmatch(r"(\d{4})-(\d{4})", a.anos)
        if not m:
            ap.error("--anos pede AAAA-AAAA")
        anos = (int(m[1]), int(m[2]))
    if a.etapa != "baixar":
        faltam = [p for p in ("pdftotext", "pdfimages", "pdfinfo", "pdfseparate", "mutool") if not shutil.which(p)]
        if not ocr_disponivel():  # o OCR do Vision na primeira página, quando a camada não traz o número
            faltam.append(f"{OCR_BIN}, ou o tesseract com o pdftoppm")
        if faltam:
            raise SystemExit(f"faltam programas para converter: {', '.join(faltam)}")
        lexico()  # antes das linhas de execução: sem o léxico, a conversão nem começa
    numeros_ = {n.strip() for n in (a.numeros or "").split(",") if n.strip()}
    itens = selecionar(indice(), anos, numeros_, a.limite)
    print(f"[{UF}] {len(itens)} decretos selecionados", flush=True)
    executar(UF, itens, {"baixar": baixar, "converter": converter, "coletar": coletar}[a.etapa], workers=a.workers)
    if a.etapa != "baixar":
        print(f"[{UF}] {registrar_pendencias()} escaneados no registro de pendências", flush=True)
    if PARAR.is_set():
        print(f"[{UF}] PAROU: a fonte recusou ou limitou o acesso; veja estaduais/{UF}/_falhas.jsonl", flush=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
