"""São Paulo (SP) — leis e decretos do Catálogo de Legislação Municipal da Prefeitura.

Fonte: `legislacao.prefeitura.sp.gov.br`, da Casa Civil do Gabinete do Prefeito, com o texto em HTML. A página de cada
ato ("Texto compilado") traz a redação em vigor e mantém tachada (`<del>`) a redação anterior; a própria página declara
que não substitui o original publicado no Diário Oficial da Cidade. O portal não publica `robots.txt` (o endereço
devolve, com status 200, a página genérica de conteúdo inexistente), e o Diário Oficial responde 403 ao pedido dele
(indisponível, sem regra a cumprir: RFC 9309, seção 2.3.1.3). O coletor o pede aos dois a cada execução e para se um
deles passar a vedar o que usa.

Listagem: a busca por tipo e data de publicação, dez atos por página. A ordem entre atos da mesma data muda de uma
página para outra, e um ato pode repetir-se numa página e faltar em outra; por isso a listagem é feita por mês, e o
período que traz repetição é relido em metades até sair sem repetição. Ela fica em
`municipais/_indice/legislacao-sao-paulo/<tipo>-<ano>.json`; `--relistar` a refaz. O catálogo digita errado o ano da
publicação de alguns atos, que a listagem do ano deles não traz (o Decreto 62.203, de 2023, está em 2022): `--buracos`
pede à busca por número cada um que falta entre os listados e põe o que achar no índice do ano do título.

Identidade: vale o título do catálogo, não o endereço, que às vezes traz outro número
(`decreto-65707-de-1-de-outubro-de-2026` é o Decreto 65.607). O número e o tipo têm de ser os da epígrafe do texto. A
data do arquivo é a da epígrafe: o catálogo costuma datar as leis pela publicação ou pela promulgação. Quando as duas
diferem, a da epígrafe só vale se a publicação vier até 45 dias depois dela, e o arquivo registra a diferença em
`observacao_fonte`. A data de publicação anterior à do ato, ou de mais de 180 dias depois, é erro de digitação do
catálogo ("12/04/4202"): o arquivo fica sem `data_publicacao`, com a data da fonte em `observacao_fonte`.

Travas, todas com o motivo em `municipais/SP/sao-paulo/_falhas.jsonl`: página só com a ementa (a maioria dos atos
antigos), epígrafe ausente ou de outro ato, texto sem artigo nem fecho, marcação que a conversão não representa,
tachado sem fechamento e qualquer letra ou número do HTML que falte no Markdown.

Imagem no corpo (tabela ou figura): o arquivo traz o texto sem ela, identificada pelo SHA-256 em
`imagens_nao_transcritas`, e o ato entra no mesmo manifesto e no registro de pendências. O logotipo do selo de
assinatura eletrônica, reconhecido pelo SHA-256, não é conteúdo e sai sem registro.

Anexos: os arquivos da seção "Anexos" da página e os documentos do Diário Oficial da Cidade que o corpo liga ("Anexo nº
161503676"). O PDF com camada textual e sem imagem é transcrito; o que não dá transcrição fiel fica identificado no
arquivo (nome ou número, endereço e SHA-256), é anotado em `municipais/SP/sao-paulo/_anexos_pendentes.jsonl` e entra no
registro de pendências de integralidade. Também é pendência o ato que remete a anexo próprio ausente da página. O anexo
que a fonte não entrega, ou entrega vazio, retém o ato.

    python3 -I scripts/baixar_legislacao_sp.py --tipos lei,decreto --anos 2026 --listar     # só lista
    python3 -I scripts/baixar_legislacao_sp.py --tipos lei,decreto --anos 2023-2026 --listar --buracos
    python3 -I scripts/baixar_legislacao_sp.py --tipos lei,decreto --anos 2026 [--max N] [--rps 0.5]
    python3 -I scripts/baixar_legislacao_sp.py --tipos lei,decreto --anos 2026 --so-cache --regravar
    python3 -I scripts/baixar_legislacao_sp.py --registrar-pendencias     # refaz as entradas de São Paulo no registro
"""
import argparse
import base64
import binascii
import calendar
import collections
import datetime as dt
import difflib
import gzip
import hashlib
import html as html_mod
import json
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "estados"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anexos_fonte import remissoes_sem_representacao  # noqa: E402
from comum import Rede, canonico, html_para_md, yaml_str  # noqa: E402
from pdf_texto_fiel import conferir_visuais_pdf, extrair_camada_textual  # noqa: E402
from portal_diario_oficial import vedados_pelo_robots  # noqa: E402

MUNICIPIO, UF, CODIGO_IBGE = "São Paulo", "SP", "3550308"
BASE = "https://legislacao.prefeitura.sp.gov.br"
HOST = "legislacao.prefeitura.sp.gov.br"
HOST_DOC = "diariooficial.prefeitura.sp.gov.br"
RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "municipais/SP/sao-paulo"
FONTE = RAIZ / "municipais/_fonte/legislacao-sao-paulo"
INDICE = RAIZ / "municipais/_indice/legislacao-sao-paulo"
FALHAS = DESTINO / "_falhas.jsonl"
PENDENTES = DESTINO / "_anexos_pendentes.jsonl"
REGISTRO = RAIZ / "scripts/dados/pendencias-integralidade-publicadas.json"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
RPS_DOC = 0.2  # o Diário Oficial serve só os anexos, alguns com dezenas de megabytes
CAMINHOS = {HOST: ["/busca", "/leis/", "/lei-", "/decreto-"], HOST_DOC: ["/md_epubli_visualizar.php"]}
TIPOS = {"lei": "LEI", "decreto": "DECRETO"}  # linha de comando -> tipo na busca e na epígrafe
POR_PAGINA = 10
SEGUIDOS = 5  # mais números seguidos fora da listagem do que isso é ato de outro ano no meio dela, não falta
DIAS_ATE_A_PUBLICACAO = 45
DIAS_DE_PUBLICACAO_POSSIVEL = 180  # antes do ato ou depois disso, a data de publicação do catálogo é erro de digitação
VERSAO = ("texto compilado do Catálogo de Legislação Municipal da Prefeitura de São Paulo, com a redação anterior tachada "
          "onde a fonte a mantém; a fonte declara que não substitui o original publicado no Diário Oficial da Cidade")
ORIGEM = 'versao_texto: "texto compilado do Catálogo de Legislação Municipal'  # marca dos arquivos deste coletor
SEM_DATA_DE_GRAVACAO = re.compile(r"(?m)^baixado_em: .*$")
REGRA = ("scripts/baixar_legislacao_sp.py: o anexo sem transcrição fiel, ou ausente da página, não retém o ato; as demais "
         "travas valem")
