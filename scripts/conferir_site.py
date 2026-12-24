#!/usr/bin/env python3
"""Confere o site gerado antes de publicar. Se algo reprova, o que está no ar fica como está.

    python3 -I scripts/conferir_site.py PASTA [--pedaco] [--no-ar ESTADO.json] [--aceitar-queda]

Reprova: link do site que não leva a arquivo nenhum; página sem a CSP, ou com script ou estilo embutido que ela recusaria; CPF inteiro; letra invisível;
arquivo essencial que falta; site maior do que o GitHub Pages aceita com folga; e, com --no-ar, menos normas ou menos páginas do que as
que estão no ar, além de QUEDA_MAXIMA. ESTADO.json é o dados/<versão>/estado.json do site publicado, que o workflow baixa: aqui não há
pedido à rede. A queda que é de propósito passa com --aceitar-queda: no GitHub, "Run workflow" traz a opção.
Com --pedaco, o site é o de --escopo: não confere os links, porque os menus levam também ao que ficou de fora.
"""
import argparse
import base64
import collections
import functools
import gzip
import hashlib
import json
import os
import posixpath
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from html import unescape
from urllib.parse import unquote, urlsplit

sys.path.append(os.path.dirname(os.path.abspath(__file__)))  # python3 -I não procura módulos na pasta do script
from catalogo_site import endereco_do_site, tamanho_da_pasta  # noqa: E402
from marcacao_site import CPF, INVISIVEIS, cpf_valido  # noqa: E402
from paginas_site import LIMITE_DO_SITE  # noqa: E402

QUEDA_MAXIMA = 0.03
QUASE_CHEIO = 0.97           # do espaço das páginas: daí em diante, avisa. Cheio, o gerador deixa sem página as normas do fim da fila
ESSENCIAIS = ("index.html", "404.html", "app.js", "pagina.js", "estilo.css", "sitemap.xml", "llms.txt", "dados/atual.json", ".nojekyll")
LINK = re.compile(r'\s(?:href|src|action)="([^"]*)"')
EMBUTIDO = re.compile(r"<[a-z][^<>]*\s(?:style|on[a-z]+)=")
TALVEZ_EMBUTIDO = re.compile(r"\s(?:style|on[a-z]+)=")
CODIGO = re.compile(r"<(script|style)>(.*?)</\1>", re.S)
EXEMPLOS = 5                 # quantos casos de cada problema vão para o registro


def tem_cpf(texto):
    return any(cpf_valido(m[1] + m[2] + m[3] + m[5]) for m in CPF.finditer(texto))


def problemas_da_pagina(arquivo, html, existe, raiz):
    """[(problema, detalhe)] de uma página; `existe` diz se o site tem o arquivo, e `raiz` é o começo do caminho no endereço público."""
    saida = []
    if tem_cpf(html):
        saida.append(("CPF inteiro", ""))   # o número não vai para o registro, que é público
    if INVISIVEIS.search(html):
        saida.append(("letra invisível, que só um agente lê", ""))
    pasta = posixpath.dirname(arquivo)
    for link in set(LINK.findall(html)):
        caminho = unescape(link).split("#")[0].split("?")[0]
        if not caminho or re.match(r"[a-z][a-z0-9+.-]*:|//", caminho, re.I):
            continue
        alvo = posixpath.normpath(posixpath.join(raiz, pasta, unquote(caminho))) + ("/" if caminho.endswith(("/", "/.", "/..")) or caminho in (".", "..") else "")
        if not alvo.startswith(raiz) or not existe(alvo[len(raiz):]):
            saida.append(("link quebrado", link))
    if 'http-equiv="refresh"' in html:
        return saida
    politica = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)">', html)
    if not politica:
        return saida + [("página sem a CSP", "")]
    if TALVEZ_EMBUTIDO.search(html) and EMBUTIDO.search(html):
        saida.append(("estilo ou evento embutido, que a CSP recusa", EMBUTIDO.search(html)[0][:80]))
    for _tag, codigo in CODIGO.findall(html):
        if base64.b64encode(hashlib.sha256(codigo.encode()).digest()).decode() not in politica[1]:
            saida.append(("código embutido fora da CSP", codigo[:60]))
    return saida


@functools.lru_cache(maxsize=1)
def arquivos_do_site(pasta):
    return frozenset(listar(pasta))


def conferir_arquivos(pedido):
    """[(problema, arquivo, detalhe)] de um punhado de arquivos: roda num processo à parte."""
    pasta, arquivos, raiz = pedido
    todos = arquivos_do_site(pasta)

    def existe(alvo):   # como o GitHub Pages: "lei" serve lei.html, e "pasta/" serve pasta/index.html
        if not alvo or alvo.endswith("/"):
            return alvo + "index.html" in todos
        return alvo in todos or alvo + ".html" in todos
    saida = []
    for arquivo in arquivos:
        caminho = os.path.join(pasta, arquivo)
        if arquivo.endswith(".gz"):
            with gzip.open(caminho, "rt", encoding="utf-8") as f:
                achados = [("CPF inteiro", "")] if tem_cpf(f.read()) else []
        else:
            with open(caminho, encoding="utf-8") as f:
                achados = problemas_da_pagina(arquivo, f.read(), existe, raiz)
        saida += [(problema, arquivo, detalhe) for problema, detalhe in achados]
    return saida


