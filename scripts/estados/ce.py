"""Ceará — BELT, Banco Eletrônico de Leis Temáticas da Assembleia Legislativa (belt.al.ce.gov.br).

O acervo é organizado por tema (Joomla/K2): percorre os itens pelo ID (index.php?option=com_k2&view=item&id=N) e classifica
pelo título. Texto: bloco itemFullText da página do item, com a redação revogada tachada; o PDF anexado à página é o mesmo
texto, e só ele o traz em duas leis (em outras quatro, a página só traz a lei como imagem ou só o título e a ementa, e o anexo
fica como pendência). As páginas ficam em `_fonte/respostas`, e os PDF usados,
em `_fonte/anexos`.

Número e data vêm do título, digitado à mão ("LEI N.º 13.810, DE 16.08.06 (D.O. DE 18.08.06)"). Onde ele e o fecho do texto
divergem, vale a data que cabe entre as das leis vizinhas; sem elas, a que antecede a publicação; em último caso, a do título.

  python3 -I scripts/estados/ce.py [ids]                # baixa o que falta
  python3 -I scripts/estados/ce.py --reler [--aplica]   # relê as páginas em cache dos atos publicados
"""
import bisect
import collections
import datetime as dt
import glob
import gzip
import hashlib
import html as htmllib
import os
import re
import statistics
import sys
import time
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdf_tachado  # noqa: E402
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, executar, gravar, yaml_str  # noqa: E402
from datas import mes_do_nome  # noqa: E402
from tachado import tachado_do_markdown  # noqa: E402

UF = "CE"
SITIO = "https://belt.al.ce.gov.br"
B = SITIO + "/index.php"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
ID_MAX = 13500
VALIDADE_DO_404 = 30 * 86400  # o item que não existia pode ser a próxima lei: a marca vence e a página é pedida de novo
TIPOS = [
    (r"^CONSTITUI", "constituicao", "Constituição Estadual", "ce"),
    (r"^EMENDA", "emendas-constitucionais", "Emenda Constitucional", "ec"),
    (r"^LEI (?:N\S+ )?COMPLEM", "leis-complementares", "Lei Complementar", "lc"),
    (r"^LEI DELEGADA", "leis-delegadas", "Lei Delegada", "ld"),
    (r"^DECRETO[- ]LEI", "decretos-lei", "Decreto-Lei", "dl"),
    (r"^LEI\b", "leis-ordinarias", "Lei Ordinária", "lei"),
]
RESPOSTAS = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas")
ARQUIVOS = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "anexos")
rede = Rede(rps=3, headers={"User-Agent": AGENTE})


# ------------------------------------------------------------------------------------------------------------- página
TITULO = re.compile(r'class="itemTitle">(.*?)(?:<a class="itemPrintLink|</h2>)', re.S)
TEXTO = re.compile(r'<div class="itemFullText">(.*?)</div>\s*<div class="clr"></div>\s*(?:<!-- Item extra fields -->|<div class="itemContentFooter">)', re.S)
AVISO = re.compile(r"\A(?:\**O texto desta Lei não substitui o publicado no Diário Oficial\.*\**\s*)+")  # da Casa, não do ato
PRE = re.compile(r"<(/?)pre\b[^>]*>", re.I)
LIDO = re.compile(r"\s*Lido \**\d+\** vezes.*\Z", re.S)  # rodapé da página, que a primeira coleta tomou por texto
ANEXOS = re.compile(r'<ul class="itemAttachments">(.*?)</ul>', re.S)
ANEXO = re.compile(r'<a title="([^"]*)" href="([^"]*)">')


def pagina(id_):
    """(estado HTTP, HTML do item) do cache ou do site."""
    arquivo = os.path.join(RESPOSTAS, f"{id_}.html.gz")
    if os.path.exists(arquivo):
        with gzip.open(arquivo, "rb") as f:
            return 200, decodificar(f.read(), "text/html; charset=utf-8")
    marca = os.path.join(RESPOSTAS, f"{id_}.404")
    if os.path.exists(marca) and time.time() - os.path.getmtime(marca) < VALIDADE_DO_404:
        return 404, ""
    st, bruto, ctype = rede.get(f"{B}?option=com_k2&view=item&id={id_}", timeout=180)
    if st != 200:
        return st, ""
    os.makedirs(RESPOSTAS, exist_ok=True)
    with open(arquivo + ".tmp", "wb") as f:
        f.write(gzip.compress(bruto, 6))
    os.replace(arquivo + ".tmp", arquivo)
    return st, decodificar(bruto, ctype)