REGRA_DA_IMAGEM = "scripts/baixar_legislacao_sp.py: a imagem no corpo não retém o ato; as demais travas valem"
MOTIVOS = {
    "anexo_em_arquivo_sem_transcricao":
        "Anexo do ato em arquivo (PDF com página escaneada, imagem ou camada textual insuficiente, ou arquivo que não é "
        "PDF) sem transcrição fiel: o arquivo traz o texto do ato e identifica o anexo, sem o conteúdo dele.",
    "suplemento_ausente_na_transcricao":
        "O ato remete a anexo próprio que a página do Catálogo de Legislação Municipal não traz no texto nem em arquivo.",
    "conteudo_visual_sem_transcricao":
        "Página da fonte com imagem no corpo do ato (tabela, figura ou mapa): o arquivo traz o texto sem ela.",
}
IMAGENS_SEM_CONTEUDO = {
    "f4ed4c21431e224cd9201b294af28d957ab8d6ed7c797f2561cb2e4d70a5a08c": "logotipo do SEI no selo da assinatura eletrônica",
}
MESES = ["", "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
         "novembro", "dezembro"]
# o que `comum.html_para_md` representa no Markdown; outra marcação (lista numerada, pré-formatado) retém o ato
TAGS_FIEIS = frozenset("p br a span strong b em i u del s strike table tbody thead tfoot tr td th caption colgroup col "
                       "div ul li h1 h2 h3 h4 h5 h6 blockquote font center big small hr".split())
MES_PARECIDO = 0.75  # semelhança mínima entre o mês mal digitado e o do título
SOBRESCRITO = str.maketrans("0123456789oa", "⁰¹²³⁴⁵⁶⁷⁸⁹ºª")

RESULTADO = re.compile(r'<div class="bx-resultado">\s*<a href="/(?:leis/)?([^"/]+)">\s*<h4>(.*?)</h4>(.*?)</ul>\s*</div>', re.S)
CAMPO = re.compile(r'<td class="nameMeta">(.*?)</td>\s*<td>(.*?)</td>', re.S)
CORPO = re.compile(r'<div class="col s12 customStyle">(.*?)<div class="bx-mensagem', re.S)
EMENTA = re.compile(r'<div class="col s12 push-s0 bx-ementa customStyle">(.*?)</div>', re.S)
TITULO_PAGINA = re.compile(r'<div class="bx-leis">.*?<h4>(.*?)</h4>', re.S)
DETALHE = re.compile(r'href="(/[^"]+/detalhe/[0-9a-f]+)"')
SECAO_ANEXOS = re.compile(r'<div id="anexos"[^>]*>(.*?)</div>', re.S)
LINK = re.compile(r'<a\b[^>]*?href="([^"]+)"[^>]*>(.*?)</a>', re.S)
NA_LINHA = re.compile(r"</?(?:a|span|b|strong|i|em|u|del|s|strike|font|big|small|sup|sub)\b[^>]*>", re.I)
INICIO_DE_BLOCO = re.compile(r"<(?:p|li|td|th|div|h[1-6])\b[^>]*>", re.I)
TITULO_CATALOGO = re.compile(r"(?P<tipo>\D+?) N[º°] (?P<numero>[\d.]+(?:-[A-Z])?) de (?P<dia>\d{1,2}) de (?P<mes>\S+) de (?P<ano>\d{4})")
# a fonte às vezes come a primeira letra ("ecreto nº"), parte o número ("63. 152"), cola o mês ("NOVEMBRODE") e parte ("D E 2025"), dobra ("DE DE 2024") ou omite ("2 fevereiro") a preposição
EPIGRAFE = re.compile(r"\b(?P<tipo>D?ECRETO(?:[- ]LEI)?|LEI(?: COMPLEMENTAR)?)\s+N[\s.º°oª]*(?:DE\s+)?(?P<numero>\d[\d.]*(?:(?<=\.)\s\d{3}\b)?(?:-[A-Z])?)\s*[,.–—-]?\s*"
                      r"(?:D ?E\s+)?(?P<dia>\d{1,2})\s*[º°oª.]*\s*(?:D ?E\s+){0,2}(?P<mes>[A-ZÇ0]{4,9})\s*(?:D ?E\s+){0,2}(?P<ano>\d\.?\d{3,4})\b",
                      re.I)
ARTIGO = re.compile(r"\bArt(?:igo|s?\.)\s*(?:\d|[úu]nico)", re.I)
FECHO = re.compile(r"S[ãa]o Paulo, (?:aos? |em )?\d{1,2}[º°o]? de|aos? \d{1,2}[º°o]? (?:dias? )?de|\bPublicad[oa] n[oa]", re.I)
ORIGINAL_ASSINADO = re.compile(r"original\s+assinado\s+n[º°o.]*\s*$", re.I)
SO_O_NUMERO = re.compile(r"(?:documento\s+)?(?:anexos?\s*)?(?:n[º°o.]*\s*)?", re.I)


class Retido(Exception):
    """O ato não entra no acervo: o motivo vai para _falhas.jsonl."""


# ------------------------------------------------------------------------------------------------------------ texto
def texto(trecho):
    """Texto corrido de um trecho de HTML, sem marcação, com os espaços juntados. A marcação dentro da linha sai sem deixar
    espaço ("<a>2007</a>, para"); a de bloco separa."""
    plano = html_mod.unescape(re.sub(r"<[^>]+>", " ", NA_LINHA.sub("", trecho))).replace("\xa0", " ")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", plano)).strip()


FECHO_DATADO = re.compile(r"\baos?\s+(?P<dia>\d{1,2})\s*[º°o]?\s+de\s+(?P<mes>[A-ZÇ]{4,9})\s+de\s+(?P<ano>\d\.?\d{3})\s*,\s*\d+\s*º?\s+da\s+funda", re.I)


def numero_do_mes(nome):
    plano = "".join(c for c in unicodedata.normalize("NFD", nome.lower()) if unicodedata.category(c) != "Mn")
    for i, mes in enumerate(MESES):
        if mes and mes.replace("ç", "c") == plano:
            return i
    return None


def data_de(m):
    """Data de um casamento com os grupos dia, mes e ano; None quando não é data de calendário."""
    mes = numero_do_mes(m["mes"])
    try:
        return dt.date(int(m["ano"].replace(".", "")), mes, int(m["dia"])) if mes else None
    except ValueError:
        return None


