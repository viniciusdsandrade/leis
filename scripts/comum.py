"""Utilitários compartilhados pelos baixadores estaduais: rede com limite de taxa, gravação de Markdown e execução."""
import bisect
import collections
import datetime as dt
import functools
import gzip
import html as _html
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

from html2md import HEADINGS, LABEL, convert

RAIZ_ESTADUAIS = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estaduais"))
DATAS_CONFERIDAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "datas-conferidas-estaduais.json")
UA = "Mozilla/5.0 (compatible; constituicao-md/1.0)"


class Limitador:
    """Limita requisições por segundo entre todas as threads."""

    def __init__(self, rps):
        self.intervalo = 1.0 / rps
        self.prox = time.monotonic()
        self.lock = threading.Lock()

    def esperar(self):
        with self.lock:
            agora = time.monotonic()
            espera = self.prox - agora
            self.prox = max(agora, self.prox) + self.intervalo
        if espera > 0:
            time.sleep(espera)


class Rede:
    def __init__(self, rps=3, headers=None):
        self.limite = Limitador(rps)
        self.headers = {"User-Agent": UA, "Accept-Encoding": "gzip", **(headers or {})}

    def get(self, url, accept="*/*", tentativas=4, timeout=120):
        req = urllib.request.Request(url, headers={**self.headers, "Accept": accept})
        ultimo = None
        for n in range(tentativas):
            self.limite.esperar()
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    dados = r.read()
                    if r.headers.get("Content-Encoding") == "gzip":
                        dados = gzip.decompress(dados)
                    return r.status, dados, r.headers.get("Content-Type") or ""
            except urllib.error.HTTPError as e:
                if e.code in (400, 403, 404, 410):
                    return e.code, b"", ""
                ultimo = e
            except Exception as e:  # rede, IncompleteRead, timeout
                ultimo = e
            time.sleep(2 * (n + 1) ** 2)
        raise RuntimeError(f"falhou após {tentativas} tentativas: {url}: {ultimo}")


def decodificar(dados, content_type=""):
    """Decodifica HTML respeitando BOM, charset do cabeçalho ou da <meta>; cai para cp1252."""
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):  # UTF-16 com BOM (HTML exportado do Word)
        return dados.decode("utf-16", errors="replace")
    if dados[:3] == b"\xef\xbb\xbf":
        return dados[3:].decode("utf-8", errors="replace")
    m = re.search(r"charset=([\w-]+)", content_type, re.I) or re.search(rb"charset=[\"']?([\w-]+)", dados[:3000], re.I)
    cs = m.group(1) if m else None
    if isinstance(cs, bytes):
        cs = cs.decode("ascii", "ignore")
    for enc in filter(None, [cs, "utf-8"]):
        try:
            return dados.decode(enc)
        except (LookupError, UnicodeDecodeError):
            continue
    # um byte solto não decide pela página inteira: vale a leitura que perde menos letras
    texto = dados.decode("utf-8", errors="replace")
    perdidas = texto.count("\ufffd") - dados.count(b"\xef\xbf\xbd")
    inteiras = len(re.findall("[^\x00-\x7f\ufffd]", texto))
    return dados.decode("cp1252", errors="replace") if perdidas > inteiras else texto


def yaml_str(v):
    return json.dumps(v if v is not None else "", ensure_ascii=False)


def slugify(s):
    s = re.sub(r"[^\w.-]+", "-", s.strip().lower(), flags=re.UNICODE)
    return re.sub(r"-{2,}", "-", s).strip("-")


# Vocabulário canônico de tipos de norma. Cada fonte nomeia o mesmo instrumento à sua maneira
# ("LEI ORDINARIA", "Lei", "Lei ordinária"); aqui tudo converge para um par (pasta, tipo).
# Instrumentos que a fonte distingue de verdade (lei promulgada, decreto-lei complementar,
# lei orgânica) continuam separados. `scripts/normalizar.py` aplica o mesmo mapa ao acervo já
# gravado — os dois precisam concordar.
CANONICO = {
    "constituicao estadual": ("constituicao", "Constituição Estadual"),
    "constituicao do estado": ("constituicao", "Constituição Estadual"),
    "emenda constitucional": ("emendas-constitucionais", "Emenda Constitucional"),
    "emenda a constituicao": ("emendas-constitucionais", "Emenda Constitucional"),
    "emenda a constituicao estadual": ("emendas-constitucionais", "Emenda Constitucional"),
    "emenda a ce": ("emendas-constitucionais", "Emenda Constitucional"),
    "lei": ("leis-ordinarias", "Lei Ordinária"),
    "lei ordinaria": ("leis-ordinarias", "Lei Ordinária"),
    "lei nao numerada": ("leis-ordinarias", "Lei Ordinária"),
    "lei complementar": ("leis-complementares", "Lei Complementar"),
    "lei complementar consolidada": ("leis-complementares", "Lei Complementar"),
    "lei delegada": ("leis-delegadas", "Lei Delegada"),
    "lei constitucional": ("leis-constitucionais", "Lei Constitucional"),
    "lei promulgada": ("leis-promulgadas", "Lei Promulgada"),
    "lei ordinaria promulgada": ("leis-promulgadas", "Lei Promulgada"),
    "decreto lei": ("decretos-lei", "Decreto-Lei"),
    "decreto lei complementar": ("decretos-lei-complementares", "Decreto-Lei Complementar"),
    "lei organica": ("lei-organica", "Lei Orgânica"),
    "emenda a lei organica": ("emendas-lei-organica", "Emenda à Lei Orgânica"),
    "emenda constitucional de revisao": ("emendas-constitucionais", "Emenda Constitucional de Revisão"),
    # Executivo e Congresso: tipos que entraram com a esfera federal completa
    "decreto": ("decretos", "Decreto"),
    "decreto numerado": ("decretos", "Decreto"),
    "decreto executivo": ("decretos", "Decreto"),
    "decreto do executivo": ("decretos", "Decreto"),
    "decreto nao numerado": ("decretos-nao-numerados", "Decreto (não numerado)"),
    "decreto legislativo": ("decretos-legislativos", "Decreto Legislativo"),
    "decreto do poder legislativo": ("decretos-legislativos", "Decreto do Poder Legislativo"),
    "medida provisoria": ("medidas-provisorias", "Medida Provisória"),
    "resolucao do senado federal": ("resolucoes-senado", "Resolução do Senado Federal"),
    "resolucao da camara dos deputados": ("resolucoes-camara", "Resolução da Câmara dos Deputados"),
    "resolucao do congresso nacional": ("resolucoes-congresso", "Resolução do Congresso Nacional"),
    "resolucao da revisao constitucional": ("resolucoes-congresso", "Resolução da Revisão Constitucional"),
    "regimento interno": ("regimentos", "Regimento Interno"),
    # infralegal e jurisprudência: o vocabulário já fica fechado antes de os raspadores chegarem,
    # para que nenhuma fonte nova invente uma grafia própria (ver scripts/plano.py)
    "resolucao": ("resolucoes", "Resolução"),
    "resolucao normativa": ("resolucoes", "Resolução"),
    # como as Assembleias do AM e de outras nomeiam a resolução da própria Casa
    "resolucao legislativa": ("resolucoes", "Resolução"),
    "resolucao da assembleia": ("resolucoes", "Resolução"),
    "resolucao de plenario": ("resolucoes", "Resolução"),
    "resolucao de mesa": ("resolucoes", "Resolução"),
    "regimento interno resolucao 08 2023": ("regimentos", "Regimento Interno"),
    "resolucao da diretoria colegiada": ("resolucoes", "Resolução da Diretoria Colegiada"),
    "deliberacao": ("deliberacoes", "Deliberação"),
    "portaria": ("portarias", "Portaria"),
    "instrucao normativa": ("instrucoes-normativas", "Instrução Normativa"),
    "circular": ("circulares", "Circular"),
    "carta circular": ("cartas-circulares", "Carta Circular"),
    "parecer normativo": ("pareceres-normativos", "Parecer Normativo"),
    "provimento": ("provimentos", "Provimento"),
    "norma regulamentadora": ("normas-regulamentadoras", "Norma Regulamentadora"),
    "solucao de consulta": ("solucoes-de-consulta", "Solução de Consulta"),
    "ato normativo": ("atos-normativos", "Ato Normativo"),
    "recomendacao": ("recomendacoes", "Recomendação"),
    "ato declaratorio interpretativo": ("atos-declaratorios", "Ato Declaratório Interpretativo"),
    "ato declaratorio normativo": ("atos-declaratorios", "Ato Declaratório Normativo"),
    "convenio icms": ("convenios", "Convênio ICMS"),
    "protocolo icms": ("protocolos", "Protocolo ICMS"),
    "ajuste sinief": ("ajustes-sinief", "Ajuste SINIEF"),
    "sumula": ("sumulas", "Súmula"),
    "sumula vinculante": ("sumulas-vinculantes", "Súmula Vinculante"),
    "tratado": ("tratados", "Tratado"),
    "convencao": ("tratados", "Convenção"),
}
_ACENTOS = str.maketrans("áàâãäéèêëíìîïóòôõöúùûüçÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇ",
                         "aaaaaeeeeiiiiooooouuuucAAAAAEEEEIIIIOOOOOUUUUC")