def limpar(trecho):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", trecho)).split())


TITULO_DA_PAGINA = re.compile(r"<title>(.*?)</title>", re.S)
ANTES_DA_ESPECIE = re.compile(r"\A[\s\ufeff\u200b*()]+")  # marca invisível, "* LEI N. 9.694", "(LEI N° 13.481"
# o título perdeu a espécie, ou traz outra coisa no lugar dela; a epígrafe do texto e o nome do PDF dão a certa
ESPECIE_CONFERIDA = {"1450": ("", "LEI "), "4127": ("REVOGADA PELA ", ""), "8456": ("", "LEI "), "11356": ("", "LEI ")}


def sem_aviso(md):
    """O texto sem o aviso da Casa; o negrito que abre antes do aviso e continua depois dele fica."""
    m = AVISO.match(md)
    return ("**" if m[0].count("**") % 2 else "") + md[m.end() :] if m else md


def titulo_da(html, id_=""):
    """O título do item ou, quando ele está vazio, o da página."""
    m = TITULO.search(html)
    titulo = re.sub(r"\s*(?:tamanho da fonte.*|Destaque)$", "", limpar(m[1])) if m else ""
    if not titulo and (m := TITULO_DA_PAGINA.search(html)):
        titulo = limpar(m[1])
    titulo = ANTES_DA_ESPECIE.sub("", titulo)
    tira, poe = ESPECIE_CONFERIDA.get(str(id_), ("", ""))
    return poe + titulo[len(tira):] if titulo.startswith(tira) else titulo


def bloco(html, classe, fim_classes):
    i = html.find(f'class="{classe}')
    if i < 0:
        return ""
    i = html.find(">", i) + 1
    fins = [html.find(f'class="{c}', i) for c in fim_classes]
    fins = [f for f in fins if f > 0]
    fim = min(fins) if fins else len(html)
    return html[i:html.rfind("<div", i, fim) if html.rfind("<div", i, fim) > i else fim]


def ementa_da(html):
    ementa = limpar(bloco(html, "itemExtraFields", ["itemAttachments", "itemContentFooter", "itemLinks", "itemBottom"]))
    ementa = AVISO.sub("", re.sub(r"^Informações adicionais\s*\.?:?\s*", "", ementa))
    ementa = re.split(r"\s+Lido \d+ vezes|\s+O GOVERNADOR DO ESTADO DO CEARÁ\b", ementa)[0]  # o campo de duas leis traz a lei inteira
    titulo = titulo_da(html)
    return ementa[len(titulo) :].strip() if titulo and ementa.startswith(titulo + " ") else ementa


def texto_da(html):
    m = TEXTO.search(html)
    return m[1] if m else ""


def anexos_da(html):
    """[(nome, endereço)] dos arquivos anexados à página."""
    m = ANEXOS.search(html)
    return [(htmllib.unescape(nome), SITIO + htmllib.unescape(url)) for nome, url in (ANEXO.findall(m[1]) if m else [])]


def texto_do_anexo(id_, html):
    """(Markdown, endereço) do PDF anexado à página, com o riscado dele."""
    url, arquivo = anexos_da(html)[0][1], os.path.join(ARQUIVOS, f"{id_}.pdf")
    if not os.path.exists(arquivo):
        st, bruto, _ = rede.get(url, timeout=180)
        if st != 200 or not bruto.startswith(b"%PDF"):
            raise releitura.Retida(f"o anexo não é PDF (HTTP {st})")
        os.makedirs(ARQUIVOS, exist_ok=True)
        with open(arquivo + ".tmp", "wb") as f:
            f.write(bruto)
        os.replace(arquivo + ".tmp", arquivo)
    md = pdf_tachado.converter(pdf_tachado.estruturado(arquivo))
    return releitura.tachado_que_aparece(sem_aviso(re.sub(r"\A\**VOLTAR\**\s*", "", md))), url


def converter(texto):
    """HTML do texto -> Markdown conferido com a página; releitura.Retida quando não sai fiel."""
    texto = PRE.sub(r"<\1p>", texto.replace("\f", " "))  # a quebra de página do Word; o <pre> da fonte é parágrafo
    return sem_aviso(releitura.converter(releitura.enumerar(texto), diagramacao=True))


