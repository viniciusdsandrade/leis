"""Junta várias leituras de OCR do mesmo texto, palavra a palavra.

A primeira leitura dá a ordem e as linhas. Onde outra traz outra palavra no mesmo lugar, vale a mais votada; a que está no léxico conta
mais. O trecho curto que a primeira pulou entra se duas outras o trazem."""
import collections
import difflib
import re
import unicodedata


def chave(palavra):
    """A palavra sem acento, caixa nem sinal em volta."""
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", palavra.lower()).encode("ascii", "ignore").decode())


def miolo(palavra):
    return palavra.strip("*_|.,;:!?\"“”'()[]-–—")


def parecidas(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def pares(principal, outra):
    """{posição na principal: palavra da outra} e {posição: palavras que só a outra tem antes dela}."""
    a, b = [chave(p) for p in principal], [chave(p) for p in outra]
    achados, sobras = {}, {}
    for que, i, i1, j, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if que == "insert":
            sobras[i] = outra[j:j1]
        elif que == "equal" or i1 - i == j1 - j:
            for x, y in zip(range(i, i1), range(j, j1)):
                # outra palavra no lugar só conta se parece a mesma ("Uilidade" e "Utilidade") ou se é curta ("o" e "e")
                if que == "equal" or parecidas(a[x], b[y]) >= 0.5 or max(len(a[x]), len(b[y])) <= 2:
                    achados[x] = outra[y]
    return achados, sobras


NUMERO = re.compile(r"[\d.,/º°ª%$-]*\d[\d.,/º°ª%$-]*")


def escolher(palavra, votos, lexico):
    """A palavra mais votada, com os sinais da principal em volta. No lugar em que alguém leu um número, o léxico não conta."""
    conta = collections.Counter(miolo(v) for v in [palavra, *votos])
    com_numero = any(map(NUMERO.fullmatch, conta))
    for v in conta:
        if com_numero:
            conta[v] += 0.5 if NUMERO.fullmatch(v) else 0
        elif chave(v) in lexico and not re.search(r"\d", v):
            conta[v] += 1.5
    melhor = max(conta, key=lambda v: (conta[v], v == miolo(palavra)))
    return palavra.replace(miolo(palavra), melhor, 1) if miolo(palavra) and melhor else palavra


def votar(principal, outras, lexico):
    """O texto da `principal` com as palavras mais votadas. O branco entre as palavras, com as quebras de linha, é o dela."""
    partes = re.split(r"(\s+)", principal)
    palavras, brancos = partes[::2], partes[1::2] + [""]
    achados = [pares(palavras, o.split()) for o in outras]
    saida = []
    for i, palavra in enumerate(palavras):
        faltou = [sobras[i] for _, sobras in achados if i in sobras and len(sobras[i]) <= 14]
        for a in faltou:
            iguais = [b for b in faltou if b is not a and parecidas([chave(x) for x in a], [chave(x) for x in b]) >= 0.6]
            if iguais and any(len(chave(x)) > 1 for x in a):
                saida.append(votar(" ".join(a), [" ".join(b) for b in iguais], lexico) + " ")
                break
        votos = [par[i] for par, _ in achados if i in par]
        saida.append((escolher(palavra, votos, lexico) if palavra else "") + brancos[i])
    return "".join(saida)
