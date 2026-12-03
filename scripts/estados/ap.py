"""Amapá — e-Legis da Assembleia Legislativa (elegis.al.ap.leg.br/portal/legislacao).

Índice: listagem paginada por tipo (?tipo_proposicao_id=N&page=P), 20 por página.
Texto: /portal/proposicao/{id}/texto-integral. A norma está no bloco `container-impressao` da página; o resto é o menu, o
aviso e o rodapé do portal. Em cerca de mil normas o bloco traz o projeto ou a redação final, e não o texto promulgado:
`versao_texto` diz isso. A Constituição é um PDF.

Uso: python3 scripts/estados/ap.py [N] [--refazer]
     python3 scripts/estados/ap.py --reler [--aplica]   relê as páginas em cache dos atos publicados
"""
import collections
import datetime as dt
import difflib
import glob
import gzip
import html as htmllib
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, documento_para_md, executar, gravar, yaml_str  # noqa: E402
from releitura import Retida, cabecalho_e_corpo, comparar  # noqa: E402

UF = "AP"
B = "https://elegis.al.ap.leg.br/portal"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
# tipo_proposicao_id no e-Legis -> (pasta, tipo canônico, prefixo). O seletor da listagem oferece
# quatro tipos; os dois primeiros prefixos já estão gravados e não mudam.
TIPOS = {
    "2": ("leis-complementares", "Lei Complementar", "lc"),
    "1": ("leis-ordinarias", "Lei Ordinária", "lei"),
    "9": ("resolucoes", "Resolução", "res"),
    "10": ("decretos-legislativos", "Decreto Legislativo", "dlg"),
}
CONSTITUICAO = "http://silegis.al.ap.leg.br/proposicaopdf/2CEatualizadaeconsolidadaateEC071comSumario.pdf"
VERSAO = "texto integral do e-Legis"
VERSAO_DO_PROJETO = "texto do projeto ou da redação final, o único que o e-Legis traz para a norma"
VERSAO_FICHA = "somente a ficha do e-Legis"
SEM_TEXTO = "> O e-Legis não traz o texto desta norma, só o título, a ementa e a publicação."
DIAS_ATE_PUBLICAR = 90
# 19222: título "nº 1642, de 29/03", publicada em 29/03/2012. Nas outras, o título e a epígrafe erram o ano, que o fecho, o número
# do Diário Oficial e as leis vizinhas mostram
DATAS_CONFERIDAS = {"19222": "2012-03-29", "11260": "2007-11-14", "14198": "2010-03-24", "74834": "2023-05-08"}
TEXTO_DE_OUTRO_ATO = {"3308"}  # a ementa só difere no nome do município; o texto é o do Decreto Legislativo 54/1995
ANOS_CONFERIDOS = {"38137": "2016"}  # título sem data; as resoluções 153 e 163 são de janeiro e junho de 2016
LINHA = re.compile(
    r'<td class="ls-txt-center">([^<]+)</td>\s*<td>(.*?)</td>\s*<td>([^<]*)</td>\s*<td>([^<]*)</td>.*?'
    r'proposicao/(\d+)"[^>]*>([^<]*)</a>\s*</td>\s*<td class="ls-txt-right">(.*?)</td>',
    re.S,
)
BLOCO = re.compile(r'<div class="container-impressao">(.*?)</div>\s*</div>\s*</div>\s*</div>\s*</section>', re.S)
MESES = {m: i + 1 for i, m in enumerate(("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
                                         "outubro", "novembro", "dezembro"))}
EPIGRAFE = re.compile(
    r"(?:LEI COMPLEMENTAR|LEI|DECRETO LEGISLATIVO|RESOLUÇÃO)[ ,:]*(?:N[ .º°ªo]*)?0*(\d(?:[\d.]*\d)?)(-[A-Z])?(?:/\d{2,4})?[-–,. ]*"
    r"(?:DE )?(\d{1,2})[º°o]? *DE +([a-zç]+) +DE +(\d{4})", re.I)
