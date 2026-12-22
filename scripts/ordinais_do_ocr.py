#!/usr/bin/env python3
"""Acerta o número do artigo e do parágrafo em que o OCR leu o "º" como algarismo: "Art. 18 ... Art. 28 ... Art. 38" são os arts. 1º, 2º e 3º.
Nos parágrafos a conta recomeça em cada artigo: "§ 19 ... § 29" são os §§ 1º e 2º.

Só muda o rótulo no começo da linha da norma que avisa que veio de OCR. O texto de PDF sem o aviso em que dois rótulos ou mais têm o mesmo defeito
também é OCR (o do escâner): muda e ganha o aviso. O número lido, `e` seguido de 0, 2, 5, 6, 8 ou 9, vira `eº` quando a
sequência prova: o rótulo de antes é o art. e-1 e o de depois é o e+1 (lidos certo ou com o mesmo erro). Na ponta da lei basta o vizinho que há, se
o último artigo tem cara de fecho ("Esta Lei entra em vigor", "Revogam-se"), e o art. 10 seguido do 11 continua 10. O número que já aparece em outro rótulo, o artigo entre aspas e o que não tem vizinho que o prove ficam como estão.

    python3 -I scripts/ordinais_do_ocr.py estaduais/PB estaduais/GO            # conta
    python3 -I scripts/ordinais_do_ocr.py estaduais/PB --gravar
"""
import argparse
import collections
import concurrent.futures
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import juntar_letras  # noqa: E402
from baixar_organicas_sapl import AVISO_CAMADA_DE_OCR  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
AVISO = re.compile(r"(?m)^> [^\n]*\bOCR\b")
ROTULO = re.compile(r"(?m)^([ \t*_]{0,4}(?:Art|ART|Artigo|ARTIGO)\b\.?[ \t]?)(\d{1,3})((?:[ \t]?[º°ª]|[Qq?\"'](?=[ \t.–-]))?)(?![\d,/-]|\.\d)")
VIRADO = "025689"  # o que o OCR lê no lugar do "º"
O_Q = re.compile(r"(?m)^([ \t*_]{0,4}(?:Art|ART|Artigo|ARTIGO)\b\.?[ \t]?[1-9])Q(?=[ \t.–*-])")  # "Art. 3Q - Fica"
PARAGRAFO = re.compile(r"(?m)^([ \t*_]{0,4}§[ \t]?)(\d{1,2})((?:[ \t]?[º°ª]|[Qq?\"'](?=[ \t.–-]))?)(?![\d,/-]|\.\d)")
FECHO = re.compile(r"[\W\dºª]*(?:Est[ae]s?|Êst[ae]|[AO] presente|Revog|Ficam? revog|Os efeitos|Entrar?á?)\b", re.I)
DE_PDF = re.compile(r'(?m)^arquivo: "?[^"\n]*\.pdf"?$', re.I)