def data_br(valor):
    """"04/03/2026" -> date; None quando o campo está vazio ou não é data."""
    m = re.search(r"(\d{2})/(\d{2})/(\d{4})", valor or "")
    try:
        return dt.date(int(m[3]), int(m[2]), int(m[1])) if m else None
    except ValueError:
        return None


def por_extenso(data):
    return f"{data.day}{'º' if data.day == 1 else ''} de {MESES[data.month]} de {data.year}"


def com_pontos(numero):
    """"18583" -> "18.583"; o sufixo de letra ("123-A") fica como está."""
    m = re.fullmatch(r"(\d+)(.*)", numero)
    return f"{int(m[1]):,}".replace(",", ".") + m[2]


def so_letras(texto_plano):
    """Só as letras e os algarismos, na ordem: a régua que confere se a conversão perdeu ou trocou texto."""
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFC", texto_plano))


# ---------------------------------------------------------------------------------------------------------- listagem
def itens_da_busca(pagina):
    """Os atos de uma página de resultados: [{slug, titulo, situacao}]."""
    inicio = pagina.find('id="resultados"')
    if inicio < 0:
        raise RuntimeError("página de busca sem a lista de resultados: o layout do portal mudou")
    bloco = pagina[inicio:pagina.find('class="pagination"', inicio)]
    itens = []
    for slug, titulo, resto in RESULTADO.findall(bloco):
        campos = {texto(a): b for a, b in CAMPO.findall(resto)}
        situacoes = [texto(p) for p in re.findall(r"<p>(.*?)</p>", campos.get("Situação", ""), re.S)]
        itens.append({"slug": slug, "titulo": texto(titulo), "situacao": "; ".join(s for s in situacoes if s)})
    if not itens and "Nenhum resultado encontrado" not in bloco:
        raise RuntimeError("página de busca sem resultado e sem o aviso de lista vazia: o layout do portal mudou")
    return itens


def paginas_da_busca(pagina):
    m = re.search(r"Página \d+ de (\d+)", pagina)
    return int(m.group(1)) if m else 1


def url_da_busca(tipo, de, ate, n):
    consulta = urllib.parse.urlencode({"tipo[]": TIPOS[tipo], "ano-inicial": f"{de:%d/%m/%Y}", "ano-final": f"{ate:%d/%m/%Y}"})
    return f"{BASE}/busca{'' if n == 1 else f'/pg/{n}'}?{consulta}"


def listar_periodo(ler, tipo, de, ate):
    """Os atos publicados de `de` a `ate`, por slug. Com repetição entre páginas (sinal de que outro ato foi pulado), o
    período é relido em metades; num só dia não há mais o que dividir, e vale a união de três leituras."""
    primeira = ler(url_da_busca(tipo, de, ate, 1))
    total = paginas_da_busca(primeira)
    linhas = itens_da_busca(primeira)
    for n in range(2, total + 1):
        linhas += itens_da_busca(ler(url_da_busca(tipo, de, ate, n)))
    achados = {i["slug"]: i for i in linhas}
    if len(linhas) not in range((total - 1) * POR_PAGINA, total * POR_PAGINA + 1):
        raise RuntimeError(f"{tipo} de {de} a {ate}: {total} páginas com {len(linhas)} linhas")
    if len(achados) == len(linhas):
        return achados
    if de == ate:
        for _ in range(2):
            for n in range(1, total + 1):
                achados.update((i["slug"], i) for i in itens_da_busca(ler(url_da_busca(tipo, de, ate, n))))
        return achados
    meio = de + (ate - de) // 2
    return {**achados, **listar_periodo(ler, tipo, de, meio), **listar_periodo(ler, tipo, meio + dt.timedelta(days=1), ate)}


def listar_ano(ler, tipo, ano):
    achados = {}
    for mes in range(1, 13):
        de = dt.date(ano, mes, 1)
        if de > dt.date.today():
            break
        achados.update(listar_periodo(ler, tipo, de, dt.date(ano, mes, calendar.monthrange(ano, mes)[1])))
    return list(achados.values())


def fora_da_listagem(numeros):
    """(números que faltam entre o menor e o maior, sequências longas demais para serem falta)."""
    faltam, longas = [], []
    ordem = sorted(set(numeros))
    for a, b in zip(ordem, ordem[1:]):
        if b - a - 1 > SEGUIDOS:
            longas.append((a + 1, b - 1))
        else:
            faltam += range(a + 1, b)
    return faltam, longas


def url_do_numero(tipo, numero):
    """A busca por número só acha o ato com o ponto do milhar ("65.763")."""
    return f"{BASE}/busca?" + urllib.parse.urlencode({"nr_lei": com_pontos(str(numero)), "tipo[]": TIPOS[tipo]})


def numero_do_titulo(tipo, titulo):
    """O número do título do catálogo, quando ele é desse tipo e não traz letra; senão, None."""
    m = TITULO_CATALOGO.fullmatch(titulo)
    numero = m["numero"].replace(".", "") if m and m["tipo"].strip().upper() == TIPOS[tipo] else ""
    return int(numero) if numero.isdigit() else None


# ---------------------------------------------------------------------------------------------------- página do ato
def ler_titulo(titulo):
    """O título do catálogo em (tipo, número sem pontos, data); Retido quando não tem essa forma."""
    m = TITULO_CATALOGO.fullmatch(titulo)
    data = data_de(m) if m else None
    if not data:
        raise Retido(f"título do catálogo fora da forma esperada: {titulo!r}")
    return m["tipo"].strip().upper(), m["numero"].replace(".", ""), data


def ler_detalhe(pagina):
    """Campos da página "Detalhes da Norma"."""
    campos = {texto(a): texto(b) for a, b in CAMPO.findall(pagina)}
    if "Data de publicação" not in campos:
        raise RuntimeError("página de detalhes sem a data de publicação: o layout do portal mudou")
    return campos


def imagens_do_corpo(corpo):
    """(corpo sem as imagens, identificação das que têm conteúdo próprio: SHA-256 e tamanho, ou o endereço)."""
    imagens = []

    def tirar(m):
        achado = re.search(r"""\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)')""", m.group(0), re.I)
        src = html_mod.unescape((achado.group(1) or achado.group(2) or "") if achado else "").strip()
        dados = re.fullmatch(r"data:([^;,]*);base64,(.*)", src, re.S | re.I)
        if dados:
            try:
                bruto = base64.b64decode(re.sub(r"\s+", "", dados.group(2)), validate=True)
            except (binascii.Error, ValueError) as e:
                raise Retido(f"imagem ilegível no corpo do ato: {e}") from e
            sha = hashlib.sha256(bruto).hexdigest()
            if sha not in IMAGENS_SEM_CONTEUDO:
                imagens.append({"bytes": len(bruto), "formato": dados.group(1), "sha256": sha})
        elif src:
            imagens.append({"url": urllib.parse.urljoin(BASE, src)})
        else:
            raise Retido("imagem sem endereço no corpo do ato")
        return ""

    return re.sub(r"<img\b[^>]*>", tirar, corpo, flags=re.I), imagens