EPIGRAFE_DEPOIS = re.compile(r"\b(?:LEI|DECRETO|RESOLUÇÃO)\b")  # "Referente ao Projeto … nº 2/01-AL DECRETO LEGISLATIVO Nº 126, DE …"
HOMENAGEM = re.compile(r"t[íi]tulo|m[ée]rito|medalha|comenda|diploma", re.I)
COMUNS = frozenset(
    "titulo cidada cidadao cidadania amapaense concede merito legislativo senhor senhora outras providencias ilustrissimo "
    "ilustrissima doutor doutora deputado honra honorifico amapa estado professor professora pela pelo saude educacao seguranca "
    "publica militar policia bravura concessao dispoe sobre honorario comenda medalha outorga juiz direito dona empresario pastor "
    "padre excelentissimo excelentissima reconhecimento relevantes servicos prestados".split())
DO_PROJETO = re.compile(r"(?:PROJETO DE|REDAÇÃO FINAL|AUTÓGRAFO)", re.I)
rede = Rede(rps=2, headers={"User-Agent": AGENTE})


def limpar(s):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def indice(refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "legislacao.json")
    if os.path.exists(arq) and not refazer:
        return json.load(open(arq, encoding="utf-8"))
    itens = []
    for tipo in TIPOS:
        p = 1
        while True:
            st, dados, ctype = rede.get(f"{B}/legislacao?tipo_proposicao_id={tipo}&page={p}", timeout=300)
            linhas = LINHA.findall(decodificar(dados, ctype)) if st == 200 else []
            if not linhas:
                break
            for titulo, ementa, doe, pub, prop, prop_nome, ver in linhas:
                texto = re.search(r'href="([^"]+/texto-integral)"', ver)
                itens.append({"tipo": tipo, "titulo": limpar(titulo), "ementa": limpar(ementa), "doe": doe.strip(),
                              "publicado": pub.strip(), "proposicao": prop, "texto": texto.group(1) if texto else ""})
            p += 1
        print(f"[{UF}] índice tipo {tipo}: {sum(1 for i in itens if i['tipo'] == tipo)}", flush=True)
    itens.append({"tipo": "ce", "titulo": "Constituição do Estado do Amapá", "ementa": "", "doe": "", "publicado": "",
                  "proposicao": "", "texto": CONSTITUICAO})
    os.makedirs(pasta, exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False)
    return itens


# ------------------------------------------------------------------------------------------------------ texto e data
def recorte(pagina):
    """HTML da norma, sem o portal em volta."""
    m = BLOCO.search(pagina)
    if not m:
        raise Retida("a página não traz o bloco do texto")
    return m[1]


def sem_moldura(corpo):
    """O corpo gravado pela primeira coleta, sem o menu (até o botão de imprimir) e o rodapé do portal."""
    _, botao, resto = corpo.partition("🖨️")
    return re.split(r"^INSTITUCIONAL/SERVIÇOS$", resto if botao else corpo, maxsplit=1, flags=re.M)[0].strip()


def linhas_limpas(corpo, quantas=8):
    return [ln for ln in (" ".join(re.sub(r"[*\\#~_]", "", ln).split()) for ln in corpo.split("\n")) if ln][:quantas]


def ano_de(texto):
    return int(texto) + (0 if int(texto) > 99 else 1900 if int(texto) > 50 else 2000)


def escrita(dia, mes, ano):
    """A data como a fonte a escreve, mesmo que não exista: "1995-09-31"."""
    return f"{ano_de(ano)}-{int(mes):02d}-{int(dia):02d}"


def valida(data):
    try:
        return data if data and dt.date.fromisoformat(data) <= dt.date.today() else ""
    except ValueError:
        return ""


def numero_e_data_do_titulo(titulo):
    """(número como a fonte o escreve, data escrita, ano) do título da listagem, que traz a data de muitos jeitos: "de 13/07/06",
    "DE 22/08/17", ", 14/12/2023", "de 02.09.2015", "de 13/02;2012", "de 0910/18", "nº Nº0100/1999"."""
    m = re.search(r"n[º°o.]+\s*(?:nº\s*)?([\d.]*\d(?:-[A-Z])?)(.*)$", titulo, re.I)
    if not m:
        return "", "", ""
    numero, resto = m[1], re.sub(r"(?<=\d)[Oo]", "0", m[2])
    d = re.search(r"(\d{1,2})\s*[/.;]\s*(\d{1,2})\s*[/.;]\s*(\d{4}|\d{2})\b", resto)
    partes = d.groups() if d else ()
    digitos = re.sub(r"\D", "", resto)
    if not partes and len(digitos) in (6, 8):
        partes = digitos[:2], digitos[2:4], digitos[4:]
    if partes:
        return numero, escrita(*partes), str(ano_de(partes[2]))
    ano = re.search(r"\b((?:19|20)\d\d)\b", resto)
    return numero, "", ano[1] if ano else ""