def normalizar_chave(s):
    """Minúsculas, sem acento e com um espaço entre palavras — a forma das chaves de CANONICO."""
    return re.sub(r"[^a-z0-9]+", " ", (s or "").translate(_ACENTOS).lower()).strip()


def canonico(bruto):
    """(pasta, tipo) canônicos a partir do nome que a fonte usa. Avisa quando não reconhece."""
    limpo = re.sub(r"\s*\(\d{4}\)\s*$", "", bruto)  # "Constituição Estadual (1891)"
    chave = normalizar_chave(limpo)
    if chave in CANONICO:
        return CANONICO[chave]
    print(f"[aviso] tipo fora do vocabulário canônico: {bruto!r}", flush=True)
    return slugify(bruto), bruto


@functools.lru_cache(maxsize=None)
def datas_conferidas():
    """({caminho pela data da fonte: caminho no acervo}, {caminho no acervo: correção}) dos atos cuja data a fonte erra."""
    if not os.path.exists(DATAS_CONFERIDAS):
        return {}, {}
    with open(DATAS_CONFERIDAS, encoding="utf-8") as f:
        atos = json.load(f)["atos"]
    return {a["caminho_pela_fonte"]: a["caminho"] for a in atos if "caminho_pela_fonte" in a}, {a["caminho"]: a for a in atos}


def caminhos(uf, pasta, ano, slug):
    """(.md, HTML da fonte). O ato cuja data a fonte erra fica no caminho da data conferida (scripts/dados/datas-conferidas-estaduais.json)."""
    base = os.path.join(RAIZ_ESTADUAIS, uf)
    md = os.path.join(base, pasta, str(ano), slug + ".md")
    conferido = datas_conferidas()[0].get(os.path.relpath(md, RAIZ_ESTADUAIS))
    return (
        os.path.join(RAIZ_ESTADUAIS, conferido) if conferido else md,
        os.path.join(base, "_fonte", pasta, str(ano), slug + ".html.gz"),
    )


def cabecalho(meta):
    """Linhas do front matter de `meta`, uma lista de pares (chave, valor)."""
    linhas = []
    for k, v in meta:
        if isinstance(v, bool):
            linhas.append(f"{k}: {'true' if v else 'false'}")
        elif k == "revogada" and v is None:
            linhas.append("revogada: null")
        elif k == "data" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v or ""):
            linhas.append(f"{k}: {v}")
        else:
            linhas.append(f"{k}: {yaml_str(v)}")
    return linhas


def com_data_conferida(meta, corpo_md, correcao):
    """O cabeçalho e o corpo do ato com a data conferida. A fonte que já não dá a data errada vale como está."""
    campos = dict(meta)
    if (campos.get("data") or "") != correcao["data_anterior"]:
        return meta, corpo_md
    novos = {"titulo": correcao["titulo"], "data": correcao["data"], **correcao["campos"]}
    meta = [(k, novos.pop(k, v)) for k, v in meta]
    return meta + list(novos.items()), corpo_md.replace(f"# {campos.get('titulo')}\n", f"# {correcao['titulo']}\n", 1)


def gravar(md_path, fonte_path, html_bruto, meta, corpo_md):
    """Grava o HTML bruto (gzip) e o .md com front matter. `meta` é uma lista de pares (chave, valor)."""
    if correcao := datas_conferidas()[1].get(os.path.relpath(md_path, RAIZ_ESTADUAIS)):
        meta, corpo_md = com_data_conferida(meta, corpo_md, correcao)
    os.makedirs(os.path.dirname(fonte_path), exist_ok=True)
    with gzip.open(fonte_path, "wb") as f:
        f.write(html_bruto if isinstance(html_bruto, bytes) else html_bruto.encode("utf-8"))
    linhas = ["---", *cabecalho(meta), f"baixado_em: {dt.date.today().isoformat()}", "---", ""]
    os.makedirs(os.path.dirname(md_path), exist_ok=True)
    tmp = md_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + corpo_md)
    os.replace(tmp, md_path)


def html_para_md(html, remover_inicio=()):
    """Converte e remove linhas de cabeçalho institucional do início do texto."""
    md = convert(html)
    blocos = md.split("\n\n")

    def descartavel(bloco):
        linhas = [re.sub(r"[*\\\s]+", " ", ln).strip() for ln in bloco.split("\n")]
        return all(ln in remover_inicio for ln in linhas if ln)

    while blocos and remover_inicio and descartavel(blocos[0]):
        blocos = blocos[1:]
    return "\n\n".join(blocos)


def executar(uf, itens, processar, workers=4):
    """Roda `processar(item)` em paralelo. processar retorna ("ok"|"pulado"|"sem_texto", extra|None)."""
    os.makedirs(os.path.join(RAIZ_ESTADUAIS, uf), exist_ok=True)
    falhas_path = os.path.join(RAIZ_ESTADUAIS, uf, "_falhas.jsonl")
    cont = collections.Counter({"ok": 0, "pulado": 0, "sem_texto": 0, "erro": 0})
    inicio = time.time()
    vistas = set()  # uma falha que já está no arquivo, de uma coleta anterior, não se repete nele
    if os.path.exists(falhas_path):
        with open(falhas_path, encoding="utf-8") as f:
            vistas = {linha.rstrip("\n") for linha in f}
    with ThreadPoolExecutor(workers) as ex, open(falhas_path, "a", encoding="utf-8") as falhas:
        futs = {ex.submit(processar, it): it for it in itens}
        for n, fut in enumerate(as_completed(futs), 1):
            try:
                status, extra = fut.result()
            except Exception as e:
                status, extra = "erro", {"item": str(futs[fut])[:300], "erro": str(e)[:300]}
            cont[status] += 1
            if extra:
                extra["status"] = status
                linha = json.dumps(extra, ensure_ascii=False)
                if linha not in vistas:
                    vistas.add(linha)
                    falhas.write(linha + "\n")
                    falhas.flush()
            if n % 100 == 0 or n == len(itens):
                taxa = n / max(1, time.time() - inicio)
                print(f"[{uf}] {n}/{len(itens)} {dict(cont)} ~{(len(itens) - n) / max(taxa, 1e-9) / 60:.0f} min restantes", flush=True)
    print(f"[{uf}] FIM {dict(cont)}", flush=True)
    return cont


def imagem_bruta(bruto):
    return (bruto.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF87a", b"GIF89a", b"II*\0", b"MM\0*", b"BM"))
            or bruto[:4] == b"RIFF" and bruto[8:12] == b"WEBP")


def texto_office_sem_textutil(bruto, src, ext):
    """Extrai texto de DOC/DOCX quando textutil (macOS) não está no PATH. Não inventa redação."""
    if bruto[:2] == b"PK" or ext == ".docx":
        try:
            with zipfile.ZipFile(io.BytesIO(bruto)) as z:
                xml = z.read("word/document.xml")
        except (KeyError, zipfile.BadZipFile):
            return ""
        ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        root = ET.fromstring(xml)
        return "\n".join("".join(t.text or "" for t in p.iter(ns + "t")) for p in root.iter(ns + "p"))
    if bruto.startswith(b"\xd0\xcf\x11\xe0") or ext == ".doc":
        for args in (["antiword", "-m", "UTF-8.txt", src], ["catdoc", "-d", "utf-8", src]):
            if not shutil.which(args[0]):
                continue
            r = subprocess.run(args, capture_output=True, timeout=300)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.decode("utf-8", "replace")
    return ""


# a marca de fim de célula, e de fim de linha, das tabelas do .doc do Word. A saída em texto do textutil a guarda nas
# linhas de tabela que ele não reconhece como tabela, e o HTML dele a descarta, colando o texto das células: "8910" no
# lugar de "8 | 9 | 10"
MARCA_CELULA_WORD = "\x07"
# um pedaço de HTML: uma tag, uma entidade ou um caractere
PEDACO_HTML = re.compile(r"<[^>]*>|&(?:#\d+|#[xX][0-9a-fA-F]+|[A-Za-z]\w*);|[^<&]|[<&]")


class CelulasWordColadas(ValueError):
    """Células de tabela do .doc do Word que o HTML do textutil cola e que separar_celulas_word não separa com
    segurança."""


