"""Utilitários compartilhados pelos baixadores estaduais: rede com limite de taxa, gravação de Markdown e execução."""
import atexit
import bisect
import collections
import datetime as dt
import functools
import gzip
import html as _html
import hashlib
import io
import itertools
import json
import os
import re
import shutil
import struct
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
import numeracao_word
import planilha_word
import tabelas_word
import caracteres_invisiveis
import rodape_do_portal
import colunas_pdf
import hifen_de_linha
import leiaute_ocr
import leitura_dupla
import letras_espacadas
import tabela_trocada
import uso_privado
import windows1252

RAIZ_ESTADUAIS = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estaduais"))
DATAS_CONFERIDAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "datas-conferidas-estaduais.json")
TEXTOS_TROCADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "textos-trocados-estaduais.json")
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
        if enc.lower() in windows1252.ROTULOS:
            return windows1252.decodificar(dados)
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
    "ato institucional": ("atos-institucionais", "Ato Institucional"),
    "ato do comando supremo da revolucao": ("atos-institucionais", "Ato do Comando Supremo da Revolução"),
    "ato complementar": ("atos-complementares", "Ato Complementar"),
    # a legislação da Corte e do Primeiro Reinado que não é lei nem decreto
    "alvara": ("alvaras-e-cartas", "Alvará"),
    "carta de lei": ("alvaras-e-cartas", "Carta de Lei"),
    "carta regia": ("alvaras-e-cartas", "Carta Régia"),
    "carta imperial": ("alvaras-e-cartas", "Carta Imperial"),
    "proclamacao": ("alvaras-e-cartas", "Proclamação"),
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
    "decreto do poder legislativo nao numerado": ("decretos-legislativos", "Decreto do Poder Legislativo (não numerado)"),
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


@functools.lru_cache(maxsize=None)
def textos_trocados():
    """{caminho no acervo: o ato} das normas cujo arquivo, na fonte, é o de outra."""
    if not os.path.exists(TEXTOS_TROCADOS):
        return {}
    with open(TEXTOS_TROCADOS, encoding="utf-8") as f:
        return {a["caminho"]: a for a in json.load(f)["atos"]}


def so_letras_e_numeros(texto):
    return re.sub(r"[\W_]+", "", texto).lower()


def caminhos(uf, pasta, ano, slug):
    """(.md, HTML da fonte). O ato cuja data a fonte erra fica no caminho da data conferida (scripts/dados/datas-conferidas-estaduais.json)."""
    base = os.path.join(RAIZ_ESTADUAIS, uf)
    md = os.path.join(base, pasta, str(ano), slug + ".md")
    conferido = datas_conferidas()[0].get(os.path.relpath(md, RAIZ_ESTADUAIS))
    return (
        os.path.join(RAIZ_ESTADUAIS, conferido) if conferido else md,
        os.path.join(base, "_fonte", pasta, str(ano), slug + ".html.gz"),
    )


DE_TEXTO = {"titulo", "ementa", "versao_texto", "publicacao"}
LIGADURAS = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"}
# o PDF com a ligadura em fonte própria sai com um espaço depois dela: "Ofi cial", "fi cam". Só radicais que não são palavra
_LIGADURA_PARTIDA = re.compile(
    r"\b((?i:(?:in|hipo)?(?:ofi|defi|especifi|específi|classifi|gratifi|defl|sufi|profi|benefi|identifi|chefi|verifi|edifi|certifi|notifi|"
    r"justifi|qualifi|confi|efi|cartográfi|geográfi|hidrográfi|científi|cientifi|modifi|refl|infl|confl|gráfi|retifi|ratifi|simplifi|"
    r"unifi|artifi|difi|codifi|tráfi|intensifi|signifi|diversifi|quantifi))) (?=[a-zà-ú]{2})"
    r"|\b([Ff]i) (?=(?:m|ns|ca|cam|car|cará|carão|cando|cou|que|quem|nal|nais|xa|xo|zer|zerem|lhos?|lhas?|el|nan[cç]\w+|nalidades?|"
    r"scal\w*|scais|xad[oa]s?|xar|xação|rmad[oa]s?)\b)"
    r"|\b([Ff]l) (?=(?:uxos?|ora|ores|oresta\w*|uvial)\b)")
DE_LINHA = {"a", "b", "i", "u", "em", "strong", "font", "span", "sup", "sub", "small"}
DE_BLOCO = {"p", "br", "hr", "div", "table", "thead", "tbody", "tr", "td", "th", "ul", "ol", "li", "html", "head", "body", "title", "meta",
            "link", "img", "o:p", "vlibraswidget"}