def epigrafe(corpo):
    """(número, data ou "", linha) da epígrafe do texto, ou None."""
    for linha in linhas_limpas(corpo):
        depois = EPIGRAFE_DEPOIS.search(linha) if linha.startswith("Referente a") else None
        m = EPIGRAFE.match(linha[depois.start() :] if depois else linha)
        if m and m[4].lower() in MESES:
            return m[1].replace(".", "") + (m[2] or ""), valida(escrita(m[3], MESES[m[4].lower()], m[5])), m[0]
    return None


def do_projeto(corpo):
    linhas = linhas_limpas(corpo, 1)
    return bool(linhas and DO_PROJETO.match(linhas[0]))


def mesmo_numero(a, b):
    return re.sub(r"\W", "", a).lstrip("0").upper() == re.sub(r"\W", "", b).lstrip("0").upper()


def faltam(ementa, corpo):
    """A parte das palavras próprias da ementa que o texto não traz, nem com outra grafia; 0 se a ementa não tem nenhuma."""
    proprias = [p for p in re.findall(r"[a-z]{4,}", sem_acentos(ementa)) if p not in COMUNS]
    texto = set(re.findall(r"[a-z]{4,}", sem_acentos(corpo)))
    ausentes = [p for p in proprias if p not in texto and not difflib.get_close_matches(p, texto, 1, 0.8)]
    return len(ausentes) / len(proprias) if proprias else 0


def sem_acentos(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))


def de_outro_ato(numero, ementa, corpo):
    """(epígrafe de outro número ou "", o texto é mesmo de outro ato?). A epígrafe sozinha não basta: ela vem muitas vezes do
    modelo, com o texto certo. Nos títulos e medalhas, o nome do homenageado basta."""
    lida = epigrafe(corpo)
    alheia = lida[2] if lida and not mesmo_numero(lida[0], numero) else ""
    conferir = alheia or HOMENAGEM.search(ementa)
    return alheia, bool(conferir and faltam(ementa, corpo) > 1 / 3)


def dias_ate(data, publicada):
    return (dt.date.fromisoformat(publicada) - dt.date.fromisoformat(data)).days


def plausivel(data, publicada):
    """A data é a da publicação ou a antecede em poucos dias."""
    return bool(data and publicada) and 0 <= dias_ate(data, publicada) <= DIAS_ATE_PUBLICAR


def data_da_norma(no_titulo, no_texto, publicada):
    """A data do título da listagem, salvo quando a epígrafe a desmente: com a publicação no Diário Oficial, vale a que cabe
    nela (a epígrafe, se couberem as duas); sem a publicação, a epígrafe do mesmo ano. Sem epígrafe, a data que não cabe antes
    da publicação e só difere dela no mês ou no ano é erro de digitação, e vale a da publicação."""
    titulo = valida(no_titulo)
    if no_texto and titulo and no_texto != titulo:
        return no_texto if (plausivel(no_texto, publicada) if publicada else no_texto[:4] == titulo[:4]) else titulo
    if no_texto or not no_titulo or not publicada or (titulo and plausivel(titulo, publicada)):
        return no_texto or titulo
    (ano, mes, dia), (a, m, d) = no_titulo.split("-"), publicada.split("-")
    return publicada if dia == d and (mes == m or ano == a) else titulo


def identidade(cod, titulo, publicacao, ementa, corpo):
    """{numero, data, data_na_fonte, ano, alheia, outro} do ato `cod`: ver data_da_norma e de_outro_ato."""
    numero, no_titulo, ano = numero_e_data_do_titulo(titulo)
    m = re.search(r"(\d{2})/(\d{2})/(\d{4})$", publicacao)
    publicada = valida(escrita(*m.groups())) if m else ""
    alheia, outro = de_outro_ato(numero, ementa, corpo)
    lida = None if alheia or do_projeto(corpo) else epigrafe(corpo)
    data = DATAS_CONFERIDAS.get(cod) or data_da_norma(no_titulo, lida[1] if lida else "", "" if alheia else publicada)
    if data:
        ano = data[:4]
    elif not ano:
        ano = ANOS_CONFERIDOS.get(cod) or publicada[:4] or "sem-ano"
    return {"numero": numero, "data": data, "data_na_fonte": no_titulo if no_titulo != data else "", "ano": ano,
            "alheia": alheia, "outro": outro or cod in TEXTO_DE_OUTRO_ATO}