def _letras_do_pedaco(pedaco):
    if len(pedaco) > 1 and pedaco[0] == "<":
        return ""
    return "".join(c for c in _html.unescape(pedaco) if not c.isspace())


def _texto_corrido(txt):
    """As letras do texto, sem espaços nem marcas de célula; quantas marcas há em cada posição entre as letras; e as
    posições das quebras de linha, em ordem."""
    letras, marcas, quebras = [], {}, []
    for c in txt:
        if c == MARCA_CELULA_WORD:
            marcas[len(letras)] = marcas.get(len(letras), 0) + 1
        elif c == "\n":
            if not quebras or quebras[-1] != len(letras):
                quebras.append(len(letras))
        elif not c.isspace():
            letras.append(c)
    return "".join(letras), marcas, quebras


def _letras_e_quebras(trecho):
    """As letras do trecho de HTML, sem espaços, e as posições entre elas em que um parágrafo acaba e outro começa."""
    letras, total, quebras = [], 0, set()
    for pedaco in PEDACO_HTML.findall(trecho):
        if re.match(r"</p\b", pedaco, re.I):
            quebras.add(total)
        letras.append(_letras_do_pedaco(pedaco))
        total += len(letras[-1])
    return "".join(letras), {q for q in quebras if 0 < q < total}


def _paragrafos_e_celulas(html):
    """(início, fim) do conteúdo de cada <p> fora de tabela e de cada <td> sem tabela dentro, na ordem do HTML.

    A célula de tabela com outra célula ou tabela dentro não conta (contam as de dentro), nem o parágrafo dentro de
    célula, de tabela ou de outro parágrafo: os trechos não se sobrepõem."""
    trechos, abertos = [], []
    for m in re.finditer(r"<(/?)(p|td|table)\b[^>]*>", html, re.I):
        nome = m.group(2).lower()
        if not m.group(1):
            for aberto in abertos:
                if nome in ("td", "table") or aberto[0] == "p":
                    aberto[2] = True  # não conta: tem outro trecho dentro
            abertos.append([nome, m.end(), False])
            continue
        if not any(aberto[0] == nome for aberto in abertos):
            continue
        while abertos[-1][0] != nome:
            abertos.pop()
        _, inicio, com_dentro = abertos.pop()
        if com_dentro or nome == "table" or nome == "p" and abertos:
            continue
        trechos.append((inicio, m.start()))
    return sorted(trechos)


def _com_separadores(trecho, inicio, marcas):
    """O trecho de HTML com " | " em cada marca de célula que cai entre as letras dele, tantas vezes quantas as marcas
    ali: depois dos espaços e das tags que fecham o texto da célula anterior, antes das que abrem o da seguinte, sem
    tirar a formatação."""
    saida, posicao, depois_da_letra = [], inicio, 0
    for pedaco in PEDACO_HTML.findall(trecho):
        letras = _letras_do_pedaco(pedaco)
        if letras and posicao != inicio and posicao in marcas:
            k = depois_da_letra
            while k < len(saida) and (saida[k].startswith("</") or not _letras_do_pedaco(saida[k])
                                      and not saida[k].startswith("<")):
                k += 1
            saida.insert(k, " | " * marcas[posicao])
        saida.append(pedaco)
        if letras:
            posicao += len(letras)
            depois_da_letra = len(saida)
    return "".join(saida)


def separar_celulas_word(html, txt):
    """Separa com " | " o texto das células de tabela que o HTML do textutil cola. Retorna (html, None) ou
    (None, motivo).

    O textutil não reconhece como tabela as linhas irregulares das tabelas do .doc do Word (com células mescladas ou de
    tamanhos diferentes). A saída em texto (`txt`) guarda a marca de fim de célula do Word (MARCA_CELULA_WORD), e o
    HTML a descarta, colando as células num parágrafo só ("8910...28PROFESSOR" na Lei 11.679/2024 de Belo Horizonte).

    Cada parágrafo fora de tabela e cada célula de tabela do HTML é procurado no texto, os dois sem espaços, nas
    ocorrências com as mesmas quebras de parágrafo dele. O que tem ocorrência sem marca entre as letras é texto inteiro
    e fica como está. O que só aparece com marcas recebe " | " em cada uma, na primeira ocorrência depois da do último
    trecho separado, porque o HTML e o texto seguem a ordem do documento. Duas marcas seguidas dão " |  | ": célula
    vazia ou fim de linha, que o texto não distingue.

    Retém quando sobra marca entre letras do mesmo parágrafo, porque o texto colado ficaria. Sem marca, ou com o NUL da
    saída de um OLE que não é .doc do Word (planilha, apresentação), devolve o HTML como veio."""
    if "\x00" in txt:
        return html, None
    letras, marcas, quebras = _texto_corrido(txt)
    if not marcas:
        return html, None
    posicoes = sorted(marcas)

    def entre(lista, inicio, fim):
        return lista[bisect.bisect_right(lista, inicio):bisect.bisect_left(lista, fim)]

    trocas, separadas, cursor = [], set(), 0
    for inicio, fim in _paragrafos_e_celulas(html):
        alvo, suas_quebras = _letras_e_quebras(html[inicio:fim])
        if len(alvo) < 2:
            continue
        coladas, inteiro, achado = [], False, letras.find(alvo)
        while achado >= 0 and not inteiro:
            if {q - achado for q in entre(quebras, achado, achado + len(alvo))} == suas_quebras:
                if entre(posicoes, achado, achado + len(alvo)):
                    coladas.append(achado)
                else:
                    inteiro = True
            achado = letras.find(alvo, achado + 1)
        coladas = [c for c in coladas if c >= cursor]
        if inteiro or not coladas:
            continue
        cursor = coladas[0] + len(alvo)
        separadas.update(posicoes[bisect.bisect_left(posicoes, coladas[0]):bisect.bisect_right(posicoes, cursor)])
        trocas.append((inicio, fim, _com_separadores(html[inicio:fim], coladas[0], marcas)))
    # a marca numa quebra de parágrafo, antes da primeira letra ou depois da última, não cola nada
    if set(marcas) - separadas - set(quebras) - {0, len(letras)}:
        return None, ("células de tabela do .doc coladas no HTML do textutil, sem parágrafo correspondente na saída em "
                      "texto; conferir a tabela")
    for inicio, fim, novo in reversed(trocas):
        html = html[:inicio] + novo + html[fim:]
    return html, None


def html_do_doc_word(src):
    """(html, motivo) do .doc do Word em `src` pelo textutil, com as células de tabela coladas separadas
    (separar_celulas_word)."""
    html, txt = (subprocess.run(["textutil", "-convert", formato, "-stdout", src], capture_output=True, timeout=300)
                 .stdout.decode("utf-8", "replace") for formato in ("html", "txt"))
    return separar_celulas_word(html, txt)


def extrair_texto(bruto, url="", content_type=""):
    """Retorna (html, texto): PDF -> pdftotext; imagem -> OCR; DOC/DOCX/ODT/RTF -> textutil; HTML direto.

    O .doc do Word passa por html_do_doc_word, que separa as células de tabela que o HTML do textutil cola; quando não
    as separa com segurança, levanta CelulasWordColadas."""
    ext = os.path.splitext(url.split("?")[0])[1].lower()
    if imagem_bruta(bruto):
        return None, ocr_imagem(bruto)[0]
    if bruto[:4] == b"%PDF":
        with tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "a.pdf")
            open(pdf, "wb").write(bruto)
            r = subprocess.run(["pdftotext", "-q", "-layout", "-enc", "UTF-8", pdf, "-"], capture_output=True, timeout=300)
            texto = r.stdout.decode("utf-8", "replace")
        return None, texto
    if ext in (".doc", ".docx", ".odt", ".rtf") or bruto[:2] == b"PK" or bruto[:5] == b"{\\rtf" or bruto.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "a" + (".doc" if bruto.startswith(b"\xd0\xcf\x11\xe0") else ext or ".doc"))
            with open(src, "wb") as f:
                f.write(bruto)
            if shutil.which("textutil"):
                if bruto.startswith(b"\xd0\xcf\x11\xe0"):
                    html, motivo = html_do_doc_word(src)
                    if motivo:
                        raise CelulasWordColadas(motivo)
                    return html, None
                r = subprocess.run(["textutil", "-convert", "html", "-stdout", src], capture_output=True, timeout=300)
                return r.stdout.decode("utf-8", "replace"), None
            return None, texto_office_sem_textutil(bruto, src, ext)
    return decodificar(bruto, content_type), None