def tipo_de(titulo):
    return next(((p, n, pre) for rx, p, n, pre in TIPOS if re.match(rx, titulo.upper())), None)


# ---------------------------------------------------------------------------------------------------- número e datas
NUMERO = re.compile(r"(?:LEI|EMENDA|COMPLEM\w*|CONSTITU\w*|LEGISLATIVO)\b[\s.,]*(?:N[úu]mero|N[.\s]*)?[ºª°o.\s]*"
                    r"(\d{1,2}(?:\s?[.,]\s?|\s)\d{3}(?!\d)|\d+)(?:\s?-\s?([A-Z])\b)?", re.I)
DIA = r"(?<!\d)(\d{1,2})\s*\.?\s*[ºª°o]?\s*"
EXTENSO = re.compile(DIA + r"\.?\s*,?\s*(?:[DN]E)?\s*([A-ZÇÃ]{3,12}?)\.?,?\s*(?:DE)?\.?\s*(\d{4})(?!\d)", re.I)
NUMERICA = re.compile(DIA + r"[./,\s-]\s*(?:DE\s+)?(\d{1,2})\s*[./,\s-]\s*(?:0\d\.(?=\d\d\b))?(\d{4}|\d{2})(?!\d)", re.I)  # "20.03.06.20", de 2020
DIARIO = re.compile(r"\(?\s*(?:Republicad[oa]\s+(?:no\s+)?)?(?:D\s?\.?\s?O\b\.?|Di[áa]rio Oficial)|\(", re.I)
FECHO = re.compile(r"(?:Fortaleza|PAL[ÁA]CIO|PA[ÇC]O)[^\n]{0,160}?(?<!\d)(\d{1,2})\s*[ºª°o.]*\s*(?:dias?)?\s*(?:do m[êe]s)?\s*(?:de)?\s+"
                   r"([A-Za-zçÇãÃ]{4,9})\s*,?\s*(?:do ano)?\s*(?:de)?\s+(\d{1,2}\.?\d{3})(?!\d)", re.I)
# o título repete o número de outra lei ou erra o da sua, conferido com a data e com as leis vizinhas, que pulam este
# (o 534 traz no título a Lei 11.229, de 16.09.86, e no texto a 11.187, de 09.06.86, que falta entre o 533 e o 535)
NUMERO_CONFERIDO = {"534": "11.187", "6291": "13.404", "9720": "10.445"}


def iso(ano, mes, dia):
    try:
        return dt.date(ano, mes, dia).isoformat() if 1835 <= ano <= dt.date.today().year else ""
    except ValueError:
        return ""


def datas_de(trecho):
    """As datas de um trecho, na ordem, por extenso ou em algarismos (o ano de dois vira 19xx ou 20xx)."""
    achadas = []
    for m in EXTENSO.finditer(trecho):
        mes = mes_do_nome(m[2], True)
        if mes and (data := iso(int(m[3]), mes, int(m[1]))):
            achadas.append((m.start(), data))
    for m in NUMERICA.finditer(trecho):
        ano = int(m[3])
        if len(m[3]) == 2:
            ano += 2000 if ano <= dt.date.today().year % 100 else 1900
        if data := iso(ano, int(m[2]), int(m[1])):
            achadas.append((m.start(), data))
    return [data for _, data in sorted(achadas)]


def ler_titulo(titulo):
    """(número, letra, data do ato, data do Diário Oficial) do título."""
    m = NUMERO.search(titulo)
    resto = titulo[m.end() :] if m else titulo
    corte = DIARIO.search(resto)
    do_ato, do_diario = (resto[: corte.start()], resto[corte.start() :]) if corte else (resto, "")
    ato, diario = datas_de(do_ato), datas_de(do_diario)
    return re.sub(r"\D", "", m[1]) if m else "", (m[2] or "").upper() if m else "", ato[0] if ato else "", diario[-1] if diario else ""


def data_do_fecho(corpo):
    """A última data de "PALÁCIO DA ABOLIÇÃO, ... em Fortaleza, aos 14 de maio de 1981"."""
    ultima = ""
    for m in FECHO.finditer(re.sub(r"[*~\\_]", "", corpo)):
        mes = mes_do_nome(m[2], True)
        ultima = mes and iso(int(m[3].replace(".", "")), mes, int(m[1])) or ultima
    return ultima


