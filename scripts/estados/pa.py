"""Pará — Banco de Leis da ALEPA (bancodeleis.alepa.pa.gov.br).

Índice: listagem paginada index.php?p=N (10 por página, todos os tipos; o filtro por tipo limita a 50), guardada em
_indice/listagem. A linha sem arquivo vai para _falhas.jsonl.
Texto: PDF ou Word de cada norma (OCR quando escaneado), guardado em _indice/arquivos.

Uso: python3 scripts/estados/pa.py [N] [--refazer]
     python3 scripts/estados/pa.py --datas [--aplica]         confere no texto a data dos atos publicados
     python3 scripts/estados/pa.py --substituidos [--aplica]  retira o ato cujo arquivo a ALEPA trocou por outro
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
from comum import (RAIZ_ESTADUAIS, Rede, caminhos, datas_conferidas, decodificar, documento_para_md, executar,  # noqa: E402
                   gravar)

UF = "PA"
BASE = "https://bancodeleis.alepa.pa.gov.br"
TIPOS = {
    "Emendas Constitucionais Estaduais": ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    "Lei Complementar": ("leis-complementares", "Lei Complementar", "lc"),
    "Lei Ordinária": ("leis-ordinarias", "Lei Ordinária", "lei"),
    # a listagem do Banco de Leis traz também estes dois, que ficavam de fora
    "Decreto Estadual": ("decretos", "Decreto", "dec"),
    "Decreto Legislativo": ("decretos-legislativos", "Decreto Legislativo", "dlg"),
    "Resoluções": ("resolucoes", "Resolução", "res"),
}
FORA = {"Emendas Constitucionais Federais"}  # estão em federal/
rede = Rede(rps=2, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})
CELULAS = re.compile(
    r'class="td-num">\s*Nº([^<]*)<small>([^<]*)</small>.*?class="badge[^"]*">([^<]+)<.*?class="td-ementa-txt"[^>]*>(.*?)</div>(.*)', re.S)


def linhas(html):
    """Os atos de uma página da listagem; `pdf` é o endereço do arquivo, vazio se a linha não o traz."""
    tabela = html.partition('id="tbody-leis"')[2].partition("</tbody>")[0]
    saida = []
    for linha in re.findall(r"<tr>(.*?)</tr>", tabela, re.S):
        numero, ano, tipo, ementa, resto = CELULAS.search(linha).groups()
        arquivo = re.search(r'href="(arquivos/[^"]+)"', resto)
        saida.append({"numero": " ".join(htmllib.unescape(numero).split()), "ano": ano.strip(), "tipo": htmllib.unescape(tipo).strip(),
                      "pdf": arquivo[1] if arquivo else "",
                      "ementa": " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", ementa)).split())})
    return saida


def guardado(pasta, nome, url, refazer=False):
    """(situação HTTP, bytes, tipo) do endereço, de _indice/<pasta>/<nome>.gz ou da rede, que o grava lá."""
    arq = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", pasta, nome + ".gz")
    if os.path.exists(arq) and not refazer:
        with gzip.open(arq, "rb") as f:
            return 200, f.read(), ""
    st, dados, ctype = rede.get(url, timeout=300)
    if st == 200 and dados:
        os.makedirs(os.path.dirname(arq), exist_ok=True)
        with gzip.open(arq + ".tmp", "wb", 6) as f:
            f.write(dados)
        os.replace(arq + ".tmp", arq)
    return st, dados, ctype


def pagina(p, refazer=False):
    for _ in range(4):
        st, dados, _ = guardado("listagem", f"p{p:04d}.html", f"{BASE}/index.php?p={p}", refazer)
        if st == 200 and b"tbody-leis" in dados:
            return decodificar(dados)
        refazer = True
    raise RuntimeError(f"a página {p} da listagem não veio (HTTP {st})")


def indice(refazer=False):
    primeira = pagina(1, refazer)
    ultima = max(int(p) for p in re.findall(r"[?&]p=(\d+)", primeira))
    itens, sem_arquivo, vistos = [], [], set()
    for p in range(1, ultima + 1):
        for it in linhas(primeira if p == 1 else pagina(p, refazer)):
            if it["tipo"] in FORA:
                continue
            if it["tipo"] not in TIPOS:
                raise ValueError(f"espécie desconhecida na página {p}: {it['tipo']}")
            if not it["pdf"]:
                sem_arquivo.append(it)
            elif it["pdf"] not in vistos:
                vistos.add(it["pdf"])
                itens.append(it)
        if p % 200 == 0:
            print(f"[{UF}] índice página {p}/{ultima}: {len(itens)} atos", flush=True)
    return itens, sem_arquivo


# ---------------------------------------------------------------------------------------------------------------- data
# A epígrafe é lida sem espaços nem acentos: os PDFs trazem "D E C R E T O Nº 2.640", "31DE MAIO", "AGÔSTO", "DE1955".
MESES = {m: i + 1 for i, m in enumerate(
    "JANEIRO FEVEREIRO MARCO ABRIL MAIO JUNHO JULHO AGOSTO SETEMBRO OUTUBRO NOVEMBRO DEZEMBRO".split())}
ESPECIES = {"leis-ordinarias": "LEI(?:ORDINARIA|DELEGADA)?", "leis-complementares": "LEI(?:COMPLEMENTAR)?", "decretos": "DECRETO(?:-?LEI)?",
            "decretos-legislativos": "DECRETOLEGISLATIVO", "emendas-constitucionais": "EMENDACONSTITUCIONAL",
            "resolucoes": "RESOLUCAO(?:NORMATIVA)?"}
NUMERO = (r"(?:ESTADUAL)?[,.:-]*(?:N[.:O]*)?-?(\d(?:[\d.]*\d)?)(?:-?[A-Z](?=[,.-]|DE\d))?(?:/(?:\d{4}|\d{2}))?(?:[-,.;:]|DE)+")
EXTENSO = re.compile(r"(\d{1,2})O?(?:DE|/|-|\.)*([A-Z]{3,12}?0?)(?:DE|/|-|\.|,)*(\d\.?\d{3})(?!\d)")
CURTA = re.compile(r"(\d{1,2})(?:[/.-]|DE)(\d{1,2})(?:[/.-]|DE)(\d{4}|\d{2})(?!\d)")
FECHO = re.compile(
    r"(?:^\W*ASSEMBLEIA LEGISLATIVA|^\W*SECRETARIA|PALACIO|GABINETE D|SALA D|PLENARIO|MESA DIRETORA D|BELEM\b|DADO E PASSADO).{0,120}?"
    r"\b(\d{1,2})[O.]? (?:DIAS? )?(?:DO MES )?DE (" + "|".join(MESES) + r") (?:DO ANO )?DE (\d{1,2}\.?\d{3})")
# (pasta, número, ano da listagem) -> data. A epígrafe erra o ano ou o mês; a data é a do fecho, do Diário Oficial que o Banco
# de Leis cita no fim do texto e do ano da listagem, entre as dos atos vizinhos. Vazia: o texto só traz data de outra norma ou a do
# Diário Oficial.
DATAS_CONFERIDAS = {
    ("leis-ordinarias", "157", "1949"): "", ("leis-ordinarias", "755", "1953"): "", ("leis-ordinarias", "2452", "1961"): "",
    ("leis-ordinarias", "1442", "1957"): "", ("leis-ordinarias", "1481", "1957"): "", ("leis-ordinarias", "2487", "1962"): "",
    ("leis-ordinarias", "4783", "1978"): "", ("leis-ordinarias", "1896", "1960"): "1960-06-30",
    ("leis-ordinarias", "400", "1951"): "1951-08-30", ("leis-ordinarias", "620", "1953"): "1953-07-13",
    ("leis-ordinarias", "950", "1955"): "1955-01-12", ("leis-ordinarias", "1360", "1956"): "1956-07-24",
    ("leis-ordinarias", "1641", "1959"): "1958-12-30", ("leis-ordinarias", "1642", "1959"): "1958-12-30",
    ("leis-ordinarias", "2160", "1961"): "1961-01-10", ("leis-ordinarias", "4115", "1968"): "1968-06-17",
    ("leis-ordinarias", "4116", "1968"): "1968-06-17", ("leis-ordinarias", "4117", "1968"): "1968-06-17",
    ("leis-ordinarias", "4118", "1968"): "1968-06-17", ("leis-ordinarias", "4732", "1977"): "1977-07-01",
    ("leis-ordinarias", "5603", "1990"): "1990-06-21", ("leis-ordinarias", "5643", "1991"): "1991-01-10",
    ("leis-ordinarias", "5714", "1992"): "1992-01-07", ("leis-ordinarias", "5715", "1992"): "1992-01-07",
    ("leis-ordinarias", "5852", "1994"): "1994-08-08", ("decretos-legislativos", "25", "1975"): "1975-04-30",
    ("decretos-legislativos", "03", "1986"): "1986-03-23", ("decretos", "2765", "1998"): "1998-04-16",
    ("decretos", "4487", "2001"): "2001-01-23", ("decretos", "4488", "2001"): "2001-01-23", ("decretos", "197", "2007"): "2007-06-11",
    ("decretos", "3967", "2024"): "2024-06-06"}
LINHAS_DA_EPIGRAFE = 14  # antes dela vêm a República, o Estado, a Assembleia e as notas do Banco de Leis


def maiusculas(texto):
    sem_marca = re.sub(r"[–—]", "-", re.sub(r"[*\\~_#>]", "", texto))
    return unicodedata.normalize("NFKD", sem_marca).encode("ascii", "ignore").decode().upper()


def iso(dia, mes, ano):
    try:
        data = dt.date(int(ano), int(mes), int(dia))
    except ValueError:
        return ""
    return data.isoformat() if data.year >= 1850 and data <= dt.date.today() else ""


def numero_do_mes(nome):
    nome = nome.replace("0", "O")  # "DEZMBRO" chega sem o "DE", que a expressão toma pela preposição
    perto = difflib.get_close_matches(nome, MESES, 1, 0.8) or difflib.get_close_matches("DE" + nome, MESES, 1, 0.8)
    return MESES[perto[0]] if perto else 0


def epigrafe(corpo, pasta):
    """(número, data) da epígrafe, que pode ocupar duas linhas; None se nenhuma das primeiras linhas é uma epígrafe com data.

    Só vale a da espécie da norma: no decreto legislativo, "Lei nº 5.207 de 18.12.84" é citação."""
    linhas = [ln for ln in corpo.split("\n") if ln.strip() and not ln.startswith(("# ", "> "))][:LINHAS_DA_EPIGRAFE]
    inicio = re.compile(ESPECIES[pasta] + NUMERO)
    for k in range(len(linhas)):
        junto = re.sub(r"\s+", "", maiusculas(" ".join(linhas[k : k + 2])))
        # "(*) LEI Nº 1.360": a chamada de nota vem antes da epígrafe
        m = inicio.match(re.sub(r"^\W+", "", junto.replace("ASSEMBLEIALEGISLATIVA-ASSESSORIATECNICA", "")))
        if not m:
            continue
        resto = m.string[m.end() :]
        d, c = EXTENSO.match(resto), CURTA.match(resto)
        data = d and iso(d[1], numero_do_mes(d[2]), d[3].replace(".", ""))
        if not data and c:
            data = iso(c[1], c[2], int(c[3]) + (0 if len(c[3]) == 4 else 1900 if int(c[3]) > dt.date.today().year % 100 else 2000))
        if data:
            return m[1].replace(".", ""), data
    return None


def fechos(corpo):
    """Datas das linhas de fecho ("Palácio do Governo do Estado do Pará, 2 de julho de 1998")."""
    linhas = (ln for ln in map(maiusculas, corpo.split("\n")) if not re.search(r"ASSESSORIA TECNICA|A PARTIR D", ln))
    achados = map(FECHO.search, linhas)
    return {data for data in (iso(m[1], MESES[m[2]], m[3].replace(".", "")) for m in achados if m) if data}


def mesmo_numero(da_epigrafe, numero):
    """`numero` como a listagem o escreve: "5810", "548B", "55 - 1", "06_1"."""
    return da_epigrafe.lstrip("0") == re.sub(r"\D", "", re.split(r"[ _]", numero)[0]).lstrip("0")


def data_da_norma(corpo, pasta, numero, ano):
    """(AAAA-MM-DD ou "", de onde): a da epígrafe, se o número dela é o da norma; sem epígrafe, a do único fecho do ano.

    Qualquer lei citada no texto traz data no mesmo formato: por isso a epígrafe de outro número não dá data, nem o fecho
    de outro ano. Se a epígrafe diz um ano que não é o da listagem e o fecho diz o da listagem, vale o fecho."""
    if (pasta, numero, ano) in DATAS_CONFERIDAS:
        return DATAS_CONFERIDAS[pasta, numero, ano], "conferida"
    lida, datas = epigrafe(corpo, pasta), fechos(corpo)
    do_ano = {d for d in datas if d[:4] == ano}
    if lida and not mesmo_numero(lida[0], numero):
        return "", "epígrafe de outro número"
    if lida and (lida[1][:4] == ano or lida[1] in datas or len(do_ano) != 1):
        return lida[1], "epígrafe"
    if len(do_ano) == 1:
        return do_ano.pop(), "fecho"
    return "", "nenhuma"


def processar(it):
    pasta, nome, prefixo = TIPOS[it["tipo"]]
    if not it["pdf"]:
        return "sem_texto", {"norma": f"{nome} {it['numero']}/{it['ano']}", "ementa": it["ementa"], "motivo": "a listagem não traz o arquivo"}
    ano = it["ano"] or "sem-ano"
    arq_id = re.sub(r"\W+", "-", os.path.splitext(os.path.basename(it["pdf"]))[0])[-40:]
    slug = f"{prefixo}-{it['numero'] or 'sn'}-{ano}-{arq_id}"
    # alguns PDFs da ALEPA trazem o ano truncado na própria URL (lei9016_202_85959.pdf). Nesse caso o ano sai da
    # epígrafe do texto, o que só se sabe depois de baixar; o ato já gravado está numa das pastas de ano, com o mesmo nome.
    truncado = not re.fullmatch(r"\d{4}", ano)
    if truncado:
        if glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, pasta, "*", glob.escape(slug) + ".md")):
            return "pulado", None
    else:
        md, fonte = caminhos(UF, pasta, ano, slug)
        if os.path.exists(md):
            return "pulado", None
    url = f"{BASE}/{it['pdf']}"
    st, doc, ctype = guardado("arquivos", os.path.basename(it["pdf"]), url)
    if st != 200 or not doc:
        return "sem_texto", {"pdf": it["pdf"], "http": st}
    corpo, motivo = documento_para_md(doc, url, ctype)
    if corpo is None:
        return "sem_texto", {"pdf": it["pdf"], "norma": f"{nome} {it['numero']}/{ano}", "motivo": motivo}
    lida = epigrafe(corpo, pasta)
    if truncado and lida and mesmo_numero(lida[0], it["numero"]):
        ano = lida[1][:4]
    data, _ = data_da_norma(corpo, pasta, it["numero"], ano)
    if truncado:
        md, fonte = caminhos(UF, pasta, ano, slug)
    titulo = f"{nome} nº {it['numero']}, de {ano}"
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", nome),
        ("numero", it["numero"]),
        ("data", data),
        ("ano", ano),
        ("ementa", it["ementa"]),
        ("versao_texto", "PDF do Banco de Leis da ALEPA"),
        ("fonte", url),
    ]
    gravar(md, fonte, doc, meta, f"# {titulo}\n\n{corpo}")
    return "ok", None


# ------------------------------------------------------------------------------------------------- datas já publicadas
def conferir_datas(aplicar):
    """Preenche a data que faltava e corrige a que a epígrafe desmente.

    Fica como está o ato cuja data já foi conferida (scripts/dados/datas-conferidas-estaduais.json): a conferência leu
    a epígrafe, o fecho, as normas vizinhas e as que citam o ato, e vale mais que a epígrafe sozinha."""
    conta = collections.Counter()
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    conferidas = datas_conferidas()[1]
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "[a-z]*", "*", "*.md"))):
        if os.path.relpath(caminho, RAIZ_ESTADUAIS) in conferidas:
            conta["conferida em datas-conferidas-estaduais.json"] += 1
            continue
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        cabecalho, _, corpo = texto.partition("\n---\n")
        numero = json.loads(re.search(r"^numero: (.*)$", cabecalho, re.M)[1])
        gravada = re.search(r"^data: (.*)$", cabecalho, re.M)[1].strip('"')
        pasta, ano = caminho.split(os.sep)[-3:-1]
        if pasta not in ESPECIES:
            continue
        data, origem = data_da_norma(corpo, pasta, numero, ano)
        if not data and origem != "conferida":
            conta[f"{'com data' if gravada else 'sem data'}: {origem}"] += 1
            continue
        if data == gravada or gravada and origem == "fecho":
            conta["igual" if data == gravada else "fecho difere"] += 1
            continue
        conta[f"{'corrigida' if gravada else 'preenchida'}: {origem}"] += 1
        if gravada:
            print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {gravada} -> {data or 'sem data'}", flush=True)
        if aplicar:
            novo = re.sub(r"^data: .*$", f"data: {data or chr(34) * 2}", cabecalho, count=1, flags=re.M)
            with open(caminho + ".tmp", "w", encoding="utf-8") as f:
                f.write(novo + "\n---\n" + corpo)
            os.replace(caminho + ".tmp", caminho)
    print(f"[{UF}]", dict(conta), flush=True)


# --------------------------------------------------------------------------------------------- arquivos substituídos
def palavras(texto):
    return len(re.findall(r"\w+", texto))


def substituidos(itens, aplicar):
    """Retira o ato publicado cujo arquivo saiu da listagem quando ela traz o mesmo ato (espécie, número, ano e data) em
    outro arquivo, já publicado: a ALEPA troca o arquivo de um ato sem mudar o resto da linha. O antigo fica se o novo
    não traz nem metade das palavras dele."""
    listados = {it["pdf"] for it in itens}
    atos = collections.defaultdict(list)
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "[a-z]*", "*", "*.md"))):
        pasta, ano = caminho.split(os.sep)[-3:-1]
        if pasta not in ESPECIES:
            continue
        with open(caminho, encoding="utf-8") as f:
            cabecalho, _, corpo = f.read().partition("\n---\n")
        numero = json.loads(re.search(r"^numero: (.*)$", cabecalho, re.M)[1])
        data = re.search(r"^data: (.*)$", cabecalho, re.M)[1].strip('"')
        pdf = re.search(r"^fonte: (.*)$", cabecalho, re.M)[1].strip('"').removeprefix(BASE + "/")
        atos[pasta, re.sub(r"\s+", "", numero).lstrip("0"), ano, data].append((caminho, pdf in listados, palavras(corpo)))
    conta = collections.Counter()
    for grupo in atos.values():
        ficam = [a for a in grupo if a[1]]
        for caminho, listado, n in grupo:
            if listado or not ficam:
                continue
            if max(a[2] for a in ficam) * 2 < n:
                conta["fica: o arquivo novo traz menos da metade do texto"] += 1
                print(f"[{UF}] fica {os.path.relpath(caminho, RAIZ_ESTADUAIS)}: o arquivo novo traz menos da metade do texto", flush=True)
                continue
            conta["retirado"] += 1
            print(f"[{UF}] {os.path.relpath(caminho, RAIZ_ESTADUAIS)} -> {os.path.basename(ficam[0][0])}", flush=True)
            if aplicar:
                os.remove(caminho)
    print(f"[{UF}]", dict(conta), flush=True)


if __name__ == "__main__":
    if "--substituidos" in sys.argv:
        substituidos(indice()[0], aplicar="--aplica" in sys.argv)
        sys.exit()
    if "--datas" in sys.argv:
        conferir_datas(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens, sem_arquivo = indice(refazer="--refazer" in sys.argv)
    print(f"[{UF}] {len(itens)} atos no índice e {len(sem_arquivo)} sem arquivo", flush=True)
    itens += sem_arquivo
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar, workers=3)