# Preposições e artigos nunca fecham um dispositivo; "e"/"ou" ficam de fora porque terminam incisos.
# Letra isolada só em minúscula: "ANEXO A" seguido de "ANEXO B" não é uma frase partida.
FIM_CONECTIVO = re.compile(r"\s(?:a|à|o)$|\s(?i:ao|as|os|da|de|do|das|dos|na|no|nas|nos|em|com|pela|pelo)$")
EPIGRAFE_LINHA = re.compile(
    r"^(?:LEI|DECRETO|RESOLU[ÇC][ÃA]O|PORTARIA|EMENDA|ATO|DELIBERA[ÇC][ÃA]O|INSTRU[ÇC][ÃA]O)\b.{0,40}?\bN",
    re.I,
)


# a linha só de número, com ou sem "R$": no OCR, cada célula de tabela sai numa linha, e o valor que cai na borda de
# mais da metade das páginas ("6.588.012,00" no fim da página 1 e no total do anexo da Lei 15.416/2024 de João Pessoa)
# sairia como rodapé repetido
NUMERO_SO = re.compile(r"(?:R\$ ?)?\d[\d.,]*")


def texto_pdf_para_md(texto, topo=8, pe=5, manter_primeira=None, manter_numeros=False):
    """Reconstrói parágrafos de texto extraído de PDF e marca artigos/títulos.

    Linha de borda que se repete em mais da metade das páginas é cabeçalho ou rodapé e sai. A epígrafe e as linhas que
    casam com `manter_primeira` (regex; os cabeçalhos "TÍTULO:", "CAPÍTULO:" e "SEÇÃO:" das folhas de manual do Banco
    Central, por exemplo) ficam na primeira vez em que aparecem. O número de até 3 algarismos sozinho na linha sai como
    número de página. Com `manter_numeros`, a linha só de número (NUMERO_SO, o valor ou o código de uma célula de
    tabela) nunca é cabeçalho nem rodapé, e o número sozinho só sai na primeira ou na última linha da página: no meio
    dela, é o dia datilografado na lacuna da epígrafe ("LEI N° 6.603 / 28 / DE Dezembro DE 1990")."""
    # cabeçalhos/rodapés: linhas nas bordas que se repetem em mais da metade das páginas
    paginas = [p.split("\n") for p in texto.split("\f")]
    cheias = [p for p in paginas if any(x.strip() for x in p)]
    bordas, pontas = [], []
    for p in paginas:
        idx = [i for i, x in enumerate(p) if x.strip()]
        bordas.append(set(idx[:topo] + idx[-pe:]))
        pontas.append({idx[0], idx[-1]} if idx else set())
    repetidas = set()
    if len(cheias) >= 2:
        freq = collections.Counter(
            ln for p, b in zip(paginas, bordas) for ln in {re.sub(r"\s+", " ", p[i]).strip() for i in b} if ln
        )
        repetidas = {ln for ln, c in freq.items() if c > len(cheias) / 2 and not re.match(r"^(Art|§)", ln)
                     and not (manter_numeros and NUMERO_SO.fullmatch(ln))}
    # fios decorativos (____ ou ----); as reticências de emendas ("Art. 5º .....") ficam
    linhas, vistas = [], set()
    for p, b, pt in zip(paginas, bordas, pontas):
        for i, ln in enumerate(p):
            ln = re.sub(r"_{5,}|[-–—=]{8,}", " ", ln).strip()
            n = re.sub(r"\s+", " ", ln)
            if i in b and n in repetidas:
                if (EPIGRAFE_LINHA.match(n) or (manter_primeira and manter_primeira.match(n))) and n not in vistas:
                    vistas.add(n)
                else:
                    ln = ""
            elif re.fullmatch(r"\d{1,3}", ln) and (i in pt or not manter_numeros):
                ln = ""
            linhas.append(ln)
    paras, atual = [], []
    inicio_bloco = re.compile(
        r"^(Art\.? ?\d|§ ?\d|Parágrafo único|[IVXLC]+ ?[-–—]|[a-z]\) |TÍTULO|CAPÍTULO|SEÇÃO|SUBSEÇÃO|LIVRO|ANEXO|"
        r"LEI |LEI COMPLEMENTAR|EMENDA|DECRETO|O GOVERNADOR|A GOVERNADORA|O PRESIDENTE|A MESA)", re.I
    )
    for ln in linhas:
        if not ln:
            if atual:
                paras.append(" ".join(atual))
                atual = []
            continue
        # citação quebrada na linha ("nos termos da / Lei nº 16.301…") continua a frase
        if atual and inicio_bloco.match(ln) and not FIM_CONECTIVO.search(atual[-1]):
            paras.append(" ".join(atual))
            atual = []
        atual.append(re.sub(r"\s{2,}", " ", ln))
    if atual:
        paras.append(" ".join(atual))
    out = []
    for p in paras:
        lvl = next((lv for rx, lv in HEADINGS if rx.match(p)), None)
        if lvl and len(p) < 200:
            out.append("#" * lvl + " " + p)
            continue
        m = LABEL.match(p)
        p = p.replace("*", "\\*").replace("_", "\\_")
        if m:
            p = f"**{m.group(1)}**{p[len(m.group(1)):]}"
        out.append(p)
    return "\n\n".join(out) + "\n"


OCR_BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bin", "ocr")
_ocr_vagas = threading.Semaphore(2)  # OCR é pesado: no máximo 2 simultâneos por processo


def ocr_disponivel():
    """Há motor de OCR de PDF nesta máquina: o Vision (scripts/bin/ocr, binário local fora do Git) ou o Tesseract com o
    pdftoppm. Sem nenhum, o ocr_pdf devolve texto vazio, e o PDF escaneado sai como ilegível."""
    return os.path.exists(OCR_BIN) or bool(shutil.which("tesseract") and shutil.which("pdftoppm"))
AVISO_OCR = "> Texto obtido por OCR a partir de PDF escaneado; pode conter erros de reconhecimento.\n\n"
AVISO_OCR_COLUNAS = ("> Texto obtido por OCR a partir de PDF escaneado, com cada página lida em duas colunas; "
                     "pode conter erros de reconhecimento.\n\n")
AVISO_OCR_IMAGEM = "> Texto obtido por OCR a partir de imagem; pode conter erros de reconhecimento.\n\n"
AVISO_SEM_TEXTO = ("> A fonte oficial não disponibiliza o texto desta norma: o documento servido "
                   "está vazio. Só os metadados foram preservados.\n\n")


def ocr_pdf_tesseract(bruto):
    """OCR de PDF escaneado com Tesseract + pdftoppm quando o binário Vision não está presente."""
    tesseract = shutil.which("tesseract")
    pdftoppm = shutil.which("pdftoppm")
    if not tesseract or not pdftoppm:
        return ""
    with _ocr_vagas, tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        with open(pdf, "wb") as f:
            f.write(bruto)
        r = subprocess.run(["pdftoppm", "-png", "-r", "300", pdf, os.path.join(tmp, "p")],
                           capture_output=True, timeout=300)
        if r.returncode != 0:
            return ""
        paginas = []
        for nome in sorted(n for n in os.listdir(tmp) if n.startswith("p") and n.endswith(".png")):
            img = os.path.join(tmp, nome)
            osd = subprocess.run([tesseract, img, "stdout", "--psm", "0"],
                                 capture_output=True, timeout=60,
                                 env={**os.environ, "OMP_THREAD_LIMIT": "1"})
            giro = re.search(r"Rotate:\s*(\d+)", osd.stdout.decode("utf-8", "replace"))
            psm = "1" if giro and giro[1] != "0" else "3"
            o = subprocess.run([tesseract, img, "stdout", "-l", "por", "--oem", "1", "--psm", psm],
                               capture_output=True, timeout=180,
                               env={**os.environ, "OMP_THREAD_LIMIT": "1"})
            paginas.append(o.stdout.decode("utf-8", "replace"))
        return "\f".join(paginas)


def rotacao_das_paginas(pdf):
    """Ângulo /Rotate de cada página, lido do pdfinfo; lista vazia sem o pdfinfo."""
    if not shutil.which("pdfinfo"):
        return []
    r = subprocess.run(["pdfinfo", "-f", "1", "-l", "99999", pdf], capture_output=True, timeout=120)
    return [int(x) for x in re.findall(r"^Page\s+\d+\s+rot:\s+(\d+)", r.stdout.decode("utf-8", "replace"), re.M)]


def ler_pgm(dados):
    """Imagem PGM binária (P5, 8 bits) do pdftoppm -gray: (largura, altura, bytes dos pixels)."""
    m = re.match(rb"P5\s+(?:#[^\n]*\n\s*)*(\d+)\s+(\d+)\s+(\d+)\s", dados)
    if not m or int(m[3]) > 255:
        raise ValueError("PGM P5 de 8 bits esperado")
    largura, altura = int(m[1]), int(m[2])
    return largura, altura, dados[m.end():m.end() + largura * altura]


