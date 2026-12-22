#!/usr/bin/env python3
"""Junta as palavras que o OCR do escâner separou letra a letra: "s e c r e t a r i a   d e" volta a ser "secretaria de".

O PDF digitalizado traz às vezes o texto do OCR do próprio escâner, que toma por espaço o vão entre as letras de um título espacejado ou
de uma linha de máquina de escrever. Quem lê entende, mas a busca não acha a palavra. Aqui só mudam os espaços: nenhuma letra entra, sai ou
troca de lugar. A sequência de cinco ou mais letras soltas é dividida em palavras conhecidas, e fica como está quando não dá para dividir:

  - são conhecidas as palavras que as normas da mesma pasta trazem inteiras em 20 textos ou mais, três deles digitados, e as de até três
    letras de `CURTAS`. Sem os digitados, as que o próprio OCR cola ou corta ("DECRETON", "dejulhode") passariam por palavras;
  - entre as divisões possíveis vale a das palavras mais frequentes ("DECRETA", e não "DE CRETA");
  - as letras que sobram no fim, de uma palavra que o OCR cortou, continuam soltas ("GOVERNO D E S E R G"), e a palavra que pode ser o
    começo de outra também ("conceder á").

Só muda o texto que veio de OCR: no texto digitado, "D E C R E T A" é a forma do original. O cabeçalho não muda.

    python3 -I scripts/juntar_letras.py estaduais/SE/decretos            # mostra o que mudaria
    python3 -I scripts/juntar_letras.py estaduais/SE/decretos --gravar
"""
import argparse
import collections
import hashlib
import json
import math
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CORRIDA = re.compile(r"(?<![^\s*\"“(|])(?:[^\W\d_] ){4,}[^\W\d_](?=[\s.,;:)*\"”|]|$)")
PALAVRA = re.compile(r"[^\W\d_]+")
CURTAS = frozenset("""a à o e é as às os ao aos de da do das dos em no na nos nas um uma ao por com que se sem ou art lei uso são não até tem seu sua
    dia ano rua mil""".split())
MINIMO_DE_NORMAS = 20
MINIMO_DE_DIGITADAS = 3
MINIMO_DE_LETRAS = 4  # ao menos uma palavra deste tamanho tem de sair da sequência
OCR = re.compile(r"(?i)\bOCR\b")
HASH = re.compile(r"\b[0-9a-f]{64}\b")


def vocabulario(textos):
    """{palavra: em quantos textos ela aparece inteira}, das que aparecem em MINIMO_DE_NORMAS ou mais e em MINIMO_DE_DIGITADAS sem OCR, e
    as CURTAS."""
    conta, digitadas = collections.Counter(), collections.Counter()
    for t in textos:
        palavras = set(p for p in PALAVRA.findall(t.lower()) if len(p) >= MINIMO_DE_LETRAS)
        conta.update(palavras)
        if not OCR.search(t):
            digitadas.update(palavras)
    v = {p: n for p, n in conta.items() if n >= MINIMO_DE_NORMAS and digitadas[p] >= MINIMO_DE_DIGITADAS}
    maior = max(v.values(), default=1)
    v.update({p: maior for p in CURTAS})
    return v


def pode_continuar(palavra, letra):
    """A palavra pode ser só o começo de outra: a curta, e a que tem depois dela outra letra minúscula ("conceder á")."""
    return len(palavra) < MINIMO_DE_LETRAS or letra.islower()


def dividir(letras, vocab):
    """As letras em palavras do vocabulário, e as do fim que não formam palavra; None se nem o começo se divide."""
    total = sum(vocab.values())
    maior = max(map(len, vocab))
    melhor = [(0.0, [])] + [None] * len(letras)
    for fim in range(1, len(letras) + 1):
        for ini in range(max(0, fim - maior), fim):
            p = letras[ini:fim]
            if melhor[ini] is None or p.lower() not in vocab or re.search(r"[a-zà-ÿ][A-ZÀ-Þ]", p):
                continue
            custo = melhor[ini][0] - math.log(vocab[p.lower()] / total)
            if melhor[fim] is None or custo < melhor[fim][0]:
                melhor[fim] = (custo, melhor[ini][1] + [p])
    for fim in range(len(letras), 0, -1):
        if melhor[fim]:
            palavras = melhor[fim][1]
            while palavras and fim < len(letras) and pode_continuar(palavras[-1], letras[fim]):
                fim -= len(palavras.pop())
            return palavras + list(letras[fim:]) if any(len(p) >= MINIMO_DE_LETRAS for p in palavras) else None
    return None


def juntar(texto, vocab):
    """(texto, [(antes, depois), …])."""
    trocas = []

    def troca(m):
        palavras = dividir(m[0].replace(" ", ""), vocab)
        novo = " ".join(palavras) if palavras else m[0]
        if novo != m[0]:
            trocas.append((m[0], novo))
        return novo
    return CORRIDA.sub(troca, texto), trocas


def atualizar_integridade(raiz, mudadas):
    """Refaz o `sha256_md` das normas mudadas que estão na lista de integralidade pendente."""
    n = 0
    for arq in sorted((raiz / "scripts/dados/pendencias-integralidade-publicadas").glob("*/*.json")):
        bruto = arq.read_text(encoding="utf-8")
        n += sum(h in mudadas for h in HASH.findall(bruto))
        novo = HASH.sub(lambda m: mudadas.get(m[0], m[0]), bruto)
        if novo != bruto:
            arq.write_text(novo, encoding="utf-8")
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", help="pasta de normas, a partir da raiz do acervo")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--trocas", type=Path, help="grava aqui, em JSON, cada troca e quantas vezes ela foi feita")
    a = ap.parse_args()
    normas = {}
    for arq in sorted((RAIZ / a.pasta).rglob("*.md")):
        partes = arq.read_text(encoding="utf-8").split("\n---\n", 1)
        if len(partes) == 2 and not {"_fonte", "_indice"} & set(arq.parts):
            normas[arq] = partes
    vocab = vocabulario(corpo for _, corpo in normas.values())
    trocas, mudadas = collections.Counter(), {}
    for arq, (cabecalho, corpo) in normas.items():
        if not OCR.search(corpo):
            continue
        novo, feitas = juntar(corpo, vocab)
        if feitas:
            trocas.update(feitas)
            antigo = f"{cabecalho}\n---\n{corpo}".encode()
            atual = f"{cabecalho}\n---\n{novo}".encode()
            mudadas[hashlib.sha256(antigo).hexdigest()] = hashlib.sha256(atual).hexdigest()
            if a.gravar:
                arq.write_bytes(atual)
    print(f"{len(normas)} normas, {len(vocab)} palavras no vocabulário; {len(mudadas)} normas mudam, {sum(trocas.values())} trocas")
    if a.gravar:
        print(f"{atualizar_integridade(RAIZ, mudadas)} normas atualizadas na lista de integralidade")
    if a.trocas:
        a.trocas.write_text(json.dumps([[x, y, n] for (x, y), n in trocas.most_common()], ensure_ascii=False, indent=0), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
