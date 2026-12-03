"""Rio Grande do Norte — Assembleia Legislativa (www.al.rn.leg.br/legislacao).

Índice: páginas /legislacao/leis-ordinarias?page=N e /legislacao/leis-complementares?page=N (agrupadas por ano).
Texto: PDF de cada lei (storage/legislacao/...). O acervo do site começa em 1994.
Número e espécie saem do título da listagem. A data é a da epígrafe do próprio número, que costuma ser a da assinatura, quando
o título traz a da publicação; se o fecho repete a do título e desmente a da epígrafe, fica a do título. Sem epígrafe legível
(a página do Diário Oficial digitalizada), fica a do título.

    python3 -I scripts/estados/rn.py [N] [--refazer]            coleta (--refazer refaz o índice)
    python3 -I scripts/estados/rn.py --cabecalhos [--aplica]    número, data e pasta dos atos publicados
"""
import collections
import datetime as dt
import glob
import html as htmllib
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, documento_para_md, executar, gravar  # noqa: E402
from datas import mes_do_nome, numero_flexivel  # noqa: E402

UF = "RN"
B = "https://www.al.rn.leg.br"
LISTAS = {
    "leis-ordinarias": ("leis-ordinarias", "Lei Ordinária", "lei"),
    "leis-complementares": ("leis-complementares", "Lei Complementar", "lc"),
    # a Assembleia publica também as resoluções da Casa nesta mesma forma de listagem
    "resolucoes": ("resolucoes", "Resolução", "res"),
}
CONSTITUICAO = f"{B}/documentos/Constituicao_Estadual-2023 - 2024.pdf"
ITEM = re.compile(r"<li class=\"list-group-item\">\s*<a href='([^']+)'[^>]*>\s*(?:<i[^>]*></i>)?\s*(.*?)</a>\s*(?:<br\s*/?>)?(.*?)</li>", re.S)
rede = Rede(rps=3, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})

# espécie -> (como o título a traz, pasta, tipo, prefixo do arquivo, como a epígrafe a traz)
ESPECIES = {
    "emenda": (r"Emenda\s+Const", "emendas-constitucionais", "Emenda Constitucional", "ec", r"EMENDA\s+(?:CONSTITUCIONAL|À\s+CONSTITUIÇÃO)"),
    "ordinária": (r"\bOrd", "leis-ordinarias", "Lei Ordinária", "lei", r"LEI(?!\s*COMPL)(?:\s+ORDINÁRIA)?"),
    "complementar": (r"\bComp", "leis-complementares", "Lei Complementar", "lc", r"LEI\s+COMPL[A-Z]*"),
    "resolução": (r"\bResolu", "resolucoes", "Resolução", "res", r"RESOLU[ÇC][ÃA]O"),
}
NUMERO = re.compile(r"(?:n\s*[º°o]?\.?|Comp\.?|Complementar|Ord\.?|Ordin[áa]ria|Constitucional\s*-)\s*(\d[\d.]*\d|\d)", re.I)
CURTA = re.compile(r"\b(\d{1,2})(?:º|Âº|°)?\s*[./]\s*(\d{1,2})(?:\s*[./]\s*(\d{4}|\d{2})|(\d{4}))(?!\d)")
EXTENSO = r"(\d{1,2})\s*[º°ºoO]?\s*(?:DE\s+)?([A-ZÀ-Ý]{4,12}?)\s*(?:DE\s*)?((?:19|20)\d{2})\b"
FECHO = re.compile(r"(?:Pal[áa]cio|Despachos|Sala das Sess|Plen[áa]rio|Natal)[^\n]{0,120}?\b" + EXTENSO, re.I)
# o ano (ou o mês) da epígrafe e do fecho contraria a sequência da numeração; o do título, não
TITULO_CERTO = {"10.966", "10.967", "12.231", "12.232", "12.233", "12.234", "12.235"}
# fim do nome do arquivo -> data que a listagem traz errada ou não traz, conferida na página do Diário Oficial, na lei principal
# ou nos atos que citam este
DATAS_CONFERIDAS = {"7.098": "1997-12-16", "7.740": "1999-08-30", "c9jnttdoyc": "2019-11-14", "mykoc6n9xf": "2020-09-29"}