def perfil_de_bordas(largura, altura, pixels, passo=2, limiar=60, y_ini=0, y_fim=None):
    """Quantas bordas verticais (pixel muito diferente do pixel `passo` linhas abaixo) há em cada coluna e em cada linha.

    Texto impresso tem bordas em quase toda linha; papel em branco, sombra da encadernação ou mancha uniforme não têm.
    Por isso a calha entre duas colunas aparece como vale de bordas, seja ela clara ou escura. `y_ini`/`y_fim`
    limitam as linhas consideradas (o miolo da página, sem cabeçalho e rodapé).
    """
    por_coluna = [0] * largura
    por_linha = [0] * altura
    for y in range(y_ini, (altura if y_fim is None else y_fim) - passo, passo):
        a = pixels[y * largura:(y + 1) * largura]
        b = pixels[(y + passo) * largura:(y + passo + 1) * largura]
        n = 0
        for x in range(largura):
            if abs(a[x] - b[x]) > limiar:
                por_coluna[x] += 1
                n += 1
        por_linha[y] = n
    return por_coluna, por_linha


def detectar_colunas(dados_pgm, largura_minima=0.015, faixa_borda=0.12):
    """Duas colunas de texto separadas por uma calha estável perto do meio da página.

    Devolve {"calha": (x0, x1), "topo": y0, "base": y1} em pixels da imagem, ou None quando a página é de uma
    coluna só ou a calha não é clara (estreita, com bordas em mais de 10% das linhas com texto, ou texto de um lado
    só). Cabeçalho ou rodapé que atravessa as duas colunas (título do livro, número da página) fica fora de topo/base.
    """
    largura, altura, pixels = ler_pgm(dados_pgm)
    _, por_linha = perfil_de_bordas(largura, altura, pixels)
    # a calha é procurada no miolo da página: cabeçalho e rodapé podem atravessá-la
    por_coluna, _ = perfil_de_bordas(largura, altura, pixels, y_ini=int(altura * faixa_borda), y_fim=int(altura * (1 - faixa_borda)))
    pico = max(por_coluna) if por_coluna else 0
    if not pico:
        return None
    janela = max(3, largura // 100)
    suave = [sum(por_coluna[max(0, x - janela):x + janela + 1]) / (2 * janela + 1) for x in range(largura)]
    centro = range(int(largura * 0.3), int(largura * 0.7))
    vale = min(centro, key=lambda x: suave[x])
    limiar_calha = 0.03 * pico
    if suave[vale] > limiar_calha:
        return None
    x0 = vale
    while x0 > 0 and suave[x0 - 1] <= limiar_calha:
        x0 -= 1
    x1 = vale
    while x1 < largura - 1 and suave[x1 + 1] <= limiar_calha:
        x1 += 1
    if x1 - x0 < largura * largura_minima or not (largura * 0.3 <= (x0 + x1) / 2 <= largura * 0.7):
        return None
    esquerda = sum(por_coluna[:x0]) / max(1, x0)
    direita = sum(por_coluna[x1 + 1:]) / max(1, largura - x1 - 1)
    if min(esquerda, direita) < 0.2 * pico:
        return None
    # linhas com texto em que a calha também tem borda: cabeçalho/rodapé atravessando as colunas, ou texto corrido
    passo = 2
    linhas_texto = [y for y in range(0, altura - passo, passo) if por_linha[y] > largura * 0.02]
    if not linhas_texto:
        return None
    atravessam = []
    for y in linhas_texto:
        a = pixels[y * largura + x0:y * largura + x1 + 1]
        b = pixels[(y + passo) * largura + x0:(y + passo) * largura + x1 + 1]
        if any(abs(p - q) > 60 for p, q in zip(a, b)):
            atravessam.append(y)
    topo, base = 0, altura
    no_topo = [y for y in atravessam if y < altura * faixa_borda]
    na_base = [y for y in atravessam if y > altura * (1 - faixa_borda)]
    no_meio = [y for y in atravessam if altura * faixa_borda <= y <= altura * (1 - faixa_borda)]
    if len(no_meio) > 0.1 * len(linhas_texto):
        return None
    if no_topo:
        topo = min(altura - 1, max(no_topo) + 3 * passo)
    if na_base:
        base = max(topo + 1, min(na_base) - 3 * passo)
    return {"calha": (x0, x1), "topo": topo, "base": base}


NUMERO_DE_PAGINA_SOLTO = re.compile(r"^\s*[-–—]?\s*\d{1,3}\s*[-–—]\s*$|^\s*[-–—]\s*\d{1,3}\s*$")


def sem_numero_de_pagina_nas_bordas(texto):
    """Tira o número de página ("— 43 —") quando é a primeira ou a última linha da coluna lida pelo OCR."""
    linhas = texto.strip().split("\n")
    while linhas and NUMERO_DE_PAGINA_SOLTO.match(linhas[0]):
        linhas.pop(0)
    while linhas and NUMERO_DE_PAGINA_SOLTO.match(linhas[-1]):
        linhas.pop()
    return "\n".join(linhas)


def numero_de_paginas(pdf):
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, timeout=120).stdout.decode("utf-8", "replace")
    m = re.search(r"^Pages:\s+(\d+)", info, re.M)
    return int(m[1]) if m else 0


def layouts_das_paginas(pdf, tmp):
    """detectar_colunas de cada página (render em 100 dpi, cinza); lista com um layout ou None por página."""
    layouts = []
    for n in range(1, numero_de_paginas(pdf) + 1):
        base = os.path.join(tmp, f"g{n}")
        r = subprocess.run(["pdftoppm", "-gray", "-r", "100", "-f", str(n), "-l", str(n), pdf, base], capture_output=True, timeout=600)
        pgm = next((os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith(f"g{n}") and f.endswith(".pgm")), None)
        layout = None
        if r.returncode == 0 and pgm:
            with open(pgm, "rb") as f:
                try:
                    layout = detectar_colunas(f.read())
                except ValueError:
                    layout = None
        layouts.append(layout)
    return layouts


def ocr_vision_por_pagina(pdf, tmp, colunas=False):
    """Páginas giradas (/Rotate 90, scanners em paisagem): o Vision lê o PDF sem aplicar a rotação e perde ou
    embaralha o texto; o pdftoppm aplica, então cada página vai como imagem. Páginas separadas por \f, como no pdftotext.

    Com `colunas` (True, ou a lista de layouts já detectados), cada página passa por detectar_colunas em 100 dpi; quando há duas colunas (páginas de livro
    digitalizadas em dupla, por exemplo), a esquerda e a direita são renderizadas em separado a 300 dpi, com a calha
    inteira de margem, lidas uma de cada vez e emendadas esquerda depois direita, sem o cabeçalho ou rodapé que
    atravessa as colunas. Devolve (texto, modo), modo "colunas" se alguma página foi lida assim, senão "pagina".
    """
    layouts = colunas if isinstance(colunas, list) else (layouts_das_paginas(pdf, tmp) if colunas else [])
    total = len(layouts) or numero_de_paginas(pdf)
    if not total:
        return "", "pagina"
    paginas, modo = [], "pagina"
    for n in range(1, total + 1):
        layout = layouts[n - 1] if n <= len(layouts) else None
        if layout:
            (x0, x1), topo, base_y = layout["calha"], layout["topo"], layout["base"]
            recortes = [(0, topo, (x1 + 1) * 3, (base_y - topo) * 3), (x0 * 3, topo, 10 ** 6, (base_y - topo) * 3)]
            textos = []
            for k, (x, y, w, h) in enumerate(recortes):
                saida = os.path.join(tmp, f"c{n}_{k}")
                r = subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", str(n), "-l", str(n), "-x", str(x), "-y", str(y * 3),
                                    "-W", str(w), "-H", str(h), pdf, saida], capture_output=True, timeout=600)
                png = next((os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith(f"c{n}_{k}") and f.endswith(".png")), None)
                if r.returncode != 0 or not png:
                    textos = None
                    break
                r = subprocess.run([OCR_BIN, png], capture_output=True, timeout=600)
                textos.append(sem_numero_de_pagina_nas_bordas(r.stdout.decode("utf-8", "replace")))
            if textos is not None:
                paginas.append("\n".join(t for t in textos if t))
                modo = "colunas"
                continue
        saida = os.path.join(tmp, f"p{n}")
        r = subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", str(n), "-l", str(n), pdf, saida], capture_output=True, timeout=600)
        png = next((os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith(f"p{n}") and f.endswith(".png")), None)
        if r.returncode != 0 or not png:
            paginas.append("")
            continue
        r = subprocess.run([OCR_BIN, png], capture_output=True, timeout=600)
        paginas.append(r.stdout.decode("utf-8", "replace"))
    return "\f".join(paginas), modo