def observacao(quem):
    """Nota do cabeçalho para o texto certo sob a epígrafe de outro ato."""
    if not quem["alheia"] or quem["outro"]:
        return ""
    return f"A epígrafe do texto é a de outro ato ({quem['alheia']}); o número e a data são os da listagem do e-Legis."


def converter(pagina):
    return releitura.converter(recorte(pagina), diagramacao=True)


def baixar_pagina(url, cod):
    """(HTTP, bytes, tipo) da página da norma, do cache ou da fonte."""
    arq = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas", cod + ".html.gz")
    if os.path.exists(arq):
        with gzip.open(arq, "rb") as f:
            return 200, f.read(), "text/html; charset=utf-8"
    st, dados, ctype = rede.get(url, timeout=300)
    if st == 200 and dados:
        os.makedirs(os.path.dirname(arq), exist_ok=True)
        with open(arq + ".tmp", "wb") as f:
            f.write(gzip.compress(dados))
        os.replace(arq + ".tmp", arq)
    return st, dados, ctype


# ------------------------------------------------------------------------------------------------------------- coleta
def processar(it):
    if it["tipo"] == "ce":
        return processar_constituicao(it)
    pasta, nome, prefixo = TIPOS[it["tipo"]]
    if glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, pasta, "*", f"*-p{it['proposicao']}.md")):
        return "pulado", None
    if not it["texto"]:
        return "sem_texto", {"titulo": it["titulo"], "motivo": "sem texto integral no portal"}
    st, doc, ctype = baixar_pagina(it["texto"], it["proposicao"])
    if st != 200 or not doc:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "http": st}
    try:
        corpo = converter(decodificar(doc, ctype))
    except Retida as e:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "motivo": str(e)}
    if len(re.sub(r"\W", "", corpo)) < 40:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "motivo": "página sem o texto da norma"}
    publicacao = f"DOE nº {it['doe']}, {it['publicado']}" if it["doe"] else ""
    quem = identidade(it["proposicao"], it["titulo"], publicacao, it["ementa"], corpo)
    if quem["outro"]:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "motivo": f"a página traz o texto de outro ato: {quem['alheia'][:90]}"}
    numero, ano = quem["numero"], quem["ano"]
    md, fonte = caminhos(UF, pasta, ano, f"{prefixo}-{numero.replace('.', '').lower() or 'sn'}-{ano}-p{it['proposicao']}")
    meta = [
        ("titulo", it["titulo"]),
        ("uf", UF),
        ("tipo", nome),
        ("numero", numero),
        ("data", quem["data"]),
        ("ementa", it["ementa"]),
        ("versao_texto", VERSAO_DO_PROJETO if do_projeto(corpo) else VERSAO),
        ("observacao_fonte", observacao(quem)),
        ("publicacao", publicacao),
        ("fonte", it["texto"]),
        ("data_na_fonte", quem["data_na_fonte"]),
    ]
    obrigatorios = ("titulo", "uf", "tipo", "numero", "data", "ementa", "publicacao")
    gravar(md, fonte, doc, [(k, v) for k, v in meta if v or k in obrigatorios], f"# {it['titulo']}\n\n{corpo}")
    return "ok", None


def processar_constituicao(it):
    md, fonte = caminhos(UF, "constituicao", "1991", "constituicao-ap")
    if os.path.exists(md):
        return "pulado", None
    st, doc, ctype = rede.get(it["texto"], timeout=300)
    if st != 200 or not doc:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "http": st}
    corpo, motivo = documento_para_md(doc, it["texto"], ctype)
    if corpo is None:
        return "sem_texto", {"titulo": it["titulo"], "url": it["texto"], "motivo": motivo}
    gravar(md, fonte, doc, [("titulo", it["titulo"]), ("uf", UF), ("tipo", "Constituição Estadual"), ("numero", ""), ("data", "1991-12-20"),
                            ("ementa", ""), ("publicacao", ""), ("versao_texto", "consolidada"), ("fonte", it["texto"])], f"# {it['titulo']}\n\n{corpo}")
    return "ok", None