def limpar(s):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def indice(refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "listas.json")
    if os.path.exists(arq) and not refazer:
        return json.load(open(arq, encoding="utf-8"))
    itens = {}
    for lista in LISTAS:
        p = 1
        while True:
            st, dados, ctype = rede.get(f"{B}/legislacao/{lista}?page={p}", timeout=300)
            html = decodificar(dados, ctype) if st == 200 else ""
            achados = ITEM.findall(html)
            for href, titulo, ementa in achados:
                titulo = limpar(titulo)
                if href.lower().endswith(".pdf") and not titulo.lower().startswith("razões de veto"):
                    itens[href] = {"lista": lista, "url": href, "titulo": titulo, "ementa": limpar(ementa)}
            ultima = max([int(x) for x in re.findall(rf"{lista}\?page=(\d+)", html)] or [p])
            if p >= ultima:
                break
            p += 1
        print(f"[{UF}] índice {lista}: {sum(1 for i in itens.values() if i['lista'] == lista)}", flush=True)
    lista = list(itens.values()) + [{"lista": "constituicao", "url": CONSTITUICAO, "titulo": "Constituição do Estado do Rio Grande do Norte", "ementa": ""}]
    os.makedirs(pasta, exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False)
    return lista


def iso(ano, mes, dia):
    try:
        data = dt.date(int(ano), int(mes or 0), int(dia))
    except ValueError:
        return ""
    return data.isoformat() if 1835 <= data.year and data <= dt.date.today() else ""


def especie_do_titulo(titulo, lista):
    for nome, (no_titulo, *_) in ESPECIES.items():
        if re.search(no_titulo, titulo, re.I):
            return nome
    return {"leis-ordinarias": "ordinária", "leis-complementares": "complementar", "resolucoes": "resolução"}[lista]


def do_titulo(titulo, ementa=""):
    """(número, data, data como está) do título da listagem; o anexo publicado à parte traz a data na ementa."""
    m = NUMERO.search(titulo)
    numero, resto = (m[1], titulo[m.end():]) if m else ("", titulo)
    for texto in (resto, ementa if "anexo" in titulo.lower() else ""):
        m = CURTA.search(texto)
        if m:
            ano = int(m[3] or m[4])
            ano += 0 if ano > 99 else 2000 if ano < 90 else 1900
            return numero, iso(ano, m[2], m[1]), f"{ano}-{int(m[2]):02d}-{int(m[1]):02d}"
        m = re.search(EXTENSO, texto, re.I)
        mes = m and mes_do_nome(m[2])
        if mes:
            return numero, iso(m[3], mes, m[1]), f"{m[3]}-{mes:02d}-{int(m[1]):02d}"
    return numero, "", ""


def epigrafe(corpo, numero, especie):
    """Data da epígrafe do próprio número: espécie, número e data em seguida."""
    padrao = rf"\b{ESPECIES[especie][4]}\s*N?\s*[º°ºoO.\s]*{numero_flexivel(numero.replace('.', ''))}\s*[,.:–-]*\s*(?:DE\s*)?{EXTENSO}"
    for m in re.finditer(padrao, corpo, re.I):
        data = iso(m[3], mes_do_nome(m[2], True), m[1])
        if data:
            return data
    return ""


def fechos(corpo):
    return {iso(ano, mes_do_nome(mes, True), dia) for dia, mes, ano in FECHO.findall(corpo)} - {""}


def data_da_norma(corpo, numero, no_titulo, especie):
    plano = re.sub(r"[*\\#>~]", "", corpo)
    no_texto = epigrafe(plano, numero, especie) if numero else ""
    if not no_texto or no_texto == no_titulo or numero in TITULO_CERTO:
        return no_titulo or no_texto
    assinados = fechos(plano)
    return no_titulo if no_titulo in assinados and no_texto not in assinados else no_texto


def identidade(titulo, ementa, url, corpo, lista):
    """(pasta, prefixo, tipo, número, data, data na fonte) do ato."""
    especie = especie_do_titulo(titulo, lista)
    _, pasta, tipo, prefixo, _ = ESPECIES[especie]
    numero, no_titulo, na_fonte = do_titulo(titulo, ementa)
    data = DATAS_CONFERIDAS.get(fim_do_arquivo(url)) or data_da_norma(corpo, numero, no_titulo, especie)
    return pasta, prefixo, tipo, numero, data, na_fonte if na_fonte != data else ""


def fim_do_arquivo(url):
    return os.path.splitext(os.path.basename(url))[0][-10:]


def destino(pasta, prefixo, numero, data, url):
    ano = data[:4] or (re.search(r"/(\d{4})/", url) or [None, "sem-ano"])[1]
    return pasta, ano, f"{prefixo}-{numero.replace('.', '') or 'sn'}-{data or ano}-{fim_do_arquivo(url)}"


def publicados():
    """endereço do PDF -> arquivo, dos atos do acervo."""
    saida = {}
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "[a-z]*", "*", "*.md"))):
        with open(caminho, encoding="utf-8") as f:
            m = re.search(r"^fonte: (.*)$", f.read(8000), re.M)
        saida.setdefault(json.loads(m[1]), []).append(caminho)
    return saida


def endereco(href):
    """O endereço que a fonte entrega: há nomes com espaço e com acento, e a listagem de 2023 repete uma pasta do caminho."""
    return urllib.parse.quote(href.replace("/storage/legislacao/legislacao/", "/storage/legislacao/"), safe=":/%")