def dias(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def decidir(atos):
    """{id: data} dos atos (dicionários com id, pasta, numero, titulo, ato, diario e fecho); ver a regra no começo do arquivo."""
    certas = collections.defaultdict(dict)
    for a in atos:
        if a["ato"] and a["ato"] == a["fecho"] and a["numero"]:
            certas[a["pasta"]].setdefault(int(a["numero"]), dt.date.fromisoformat(a["ato"]).toordinal())
    ordem = {pasta: sorted(v) for pasta, v in certas.items()}

    def vizinhas(a, quantas, alcance):
        numeros, n = ordem.get(a["pasta"], []), int(a["numero"] or 0)
        i, j = bisect.bisect_left(numeros, n), bisect.bisect_right(numeros, n)
        return ([certas[a["pasta"]][k] for k in numeros[max(0, i - quantas) : i] if n - k <= alcance],
                [certas[a["pasta"]][k] for k in numeros[j : j + quantas] if k - n <= alcance])

    def escolher(a, cabe):
        ato, fecho = cabe(a["ato"]), cabe(a["fecho"])
        return a["ato"] if ato and not fecho else a["fecho"] if fecho and not ato else ""

    saida = {}
    for a in atos:
        if not (a["ato"] and a["fecho"] and a["ato"] != a["fecho"]):
            saida[a["id"]] = a["ato"] or a["fecho"]
            continue
        antes, depois = vizinhas(a, 3, 8)
        data = ""
        if antes and depois and max(antes) <= min(depois):
            data = escolher(a, lambda d: max(antes) <= dt.date.fromisoformat(d).toordinal() <= min(depois))
        if not data and a["diario"]:
            data = escolher(a, lambda d: 0 <= dias(d, a["diario"]) <= 150)
            if data == a["fecho"] and re.search("republicad", a["titulo"], re.I):
                data = ""
        if not data:
            antes, depois = vizinhas(a, 6, 60)
            data = escolher(a, lambda d: (not antes or dt.date.fromisoformat(d).toordinal() >= statistics.median(antes) - 25)
                            and (not depois or dt.date.fromisoformat(d).toordinal() <= statistics.median(depois) + 25))
        saida[a["id"]] = data or a["ato"]
    return saida


def por_extenso(numero, letra=""):
    return (f"{int(numero):,}".replace(",", ".") if len(numero) > 3 else numero) + (f"-{letra}" if letra else "")


def no_titulo(data, titulo):
    """Se o título traz como data do ato, antes do Diário Oficial, a data em algarismos ("10.10.2022", "03.06.20"), mesmo quando a
    leitura dele deu outra."""
    ano, mes, dia = data.split("-")
    m = NUMERO.search(titulo)
    resto = titulo[m.end() :] if m else titulo
    do_ato = resto[: corte.start()] if (corte := DIARIO.search(resto)) else resto
    return bool(re.search(rf"(?<!\d)0?{int(dia)}[./-]0?{int(mes)}[./-](?:{ano}|{ano[2:]})(?!\d)", do_ato))


def observacao(a, data, numero):
    """O que o título da fonte diz de diferente do cabeçalho, e o fecho do texto que diverge da data escolhida."""
    partes = []
    if a["id"] in NUMERO_CONFERIDO:
        partes.append(f"O título da fonte traz o nº {por_extenso(a.get('numero_do_titulo', a['numero']))}; o texto, a data e as leis "
                      f"vizinhas dão {numero}.")
    if a["ato"] and data and a["ato"] != data and not no_titulo(data, a["titulo"]):
        partes.append(f"O título da fonte traz a data {a['ato']}; o fecho do texto dá {data}.")
    elif a.get("fecho") and data and data == a["ato"] and a["fecho"] != data:
        partes.append(f"O fecho do texto traz a data {a['fecho']}; vale a do título, {data}.")
    return " ".join(partes)


# ------------------------------------------------------------------------------------------------------------- coleta
def ids_publicados():
    return {m[1]: p for p in glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "*", "*", "*.md")) if (m := re.search(r"-id(\d+)\.md$", p))}


def arquivo_do_ato(pasta, prefixo, numero, data, id_):
    ano = data[:4] or "sem-ano"
    return caminhos(UF, pasta, ano, f"{prefixo}-{re.sub(r'[^0-9]', '', numero) or 'sn'}-{ano}-id{id_}")


