"""Santa Catarina — Legislação SC (ALESC, leis.alesc.sc.gov.br).

Não há índice estruturado público: percorre os IDs de /ato-normativo/{id}. Desde outubro de 2026 essa página traz só a ficha do
catálogo (tipo, número e data no og:title, ementa, vigência e publicação), e o documento (Word convertido, com anotações de
alterações) vem num quadro, em /ato-normativo/{id}/documento. Antes, a própria página trazia o documento. De cerca de um quinto
dos atos, quase todos decretos da década de 1990, a ALESC só tem a ficha (data, publicação e ementa), sem o texto.
"""
import base64
import collections
import html as htmllib
import datetime as dt
import glob
import gzip
import hashlib
import os
import re
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, executar, gravar, html_para_md  # noqa: E402

UF = "SC"
BASE = "https://leis.alesc.sc.gov.br"
ID_MAX = 56000
# (regex do título, pasta, nome, prefixo) — a ordem importa
# Classificação pelo título, na ordem: o específico antes do geral, porque a primeira regra que
# casar vence. Os decretos do Executivo chegam com título "DEC-000120" — é a convenção de nome do
# arquivo Word de origem, e por isso escapavam de qualquer padrão que esperasse "DECRETO".
TIPOS = [
    (r"^CONSTITUI", "constituicao", "Constituição Estadual", "ce"),
    (r"^EMENDA", "emendas-constitucionais", "Emenda Constitucional", "ec"),
    (r"^LEI(?: N[º°])? COM\w*R", "leis-complementares", "Lei Complementar", "lc"),
    (r"^LEI DELEGADA", "leis-delegadas", "Lei Delegada", "ld"),
    (r"^LEI(?: I)? P\w{0,2}OMUL\w+", "leis-promulgadas", "Lei Promulgada", "leip"),
    (r"^DECRETO[- ]LEI", "decretos-lei", "Decreto-Lei", "dl"),
    (r"^DECRETO LEGISLATIVO", "decretos-legislativos", "Decreto Legislativo", "dlg"),
    (r"^DEC-\d", "decretos", "Decreto", "dec"),
    (r"^DECRETO\b", "decretos", "Decreto", "dec"),
    (r"^RES-\d", "resolucoes", "Resolução", "res"),
    (r"^RESOLU[ÇC][ÃA]O", "resolucoes", "Resolução", "res"),
    (r"^LEI\b", "leis-ordinarias", "Lei Ordinária", "lei"),
]
MESES = {m: i for i, m in enumerate(
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
MESES["marco"] = 3
MESES["agôsto"] = 8
# número da norma ("16.443", "8. 419", "4 998", "62-A"), sem o ano que venha depois da barra
NUMERO = r"(\d{1,3}(?:\s?\.\s?\d{3}|\s\d{3})+(?!\d)|\d+)(?:\s?-\s?([A-Z])\b|([A-Z])\b)?"
ORDINAL = r"[\Wºª0oO]{0,6}"  # o "º" do "Nº" vem também como "°", "o" ou "0"
EPIGRAFE = re.compile(
    r"^[\Wºª]*(?:LEI\s+DELEGADA|LEI(?:\s+I)?(?:\s+COM\w*R)?(?:\s+P\w{0,2}OMUL[GÇ]ADA|\s+\(PARTE PROMULGADA\))?|DECRETO(?:[- ]LEI|\s+LEGISLATIVO)?"
    r"|RESOLU[ÇC][ÃA]O(?:\s+[A-Z][A-Z/ -]{1,20}?)??|EMENDA\s+(?:CONSTITUCIONAL|À\s+CONSTITUIÇÃO))"
    r"[\Wºª]*(?:N" + ORDINAL + ")?" + NUMERO + r"(.*)$", re.I)
# decreto com a sigla da secretaria e a data antes do número ("DECRETO N/SEF – 28-08-75/n° 848") ou depois ("GE – 1.234 de 5-6-62")
SEPARADOR = r"\s*[°ºo]?\s*[-–—./]\s*"
SIGLA = re.compile(r"^\W*DECRETO\b[^\n]{0,30}?(?<!\d)(\d\d?)" + SEPARADOR + r"(\d\d?)" + SEPARADOR + r"((?:19)?\d\d)\s*[-–—/ .]\s*-?\s*(?:N"
                   + ORDINAL + r")?\s*" + NUMERO + r"\W*$", re.I)
SIGLA_DEPOIS = re.compile(r"^\W*DECRETO\b[^\d\n]{0,30}?(?:N" + ORDINAL + ")?" + NUMERO
                          + r"\s*,?\s*DE\s+(\d\d?)\s*[-./]\s*(\d\d?)\s*[-./]\s*((?:19)?\d\d)\W*$", re.I)
# dia com o 1 ou o 0 digitado como letra ("lº", "l0"), preposição colada ("2de", "de14") ou ausente ("12 julho")
DATA_EPIGRAFE = re.compile(r"(?<!\d)([\dlIO]{1,2})\s*[ºo°ª]?\s*,?\s*(?:d[eo])?\s*(" + "|".join(MESES) + r")\s*,?\s*(?:d[eo])?\s*,?\s*"
                           r"((?:1[89]|20)\d\d|l9\d\d|[12]\.\s?\d{3})(?!\d)", re.I)
DATA_EM_NUMEROS = re.compile(r"(?<!\d)(\d\d?)[-./](\d\d?)[-./](\d{4})(?!\d)")
FECHO = re.compile(r"(?:Florian[óo]polis|Pal[áa]cio|Sala das|Gabinete|Secretaria)[^\n]{0,120}?\b(\d\d?|1[ºo°])\s*[ºo°]?\s+de\s+("
                   + "|".join(MESES) + r")\s+de\s+((?:1[89]|20)\d\d|[12]\.\d{3})", re.I)
# título do catálogo da ALESC: "Lei nº 892, de 10 de agosto de 1953", "Lei nº 1285, de sem data", "DEC-001182 21/10/1975"
CATALOGO = re.compile(r'<meta property="og:title" content="([^"]*)"')
CATALOGO_NUMERICO = re.compile(r"^(?:DEC|RES)-0*(\d+)([A-Z]?)(?:\s+\d)?\s+(\d\d?)/(\d\d?)/(\d{4})$")
# ficha do decreto no catálogo da ALESC: origem, vigência, situação, publicação e ementa, sem o texto do ato
FICHA = re.compile(r"\bORIGEM\s+EXECUTIVO\.?\s*DEC-0*(\d+)([A-Z]?)(?:\s+\d)?\s+(\d\d?)/(\d\d?)/(\d{4})")
VERSAO_FICHA = "ficha do catálogo da ALESC, sem o texto do ato"
VERSAO_COMPILADA = "texto compilado da ALESC"  # do ato alterado, a página abre a versão compilada, no quadro /compilado
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
rede = Rede(rps=3, headers={"User-Agent": AGENTE})


def classificar(titulo):
    t = titulo.upper()
    for rx, pasta, nome, prefixo in TIPOS:
        if re.match(rx, t):
            return pasta, nome, prefixo
    return None


def iso(ano, mes, dia):
    """Data ISO, ou "" se não existe ou é futura. O ano vem com quatro algarismos ou com dois ("75" é 1975)."""
    ano = int(re.sub(r"\D", "", str(ano)))
    try:
        data = dt.date(ano + 1900 if ano < 100 else ano, int(mes), int(dia))
    except ValueError:
        return ""
    return data.isoformat() if data <= dt.date.today() else ""


def data_da_linha(linha):
    """Data por extenso ou em algarismos; "" se a linha não traz nenhuma."""
    m = DATA_EPIGRAFE.search(linha)
    if m:
        return iso(m[3].replace("l", "1"), MESES[m[2].lower()], re.sub("[lI]", "1", m[1]).replace("O", "0"))
    m = DATA_EM_NUMEROS.search(linha)
    return iso(m[3], m[2], m[1]) if m else ""


def ano_da_linha(resto):
    """Ano que segue a barra do número: "Nº 012/2023", "Nº 02/06"."""
    m = re.match(r"\s*/\s*((?:19|20)\d\d|\d\d)(?!\d)", resto)
    if not m:
        return ""
    if len(m[1]) == 4:
        return m[1]
    return f"{'20' if int(m[1]) <= dt.date.today().year % 100 else '19'}{m[1]}"


def limpar(linha):
    """Linha sem marcação, com o número que traz letra no lugar de algarismo ("Nº l.45l") corrigido."""
    linha = re.sub(r"[*\\#\u00ad]", "", linha).strip()
    letras = lambda m: m[1] + (m[2].translate(str.maketrans("lIO", "110")) if re.search(r"\d", m[2]) else m[2])  # noqa: E731
    return re.sub(r"\b(N[º°o.]*\s*)([\dlIO][\dlIO.]*)(?=[\s,])", letras, linha)


def epigrafe(corpo):
    """(número, sufixo, data ISO ou "", ano ou "") da epígrafe nas primeiras linhas do corpo, ou None."""
    linhas = [ln for ln in map(limpar, corpo.splitlines()) if ln][:8]
    if len(linhas) > 2 and re.fullmatch(r"(?:LEI|DECRETO)[A-Z ]*\s+N\W*", linhas[0], re.I):  # o número caiu para as linhas de baixo
        linhas[0] = " ".join(linhas[:3])
    for linha in linhas[:6]:
        m = SIGLA.match(linha)
        if m:
            return montar(m[4], m[5] or m[6], iso(m[3], m[2], m[1]))
        m = SIGLA_DEPOIS.match(linha)
        if m:
            return montar(m[1], m[2] or m[3], iso(m[6], m[5], m[4]))
        m = EPIGRAFE.match(linha)
        if m:
            return montar(m[1], m[2] or m[3], data_da_linha(m[4]), ano_da_linha(m[4]))
    return None


def montar(numero, sufixo, data, ano=""):
    return re.sub(r"\D", "", numero).lstrip("0") or "0", (sufixo or "").upper(), data, data[:4] or ano


def fecho(corpo):
    """Datas do fecho ("Florianópolis, 5 de junho de 1962"), na ordem do texto."""
    datas = [iso(m[3], MESES[m[2].lower()], re.sub(r"\D", "", m[1])) for m in FECHO.finditer(re.sub(r"[*\\\u00ad]", "", corpo))]
    return [d for d in datas if d]


def catalogo(html):
    """Título, tipo, número, sufixo e data do ato no catálogo da ALESC (og:title), ou {}."""
    m = CATALOGO.search(html)
    titulo = " ".join(htmllib.unescape(m[1]).split()) if m else ""
    tipo = classificar(titulo)
    if not tipo:
        return {}
    m = CATALOGO_NUMERICO.match(titulo)
    if m:
        return {"titulo": titulo, "tipo": tipo, "numero": m[1], "sufixo": m[2], "data": iso(m[5], m[4], m[3])}
    ep = epigrafe(titulo)
    return {"titulo": titulo, "tipo": tipo, "numero": ep[0] if ep else "", "sufixo": ep[1] if ep else "", "data": ep[2] if ep else ""}


def ficha(corpo):
    """Campos da ficha do catálogo ({} se o corpo não é ficha): numero, data, ementa, publicacao, data_publicacao, revogada."""
    plano = re.sub(r"\s+", " ", re.sub(r"[*\\]", "", corpo))
    m = FICHA.search(plano[:600])
    if not m:
        return {}
    campos = {"numero": m[1] + (f"-{m[2]}" if m[2] else ""), "data": iso(m[5], m[4], m[3])}
    pub = re.search(r"\bFONTE PUB\s+(.+?)\s*(?=\bEMENTA\b|$)", plano)
    if pub:
        campos["publicacao"] = pub[1].rstrip(" .")
        d = re.search(r"(\d\d?)/(\d\d?)/(\d{4})", pub[1])
        publicado = iso(d[3], d[2], d[1]) if d else ""
        if publicado and campos["data"] < "1890":  # ano trocado na digitação ("1198"): vale o da publicação
            campos["data"] = iso(publicado[:4], m[4], m[3])
        if publicado and campos["data"] and 0 <= int(publicado[:4]) - int(campos["data"][:4]) <= 1:
            campos["data_publicacao"] = publicado
    em = re.search(r"\bEMENTA\s+(.+?)\s*(?=\bOBSER|\bINDEXACA|\bCATALOGO|$)", plano)
    if em:
        campos["ementa"] = em[1]
    st = re.search(r"\bSTATUS\s+(VIGENTE|REVOGAD[AO])\b", plano)
    if st:
        campos["revogada"] = st[1] != "VIGENTE"
    return campos


def norma_revogada(html, cabeca):
    # "Versão consolidada / Revogado pelo Decreto: 2323/2014", logo abaixo da epígrafe dos decretos que a ALESC compilou.
    if re.search(r"^\s*VERS[ÃA]O (?:CONSOLIDADA|COMPILADA)\s*\n\s*REVOGAD[AO] PEL[AO]S?\b", cabeca, re.M):
        return True
    partes = re.split(r"\nFONTE\b", cabeca, maxsplit=1)
    notas = partes[0] if len(partes) > 1 else ""
    if re.search(r"(?m)^\s*(?:REVOGAD[AO] PARCIALMENTE|RESTABELECID[AO])\b", notas):
        return None
    if re.search(r'<(?:body|div)\b[^>]*(?:class|id)=["\'][^"\']*\blei-revogada\b', html, re.I):
        return True
    return True if re.search(r"(?m)^\s*(?:CONSOLIDADA E )?REVOGAD[AO] (?:PELAS?|PELOS?|INTEGRALMENTE|TOTALMENTE)\b", notas) else None


def informacoes(pagina):
    """O que o painel "Informações" da página do ato diz: ementa, publicacao e data_publicacao ({} na página antiga)."""
    def texto(trecho):
        return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", trecho)).split())

    painel = re.search(r'<div class="ato-dados">(.*?)</aside>', pagina, re.S)
    if not painel:
        return {}
    campos, m = {}, re.search(r'<p class="ato-dados-ementa">(.*?)</p>', painel[1], re.S)
    if m and texto(m[1]):
        campos["ementa"] = texto(m[1])
    linhas = {texto(a): b for a, b in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", painel[1], re.S)}
    publicacoes = [texto(x) for x in re.findall(r"<a\b[^>]*>(.*?)</a>", linhas.get("Publicação", ""), re.S)] or [texto(linhas.get("Publicação", ""))]
    m = re.search(r"\b(\d\d?)/(\d\d?)/(\d{4})\b", publicacoes[0])
    if m:
        campos["publicacao"] = "; ".join(publicacoes)
        campos["data_publicacao"] = iso(m[3], m[2], m[1])
    return campos


def por_extenso(data):
    ano, mes, dia = data.split("-")
    nomes = [m for m in MESES if m not in ("marco", "agôsto")]
    return f"{int(dia)}{'º' if int(dia) == 1 else ''} de {nomes[int(mes) - 1]} de {ano}"


def com_ponto(numero):
    """"1182" -> "1.182"; a letra do sufixo fica como está."""
    m = re.match(r"(\d+)(.*)", numero)
    return f"{int(m[1]):,}".replace(",", ".") + m[2] if m else numero


def cabecalho(html, corpo, titulo):
    """Título, tipo, número, data e ano do ato.

    Os metadados do documento do Word (dc:title, Numero, Emissao) são restos do modelo de que ele foi copiado e trazem com
    frequência o número e a data de outro ato: só servem de título, se conferem. Mandam o catálogo da ALESC (og:title) e o
    texto; quando a data dos dois difere, fica a que o fecho confirma. O catálogo que traz outro número é de outro ato.
    """
    cat, ep, linha = catalogo(html), epigrafe(corpo), primeira_linha(corpo)
    if cat and ep and cat["numero"] != ep[0] and ep[2] and not re.sub(r"\D", "", linha).startswith(cat["numero"]):
        cat = {}
    tipo = cat.get("tipo") or classificar(titulo) or classificar(linha)
    if not tipo:
        return None
    if tipo[0] == "leis-ordinarias" and (classificar(linha) or tipo)[0] == "leis-promulgadas":
        tipo = classificar(linha)  # a promulgada pela Assembleia tinha numeração própria: o catálogo às vezes a diz "Lei"
    numero = cat.get("numero") or (ep[0] if ep else "")
    sufixo = cat.get("sufixo") or (ep[1] if ep and ep[0] == numero else "")
    data = data_do_ato(cat.get("data", ""), ep[2] if ep else "", fecho(corpo))
    ano = data[:4] or (ep[3] if ep else "")
    for candidato in (titulo, linha, cat.get("titulo", "")):
        e = epigrafe(candidato) if candidato and "\ufffd" not in candidato else None
        if e and not CATALOGO_NUMERICO.match(candidato) and e[0] == numero and (not e[2] or e[2] == data) and classificar(candidato) == tipo:
            break
    else:
        quando = f", de {por_extenso(data)}" if data else f"/{ano}" if ano else ""
        candidato = f"{tipo[1]} nº {com_ponto(numero + (f'-{sufixo}' if sufixo else ''))}{quando}" if numero else titulo or linha
    return {"titulo": candidato, "tipo": tipo, "numero": numero + (f"-{sufixo}" if sufixo else ""), "data": data, "ano": ano or "sem-ano"}


def data_do_ato(no_catalogo, na_epigrafe, no_fecho):
    if no_catalogo[5:7] == "01" and na_epigrafe == f"{int(no_catalogo[:4]) - 1}{no_catalogo[4:]}":
        return no_catalogo  # ano anterior escrito por hábito em janeiro, às vezes também no fecho
    for data in (na_epigrafe, no_catalogo):
        if data and data in no_fecho:
            return data
    return no_catalogo or na_epigrafe or (no_fecho[0] if len(set(no_fecho)) == 1 else "")


def primeira_linha(corpo):
    return next((ln for ln in map(limpar, corpo.splitlines()) if ln), "")[:150]


def documento_de_outro_ato(pagina, corpo):
    """O motivo, se o quadro traz o documento de outro ato: número e data da epígrafe diferentes dos da ficha (a da Lei 20.152/2026
    serve a Lei 10.656/1998, que ela altera). Um dos dois sozinho pode ser erro de digitação."""
    cat, ep = catalogo(pagina), epigrafe(corpo)
    if cat and ep and cat["numero"] and cat["data"] and ep[2] and cat["numero"] != ep[0] and cat["data"] != ep[2]:
        return f"a fonte serve o documento de outro ato: {primeira_linha(corpo)[:80]} (ficha: {cat['titulo'][:80]})"
    return ""


def guardar_captura(id_, bruto):
    """A resposta como veio, em _fonte/respostas/<id>/<SHA-256>.html.gz."""
    captura = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas", str(id_), hashlib.sha256(bruto).hexdigest() + ".html.gz")
    os.makedirs(os.path.dirname(captura), exist_ok=True)
    try:
        with gzip.open(captura, "rb") as f:
            integra = hashlib.sha256(f.read()).digest() == hashlib.sha256(bruto).digest()
    except (OSError, EOFError):
        integra = False
    if not integra:
        with tempfile.NamedTemporaryFile(dir=os.path.dirname(captura), delete=False) as f:
            temporario = f.name
            f.write(gzip.compress(bruto))
        os.replace(temporario, captura)


FONTE_ALESC = re.compile(r"(?im)^\W*Fonte\W{0,6}ALESC\b[^\n]*$")
ARTIGO_1 = re.compile(r"(?im)^\W{0,8}art(?:igo)?\W{0,6}\s*(?:1(?!\d)|primeiro\b)")
QUEM_ASSINA = re.compile(r"(?i)^\W*(?:(?:[oa]s?|eu|n[óo]s)\W+)?(?:governador|vice|president|deputad|assembl|mesa\b|interventor|desembargador|fa[çc]o\s+saber|faz\s+saber|povo)")


JA_E_EMENTA = re.compile(r"(?i)\W*(?:disp[õo]e|altera|declara|autoriza|institui|cria|d[áa]|modifica|revoga|acrescenta|denomina|concede|estabelece|aprova|fixa|abre)\b")


def palavras(texto_):
    return re.findall(r"\w+", re.sub(r"<[^>]+>|[*~\\]", " ", texto_).lower())


def ementa_da_lei(da_ficha, corpo):
    """A ementa da ficha. Em 11 mil leis a ficha repete ali o artigo 1º: vale então a do documento, entre a linha "Fonte: ALESC" e o
    "O GOVERNADOR DO ESTADO", ou None se ele não a traz."""
    artigo = ARTIGO_1.search(corpo)
    if not da_ficha or not artigo or JA_E_EMENTA.match(da_ficha):
        return da_ficha
    antes, inicio = corpo[:artigo.start()], f" {' '.join(palavras(da_ficha)[:14])} "
    if inicio in f" {' '.join(palavras(antes))} " or not (ARTIGO_1.match(da_ficha) or inicio in f" {' '.join(palavras(corpo[artigo.start():][:4000]))} "):
        return da_ficha
    linhas = list(FONTE_ALESC.finditer(antes))
    paragrafos = []
    for p in re.split(r"\n\s*\n", antes[linhas[-1].end():].strip()) if linhas else ():
        if QUEM_ASSINA.match(p):
            return " ".join(re.sub(r"\\(?=\W)|\*+|~~|<[^>]+>", "", " ".join(paragrafos)).split()) or None
        paragrafos.append(p)
        if len(paragrafos) > 3:
            break
    return None


def processar(id_):
    url = f"{BASE}/ato-normativo/{id_}"
    st, bruto, ctype = rede.get(url, timeout=180)
    if st == 404:
        return "inexistente", None
    if st != 200 or not bruto:
        return "sem_texto", {"id": id_, "http": st}
    guardar_captura(id_, bruto)
    pagina = decodificar(bruto, ctype)
    quadro = re.search(rf'<iframe\b[^>]*\bsrc="(/ato-normativo/{id_}/(?:documento|compilado))"', pagina)
    if quadro:
        st, bruto, ctype = rede.get(BASE + quadro[1], timeout=180)
        if st != 200 or not bruto:
            return "sem_texto", {"id": id_, "http": st, "motivo": "o quadro com o documento não respondeu"}
        guardar_captura(id_, bruto)
    html = releitura.sem_ordinal_tachado(decodificar(bruto, ctype))  # a ALESC usa <s> para o "º" sobrescrito
    m = re.search(r'<meta name="dc:title" content="([^"]*)"', html)
    titulo = " ".join(htmllib.unescape(m.group(1)).split()) if m else ""
    corpo = html_para_md(html)
    if quadro and (troca := documento_de_outro_ato(pagina, corpo)):
        return "sem_texto", {"id": id_, "motivo": troca}
    dados = cabecalho(pagina if quadro else html, corpo, titulo)
    if not dados:
        return "fora_escopo", None
    campos, painel = ficha(corpo), informacoes(pagina)
    if campos:
        dados.update(numero=campos["numero"], data=campos["data"], ano=campos["data"][:4] or "sem-ano",
                     titulo=f"Decreto nº {com_ponto(campos['numero'])}, de {por_extenso(campos['data'])}")
    pasta, nome, prefixo = dados["tipo"]
    slug = f"{prefixo}-{dados['numero'].lower() or 'sn'}-{dados['ano']}-id{id_}"
    md, fonte = caminhos(UF, pasta, dados["ano"], slug)
    if os.path.exists(md):
        return "pulado", None
    if len(re.sub(r"\W", "", corpo)) < 40:
        return "sem_texto", {"id": id_, "motivo": "texto vazio"}
    cabeca = re.sub(r"[*\\#]", "", corpo)[:2000].upper()
    meta = [
        ("titulo", dados["titulo"]),
        ("uf", UF),
        ("tipo", nome),
        ("numero", dados["numero"]),
        ("data", dados["data"]),
        ("ementa", campos.get("ementa") or ementa_da_lei(painel.get("ementa"), corpo)),
        ("revogada", campos.get("revogada", norma_revogada(html, cabeca))),
        ("publicacao", campos.get("publicacao") or painel.get("publicacao")),
        ("data_publicacao", campos.get("data_publicacao") or painel.get("data_publicacao") or None),
        ("versao_texto", VERSAO_FICHA if campos else VERSAO_COMPILADA if quadro and quadro[1].endswith("/compilado") else "texto anotado da ALESC"),
        ("fonte", url),
    ]
    gravar(md, fonte, bruto, [(k, v) for k, v in meta if v is not None or k == "revogada"], f"# {dados['titulo']}\n\n{corpo}")
    return "ok", None


# ---------------------------------------------------------------------------------------------------------- releitura
PENDENTES = os.path.join(RAIZ_ESTADUAIS, UF, "_anexos_pendentes.jsonl")
MOTIVOS = {"conteudo_visual_sem_transcricao": "Página da fonte com imagem no corpo do ato (tabela, figura ou mapa): o arquivo traz o texto sem ela."}


# Imagens embutidas, examinadas uma a uma, que são só o logotipo do pdf2htmlEX, fundo em branco ou fio de tabela.
IMAGENS_DE_LEIAUTE = {
    "02a2bf226e74eeb0178379bb85784adc8dbacd4e0bc1b1d2af6f3f5d2c2b4b91",
    "093ab0f913bb902f4903e1072f0e03f6a4fc6d375a426c9ebe70b3bb34e80b4e",
    "094c1389da8687f15a34be7b9650fce7ac946925fbf327e26a428a2b86cdf3e0",
    "0e7b924b1920c1ea0b8b2eb2609359c5068cb6b951ada52b8f7deec56fa3f6b1",
    "174c93dfd3afb7fec7bb52d6001d836b6e9b5decc124a99a17fb85b18ea68a9b",
    "1db6411844a2ae3b29e62cff67f8ec66b56f1cb9f6fc4620b682ad0756161bcb",
    "28b120a117dd8331a4e5f7c1b45652b74010122584aa7642d3d4c4442be85bfa",
    "29ce96f71be24d8cfd4ee074e9bc14044c7d1147f6f1398d46d7a48161ecbc68",
    "2b05daffeb6bc1ffc09e551e5d7a6e995ea832acc9ac3e88eb50281bf638a35c",
    "3747b41ad56ce048bc505348008ec6e86f2d20884d396b39a98e3ba12eac8b16",
    "383d0ffc3f56659305f442dd89306f56883301caaeb622ccdb9b52ba08a0a990",
    "462eca1154862af879f54ba5521c9e875e000af379f1def43b64b6676e52717e",
    "4a614a09de747b75b5030813bc42a56e875260d40f68c410fab171da0fb670a4",
    "5071a1a443a8204a67da52401afe9f3057f6c29694db88c6efd5a64388370290",
    "5c308e154c5e419896aa02566aeeab602b18a669a10d205de17a0ef00c3d22bc",
    "65bec0df3ea828d722db072396ab2fed82902f990da4a26e752dfb6a536fae0c",
    "6932690e253a1aea3103b8cf6b2f98972e7950c8e06ac0740fd9e6bac2400079",
    "6a1c5bba93e0f7af5ec4198054f34f521f7b54fc88150ab766b37c7364aeb26e",
    "6d0c3cb8f63ce774bd53403c71d1a48c2fddb45921a9cc4cb6df8fd3b8fb3643",
    "71ac382341c683a131ff47d6c6934e171e619bde148b141d874a843305154193",
    "75b9180cbfac82045e5dae791c116560c82b748ff0f744d7c06efcc9af782a34",
    "75e6a8f05cf7b90feb3a1066b2fd6bd775da599cbc468c57a12b03bc583e5822",
    "7a44cf7edb5236fd09b288da6946a4161ff29fa31036905a515a1cff42f7c398",
    "8f076935b519a37c5917cdbc81e8555a2dedb4f9d8518c187225cffb30032a5f",
    "a17ba2811e72373dff15499561e2c343632750ef9a3d6800471f2676d460f347",
    "a28e514c63a8a6bf04667532bfd28115ac4fea4f60287c3f5ed64145bf3a4318",
    "a5c5990887c1a4a57801f10abc709422914a2c7dcf780972b8ef0e7a514ed4d2",
    "b68f420cb37e20dcbae73e0042dacdb67484e18abc7e31ecc82a4dc6d180f506",
    "bcbb44041a73c45685169ad68defcfb2c1ede621bc22ef65514cf3692d4695ae",
    "bfc38a3d2e6befe8e587d6c8c467060705ef8ffbb855769dd4c4d06e5aae449c",
    "c317b1fa7c3aefd6a150eda72ee1210d1f42a5f6011746668d22ea67522ed26b",
    "c5697b0beb3c8f34bd02823fd4fa8ada5d3322da44d1bbeed98af77f7cb5c08f",
    "cbc080f71c498e26b11b0e1b3038bad4c51a1af1697290fd130a82256194e17c",
    "cc07c92a0faf7930cfc5d819724978b10e040751216bc9c3e4c06ca57c5efb66",
    "cd06ae390cde673c9a261628fb5ae9c5879703247e79fec59218d98d9de1f322",
    "d1f392590655b7cc90d48239d8bffba9e8858eab6ff36b0fd77bb75030071841",
    "d5ca51c70668c087af37a0fcd64e554317842fe7ce8f357135c2d062a0750d2a",
    "e60bdace46fe44d9283772466faf32355ec4bb4e1b90fab35c6121b8c2a12d82",
    "e6defff86da20d22a56aa443103302d0726e33c3390c761ee801a59e11c3fb27",
    "f188b6f1358be792ac4fd3fd8b92bd9b35d7319e11147fb30184756404bd4043",
    "f22325a7d74b64c4eff303f1ac24e485a5ab74eacbe873e64494d1449a5be822",
    "f386942f96c0980cd924399aefa4a48ee66d21b8e7e0d938803f46a38c6e9747",
    "f4124c3512a9303246e992d58fe99ab86aaa4ae6bedab531698707bb136de2a4",
    "f7f59e79f064fdb84401447f543576f0b7495bc31cfc6abaa4b2689ec1a5aa91",
    "fe0c49656fe9abd8d61c77c5affb99a46904ea1126c646512c2a63cd21ca5561",
}


# a planilha salva como página deixa milhares de imagens de um ponto por um ponto (Decretos 1.904, 1.905 e 1.936/2008)
PONTO = re.compile(r"""\b(?:width|height)\s*=\s*["']?[012]["']?(?=[\s>/])""", re.I)


def imagens_da_pagina(html):
    """Endereço (ou tipo e SHA-256, se embutida) de cada imagem do corpo, menos as de leiaute."""
    saida = []
    for marca in re.findall(r"<img\b[^>]*>", html, re.I):
        m = re.search(r"""\bsrc\s*=\s*["']([^"']+)""", marca, re.I)
        if not m or len(PONTO.findall(marca)) == 2:
            continue
        src = m[1]
        if src.startswith("data:"):
            tipo, _, dados = src.partition(",")
            sha = hashlib.sha256(base64.b64decode(dados)).hexdigest()
            if sha not in IMAGENS_DE_LEIAUTE:
                saida.append(f"{tipo}, sha256 {sha}")
        else:
            saida.append(htmllib.unescape(src))
    return list(dict.fromkeys(saida))


LIGACAO_DE_PESQUISA = re.compile(r"\**Link para (?:a )?pesquisa(?: das Leis)?:? ?\**")  # o rótulo da ligação que a página perdeu
CONFERIDOS = {  # atos em que as palavras que a página não traz não são do texto
    "9524",  # LC 36/1991: notas de alteração reescritas
    "21805",  # EC 21/2000: resto de marcação
    "54518",  # Resolução 26/2026: palavras em outra caixa
}


def reler_ato(caminho, id_, hoje):
    """(situação, texto novo do arquivo ou None, imagens, SHA-256 da página) da releitura da página em cache de um ato publicado."""
    pagina = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas", id_ + ".html.gz")
    if not os.path.exists(pagina):
        return "sem página", None, [], ""
    with gzip.open(pagina, "rb") as f:
        bruto = f.read()
    with open(caminho, encoding="utf-8") as f:
        cabecalho_, titulo, corpo = releitura.cabecalho_e_corpo(f.read())
    html = decodificar(bruto, "text/html; charset=utf-8")
    imagens, sha = imagens_da_pagina(html), hashlib.sha256(bruto).hexdigest()
    try:
        novo = releitura.converter(html, aceitos={"pre"})
    except releitura.Retida as e:
        return f"retida: {e}", None, imagens, sha
    situacao = releitura.comparar(LIGACAO_DE_PESQUISA.sub("", corpo), LIGACAO_DE_PESQUISA.sub("", novo))
    if situacao.startswith("a página") and id_ in CONFERIDOS:
        situacao = "com texto novo"
    if situacao in ("igual", "mesmo texto") or situacao.startswith("a página"):
        return situacao, None, imagens, sha
    campos = []
    if not ficha(novo) and not re.search(r"^revogada: true$", cabecalho_, re.M):
        if norma_revogada(html, re.sub(r"[*\\#~]", "", novo)[:2000].upper()):
            campos.append(("revogada", True))
    return situacao, f"---\n{releitura.novo_cabecalho(cabecalho_, campos, hoje)}\n---\n{titulo}\n\n{novo}\n", imagens, sha


def alterados(pagina, relacao="(?:Altera|Revoga)(?: Parcialmente)? Documento"):
    """IDs dos atos que a ficha diz que este altera ou revoga."""
    achados = set()
    for grupo in re.findall(r'<section class="relacionamentos-grupo">(.*?)</section>', pagina, re.S):
        if re.search(rf">{relacao}<", grupo):
            achados.update(re.findall(r'href="/ato-normativo/(\d+)"', grupo))
    return achados


def nota_de_revogacao(novo, antigo):
    """"Revogado pelo Decreto 1.820/2026", se o artigo de revogações do ato `novo` traz o `antigo` inteiro, e não um dispositivo dele. A ficha
    do ato novo diz isso às vezes antes de a ALESC anotar o antigo."""
    def campos(texto):
        cab = releitura.cabecalho_e_corpo(texto)[0]
        return [(re.search(rf'(?m)^{c}: "?([^"\n]*)', cab) or ["", ""])[1] for c in ("tipo", "numero", "data")]
    tipo, numero, data = campos(novo)
    alvo = re.escape(com_ponto(re.sub(r"\D", "", campos(antigo)[1]) or "0"))
    corpo = " ".join(releitura.cabecalho_e_corpo(novo)[2].split())
    for trecho in re.findall(r"(?i)\bficam? revogad[ao]s?\b(.{0,3000})", corpo):
        trecho = re.split(r"\*\*Art\. |Florianópolis, \d", trecho)[0]
        if re.search(rf"(?i)(?<!\w)[oa]s? (?:Decretos?|Leis?|Resolu[çc])[^;]{{0,40}}? n[º°o]s? {alvo}(?![\d.]\d)", trecho):
            return f"Revogad{'o pelo' if tipo.startswith('Decreto') else 'o pela'} {tipo} {com_ponto(re.sub(r'[^0-9]', '', numero))}/{data[:4]}"
    return ""


def atualizar(novos, aplicar):
    """Busca de novo o texto dos atos do acervo que os atos `novos` (IDs já coletados) alteram ou revogam, e regrava o que mudou."""
    respostas, hoje = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas"), dt.date.today().isoformat()
    arquivos = {}
    for base, pastas, nomes in os.walk(os.path.join(RAIZ_ESTADUAIS, UF)):
        pastas[:] = [x for x in pastas if not x.startswith("_")]
        arquivos.update({m[1]: os.path.join(base, n) for n in nomes if (m := re.search(r"-id(\d+)\.md$", n))})
    velhos, quem_revoga = set(), {}
    for id_ in map(str, novos):
        for captura in glob.glob(os.path.join(respostas, id_, "*.html.gz")):
            with gzip.open(captura, "rb") as f:
                pagina = f.read().decode("utf-8", "replace")
            velhos |= alterados(pagina)
            quem_revoga.update(dict.fromkeys(alterados(pagina, "Revoga Documento"), id_))
    conta = collections.Counter()
    for id_ in sorted((velhos - {str(x) for x in novos}) & set(arquivos), key=int):
        st, bruto, _ = rede.get(f"{BASE}/ato-normativo/{id_}/documento", timeout=180)
        if st != 200 or not bruto:
            conta[f"http {st}"] += 1
            continue
        guardar_captura(id_, bruto)
        with gzip.open(os.path.join(respostas, id_ + ".html.gz"), "wb") as f:  # a que reler_ato lê
            f.write(bruto)
        situacao, texto, _imagens, _sha = reler_ato(arquivos[id_], id_, hoje)
        conta["a página não traz o que o arquivo tem" if situacao.startswith("a página") else situacao] += 1
        if quem_revoga.get(id_) in arquivos:
            with open(arquivos[id_], encoding="utf-8") as f, open(arquivos[quem_revoga[id_]], encoding="utf-8") as g:
                atual, novo = texto or f.read(), g.read()
            cabecalho_, titulo, corpo = releitura.cabecalho_e_corpo(atual)
            if "\nrevogada: true" not in cabecalho_:
                nota = nota_de_revogacao(novo, atual)
                situacao += f"; {nota or 'a ficha a diz revogada, mas o texto do ato novo não prova'}"
                if nota:
                    texto = f"---\n{releitura.novo_cabecalho(cabecalho_, [('revogada', True), ('situacao', nota)], hoje)}\n---\n{titulo}\n\n{corpo}\n"
        print(f"[{UF}] {os.path.basename(arquivos[id_])}: {situacao}", flush=True)
        if texto and aplicar:
            with open(arquivos[id_] + ".tmp", "w", encoding="utf-8") as f:
                f.write(texto)
            os.replace(arquivos[id_] + ".tmp", arquivos[id_])
    print(f"[{UF}] atos alterados pelos {len(novos)} novos:", dict(conta), flush=True)


def reler(aplicar):
    hoje, conta, linhas, raiz = dt.date.today().isoformat(), collections.Counter(), [], os.path.dirname(RAIZ_ESTADUAIS)
    for base, pastas, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF)):
        pastas[:] = sorted(x for x in pastas if not x.startswith("_"))
        for nome in sorted(arquivos):
            m = re.search(r"-id(\d+)\.md$", nome)
            if not m:
                continue
            caminho = os.path.join(base, nome)
            situacao, texto, imagens, sha = reler_ato(caminho, m[1], hoje)
            conta["a página não traz o que o arquivo tem" if situacao.startswith("a página") else situacao] += 1
            if situacao.startswith(("a página", "retida")):
                print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {situacao}", flush=True)
            if texto and aplicar:
                with open(caminho + ".tmp", "w", encoding="utf-8") as f:
                    f.write(texto)
                os.replace(caminho + ".tmp", caminho)
            if imagens:
                linhas.append({"path": os.path.relpath(caminho, raiz), "estado": "conteudo_visual_sem_transcricao",
                               "fonte": f"{BASE}/ato-normativo/{m[1]}", "sha256_html": sha, "imagens": imagens})
    print(f"[{UF}]", dict(conta), len(linhas), "com imagem no corpo", flush=True)
    if aplicar:
        releitura.registrar(linhas, PENDENTES, MOTIVOS, "scripts/estados/sc.py", hoje)


if __name__ == "__main__":
    if "--reler" in sys.argv:  # relê as páginas em cache dos atos publicados; com --aplica, regrava
        reler(aplicar="--aplica" in sys.argv)
        sys.exit()
    if "--atualizar" in sys.argv:  # --atualizar 54570-54890: busca de novo os atos que esses, já coletados, alteram; com --aplica, regrava
        primeiro, ultimo = map(int, sys.argv[sys.argv.index("--atualizar") + 1].split("-"))
        atualizar(range(primeiro, ultimo + 1), aplicar="--aplica" in sys.argv)
        sys.exit()
    ids = list(range(ID_MAX, 0, -1))
    if "--inicio" in sys.argv:
        inicio = int(sys.argv[sys.argv.index("--inicio") + 1])
        ids = list(range(inicio, 0, -1))
    elif len(sys.argv) > 1:
        ids = [int(x) for x in sys.argv[1].split(",")] if "," in sys.argv[1] else ids[-int(sys.argv[1]):]
    executar(UF, ids, processar, workers=3)
