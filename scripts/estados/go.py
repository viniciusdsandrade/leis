"""Goiás — Legisla Goiás (Casa Civil, legisla.casacivil.go.gov.br).

Índice: /api/v2/pesquisa/legislacoes?tipo_legislacao=N (15 por página).
Texto: campo `conteudo` (HTML) do detalhe /api/v2/pesquisa/legislacoes/{id}. A redação revogada vem tachada; os anexos e, em
boa parte das leis anteriores a 1980, o próprio texto estão em arquivos ligados à página.

  python3 -I scripts/estados/go.py              # índice (em cache) e baixa o que falta
  python3 -I scripts/estados/go.py --refazer    # refaz o índice antes de baixar
  python3 -I scripts/estados/go.py --reler      # relê as páginas em cache dos atos publicados e conta o que muda
  python3 -I scripts/estados/go.py --reler --aplica    # e regrava os arquivos e as pendências
"""
import base64
import collections
import datetime as dt
import gzip
import hashlib
import html as htmllib
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, caminhos, executar, gravar, yaml_str  # noqa: E402

UF = "GO"
SITIO = "https://legisla.casacivil.go.gov.br"
API = SITIO + "/api/v2/pesquisa/legislacoes"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
# id do tipo na API -> (pasta, tipo canônico, prefixo do arquivo). Os seis primeiros prefixos já
# estão gravados no acervo e não mudam: é por eles que uma nova rodada reconhece o que já existe.
# O decreto orçamentário e a portaria orçamentária abrem e remanejam crédito — são norma, e são
# quase um terço do que o Legisla Goiás publica.
TIPOS = {
    12: ("constituicao", "Constituição Estadual", "ce"),
    13: ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    1: ("leis-complementares", "Lei Complementar", "lc"),
    2: ("leis-ordinarias", "Lei Ordinária", "lei"),
    4: ("leis-delegadas", "Lei Delegada", "ld"),
    8: ("decretos-lei", "Decreto-Lei", "dl"),
    3: ("decretos", "Decreto", "dec"),
    5: ("decretos", "Decreto", "dec-orc"),
    6: ("portarias", "Portaria", "port-orc"),
    7: ("resolucoes", "Resolução", "res"),
}
SITUACOES = {1: "Em Vigor", 3: "Revogada", 4: "Revogada Parcialmente", 6: "Declarada Inconstitucional", 8: "Caducada",
             20: "Sem Efeito"}  # estado_legislacao_id, o que o detalhe traz
RESPOSTAS = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas")
rede = Rede(rps=3, headers={"User-Agent": AGENTE})


def indice(refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "legislacoes.json")
    if os.path.exists(arq) and not refazer:
        return json.load(open(arq, encoding="utf-8"))
    itens = []
    for tid in TIPOS:
        do_tipo, total, pag = {}, None, 1
        while total is None or len(do_tipo) < total:
            for espera in (0, 5, 30, 120):  # a API às vezes recusa uma página no meio da lista, e a recusa não é o fim dela
                time.sleep(espera)
                st, dados, _ = rede.get(f"{API}?page={pag}&tipo_legislacao={tid}", "application/json")
                if st == 200:
                    break
            else:
                raise RuntimeError(f"GO: a página {pag} do tipo {tid} respondeu HTTP {st}; o índice ficaria incompleto")
            resposta = json.loads(dados)
            if not resposta["resultados"]:
                break
            total = resposta["total_resultados"]
            do_tipo.update((r["id"], r) for r in resposta["resultados"])
            pag += 1
        if total and len(do_tipo) < total:
            print(f"[{UF}] tipo {tid}: a API anuncia {total} normas e listou {len(do_tipo)}", flush=True)
        itens += do_tipo.values()
        print(f"[{UF}] índice tipo {tid}: {len(itens)} acumulado", flush=True)
    os.makedirs(pasta, exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False)
    return itens


def revogada_da_situacao(situacao):
    """Só situação literal inequívoca suporta booleano de revogação integral."""
    return {"Em Vigor": False, "Revogada": True}.get(situacao)