def conferir_marcacao(corpo):
    """Retém o ato cuja marcação a conversão não representa."""
    fora = sorted({t.lower() for t in re.findall(r"<([a-zA-Z][a-zA-Z0-9:]*)", corpo)} - TAGS_FIEIS)
    if fora:
        raise Retido("marcação não representada na conversão: " + ", ".join(fora))
    for tag in ("del", "s", "strike"):
        if len(re.findall(rf"<{tag}\b", corpo, re.I)) != len(re.findall(rf"</{tag}\s*>", corpo, re.I)):
            raise Retido("tachado sem fechamento na página")


def sem_sobrescrito(corpo):
    """<sup>2</sup> -> ², <sup>o</sup> -> º; o que não tem forma em texto fica com a marcação, e retém o ato."""
    def trocar(m):
        conteudo = texto(m.group(1))
        return conteudo.translate(SOBRESCRITO) if re.fullmatch(r"\d+|[oa]", conteudo) else m.group(0)
    return re.sub(r"<sup\b[^>]*>(.*?)</sup>", trocar, corpo, flags=re.S | re.I)


def converter(corpo):
    """HTML do corpo -> Markdown, conferindo que nenhuma letra ou algarismo se perdeu."""
    corpo = sem_sobrescrito(re.sub(r"<!--.*?-->", "", corpo, flags=re.S))
    corpo = re.sub(r"<(/?)(?:article|section|main)\b[^>]*>", r"<\1div>", corpo, flags=re.I)  # só agrupam blocos
    conferir_marcacao(corpo)
    try:
        md = html_para_md(corpo).strip()
    except ValueError as e:
        raise Retido(f"conversão do corpo: {e}") from e
    if so_letras(texto(corpo)) != so_letras(texto(md)):
        raise Retido("conversão do corpo: o texto do Markdown difere do texto da página")
    return re.sub(r"\n{3,}", "\n\n", md)


def data_do_ato(tipo, numero, data_titulo, plano, detalhe):
    """(data da epígrafe, observação ou None). Retém o ato quando a epígrafe não é a dele."""
    m = EPIGRAFE.search(plano[:400])
    if not m:
        raise Retido("epígrafe não reconhecida no início do texto")
    lido = re.sub(r"[.\s]", "", m["numero"]).upper()
    especie = re.sub(r"^ECRETO", "DECRETO", m["tipo"].upper().replace("-", " "))
    if especie != tipo:
        raise Retido(f"epígrafe não reconhecida no início do texto; o primeiro ato citado é {m.group(0)!r}")
    if lido != numero:
        raise Retido(f"epígrafe de outro ato: {m.group(0)!r} na página de {tipo} {numero}")
    data = data_de(m)
    if not data:
        # mês mal digitado ("23 de juhlo de 2026"): vale a data do título do catálogo, quando o dia e o ano são os mesmos
        mesmo_dia = (int(m["dia"]), int(m["ano"].replace(".", ""))) == (data_titulo.day, data_titulo.year)
        parecido = difflib.SequenceMatcher(None, m["mes"].lower(), MESES[data_titulo.month]).ratio() >= MES_PARECIDO
        fecho = FECHO_DATADO.search(plano)
        if (int(m["dia"]), numero_do_mes(m["mes"])) == (data_titulo.day, data_titulo.month) and fecho and data_de(fecho) == data_titulo:
            return data_titulo, (f"a epígrafe traz o ano como {m['ano']!r}; a data deste arquivo é a do título do catálogo e do fecho, "
                                 "com o mesmo dia e mês")
        if numero_do_mes(m["mes"]) or not (mesmo_dia and parecido):
            raise Retido(f"data inválida na epígrafe: {m.group(0)!r}")
        return data_titulo, (f"a epígrafe traz o mês como {m['mes']!r}; a data deste arquivo é a do título do catálogo, "
                             "com o mesmo dia e ano")
    if data == data_titulo:
        return data, None
    publicacao = data_br(detalhe.get("Data de publicação"))
    if not publicacao or not 0 <= (publicacao - data).days <= DIAS_ATE_A_PUBLICACAO:
        fecho = FECHO_DATADO.search(plano)
        if fecho and data_de(fecho) == data and (data.day, data.month) == (data_titulo.day, data_titulo.month):
            # o catálogo troca o ano (Decreto 63.416, de 21 de maio de 2024, sob 2023)
            return data, f"o catálogo dá a este ato a data {data_titulo:%d/%m/%Y}; a data deste arquivo é a da epígrafe e do fecho, {data:%d/%m/%Y}"
        raise Retido(f"a data da epígrafe ({data}) difere da do catálogo ({data_titulo}) e da publicação ({publicacao})")
    return data, (f"o catálogo intitula este ato com a data {data_titulo:%d/%m/%Y}; a data deste arquivo é a da epígrafe, "
                  f"e a publicação é de {publicacao:%d/%m/%Y}")


def nome_do_arquivo(href):
    return urllib.parse.unquote(urllib.parse.urlsplit(href).path.rsplit("/", 1)[-1])


def antes_da_ligacao(corpo, posicao):
    """(texto do mesmo bloco antes da ligação, texto do bloco anterior que não está vazio)."""
    blocos = [texto(b) for b in INICIO_DE_BLOCO.split(corpo[:posicao])]
    return blocos[-1], next((b for b in reversed(blocos[:-1]) if b), "")