ENTIDADE = re.compile(r"&(#\d+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
LIGACAO = re.compile(r"<a\b[^>]*?\bhref=[\"']?([^\"'\s>]*)[^>]*>(.*?)</a>", re.I | re.S)
MARCACAO = re.compile(r"</?(%s)(?:\s[^<>]*)?/?>" % "|".join(sorted(DE_LINHA | DE_BLOCO)), re.I)


def sem_ligaduras(texto):
    """"fi", "fl" e "ff" em letras comuns, e a palavra inteira quando a extração do PDF deixa um espaço depois da ligadura."""
    for ligadura, letras in LIGADURAS.items():
        texto = texto.replace(ligadura, letras)
    return _LIGADURA_PARTIDA.sub(lambda m: m[1] or m[2] or m[3], texto)


def sem_html(valor):
    """O texto de um campo do cabeçalho que a fonte dá em HTML: sem as marcas, com as entidades lidas.

    O endereço de uma ligação externa só fica se o texto dela não o diz ("DOPA" vira "DOPA (http://…)"). Sinais de menor e
    maior que não são marca ("n<100 dias", "a verba <<Socorros Públicos>>") ficam."""
    def ligacao(m):
        visivel = " ".join(MARCACAO.sub(" ", m[2]).split())
        return f"{visivel} ({m[1]})" if m[1].startswith("http") and "http" not in visivel else m[2]

    def entidade(m):
        lida = _html.unescape(m[0])
        return _html.unescape(f"&{m[1][0]}{m[1][1:].lower()};") if lida == m[0] else lida
    if not re.search(r"[<&]", valor):
        return valor
    valor = re.sub("(?s)(?:<!DOCTYPE|<meta |<html)(?:.*</html>|.*)", " ", valor)  # a página inteira, colada no meio da ementa
    valor = MARCACAO.sub(lambda m: "" if m[1].lower() in DE_LINHA else " ", LIGACAO.sub(ligacao, valor))
    valor = ENTIDADE.sub(entidade, ENTIDADE.sub(entidade, valor))
    return " ".join("".join(LIGADURAS.get(c, c) for c in valor).split())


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
    """O cabeçalho e o corpo do ato com a data, o número e o tipo conferidos. A fonte que já não dá o erro (`data_anterior`, e
    o número e o tipo de `anterior`) vale como está."""
    campos = dict(meta)
    if (campos.get("data") or "") != correcao["data_anterior"] or any((campos.get(k) or "") != v for k, v in correcao.get("anterior", {}).items()):
        return meta, corpo_md
    novos = {"titulo": correcao["titulo"], "data": correcao["data"], **correcao["campos"]}
    meta = [(k, novos.pop(k, v)) for k, v in meta]
    return meta + list(novos.items()), corpo_md.replace(f"# {campos.get('titulo')}\n", f"# {correcao['titulo']}\n", 1)


def gravar(md_path, fonte_path, html_bruto, meta, corpo_md):
    """Grava o HTML bruto (gzip) e o .md com front matter. `meta` é uma lista de pares (chave, valor)."""
    if trocado := textos_trocados().get(os.path.relpath(md_path, RAIZ_ESTADUAIS)):
        if so_letras_e_numeros(trocado["epigrafe"])[:40] in so_letras_e_numeros(corpo_md[:20000]):
            raise ValueError(f"o arquivo da fonte é o de outra norma: {trocado['titulo_do_texto']}")
    if correcao := datas_conferidas()[1].get(os.path.relpath(md_path, RAIZ_ESTADUAIS)):
        meta, corpo_md = com_data_conferida(meta, corpo_md, correcao)
    meta = [(k, caracteres_invisiveis.limpar(windows1252.ler(sem_ligaduras(sem_html(v)) if k in DE_TEXTO else v)) if isinstance(v, str) and k != "fonte" else v) for k, v in meta]
    corpo_md = rodape_do_portal.limpar(dict(meta).get("uf"), caracteres_invisiveis.limpar(sem_ligaduras(windows1252.ler(corpo_md))))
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


class DocWordRetido(ValueError):
    """O .doc do Word que html_do_doc_word não converte com segurança; a mensagem diz o motivo."""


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


# o .doc do Word 97 em diante: um arquivo OLE (Compound File Binary) com o fluxo WordDocument, que começa pelo FIB, e o
# fluxo de tabela (0Table ou 1Table), com a tabela de peças do texto (CLX)
_OLE_SETOR_DA_FAT, _OLE_FIM_DE_CADEIA, _OLE_SEM_SETOR = 0xFFFFFFFD, 0xFFFFFFFE, 0xFFFFFFFF
# o texto comprimido do Word tem um byte por caractere, no cp1252; o byte que o cp1252 não define vale o próprio código
_ANSI_WORD = "".join(chr(b) if b in (0x81, 0x8D, 0x8F, 0x90, 0x9D) else bytes([b]).decode("cp1252") for b in range(256))
# as marcas de campo no texto do Word: início, separador (a instrução vem antes dele, o resultado depois) e fim
INICIO_CAMPO_WORD, SEPARADOR_CAMPO_WORD, FIM_CAMPO_WORD = "\x13", "\x14", "\x15"
# a instrução de campo é procurada na saída do textutil com estas letras de contexto de cada lado, até esta distância
# (em letras) do lugar que a ordem do documento dá a ela
_CONTEXTO_CAMPO, _FOLGA_CAMPO = 12, 300
# Onde o FIB começa a dar o tamanho, em caracteres, de cada parte do documento: texto principal, notas de rodapé,
# cabeçalhos e rodapés, macros, comentários, notas de fim, caixas de texto e caixas de texto dos cabeçalhos, nessa
# ordem (FibRgLw97.ccpText no Word 97 em diante; no FIB do Word 6 e 95, que não tem csw nem cslw, o mesmo ccpText vem
# antes).
_CCP_WORD_97, _CCP_WORD_6 = 0x4C, 0x34
_PARTE_CAIXAS_DE_TEXTO = 6


def _fluxos_do_word(bruto, setores=None):
    """{nome: bytes} dos fluxos WordDocument, 0Table, 1Table e Data na raiz do arquivo OLE; None quando não há
    WordDocument ou a estrutura não fecha (cabeçalho, DIFAT, FAT, diretório e mini fluxo do MS-CFB). A lista
    `setores` recebe a faixa do arquivo, um range, de cada setor do WordDocument, na ordem dele."""
    try:
        if bruto[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
            return None
        bits, bits_mini = struct.unpack_from("<HH", bruto, 0x1E)
        if bits not in (9, 12) or bits_mini != 6:
            return None
        tam = 1 << bits
        n_fat, inicio_dir, _, corte, inicio_minifat, n_minifat, inicio_difat, n_difat = struct.unpack_from(
            "<8I", bruto, 0x2C)

        def setor(i):
            return bruto[(i + 1) * tam:(i + 2) * tam]

        def numeros(i):
            return struct.unpack_from(f"<{tam // 4}I", setor(i))

        def cadeia(inicio, tabela):
            setores, s = [], inicio
            while s not in (_OLE_FIM_DE_CADEIA, _OLE_SEM_SETOR):
                if s >= len(tabela) or len(setores) > len(tabela):
                    raise ValueError("cadeia de setores quebrada")
                setores.append(s)
                s = tabela[s]
            return setores

        difat, s = list(struct.unpack_from("<109I", bruto, 0x4C)), inicio_difat
        for _ in range(n_difat):
            if s in (_OLE_FIM_DE_CADEIA, _OLE_SEM_SETOR):
                break
            *mais, s = numeros(s)
            difat.extend(mais)
        fat = [n for s in difat[:n_fat] for n in numeros(s)]
        diretorio = b"".join(setor(s) for s in cadeia(inicio_dir, fat))
        entradas = []
        for i in range(0, len(diretorio) - 127, 128):
            e = diretorio[i:i + 128]
            tam_nome = min(struct.unpack_from("<H", e, 64)[0], 64)
            inicio, tamanho = struct.unpack_from("<IQ", e, 116)
            entradas.append((e[:max(0, tam_nome - 2)].decode("utf-16-le", "replace"), e[66],
                             *struct.unpack_from("<3I", e, 68), inicio, tamanho & 0xFFFFFFFF if bits == 9 else tamanho))
        # os fluxos da raiz: a árvore de irmãos (esquerda e direita) que começa no filho dela
        raiz, da_raiz, pendentes, vistas = entradas[0], {}, [entradas[0][4]], set()
        while pendentes:
            i = pendentes.pop()
            if i >= len(entradas) or i in vistas:
                continue
            vistas.add(i)
            pendentes += entradas[i][2:4]
            if entradas[i][1] == 2:
                da_raiz.setdefault(entradas[i][0], entradas[i])
        if "WordDocument" not in da_raiz:
            return None
        fluxos, mini, minifat = {}, None, None
        for nome in ("WordDocument", "0Table", "1Table", "Data"):
            if nome not in da_raiz:
                continue
            inicio, tamanho = da_raiz[nome][5:7]
            if tamanho < corte:
                if mini is None:
                    mini = b"".join(setor(s) for s in cadeia(raiz[5], fat))
                    minifat = [n for s in (cadeia(inicio_minifat, fat) if n_minifat else []) for n in numeros(s)]
                dados = b"".join(mini[s * 64:(s + 1) * 64] for s in cadeia(inicio, minifat))
            else:
                da_cadeia = cadeia(inicio, fat)
                dados = b"".join(setor(s) for s in da_cadeia)
                if setores is not None and nome == "WordDocument":
                    setores += [range((s + 1) * tam, (s + 2) * tam) for s in da_cadeia]
            if len(dados) < tamanho:
                return None
            fluxos[nome] = dados[:tamanho]
        return fluxos
    except (struct.error, ValueError, IndexError):
        return None


# o .doc aberto: os fluxos WordDocument e de tabela; (posição, tamanho) de cada estrutura no de tabela, na ordem do FIB;
# as peças do texto, (primeiro caractere, fim, posição no WordDocument, bytes por caractere); o tamanho de cada parte; e
# o fluxo Data, das imagens e das propriedades grandes
DocumentoWord = collections.namedtuple("DocumentoWord", "wd tabela estruturas pecas tamanhos dados")


def _abrir_doc_word(bruto):
    """(DocumentoWord, None) do .doc do Word 97 em diante, lido do binário (FIB e tabela de peças do MS-DOC), ou
    (None, motivo) quando não dá para lê-lo: OLE que não é do Word, Word 6 ou 95, documento criptografado ou estrutura
    que não fecha."""
    fluxos = _fluxos_do_word(bruto)
    if fluxos is None:
        return None, "OLE sem o fluxo WordDocument legível"
    wd = fluxos["WordDocument"]
    try:
        assinatura, nfib = struct.unpack_from("<HH", wd, 0)
        opcoes, csw = struct.unpack_from("<H", wd, 0x0A)[0], struct.unpack_from("<H", wd, 0x20)[0]
        if assinatura != 0xA5EC or nfib < 0xC1 or csw != 14:
            return None, "FIB que não é do Word 97 em diante"
        if opcoes & 0x0100:
            return None, "documento do Word criptografado"
        tabela = fluxos.get("1Table" if opcoes & 0x0200 else "0Table")
        if tabela is None:
            return None, "sem o fluxo de tabela do Word"
        cslw, tamanhos = struct.unpack_from("<H", wd, 0x3E)[0], struct.unpack_from("<8I", wd, _CCP_WORD_97)
        rg = 0x40 + cslw * 4
        quantas = struct.unpack_from("<H", wd, rg)[0]
        if quantas < 34:
            return None, "FIB sem a posição da tabela de peças"
        estruturas = list(struct.iter_unpack("<II", wd[rg + 2:rg + 2 + 8 * quantas]))
        fc_clx, lcb_clx = estruturas[33]
        clx, i = tabela[fc_clx:fc_clx + lcb_clx], 0
        while i < len(clx) and clx[i] == 1:  # Prc: propriedades, antes da tabela de peças
            i += 3 + struct.unpack_from("<h", clx, i + 1)[0]
        if i >= len(clx) or clx[i] != 2:
            return None, "CLX sem a tabela de peças"
        lcb = struct.unpack_from("<I", clx, i + 1)[0]
        plc, n = clx[i + 5:i + 5 + lcb], (lcb - 4) // 12
        cps, pecas = struct.unpack_from(f"<{n + 1}I", plc), []
        for k in range(n):
            fc = struct.unpack_from("<I", plc, 4 * (n + 1) + 8 * k + 2)[0]
            comprimida = bool(fc & 0x40000000)  # um byte por caractere
            fc &= 0x3FFFFFFF
            pecas.append((cps[k], cps[k + 1], fc // 2 if comprimida else fc, 1 if comprimida else 2))
    except (struct.error, IndexError):
        return None, "FIB ou tabela de peças do Word ilegível"
    return DocumentoWord(wd, tabela, estruturas, pecas, tamanhos, fluxos.get("Data", b"")), None


def texto_do_word(bruto, parte=0):
    """(texto, None) do documento principal do .doc do Word 97 em diante, lido do binário (_abrir_doc_word), com os
    caracteres de controle do Word, entre eles as marcas de campo; (None, motivo) quando não dá para lê-lo. `parte`
    escolhe outra parte do documento, na ordem em que o FIB dá o tamanho de cada uma (_CCP_WORD_97): 6 é o texto das
    caixas de texto."""
    doc, motivo = _abrir_doc_word(bruto)
    if doc is None:
        return None, motivo
    de, tamanho = sum(doc.tamanhos[:parte]), doc.tamanhos[parte]
    partes = []
    try:
        for cp, cp_fim, fc, largura in doc.pecas:
            if cp >= de + tamanho:
                break
            pulo = max(de - cp, 0)
            qtd = max(min(cp_fim, de + tamanho) - cp - pulo, 0)
            trecho = doc.wd[fc + largura * pulo:fc + largura * (pulo + qtd)]
            partes.append("".join(_ANSI_WORD[b] for b in trecho) if largura == 1
                          else trecho.decode("utf-16-le", "surrogatepass"))
    except UnicodeDecodeError:
        return None, "FIB ou tabela de peças do Word ilegível"
    texto = "".join(partes)
    # o tamanho conta unidades de UTF-16: o caractere fora do plano básico ocupa duas
    if len(texto.encode("utf-16-le", "surrogatepass")) // 2 != tamanho:
        return None, "tabela de peças do Word sem o texto inteiro"
    return texto, None


def faixas_de_instrucao(texto):
    """[(início, fim)] das instruções de campo no texto do Word: do INICIO_CAMPO_WORD ao separador ou, no campo sem
    resultado, ao FIM_CAMPO_WORD; em ordem, e unidas quando um campo está dentro da instrução de outro. O Word mostra
    o resultado do campo e esconde a instrução (HYPERLINK "https://...", PAGEREF _Toc8742465 \\h, EMBED Equation.3)."""
    abertos, faixas = [], []
    for m in re.finditer("[\x13\x14\x15]", texto):
        marca, i = m.group(), m.start()
        if marca == INICIO_CAMPO_WORD:
            abertos.append([i, None])
        elif marca == SEPARADOR_CAMPO_WORD and abertos and abertos[-1][1] is None:
            abertos[-1][1] = i
        elif marca == FIM_CAMPO_WORD and abertos:
            inicio, separador = abertos.pop()
            faixas.append((inicio, i if separador is None else separador))
    unidas = []
    for inicio, fim in sorted(faixas):
        if unidas and inicio <= unidas[-1][1]:
            unidas[-1][1] = max(unidas[-1][1], fim)
        else:
            unidas.append([inicio, fim])
    return [tuple(faixa) for faixa in unidas]


def _conta_como_letra(c):
    return c == "\x1e" or c >= " " and not c.isspace()


def _letra_comparavel(c):
    """A letra como o textutil a mostra: o hífen inseparável do Word (0x1E) sai como o caractere U+2011, e a caixa
    alta da formatação do Word ele aplica ao texto."""
    if c in "\x1e\u2011":
        return "-"
    maiuscula = c.upper()
    return maiuscula if len(maiuscula) == 1 else c


def _letras_da_saida(pedacos, e_html):
    """(letras comparáveis, pedaço de cada letra) da saída do textutil em pedaços; no HTML, só as do <body>."""
    letras, donos = [], []
    no_corpo = not e_html or not any(p[:5].lower() == "<body" for p in pedacos)
    for k, pedaco in enumerate(pedacos):
        if e_html and len(pedaco) > 1 and pedaco[0] == "<":
            no_corpo = no_corpo or pedaco[:5].lower() == "<body"
            continue
        if no_corpo:
            for c in _html.unescape(pedaco) if e_html and len(pedaco) > 1 else pedaco:
                if _conta_como_letra(c):
                    letras.append(_letra_comparavel(c))
                    donos.append(k)
    return "".join(letras), donos


def _instrucoes_na_saida(letras, blocos, saida):
    """([(início, fim)], None) das letras de cada instrução (blocos de `letras`, as do texto do Word) em `saida`, as da
    saída do textutil, com None no lugar da que a saída não traz; (None, k) quando o bloco k não tem lugar nela."""
    achadas, cursor, fim_anterior = [], 0, 0
    for k, (inicio, fim) in enumerate(blocos):
        esperado = cursor + inicio - fim_anterior
        de, ate = max(cursor, esperado - _FOLGA_CAMPO), esperado + _FOLGA_CAMPO
        antes, instrucao = letras[max(0, inicio - _CONTEXTO_CAMPO):inicio], letras[inicio:fim]
        depois = letras[fim:fim + _CONTEXTO_CAMPO]
        lugar = None
        for a, d in ((antes, depois), ("", depois), (antes, ""), ("", "")):
            if a or d or len(instrucao) >= 8:
                p = saida.find(a + instrucao + d, max(0, de - len(a)), ate + len(instrucao) + len(d))
                if p >= 0:
                    lugar = p + len(a)
                    break
        if lugar is not None:
            achadas.append((lugar, lugar + len(instrucao)))
            cursor = lugar + len(instrucao)
        else:
            # a saída sem a instrução: o contexto de um lado encosta no do outro
            p = saida.find(antes + depois, max(0, de - len(antes)), ate + len(depois)) if antes or depois else -1
            if p < 0:
                return None, k
            achadas.append(None)
            cursor = p + len(antes)
        fim_anterior = fim
    return achadas, None


def _sem_letras(pedacos, donos, faixas, marcas=None):
    """Os pedaços sem o texto de cada faixa de letras e sem os espaços entre elas; as tags ficam. `marcas`, {primeira
    letra da faixa: tag}, entram no lugar dela."""
    marcas = {donos[letra]: tag for letra, tag in (marcas or {}).items()}
    tirar = set()
    for inicio, fim in faixas:
        tirar.update(k for k in range(donos[inicio], donos[fim - 1] + 1)
                     if not (len(pedacos[k]) > 1 and pedacos[k][0] == "<"))
    return "".join(marcas.get(k, "") + ("" if k in tirar else p) for k, p in enumerate(pedacos))


def sem_instrucoes_de_campo(html, txt, texto, marcas=None):
    """(html, txt, None): a saída do textutil (-convert html e -convert txt) sem as instruções de campo do documento
    principal do .doc do Word, que o texto lido do binário (texto_do_word) marca; (None, None, motivo) quando alguma
    instrução não tem lugar na saída.

    O textutil tira as marcas de campo e deixa a instrução, que o Word esconde, colada ao resultado: "Lei nº HYPERLINK
    "https://leismunicipais.com.br/..." 6.939" (Lei 11.134/2018 de Belo Horizonte), "Tabela SEQ Tabela \\* ARABIC 1"
    (Lei 11.070/2017). Pela forma, a instrução nem sempre se distingue do texto ("REF "D"" é uma referência salarial
    numa lei de Bofete), então vem do binário. As letras de cada uma, com as de antes e as de depois, são procuradas
    nas letras da saída, sem espaços e sem caixa (o textutil aplica a caixa alta da formatação), perto do lugar que a
    ordem do documento dá a ela; sem o contexto de um lado, ou dos dois, quando ele não bate (o símbolo do Word sai
    como o caractere dele). A instrução que a saída não traz, com o contexto de um lado encostado no do outro, fica de
    fora. Sai só o texto da instrução: as tags ficam, e o resultado também, que é o que o Word mostra (a imagem de
    EMBED e de INCLUDEPICTURE o textutil não traz; aqui só chega a do timbre, porque a do texto do ato retém o
    documento antes, em motivo_retencao_word). Os campos de cabeçalho e rodapé, que o textutil põe depois do texto,
    ficam como estão (sem_campo_pagina_word). `marcas`, {posição do campo em `texto`: tag}, diz o que fica no HTML no
    lugar da instrução (planilhas_do_doc)."""
    faixas = faixas_de_instrucao(texto)
    if not faixas:
        return html, txt, None
    letras, posicoes = "", []
    for i, c in enumerate(texto):
        if _conta_como_letra(c):
            letras += _letra_comparavel(c)
            posicoes.append(i)
    blocos = [(bisect.bisect_right(posicoes, inicio), bisect.bisect_left(posicoes, fim), inicio, fim)
              for inicio, fim in faixas]
    blocos = [b for b in blocos if b[1] > b[0]]
    saidas = []
    for saida, e_html in ((html, True), (txt, False)):
        pedacos = PEDACO_HTML.findall(saida) if e_html else list(saida)
        letras_saida, donos = _letras_da_saida(pedacos, e_html)
        achadas, k = _instrucoes_na_saida(letras, [b[:2] for b in blocos], letras_saida)
        if achadas is None:
            instrucao = re.sub(r"[\x00-\x1f]", " ", texto[blocos[k][2]:blocos[k][3]]).split()
            return None, None, (f"instrução de campo do Word ({instrucao[0] if instrucao else '?'}) sem lugar na saída "
                                "do textutil; conferir o documento")
        no_lugar = {faixa[0]: marcas[bloco[2]] for bloco, faixa in zip(blocos, achadas)
                    if e_html and faixa and marcas and bloco[2] in marcas}
        saidas.append(_sem_letras(pedacos, donos, [faixa for faixa in achadas if faixa], no_lugar))
    return saidas[0], saidas[1], None


# o que abre ou fecha um bloco no HTML do textutil: o número da lista entra depois dele, antes da formatação do texto
_TAG_DE_BLOCO = re.compile(r"</?(?:p|li|ol|ul|td|th|tr|table|tbody|div|h[1-6]|body|br)\b", re.I)


def _prefixo_comum(a, b):
    """Quantos caracteres iguais os dois textos têm no começo."""
    return next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


def _letras_comparaveis(texto):
    """As letras do texto do Word como _letra_comparavel as dá, sem o "|", que no HTML pode ser o separador de
    separar_celulas_word."""
    return "".join(_letra_comparavel(c) for c in texto if _conta_como_letra(c) and c != "|")


def _formatos_abertos(pedacos):
    """As tags de formatação que os `pedacos` abrem e não fecham, na ordem."""
    abertas = []
    for pedaco in pedacos:
        tag = re.match(r"<(/?)(\w+)", pedaco)
        if tag and not _TAG_DE_BLOCO.match(pedaco):
            if not tag.group(1):
                abertas.append((tag.group(2).lower(), pedaco))
            elif any(nome == tag.group(2).lower() for nome, _ in abertas):
                del abertas[max(k for k, (nome, _) in enumerate(abertas) if nome == tag.group(2).lower())]
    return abertas


def _faixa_da_tabela(pedacos, abertura, donos, p, fim):
    """(início, fim, antes, formatos, depois) dos pedaços do HTML que a tabela das letras de `p` a `fim` ocupa: do
    <table>, ou do <p> em que o textutil a colou, até o </table>, mesmo o que sobra sem abertura, ou até o </p>. Quando
    ele colou a tabela também no parágrafo de antes ou no de depois, a faixa acaba no texto dela; `antes` fecha o
    parágrafo de antes, e `depois` abre o seguinte. None quando a tabela do HTML tem texto de fora em outro parágrafo. `formatos`
    são as tags de formatação que o parágrafo de antes deixa abertas na tabela."""
    primeira, ultima = donos[p], donos[fim - 1]
    anterior, seguinte = donos[p - 1] if p else -1, donos[fim] if fim < len(donos) else len(pedacos)
    paragrafo = re.compile(r"<(?:p|li|h[1-6])\b", re.I)
    inicio, antes, formatos, depois = abertura[primeira], "", [], ""
    if inicio is None:
        inicio = next((k for k in range(primeira, -1, -1) if paragrafo.match(pedacos[k])), -1)
    if inicio <= anterior:
        bloco = re.compile(r"</?(?:p|li|h[1-6]|td|tr|table)\b", re.I)
        if inicio < 0 or any(bloco.match(pedaco) for pedaco in pedacos[anterior:primeira]):
            return None
        aberto = max(k for k in range(anterior) if paragrafo.match(pedacos[k]))
        if abertura[aberto] is not None:
            return None
        abertos = _formatos_abertos(pedacos[aberto:anterior + 1])
        antes, formatos = "".join(f"</{nome}>" for nome, _ in reversed(abertos)) + "</p>\n", [tag for _, tag in abertos]
        inicio = anterior + 1
    final, aberta = None, abertura[ultima] is not None
    for k in range(ultima + 1, seguinte):
        tag = re.match(r"<(/?)(table|td|tr|p|li|h[1-6])\b", pedacos[k], re.I)
        if not tag:
            continue
        fecha, nome = tag.group(1), tag.group(2).lower()
        if nome == "table" and fecha:
            return inicio, k + 1, antes, formatos, depois
        if nome in ("td", "tr"):
            aberta = True  # célula sem tabela aberta: falta o </table>
        elif fecha and final is None:
            final = k + 1
        elif nome == "table":
            break
    if aberta:
        return None
    if final is None and seguinte < len(pedacos):
        aberto = max((k for k in range(ultima) if paragrafo.match(pedacos[k])), default=None)
        if aberto is None:
            return None
        # sai o que há entre as letras além das tags: espaços e o separador de separar_celulas_word
        final = seguinte
        depois = pedacos[aberto] + "".join(tag for _, tag in _formatos_abertos(pedacos[aberto:seguinte]))
    return (inicio, final, antes, formatos, depois) if final else None


def _tabela_em_html(tabela, pedacos):
    """O HTML da Tabela de tabelas_word, com o texto e a formatação dos `pedacos` que o textutil deu dela. As letras de
    uns e da outra são as mesmas, na mesma ordem."""
    paragrafos = [p for linha in tabela.linhas for celula in linha for p in celula.paragrafos]
    corridas, formatos = [[] for _ in paragrafos], []
    faltam, atual = [len(_letras_comparaveis(p)) for p in paragrafos], 0
    for k, pedaco in enumerate(pedacos):
        if len(pedaco) > 1 and pedaco[0] == "<":
            nome = re.match(r"</?(\w*)", pedaco).group(1).lower()
            if nome == "br":
                if corridas[atual] and faltam[atual]:
                    corridas[atual].append((formatos, "<br>", False))
            elif _TAG_DE_BLOCO.match(pedaco):
                continue
            elif pedaco[1] != "/":
                formatos = [*formatos, (k, nome, pedaco)]
            elif any(f[1] == nome for f in formatos):
                ultimo = max(j for j, f in enumerate(formatos) if f[1] == nome)
                formatos = formatos[:ultimo] + formatos[ultimo + 1:]
        elif pedaco == "|":
            # a barra entre as letras de um parágrafo é dele; a das pontas é o separador de separar_celulas_word
            if faltam[atual] and corridas[atual]:
                corridas[atual].append((formatos, pedaco, True))
        else:
            if not any(_conta_como_letra(c) for c in _html.unescape(pedaco)):
                corridas[atual].append((formatos, pedaco, False))
                continue
            while not faltam[atual]:
                atual += 1
            corridas[atual].append((formatos, pedaco, True))
            faltam[atual] -= 1

    def com_formatos(corrida):
        """O texto do parágrafo, sem os espaços e as quebras das pontas."""
        cheias = [j for j, (_, _, letra) in enumerate(corrida) if letra]
        saida, abertos = "", []
        for formato, pedaco, _ in corrida[cheias[0]:cheias[-1] + 1] if cheias else ():
            iguais = _prefixo_comum(abertos, formato)
            saida += "".join(f"</{f[1]}>" for f in reversed(abertos[iguais:]))
            saida += "".join(f[2] for f in formato[iguais:]) + pedaco
            abertos = formato
        return saida + "".join(f"</{f[1]}>" for f in reversed(abertos)) or "<br>"

    textos, linhas = iter(map(com_formatos, corridas)), []
    for linha in tabela.linhas:
        linhas.append("<tr>\n")
        for celula in linha:
            mescla = "".join(f' {nome}="{n}"' for nome, n in (("colspan", celula.colunas), ("rowspan", celula.linhas))
                             if n > 1)
            linhas.append(f"<td{mescla}>\n")
            linhas += [f"  <p>{next(textos)}</p>\n" for _ in celula.paragrafos]
            linhas.append("</td>\n")
        linhas.append("</tr>\n")
    return "<table>\n<tbody>\n" + "".join(linhas) + "</tbody>\n</table>\n"


def _ocorrencia_mais_perto(letras, alvo, minimo, esperado):
    """O começo da ocorrência de `alvo`, a partir de `minimo`, mais perto de `esperado` e a até _FOLGA_CAMPO dele; -1 se
    não há."""
    limite = esperado + _FOLGA_CAMPO + len(alvo)
    melhor = p = letras.find(alvo, max(minimo, esperado - _FOLGA_CAMPO), limite)
    while p >= 0:
        if abs(p - esperado) < abs(melhor - esperado):
            melhor = p
        p = letras.find(alvo, p + 1, limite) if p < esperado else -1
    return melhor


def refazer_tabelas(html, blocos):
    """O HTML do textutil com as tabelas que ele desfez remontadas como estão no Word. `blocos` são os parágrafos e as
    tabelas do documento, de tabelas_word.blocos_do_doc.

    A tabela está desfeita quando alguma letra dela está fora de <table> ou quando duas células ou duas linhas dela
    estão na mesma célula, na mesma linha ou no mesmo parágrafo do HTML. As letras dizem onde ela está: as dela são
    procuradas nas do HTML perto do lugar que a ordem do documento lhe dá. O parágrafo vizinho que o textutil colou nela
    volta a ser parágrafo. Fica como está, com o separador de separar_celulas_word, a tabela que não se acha, a que tem
    outra dentro, a que tem uma barra na ponta da célula e a que o HTML põe numa mesma <table> com texto de fora."""
    if not any(isinstance(bloco, tabelas_word.Tabela) for bloco in blocos):
        return html
    pedacos = PEDACO_HTML.findall(html)
    letras, donos = _letras_da_saida(pedacos, True)
    com_dono = [(c, k) for c, k in zip(letras, donos) if c != "|"]
    letras, donos = "".join(c for c, _ in com_dono), [k for _, k in com_dono]
    # de cada pedaço, o <table> aberto mais de fora, se há; e quantas células e linhas tinham acabado antes dele
    abertura, acabadas, abertas, n = [], [], [], [0, 0]
    for k, pedaco in enumerate(pedacos):
        tag = re.match(r"<(/?)(table|td|th|tr)\b", pedaco, re.I)
        if tag and tag.group(2).lower() == "table":
            abertas = abertas[:-1] if tag.group(1) else [*abertas, k]
        elif tag and tag.group(1):
            n[tag.group(2).lower() == "tr"] += 1
        abertura.append(abertas[0] if abertas else None)
        acabadas.append(tuple(n))
    trocas, desvio, cursor, inicio = [], 0, 0, 0
    for bloco in blocos:
        if isinstance(bloco, str):
            inicio += len(_letras_comparaveis(bloco))
            continue
        celulas = [_letras_comparaveis("".join(celula.paragrafos)) for linha in bloco.linhas for celula in linha]
        da_tabela = "".join(celulas)
        comeco, inicio = inicio, inicio + len(da_tabela)
        p = _ocorrencia_mais_perto(letras, da_tabela, cursor, comeco + desvio)
        if not da_tabela or p < 0:
            continue
        fim, desvio = p + len(da_tabela), p - comeco
        cursor = fim
        limites, i = [], p  # onde acaba cada célula e cada linha com texto
        for linha in bloco.linhas:
            for celula in linha:
                i += len(_letras_comparaveis("".join(celula.paragrafos)))
                limites.append((i, 0))
            limites.append((i, 1))
        inteira = all(abertura[k] is not None for k in donos[p:fim]) and all(
            acabadas[donos[i - 1]][qual] < acabadas[donos[i]][qual] for i, qual in limites if p < i < fim)
        # na ponta do parágrafo, a barra do texto não se distingue da do separador
        barra = any(p.strip("\0 ")[:1] == "|" or p.strip("\0 ")[-1:] == "|"
                    for linha in bloco.linhas for celula in linha for p in celula.paragrafos)
        if inteira or bloco.aninhada or barra:
            continue
        faixa = _faixa_da_tabela(pedacos, abertura, donos, p, fim)
        if not faixa:
            continue
        de, ate, antes, formatos, depois = faixa
        if trocas and de < trocas[-1][1] < ate and antes and trocas[-1][3]:
            # duas tabelas no mesmo parágrafo: o que há entre elas não é parágrafo nenhum
            de, antes, trocas[-1][3] = trocas[-1][1], "", ""
        if not trocas or de >= trocas[-1][1]:
            trocas.append([de, ate, antes + _tabela_em_html(bloco, formatos + pedacos[de:ate]), depois])
    for de, ate, novo, depois in reversed(trocas):
        pedacos[de:ate] = [novo + depois]
    return "".join(pedacos)


# a planilha do Excel embutida no .doc, pelo campo dela, e no RTF, pelo objeto; e a marca dela no HTML e no RTF
_CAMPO_DE_PLANILHA = re.compile("\x13\\s*EMBED\\s+Excel\\.Sheet\\.\\d+[^\x13\x14\x15]*(\x14)\\s*\x01\\s*\x15")
_SPRM_LUGAR_DO_OBJETO = 0x6A03
_MARCA_DE_PLANILHA, _MARCA_DE_PLANILHA_RTF = "<!--planilha {}-->", "PLANILHAEMBUTIDA{}FIM"


def planilhas_do_doc(bruto, texto):
    """{posição do campo em `texto`, o de texto_do_word: HTML da tabela} das planilhas do Excel embutidas em linha no
    .doc. Fica fora a que planilha_word não lê, que retém o documento (motivo_retencao_word).

    O separador do campo traz, no lugar da figura, o número da pasta do objeto no ObjectPool."""
    campos = list(_CAMPO_DE_PLANILHA.finditer(texto))
    if not campos:
        return {}
    doc, _ = _abrir_doc_word(bruto)
    planilhas = {}
    try:
        fluxos, trechos = planilha_word.fluxos_ole(bruto), numeracao_word.trechos_de_letra(doc)
    except (planilha_word.PlanilhaIlegivel, struct.error, IndexError):
        return {}
    for campo in campos:
        # a posição do Word conta unidades de UTF-16
        cp = len(texto[:campo.start(1)].encode("utf-16-le")) // 2
        primeiro, _, fc, largura = next(peca for peca in doc.pecas if peca[0] <= cp < peca[1])
        fc += (cp - primeiro) * largura
        propriedades = next((dict(numeracao_word.propriedades(g)) for de, ate, g in trechos if de <= fc < ate), {})
        pasta = "_" + str(int.from_bytes(propriedades.get(_SPRM_LUGAR_DO_OBJETO, b""), "little"))
        try:
            planilhas[campo.start()] = planilha_word.tabela_do_objeto(
                {nome[-1]: dados for nome, dados in fluxos.items() if nome[:-1] == ("ObjectPool", pasta)})
        except planilha_word.PlanilhaIlegivel:
            pass
    return planilhas


def sem_planilhas_rtf(bruto):
    """(RTF, [HTML da tabela]): o RTF com _MARCA_DE_PLANILHA_RTF no lugar de cada planilha do Excel embutida que
    planilha_word lê. As outras ficam, e retêm o documento (motivo_retencao_rtf)."""
    partes, tabelas, fim_anterior = [], [], 0
    for objeto in re.finditer(rb"\{\\object\b", bruto):
        if objeto.start() < fim_anterior:
            continue
        fundo, fim = 0, None
        for m in re.finditer(rb"\\[\\{}]|[{}]", bruto[objeto.start():]):
            fundo += {b"{": 1, b"}": -1}.get(m.group(), 0)
            if not fundo:
                fim = objeto.start() + m.end()
                break
        grupo = bruto[objeto.start():fim]
        dados = re.search(rb"\\objdata\s*((?:[0-9a-fA-F]{2}|\s)+)", grupo)
        if fim is None or not dados or not re.search(rb"\\objclass Excel\.Sheet\.\d", grupo):
            continue
        dados = bytes.fromhex(dados.group(1).decode("ascii"))
        try:
            # antes do arquivo composto, o cabeçalho do OLE 1 com o nome da classe
            fluxos = planilha_word.fluxos_ole(dados[max(0, dados.find(planilha_word.MARCA_OLE)):])
            tabela = planilha_word.tabela_do_objeto({nome[0]: conteudo for nome, conteudo in fluxos.items()})
        except planilha_word.PlanilhaIlegivel:
            continue
        partes += [bruto[fim_anterior:objeto.start()], _MARCA_DE_PLANILHA_RTF.format(len(tabelas)).encode("ascii")]
        tabelas.append(tabela)
        fim_anterior = fim
    return b"".join(partes) + bruto[fim_anterior:], tabelas


def por_planilhas(html, tabelas):
    """(html, None): o HTML com as `tabelas` no lugar das marcas de planilha; (None, motivo) quando alguma marca se
    perdeu. O parágrafo que só tem a marca dá lugar à tabela, e o que tem texto fica antes dela."""
    marca = re.compile(_MARCA_DE_PLANILHA.format(r"(\d+)"))
    if [int(n) for n in marca.findall(html)] != list(range(len(tabelas))):
        return None, "planilha embutida do Word sem lugar na saída do textutil; conferir o documento"

    def trocar(m):
        numeros = marca.findall(m.group())
        if not numeros:
            return m.group()
        resto = marca.sub("", m.group())
        vazio = not _html.unescape(re.sub(r"<[^>]*>", "", resto)).strip()
        return ("" if vazio else resto + "\n") + "\n".join(tabelas[int(n)] for n in numeros)

    return re.sub(r"<(p|li|h[1-6])\b[^>]*>.*?</\1>", trocar, html, flags=re.S | re.I), None


def com_numeracao(html, paragrafos):
    """(html, None): o HTML do textutil com o número da lista na frente de cada parágrafo que o tem; (None, motivo)
    quando algum não tem lugar. `paragrafos` são os Paragrafo de numeracao_word, na ordem do documento.

    As letras dos parágrafos e as do HTML, sem espaços e sem caixa, são as mesmas, a menos de um símbolo aqui e ali. O
    parágrafo numerado é o bloco do HTML que começa pelas letras dele e mais letras vizinhas tem em comum com o
    documento, perto do lugar que a ordem lhe dá. O número entra antes da formatação do texto, e depois do " | " de
    separar_celulas_word, que não conta como letra e abre bloco.

    O parágrafo numerado sem texto, como os da coluna "ITEM" das tabelas da Lei 1.715/2006 do Acre, é o <p> vazio de
    mesma ordem entre as letras vizinhas. A linha irregular de tabela, que o textutil cola num parágrafo só, não traz o
    <p> da célula vazia: o número dela vai para a frente do texto seguinte, com o separador ("1. | Não manter o DML no
    local licenciado | Art. 9º", no Decreto 11.601/2004 de Belo Horizonte). Fora de tabela, quando os <p> vazios não são tantos quantos os parágrafos
    do documento, o número ganha um <p> próprio, antes do texto seguinte: é o título "3." sem texto, acima do "3.1. Plano
    de custeio 2017", na Lei 11.130/2018 de Belo Horizonte."""
    if not any(p.numero for p in paragrafos):
        return html, None
    pedacos = PEDACO_HTML.findall(html)
    corpo = next((k for k, pedaco in enumerate(pedacos) if pedaco[:5].lower() == "<body"), 0)
    # as letras do HTML; {posição da primeira letra do bloco: o pedaço em que o texto dele começa}; e {posição: o começo
    # de cada <p> sem texto que vem antes da letra dela}
    saida, blocos, vazios, bloco, aberto = "", {}, collections.defaultdict(list), corpo, None
    for k, pedaco in enumerate(pedacos[corpo:], corpo):
        letras = "".join(_letra_comparavel(c) for c in _html.unescape(pedaco) if _conta_como_letra(c))
        if len(pedaco) > 1 and pedaco[0] == "<":
            if _TAG_DE_BLOCO.match(pedaco):
                bloco = k + 1
            if re.match(r"</(?:p|li)\b", pedaco, re.I) and aberto is not None:
                vazios[len(saida)].append(aberto)
            if re.match(r"</?(?:p|li)\b", pedaco, re.I):
                aberto = None if pedaco[1] == "/" else k + 1
        elif pedaco == "|":
            bloco = k + 1 + (k + 1 < len(pedacos) and pedacos[k + 1].isspace())
        elif letras:
            if bloco is not None:
                blocos[len(saida)] = bloco
            saida, bloco, aberto = saida + letras, None, None
    comecos = [*blocos, len(saida)]
    partes = ["".join(_letra_comparavel(c) for c in p.texto if _conta_como_letra(c) and c != "|") for p in paragrafos]
    documento, inicios = "".join(partes), [0, *itertools.accumulate(map(len, partes))]

    def lugar(inicio, esperado, minimo):
        """O começo de bloco do HTML que é o do texto do documento na letra `inicio`, ou None."""
        antes, depois = documento[max(0, inicio - _CONTEXTO_CAMPO):inicio], documento[inicio:inicio + _CONTEXTO_CAMPO]
        do_paragrafo = len(partes[bisect.bisect_right(inicios, inicio) - 1]) if depois else 0

        def em_comum(p):
            return (_prefixo_comum(antes[::-1], saida[max(0, p - len(antes)):p][::-1]),
                    _prefixo_comum(depois, saida[p:p + len(depois)]))

        perto = comecos[bisect.bisect_left(comecos, max(minimo, esperado - _FOLGA_CAMPO)):
                        bisect.bisect_right(comecos, esperado + _FOLGA_CAMPO)]
        if not perto:
            return None
        p = max(perto, key=lambda p: (sum(em_comum(p)), -abs(p - esperado)))
        de_antes, de_depois = em_comum(p)
        # as primeiras letras do parágrafo têm de ser as dele, e as vizinhas, bastantes para não ser outro
        bastam = de_depois >= min(4, do_paragrafo) and de_antes + de_depois >= min(8, len(antes) + len(depois))
        return p if bastam else None

    antes_de, sozinhos, desvio, minimo = collections.defaultdict(str), collections.defaultdict(str), 0, 0
    for k, paragrafo in enumerate(paragrafos):
        if not paragrafo.numero:
            continue
        p, onde, separador = lugar(inicios[k], inicios[k] + desvio, minimo), None, " "
        if p is not None and partes[k]:
            onde = blocos.get(p)
        elif p is not None:
            # os parágrafos sem texto que o documento e o HTML têm antes dessa letra, um a um
            juntos = range(bisect.bisect_left(inicios, inicios[k]), bisect.bisect_right(inicios, inicios[k]))
            irmaos = [j for j in juntos if j < len(partes) and not partes[j]]
            do_fim = len(irmaos) - irmaos.index(k)
            so_celulas = all(outro.celula for outro in paragrafos[k:irmaos[-1] + 2])
            if len(irmaos) == len(vazios[p]):
                onde, separador = vazios[p][irmaos.index(k)], ""
            elif so_celulas and do_fim <= len(vazios[p]) and p in blocos and pedacos[blocos[p] - 2] != "|":
                # a quebra de página entre duas tabelas o HTML não traz, e as células vazias depois dela, sim
                onde, separador = vazios[p][-do_fim], ""
            elif paragrafo.celula:
                onde, separador = blocos.get(p), " | "
            elif (p in blocos and re.match(r"<p\b", pedacos[blocos[p] - 1], re.I)
                  and not any(outro.celula for outro in paragrafos[k:irmaos[-1] + 2])):
                sozinhos[blocos[p] - 1] += f"<p>{_html.escape(paragrafo.numero, quote=False)}</p>\n"
                continue
        if onde is None:
            return None, (f"número automático do Word ({paragrafo.numero}) sem lugar na saída do textutil; conferir o "
                          "documento")
        antes_de[onde] += paragrafo.numero + separador
        desvio, minimo = p - inicios[k], p + bool(partes[k])
    return "".join(sozinhos.get(k, "") + _html.escape(antes_de.get(k, ""), quote=False) + pedaco
                   for k, pedaco in enumerate(pedacos)), None


# No texto do Word, a imagem ou o objeto em linha (a figura colada, a planilha e a equação embutidas) e o objeto
# desenhado, ancorado ao parágrafo (a figura solta, a caixa de texto, o grupo de formas, o traço). Dentro da instrução
# de campo, o primeiro é o dado do hyperlink ou do campo de formulário, e não conta.
IMAGEM_EM_LINHA_WORD, DESENHO_WORD = "\x01", "\x08"
# Os campos de objeto: o embutido (EMBED Excel.Sheet.8, EMBED Equation.3), a imagem vinculada, o desenho e a ligação
# com outro arquivo; e os que só existem na instrução, que sai com as demais: a fórmula (EQ) e o símbolo (SYMBOL)
CAMPO_DE_OBJETO_WORD = re.compile(r"\s*(EMBED|INCLUDEPICTURE|SHAPE|LINK|DDE|DDEAUTO|IMPORT|EQ|SYMBOL)\b\s*([\w.]*)", re.I)
# O título do ato no .doc: a epígrafe ou o nome do diploma ("LEI ORGÂNICA DO MUNICÍPIO"). Antes dele vem o timbre, com
# o brasão e o nome do órgão
TITULO_DE_ATO = re.compile(
    r"(?:LEI|DECRETO|RESOLU[ÇC][ÃA]O|PORTARIA|EMENDA|ATO|DELIBERA[ÇC][ÃA]O|INSTRU[ÇC][ÃA]O|CONSTITUI[ÇC][ÃA]O|"
    r"REGIMENTO|C[ÓO]DIGO|ESTATUTO|MEDIDA PROVIS[ÓO]RIA)\b", re.I)
_BRANCOS_E_MARCAS_WORD = "".join(map(chr, range(0x21))) + "\xa0"
# o timbre cabe nestas letras: o nome do ente e o do órgão e, nas leis promulgadas pela Assembleia, a fórmula de
# promulgação que vem antes da epígrafe
_LETRAS_DO_TIMBRE = 300
# O fecho do ato: o local e a data ("PALÁCIO REPÚBLICA DOS PALMARES, em Maceió, 12 de dezembro de 2017") e, depois, o
# nome de quem assina e o cargo. A imagem entre os dois é a assinatura escaneada
_DATA_DO_FECHO = re.compile(r"\b\d{1,2}\s*[º°o]?\s*de\s+(?:janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|"
                            r"setembro|outubro|novembro|dezembro)\s+de\s+\d{4}", re.I)
_CARGO_DE_QUEM_ASSINA = re.compile(r"(?:Governador|Governadora|Prefeit[oa]|Presidente|Vice-|Secret[áa]ri[oa]|"
                                   r"Deputad[oa]|Vereador[a]?)\b", re.I)
_FIM_DE_PARAGRAFO_WORD = "[\r\x07\x0b\x0c]"
# No OfficeArt (MS-ODRAW) do fluxo de tabela: o registro de cada forma, o da identidade dela e os das propriedades;
# e as propriedades que dizem o que a forma traz: o texto (lTxid), a imagem (pib) e a imagem de preenchimento
_ODRAW_DESENHOS, _ODRAW_DESENHO, _ODRAW_FORMA, _ODRAW_IDENTIDADE = 0xF000, 0xF002, 0xF004, 0xF00A
_ODRAW_PROPRIEDADES = (0xF00B, 0xF121, 0xF122)
_ODRAW_TEXTO, _ODRAW_IMAGEM, _ODRAW_PREENCHIMENTO = 0x0080, 0x0104, 0x0186
# no FIB, os pares (posição, tamanho) das âncoras dos objetos desenhados do texto principal (PlcSpaMom) e do OfficeArt
_PAR_ANCORAS_WORD, _PAR_OFFICEART_WORD = 40, 50


def _no_fecho(visivel, i):
    """A imagem na posição i do texto do Word fica entre o local e a data do fecho e o nome de quem assina: o
    parágrafo com letra antes dela traz a data, e o seguinte é um nome, sem algarismo, com o cargo nele ou logo
    depois."""
    def com_letra(trecho):
        return [p for p in (re.sub(f"[{_BRANCOS_E_MARCAS_WORD}]+", " ", parte).strip()
                            for parte in re.split(_FIM_DE_PARAGRAFO_WORD, trecho)) if p]
    antes, depois = com_letra(visivel[max(0, i - 2000):i]), com_letra(visivel[i + 1:i + 2000])
    if not antes or not depois or not _DATA_DO_FECHO.search(antes[-1]):
        return False
    nome = depois[0]
    if len(nome) > 80 or re.search(r"\d", nome) or re.match(r"(?:Art|ANEXO|TABELA|QUADRO)\b", nome, re.I):
        return False
    return bool(_CARGO_DE_QUEM_ASSINA.search(nome) or len(depois) > 1 and _CARGO_DE_QUEM_ASSINA.match(depois[1]))


def _registros_officeart(dados, inicio, fim):
    """(versão, instância, tipo, início e fim do conteúdo) de cada registro do OfficeArt no intervalo."""
    while inicio + 8 <= fim:
        cabeca, tipo, tamanho = struct.unpack_from("<HHI", dados, inicio)
        yield cabeca & 0xF, cabeca >> 4, tipo, inicio + 8, min(fim, inicio + 8 + tamanho)
        inicio += 8 + tamanho


def _formas_officeart(dados, inicio, fim, formas):
    """Põe em `formas` {id da forma: tipo} das formas do intervalo, com as de dentro dos grupos. O tipo é "grupo" (o
    desenho de várias formas), "figura" (a forma com imagem, ou preenchida com uma), "texto" (a caixa de texto e a
    forma com texto) ou "traço" (a linha, o retângulo e as demais formas sem imagem nem texto)."""
    for versao, _, tipo, a, z in _registros_officeart(dados, inicio, fim):
        if tipo == _ODRAW_FORMA:
            spid, grupo, propriedades = None, False, {}
            for _, instancia, t, a2, z2 in _registros_officeart(dados, a, z):
                if t == _ODRAW_IDENTIDADE and z2 - a2 >= 8:
                    spid, opcoes = struct.unpack_from("<II", dados, a2)
                    grupo = bool(opcoes & 1)
                elif t in _ODRAW_PROPRIEDADES:
                    for k in range(min(instancia, (z2 - a2) // 6)):
                        opid, valor = struct.unpack_from("<HI", dados, a2 + 6 * k)
                        propriedades[opid & 0x3FFF] = valor
            if spid is not None:
                formas[spid] = ("grupo" if grupo
                                else "figura" if propriedades.get(_ODRAW_IMAGEM) or propriedades.get(_ODRAW_PREENCHIMENTO)
                                else "texto" if propriedades.get(_ODRAW_TEXTO) else "traço")
        elif versao == 0xF:  # o registro que contém outros
            _formas_officeart(dados, a, z, formas)


def _desenhos_do_word(fluxos):
    """{posição no texto principal, em caracteres do Word: tipo} dos objetos desenhados do .doc: as âncoras do
    PlcSpaMom, cada uma com o tipo que _formas_officeart dá à forma dela, ou None quando o OfficeArt não a traz. Vazio
    quando o documento não tem objeto desenhado ou a estrutura não fecha."""
    try:
        wd = fluxos["WordDocument"]
        tabela = fluxos["1Table" if struct.unpack_from("<H", wd, 0x0A)[0] & 0x0200 else "0Table"]
        rg = 0x40 + struct.unpack_from("<H", wd, 0x3E)[0] * 4
        pares = struct.unpack_from("<H", wd, rg)[0]
        if pares <= _PAR_ANCORAS_WORD:
            return {}
        fc, lcb = struct.unpack_from("<II", wd, rg + 2 + 8 * _PAR_ANCORAS_WORD)
        n = (lcb - 4) // 30 if lcb >= 34 else 0  # n + 1 posições e n âncoras de 26 bytes, que começam pelo id da forma
        cps = struct.unpack_from(f"<{n + 1}I", tabela, fc) if n else ()
        ids = [struct.unpack_from("<I", tabela, fc + 4 * (n + 1) + 26 * k)[0] for k in range(n)]
        formas = {}
        if n and pares > _PAR_OFFICEART_WORD:
            fc, lcb = struct.unpack_from("<II", wd, rg + 2 + 8 * _PAR_OFFICEART_WORD)
            dados = tabela[fc:fc + lcb]
            # o que vale para o documento inteiro e, cada um depois de um byte que diz se é do texto principal ou dos
            # cabeçalhos, os desenhos
            primeiro = next(_registros_officeart(dados, 0, len(dados)), None)
            i = primeiro[4] if primeiro and primeiro[2] == _ODRAW_DESENHOS else len(dados)
            while i + 9 <= len(dados):
                _, _, tipo, a, z = next(_registros_officeart(dados, i + 1, len(dados)))
                if tipo != _ODRAW_DESENHO:
                    break
                _formas_officeart(dados, a, z, formas)
                i = z
        return {cp: formas.get(spid) for cp, spid in zip(cps, ids)}
    except (struct.error, KeyError, IndexError, RecursionError):
        return {}


def _fora_do_timbre(visivel):
    """A função que diz se a posição i do texto do Word (com as marcas de imagem no lugar) fica depois do timbre: do
    título do ato (TITULO_DE_ATO) em diante, fora das primeiras _LETRAS_DO_TIMBRE letras e fora do timbre que volta
    no meio do documento. No documento sem título, toda posição conta."""
    def comparavel(trecho):
        return re.sub(f"[{_BRANCOS_E_MARCAS_WORD}]+", " ", trecho).strip().casefold()

    titulo, timbre, posicao = None, "", 0
    for trecho in re.split("([\r\x07\x0b\x0c])", visivel):
        primeira_letra = len(trecho) - len(trecho.lstrip(_BRANCOS_E_MARCAS_WORD))
        if TITULO_DE_ATO.match(trecho, primeira_letra):
            titulo = posicao + primeira_letra
            break
        timbre = timbre or comparavel(trecho)
        posicao += len(trecho)
    fim_do_timbre = titulo
    for k, letra in enumerate(re.finditer(r"[^\W_]", visivel[:titulo or 0])):
        if k == _LETRAS_DO_TIMBRE:
            fim_do_timbre = letra.start()
            break

    def conta(i):
        if titulo is None:
            return True
        return i >= fim_do_timbre and not (
            len(timbre) >= 10 and comparavel(visivel[i:i + 600 + len(timbre)]).startswith(timbre))

    return conta


def _motivo_imagem_word(bruto, fluxos, marcadas=False):
    """O motivo para reter o .doc do Word 97 em diante cujo texto principal mostra, do título do ato em diante, o
    que o textutil não traz, ou None.

    O textutil não traz a imagem nem o objeto embutido: a tabela de despesa da Lei 1.470/2002 do Acre é uma planilha
    do Excel, as tabelas da Lei 11.130/2018 de Belo Horizonte são imagens e as fórmulas dela são objetos do editor
    de equações. O texto sai sem eles e sem marca do lugar; só a planilha que planilhas_do_doc lê volta ao texto, e
    passa. Contam a imagem ou o objeto em linha (IMAGEM_EM_LINHA_WORD), o campo de objeto (CAMPO_DE_OBJETO_WORD) e o objeto desenhado (DESENHO_WORD) que é figura
    ou grupo de formas, ou que o OfficeArt não descreve. O traço (a linha, o retângulo) é enfeite, e passa. A caixa de
    texto retém por outro motivo: o textutil traz o texto dela, mas no fim do documento, fora do lugar.

    O que vem antes do título do ato (TITULO_DE_ATO), nas primeiras _LETRAS_DO_TIMBRE letras do documento, é timbre:
    o brasão e o logotipo passam. Passa também o brasão que volta no meio do documento, à frente da primeira linha do
    timbre: as leis de Alagoas repetem "ESTADO DE ALAGOAS / GABINETE DO GOVERNADOR", com o brasão, na folha do anexo.
    No documento sem título (o arquivo só com o anexo), tudo conta. O documento cujo texto não se lê do binário passa,
    como antes.

    Passa também a assinatura escaneada: a imagem em linha ou a figura ancorada entre o local e a data do fecho e o
    nome de quem assina (_no_fecho), como nas leis de Alagoas de 2017 a 2021, assinadas pelo governador na folha. O
    grupo de formas, o objeto embutido e a imagem depois do cargo contam.

    Com `marcadas`, o documento é o de com_imagens_marcadas: a marca já diz o lugar do objeto, e o campo dele não conta."""
    achadas = _imagens_do_word(bruto, fluxos)
    if achadas is None:
        return None
    em_linha, campos, desenhos = achadas
    tipos = collections.Counter(desenhos.values())
    achados = [f"{quantos} {nome}" for quantos, nome in (
        (len(em_linha), "em linha"), (tipos["figura"], "em figura ancorada"), (tipos["grupo"], "em grupo de formas"),
        (tipos[None], "em desenho que o arquivo não descreve")) if quantos]
    if achados or campos and not marcadas:
        return ("imagem ou objeto do Word que o textutil não traz ("
                + "; ".join(parte for parte in (", ".join(achados), ", ".join(sorted(campos))) if parte)
                + "); conferir o documento")
    if tipos["texto"]:
        caixas, _ = texto_do_word(bruto, _PARTE_CAIXAS_DE_TEXTO)
        if caixas is None or re.search(r"[^\W_]", caixas):
            return "caixa de texto do Word, que o textutil põe no fim do texto; conferir o documento"
    return None


def _resultado_em_texto(texto, separador):
    """O resultado do campo, a partir do \\x14 na posição `separador` até o \\x15 dele, tem letra ou algarismo?"""
    if texto[separador:separador + 1] != SEPARADOR_CAMPO_WORD:
        return False
    fundo = 1
    for m in re.finditer("[\x13\x15]", texto[separador:]):
        fundo += 1 if m.group() == INICIO_CAMPO_WORD else -1
        if not fundo:
            resultado = texto[separador + 1:separador + m.start()]
            return bool(re.search(r"[^\W_]", re.sub("\x13[^\x13\x14\x15]*\x14?", "", resultado)))
    return False


def _imagens_do_word(bruto, fluxos):
    """([posições das imagens e dos objetos em linha], {campos de objeto}, {posição do desenho: tipo}) do que conta em
    _motivo_imagem_word, com as posições no texto de texto_do_word; None quando o texto não se lê do binário."""
    texto, _ = texto_do_word(bruto)
    if texto is None:
        return None
    # o texto sem as instruções de campo, com as posições no lugar
    visivel, fim_anterior = [], 0
    for inicio, fim in faixas_de_instrucao(texto):
        visivel += [texto[fim_anterior:inicio + 1], "\0" * (fim - inicio - 1)]
        fim_anterior = fim
    visivel = "".join(visivel) + texto[fim_anterior:]

    conta = _fora_do_timbre(visivel)
    for inicio in planilhas_do_doc(bruto, texto):  # a que se lê vira tabela: o campo dela sai da conta
        fim = texto.index(FIM_CAMPO_WORD, inicio) + 1
        texto, visivel = (t[:inicio] + "\0" * (fim - inicio) + t[fim:] for t in (texto, visivel))

    em_linha = [m.start() for m in re.finditer(IMAGEM_EM_LINHA_WORD, visivel)
                if conta(m.start()) and not _no_fecho(visivel, m.start())]
    campos = set()
    for m in re.finditer("\x13([^\x13\x14\x15]*)", texto):
        campo = CAMPO_DE_OBJETO_WORD.match(re.sub(r"[\x00-\x1f]", " ", m.group(1)))
        if campo and campo.group(1).upper() in ("LINK", "DDE", "DDEAUTO") and _resultado_em_texto(texto, m.end()):
            continue  # a célula ou o trecho vinculado a outro arquivo, que o Word guarda em texto e o textutil traz
        if campo and conta(m.start()):
            campos.add(" ".join(parte for parte in (campo.group(1).upper(), campo.group(2)) if parte))
    desenhos = _desenhos_do_word(fluxos)
    # a posição do Word conta unidades de UTF-16: o caractere fora do plano básico ocupa duas
    fora_do_plano = [m.start() for m in re.finditer("[\U00010000-\U0010ffff]", texto)]
    tipos = {m.start(): desenhos.get(m.start() + bisect.bisect_left(fora_do_plano, m.start()))
             for m in re.finditer(DESENHO_WORD, visivel) if conta(m.start())}
    return em_linha, campos, {i: tipo for i, tipo in tipos.items() if not (tipo == "figura" and _no_fecho(visivel, i))}


IMAGEM_NAO_TRANSCRITA = "[imagem não transcrita]"


# no FIB, os pares das páginas de formatação das letras e dos parágrafos, e o das seções
_PARES_DAS_PAGINAS_WORD, _PAR_SECOES_WORD = (12, 13), 6


def sem_fluxos_de_imagem(bruto):
    """O .doc que o textutil lê: o próprio `bruto` ou, quando ele é grande demais, uma cópia só com o texto e a
    formatação; None quando nem a cópia cabe, ou a estrutura não fecha.

    O arquivo OLE com mais de 109 setores de FAT, uns 7 MB, guarda os números dos outros na DIFAT, que o textutil não
    lê: em vez de falhar, ele dá o arquivo inteiro como texto, "–œ‡°±·" em diante (Leis 620/1957 e 9.680/2008 de Belo
    Horizonte). O que pesa são as imagens, que o textutil não traz mesmo: ficam no fluxo Data, nos objetos embutidos e,
    as ancoradas, no fim do WordDocument, depois do texto e das páginas de formatação."""
    if bruto[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" or not any(bruto[0x48:0x4C]):
        return bruto
    fluxos, (doc, _) = _fluxos_do_word(bruto), _abrir_doc_word(bruto)
    if doc is None:
        return None
    fim = max(fc + (ate - de) * largura for de, ate, fc, largura in doc.pecas)
    try:
        for par in _PARES_DAS_PAGINAS_WORD:  # PlcfBte: n + 1 posições e n números de página de 512 bytes
            fc, lcb = doc.estruturas[par]
            n = max(0, (lcb - 4) // 8)
            paginas = struct.unpack_from(f"<{n}I", doc.tabela, fc + 4 * (n + 1))
            fim = max([fim, *(512 * ((pagina & 0x3FFFFF) + 1) for pagina in paginas)])
        fc, lcb = doc.estruturas[_PAR_SECOES_WORD]  # PlcfSed: n + 1 posições e n registros de 12 bytes
        n = max(0, (lcb - 4) // 16)
        for k in range(n):
            sepx = struct.unpack_from("<I", doc.tabela, fc + 4 * (n + 1) + 12 * k + 2)[0]
            if sepx != 0xFFFFFFFF:
                fim = max(fim, sepx + 2 + struct.unpack_from("<H", doc.wd, sepx)[0])
    except (struct.error, IndexError):
        return None
    fluxos["WordDocument"] = doc.wd[:fim]
    fluxos.pop("Data", None)
    # o diretório no setor 0, cada fluxo em seguida e a FAT no fim. O fluxo menor que 4096 bytes iria para o mini
    # fluxo; completado com zeros, dispensa-o
    fat, setores, entradas = [_OLE_FIM_DE_CADEIA], [], []
    for nome, dados in sorted(fluxos.items()):
        dados = dados.ljust(4096, b"\0")
        quantos = -(-len(dados) // 512)
        entradas.append((nome, 2, len(fat), len(dados)))
        fat += [*range(len(fat) + 1, len(fat) + quantos), _OLE_FIM_DE_CADEIA]
        setores.append(dados.ljust(512 * quantos, b"\0"))
    n_fat = next(n for n in range(1, len(fat)) if 128 * n >= len(fat) + n)
    if n_fat > 109:
        return None
    da_fat = range(len(fat), len(fat) + n_fat)
    fat += [_OLE_SETOR_DA_FAT] * n_fat
    fat += [_OLE_SEM_SETOR] * (128 * n_fat - len(fat))
    diretorio = b""
    for k, (nome, tipo, inicio, tamanho) in enumerate([("Root Entry", 5, _OLE_FIM_DE_CADEIA, 0), *entradas]):
        letras = (nome + "\0").encode("utf-16-le")
        # os irmãos em fila, cada um à direita do anterior, e o primeiro como filho da raiz
        direita, filho = k + 1 if 0 < k < len(entradas) else _OLE_SEM_SETOR, _OLE_SEM_SETOR if k else 1
        diretorio += (letras.ljust(64, b"\0") + struct.pack("<HBB3I", len(letras), tipo, 1, _OLE_SEM_SETOR, direita, filho)
                      + b"\0" * 36 + struct.pack("<IQ", inicio, tamanho))
    cabecalho = (bruto[:8] + b"\0" * 16 + struct.pack("<5H", 0x3E, 3, 0xFFFE, 9, 6) + b"\0" * 6
                 + struct.pack("<9I", 0, n_fat, 0, 0, 4096, _OLE_FIM_DE_CADEIA, 0, _OLE_FIM_DE_CADEIA, 0)
                 + struct.pack("<109I", *da_fat, *[_OLE_SEM_SETOR] * (109 - n_fat)))
    return cabecalho + diretorio.ljust(512, b"\0") + b"".join(setores) + struct.pack(f"<{len(fat)}I", *fat)


def com_imagens_marcadas(bruto):
    """(bruto, marca): o .doc com um caractere visível, que o texto dele não usa, no lugar de cada imagem, objeto e
    grupo de formas que conta em _motivo_imagem_word; o .doc como veio e None quando não há nenhum, ou não dá.

    O textutil deixa o caractere no ponto exato em que a imagem aparece, mesmo dentro de uma célula. Só a formatação
    diz ao Word que ali há uma imagem, e o textutil não a consulta."""
    setores = []
    fluxos = _fluxos_do_word(bruto, setores)
    achadas = _imagens_do_word(bruto, fluxos) if fluxos else None
    if not achadas or not setores:
        return bruto, None
    em_linha, _, desenhos = achadas
    lugares = em_linha + [i for i, tipo in desenhos.items() if tipo in ("figura", "grupo", None)]
    texto, (doc, _) = texto_do_word(bruto)[0], _abrir_doc_word(bruto)
    marca = next((c for c in "¤¦¬¶¿" if c not in texto), None)
    if not lugares or not marca:
        return bruto, None
    novo = bytearray(bruto)
    for i in lugares:
        cp = len(texto[:i].encode("utf-16-le")) // 2
        primeiro, _, fc, largura = next(peca for peca in doc.pecas if peca[0] <= cp < peca[1])
        fc += (cp - primeiro) * largura
        for k, byte in enumerate(marca.encode("latin-1" if largura == 1 else "utf-16-le"), fc):
            setor = setores[k // len(setores[0])]
            novo[setor[k % len(setor)]] = byte
    return bytes(novo), marca


def _imagens_por_extenso(html, marca):
    """O HTML com IMAGEM_NAO_TRANSCRITA no lugar da `marca` de com_imagens_marcadas, separada do texto vizinho."""
    html = re.sub(rf"(?<=[^\s>]){marca}", " " + marca, html)
    return re.sub(rf"{marca}(?=[^\s<])", marca + " ", html).replace(marca, IMAGEM_NAO_TRANSCRITA)


# no document.xml do .docx: o parágrafo, o texto, a quebra e o que o textutil não traz (a imagem, o objeto)
_PECA_DOCX = re.compile(r"<w:p\b[^>]*/>|</w:p>|<w:t(?:\s[^>]*)?>([^<]*)</w:t>|<w:(?:tab|br|cr)\b[^>]*/>|"
                        r"<w:(drawing|pict|object)\b.*?</w:\2>", re.S)


def motivo_retencao_docx(bruto):
    """O motivo para reter o .docx cujo texto do ato mostra imagem ou objeto, que o textutil não traz, ou None.

    É a regra do .doc (_motivo_imagem_word), lida do document.xml. Contam a figura (a:blip, v:imagedata), o gráfico, o
    diagrama e o objeto embutido (w:object). A forma sem imagem e a caixa de texto passam: o textutil traz o texto
    dela. Passam o timbre, antes do título do ato (_fora_do_timbre), e a assinatura escaneada no fecho
    (_no_fecho): no Anexo Único da Lei 9.431/2024 de Alagoas e no anexo da Lei Complementar 621/2009 de Porto
    Alegre, a tabela e o mapa são imagens, e o texto saía sem eles."""
    try:
        with zipfile.ZipFile(io.BytesIO(bruto)) as z:
            xml = z.read("word/document.xml").decode("utf-8", "replace")
    except (zipfile.BadZipFile, KeyError, OSError):
        return None
    partes = []
    for m in _PECA_DOCX.finditer(xml):
        peca = m.group(0)
        if m.group(1) is not None:
            partes.append(_html.unescape(m.group(1)))
        elif m.group(2):
            if m.group(2) == "object" or re.search(r"<a:blip\b|<v:imagedata\b|<c:chart\b|<dgm:relIds\b", peca):
                partes.append(IMAGEM_EM_LINHA_WORD)
            else:
                # a forma e a caixa de texto: o textutil traz o texto que houver nela
                partes.append(" ".join(_html.unescape(x) for x in re.findall(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", peca)))
        elif peca.startswith("<w:t"):
            partes.append(" ")
        else:
            partes.append("\r")
    return _motivo_imagem_no_ato("".join(partes), ".docx")


_ALTERNATIVA_DOCX = re.compile(rb"<(/?)mc:(AlternateContent|Fallback)\b[^>]*?(/?)>")


def sem_copia_das_caixas_docx(bruto):
    """O .docx sem a segunda cópia das caixas de texto, ou `bruto` como veio quando não há nenhuma.

    O Word grava a caixa de texto duas vezes: a atual (mc:Choice) e a do leitor antigo (mc:Fallback). O Word mostra uma
    só, e o textutil escreve as duas: o fecho "Palácio “FELIPE CAMARÃO” em Natal [...] PREFEITO" saía repetido em 18
    leis de Natal. Só sai a cópia de texto igual ao da primeira."""
    try:
        with zipfile.ZipFile(io.BytesIO(bruto)) as z:
            xml = z.read("word/document.xml")
            partes = {i: z.read(i) for i in z.infolist()} if b"<mc:Fallback" in xml else {}
    except (zipfile.BadZipFile, KeyError, OSError):
        return bruto

    def texto(trecho):
        return b"".join(re.findall(rb"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", trecho))

    cortes, abertas, copia, nivel = [], [], None, 0
    for m in _ALTERNATIVA_DOCX.finditer(xml):
        fecha, nome, vazia = m.groups()
        if nome == b"AlternateContent" and not vazia and copia is None:
            abertas = abertas[:-1] if fecha else [*abertas, m.end()]
        elif nome == b"Fallback" and not vazia:  # dentro da cópia pode haver outra: vale a de fora
            nivel += -1 if fecha else 1
            if not fecha and nivel == 1:
                copia = m.start()
            elif fecha and nivel == 0:
                da_copia = texto(xml[copia:m.start()])
                if da_copia and abertas and da_copia == texto(xml[abertas[-1]:copia]):
                    cortes.append((copia, m.end()))
                copia = None
    if not cortes:
        return bruto
    for inicio, fim in reversed(cortes):
        xml = xml[:inicio] + xml[fim:]
    saida = io.BytesIO()
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for parte, conteudo in partes.items():
            z.writestr(parte, xml if parte.filename == "word/document.xml" else conteudo)
    return saida.getvalue()


# no RTF: o byte em hexadecimal, a palavra de controle com o número, o símbolo de controle, a chave e o texto
_PECA_RTF = re.compile(rb"\\'([0-9a-fA-F]{2})|\\([a-zA-Z]+)(-?\d+)? ?|\\([^a-zA-Z])|([{}])|([^\\{}\r\n]+)")
# os grupos que não são texto do ato: o cabeçalho, o rodapé e as tabelas do documento, e a cópia da imagem para o
# leitor antigo (nonshppict, shprslt), que repete a do grupo ao lado
_DESTINO_FORA_DO_ATO_RTF = re.compile(
    rb"(?:header|footer)[lrf]?|fonttbl|colortbl|stylesheet|info|footnote|nonshppict|shprslt")
_QUEBRA_RTF = {b"par", b"line", b"sect", b"page", b"row", b"cell"}


def texto_do_rtf(bruto):
    """O texto do RTF, com IMAGEM_EM_LINHA_WORD no lugar de cada imagem (pict) e de cada objeto embutido (object) e com
    o número da lista (listtext, pntext) entre INICIO_NUMERO_RTF e FIM_NUMERO_RTF."""
    partes, pilha, i = [], [], 0
    # o estado do grupo: fora do ato, sem texto, o tamanho da reserva do \uN (\ucN) e o número da lista; e o \*
    fora, mudo, reserva, no_numero, opcional = False, False, 1, False, False
    pular = 0  # o que falta saltar do texto alternativo que segue o \uN
    while i < len(bruto):
        m = _PECA_RTF.match(bruto, i)
        if not m:
            i += 1
            continue
        i = m.end()
        hexa, palavra, numero, simbolo, chave, texto = m.groups()
        if chave == b"{":
            pilha.append((fora, mudo, reserva, no_numero))
            opcional, pular = False, 0
        elif chave == b"}":
            era_numero = no_numero
            if pilha:
                fora, mudo, reserva, no_numero = pilha.pop()
            if era_numero and not no_numero:
                partes.append(numeracao_word.FIM_NUMERO_RTF)
            opcional, pular = False, 0
        elif palavra == b"bin":
            i += max(0, int(numero or 0))  # os bytes da imagem, crus
        elif fora:
            continue
        elif palavra:
            # o grupo \* é de quem o conhece: o da imagem e o da forma contam, os demais ficam fora
            if _DESTINO_FORA_DO_ATO_RTF.fullmatch(palavra) or opcional and palavra not in (b"shppict", b"shpinst"):
                fora = True
            elif palavra in (b"pict", b"object"):
                partes.append(IMAGEM_EM_LINHA_WORD)
                fora = True
            elif palavra in (b"sn", b"sv"):
                mudo = True  # o nome e o valor da propriedade da forma, que pode ser uma imagem
            elif palavra in (b"listtext", b"pntext") and not no_numero:
                partes.append(numeracao_word.INICIO_NUMERO_RTF)
                no_numero = True
            elif palavra in _QUEBRA_RTF:
                partes.append("\r")
            elif palavra == b"tab":
                partes.append(" ")
            elif palavra == b"uc":
                reserva = int(numero or 1)
            elif palavra == b"u" and numero and not mudo:
                partes.append(chr(int(numero) % 0x10000))
                pular = reserva
            opcional = False
        elif simbolo:
            opcional = simbolo == b"*"
            if simbolo in b"~_-" and not mudo:
                partes.append({b"~": "\xa0", b"_": "-"}.get(simbolo, ""))
            elif simbolo in b"{}\\" and not mudo:
                partes.append(simbolo.decode())
            elif simbolo in b"\r\n":
                partes.append("\r")  # a barra no fim da linha é \par
        elif not mudo:
            letras = bytes([int(hexa, 16)]) if hexa else texto
            if pular:
                saltadas = min(pular, len(letras))
                letras, pular = letras[saltadas:], pular - saltadas
            partes.append(letras.decode("cp1252", "replace"))
    return "".join(partes)


def motivo_retencao_rtf(bruto):
    """O motivo para reter o RTF cujo texto do ato mostra imagem ou objeto, que o textutil não traz, ou None.

    É a regra do .docx, com as mesmas passagens: o timbre, a assinatura escaneada no fecho e a forma sem imagem. Na
    Lei 1.347/2000 do Acre, que estima a receita e fixa a despesa de 2001, as cinco tabelas do orçamento são planilhas
    do Excel embutidas, e o texto saía só com o "Em R$ 1,00" de cada uma. A planilha que sem_planilhas_rtf lê passa."""
    return _motivo_imagem_no_ato(texto_do_rtf(sem_planilhas_rtf(bruto)[0]), ".rtf")


def _motivo_imagem_no_ato(visivel, formato):
    """O motivo para reter o documento cujo texto `visivel` traz IMAGEM_EM_LINHA_WORD do título do ato em diante
    (_fora_do_timbre) e fora do fecho (_no_fecho), ou None."""
    conta = _fora_do_timbre(visivel)
    quantas = sum(1 for m in re.finditer(IMAGEM_EM_LINHA_WORD, visivel)
                  if conta(m.start()) and not _no_fecho(visivel, m.start()))
    if quantas:
        return f"imagem ou objeto do Word que o textutil não traz ({quantas} no {formato}); conferir o documento"
    return None


def motivo_retencao_word(bruto, marcadas=False):
    """O motivo para reter o .doc do Word que o textutil não converte como o Word o mostra, ou None. O textutil põe no
    texto os comentários de revisão ("Verificar a constitucionalidade desse limite.", no fim da Lei Complementar
    154/2005 do Acre) e não traz as notas de rodapé e de fim do Word 6 e 95 (as do Código Tributário de Porto Alegre
    dizem que lei deu a redação de cada artigo e que dispositivo tem a aplicação suspensa). O tamanho de cada parte
    vem do FIB; o OLE que não é do Word passa. Do Word 97 em diante, retém também a imagem, o objeto embutido e a
    caixa de texto que o texto do ato mostra (_motivo_imagem_word, também para `marcadas`)."""
    fluxos = _fluxos_do_word(bruto)
    wd = fluxos["WordDocument"] if fluxos else b""
    # a assinatura do FIB: 0xA5EC no Word 97 em diante (e em parte do Word 6), 0xA5DC no Word 6 e 95
    if len(wd) < _CCP_WORD_97 + 24 or struct.unpack_from("<H", wd, 0)[0] not in (0xA5EC, 0xA5DC):
        return None
    word_97 = struct.unpack_from("<H", wd, 2)[0] >= 0xC1
    _, notas, _, _, comentarios, notas_de_fim = struct.unpack_from("<6i", wd, _CCP_WORD_97 if word_97 else _CCP_WORD_6)
    if comentarios > 0:
        return "comentários de revisão do Word, que o textutil põe no texto; conferir o documento"
    if not word_97 and (notas > 0 or notas_de_fim > 0):
        return "notas de rodapé ou de fim do Word 6 ou 95, que o textutil não traz; conferir o documento"
    return _motivo_imagem_word(bruto, fluxos, marcadas) if word_97 else None


# O textutil do macOS abre conexão com o WindowServer sem precisar dela para converter, e no macOS 26 cada processo que
# conecta deixa uma porta Mach presa no WindowServer até o logout. Em 305.834 portas o macOS derruba a sessão: foi o que
# aconteceu em 12 e 13/12/2026, com ~540 mil textutil (um por documento) na auditoria do Word. No sandbox que só nega
# essa conexão, o textutil dá a mesma saída, byte a byte, e não deixa porta presa ao ler .doc, .docx, .odt e .rtf. O
# HTML ele lê num agente à parte (nsattributedstringagent), que conecta ao WindowServer por conta própria.
_SEM_WINDOWSERVER = '(version 1)(allow default)(deny mach-lookup (global-name "com.apple.windowserver.active"))'


def comando_textutil(*args):
    """A linha de comando do textutil com `args`: no macOS, dentro do sandbox de _SEM_WINDOWSERVER."""
    if os.path.exists("/usr/bin/sandbox-exec") and os.path.exists("/usr/bin/textutil"):
        return ["/usr/bin/sandbox-exec", "-p", _SEM_WINDOWSERVER, "/usr/bin/textutil", *args]
    return ["textutil", *args]


def html_do_doc_word(src, marcar_imagens=False):
    """(html, motivo) do .doc do Word em `src` pelo textutil, sem as instruções de campo (sem_instrucoes_de_campo), com
    as células de tabela coladas separadas (separar_celulas_word), com as tabelas desfeitas remontadas
    (refazer_tabelas), com os números da numeração automática (com_numeracao) e com as planilhas do Excel embutidas
    (planilhas_do_doc). O .doc que não se lê do binário (Word 6 ou 95, criptografado) e o OLE que não é do Word passam sem
    a retirada das instruções e sem os números. O .doc com comentários de revisão, com notas no Word 6 ou 95, ou com
    imagem, objeto embutido ou caixa de texto no texto do ato fica retido antes do textutil (motivo_retencao_word).

    Com `marcar_imagens`, a imagem e o objeto não retêm: o texto sai com IMAGEM_NAO_TRANSCRITA no lugar de cada um. É
    para quem registra a pendência do que falta (scripts/dados/pendencias-integralidade-publicadas)."""
    with open(src, "rb") as f:
        bruto = f.read()
    marca = None
    if marcar_imagens:
        bruto, marca = com_imagens_marcadas(bruto)
    legivel = sem_fluxos_de_imagem(bruto)
    motivo = motivo_retencao_word(bruto, marcadas=bool(marca))
    if not motivo and legivel is None:
        motivo = "documento do Word grande demais para o textutil; conferir o documento"
    if motivo:
        return None, motivo
    if marca or legivel is not bruto:
        with open(src, "wb") as f:
            f.write(legivel)
    html, txt = (subprocess.run(comando_textutil("-convert", formato, "-stdout", src), capture_output=True, timeout=300)
                 .stdout.decode("utf-8", "replace") for formato in ("html", "txt"))
    texto, _ = texto_do_word(bruto)
    if texto is not None:
        planilhas = planilhas_do_doc(bruto, texto)
        marcas = {campo: _MARCA_DE_PLANILHA.format(k) for k, campo in enumerate(planilhas)}
        html, txt, motivo = sem_instrucoes_de_campo(html, txt, texto, marcas)
        if motivo:
            return None, motivo
    html, motivo = separar_celulas_word(html, txt)
    if motivo or texto is None:
        return html, motivo
    for inicio, fim in faixas_de_instrucao(texto):
        texto = texto[:inicio] + "\0" * (fim - inicio) + texto[fim:]
    doc, _ = _abrir_doc_word(bruto)
    try:
        texto = numeracao_word.sem_texto_oculto(doc, texto)
        paragrafos = numeracao_word.paragrafos_do_doc(doc, texto)
        blocos, omitidos = tabelas_word.blocos_do_doc(doc, texto, {p.ordem for p in paragrafos if p.numero})
        html, motivo = com_numeracao(refazer_tabelas(html, blocos), [p for p in paragrafos if p.ordem not in omitidos])
    except (numeracao_word.NumeracaoIlegivel, tabelas_word.TabelaIlegivel) as e:
        return None, str(e)
    if not motivo:
        html, motivo = por_planilhas(html, list(planilhas.values()))
    if marca and html is not None:
        html = _imagens_por_extenso(html, marca)
    return html, motivo


def html_do_docx_ou_rtf(src):
    """(html, motivo) do .docx, do .odt ou do RTF em `src` pelo textutil. O do .docx sai sem a cópia das caixas de texto
    (sem_copia_das_caixas_docx), e o do .docx e o do RTF, com os números da numeração automática (com_numeracao). Fica
    retido antes do textutil o que tem imagem ou objeto no texto do ato (motivo_retencao_docx, motivo_retencao_rtf). A
    planilha do Excel embutida no RTF sai como tabela (sem_planilhas_rtf)."""
    with open(src, "rb") as f:
        bruto = f.read()
    tabelas = []
    try:
        if bruto[:2] == b"PK":
            motivo, paragrafos = motivo_retencao_docx(bruto), numeracao_word.paragrafos_do_docx(bruto)
            with open(src, "wb") as f:
                f.write(sem_copia_das_caixas_docx(bruto))
        elif bruto[:5] == b"{\\rtf":
            motivo, paragrafos = motivo_retencao_rtf(bruto), numeracao_word.paragrafos_do_rtf(texto_do_rtf(bruto))
            sem_planilhas, tabelas = sem_planilhas_rtf(bruto)
            if tabelas:
                with open(src, "wb") as f:
                    f.write(sem_planilhas)
        else:
            motivo, paragrafos = None, []
    except numeracao_word.NumeracaoIlegivel as e:
        return None, str(e)
    if motivo:
        return None, motivo
    r = subprocess.run(comando_textutil("-convert", "html", "-stdout", src), capture_output=True, timeout=300)
    html = r.stdout.decode("utf-8", "replace")
    for k in range(len(tabelas)):
        html = html.replace(_MARCA_DE_PLANILHA_RTF.format(k), _MARCA_DE_PLANILHA.format(k))
    html, motivo = com_numeracao(html, paragrafos)
    return por_planilhas(html, tabelas) if tabelas and not motivo else (html, motivo)


def com_os_espacos_certos(texto, pdf):
    """O texto do `pdftotext -layout` com os espaços da leitura crua nas linhas em que ele separou as letras das palavras."""
    if not letras_espacadas.ha(texto):
        return texto
    r = subprocess.run(["pdftotext", "-q", "-raw", "-enc", "UTF-8", pdf, "-"], capture_output=True, timeout=300)
    return letras_espacadas.corrigir(texto, r.stdout.decode("utf-8", "replace"))


def extrair_texto(bruto, url="", content_type=""):
    """Retorna (html, texto): PDF -> pdftotext; imagem -> OCR; DOC/DOCX/ODT/RTF -> textutil; HTML direto.

    A página do PDF em duas colunas é lida coluna a coluna (colunas_pdf).

    O .doc do Word passa por html_do_doc_word, e o .docx e o RTF, por html_do_docx_ou_rtf, que corrigem o que o
    textutil cola, repete ou deixa de fora. Quando não dá para corrigir com segurança, ou quando o textutil não daria o
    documento como o Word o mostra (comentários de revisão; notas no Word 6 e 95; imagem, objeto embutido e caixa de
    texto no texto do ato), levanta DocWordRetido."""
    ext = os.path.splitext(url.split("?")[0])[1].lower()
    if imagem_bruta(bruto):
        return None, ocr_imagem(bruto)[0]
    if bruto[:4] == b"%PDF":
        with tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "a.pdf")
            open(pdf, "wb").write(bruto)
            r = subprocess.run(["pdftotext", "-q", "-layout", "-enc", "UTF-8", pdf, "-"], capture_output=True, timeout=300)
            texto = r.stdout.decode("utf-8", "replace")
            if texto.strip():
                try:
                    em_colunas, quantas = colunas_pdf.texto(pdf)
                except (subprocess.SubprocessError, AttributeError):  # o pdftotext falha na página, ou não dá as posições
                    quantas = 0
                texto = com_os_espacos_certos(em_colunas if quantas else texto, pdf)
        return None, tabela_trocada.ler(caracteres_invisiveis.do_pdf(texto))
    if ext in (".doc", ".docx", ".odt", ".rtf") or bruto[:2] == b"PK" or bruto[:5] == b"{\\rtf" or bruto.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "a" + (".doc" if bruto.startswith(b"\xd0\xcf\x11\xe0") else ext or ".doc"))
            with open(src, "wb") as f:
                f.write(bruto)
            if shutil.which("textutil"):
                ole = bruto.startswith(b"\xd0\xcf\x11\xe0")
                html, motivo = html_do_doc_word(src) if ole else html_do_docx_ou_rtf(src)
                if motivo:
                    raise DocWordRetido(motivo)
                return html, None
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


# fios decorativos (____ ou ----); as reticências de emendas ("Art. 5º .....") ficam
FIO_DECORATIVO = re.compile(r"_{5,}|[-–—=]{8,}")
# Linha que nunca é cabeçalho nem rodapé, por mais que se repita na borda das páginas: o começo do dispositivo, as
# reticências de emenda ("Art. 20. ....", a linha só de pontos) e o "(NR)" que fecha o texto alterado. Na lei que
# altera outra, a linha só de pontos e o "...” (NR)" caem na borda de quase toda página
LINHA_DE_DISPOSITIVO = re.compile(r"^(?:Art|§)|\.{5,}|…{2,}|\(NR\)\W*$")
# O local e data que fecham o ato ("Manaus, 10 de agosto de 2020.", "PREFEITURA MUNICIPAL DE PORTO ALEGRE, 29 de
# novembro de 2021.", "Palácio Felipe Camarão, em Natal, 20 de janeiro de 2017."). Não são fecho o cabeçalho do diário,
# que traz o dia da semana ("Manaus, segunda-feira, 10 de agosto de 2020"), nem a epígrafe ou a citação de outra norma,
# que trazem número antes da data ("LEI Nº 10.680, DE 13 DE NOVEMBRO DE 2000")
LOCAL_E_DATA = re.compile(
    r"(?!.*(?i:-feira|s[áa]bado|domingo))[A-ZÀ-Ú][^,\d]{1,70}(?:, [^,\d]{1,40})?, (?i:em |aos )?\d{1,2}[º°]? "
    r"(?i:de (?:janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro) de) "
    r"\d{4}\W{0,3}")
# o contador de página ("7", "Página 7 de 8", "7/8", "fls. 12", "- 7 -") não separa o cabeçalho da ponta da página
CONTADOR_DE_PAGINA = re.compile(
    r"(?:(?:p[áa]g(?:ina)?\.?:?|fls?\.?|folhas?) ?)?\d{1,4}(?: ?(?:de|/) ?\d{1,4})?|- ?\d{1,4} ?-", re.I)
# nem a linha do timbre que traz o contador numa das pontas ("CÂMARA MUNICIPAL DE CAMPINAS 1/2", "ESTADO DO RIO GRANDE
# DO NORTE 2"): o que sobra dela sem o contador se repete de página em página
CONTADOR_NA_PONTA = re.compile(r"^\d{1,4}(?: ?/ ?\d{1,4})? +(?=\D)|(?<=\D) +(?:" + CONTADOR_DE_PAGINA.pattern + ")$", re.I)


def cabecalhos_e_rodapes(paginas, topo=8, pe=5, manter_numeros=False):
    """Posições (página, linha) das linhas de cabeçalho e de rodapé de `paginas` (uma lista de linhas por página).

    O cabeçalho é o bloco colado ao topo da página, e o rodapé o bloco colado ao pé: até a ponta da página só pode
    haver outra linha do bloco, contador de página, fio ou linha em branco. A linha entra no bloco quando se repete na
    borda (as `topo` primeiras e as `pe` últimas linhas com texto) de mais da metade das páginas e está no bloco do
    mesmo lado em mais da metade delas. Linha repetida na borda que não está colada à ponta é corpo: a lei que altera
    outra repete "alterações posteriores, conforme segue:", e o PDF que traz o ato duas vezes (o texto compilado e o
    fac-símile do diário) repete a ementa e os incisos, que caem no topo de uma página e no meio da outra.

    Nunca são cabeçalho nem rodapé o dispositivo (LINHA_DE_DISPOSITIVO), o local e data que fecham o ato
    (LOCAL_E_DATA) e, com `manter_numeros`, a linha só de número. No topo, o bloco acaba na epígrafe: abaixo dela vem
    a ementa. No pé, o bloco que encosta no local e data é o das assinaturas, e a linha que só aparece em bloco assim
    fica: o PDF que traz o ato duas vezes repete o fecho e as assinaturas no pé de duas páginas, e o rodapé de verdade
    aparece também no pé das páginas sem o fecho, ou abaixo de assinaturas que não se repetem. A linha do timbre que
    traz o contador de página (CONTADOR_NA_PONTA) não sai, porque muda de página em página, mas não interrompe o
    bloco."""
    normal = [[re.sub(r"\s+", " ", FIO_DECORATIVO.sub(" ", x).strip()) for x in p] for p in paginas]
    indices = [[i for i, x in enumerate(p) if x.strip()] for p in paginas]
    cheias = sum(1 for idx in indices if idx)
    if cheias < 2:
        return set()
    bordas = [set(idx[:topo] + idx[-pe:]) for idx in indices]
    freq = collections.Counter(
        ln for p, b in zip(paginas, bordas) for ln in {re.sub(r"\s+", " ", p[i]).strip() for i in b} if ln)
    repetidas = {ln for ln, c in freq.items() if c > cheias / 2 and not LINHA_DE_DISPOSITIVO.search(ln)
                 and not LOCAL_E_DATA.fullmatch(ln) and not (manter_numeros and NUMERO_SO.fullmatch(ln))}
    sem_contador = collections.Counter(
        ln for p, b in zip(normal, bordas)
        for ln in {CONTADOR_NA_PONTA.sub("", p[i]) for i in b if CONTADOR_NA_PONTA.search(p[i])})
    com_contador = {ln for ln, c in sem_contador.items() if c > cheias / 2 and not LINHA_DE_DISPOSITIVO.search(ln)}

    def bloco(np, lado, candidatas):
        """(linhas do bloco, se ele encosta no local e data) da ponta `lado` da página `np`."""
        idx = indices[np]
        dentro = []
        for i in (idx[:topo] if lado == "topo" else idx[::-1][:pe]):
            n = normal[np][i]
            if n in candidatas:
                dentro.append(i)
                if lado == "topo" and EPIGRAFE_LINHA.match(n):
                    break
            elif LOCAL_E_DATA.fullmatch(n):
                return dentro, lado == "pe"
            elif CONTADOR_DE_PAGINA.fullmatch(n):
                if manter_numeros and NUMERO_SO.fullmatch(n) and i not in (idx[0], idx[-1]):
                    break
            elif n and not (CONTADOR_NA_PONTA.search(n) and CONTADOR_NA_PONTA.sub("", n) in com_contador):
                break
        return dentro, False

    achadas = set()
    for lado in ("topo", "pe"):
        candidatas = repetidas
        while candidatas:
            blocos = [bloco(np, lado, candidatas) for np in range(len(paginas))]
            vezes = collections.Counter(ln for np, (b, _) in enumerate(blocos) for ln in {normal[np][i] for i in b})
            longe_do_fecho = {normal[np][i] for np, (b, junto) in enumerate(blocos) if not junto for i in b}
            firmes = {ln for ln in candidatas if vezes[ln] > cheias / 2 and ln in longe_do_fecho}
            if firmes == candidatas:
                achadas.update((np, i) for np, (b, _) in enumerate(blocos) for i in b)
                break
            candidatas = firmes
    return achadas


# a frase que passa de uma página para outra: a página acaba em letra minúscula, vírgula ou hífen e a seguinte começa em
# minúscula, sem ser alínea ("a) ") nem inciso
NO_MEIO_DA_FRASE = re.compile(r"[a-zà-ÿ,-]$")
SEGUE_A_FRASE = re.compile(r"(?!(?:[a-z]{1,2}|[ivxlc]+) ?[-–—).])[a-zà-ÿ]")


def texto_pdf_para_md(texto, topo=8, pe=5, manter_primeira=None, manter_numeros=False):
    """Reconstrói parágrafos de texto extraído de PDF e marca artigos/títulos.

    A linha de cabeçalho ou de rodapé (cabecalhos_e_rodapes: a que se repete, colada à ponta da página, em mais da
    metade das páginas) sai. A epígrafe e as linhas que casam com `manter_primeira` (regex; os cabeçalhos "TÍTULO:",
    "CAPÍTULO:" e "SEÇÃO:" das folhas de manual do Banco Central, por exemplo) ficam na primeira vez em que aparecem. O
    número de até 3 algarismos sozinho na linha sai como número de página. Com `manter_numeros`, a linha só de número
    (NUMERO_SO, o valor ou o código de uma célula de tabela) nunca é cabeçalho nem rodapé, e o número sozinho só sai
    na primeira ou na última linha da página: no meio dela, é o dia datilografado na lacuna da epígrafe ("LEI N° 6.603
    / 28 / DE Dezembro DE 1990")."""
    paginas = [p.split("\n") for p in uso_privado.ler(caracteres_invisiveis.do_pdf(texto)).split("\f")]
    correntes = cabecalhos_e_rodapes(paginas, topo, pe, manter_numeros)
    linhas, vistas, comecos = [], set(), []
    for np, p in enumerate(paginas):
        comecos.append(len(linhas))
        idx = [i for i, x in enumerate(p) if x.strip()]
        pt = {idx[0], idx[-1]} if idx else set()
        for i, ln in enumerate(p):
            ln = FIO_DECORATIVO.sub(" ", ln).strip()
            n = re.sub(r"\s+", " ", ln)
            if (np, i) in correntes:
                if (EPIGRAFE_LINHA.match(n) or (manter_primeira and manter_primeira.match(n))) and n not in vistas:
                    vistas.add(n)
                else:
                    ln = ""
            elif re.fullmatch(r"\d{1,3}", ln) and (i in pt or not manter_numeros):
                ln = ""
            linhas.append(ln)
    for a, b, c in zip(comecos, comecos[1:], comecos[2:] + [len(linhas)]):
        antes = next((i for i in range(b - 1, a - 1, -1) if linhas[i]), None)
        depois = next((i for i in range(b, c) if linhas[i]), None)
        if None not in (antes, depois) and NO_MEIO_DA_FRASE.search(linhas[antes]) and SEGUE_A_FRASE.match(linhas[depois]):
            linhas[antes + 1:depois] = [None] * (depois - antes - 1)  # a linha em branco que a troca de página deixou
    linhas = [ln for ln in linhas if ln is not None]
    paras, atual = [], []
    inicio_bloco = re.compile(
        r"^(Art\.? ?\d|§ ?\d|Parágrafo único|[IVXLC]+ ?[-–—]|[a-z]\) |TÍTULO|CAPÍTULO|SEÇÃO|SUBSEÇÃO|LIVRO|ANEXO|"
        r"LEI |LEI COMPLEMENTAR|EMENDA|DECRETO|O GOVERNADOR|A GOVERNADORA|O PRESIDENTE|A MESA)", re.I
    )
    for ln in linhas:
        if not ln:
            if atual:
                paras.append(functools.reduce(hifen_de_linha.unir, atual))
                atual = []
            continue
        # citação quebrada na linha ("nos termos da / Lei nº 16.301…") continua a frase
        if atual and inicio_bloco.match(ln) and not FIM_CONECTIVO.search(atual[-1]) and not hifen_de_linha.continua(atual[-1], ln):
            paras.append(functools.reduce(hifen_de_linha.unir, atual))
            atual = []
        atual.append(re.sub(r"\s{2,}", " ", ln))
    if atual:
        paras.append(functools.reduce(hifen_de_linha.unir, atual))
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
    return sem_ligaduras("\n\n".join(out)) + "\n"


OCR_BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bin", "ocr")
_ocr_vagas = threading.Semaphore(2)  # OCR é pesado: no máximo 2 simultâneos por processo


class ServidorOCR:
    """Processos do scripts/bin/ocr --servidor, que leem um arquivo atrás do outro.

    Cada processo que usa o Vision deixa uma porta Mach presa no WindowServer até o logout, e em 305.834 a sessão cai: com
    um processo por página, uma coleta de escaneados gasta dezenas de milhares. Aqui há um processo por leitura simultânea,
    trocado a cada USOS arquivos. O binário anterior à opção sai sem responder, e a leitura volta a ser um processo por
    arquivo."""
    USOS = 400

    def __init__(self):
        self.livres, self.trava, self.sabe = {}, threading.Lock(), True

    def ler(self, caminho, opcao="", prazo=1800):
        """`opcao`: "", "--linhas" ou "--dupla". (texto, motivo do erro ou None), ou None quando o binário não tem o modo servidor. Passado o prazo, TimeoutExpired."""
        if "\n" in caminho or not self.sabe:
            return None
        with self.trava:
            parados = self.livres.setdefault((OCR_BIN, opcao), [])
            p, usos = parados.pop() if parados else (None, 0)
        if p is None or p.poll() is not None:
            p, usos = subprocess.Popen([OCR_BIN, *([opcao] if opcao else []), "--servidor"], stdin=subprocess.PIPE,
                                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL), 0
        venceu = threading.Event()
        alarme = threading.Timer(prazo, lambda: (venceu.set(), p.kill()))
        alarme.start()
        try:
            p.stdin.write(caminho.encode() + b"\n")
            p.stdin.flush()
            estado, _, tamanho = p.stdout.readline().decode("ascii", "replace").partition(" ")
            corpo = p.stdout.read(int(tamanho)).decode("utf-8", "replace") if tamanho.strip().isdigit() else None
        except BrokenPipeError:
            corpo = None
        finally:
            alarme.cancel()
        if corpo is None:
            saida = self.fechar_um(p)
            if venceu.is_set():
                raise subprocess.TimeoutExpired([OCR_BIN, caminho], prazo)
            if saida == 2 and not usos:  # o binário anterior toma "--servidor" pelo nome do arquivo
                self.sabe = False
                return None
            return "", f"saída {saida}: o OCR parou no meio do arquivo"
        if usos + 1 >= self.USOS:
            self.fechar_um(p)
        else:
            with self.trava:
                parados.append((p, usos + 1))
        return ("", corpo) if estado == "erro" else (corpo, None)

    @staticmethod
    def fechar_um(p):
        """Sem mais entrada, o processo acaba sozinho; o que não acaba em 5 s é morto. Devolve o código de saída."""
        for ponta in (p.stdin, p.stdout):
            try:
                ponta.close()
            except OSError:
                pass
        try:
            return p.wait(5)
        except subprocess.TimeoutExpired:
            p.kill()
            return p.wait()

    def fechar(self):
        with self.trava:
            parados = [p for lista in self.livres.values() for p, _ in lista]
            self.livres.clear()
        for p in parados:
            self.fechar_um(p)


_servidor_ocr = ServidorOCR()
atexit.register(_servidor_ocr.fechar)


def ocr_vision(caminho, linhas=False, prazo=600):
    """(texto, motivo do erro ou None) do Vision para um PDF ou uma imagem no disco."""
    lido = _servidor_ocr.ler(caminho, "--linhas" if linhas else "", prazo)
    if lido is not None:
        return lido
    r = subprocess.run([OCR_BIN, *(["--linhas"] if linhas else []), caminho], capture_output=True, timeout=prazo)
    erro = f"saída {r.returncode}: {r.stderr.decode('utf-8', 'replace').strip()[:200]}" if r.returncode else None
    return r.stdout.decode("utf-8", "replace"), erro


def ocr_dupla(bruto, dpi=None):
    """As páginas do PDF escaneado, cada uma com as duas leituras do Vision e a posição das linhas (ocr.swift --dupla), ou None
    sem o Vision nesta máquina. A página girada vai como imagem, que o pdftoppm já endireita; com `dpi`, vão todas, nessa resolução."""
    if not os.path.exists(OCR_BIN):
        return None
    with _ocr_vagas, tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        with open(pdf, "wb") as f:
            f.write(bruto)
        arquivos = [pdf]
        if dpi or any(rotacao_das_paginas(pdf)):
            arquivos = [_pagina_em_imagem(pdf, k, tmp, f"g{k}", "-png", "-r", str(dpi or 300)) for k in range(1, numero_de_paginas(pdf) + 1)]
        paginas = []
        for arquivo in arquivos:
            lido = _servidor_ocr.ler(arquivo, "--dupla", 1800) if arquivo else None
            if lido is None or lido[1] or not lido[0].startswith("{"):
                raise RuntimeError(f"leitura dupla do PDF: {lido[1] if lido and lido[1] else 'o scripts/bin/ocr não tem a opção --dupla; recompile o ocr.swift'}")
            paginas += [json.loads(linha) for linha in lido[0].splitlines()]
    return paginas


# a página que a plataforma 1Doc acrescenta no fim, com o código e os nomes de quem assinou
VERIFICACAO_1DOC = re.compile(r"(?i)c[óo]digo para verifica[çc][ãa]o\b.*assinado digitalmente")


def escaneado_para_md(paginas, topo, pe, vocabulario, saltos=()):
    """(corpo, None) ou (None, motivo) das páginas de ocr_dupla, com os parágrafos e as tabelas pela posição na página. `topo` e
    `pe`: as frases do timbre e do rodapé do órgão (leiaute_ocr.sem_timbre); `saltos`: os artigos que a lei não tem."""
    paginas = [p for p in paginas if not (p and VERIFICACAO_1DOC.search(" ".join(linha[6] for linha in p["t"])))]
    paginas = leitura_dupla.em_ordem([leitura_dupla.de_pe(p) for p in paginas])
    paginas = [leitura_dupla.sem_certidao(p) for p in paginas[:1]] + paginas[1:]
    palavras, acordo = leitura_dupla.acordo(paginas)
    if palavras > 500 and acordo < 0.8:
        return None, f"os dois leitores do OCR só concordam em {acordo:.0%} das palavras; conferir na imagem"
    caixas, relatorios = zip(*(leitura_dupla.fundir(pagina, vocabulario) for pagina in paginas if pagina)) if any(paginas) else ((), ())
    falta = leitura_dupla.falta_no_corpo(caixas, relatorios)
    if falta:
        n, (_, y, *_) = falta[0]
        return None, f"há texto que o OCR não leu na página {n}, a {y:.0%} da altura; conferir na imagem"
    texto, tabelas, _ = leiaute_ocr.montar(caixas, topo, pe)
    if len(re.findall(r"(?m)^\|.*[^|\s].*\| (?:Art\.? ?\d|§ ?\d)", "\n".join(tabelas))) >= 2:
        return None, "artigos dentro de tabela: página do diário em duas colunas; revisar"
    texto = leiaute_ocr.rotulos_em_sequencia(leiaute_ocr.separar_artigos(leiaute_ocr.sem_restos_do_timbre(texto)))
    corpo = leiaute_ocr.com_tabelas(texto_pdf_para_md(texto, manter_numeros=True), tabelas)
    ausente = leiaute_ocr.artigo_ausente(corpo, saltos)
    if ausente:
        return None, f"o art. {ausente} não aparece no texto que o OCR leu; conferir na imagem"
    return corpo, None


PROGRAMA_DE_OCR = re.compile(r"FineReader|Paper Capture|\bMFP\b|WorkCentre")
# a fonte que só serve para o texto invisível: a do Acrobat, e a PT Sans sozinha na página, de um aplicativo de escâner
FONTE_DO_TEXTO_INVISIVEL = re.compile(r"HiddenHorzOCR|[A-Z]{6}\+PTSans-Regular")


def camada_de_ocr(bruto):
    """O texto do PDF é o OCR que o aplicativo do escâner pôs por baixo da imagem ("Ven·ador (;uJ:Uinha Moo,·"): a primeira página
    tem uma imagem do tamanho dela e nenhuma fonte embutida (o nome da embutida começa por "ABCDEF+"). Ou o próprio PDF diz que veio de
    um escâner ou de um programa de OCR, e aí basta uma imagem grande: o OCR pode embutir fontes e cortar a página em pedaços."""
    if bruto[:4] != b"%PDF":
        return False
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(bruto)
        f.flush()
        info, fontes, imagens = (subprocess.run([*comando, f.name], capture_output=True, text=True, errors="replace", timeout=120).stdout.splitlines()
                                 for comando in (["pdfinfo"], ["pdffonts", "-l", "1"], ["pdfimages", "-list", "-l", "1"]))
    fontes = [linha.split()[0] for linha in fontes[2:] if linha.strip()]
    imagens = [sorted((int(c[3]), int(c[4]))) for c in map(str.split, imagens[2:]) if len(c) > 4 and c[3].isdigit() and c[4].isdigit()]
    declarado = (any(PROGRAMA_DE_OCR.search(linha) for linha in info if linha.startswith(("Producer:", "Creator:")))
                 or "HiddenHorzOCR" in fontes or len(fontes) == 1 and bool(FONTE_DO_TEXTO_INVISIVEL.fullmatch(fontes[0])))
    if declarado:
        return any(menor >= 600 and maior >= 800 for menor, maior in imagens)
    return bool(fontes) and not any("+" in fonte for fonte in fontes) and any(menor >= 1000 and maior >= 1400 for menor, maior in imagens)


# o trecho que o Vision pula numa resolução ele costuma ler em outra: das 122 leis de João Pessoa retidas por isso, 1 em cada 2 se resolve a 200 dpi
RELEITURAS_DPI, PAGINAS_DA_RELEITURA = (200, 300, 150), 25
LEITURA_INCOMPLETA = re.compile(r"não aparece no texto que o OCR leu|há texto que o OCR não leu|os dois leitores do OCR só concordam")


def pdf_lido_da_imagem(bruto, leiaute):
    """(corpo, motivo) do PDF pela imagem das páginas, com `leiaute` = (frases do timbre, frases do rodapé, vocabulário e, se houver, os
    artigos que a lei não tem). A leitura incompleta é refeita em outras resoluções."""
    paginas = ocr_dupla(bruto)
    if paginas is None:
        return None, "PDF escaneado, e a leitura dupla do Vision só roda no macOS"
    corpo, motivo = escaneado_para_md(paginas, *leiaute)
    if motivo and LEITURA_INCOMPLETA.search(motivo) and len(paginas) <= PAGINAS_DA_RELEITURA:
        for dpi in RELEITURAS_DPI:
            relido, outro = escaneado_para_md(ocr_dupla(bruto, dpi), *leiaute)
            if not outro:
                corpo, motivo = relido, None
                break
    if motivo or len(re.sub(r"\W", "", corpo)) < 80:
        return None, motivo or "PDF sem texto legível (nem por OCR)"
    if CARIMBO_1DOC_OCR.search(corpo):
        return None, "sobrou parte do carimbo de assinatura 1Doc no OCR; conferir na imagem"
    return AVISO_OCR + corpo, None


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
                textos.append(sem_numero_de_pagina_nas_bordas(ocr_vision(png)[0]))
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
        paginas.append(ocr_vision(png)[0])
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
                texto, modo = ocr_vision(pdf, prazo=1800)[0], "pagina"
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


# a instrução da imagem do timbre, que a conversão traz como parágrafo próprio ("EMBED Word.Picture.8")
_SO_INSTRUCAO_DE_OBJETO = re.compile(r"(?:EMBED\s+[\w.]+\s*)+")


def _chave_de_paragrafo(texto):
    return re.sub(r"[\W_]+", "", texto).casefold()


def _paragrafos_do_cabecalho_word(bruto):
    """As chaves (só letras e algarismos) dos parágrafos do cabeçalho e do rodapé do .doc do Word 97 em diante, a
    parte 2 do documento (ccpHdd), e das caixas de texto deles, a parte 7, com quantas vezes cada uma aparece. O campo vale de dois jeitos, porque a conversão
    ora traz o resultado, ora a instrução com ele ("EMBED Word.Picture.8", "PAGE 5")."""
    texto = "\r".join(t for t in (texto_do_word(bruto, 2)[0], texto_do_word(bruto, 7)[0]) if t)
    contagem = collections.Counter()
    for paragrafo in re.split(r"[\r\x07\x0b\x0c]", texto):
        paragrafo = re.sub(r"[\x00-\x08\x0e-\x12\x16-\x1f]", "", paragrafo)
        so_resultado = paragrafo
        while True:
            antes = so_resultado
            so_resultado = re.sub(r"\x13[^\x13\x14\x15]*\x14", " ", so_resultado)
            so_resultado = re.sub(r"\x13[^\x13\x14\x15]*\x15", " ", so_resultado)
            if so_resultado == antes:
                break
        chaves = {_chave_de_paragrafo(re.sub(r"[\x13\x14\x15]", " ", paragrafo)),
                  _chave_de_paragrafo(re.sub(r"[\x13\x14\x15]", " ", so_resultado))} - {""}
        for chave in chaves:
            contagem[chave] += 1
    return contagem


def sem_campo_pagina_word(corpo, bruto=None):
    """Tira do fim o cabeçalho/rodapé do Word que a conversão anexa com o código de campo ("LM 4637 Página PAGE 32").

    Com o `bruto` do .doc do Word 97 em diante, tira também o cabeçalho e o rodapé inteiros, que o textutil põe
    depois do texto: o timbre ("ESTADO DE ALAGOAS / GABINETE DO GOVERNADOR / EMBED Word.Picture.8") e o que mais
    houver, menos a nota que explica o asterisco do texto e a nota de publicação, que ficam no fim. Sai do fim cada parágrafo igual, em letras, a um parágrafo do cabeçalho ou do rodapé lido do binário, e só
    tantas vezes quantas ele aparece lá, para não levar junto o fecho do ato que repita uma linha do timbre; os
    parágrafos sem letra e os que são só a instrução da imagem ("EMBED MSPhotoEd.3") saem com o bloco."""
    fim = corpo[len(corpo.rstrip("\n")):]
    paragrafos = corpo.rstrip("\n").split("\n\n")
    cabecalho = _paragrafos_do_cabecalho_word(bruto) if bruto and bruto.startswith(b"\xd0\xcf\x11\xe0") else None
    if cabecalho:
        resto, notas, tirou = list(paragrafos), [], False
        while len(resto) > 1:
            chave = _chave_de_paragrafo(resto[-1])
            # ficam, no fim: a nota do rodapé que explica o asterisco do texto ("* Dispositivos promulgados pela
            # Câmara") e a nota de publicação do cabeçalho ("PUBLICADA NO DOE DE 09/11/2015"), como a do fim do ato
            if (re.match(r"[*_\s]*(?:\\\*|\(\\?\*\))", resto[-1])
                    or re.search(r"\b(?:re)?publicad[ao]s?\b", resto[-1], re.I)):
                # sem a instrução da imagem do timbre colada ("PUBLICADA NO DOE DE 07/04/2016 EMBED Word.Picture.8")
                nota = resto.pop()
                limpa = re.sub(r"(?:\s+EMBED\s+[\w.]+)+(\**)$", r"\1", nota)
                if limpa != nota and cabecalho[_chave_de_paragrafo(limpa)] > 0:
                    nota, tirou = limpa, True
                notas.insert(0, nota)
                continue
            if chave and cabecalho[chave] > 0:
                cabecalho[chave] -= 1
                tirou = True
            elif chave and not _SO_INSTRUCAO_DE_OBJETO.fullmatch(resto[-1].strip("* \n")):
                break
            resto.pop()
        if tirou:
            paragrafos = resto + notas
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
    return tabela_trocada.ler(com_os_espacos_certos(texto, pdf)), None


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
        texto, erro = ocr_vision(png, linhas)
        if linhas and erro:
            raise RuntimeError(f"o OCR por linha falhou ({erro}); se o binário for anterior ao --linhas, recompile-o: "
                               f"swiftc -O scripts/ocr.swift -o scripts/bin/ocr")
        return texto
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


# o PDF feito no Windows às vezes traz o travessão e as aspas pelo código do cp1252, que no Unicode é de controle; o que o cp1252 não define sai
CONTROLES_DO_WINDOWS = {b: "" if b in (0x81, 0x8D, 0x8F, 0x90, 0x9D) else bytes([b]).decode("cp1252") for b in range(0x80, 0xA0)}


def documento_para_md(bruto, url="", content_type="", remover_inicio=(), colunas=False, carimbo_1doc=False,
                      timbre=False, leiaute=None):
    """Converte um documento baixado (HTML, PDF, DOC...) em Markdown. Retorna (corpo, None) ou (None, motivo).

    `colunas` liga, só no OCR de PDF escaneado, a leitura por coluna das páginas em duas colunas (detectar_colunas).
    `carimbo_1doc` lê o PDF que traz o carimbo de assinatura da plataforma 1Doc recortado à esquerda dele
    (texto_pdf_sem_carimbo_1doc; no PDF sem camada de texto, ocr_pdf_recortado) e recusa o documento em que o recorte
    não é seguro. `timbre`, no PDF sem camada de texto, lê cada página abaixo do fio que fecha o timbre
    (ocr_pdf_recortado); no PDF com camada de texto, tira o timbre sem fio (sem_timbre_na_camada_de_texto). No texto do
    ocr_pdf_recortado, que já tira o timbre e o rodapé, a linha só de número só sai como número de página, na ponta da
    página (texto_pdf_para_md com `manter_numeros`). `leiaute`, (frases do timbre, frases do rodapé, vocabulário), lê o PDF
    escaneado com os dois leitores do Vision e monta os parágrafos pela posição na página (escaneado_para_md)."""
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
        except DocWordRetido as e:
            return None, str(e)
    if texto is not None:
        texto = texto.translate(CONTROLES_DO_WINDOWS)
        recortado = False
        aviso = AVISO_OCR_IMAGEM.replace("imagem;", f"imagem ({motor_imagem});") if motor_imagem else ""
        if leiaute and not imagem_bruta(bruto) and (pdf_escaneado(texto) or camada_de_ocr(bruto)):
            return pdf_lido_da_imagem(bruto, leiaute)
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
            if motivo and leiaute:  # o carimbo cobre o texto na camada de texto; na imagem da página, não
                return pdf_lido_da_imagem(bruto, leiaute)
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
        corpo = sem_campo_pagina_word(corpo, bruto)  # DOC/DOCX/ODT/RTF convertidos via HTML
    if len(re.sub(r"\W", "", corpo)) < 40:
        return None, "documento vazio"
    return corpo, None
