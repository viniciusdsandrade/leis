"""Pará — Banco de Leis da ALEPA (bancodeleis.alepa.pa.gov.br).

Índice: listagem paginada index.php?p=N (10 por página, todos os tipos; o filtro por tipo limita a 50).
Texto: PDF de cada norma (OCR quando escaneado).

Uso: python3 scripts/estados/pa.py [N] [--refazer]
     python3 scripts/estados/pa.py --datas [--aplica]   confere no texto a data dos atos publicados
"""
import collections
import datetime as dt
import difflib
import glob
import html as htmllib
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, documento_para_md, executar, gravar  # noqa: E402

UF = "PA"
BASE = "https://bancodeleis.alepa.pa.gov.br"
TIPOS = {
    "Emendas Constitucionais Estaduais": ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    "Lei Complementar": ("leis-complementares", "Lei Complementar", "lc"),
    "Lei Ordinária": ("leis-ordinarias", "Lei Ordinária", "lei"),
    # a listagem do Banco de Leis traz também estes dois, que ficavam de fora
    "Decreto Estadual": ("decretos", "Decreto", "dec"),
    "Decreto Legislativo": ("decretos-legislativos", "Decreto Legislativo", "dlg"),
}
rede = Rede(rps=2, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})
LINHA = re.compile(
    r'class="td-num">Nº ([^<]*)<small>(\d*)</small>.*?class="badge[^"]*">([^<]+)<.*?'
    r'class="td-ementa-txt"[^>]*>(.*?)</div>.*?href="(arquivos/[^"]+\.pdf)"',
    re.S,
)


def indice(refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "banco.json")
    if os.path.exists(arq) and not refazer:
        return json.load(open(arq, encoding="utf-8"))
    st, dados, _ = rede.get(f"{BASE}/index.php?p=1")
    ultima = max(int(p) for p in re.findall(r"[?&]p=(\d+)", decodificar(dados)))
    itens = {}
    for p in range(1, ultima + 1):
        for _ in range(4):
            st, dados, _ = rede.get(f"{BASE}/index.php?p={p}")
            if st == 200:
                break
        for numero, ano, tipo, ementa, pdf in LINHA.findall(decodificar(dados)):
            if tipo.strip() in TIPOS:
                itens[pdf] = {"numero": numero.strip(), "ano": ano, "tipo": tipo.strip(), "pdf": pdf,
                              "ementa": " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", ementa)).split())}
        if p % 200 == 0:
            print(f"[{UF}] índice página {p}/{ultima}: {len(itens)} leis", flush=True)
    lista = list(itens.values())
    os.makedirs(pasta, exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False)
    return lista


# ---------------------------------------------------------------------------------------------------------------- data
# A epígrafe é lida sem espaços nem acentos: os PDFs trazem "D E C R E T O Nº 2.640", "31DE MAIO", "AGÔSTO", "DE1955".
MESES = {m: i + 1 for i, m in enumerate(
    "JANEIRO FEVEREIRO MARCO ABRIL MAIO JUNHO JULHO AGOSTO SETEMBRO OUTUBRO NOVEMBRO DEZEMBRO".split())}
ESPECIES = {"leis-ordinarias": "LEI(?:ORDINARIA|DELEGADA)?", "leis-complementares": "LEI(?:COMPLEMENTAR)?", "decretos": "DECRETO(?:-?LEI)?",
            "decretos-legislativos": "DECRETOLEGISLATIVO", "emendas-constitucionais": "EMENDACONSTITUCIONAL"}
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
    ano = it["ano"] or "sem-ano"
    arq_id = re.sub(r"\W+", "-", os.path.splitext(os.path.basename(it["pdf"]))[0])[-40:]
    slug = f"{prefixo}-{it['numero'] or 'sn'}-{ano}-{arq_id}"
    # alguns PDFs da ALEPA trazem o ano truncado na própria URL (lei9016_202_85959.pdf). Nesse caso
    # o ano sai da epígrafe do texto, o que só se sabe depois de baixar — daí não haver "pulado".
    truncado = not re.fullmatch(r"\d{4}", ano)
    if not truncado:
        md, fonte = caminhos(UF, pasta, ano, slug)
        if os.path.exists(md):
            return "pulado", None
    url = f"{BASE}/{it['pdf']}"
    st, doc, ctype = rede.get(url, timeout=300)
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
    """Preenche a data que faltava e corrige a que a epígrafe desmente."""
    conta = collections.Counter()
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "[a-z]*", "*", "*.md"))):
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


if __name__ == "__main__":
    if "--datas" in sys.argv:
        conferir_datas(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens = indice(refazer="--refazer" in sys.argv)
    print(f"[{UF}] {len(itens)} leis no índice", flush=True)
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar, workers=3)