def anexos_da_pagina(pagina, corpo, slug):
    """Anexos do ato, na ordem da página: [{url, rotulo, nome, riscado}], sem repetição.

    Vêm das ligações do corpo para documentos do Diário Oficial ("Anexo nº 161503676") ou para arquivo do próprio ato no
    portal, e da seção "Anexos" (arquivos do portal). O documento original assinado não é anexo."""
    anexos = collections.OrderedDict()

    def acrescentar(href, rotulo, nome=None, riscado=False):
        url = urllib.parse.urljoin(BASE, html_mod.unescape(href).strip())
        if urllib.parse.urlsplit(url).hostname in (HOST, HOST_DOC):
            url = re.sub(r"^http:", "https:", url)
        anexos.setdefault(url, {"url": url, "rotulo": rotulo.strip(" -–:"), "nome": nome or nome_do_arquivo(url), "riscado": riscado})

    for link in LINK.finditer(corpo):
        href = html_mod.unescape(link.group(1))
        if HOST_DOC in href and "md_epubli_visualizar" in href:
            antes, anterior = antes_da_ligacao(corpo, link.start())
            if not ORIGINAL_ASSINADO.search(antes):
                acrescentar(href, anterior if SO_O_NUMERO.fullmatch(antes) else antes,
                            f"documento nº {texto(link.group(2))} do Diário Oficial da Cidade")
        elif f"/{slug}/anexo/" in href:
            acrescentar(href, texto(link.group(2)))
    secao = SECAO_ANEXOS.search(pagina)
    for item in re.findall(r"<li\b[^>]*>(.*?)</li>", secao.group(1) if secao else "", re.S):
        for href, rotulo in LINK.findall(item):
            acrescentar(href, re.sub(r"\s*\([\d.,]+ [KM]?B\)$", "", texto(rotulo)), riscado="<del" in item)
    return list(anexos.values())


# ------------------------------------------------------------------------------------------------------------ anexos
def formato_do_arquivo(bruto):
    """ "PDF", ou o que o arquivo é pelos primeiros bytes: o nome nem sempre diz o formato."""
    if b"%PDF-" in bruto[:1024]:
        return "PDF"
    if bruto.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        return "documento do Office 97-2003"
    if bruto.startswith(b"PK\x03\x04"):
        return "documento em ZIP do Office ou do LibreOffice"
    if bruto.startswith(b"{\\rtf"):
        return "documento RTF"
    for assinatura, nome in ((b"\xff\xd8\xff", "JPEG"), (b"\x89PNG\r\n\x1a\n", "PNG"), (b"II*\x00", "TIFF"),
                             (b"MM\x00*", "TIFF"), (b"GIF8", "GIF")):
        if bruto.startswith(assinatura):
            return "imagem " + nome
    if bruto[:1024].lstrip()[:1] == b"<":
        return "página HTML"
    return "de formato não reconhecido"


def transcrever(bruto):
    """(camada textual do PDF em Markdown, None), ou (None, por que não dá transcrição fiel)."""
    formato = formato_do_arquivo(bruto)
    if formato != "PDF":
        return None, f"o arquivo é {formato}, não PDF"
    try:
        conferir_visuais_pdf(bruto)  # qualquer imagem (quadro escaneado, mapa, brasão) pede conferência visual
        transcricao, _ = extrair_camada_textual(bruto)
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        return None, str(e).split(":")[0][:120]
    return (None, "camada textual com NUL") if "\x00" in transcricao else (transcricao.rstrip("\n"), None)


def secoes_de_anexos(anexos, baixar):
    """(seções em Markdown, transcritos, pendentes) dos anexos do ato; `baixar(url)` devolve (status, bytes)."""
    secoes, transcritos, pendentes, feitos = [], [], [], {}
    for a in anexos:
        status, bruto = baixar(a["url"])
        if status != 200 or not bruto:
            raise Retido(f"anexo não entregue pela fonte (HTTP {status}, {len(bruto or b'')} bytes): {a['nome']}")
        sha = hashlib.sha256(bruto).hexdigest()
        conteudo, razao = transcrever(bruto)
        rotulo = a["rotulo"] if a["rotulo"] and a["rotulo"] != a["nome"] else "arquivo anexo"
        if a["riscado"]:
            rotulo = f"~~{rotulo}~~ (tachado na fonte)"
        identidade = a["nome"] if a["nome"].startswith("documento nº") else f"arquivo `{a['nome']}` do Catálogo de Legislação Municipal"
        cabeca = f"## Anexo da fonte: {rotulo}\n\n{identidade[0].upper()}{identidade[1:]} (SHA-256 `{sha}`)"
        if razao:
            secoes.append(f"{cabeca}, sem transcrição neste arquivo: {razao}.")
            pendentes.append({"nome": a["nome"], "url": a["url"], "sha256": sha, "bytes": len(bruto), "motivo": razao})
        elif sha in feitos:  # o portal guarda cópia do documento do Diário Oficial
            secoes.append(f"{cabeca}: o mesmo arquivo, byte a byte, do {feitos[sha]}, transcrito acima.")
            transcritos.append(f"{a['nome']} (sha256 {sha})")
        else:
            secoes.append(f"{cabeca}.\n\n{conteudo}")
            transcritos.append(f"{a['nome']} (sha256 {sha})")
            feitos[sha] = identidade
    return secoes, transcritos, pendentes


# --------------------------------------------------------------------------------------------------------- montagem
ANEXO_DE_OUTRO_ATO = re.compile(r"\b(?:a[oa]|d[oa])\s+(?:referid|citad|mencionad)[oa]\s+(?:decreto|lei)\b", re.I)


def vigencia(situacao):
    """`revogada` só é true com a revogação total declarada; nas demais situações a fonte não afirma a vigência."""
    return bool(re.fullmatch(r"REVOGAD[OA](?:\(A\))?", situacao.strip().upper())) or None


def sem_redacao_citada(md):
    """O texto sem os trechos entre aspas que abrem parágrafo, a redação que o ato dá a outro: ali, "Anexo V deste decreto" é o
    anexo do ato alterado. Aspas sem par ficam no texto."""
    partes, fim = [], 0
    for abre in re.finditer(r"(?m)^[ *_>]*“", md):
        if abre.start() < fim:
            continue
        nivel = 0
        for aspa in re.finditer("[“”]", md[abre.end() - 1:]):
            nivel += 1 if aspa.group() == "“" else -1
            if not nivel:
                partes.append(md[fim:abre.start()])
                fim = abre.end() - 1 + aspa.end()
                break
    return "".join(partes) + md[fim:]


def remissoes_a_anexo_ausente(md):
    if not remissoes_sem_representacao(md):
        return []
    return [r for r in remissoes_sem_representacao(sem_redacao_citada(md)) if not ANEXO_DE_OUTRO_ATO.search(r)]