def pagina(id_):
    """(estado HTTP, detalhe do ato) do cache ou da API."""
    arquivo = os.path.join(RESPOSTAS, f"{id_}.json.gz")
    if os.path.exists(arquivo):
        with gzip.open(arquivo, "rb") as f:
            return 200, json.loads(f.read())
    st, dados, _ = rede.get(f"{API}/{id_}", "application/json")
    if st != 200:
        return st, {}
    os.makedirs(RESPOSTAS, exist_ok=True)
    with open(arquivo + ".tmp", "wb") as f:
        f.write(gzip.compress(dados, 6))
    os.replace(arquivo + ".tmp", arquivo)
    return st, json.loads(dados)


# a fonte guarda, em parte das páginas, o código do Windows-1252 no lugar do sinal ("\x96" por "–")
CP1252 = {n: bytes([n]).decode("cp1252") for n in range(0x80, 0xA0) if n not in (0x81, 0x8D, 0x8F, 0x90, 0x9D)}
ETIQUETA = re.compile(r"""\sproductid\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)""", re.I)  # do Word, que a página não mostra
SEM_VALOR = re.compile(r"""\s(?:col|row)span\s*=\s*(?:""|'')""", re.I)


def converter(conteudo):
    """HTML do campo `conteudo` -> Markdown conferido com a página; releitura.Retida quando não sai fiel."""
    html = SEM_VALOR.sub("", ETIQUETA.sub("", conteudo)).translate(CP1252)
    return releitura.converter(html, diagramacao=True, aceitos={"pre"})


def processar(it):
    pasta, nome, prefixo = TIPOS[int(it["tipo_legislacao"]["id"])]
    numero = (it.get("numero") or "sn").replace(".", "")
    slug = f"{prefixo}-{numero}-{it['ano']}-id{it['id']}"
    md, fonte = caminhos(UF, pasta, it["ano"], slug)
    if os.path.exists(md):
        return "pulado", None
    st, d = pagina(it["id"])
    if st != 200:
        return "sem_texto", {"id": it["id"], "http": st}
    html = d.get("conteudo") or ""
    if not html.strip():
        return "sem_texto", {"id": it["id"], "motivo": "sem conteúdo"}
    try:
        corpo = converter(html)
    except releitura.Retida as e:
        return "sem_texto", {"id": it["id"], "motivo": str(e)}
    situacao = ((d.get("estado_legislacao") or it.get("estado_legislacao") or {}).get("nome")) or ""
    data = d.get("data_legislacao") or ""
    titulo = f"{nome} nº {it.get('numero') or 's/n'}, de {'/'.join(reversed(data.split('-')))}" if nome != "Constituição Estadual" else "Constituição do Estado de Goiás"
    diarios = d.get("diarios_estaduais") or []
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", nome),
        ("numero", it.get("numero") or ""),
        ("data", data),
        ("ementa", " ".join((d.get("ementa") or "").split())),
        ("situacao", situacao),
        ("revogada", revogada_da_situacao(situacao)),
        ("versao_texto", "compilada (Legisla Goiás)"),
        ("publicacao", f"DOE nº {diarios[0].get('numero')}, {diarios[0].get('data')}" if diarios and diarios[0].get("numero") else ""),
        ("fonte", f"{SITIO}/pesquisa_legislacao/{it['id']}"),
    ]
    gravar(md, fonte, html, meta, f"# {titulo}\n\n{corpo}\n")
    return "ok", None