def ocr_pdf_detalhado(bruto, colunas=False):
    """OCR com o Vision do macOS (scripts/bin/ocr) ou Tesseract no Linux: (texto, modo), modo "pagina" ou "colunas"."""
    texto = ""
    if os.path.exists(OCR_BIN):
        with _ocr_vagas, tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "a.pdf")
            with open(pdf, "wb") as f:
                f.write(bruto)
            # só a página girada ou com duas colunas é lida página a página; o resto vai inteiro ao Vision, como sempre
            layouts = layouts_das_paginas(pdf, tmp) if colunas and shutil.which("pdftoppm") else []
            if (any(layouts) or any(rotacao_das_paginas(pdf))) and shutil.which("pdftoppm"):
                texto, modo = ocr_vision_por_pagina(pdf, tmp, layouts or False)
            else:
                r = subprocess.run([OCR_BIN, pdf], capture_output=True, timeout=1800)
                texto, modo = r.stdout.decode("utf-8", "replace"), "pagina"
            if len(re.sub(r"\W", "", texto)) >= 80:
                return texto, modo
    # sem Tesseract, o pouco que o Vision leu continua valendo, como antes do fallback
    return ocr_pdf_tesseract(bruto) or texto, "pagina"


def ocr_pdf(bruto):
    """OCR com o Vision do macOS (scripts/bin/ocr) ou Tesseract no Linux."""
    return ocr_pdf_detalhado(bruto)[0]