def montar(item, pagina, sha_pagina, detalhe, baixar, hoje):
    """O arquivo do ato: {caminho, conteudo, pendencia}. Levanta Retido com o motivo quando ele não entra."""
    tipo, numero, data_titulo = ler_titulo(item["titulo"])
    achado = TITULO_PAGINA.search(pagina)
    if not achado:
        raise RuntimeError(f"página sem o ato {item['slug']}: conteúdo inexistente ou layout novo")
    if texto(achado.group(1)).upper() != item["titulo"].upper():
        raise Retido(f"título da página ({texto(achado.group(1))}) difere do da listagem ({item['titulo']})")
    achado = CORPO.search(pagina)
    if not achado:
        raise RuntimeError(f"página sem o corpo do ato {item['slug']}: layout novo")
    corpo = achado.group(1)
    plano = texto(corpo)
    if len(plano) < 80:
        raise Retido("página sem o texto do ato (só a ementa)")
    data, observacao = data_do_ato(tipo, numero, data_titulo, plano, detalhe)
    corpo, imagens = imagens_do_corpo(corpo)
    md = converter(corpo)
    if not ARTIGO.search(plano) and not FECHO.search(plano):
        raise Retido("texto sem artigo nem fecho reconhecível")
    secoes, transcritos, pendentes = secoes_de_anexos(anexos_da_pagina(pagina, corpo, item["slug"]), baixar)
    estado, evidencia = None, None
    if pendentes:
        estado, evidencia = "anexo_em_arquivo_sem_transcricao", {"anexos": pendentes}
    elif not secoes:
        remissoes = remissoes_a_anexo_ausente(md)
        if remissoes:
            estado, evidencia = "suplemento_ausente_na_transcricao", {"remissoes": [re.sub(r"\s+", " ", r) for r in remissoes[:3]]}
    if imagens:
        estado, evidencia = estado or "conteudo_visual_sem_transcricao", {**(evidencia or {}), "imagens": imagens}

    pasta, tipo_canonico = canonico(tipo)
    rotulo = tipo.capitalize()
    titulo = f"{rotulo} nº {com_pontos(numero)}, de {por_extenso(data)}"
    texto_final = "\n\n".join([md] + secoes)
    publicacao = data_br(detalhe.get("Data de publicação"))
    if publicacao and not 0 <= (publicacao - data).days <= DIAS_DE_PUBLICACAO_POSSIVEL:
        aviso = f"o catálogo dá a publicação em {publicacao:%d/%m/%Y}, que não pode ser a deste ato, e o arquivo fica sem data_publicacao"
        observacao, publicacao = f"{observacao}; {aviso}" if observacao else aviso, None
    ementa = EMENTA.search(pagina)
    meta = [("titulo", titulo), ("tipo", tipo_canonico), ("tipo_na_fonte", tipo), ("numero", numero), ("data", data.isoformat()),
            ("municipio", MUNICIPIO), ("uf", UF), ("codigo_ibge", CODIGO_IBGE), ("ementa", texto(ementa.group(1)) if ementa else "")]
    if item["situacao"]:  # o catálogo deixa alguns atos sem a situação
        meta.append(("situacao", item["situacao"]))
    meta.append(("versao_texto", VERSAO))
    if detalhe.get("Fonte"):
        meta.append(("publicacao", re.sub(r"\s+,", ",", detalhe["Fonte"])))
    if publicacao:
        meta.append(("data_publicacao", publicacao.isoformat()))
    if observacao:
        meta.append(("observacao_fonte", observacao))
    if transcritos:
        meta.append(("anexos_transcritos", f"{len(transcritos)} em PDF, pela camada textual: " + "; ".join(transcritos)))
    if pendentes:
        meta.append(("anexos_nao_transcritos", f"{len(pendentes)} sem transcrição neste arquivo: " + "; ".join(
            f"{p['nome']} (sha256 {p['sha256']}; {p['motivo']})" for p in pendentes)))
    if imagens:
        n = len(imagens)
        meta.append(("imagens_nao_transcritas", f"{n} {'imagem' if n == 1 else 'imagens'} no corpo do ato na página da fonte, sem "
                     "transcrição neste arquivo: " + "; ".join(f"sha256 {i['sha256']}" if "sha256" in i else i["url"] for i in imagens)))
    meta += [("fonte", f"{BASE}/{item['slug']}"), ("sha256_fonte", sha_pagina),
             ("sha256_texto", hashlib.sha256(texto_final.encode("utf-8")).hexdigest()), ("baixado_em", hoje.isoformat())]
    revogada = vigencia(item["situacao"])
    linhas = ["---"] + [f"{k}: {yaml_str(v)}" for k, v in meta] + [f"revogada: {'true' if revogada else 'null'}", "---", "", f"# {titulo}", ""]
    caminho = Path("municipais/SP/sao-paulo") / pasta / str(data.year) / f"{rotulo.lower()}-{numero.lower()}-{data.year}.md"
    pendencia = None
    if estado:
        pendencia = {"path": caminho.as_posix(), "fonte": f"{BASE}/{item['slug']}", "sha256_html": sha_pagina, "estado": estado, **evidencia}
    return {"caminho": caminho, "conteudo": "\n".join(linhas) + "\n" + texto_final + "\n", "pendencia": pendencia}


# ----------------------------------------------------------------------------------------------------- rede e cache
class Fonte:
    """Leitura com cache em disco; `so_cache` não faz nenhuma requisição."""

    def __init__(self, rps=0.5, so_cache=False):
        self.so_cache = so_cache
        self.redes = {HOST: Rede(rps=rps, headers={"User-Agent": AGENTE}),
                      HOST_DOC: Rede(rps=min(rps, RPS_DOC), headers={"User-Agent": AGENTE})}

    def conferir_robots(self):
        for host, caminhos in CAMINHOS.items():
            st, bruto, _ = self.redes[host].get(f"https://{host}/robots.txt")
            vedados = vedados_pelo_robots(bruto.decode("utf-8", "replace"), caminhos) if st == 200 else []
            if vedados:
                raise RuntimeError(f"o robots.txt de {host} veda {vedados}: coleta interrompida")

    def buscar(self, url):
        """(status, bytes) direto da rede. Os espaços do nome do arquivo vão escapados, como a fonte espera."""
        partes = urllib.parse.urlsplit(url)
        if partes.hostname not in self.redes:
            raise Retido(f"anexo em endereço não coletado: {partes.hostname}")
        limpa = urllib.parse.urlunsplit(partes._replace(path=urllib.parse.quote(urllib.parse.unquote(partes.path))))
        st, bruto, _ = self.redes[partes.hostname].get(limpa, timeout=300)
        return st, bruto

    def pagina(self, url):
        """Página de listagem: sempre da rede."""
        st, bruto = self.buscar(url)
        if st != 200:
            raise RuntimeError(f"HTTP {st}: {url}")
        return bruto.decode("utf-8", "replace")

    def guardada(self, url, destino, marca):
        """Bytes de uma página, do cache em disco (gzip) ou da rede. Só vai para o cache a que traz `marca`: o portal
        responde 200, com uma página genérica, ao endereço que não existe."""
        if destino.exists():
            return gzip.decompress(destino.read_bytes())
        if self.so_cache:
            raise FileNotFoundError(f"fora do cache: {url}")
        st, bruto = self.buscar(url)
        if st != 200 or marca.encode("utf-8") not in bruto:
            raise RuntimeError(f"HTTP {st}, {len(bruto)} bytes, sem o conteúdo esperado: {url}")
        escrever(destino, gzip.compress(bruto, mtime=0))
        return bruto

    def anexo(self, url):
        """(status, bytes) de um anexo; o arquivo entregue fica em anexos/<SHA-256 do endereço>."""
        destino = FONTE / "anexos" / hashlib.sha256(url.encode("utf-8")).hexdigest()
        if destino.exists():
            return 200, destino.read_bytes()
        if self.so_cache:
            raise FileNotFoundError(f"fora do cache: {url}")
        st, bruto = self.buscar(url)
        if st == 200 and bruto:
            escrever(destino, bruto)
        return st, bruto