def letras(markdown):
    """O texto sem marcas, acentos, espaços e pontuação, para comparar dois itens da mesma lei."""
    texto = htmllib.unescape(re.sub(r"<[^>]+>", " ", LIDO.sub("", re.sub(r"\A# [^\n]*\n", "", markdown))))
    sem_acento = unicodedata.normalize("NFD", texto.casefold())
    return re.sub(r"[\W_]+", "", "".join(c for c in sem_acento if not unicodedata.combining(c)))


def item_irmao(id_, pasta, prefixo, numero, data, corpo):
    """O item já publicado com a mesma espécie, número, data e texto, e pelo menos o mesmo tachado: a fonte traz centenas de leis em
    dois ou três itens."""
    nosso, riscado = letras(corpo), letras(tachado_do_markdown(corpo))
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, pasta, "*", f"{prefixo}-{re.sub('[^0-9]', '', numero) or 'sn'}-*-id*.md"))):
        outro = re.search(r"-id(\d+)\.md$", caminho)[1]
        with open(caminho, encoding="utf-8") as f:
            cabecalho, _, dele = releitura.cabecalho_e_corpo(f.read())
        if outro != str(id_) and campo(cabecalho, "data") == data and nosso in letras(dele) and riscado in letras(tachado_do_markdown(dele)):
            return outro
    return ""


def processar(id_):
    st, html = pagina(id_)
    if st == 404:
        return "inexistente", None
    if st != 200:
        return "sem_texto", {"id": id_, "http": st}
    titulo = titulo_da(html, id_)
    tipo = tipo_de(titulo)
    if not tipo:
        return "fora_escopo", None
    pasta, nome, prefixo = tipo
    texto, do_anexo, arquivo = texto_da(html), str(id_) in TEXTO_DO_ANEXO, ""
    try:
        corpo, arquivo = texto_do_anexo(id_, html) if do_anexo else (converter(texto), "")
    except releitura.Retida as e:
        return "sem_texto", {"id": id_, "titulo": titulo, "motivo": str(e)}
    do_titulo, letra, do_ato, diario = ler_titulo(titulo)
    n = re.sub(r"\D", "", NUMERO_CONFERIDO.get(str(id_), "")) or do_titulo
    ato = {"id": str(id_), "pasta": pasta, "numero": n, "numero_do_titulo": do_titulo, "titulo": titulo, "ato": do_ato, "diario": diario, "fecho": data_do_fecho(corpo)}
    data = decidir([ato])[ato["id"]]
    numero = NUMERO_CONFERIDO.get(str(id_)) or (por_extenso(n, letra) if n else "")
    if irmao := item_irmao(id_, pasta, prefixo, numero, data, corpo):
        return "sem_texto", {"id": id_, "titulo": titulo, "motivo": f"repete o ato do item {irmao}"}
    md, fonte = arquivo_do_ato(pasta, prefixo, n, data, id_)
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", nome),
        ("numero", numero),
        ("data", data),
        ("ementa", ementa_da(html)),
        ("versao_texto", "PDF anexo à página do BELT (Assembleia Legislativa), que não traz o texto" if do_anexo else
         "texto do BELT (Assembleia Legislativa)"),
        ("fonte", f"{B}?option=com_k2&view=item&id={id_}"),
    ]
    if arquivo:
        meta.append(("arquivo", arquivo))
    if nota := observacao(ato, data, numero):
        meta.append(("observacao_fonte", nota))
    gravar(md, fonte, texto, meta, f"# {titulo}\n\n{corpo}\n")
    return "ok", None