def processar(it):
    url = endereco(it["url"])
    if url in ja_publicados:
        return "pulado", None
    st, doc, ctype = rede.get(url, timeout=300)
    if st != 200 or not doc:
        return "sem_texto", {"url": url, "http": st}
    corpo, motivo = documento_para_md(doc, url, ctype)
    if corpo is None:
        return "sem_texto", {"url": url, "titulo": it["titulo"], "motivo": motivo}
    titulo = it["titulo"]
    if it["lista"] == "constituicao":
        tipo, numero, data, data_na_fonte = "Constituição Estadual", "", "1989-10-03", ""
        md, fonte = caminhos(UF, "constituicao", "1989", "constituicao-rn")
    else:
        pasta, prefixo, tipo, numero, data, data_na_fonte = identidade(titulo, it["ementa"], url, corpo, it["lista"])
        md, fonte = caminhos(UF, *destino(pasta, prefixo, numero, data, url))
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", tipo),
        ("numero", numero),
        ("data", data),
        ("ementa", it["ementa"]),
        ("versao_texto", "PDF da Assembleia Legislativa"),
        ("fonte", url),
    ]
    if data_na_fonte:
        meta.append(("data_na_fonte", data_na_fonte))
    if os.path.exists(md):
        return "pulado", None
    gravar(md, fonte, doc, meta, f"# {titulo}\n\n{corpo}")
    return "ok", None


def conferir_cabecalhos(aplicar):
    """Número, data e pasta dos atos publicados, pelo título, pela epígrafe e pelo fecho."""
    conta, raiz = collections.Counter(), os.path.dirname(RAIZ_ESTADUAIS)
    for url, copias in publicados().items():
        caminho = copias[0]
        if len(copias) > 1:
            raise FileExistsError(f"{url}: {copias}")
        pasta, ano = caminho.split(os.sep)[-3:-1]
        if pasta == "constituicao":
            continue
        with open(caminho, encoding="utf-8") as f:
            cab, _, resto = f.read().partition("\n---\n")
        campo = {k: json.loads(v) if v.startswith('"') else v for k, v in re.findall(r"^(\w+): (.*)$", cab, re.M)}
        _, _, corpo = resto.partition("\n\n")
        pasta_certa, prefixo, tipo, numero, data, na_fonte = identidade(campo["titulo"], campo["ementa"], url, corpo, pasta)
        numero = campo["numero"] or numero
        # o arquivo só muda de nome quando o nome não traz o número ou a pasta não é a do ano
        mudar = not campo["numero"] or (pasta, ano) != (pasta_certa, data[:4])
        novo = os.path.join(RAIZ_ESTADUAIS, UF, *destino(pasta_certa, prefixo, numero, data, url)) + ".md" if mudar else caminho
        for rotulo, antes, depois in (("número", campo["numero"], numero), ("data", campo["data"], data), ("tipo", campo["tipo"], tipo)):
            if antes != depois:
                conta[f"{rotulo} {'corrigido' if antes else 'preenchido'}"] += 1
                if antes:
                    print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {rotulo} {antes} -> {depois}", flush=True)
        conta["arquivo movido" if novo != caminho else "arquivo no lugar"] += 1
        if novo != caminho and os.path.exists(novo):
            raise FileExistsError(novo)
        if not data or not numero:
            print(f"[{UF}] {os.path.relpath(caminho, raiz)}: número {numero!r}, data {data!r}", flush=True)
        if not aplicar:
            continue
        linhas = [ln for ln in cab.split("\n") if not ln.startswith("data_na_fonte: ")]
        for nome, valor in (("tipo", json.dumps(tipo, ensure_ascii=False)), ("numero", json.dumps(numero)), ("data", data or '""')):
            linhas = [f"{nome}: {valor}" if ln.startswith(f"{nome}: ") else ln for ln in linhas]
        if na_fonte:
            linhas.insert(next(i for i, ln in enumerate(linhas) if ln.startswith("fonte: ")) + 1, f'data_na_fonte: "{na_fonte}"')
        os.makedirs(os.path.dirname(novo), exist_ok=True)
        os.replace(caminho, novo)
        with open(novo + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(linhas) + "\n---\n" + resto)
        os.replace(novo + ".tmp", novo)
    print(f"[{UF}]", dict(conta), flush=True)


if __name__ == "__main__":
    if "--cabecalhos" in sys.argv:
        conferir_cabecalhos(aplicar="--aplica" in sys.argv)
        sys.exit()
    ja_publicados = publicados()
    itens = indice(refazer="--refazer" in sys.argv)
    print(f"[{UF}] {len(itens)} normas no índice", flush=True)
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar, workers=3)