def escrever(caminho, dados):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_bytes(dados if isinstance(dados, bytes) else dados.encode("utf-8"))
    temporario.replace(caminho)


def ler_jsonl(caminho):
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()] if caminho.exists() else []


def gravar_jsonl(caminho, registros, chave):
    if registros or caminho.exists():
        escrever(caminho, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in sorted(registros, key=chave)))


# ------------------------------------------------------------------------------------------------------------ coleta
def cabecalho_gravado(caminho):
    with caminho.open(encoding="utf-8") as f:
        return f.read(8192).split("\n---\n", 1)[0]


def fontes_gravadas():
    """Endereço da fonte -> caminho, dos atos de São Paulo já no acervo (por qualquer coletor)."""
    achados = {}
    for p in DESTINO.glob("*/*/*.md"):
        m = re.search(r'^fonte: "([^"]+)"', cabecalho_gravado(p), re.M)
        if m:
            achados[m.group(1)] = p
    return achados


def processar(fonte, item, gravadas, regravar, hoje):
    """Grava o ato e devolve (estado, caminho relativo, pendência ou None). O arquivo de outro coletor não é refeito."""
    url = f"{BASE}/{item['slug']}"
    ja = gravadas.get(url)
    if ja and (not regravar or ORIGEM not in cabecalho_gravado(ja)):
        return "pulado", ja.relative_to(RAIZ).as_posix(), None
    bruto = fonte.guardada(url, FONTE / "paginas" / f"{item['slug']}.html.gz", 'class="bx-leis"')
    pagina = bruto.decode("utf-8", "replace")
    ligacao = DETALHE.search(pagina)
    if not ligacao:
        raise RuntimeError(f"página sem a ligação para os detalhes: {url}")
    detalhe = fonte.guardada(BASE + ligacao.group(1), FONTE / "detalhes" / f"{item['slug']}.html.gz", "Data de publicação")
    ato = montar(item, pagina, hashlib.sha256(bruto).hexdigest(), ler_detalhe(detalhe.decode("utf-8", "replace")), fonte.anexo, hoje)
    destino, relativo = RAIZ / ato["caminho"], ato["caminho"].as_posix()
    if ja and ja != destino:
        raise RuntimeError(f"o ato mudaria de {ja.relative_to(RAIZ)} para {relativo}: resolver à mão")
    if destino.exists():
        if not ja:
            raise Retido(f"outro ato já ocupa {relativo}: mesmo tipo, número e ano em dois endereços")
        # quando só a data da gravação mudaria, o arquivo fica como está
        atual = destino.read_text(encoding="utf-8")
        if SEM_DATA_DE_GRAVACAO.sub("", atual) == SEM_DATA_DE_GRAVACAO.sub("", ato["conteudo"]):
            return "igual", relativo, ato["pendencia"]
    escrever(destino, ato["conteudo"])
    return "regravado" if ja else "novo", relativo, ato["pendencia"]


def coletar(fonte, itens, regravar, hoje=None):
    """Processa os atos e atualiza _falhas.jsonl e _anexos_pendentes.jsonl só no que eles dizem respeito a esses atos."""
    hoje = hoje or dt.date.today()
    gravadas, contagem = fontes_gravadas(), collections.Counter()
    falhas = {f["fonte"]: f for f in ler_jsonl(FALHAS)}
    pendentes = {p["path"]: p for p in ler_jsonl(PENDENTES)}
    inicio = time.time()
    for n, item in enumerate(itens, 1):
        url = f"{BASE}/{item['slug']}"
        try:
            estado, caminho, pendencia = processar(fonte, item, gravadas, regravar, hoje)
            falhas.pop(url, None)
            if estado != "pulado":
                pendentes.pop(caminho, None)
            if pendencia:
                pendentes[caminho] = pendencia
        except Retido as e:
            estado = "retido"
            falhas[url] = {"fonte": url, "titulo": item["titulo"], "situacao": item["situacao"], "motivo": str(e)}
        except Exception as e:  # rede, layout novo: não é retenção do ato, e a próxima execução tenta de novo
            estado = "erro"
            print(f"[erro] {item['slug']}: {e}", flush=True)
        contagem[estado] += 1
        if n % 50 == 0 or n == len(itens):
            gravar_jsonl(FALHAS, falhas.values(), chave=lambda f: f["fonte"])
            gravar_jsonl(PENDENTES, pendentes.values(), chave=lambda p: p["path"])
            resta = (len(itens) - n) * (time.time() - inicio) / n / 60
            print(f"[sp] {n}/{len(itens)} {dict(contagem)} ~{resta:.0f} min restantes", flush=True)
    return contagem


