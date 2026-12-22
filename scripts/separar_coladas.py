#!/usr/bin/env python3
"""Separa as palavras que o arquivo da fonte juntou: "Calendário Oficial deEventos doMunicípio".

O HTML do SIREL, o sistema antigo de leis de Porto Alegre, perdeu as quebras de linha do original, e com elas o espaço entre a última palavra de
uma linha e a primeira da outra. Aqui só entram espaços: nenhuma letra sai ou muda. A palavra é partida em duas a quatro palavras conhecidas:

  - conhecida é a que as leis e os decretos federais do acervo trazem (sem os de OCR), e a de até três letras de `CURTAS`;
  - a palavra que já existe inteira nesses textos, ou em quatro normas da pasta que não vieram de HTML, não é partida ("socioeducativo");
  - a maiúscula no meio marca a junção: "daFazenda" é "da Fazenda";
  - entre as divisões possíveis vale a de menos partes e, no empate, a das palavras mais frequentes.

Às vezes a fonte perdeu também a palavra curta que ficava na quebra ("Oficial de EventosMunicípio"). O script não adivinha: a nota no alto do texto
avisa. Só muda a norma cujo texto veio de HTML; no PDF, a palavra partida ou colada tem outra causa (letras_espacadas.py).

    python3 -I scripts/separar_coladas.py municipais/RS/porto-alegre            # conta
    python3 -I scripts/separar_coladas.py municipais/RS/porto-alegre --gravar
"""
import argparse
import collections
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from letras_espacadas import ha  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PALAVRA = re.compile(r"[^\W\d_]+")
COM_MAIUSCULA_NO_MEIO = re.compile(r"(?<=[a-zà-ÿ])(?=[A-ZÀ-Þ][a-zà-ÿ])")
CURTAS = frozenset("a à o e é as às os ao aos de da do das dos em no na nos nas um uma por com que se sem ou lei ser não são até seu sua".split())
# o texto federal também tem palavra partida no fim da linha: o pedaço "mento" ou "ncia" não vale por palavra
PEDACO = re.compile(r"(?:n[cdt]|m[bp]|l[cdt]|r[cdmtr]|ss|ç).*|[mdv]?ent[eo]s?|(?:[aeio]?[cç]|iz[a]?[cç]?)(?:ão|ões|ao|oes)|iza[cç][ãa]o|iza[cç][õo]es|a?mentos?|amente|i?dades?|"
                    r"tivas?|tivos?|t[óo]ri[ao]s?|dor[ea]?s?|veis|vel|[ae]nd[oa]|ados?|adas?|idos?|idas?|ncias?|cias?|gem|gens|legori|recu|equip|trans|senho|proc|dido|aleg|idad")
MINIMO = 60  # normas federais que trazem a palavra
PESO_LOCAL = 20  # uma norma da pasta vale por tantas federais: é onde estão os nomes de ruas e de pessoas da cidade
PARTES = 4
DUAS_VOGAIS = {"ea": "e a", "eo": "e o", "eas": "e as", "eos": "e os"}
MES = "janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
# "30 de dezembro de1958", "08maio de 1987"
COM_NUMERO = re.compile(rf"(?<![^\W_])(de)(?=\d{{1,4}}(?![\w]))|(?<![\w.,])(\d{{1,2}})(?=(?:de|{MES})(?![^\W_]))")
FONTE_HTML = re.compile(r'(?m)^fonte_texto: ".*\.html?"$')
PASTAS = ("federal/leis-ordinarias", "federal/leis-complementares", "federal/medidas-provisorias", "federal/decretos")
ANO = re.compile(r"/(?:19[5-9]|20)\d\d/")
NOTA = ("> O arquivo da fonte junta palavras e, em alguns pontos, perde a que ficava na quebra da linha. Os espaços foram repostos por programa; "
        "a palavra perdida, não. Confira na fonte.\n\n")


class Vocabulario:
    def __init__(self, federal, local=None):
        self.federal, self.local = federal, local or {}

    def peso(self, palavra):
        return self.federal.get(palavra, 0) + PESO_LOCAL * self.local.get(palavra, 0)

    def conhecida(self, palavra):
        return palavra in CURTAS if len(palavra) <= 3 else self.peso(palavra) >= MINIMO and not PEDACO.fullmatch(palavra)

    def inteira(self, palavra):
        return self.federal.get(palavra, 0) >= 2 or self.local.get(palavra, 0) >= 4


def _minusculas(palavra, vocab):
    """A palavra sem maiúscula no meio, partida em palavras conhecidas; ou ela mesma, numa lista."""
    p = palavra.lower()
    if palavra in DUAS_VOGAIS:
        return DUAS_VOGAIS[palavra].split()
    if len(p) < 5 or vocab.inteira(p) or not (palavra[1:].islower() or palavra.isupper()):
        return [palavra]
    melhor = {0: (0, 0.0, [])}  # {fim: (partes, custo, cortes)}
    for fim in range(1, len(p) + 1):
        for ini in range(fim):
            if ini in melhor and melhor[ini][0] < PARTES and vocab.conhecida(p[ini:fim]):
                n, custo, cortes = melhor[ini]
                nova = (n + 1, custo - math.log(vocab.peso(p[ini:fim]) + 1), cortes + [fim])
                if fim not in melhor or nova[:2] < melhor[fim][:2]:
                    melhor[fim] = nova
    if len(p) not in melhor:
        return [palavra]
    cortes = [0] + melhor[len(p)][2]
    partes = [palavra[a:b] for a, b in zip(cortes, cortes[1:])]
    # "aterrado" não é "a terra do": em três ou mais partes, duas têm de ser palavras de verdade
    return partes if sum(len(x) > 3 for x in partes) >= (2 if len(partes) > 2 else 1) else [palavra]