def leituras(n):
    """Os números que o rótulo pode ser: o lido e, se ele tem dois algarismos, o primeiro com o "º"."""
    return {n} | ({n // 10} if 10 <= n < 100 and str(n % 10) in VIRADO else set())


def certos(numeros, fecha=True):
    """{posição: número certo} dos rótulos que a sequência prova; `fecha`: o último é o do fecho da norma."""
    saida = {}
    for i, n in enumerate(numeros):
        if len(leituras(n)) == 1:
            continue
        e = n // 10
        antes = saida.get(i - 1, numeros[i - 1]) if i else None
        depois = numeros[i + 1] if i + 1 < len(numeros) else None
        # "29, 30" são dois artigos seguidos, a não ser que o de antes e o terceiro digam que são o 2º e o 3º ("1º, 29, 30, 49")
        seguidos = n == depois - 1 if depois else False
        terceiro = numeros[i + 2] if i + 2 < len(numeros) else 0
        if e in numeros or antes and n == antes + 1 or seguidos and not (antes == e - 1 and e + 2 in leituras(terceiro)):
            continue
        # há arquivo com a lei repetida: o rótulo igual ao primeiro recomeça a conta
        if depois is not None and 1 in leituras(depois) and depois == numeros[0]:
            depois = None
        prova_antes = e == 1 if not i or n == numeros[0] else antes == e - 1
        prova_depois = depois is not None and e + 1 in leituras(depois)
        if (prova_antes and (prova_depois or depois is None and antes == e - 1 and (fecha or saida))) or (prova_depois and i and antes < e and i - 1 not in saida and antes == e - 2):
            saida[i] = e
    return saida


def trocar(texto, achados, fecha):
    """(texto, quantos rótulos mudaram)."""
    trocas = certos([int(m[2]) for m in achados], fecha)
    for i in sorted(trocas, reverse=True):
        m = achados[i]
        texto = f"{texto[:m.start(2)]}{trocas[i]}º{texto[m.end(3):]}"
    return texto, len(trocas)


def corrigir(corpo):
    """(corpo, quantos rótulos mudaram, nos artigos e nos parágrafos de cada um)."""
    achados = list(ROTULO.finditer(corpo))
    corpo, artigos = trocar(corpo, achados, bool(achados) and bool(FECHO.match(corpo, achados[-1].end())))
    artigos += len(O_Q.findall(corpo))
    corpo = O_Q.sub(r"\1º", corpo)
    cortes = [0, *(m.start() for m in ROTULO.finditer(corpo)), len(corpo)]
    trechos = [trocar(corpo[a:b], list(PARAGRAFO.finditer(corpo[a:b])), True) for a, b in zip(cortes, cortes[1:])]
    return "".join(t for t, _ in trechos), artigos + sum(n for _, n in trechos)


def refazer(texto):
    """(texto novo do arquivo, quantos rótulos mudaram)."""
    cabecalho, separador, corpo = texto.partition("\n---\n")
    if not separador:
        return texto, 0
    com_aviso = AVISO.search(corpo[:2000])
    novo, quantos = corrigir(corpo)
    if quantos < (1 if com_aviso else 2) or not (com_aviso or DE_PDF.search(cabecalho)):
        return texto, 0
    titulo = re.match(r"\n*# [^\n]*\n+", novo)
    if not com_aviso:
        if not titulo:
            return texto, 0
        novo = novo[:titulo.end()] + AVISO_CAMADA_DE_OCR + novo[titulo.end():]
    sha = re.search(r'(?m)^sha256_texto: "?(\w{64})"?$', cabecalho)
    if sha:
        de = titulo.end() if titulo else 0
        for forma in (lambda s: s[:-1] if s.endswith("\n") else s, str.strip, str):
            if hashlib.sha256(forma(corpo[de:]).encode()).hexdigest() == sha[1]:
                cabecalho = cabecalho.replace(sha[1], hashlib.sha256(forma(novo[de:]).encode()).hexdigest())
                break
        else:
            raise ValueError("sha256_texto não é o do corpo publicado")
    return cabecalho + separador + novo, quantos


def tratar(caminho):
    antes = caminho.read_text(encoding="utf-8")
    try:
        return caminho, antes, *refazer(antes), None
    except ValueError as e:
        return caminho, antes, antes, 0, str(e)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pastas", nargs="+")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    caminhos = sorted(c for pasta in a.pastas for c in (RAIZ / pasta).rglob("*.md") if not any(x.startswith("_") for x in c.relative_to(RAIZ).parts))
    normas, rotulos, trocas, erros = collections.Counter(), collections.Counter(), {}, []
    with concurrent.futures.ProcessPoolExecutor() as ex:
        for caminho, antes, novo, quantos, erro in ex.map(tratar, caminhos, chunksize=200):
            if erro:
                erros.append((str(caminho.relative_to(RAIZ)), erro))
            if not quantos:
                continue
            pasta = "/".join(caminho.relative_to(RAIZ).parts[:3])
            normas[pasta] += 1
            rotulos[pasta] += quantos
            trocas[hashlib.sha256(antes.encode()).hexdigest()] = hashlib.sha256(novo.encode()).hexdigest()
            if a.gravar:
                caminho.write_text(novo, encoding="utf-8")
    print(f"{len(caminhos)} arquivos; {sum(normas.values())} normas e {sum(rotulos.values())} rótulos")
    for pasta, n in normas.most_common():
        print(f"  {pasta}: {n} normas, {rotulos[pasta]} rótulos")
    for erro in erros:
        print("  ERRO", *erro)
    if a.gravar:
        print(juntar_letras.atualizar_integridade(RAIZ, trocas), "registros de integralidade atualizados")


if __name__ == "__main__":
    main()