# ------------------------------------------------------------------------------------------ registro de pendências
def registrar_pendencias(hoje=None):
    """Refaz, no registro de pendências de integralidade, as entradas deste coletor a partir do manifesto e dos arquivos.
    As entradas das outras frentes não mudam. Devolve (novas, retiradas, total de São Paulo)."""
    hoje = hoje or dt.date.today()
    manifesto = "municipais/SP/sao-paulo/_anexos_pendentes.jsonl"
    bruto = REGISTRO.read_bytes()
    dados = json.loads(bruto)
    if (json.dumps(dados, ensure_ascii=False, indent=2) + "\n").encode("utf-8") != bruto:
        raise SystemExit("o registro não tem a formatação esperada (indent=2, ensure_ascii=False, quebra no fim)")
    linhas = {p["path"]: p for p in ler_jsonl(PENDENTES) if (RAIZ / p["path"]).exists()}
    sha_manifesto = hashlib.sha256(PENDENTES.read_bytes()).hexdigest() if PENDENTES.exists() else ""
    anteriores = {i["path"]: i for i in dados["pendentes"]
                  if isinstance(i["evidencia"], dict) and i["evidencia"].get("manifesto") == manifesto}

    def entrada(caminho):
        p = linhas[caminho]
        antiga = anteriores.get(caminho)
        return {"path": caminho, "sha256_md": hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest(),
                "estado": p["estado"], "motivo": MOTIVOS[p["estado"]],
                "evidencia": {"manifesto": manifesto, "sha256_manifesto": sha_manifesto, "fonte": p["fonte"],
                              "sha256_fonte": p["sha256_html"],
                              "regra": REGRA_DA_IMAGEM if p["estado"] == "conteudo_visual_sem_transcricao" else REGRA,
                              "detectado_por": antiga["evidencia"]["detectado_por"] if antiga else
                              f"coleta por scripts/baixar_legislacao_sp.py, {hoje.isoformat()}",
                              "trecho": {k: p[k] for k in ("anexos", "remissoes", "imagens") if k in p}}}

    pendentes = [entrada(i["path"]) if i["path"] in anteriores else i for i in dados["pendentes"]
                 if i["path"] not in anteriores or i["path"] in linhas]
    novas = sorted(set(linhas) - set(anteriores))
    pendentes += [entrada(c) for c in novas]
    if len({i["path"] for i in pendentes}) != len(pendentes):
        raise SystemExit("caminho repetido no registro de pendências")
    dados["pendentes"] = pendentes
    escrever(REGISTRO, json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
    return len(novas), len(set(anteriores) - set(linhas)), len(linhas)


# ---------------------------------------------------------------------------------------------------------- comando
def anos(valor):
    """"2024-2026,1975" -> [2024, 2025, 2026, 1975]."""
    saida = []
    for parte in valor.split(","):
        de, _, ate = parte.partition("-")
        saida += range(int(de), int(ate or de) + 1)
    return saida


def indice_do_ano(fonte, tipo, ano, relistar):
    arquivo = INDICE / f"{tipo}-{ano}.json"
    if arquivo.exists() and not relistar:
        return json.loads(arquivo.read_text(encoding="utf-8"))["itens"]
    if fonte.so_cache:
        raise SystemExit(f"sem índice em cache de {tipo} {ano}")
    itens = listar_ano(fonte.pagina, tipo, ano)
    escrever(arquivo, json.dumps({"tipo": tipo, "ano": ano, "listado_em": dt.date.today().isoformat(), "itens": itens},
                                 ensure_ascii=False, indent=1))
    return itens


def completar_por_numero(fonte, tipo, itens):
    """Pede à busca por número o que falta entre os `itens` e guarda o achado no índice do ano do título, com a marca
    "por_numero". Devolve os itens achados."""
    faltam, longas = fora_da_listagem(n for n in (numero_do_titulo(tipo, i["titulo"]) for i in itens) if n is not None)
    for de, ate in longas:
        print(f"[sp] {tipo}: {de} a {ate} não pedidos ({ate - de + 1} seguidos fora da listagem)", flush=True)
    achados, sem_ato = [], []
    for numero in faltam:
        do_numero = [i for i in itens_da_busca(fonte.pagina(url_do_numero(tipo, numero))) if numero_do_titulo(tipo, i["titulo"]) == numero]
        if not do_numero:
            sem_ato.append(com_pontos(str(numero)))
        for item in do_numero:
            achados.append({**item, "por_numero": True})
            arquivo = INDICE / f"{tipo}-{TITULO_CATALOGO.fullmatch(item['titulo'])['ano']}.json"
            indice = json.loads(arquivo.read_text(encoding="utf-8")) if arquivo.exists() else None
            if indice and item["slug"] not in {i["slug"] for i in indice["itens"]}:
                indice["itens"].append(achados[-1])
                escrever(arquivo, json.dumps(indice, ensure_ascii=False, indent=1))
    print(f"[sp] {tipo}: {len(faltam)} números fora da listagem, {len(achados)} na busca por número"
          + (f"; sem ato no catálogo: {', '.join(sem_ato)}" if sem_ato else ""), flush=True)
    return achados


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tipos", default="lei,decreto", help="tipos separados por vírgula: " + ", ".join(TIPOS))
    p.add_argument("--anos", type=anos, default=[], help="anos de publicação: 2026, 2024-2026 ou 1975,1980")
    p.add_argument("--listar", action="store_true", help="só lista os atos e guarda o índice")
    p.add_argument("--relistar", action="store_true", help="refaz a listagem que já está em cache")
    p.add_argument("--buracos", action="store_true", help="pede por número o que falta na listagem dos anos dados")
    p.add_argument("--so-cache", action="store_true", help="lê só o que já está em disco")
    p.add_argument("--regravar", action="store_true", help="refaz os arquivos já gravados por este coletor")
    p.add_argument("--max", type=int, default=0, help="processa só os N primeiros atos")
    p.add_argument("--rps", type=float, default=0.5, help="requisições por segundo ao portal")
    p.add_argument("--registrar-pendencias", action="store_true", help="atualiza o registro de pendências e sai")
    a = p.parse_args()
    if a.registrar_pendencias:
        novas, retiradas, total = registrar_pendencias()
        print(f"registro: {novas} novas, {retiradas} retiradas, {total} de São Paulo")
        return 0
    tipos = [t.strip() for t in a.tipos.split(",") if t.strip()]
    if not a.anos or not tipos or set(tipos) - set(TIPOS):
        p.error("informe --anos e --tipos válidos")
    if a.buracos and a.so_cache:
        p.error("--buracos precisa da rede")
    fonte = Fonte(rps=a.rps, so_cache=a.so_cache)
    if not a.so_cache:
        fonte.conferir_robots()
    itens = []
    for ano in a.anos:
        for tipo in tipos:
            achados = indice_do_ano(fonte, tipo, ano, a.relistar)
            print(f"[sp] {tipo} {ano}: {len(achados)} atos no catálogo", flush=True)
            itens += achados
    if a.buracos:
        for tipo in tipos:
            ja = {i["slug"] for i in itens}
            itens += [i for i in completar_por_numero(fonte, tipo, itens) if i["slug"] not in ja]
    if a.listar:
        return 0
    contagem = coletar(fonte, itens[:a.max] if a.max else itens, a.regravar)
    print(f"[sp] FIM {dict(contagem)}", flush=True)
    return 1 if contagem["erro"] else 0


if __name__ == "__main__":
    sys.exit(main())