def listar(pasta):
    return [os.path.relpath(os.path.join(raiz, nome), pasta).replace(os.sep, "/") for raiz, _dirs, nomes in os.walk(pasta) for nome in nomes]


def estado_do_site(pasta):
    with open(os.path.join(pasta, "dados", "atual.json"), encoding="utf-8") as f:
        versao = json.load(f)["versao"]
    with open(os.path.join(pasta, "dados", versao, "estado.json"), encoding="utf-8") as f:
        return json.load(f)


def queda(novo, no_ar):
    """[problema] para cada conta que caiu além do combinado."""
    return [f"{nome}: {no_ar[chave]} no ar e {novo.get(chave) or 0} agora" for chave, nome in (("total", "normas"), ("paginas", "páginas"))
            if no_ar.get(chave) and (novo.get(chave) or 0) < no_ar[chave] * (1 - QUEDA_MAXIMA)]


def aviso_de_espaco(estado):
    """O que dizer quando o espaço das páginas acabou ou está no fim, ou None. `estado` é o estado.json."""
    e = estado.get("espaco") or {}
    if e.get("sem_pagina"):
        return f"o espaço das páginas acabou: {e['sem_pagina']} normas ficaram sem página própria"
    if e.get("limite") and e["usado"] > e["limite"] * QUASE_CHEIO:
        return f"o espaço das páginas está no fim: {e['usado'] / 1e6:.0f} de {e['limite'] / 1e6:.0f} MB"
    return None


def conferir(pasta, pedaco=False, no_ar=None, aceitar_queda=False):
    """({problema: [onde]}, arquivos, bytes); `no_ar` é o estado.json do site publicado, já lido."""
    problemas, arquivos = collections.defaultdict(list), listar(pasta)
    for nome in ESSENCIAIS:
        if nome not in arquivos:
            problemas["arquivo essencial que falta"].append(nome)
    tamanho = tamanho_da_pasta(pasta)
    if tamanho > LIMITE_DO_SITE:
        problemas["site grande demais"].append(f"{tamanho / 1e6:.0f} MB, e o limite é {LIMITE_DO_SITE / 1e6:.0f} MB")
    if "index.html" not in arquivos or "dados/atual.json" not in arquivos:
        return problemas, len(arquivos), tamanho
    endereco = endereco_do_site(os.path.join(pasta, "index.html"))
    ler = sorted(a for a in arquivos if a.endswith(".html") or re.match(r"dados/[^/]+/p/.*\.gz$", a))
    pedidos = [(pasta, ler[k:k + 200], urlsplit(endereco).path) for k in range(0, len(ler), 200)]
    with ProcessPoolExecutor() as processos:
        for achados in processos.map(conferir_arquivos, pedidos):
            for problema, arquivo, detalhe in achados:
                problemas[problema].append(f"{arquivo}: {detalhe}" if detalhe else arquivo)
    if pedaco:
        problemas.pop("link quebrado", None)
    novo = estado_do_site(pasta)
    if aviso_de_espaco(novo):
        print("::warning::" + aviso_de_espaco(novo))
    if no_ar:
        caiu = queda(novo, no_ar)
        if caiu and aceitar_queda:
            print("queda aceita: " + "; ".join(caiu))
        elif caiu:
            problemas["queda em relação ao que está no ar"] = caiu
    return problemas, len(arquivos), tamanho


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pasta", help="a pasta que catalogo_site.py gerou")
    ap.add_argument("--pedaco", action="store_true", help="o site foi gerado com --escopo: não conferir os links")
    ap.add_argument("--no-ar", metavar="ESTADO.json", help="o estado.json do site publicado, para comparar as contas")
    ap.add_argument("--aceitar-queda", action="store_true", help="publicar mesmo com menos normas ou páginas")
    args = ap.parse_args(argv)
    no_ar = None
    if args.no_ar and os.path.isfile(args.no_ar):
        with open(args.no_ar, encoding="utf-8") as f:
            no_ar = json.load(f)
    elif args.no_ar:   # fora do ar, o site precisa de uma publicação, e não de mais um motivo para não sair
        print("::warning::sem as contas do site no ar: as normas e as páginas não foram comparadas")
    problemas, arquivos, tamanho = conferir(args.pasta, args.pedaco, no_ar, args.aceitar_queda)
    for problema, onde in problemas.items():
        print(f"::error::{problema} ({len(onde)}): " + " | ".join(onde[:EXEMPLOS]))
    print(f"{arquivos} arquivos, {tamanho / 1e6:.0f} MB: " + ("não publicar" if problemas else "pode publicar"))
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
