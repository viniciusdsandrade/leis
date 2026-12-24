"""Salvador: troca, nas normas tiradas do Diário Oficial, o endereço do Dioly pelo do arquivo da prefeitura.

O Dioly, de onde veio o texto (`baixar_dioly.py`), saiu do ar em dezembro de 2026, e o Diário passou para
dom.salvador.ba.gov.br, com as edições antigas em `/diario/arquivo`. A edição é a mesma quando batem o número e a data, e só há uma
assim no arquivo. O PDF de lá foi regravado pela prefeitura: tem as mesmas páginas e o mesmo texto, mas outros bytes. Por isso o endereço
do arquivo que foi lido, o do `sha256_pdf`, passa para `fonte_original`.

    python3 -I scripts/enderecos_dom_salvador.py --indice   # baixa a lista de edições (uns 25 minutos)
    python3 -I scripts/enderecos_dom_salvador.py            # conta o que muda
    python3 -I scripts/enderecos_dom_salvador.py --gravar   # e grava

O índice fica em `municipais/_indice/dom-salvador/edicoes.jsonl`. O arquivo ainda não tem 2025 nem o Diário do Legislativo: quando tiver,
é apagar o índice e rodar de novo.
"""
import collections
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robots_txt import RedeConformeRobots  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDICE = os.path.join(RAIZ, "municipais", "_indice", "dom-salvador", "edicoes.jsonl")
ARQUIVO = "https://dom.salvador.ba.gov.br/diario/arquivo?tipo_documento=edicao&page="
DIOLY = "https://portal-api.dioly.com.br/"
NOME = re.compile(r"_dom-(\d+)-(\d\d)-(\d\d)-(20\d\d)(?:-\d|_\(\d+\))?\.pdf$|_dom-(20\d\d)-(\d\d)-(\d\d)-(\d+)\.pdf$", re.I)
CAMPO = re.compile(r'(?m)^(fonte|fonte_texto): "?(' + re.escape(DIOLY) + r'[^"\n]+)"?$')


def edicao(endereco):
    """(número, data) da edição do Executivo que o nome do arquivo do Dioly traz, ou None."""
    m = NOME.search(endereco)
    if not m:
        return None
    return (int(m[1]), f"{m[4]}-{m[3]}-{m[2]}") if m[1] else (int(m[8]), f"{m[5]}-{m[6]}-{m[7]}")


def por_edicao(paginas):
    """{(número, data): endereço do PDF}, só da edição que é única com esse número e essa data."""
    achadas = collections.defaultdict(set)
    for pagina in paginas:
        for d in pagina["documentos"]:
            achadas[d["numero_edicao"], d["data_edicao"]].add(d["pdf_url"])
    return {chave: next(iter(v)) for chave, v in achadas.items() if len(v) == 1}


def trocar(cabecalho, edicoes):
    """O cabeçalho com o endereço novo e, em `fonte_original`, o do arquivo que foi lido."""
    if "\nfonte_original:" in cabecalho:
        return cabecalho

    def novo(m):
        endereco = edicoes.get(edicao(m[2]))
        if not endereco:
            return m[0]
        return f'{m[1]}: "{endereco}"' + (f'\nfonte_original: "{m[2]}"' if m[1] == "fonte" else "")
    return CAMPO.sub(novo, cabecalho)


def ler_pagina(dados):
    return json.loads(html.unescape(re.search(r'data-page="([^"]+)"', dados.decode("utf-8"))[1]))["props"]["documentos"]


def baixar_indice():
    os.makedirs(os.path.dirname(INDICE), exist_ok=True)
    rede, n, ultima, linhas = RedeConformeRobots(rps=1 / 3), 1, 1, []
    while n <= ultima:
        st, dados = rede.get(f"{ARQUIVO}{n}")[:2]
        if st != 200:
            raise SystemExit(f"página {n}: HTTP {st}")
        lista = ler_pagina(dados)
        ultima = lista["last_page"]
        linhas.append(json.dumps({"pagina": n, "total": lista["total"], "documentos": lista["data"]}, ensure_ascii=False) + "\n")
        n += 1
    with open(INDICE, "w", encoding="utf-8") as f:
        f.writelines(linhas)


def main():
    if "--indice" in sys.argv:
        baixar_indice()
    with open(INDICE, encoding="utf-8") as f:
        edicoes = por_edicao(map(json.loads, f))
    conta = collections.Counter()
    for pasta, _, nomes in os.walk(os.path.join(RAIZ, "municipais", "BA", "salvador")):
        for caminho in (os.path.join(pasta, x) for x in nomes if x.endswith(".md")):
            with open(caminho, encoding="utf-8", newline="") as f:
                texto = f.read()
            cabecalho, sep, corpo = texto.partition("\n---\n")
            if not CAMPO.search(cabecalho):
                continue
            novo = trocar(cabecalho, edicoes)
            conta["troca" if novo != cabecalho else "sem edição no arquivo"] += 1
            if novo != cabecalho and "--gravar" in sys.argv:
                with open(caminho, "w", encoding="utf-8", newline="") as f:
                    f.write(novo + sep + corpo)
    print(dict(conta))


if __name__ == "__main__":
    main()