# ---------------------------------------------------------------------------------------------------------- releitura
def reler_ato(caminho, hoje):
    """(situação, caminho novo, texto novo do arquivo, identidade) de um ato publicado.

    O corpo gravado perde o menu e o rodapé do portal e dá lugar ao que se lê da página, se ela traz tudo o que ele tem."""
    with open(caminho, encoding="utf-8") as f:
        antigo = f.read()
    cabecalho, titulo, corpo = cabecalho_e_corpo(antigo)
    corpo = sem_moldura(corpo)
    campos = dict(linha.split(": ", 1) for linha in cabecalho.split("\n"))
    cod = re.search(r"/proposicao/(\d+)/", campos["fonte"])[1]
    arq = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas", cod + ".html.gz")
    situacao = "sem página"
    if os.path.exists(arq):
        with gzip.open(arq, "rb") as f:
            bruto = f.read()
        try:
            novo = converter(bruto.decode("utf-8", "replace"))
            situacao = comparar(corpo, novo)
        except Retida as e:
            situacao = f"retida: {e}"
        if not situacao.startswith(("retida", "a página")) and situacao not in ("igual", "mesmo texto"):
            corpo, campos["baixado_em"] = novo, hoje
    pasta, _, prefixo = next(t for t in TIPOS.values() if t[0] == caminho.split(os.sep)[-3])
    campo = {k: json.loads(v) if v.startswith('"') else v for k, v in campos.items()}
    quem = identidade(cod, campo["titulo"], campo["publicacao"], campo["ementa"], corpo)
    nome = os.path.basename(caminho)
    if campo["numero"] != quem["numero"] or os.path.basename(os.path.dirname(caminho)) != quem["ano"]:
        nome = f"{prefixo}-{quem['numero'].replace('.', '').lower() or 'sn'}-{quem['ano']}-p{cod}.md"
    versao = VERSAO_DO_PROJETO if do_projeto(corpo) else VERSAO
    if len(re.sub(r"\W", "", corpo)) < 40:
        versao, corpo = VERSAO_FICHA, SEM_TEXTO
    novos = {"numero": yaml_str(quem["numero"]), "data": quem["data"] or '""', "versao_texto": yaml_str(versao)}
    linhas = []
    for chave, valor in campos.items():
        if chave in ("data_na_fonte", "observacao_fonte", "baixado_em"):
            continue
        linhas.append(f"{chave}: {novos.get(chave, valor)}")
        if chave == "versao_texto" and observacao(quem):
            linhas.append(f"observacao_fonte: {yaml_str(observacao(quem))}")
    if quem["data_na_fonte"]:
        linhas.append(f"data_na_fonte: {yaml_str(quem['data_na_fonte'])}")
    texto = "\n".join(["---", *linhas, f"baixado_em: {campos['baixado_em']}", "---", titulo, "", corpo]) + "\n"
    return situacao, os.path.join(RAIZ_ESTADUAIS, UF, pasta, quem["ano"], nome), texto, quem


def reler(aplicar):
    hoje, conta = dt.date.today().isoformat(), collections.Counter()
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "*", "*", "*-p[0-9]*.md"))):
        situacao, md, texto, quem = reler_ato(caminho, hoje)
        conta[re.sub(r"não traz \d+ palavras", "não traz palavras", situacao)] += 1
        conta["muda de caminho"] += md != caminho
        conta["texto do projeto"] += VERSAO_DO_PROJETO in texto
        conta["epígrafe de outro ato"] += bool(observacao(quem))
        if situacao.startswith(("a página", "retida")):
            print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {situacao}", flush=True)
        if quem["outro"] or VERSAO_FICHA in texto:
            print(f"[{UF}] {os.path.relpath(md, raiz)}: texto de outro ato ou nenhum texto\t{quem['alheia']}", flush=True)
        if aplicar:
            if md != caminho:
                os.makedirs(os.path.dirname(md), exist_ok=True)
                os.replace(caminho, md)
            with open(md + ".tmp", "w", encoding="utf-8") as f:
                f.write(texto)
            os.replace(md + ".tmp", md)
    print(f"[{UF}]", dict(conta), flush=True)


if __name__ == "__main__":
    if "--reler" in sys.argv:
        reler(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens = indice(refazer="--refazer" in sys.argv)
    print(f"[{UF}] {len(itens)} normas no índice", flush=True)
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar, workers=3)