# ---------------------------------------------------------------------------------------------------------- releitura
PENDENTES = os.path.join(RAIZ_ESTADUAIS, UF, "_anexos_pendentes.jsonl")
MOTIVOS = {
    "pagina_em_imagem_sem_transcricao":
        "A página da fonte traz só a epígrafe e a ementa: o texto do ato está no arquivo digitalizado ligado a ela, sem transcrição.",
    "anexo_em_arquivo_sem_transcricao": "A página da fonte liga a arquivo com anexo do ato, que não é transcrito.",
    "conteudo_visual_sem_transcricao": "Página da fonte com imagem no corpo do ato (tabela, figura ou mapa): o arquivo traz o texto sem ela.",
}
LEIAUTE = {"brasao_goias.gif", "ver_lei.jpg", "winzip.jpg", "icon-baixar.svg"}  # o brasão e os ícones das ligações
ENLACE = re.compile(r"<a\b([^>]*)>(.*?)</a>", re.S | re.I)
ENDERECO = re.compile(r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
ARQUIVO = re.compile(r"/arquivos/\d+|\.(?:zip|rar|pdf|docx?|xlsx?|odt|ods|rtf)\b", re.I)
ANEXO = re.compile(r"anexo|download|baixar|clique|visualizar|\blink d|modelo", re.I)
DE_OUTRO_ATO = re.compile(r"\W*vide (?!reda)", re.I)  # "Vide Lei nº 12.210, de 20-12-1993, Anexo 13"
SO_FICHA = 100  # palavras, fora a ementa: com menos que isso e uma ligação, a página só traz a epígrafe
# páginas que a Casa Civil refez depois da coleta (o ato foi revogado ou julgado em 2026): saem o timbre e notas, não o texto
REFEITAS = {"90937", "70324", "65620", "67527", "67584"}


def endereco(marca):
    m = ENDERECO.search(marca)
    return htmllib.unescape(next(x for x in m.groups() if x is not None)).strip() if m else ""


def imagens(html):
    """Endereço (ou tipo e SHA-256, se embutida) de cada imagem da página, fora o brasão e os ícones."""
    saida = []
    for marca in releitura.IMAGEM.findall(html):
        src = endereco(marca)
        if src.startswith("data:"):
            tipo, _, dados = src.partition(",")
            src = f"{tipo}, sha256 {hashlib.sha256(base64.b64decode(dados.replace('%20', ''))).hexdigest()}"
        if src.rsplit("/", 1)[-1] not in LEIAUTE:
            saida.append(src or "imagem sem endereço na página")
    return list(dict.fromkeys(saida))


def arquivos(html):
    """(endereço, rótulo, é o texto do ato) de cada arquivo que a página liga como anexo ou no lugar do texto."""
    saida = {}
    for atributos, miolo in ENLACE.findall(html):
        url = endereco(atributos)
        if not ARQUIVO.search(url):
            continue
        rotulo = " ".join(htmllib.unescape(re.sub(r"<[^>]*>", " ", miolo)).split())
        icones = {endereco(x).rsplit("/", 1)[-1] for x in releitura.IMAGEM.findall(miolo)}
        if "ver_lei.jpg" in icones or "winzip.jpg" in icones or "icon-baixar.svg" in icones or (
                ANEXO.search(rotulo) and not DE_OUTRO_ATO.match(rotulo)):
            url = url if "://" in url else f"{SITIO}/{url.lstrip('./')}"
            saida.setdefault(url, (rotulo, bool(icones & {"ver_lei.jpg", "icon-baixar.svg"})))
    return [(url, rotulo, texto) for url, (rotulo, texto) in saida.items()]


def pendencias(conteudo, md, ementa):
    """O que a página liga ou mostra e o arquivo não traz: {estado, anexos, imagens}, ou vazio."""
    html = releitura.COMENTARIO.sub("", conteudo)
    ligados, vistas = arquivos(html), imagens(html)
    so_ficha = len(re.findall(r"\w+", md)) - len(re.findall(r"\w+", ementa)) < SO_FICHA
    if not so_ficha:  # o arquivo digitalizado repete o texto da página
        ligados = [x for x in ligados if not x[2]]
    if not ligados and not vistas:
        return {}
    saida = {"estado": "pagina_em_imagem_sem_transcricao" if so_ficha and ligados else
             "anexo_em_arquivo_sem_transcricao" if ligados else "conteudo_visual_sem_transcricao"}
    if ligados:
        saida["anexos"] = [{"nome": rotulo or ("texto do ato" if texto else "arquivo"), "url": url} for url, rotulo, texto in ligados]
    if vistas:
        saida["imagens"] = vistas
    return saida


def com_situacao(cabecalho, estado):
    """O cabeçalho com a situação que a fonte dá hoje (e `revogada`, quando ela é inequívoca)."""
    atual = re.search(r'^situacao: "(.*)"$', cabecalho, re.M)
    nova = SITUACOES.get(estado)
    if not atual or not nova or nova == atual[1] or atual[1].startswith("Vigente a partir"):
        return cabecalho
    linhas = [ln for ln in cabecalho.split("\n") if not ln.startswith("revogada:")]
    onde = next(k for k, ln in enumerate(linhas) if ln.startswith("situacao:"))
    linhas[onde] = f"situacao: {yaml_str(nova)}"
    if (revogada := revogada_da_situacao(nova)) is not None:
        linhas.insert(onde + 1, f"revogada: {str(revogada).lower()}")
    return "\n".join(linhas)


def reler_ato(caminho, id_, hoje):
    """(situação, texto novo do arquivo ou None, pendências) da releitura da página em cache de um ato publicado."""
    arquivo = os.path.join(RESPOSTAS, f"{id_}.json.gz")
    if not os.path.exists(arquivo):
        return "sem página", None, {}
    with gzip.open(arquivo, "rb") as f:
        bruto = f.read()
    with open(caminho, encoding="utf-8") as f:
        cabecalho, titulo, corpo = releitura.cabecalho_e_corpo(f.read())
    d = json.loads(bruto)
    conteudo, ementa = d.get("conteudo") or "", " ".join((d.get("ementa") or "").split())
    try:
        novo = converter(conteudo)
    except releitura.Retida as e:
        situacao, novo = f"retida: {e}", corpo
    else:
        situacao = releitura.comparar(corpo, novo)
        if situacao.startswith("a página") and id_ in REFEITAS:
            situacao = "com texto novo"
    pendente = pendencias(conteudo, novo, ementa)
    if pendente:
        pendente["sha256_html"] = hashlib.sha256(bruto).hexdigest()
    cab = com_situacao(cabecalho, d.get("estado_legislacao_id"))
    if situacao in ("igual", "mesmo texto") or situacao.startswith(("a página", "retida")):
        if cab == cabecalho:
            return situacao, None, pendente
        return "só o cabeçalho", f"---\n{cab}\n---\n{titulo}\n\n{corpo}\n", pendente
    return situacao, f"---\n{releitura.novo_cabecalho(cab, [], hoje)}\n---\n{titulo}\n\n{novo}\n", pendente


def reler(aplicar):
    hoje, conta, linhas, raiz = dt.date.today().isoformat(), collections.Counter(), [], os.path.dirname(RAIZ_ESTADUAIS)
    for base, pastas, nomes in os.walk(os.path.join(RAIZ_ESTADUAIS, UF)):
        pastas[:] = sorted(x for x in pastas if not x.startswith("_"))
        for nome in sorted(nomes):
            m = re.search(r"-id(\d+)\.md$", nome)
            if not m:
                continue
            caminho = os.path.join(base, nome)
            situacao, texto, pendente = reler_ato(caminho, m[1], hoje)
            conta["a página não traz o que o arquivo tem" if situacao.startswith("a página") else situacao] += 1
            if situacao.startswith(("a página", "retida")):
                print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {situacao}", flush=True)
            if texto and aplicar:
                with open(caminho + ".tmp", "w", encoding="utf-8") as f:
                    f.write(texto)
                os.replace(caminho + ".tmp", caminho)
            if pendente:
                linhas.append({"path": os.path.relpath(caminho, raiz), "fonte": f"{SITIO}/pesquisa_legislacao/{m[1]}", **pendente})
    print(f"[{UF}]", dict(conta), dict(collections.Counter(x["estado"] for x in linhas)), flush=True)
    if aplicar:
        releitura.registrar(linhas, PENDENTES, MOTIVOS, "scripts/estados/go.py", hoje)


if __name__ == "__main__":
    if "--reler" in sys.argv:
        reler(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens = indice(refazer="--refazer" in sys.argv)
    itens.sort(key=lambda i: (str(i["ano"]), i["data_legislacao"][3:5], i["data_legislacao"][:2]), reverse=True)
    print(f"[{UF}] {len(itens)} normas no índice", flush=True)
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar)
