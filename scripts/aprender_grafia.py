#!/usr/bin/env python3
"""Aprende, nas ementas que a fonte não escreve em maiúsculas, como se escreve cada palavra, e grava site/grafia.tsv.

    python3 -I scripts/aprender_grafia.py --cache catalogo.jsonl.gz

O cache é o de catalogo_site.py, que usa a tabela em em_caixa_normal(). Ela tem dois blocos, separados por uma linha em branco:
o das letras ("credito", "crédito") e o da caixa ("maria", "Maria"). Cada linha traz a palavra, ou uma vizinhança dela
(catalogo_site.vizinhancas), a grafia mais comum ali e a certeza, em décimos de log-chance: 0 é meio a meio, 40 são 98%.
A vizinhança só entra se a palavra tem mais de uma grafia e se ali a chance é outra.

Depois de gravar uma tabela nova, aumente VERSAO_DA_GRAFIA em catalogo_site.py, para as ementas serem convertidas de novo.
"""
import argparse
import collections
import gc
import gzip
import json
import math
import multiprocessing
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogo_site as cat  # noqa: E402

PROCESSOS = max(1, min(12, (os.cpu_count() or 2) - 2))
# (vezes que a grafia, e a vizinhança, têm de aparecer; quanto a vizinhança tem de mudar a log-chance)
LETRAS, CAIXA = (5, 40, 1.5), (3, 40, 1.0)


def ementas(cache):
    """As ementas do cabeçalho escritas em caixa normal, sem repetição."""
    vistas = set()
    with gzip.open(cache, "rt", encoding="utf-8") as f:
        next(f)
        for linha in f:
            _titulo, ementa, _data, _numero, _tipo, marcas, _municipio = json.loads(linha.partition("\t")[2])
            if marcas & (cat.INICIO_DO_TEXTO | cat.OCR | cat.EM_MAIUSCULAS) or len(ementa) < 20 or ementa in vistas:
                continue
            letras = [c for c in ementa if c.isalpha()]
            if 2 * sum(c.isupper() for c in letras) <= len(letras):
                vistas.add(ementa)
    return sorted(vistas)


def contar(textos):
    """Quantas vezes aparece cada grafia: {palavra: {grafia: vezes}} e {vizinhança: {grafia: vezes}}, das letras e da caixa."""
    letras, letras_ali, caixa, caixa_ali = contas = [collections.defaultdict(collections.Counter) for _ in range(4)]
    for texto in textos:
        lidas = list(cat.palavras(texto))
        if sum(len(p.achado[0]) > 1 and p.achado[0] == p.achado[0].capitalize() and p.chave in cat.LIGACAO and not p.inicio for p in lidas) >= 2:
            continue   # "Dispõe Sobre a Criação Do Conselho"
        forma = "^"
        for p in lidas:
            g = p.achado[0]
            minusculas = g.lower()
            letras[p.chave][minusculas] += 1
            for v in cat.vizinhancas(p.chave, p):
                letras_ali[v][minusculas] += 1
            antes, alta, depois = (len(w) > 1 and w.isupper() for w in (p.lados[0], g, p.lados[1]))
            # a caixa não se aprende no começo da frase, em trecho de maiúsculas ("a RÁDIO CLUBE LTDA") nem em destaque ("fica CRIADO")
            if minusculas not in cat.LIGACAO and not (p.inicio or g.isupper() and (antes or depois) or alta and len(g) > 6):
                g = sys.intern(g)
                caixa[minusculas][g] += 1
                for v in cat.vizinhancas(minusculas, p, forma):
                    caixa_ali[v][g] += 1
            if p.chave not in cat.LIGACAO:
                forma = "^" if p.inicio else "A" if g[0].isupper() else "a"
    return [dict(c) for c in contas]


def somar(partes):
    total = [collections.defaultdict(collections.Counter) for _ in range(4)]
    for contas in partes:
        for soma, conta in zip(total, contas):
            for chave, vezes in conta.items():
                soma[chave].update(vezes)
    return total


def log_chance(p):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def palavra_da(vizinhanca):
    """"de janeiro", "janeiro de>", "rio~janeiro" e "A-janeiro" falam todas de "janeiro"."""
    if vizinhanca[:2] in ("A+", "A-", "a+", "a-", "^+", "^-"):
        return vizinhanca[2:]
    return vizinhanca.split(" ")[0] if vizinhanca.endswith(">") else vizinhanca.replace("~", " ").split(" ")[-1]


def tabela(gerais, ali, vezes, vezes_ali, mudanca):
    """{palavra ou vizinhança: (grafia, log-chance)}"""
    linhas, variam = {}, {}
    for palavra, contagem in gerais.items():
        total = sum(contagem.values())
        grafias = {g: n for g, n in contagem.items() if n >= max(vezes, .005 * total)}
        if not grafias:
            continue
        comum = max(grafias, key=lambda g: (grafias[g], g))
        linhas[palavra] = comum, log_chance((grafias[comum] + .5) / (total + 1))
        if len(grafias) > 1:
            variam[palavra] = grafias, total
    for vizinhanca, contagem in ali.items():
        grafias, total = variam.get(palavra_da(vizinhanca), ((), 0))
        n = sum(contagem.values())
        comum = max((g for g in contagem if g in grafias), key=lambda g: (contagem[g], g), default=None)
        if n < vezes_ali or comum is None:
            continue
        geral = grafias[comum] / total
        chance = log_chance((contagem[comum] + 2 * geral) / (n + 2))
        if abs(chance - log_chance(geral)) >= mudanca:
            linhas[vizinhanca] = comum, chance
    return linhas


def bloco(linhas):
    return "".join(f"{chave}\t{g}\t{round(10 * chance)}\n" for chave, (g, chance) in sorted(linhas.items()))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", required=True, help="o catalogo.jsonl.gz de catalogo_site.py")
    ap.add_argument("--saida", default=cat.GRAFIA)
    args = ap.parse_args(argv)
    textos = ementas(args.cache)
    gc.disable()   # são milhões de contadores que ficam até o fim: procurar ciclos entre eles só gasta tempo
    with multiprocessing.get_context("fork").Pool(PROCESSOS) as processos:
        letras, letras_ali, caixa, caixa_ali = somar(processos.imap_unordered(contar, [textos[i::PROCESSOS] for i in range(PROCESSOS)]))
    das_letras = tabela(letras, letras_ali, *LETRAS)
    # a palavra que nunca leva acento só ocupa linha se há dúvida
    das_letras = {k: (g, chance) for k, (g, chance) in das_letras.items() if k != g or chance < 6}
    da_caixa = tabela(caixa, caixa_ali, *CAIXA)
    with open(args.saida, "w", encoding="utf-8") as f:
        f.write(bloco(das_letras) + "\n" + bloco(da_caixa))
    print(f"{len(textos)} ementas; {len(das_letras)} linhas de letras e {len(da_caixa)} de caixa; {os.path.getsize(args.saida) / 1e6:.2f} MB", file=sys.stderr)


if __name__ == "__main__":
    main()