# ---------------------------------------------------------------------------------------------------------- releitura
PENDENTES = os.path.join(RAIZ_ESTADUAIS, UF, "_anexos_pendentes.jsonl")
MOTIVOS = {
    "pagina_em_imagem_sem_transcricao": "A página da fonte não traz o texto do ato, que está no arquivo anexo a ela, sem transcrição.",
    "anexo_em_arquivo_sem_transcricao": "A página da fonte liga a arquivo com anexo do ato, que não é transcrito.",
    "conteudo_visual_sem_transcricao": "Página da fonte com imagem no corpo do ato (tabela, figura ou mapa): o arquivo traz o texto sem ela.",
    "ausencia_confirmada_na_fonte_textual_por_aviso_explicito":
        "A página da fonte avisa que o anexo, ou o resto da lei, está no arquivo anexo a ela ou no Diário Oficial, sem transcrição: o "
        "arquivo traz só o que a página traz.",
    "suplemento_ausente_na_transcricao": "A página da fonte termina no título de um anexo, sem o conteúdo dele: o arquivo também.",
    "texto_cortado_na_fonte": "A página da fonte corta o texto do ato antes do fim; o resto só está no arquivo anexo a ela, quando há, sem "
                              "transcrição.",
}
# imagens vazias ou só com um traço, que o Word gera ao exportar a página
LEIAUTE = {
    "leis77/10091_arquivos/image001.gif", "leis77/10115_arquivos/image001.gif", "leis77/10144_arquivos/image001.gif",
    "leis77/10145_arquivos/image001.gif", "leis77/10145_arquivos/image002.gif", "leis78/10181_arquivos/image001.gif",
    "leis78/10181_arquivos/image002.gif", "leis78/10210_arquivos/image001.gif", "leis78/10237_arquivos/image001.gif",
    "leis79/10302_arquivos/image001.gif", "leis79/10363_arquivos/image001.gif", "leis79/10374_arquivos/image001.gif",
    "leis80/10376_arquivos/image001.gif", "leis80/10379_arquivos/image001.gif", "leis80/10380_arquivos/image001.gif",
    "leis80/10381_arquivos/image002.gif", "leis80/10416_arquivos/image001.gif", "leis80/10463_arquivos/image001.gif",
    "leis81/10509_arquivos/image001.gif", "leis81/10554_arquivos/image001.gif", "leis82/10627_arquivos/image001.gif",
    "leis82/10627_arquivos/image002.gif",
}
ENDERECO = re.compile(r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
ENLACE = re.compile(r"<a\b([^>]*)>(.*?)</a>", re.S | re.I)
# o arquivo da Assembleia ou o Diário Oficial; a Constituição e suas emendas (const_e) são citadas no preâmbulo, não anexas
ARQUIVO = re.compile(r"(?:al\.ce\.gov\.br/(?!.*/const_e/)|seplag\.ce\.gov\.br/).*\.(?:pdf|docx?|xlsx?|zip|rar|jpe?g|png)$", re.I)
# "A LEI ESTÁ COMO IMAGEM. PARA VISUALIZÁ-LA, ACESSE O ARQUIVO EM ANEXO."; 6361 e 6409 só trazem título e ementa
SO_IMAGEM = {"9648", "9649", "6361", "6409"}
# a página avisa que o anexo, ou o resto da lei, está no PDF anexo, no Diário ou num enlace ("Obs.: Ver anexo no arquivo em PDF")
AVISO_DE_ANEXO = re.compile(
    r"ANEXOS?\b[^.!]{0,60}\b(?:PDF|ARQUIVO)|ARQUIVO EM ANEXO|VER CONTINUA|Links? para ver|N[ÃA]O ABRE?M?\b[^.!]{0,30}ANEXO|"
    r"ANEXOS?[^.!]{0,30}N[ÃA]O ABR|FALTAM? (?:OS? )?ANEXO|Volumes[^.]{0,40}site|Obs\.?\s*:\s*(?:ver|conferir)\b[^!]{0,40}?"
    r"(?:anexo|PDF|link)|imagem[^.]{0,40}arquivo (?:em )?PDF|Lei completa\b", re.I)
# a página termina no título de um anexo, sem o conteúdo dele, e sem aviso (conferido à vista)
ANEXO_VAZIO = {
    "730", "1704", "1905", "1949", "2326", "2490", "3166", "3356", "4780", "5433", "5853", "6037", "6958", "7288", "7884", "7963",
    "8007", "8100", "8155", "8308", "8481", "8687", "10013", "10960", "11074", "11384", "11405", "11408", "11756",
}
# a página corta o texto no meio (o bloco do texto fecha ali); o PDF anexo, quando há, traz a lei inteira
CORTADA = {"2362", "2522", "3543", "3546", "4609", "4705", "4723"}
TEXTO_DO_ANEXO = {"6163", "6269"}  # a página não traz o texto, que vem do PDF anexo a ela
NOME_DE_ANEXO = re.compile(r"anexo", re.I)


def endereco(marca):
    m = ENDERECO.search(marca)
    return htmllib.unescape(next(x for x in m.groups() if x is not None)).strip() if m else ""


def imagens(texto):
    saida = []
    for marca in releitura.IMAGEM.findall(texto):
        src = endereco(marca)
        if src.startswith("data:"):
            src = f"{src.partition(',')[0]}, sha256 {hashlib.sha256(src.encode()).hexdigest()}"
        elif src.startswith("file:"):
            src = "imagem que a página não publica (endereço no computador de quem a fez)"
        elif src.startswith("/"):
            src = SITIO + src
        if src.partition("/legislacao5/")[2] not in LEIAUTE:
            saida.append(src or "imagem sem endereço na página")
    return list(dict.fromkeys(saida))


def pendencias(id_, html, texto):
    """O que a página liga, anexa ou mostra e o arquivo não traz: {estado, anexos, imagens}, ou vazio."""
    texto = releitura.COMENTARIO.sub("", texto)
    ligados = {}
    for atributos, miolo in ENLACE.findall(texto):
        url = endereco(atributos)
        if ARQUIVO.search(url):
            ligados.setdefault(url, limpar(miolo) or "arquivo")
    anexados = anexos_da(html)
    so_imagem = id_ in SO_IMAGEM or id_ not in TEXTO_DO_ANEXO and not re.sub(r"<[^>]*>|&nbsp;|\s", "", texto)
    aviso = AVISO_DE_ANEXO.search(limpar(texto))
    for nome, url in anexados:
        if so_imagem or aviso or id_ in CORTADA or NOME_DE_ANEXO.search(nome):  # os demais são o próprio texto da página em PDF
            ligados.setdefault(url, nome)
    vistas = imagens(texto)
    if not ligados and not vistas and not aviso and id_ not in ANEXO_VAZIO | CORTADA:
        return {}
    saida = {"estado": "pagina_em_imagem_sem_transcricao" if so_imagem and ligados else
             "texto_cortado_na_fonte" if id_ in CORTADA else
             "ausencia_confirmada_na_fonte_textual_por_aviso_explicito" if aviso else
             "anexo_em_arquivo_sem_transcricao" if ligados else
             "suplemento_ausente_na_transcricao" if id_ in ANEXO_VAZIO else "conteudo_visual_sem_transcricao"}
    if aviso:
        saida["aviso"] = aviso[0]
    if ligados:
        saida["anexos"] = [{"nome": nome, "url": url} for url, nome in ligados.items()]
    if vistas:
        saida["imagens"] = vistas
    return saida


def ler_publicados():
    """Os atos publicados com a página em cache, já lidos: o que o cabeçalho, o texto e as pendências precisam."""
    for id_, caminho in sorted(ids_publicados().items(), key=lambda x: int(x[0])):
        arquivo = os.path.join(RESPOSTAS, f"{id_}.html.gz")
        if not os.path.exists(arquivo):
            print(f"[{UF}] {os.path.relpath(caminho, RAIZ_ESTADUAIS)}: sem página", flush=True)
            continue
        html = pagina(id_)[1]
        with open(caminho, encoding="utf-8") as f:
            cabecalho, titulo, corpo = releitura.cabecalho_e_corpo(f.read())
        sem_rodape = LIDO.sub("", corpo)
        na_pagina, texto = titulo_da(html, id_), texto_da(html)
        pasta, nome, prefixo = tipo_de(na_pagina) or ("", "", "")
        n, letra, do_ato, diario = ler_titulo(na_pagina)
        do_titulo, n = n, re.sub(r"\D", "", NUMERO_CONFERIDO.get(id_, "")) or n
        try:
            novo = sem_rodape if id_ in TEXTO_DO_ANEXO else converter(texto)
        except releitura.Retida as e:
            novo, situacao = sem_rodape, f"retida: {e}"
        else:
            situacao = releitura.comparar(sem_rodape, novo)
        corpo = sem_rodape
        yield {"id": id_, "caminho": caminho, "cabecalho": cabecalho, "corpo": corpo, "rodape": corpo != sem_rodape, "titulo": na_pagina,
               "numero_do_titulo": do_titulo, "h1": titulo, "pasta": pasta, "nome": nome,
               "prefixo": prefixo, "numero": n, "letra": letra, "ato": do_ato, "diario": diario, "fecho": data_do_fecho(novo), "novo": novo,
               "situacao": situacao, "ementa": ementa_da(html), "pendente": pendencias(id_, html, texto),
               "sha256_html": hashlib.sha256(html.encode()).hexdigest()}


def campo(cabecalho, chave):
    m = re.search(rf'^{chave}: "?(.*?)"?$', cabecalho, re.M)
    return m[1] if m else ""


def com_campos(cabecalho, campos):
    """O cabeçalho com os campos novos no lugar dos gravados; o que não havia entra no fim."""
    linhas = cabecalho.split("\n")
    for chave, valor in campos.items():
        linha = f"{chave}: {valor}" if chave == "data" and valor else f"{chave}: {yaml_str(valor)}"
        onde = next((k for k, ln in enumerate(linhas) if ln.startswith(chave + ":")), None)
        if onde is None:
            linhas.append(linha)
        else:
            linhas[onde] = linha
    return "\n".join(linhas)


def reler(aplicar):
    hoje, conta, pendentes, raiz = dt.date.today().isoformat(), collections.Counter(), [], os.path.dirname(RAIZ_ESTADUAIS)
    atos = list(ler_publicados())
    datas = decidir(atos)
    for a in atos:
        data = datas[a["id"]] or campo(a["cabecalho"], "data")
        gravado = campo(a["cabecalho"], "numero")
        numero = NUMERO_CONFERIDO.get(a["id"]) or (
            por_extenso(a["numero"], a["letra"]) if a["numero"] and (a["letra"] or a["numero"] != re.sub(r"\D", "", gravado) or gravado.endswith(".")
                                                       or gravado != por_extenso(a["numero"]) and "." not in gravado) else gravado)
        campos = {"titulo": a["titulo"]} if a["titulo"] and a["titulo"] != campo(a["cabecalho"], "titulo").replace('\\"', '"') else {}
        if a["nome"] and a["nome"] != campo(a["cabecalho"], "tipo"):
            campos["tipo"] = a["nome"]
        if numero != gravado:
            campos["numero"] = numero
        if data != campo(a["cabecalho"], "data"):
            campos["data"] = data
        if a["ementa"] and a["ementa"] != campo(a["cabecalho"], "ementa").replace('\\"', '"'):
            campos["ementa"] = a["ementa"]
        nota, retirar = observacao(a, data, numero), ()
        if nota != campo(a["cabecalho"], "observacao_fonte").replace('\\"', '"'):
            if nota:
                campos["observacao_fonte"] = nota
            else:  # a nota antiga dizia o que o título não diz
                retirar = ("observacao_fonte",)
        caminho = arquivo_do_ato(a["pasta"], a["prefixo"], numero, data, a["id"])[0] if a["pasta"] else a["caminho"]
        situacao = a["situacao"]
        for chave in (*campos, *retirar):
            conta["muda " + chave] += 1
        conta["muda de lugar"] += caminho != a["caminho"]
        conta["a página não traz o que o arquivo tem" if situacao.startswith("a página") else situacao] += 1
        if situacao.startswith(("a página", "retida")):
            print(f"[{UF}] {os.path.relpath(a['caminho'], raiz)}: {situacao}", flush=True)
        # "mesmo texto": a marcação nova (tabela, negrito, parágrafo) é a da página, conferida letra a letra; o rodapé do site sai
        com_texto = (situacao != "igual" or a["rodape"]) and not situacao.startswith(("a página", "retida"))
        if com_texto or campos or retirar or caminho != a["caminho"]:
            cabecalho = com_campos(a["cabecalho"], campos)
            titulo = f"# {a['titulo']}" if "titulo" in campos else a["h1"]
            texto = f"---\n{releitura.novo_cabecalho(cabecalho, [], hoje, retirar)}\n---\n{titulo}\n\n{a['novo'] if com_texto else a['corpo']}\n"
            if aplicar:
                os.makedirs(os.path.dirname(caminho), exist_ok=True)
                if caminho != a["caminho"]:
                    os.replace(a["caminho"], caminho)
                with open(caminho + ".tmp", "w", encoding="utf-8") as f:
                    f.write(texto)
                os.replace(caminho + ".tmp", caminho)
        if a["pendente"]:
            pendentes.append({"path": os.path.relpath(caminho, raiz), "fonte": f"{B}?option=com_k2&view=item&id={a['id']}",
                              "sha256_html": a["sha256_html"], **a["pendente"]})
    print(f"[{UF}]", dict(conta), dict(collections.Counter(x["estado"] for x in pendentes)), flush=True)
    if aplicar:
        releitura.registrar(pendentes, PENDENTES, MOTIVOS, "scripts/estados/ce.py", hoje)


if __name__ == "__main__":
    if "--reler" in sys.argv:
        reler(aplicar="--aplica" in sys.argv)
        sys.exit()
    publicados = ids_publicados()
    ids = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [i for i in range(ID_MAX, 0, -1) if str(i) not in publicados]
    executar(UF, ids, processar, workers=3)