def ocr_imagem(bruto):
    programa = shutil.which("tesseract")
    dados = os.path.join(os.path.dirname(OCR_BIN), "tessdata")
    modelo = os.path.join(dados, "por.traineddata")
    aprovado = "711de9dbb8052067bd42f16b9119967f30bada80d57e2ef24f65d09f531adb04"
    if programa and os.path.isfile(modelo):
        with open(modelo, "rb") as f:
            confere = hashlib.sha256(f.read()).hexdigest() == aprovado
        if confere:
            try:
                with _ocr_vagas:
                    r = subprocess.run([programa, "stdin", "stdout", "--tessdata-dir", dados,
                                        "-l", "por", "--oem", "1", "--psm", "3"], input=bruto,
                                       capture_output=True, timeout=180, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
                texto = r.stdout.decode("utf-8", "replace")
                if r.returncode == 0 and len(re.sub(r"\W", "", texto)) >= 80:
                    return texto, "Tesseract, português, tessdata_best"
            except (OSError, subprocess.TimeoutExpired):
                pass
    return ocr_pdf(bruto), "Vision do macOS"


def pdf_escaneado(texto):
    """Pouco texto por página = PDF de imagem (às vezes só com um carimbo ou cabeçalho em texto)."""
    paginas = max(1, len([p for p in texto.split("\f") if p.strip()]))
    return len(re.sub(r"\W", "", texto)) / paginas < 300


# "LM 4637 Página PAGE 32", "PAGE 2", "PAGE \\*ARABIC 2" (o asterisco sai escapado no Markdown) ou "PAGE" sozinho
CAMPO_PAGINA_WORD = re.compile(r"[^\n]{0,80}\bPAGE(?: \\*\*ARABIC)? \d+(?: de NUMPAGES \d+)?|PAGE")


def sem_campo_pagina_word(corpo):
    """Tira do fim o cabeçalho/rodapé do Word que a conversão anexa com o código de campo ("LM 4637 Página PAGE 32")."""
    fim = corpo[len(corpo.rstrip("\n")):]
    paragrafos = corpo.rstrip("\n").split("\n\n")
    while paragrafos and CAMPO_PAGINA_WORD.fullmatch(paragrafos[-1].strip()):
        paragrafos.pop()
    return "\n\n".join(paragrafos) + fim


# carimbo da assinatura eletrônica da plataforma 1Doc, impresso na vertical na margem direita de cada página:
#   "Assinado por 2 pessoas: FULANO DE TAL e BELTRANA DA SILVA"
#   "Para verificar a validade das assinaturas, acesse https://jarinu.1doc.com.br/verificacao/9829-CFDB-A882-5954 e ..."
# O `pdftotext -layout` o devolve como linha própria no meio do corpo, cercada de linhas em branco que partem o
# parágrafo; por isso a página é lida recortada à esquerda da faixa do carimbo. Na mesma faixa vem às vezes o carimbo
# do sistema da Câmara de Jarinu, com o modelo por preencher: "ASSINADO POR $ASSINANTE$ - $DATAHORAASSINATURA$ -
# 703F-05ZZ-3B0X-1MVE".
CARIMBO_1DOC = re.compile(r"Assinado por \d+ pessoas?:|Para verificar a validade das assinaturas|1doc\.com\.br/verificacao|"
                          r"ASSINADO POR \S+ - \S+ - [0-9A-Z]{4}(?:-[0-9A-Z]{4}){3}")


def texto_pdf_sem_carimbo_1doc(pdf):
    """(texto, None) do PDF em `pdftotext -layout`, página a página, cada página recortada à esquerda da faixa vertical
    do carimbo 1Doc quando ela existe; (None, motivo) quando alguma palavra do corpo invade a faixa ou quando sobra
    pedaço do carimbo no texto. Páginas separadas por \\f, como no pdftotext."""
    saida = subprocess.run(["pdftotext", "-q", "-bbox", pdf, "-"], capture_output=True, timeout=300).stdout.decode("utf-8", "replace")
    paginas = re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', saida, re.S)
    textos = []
    for n, (largura, altura, miolo) in enumerate(paginas, 1):
        largura, altura = float(largura), float(altura)
        palavras = [(float(a), float(b), float(c), float(d), _html.unescape(w)) for a, b, c, d, w in
                    re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', miolo)]
        # palavra vertical na margem direita: mais alta que larga, a partir de 85% da largura da página
        verticais = [p for p in palavras if p[0] > largura * 0.85 and len(p[4]) >= 2 and (p[3] - p[1]) > 1.5 * (p[2] - p[0])]
        args = ["-f", str(n), "-l", str(n)]
        if verticais:
            # a faixa é a das palavras verticais; dentro dela também os números e letras soltos do carimbo ("2", "e")
            x0, x1 = min(p[0] for p in verticais) - 1, max(p[2] for p in verticais) + 1
            corte = x0
            invasoras = [p for p in palavras if p[2] > corte and not (p[0] >= x0 and p[2] <= x1)]
            if invasoras:
                return None, f"palavra do corpo na faixa do carimbo 1Doc na página {n} (\"{invasoras[0][4]}\"); conferir o recorte"
            args += ["-x", "0", "-y", "0", "-W", str(int(corte)), "-H", str(int(altura) + 1)]
        r = subprocess.run(["pdftotext", "-q", "-layout", "-enc", "UTF-8", *args, pdf, "-"], capture_output=True, timeout=300)
        textos.append(r.stdout.decode("utf-8", "replace").rstrip("\f"))
    texto = "\f".join(textos)
    if CARIMBO_1DOC.search(texto):
        return None, "sobrou parte do carimbo de assinatura 1Doc no texto; conferir o recorte da margem"
    return texto, None


# PDF sem camada de texto com o carimbo 1Doc: em João Pessoa, o ato sai do 1Doc impresso pelo "Microsoft: Print To
# PDF", que desenha o texto como contorno, e só o OCR o lê. Lida a página inteira, as duas linhas verticais do carimbo
# entram no meio dos parágrafos ("Realocação de CÍCERO DE LUCENA FILHO Dotações Orçamentárias"), em pedaços que o
# OCR lê cada vez de um jeito ("a validade das assinaturas, acesse https://joaopessoa.", "1doc.com.br/verif"); o
# CARIMBO_1DOC, feito para a camada de texto, não os reconhece todos.
CARIMBO_1DOC_OCR = re.compile(CARIMBO_1DOC.pattern + r"|(?i:validade das assinaturas|verificar a validade|"
                              r"1\s?doc\.com|assinado por \d+ pessoas?\b)")
# o que fica acima do fio do timbre só sai quando o OCR dele é o de um timbre, sem nada de dispositivo
TIMBRE_OCR = re.compile(r"(?i)prefeitura|c[âa]mara|gabinete|estado d[ae]|munic[íi]pio|secretaria")
# o nome da Casa no timbre, sozinho na linha: "- Casa de Napoleão Laureano -", o da Câmara de João Pessoa
NOME_DA_CASA = re.compile(r"(?i)^\W*casa (?:d[aeo]s? )?\w+(?: \w+){0,3}\W*$")
DISPOSITIVO_OCR = re.compile(r"(?i)\bart\b|§|\banexo\b|\blei\b|\bdecreto\b|\btabela\b|\bquadro\b|\bresolu")
RODAPE_PAGINA = re.compile(r"(?i)^\s*p[áa]gina\s*\d+\s*(?:de|/)\s*\d+\s*$")
# tinta: pixel cinza abaixo de 160, marcado "1"; papel, "0"
_TINTA = bytes(49 if v < 160 else 48 for v in range(256))


def _maior_corrida_de_tinta(linha):
    return max(map(len, linha.translate(_TINTA).split(b"0")))


def fio_do_timbre(largura, altura, pixels, ate=0.25, minimo=0.5):
    """y (pixels da imagem) da última linha do fio horizontal que fecha o timbre: a primeira linha, no quarto de cima
    da página, com tinta corrida em `minimo` da largura ou mais. Texto não faz corrida assim: há papel entre as
    letras. None sem fio."""
    for y in range(int(altura * ate)):
        if _maior_corrida_de_tinta(pixels[y * largura:(y + 1) * largura]) >= largura * minimo:
            while y + 1 < altura and _maior_corrida_de_tinta(pixels[(y + 1) * largura:(y + 2) * largura]) >= largura * minimo:
                y += 1
            return y
    return None


def faixa_do_carimbo_1doc(largura, altura, pixels, y0=0, ruido=2):
    """x (pixels da imagem) onde cortar a página à esquerda da faixa vertical do carimbo 1Doc, na margem direita: o
    meio do vão entre o corpo e a faixa. Conta a tinta por coluna no quarto direito da página, de `y0` para baixo,
    sem as linhas de fio horizontal (do timbre ou de tabela), e sem as colunas com até `ruido` pixels de tinta
    (antisserrilhado, sujeira). None sem tinta a partir de 92% da largura. ValueError quando o corpo encosta na
    faixa: sem vão de 1% da largura entre os dois, ou faixa que começa antes de 85% da largura ou passa de 10% dela."""
    inicio = int(largura * 0.75)
    tinta = [0] * (largura - inicio)
    for y in range(y0, altura):
        marcada = pixels[y * largura + inicio:(y + 1) * largura].translate(_TINTA)
        if max(map(len, marcada.split(b"0"))) >= largura * 0.08:
            continue
        for i, v in enumerate(marcada):
            if v == 49:
                tinta[i] += 1
    colunas = [inicio + i for i, n in enumerate(tinta) if n > ruido]
    if not colunas or colunas[-1] < largura * 0.92:
        return None
    vao = max(3, int(largura * 0.01))
    blocos = []
    for x in colunas:
        if blocos and x - blocos[-1][1] <= vao:
            blocos[-1][1] = x
        else:
            blocos.append([x, x])
    x0, x1 = blocos[-1]
    if x0 < largura * 0.85 or x1 - x0 > largura * 0.10:
        raise ValueError("o corpo encosta na faixa do carimbo 1Doc")
    corpo = blocos[-2][1] if len(blocos) > 1 else inicio
    return (corpo + x0) // 2


def _ruido_do_brasao(ln):
    """Linha de até 3 palavras e 25 caracteres, sem dispositivo: o que o OCR tira do brasão ("CABERI")."""
    return len(ln) <= 25 and len(ln.split()) <= 3 and not DISPOSITIVO_OCR.search(ln)


def _chave_do_timbre(ln):
    return normalizar_chave(ln).replace(" ", "")


# entre as chaves do timbre, a marca do timbre que tem ruído depois de uma linha de nome: o logotipo de 2021 põe
# "cidade que cuida" entre "PREFEITURA" e "GABINETE DO PREFEITO", e o de 2015, "JOAO / PESSOA" depois de "PREFEITURA DE"
RUIDO_ENTRE_NOMES = "*"


# a epígrafe em que o OCR colou o "LEI" ao "N.°" ("LEIN.° 8.748 _ DE 30 DE DEZEMBRO DE 1998", de João Pessoa), que o
# EPIGRAFE_LINHA não reconhece por falta do espaço
EPIGRAFE_COLADA = re.compile(r"(?i)^LEIN[.°º]")


def _linha_de_timbre(ln):
    """Linha com o nome da prefeitura ou da câmara (TIMBRE_OCR) ou com o nome da Casa (NOME_DA_CASA), sem nada de
    dispositivo."""
    return bool(TIMBRE_OCR.search(ln) or NOME_DA_CASA.match(ln)) and not DISPOSITIVO_OCR.search(ln)


def sem_timbre_antes_da_epigrafe(texto):
    """Tira, da primeira página, o timbre sem fio que vem antes da epígrafe: as linhas com o nome da prefeitura, da
    câmara ou da Casa (_linha_de_timbre) e o ruído do brasão ("CABERI", "INTREPIDA & ORIGIND"). Só quando a epígrafe
    (EPIGRAFE_LINHA, ou a EPIGRAFE_COLADA pelo OCR) está nas 8 primeiras linhas com texto e tudo antes dela é
    timbre, sem nada de dispositivo; senão o texto fica como está. Devolve o texto e as chaves das linhas de nome
    tiradas, que sem_timbre_repetido tira das outras páginas, com RUIDO_ENTRE_NOMES quando há ruído depois do
    primeiro nome."""
    linhas = texto.split("\n")
    cheias = [i for i, ln in enumerate(linhas) if ln.strip()]
    for k, i in enumerate(cheias[:8]):
        if EPIGRAFE_LINHA.match(linhas[i].strip()) or EPIGRAFE_COLADA.match(linhas[i].strip()):
            antes = [linhas[j].strip() for j in cheias[:k]]
            if antes and all(_linha_de_timbre(ln) or _ruido_do_brasao(ln) for ln in antes):
                nomes = [j for j, ln in enumerate(antes) if _linha_de_timbre(ln)]
                chaves = {_chave_do_timbre(antes[j]) for j in nomes}
                if nomes and len(nomes) < len(antes) - nomes[0]:
                    chaves.add(RUIDO_ENTRE_NOMES)
                return "\n".join(linhas[i:]), chaves
            break
    return texto, set()


def sem_timbre_repetido(texto, chaves):
    """Tira do topo de uma página seguinte o timbre que sem_timbre_antes_da_epigrafe achou na primeira: nas 6 primeiras
    linhas com texto, o ruído do brasão e, depois dele, as linhas cujas chaves estão em `chaves`, cada uma uma vez. O
    ruído depois de um nome só é aceito quando o timbre da primeira página também o tinha (RUIDO_ENTRE_NOMES). A
    primeira outra linha fecha o timbre: a tabela de órgãos de um anexo que repete "Gabinete do Prefeito" logo abaixo
    dele fica. Sem isso, o timbre da página 2 ficaria no texto: o texto_pdf_para_md só tira a linha de borda que se
    repete em mais da metade das páginas, e a da primeira já saiu."""
    linhas = texto.split("\n")
    restantes, ultima = set(chaves) - {RUIDO_ENTRE_NOMES}, None
    entre_nomes = RUIDO_ENTRE_NOMES in chaves
    for i in [i for i, ln in enumerate(linhas) if ln.strip()][:6]:
        ln = linhas[i].strip()
        if _chave_do_timbre(ln) in restantes:
            restantes.discard(_chave_do_timbre(ln))
            ultima = i
        elif not ((ultima is None or entre_nomes) and _ruido_do_brasao(ln)):
            break
    return texto if ultima is None else "\n".join(linhas[ultima + 1:])


def sem_timbre_na_camada_de_texto(texto):
    """O mesmo timbre sem fio na camada de texto do PDF (páginas separadas por \\f): sai da primeira página o que vem
    antes da epígrafe (sem_timbre_antes_da_epigrafe) e, das outras, as mesmas linhas no topo (sem_timbre_repetido)."""
    primeira, *outras = texto.split("\f")
    primeira, chaves = sem_timbre_antes_da_epigrafe(primeira)
    if chaves:
        outras = [sem_timbre_repetido(pagina, chaves) for pagina in outras]
    return "\f".join([primeira, *outras])


def sem_rodape_de_pagina(texto):
    """Tira o rodapé "Página 2 de 6" das três últimas linhas com texto da página lida pelo OCR."""
    linhas = texto.split("\n")
    finais = [i for i, ln in enumerate(linhas) if ln.strip()][-3:]
    return "\n".join(ln for i, ln in enumerate(linhas) if not (i in finais and RODAPE_PAGINA.match(ln)))


def _ocr_de_png(png, linhas=False):
    """Texto do OCR de uma imagem PNG: o Vision (scripts/bin/ocr) ou, sem ele, o Tesseract em português.

    `linhas` pede ao Vision a leitura por linha (ocr.swift --linhas): os pedaços que ele devolve separados na mesma
    altura saem da esquerda para a direita, e não pela altura de cada um. O binário anterior à opção não a conhece e
    recusa a imagem: em vez de devolver a página vazia, o erro pede para recompilá-lo."""
    if os.path.exists(OCR_BIN):
        r = subprocess.run([OCR_BIN, *(["--linhas"] if linhas else []), png], capture_output=True, timeout=600)
        if linhas and r.returncode != 0:
            raise RuntimeError(f"o OCR por linha falhou (saída {r.returncode}: "
                               f"{r.stderr.decode('utf-8', 'replace').strip()[:200]}); se o binário for anterior ao "
                               f"--linhas, recompile-o: swiftc -O scripts/ocr.swift -o scripts/bin/ocr")
        return r.stdout.decode("utf-8", "replace")
    tesseract = shutil.which("tesseract")
    if not tesseract:
        return ""
    r = subprocess.run([tesseract, png, "stdout", "-l", "por", "--oem", "1", "--psm", "3"], capture_output=True,
                       timeout=300, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
    return r.stdout.decode("utf-8", "replace")


def _pagina_em_imagem(pdf, n, tmp, nome, *args):
    """Caminho da página n renderizada pelo pdftoppm (um arquivo só, sem número de página no nome), ou None."""
    raiz = os.path.join(tmp, nome)
    r = subprocess.run(["pdftoppm", *args, "-singlefile", "-f", str(n), "-l", str(n), pdf, raiz], capture_output=True, timeout=600)
    feitos = [os.path.join(tmp, f) for f in os.listdir(tmp) if f in (nome + ".png", nome + ".pgm")]
    return feitos[0] if r.returncode == 0 and feitos else None


def ocr_pdf_recortado(bruto, carimbo_1doc=False, timbre=False):
    """OCR do PDF sem camada de texto página a página, a 300 dpi e por linha (_ocr_de_png com `linhas`, que põe na
    ordem os pedaços do formulário preenchido), cada página recortada pelo que se vê nela a 100 dpi:
    com `carimbo_1doc`, à esquerda da faixa vertical do carimbo 1Doc (faixa_do_carimbo_1doc); com `timbre`, abaixo do
    fio que fecha o timbre no topo (fio_do_timbre), quando o OCR do que fica acima dele é o de um timbre; e sem o timbre
    sem fio que vem antes da epígrafe na primeira página (sem_timbre_antes_da_epigrafe) e no topo das outras
    (sem_timbre_repetido). O rodapé "Página N de M" sai de cada página. (texto, None), páginas separadas por \\f;
    (None, motivo) quando o corpo
    encosta na faixa do carimbo, quando uma página não renderiza ou quando sobra pedaço do carimbo no texto."""
    paginas, timbre_lido = [], set()
    with _ocr_vagas, tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        with open(pdf, "wb") as f:
            f.write(bruto)
        for n in range(1, numero_de_paginas(pdf) + 1):
            pgm = _pagina_em_imagem(pdf, n, tmp, f"g{n}", "-gray", "-r", "100")
            if not pgm:
                return None, f"a página {n} do PDF não renderizou; conferir o arquivo"
            with open(pgm, "rb") as f:
                largura, altura, pixels = ler_pgm(f.read())
            fio = fio_do_timbre(largura, altura, pixels) if timbre else None
            corte = largura
            if carimbo_1doc:
                try:
                    corte = faixa_do_carimbo_1doc(largura, altura, pixels, 0 if fio is None else fio + 1) or largura
                except ValueError as e:
                    return None, f"{e} na página {n}; conferir o recorte da margem"

            def ler(nome, y, h):
                png = _pagina_em_imagem(pdf, n, tmp, nome, "-png", "-r", "300", "-x", "0", "-y", str(y * 3),
                                        "-W", str(corte * 3), "-H", str(h * 3))
                return _ocr_de_png(png, linhas=True) if png else ""
            topo = 0
            if fio is not None:
                cabeca = ler(f"t{n}", 0, fio + 1)
                if TIMBRE_OCR.search(cabeca) and not DISPOSITIVO_OCR.search(cabeca):
                    topo = fio + 2
            pagina = sem_rodape_de_pagina(ler(f"p{n}", topo, altura - topo))
            if timbre and n == 1:
                pagina, timbre_lido = sem_timbre_antes_da_epigrafe(pagina)
            elif timbre and timbre_lido:
                pagina = sem_timbre_repetido(pagina, timbre_lido)
            paginas.append(pagina.rstrip("\n"))
    texto = "\f".join(paginas)
    if CARIMBO_1DOC_OCR.search(texto):
        return None, "sobrou parte do carimbo de assinatura 1Doc no OCR; conferir o recorte da margem"
    return texto, None


def documento_para_md(bruto, url="", content_type="", remover_inicio=(), colunas=False, carimbo_1doc=False,
                      timbre=False):
    """Converte um documento baixado (HTML, PDF, DOC...) em Markdown. Retorna (corpo, None) ou (None, motivo).

    `colunas` liga, só no OCR de PDF escaneado, a leitura por coluna das páginas em duas colunas (detectar_colunas).
    `carimbo_1doc` lê o PDF que traz o carimbo de assinatura da plataforma 1Doc recortado à esquerda dele
    (texto_pdf_sem_carimbo_1doc; no PDF sem camada de texto, ocr_pdf_recortado) e recusa o documento em que o recorte
    não é seguro. `timbre`, no PDF sem camada de texto, lê cada página abaixo do fio que fecha o timbre
    (ocr_pdf_recortado); no PDF com camada de texto, tira o timbre sem fio (sem_timbre_na_camada_de_texto). No texto do
    ocr_pdf_recortado, que já tira o timbre e o rodapé, a linha só de número só sai como número de página, na ponta da
    página (texto_pdf_para_md com `manter_numeros`)."""
    if b"\0" in bruto[:4096] and not (imagem_bruta(bruto) or bruto.startswith(
            (b"%PDF", b"\xd0\xcf\x11\xe0", b"PK", b"\xff\xfe", b"\xfe\xff"))):
        return None, "formato binário não reconhecido; arquivo oficial possivelmente corrompido"
    motor_imagem = ""
    if imagem_bruta(bruto):
        texto, motor_imagem = ocr_imagem(bruto)
        html = None
    else:
        try:
            html, texto = extrair_texto(bruto, url, content_type)
        except CelulasWordColadas as e:
            return None, str(e)
    if texto is not None:
        recortado = False
        aviso = AVISO_OCR_IMAGEM.replace("imagem;", f"imagem ({motor_imagem});") if motor_imagem else ""
        if not imagem_bruta(bruto) and pdf_escaneado(texto):
            texto_ocr, modo = ocr_pdf_detalhado(bruto, colunas)
            if len(re.sub(r"\W", "", texto_ocr)) > len(re.sub(r"\W", "", texto)):
                texto, aviso = texto_ocr, (AVISO_OCR_COLUNAS if modo == "colunas" else AVISO_OCR)
                # o carimbo só é recortado quando o OCR da página inteira o leu: margem direita sem ele fica
                recortar_carimbo = carimbo_1doc and bool(CARIMBO_1DOC_OCR.search(texto))
                if modo == "pagina" and (recortar_carimbo or timbre):
                    texto, motivo = ocr_pdf_recortado(bruto, carimbo_1doc=recortar_carimbo, timbre=timbre)
                    if motivo:
                        return None, motivo
                    recortado = True
        if carimbo_1doc and bruto[:4] == b"%PDF" and CARIMBO_1DOC.search(texto):
            with tempfile.TemporaryDirectory() as tmp:
                pdf = os.path.join(tmp, "a.pdf")
                open(pdf, "wb").write(bruto)
                texto, motivo = texto_pdf_sem_carimbo_1doc(pdf)
            if motivo:
                return None, motivo
        if timbre and bruto[:4] == b"%PDF" and not aviso:
            texto = sem_timbre_na_camada_de_texto(texto)
        corpo = texto_pdf_para_md(texto, manter_numeros=recortado)
        if len(re.sub(r"\W", "", corpo)) < 80:
            return None, "imagem sem texto legível por OCR" if imagem_bruta(bruto) else "PDF sem texto legível (nem por OCR)"
        if len(corpo) < 1500 and re.search(r"não consta do acervo|não foi encontrada nos acervos", corpo, re.I):
            return None, "a fonte informa que o texto não está no acervo"
        return aviso + corpo, None
    corpo = html_para_md(html, remover_inicio)
    if bruto.startswith(b"\xd0\xcf\x11\xe0") or bruto[:2] == b"PK" or bruto[:5] == b"{\\rtf":
        corpo = sem_campo_pagina_word(corpo)  # DOC/DOCX/ODT/RTF convertidos via HTML
    if len(re.sub(r"\W", "", corpo)) < 40:
        return None, "documento vazio"
    return corpo, None