def separar(palavra, vocab):
    """"daAdministração" vira "da Administração". O pedaço desconhecido só é aceito se for nome próprio: de uma maiúscula em diante."""
    pedacos = COM_MAIUSCULA_NO_MEIO.split(palavra)
    if len(pedacos) > 1:
        partes = [x for p in pedacos for x in _minusculas(p, vocab)]
        certas = [vocab.conhecida(x.lower()) or vocab.inteira(x.lower()) or i and x[0].isupper() and len(x) >= 3 for i, x in enumerate(partes)]
        return " ".join(partes) if all(certas) else palavra
    return " ".join(_minusculas(palavra, vocab))


def separar_texto(texto, vocab):
    """(texto, quantas palavras foram separadas). O endereço de internet fica como está."""
    n = 0

    def troca(m):
        nonlocal n
        if m[0].startswith(("http", "www")) or "@" in m[0]:
            return m[0]

        def uma(p):
            nonlocal n
            novo = separar(p[0], vocab)
            n += novo != p[0]
            return novo
        return PALAVRA.sub(uma, m[0])
    texto = re.sub(r"\S+", troca, texto)
    texto, datas = COM_NUMERO.subn(r"\g<0> ", texto)
    return texto, n + datas


def limpo(corpo):
    """O texto serve para o vocabulário da pasta: não veio de OCR, não tem palavra colada nem partida."""
    return not ("obtido por OCR" in corpo[:2000] or any(COM_MAIUSCULA_NO_MEIO.search(p) for p in PALAVRA.findall(corpo)) or ha(corpo))


def palavras_federais(repo):
    """{palavra: em quantas normas federais de 1950 em diante ela aparece}."""
    lista = [x for x in subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD", *PASTAS], capture_output=True, text=True,
                                       check=True).stdout.split("\n") if x.endswith(".md") and ANO.search(x)]
    conta = collections.Counter()
    for i in range(0, len(lista), 4000):
        lote = lista[i:i + 4000]
        bruto = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"], input="".join(f"HEAD:{x}\n" for x in lote).encode(),
                               capture_output=True, check=True).stdout
        pos = 0
        for _ in lote:
            fim = bruto.index(b"\n", pos)
            tamanho = int(bruto[pos:fim].split()[2])
            texto = bruto[fim + 1:fim + 1 + tamanho].decode("utf-8", "replace")
            pos = fim + 2 + tamanho
            if "obtido por OCR" not in texto[:3000]:
                conta.update(set(PALAVRA.findall(texto.split("\n---\n", 1)[-1].lower())))
    return {p: n for p, n in conta.items() if n > 1}


def refazer(texto, vocab):
    """O arquivo com as palavras separadas e a nota, ou None se nada muda. `sha256_texto` é o do corpo novo."""
    cabecalho, _, resto = texto.partition("\n---\n")
    inicio = resto.index("\n\n", resto.index("# ")) + 2
    titulo, corpo = resto[:inicio], resto[inicio:-1]
    antigo = re.search(r'(?m)^sha256_texto: "(\w+)"$', cabecalho)
    if not antigo or hashlib.sha256(corpo.encode()).hexdigest() != antigo[1]:
        raise ValueError("o corpo não é o de sha256_texto")
    novo, n = separar_texto(corpo, vocab)
    if not n:
        return None, 0
    novo = NOTA + novo
    cabecalho = cabecalho.replace(antigo[1], hashlib.sha256(novo.encode()).hexdigest())
    cabecalho = re.sub(r'(?m)^ementa: ".*"$', lambda m: separar_texto(m[0], vocab)[0], cabecalho)
    return f"{cabecalho}\n---\n{titulo}{novo}\n", n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", help="pasta de normas, a partir da raiz")
    ap.add_argument("--raiz", type=Path, default=RAIZ, help="raiz em que está a pasta (padrão: este repositório)")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--trocas", type=Path, help="grava aqui, em JSON, cada troca e quantas vezes ela foi feita")
    a = ap.parse_args()
    normas = {p: p.read_text(encoding="utf-8") for p in sorted((a.raiz / a.pasta).rglob("*.md"))}
    local = collections.Counter()
    for t in normas.values():
        corpo = t.split("\n---\n", 1)[-1]
        if not FONTE_HTML.search(t.split("\n---\n", 1)[0]) and limpo(corpo):
            local.update(set(PALAVRA.findall(corpo.lower())))
    vocab = Vocabulario(palavras_federais(RAIZ), local)
    mudam = total = 0
    trocas = collections.Counter()
    for arq, t in normas.items():
        if not FONTE_HTML.search(t.split("\n---\n", 1)[0]) or NOTA in t:
            continue
        novo, n = refazer(t, vocab)
        if novo:
            mudam += 1
            total += n
            for p in PALAVRA.findall(t.split("\n---\n", 1)[1]) if a.trocas else ():
                s = separar(p, vocab)
                if s != p:
                    trocas[p, s] += 1
            if a.gravar:
                arq.write_text(novo, encoding="utf-8")
    print(f"{len(normas)} normas; {mudam} mudam, {total} palavras separadas")
    if a.trocas:
        a.trocas.write_text(json.dumps([[x, y, n] for (x, y), n in trocas.most_common()], ensure_ascii=False, indent=0), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
