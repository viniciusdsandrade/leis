"""Lê com a tabela do português as letras que o PDF declara na tabela de outra região.

O byte 0xE3 é "ã" no Windows-1252. Na tabela da Europa Central é "ă"; na báltica, "ć"; na cirílica, "г"; na do DOS, "π".
Quando a fonte do PDF declara a tabela errada, a página mostra a letra certa e o extrator copia a errada: "Especificaçăo",
"SAŚDE", "SUPLEMENTAЗГO", "Conservaτπo". Em cada tabela, só mudam as letras que ela não tem em comum com a do português.

A troca é feita palavra por palavra, e a palavra só muda se todas as letras estranhas dela são da mesma tabela e o resultado
segue a ortografia ("ã" antes de "o" ou no fim; "õ" antes de "e"; "º" depois de número ou de "n"). A prova de que o texto usa
aquela tabela é a palavra que a letra trocada termina à moda do português ("ção", "ência", "nº"): com três diferentes, mudam
todas as palavras da tabela; com menos, só essas, porque uma letra estranha solta costuma ser erro de leitura. Os nomes
estrangeiros ("Başakşehir", "Savić", "Wałęsa") ficam.
"""
import re

PORTUGUES = "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇºª²³"
TABELAS = ("cp1250", "cp1257", "cp1251", "cp437")


def _mapa(tabela):
    """{letra lida pela tabela errada: letra do português}, só das que mudam."""
    mapa = {}
    for certa in PORTUGUES:
        errada = certa.encode("cp1252").decode(tabela, "ignore")
        if errada and errada not in PORTUGUES:
            mapa[errada] = certa
    return mapa


MAPAS = {t: _mapa(t) for t in TABELAS}
ESTRANHAS = "".join(sorted({c for m in MAPAS.values() for c in m}))
TEM = re.compile(f"[{re.escape(ESTRANHAS)}]")
PALAVRA = re.compile(rf"[^\W_]*[{re.escape(ESTRANHAS)}](?:[^\W_]|[{re.escape(ESTRANHAS)}])*")
LETRA = re.compile(r"[^\W\d_]")
FORTE = re.compile(r"(?:ão|ões|ãos|[êâ]nci[ao]s?|ênios?|ári[ao]s?|[íáó]tic[ao]s?|[íáó]gic[ao]s?|úblic[ao]s?|cidadã|cristã)$|^nº$", re.I)
ORDINAL = re.compile(r"(?:n|\d+)?[ºª]s?", re.I)
CRASE = re.compile(r"à(?:s|quel[ea]s?|quilo)?", re.I)
MEDIDA = re.compile(r"(?:[ckd]?m|h)?[²³]", re.I)
FORA_DA_ORTOGRAFIA = re.compile(r"ã(?!o|e(?:s|z|$)|s?$|i|z)|õ(?!e)|ç(?![aouáãâóõôú]|$)|[²³]", re.I)
PROVAS = 3


CEDILHA_PERDIDA = re.compile(r"(?<=[^\W\d_])\?(?=(ão|ões|ÃO|ÕES)\b)")  # "Especifica?ćo": o PDF nem tem a letra


def plausivel(palavra):
    """A palavra já trocada segue a ortografia do português?"""
    if re.search("[ºª]", palavra):
        return bool(ORDINAL.fullmatch(palavra))
    if re.search("à", palavra, re.I):
        return bool(CRASE.fullmatch(palavra))
    return bool(MEDIDA.fullmatch(palavra)) or not FORA_DA_ORTOGRAFIA.search(palavra)


def trocada(palavra, tabela):
    """A palavra lida pela tabela certa, ou None quando ela tem letra que não é nem do português nem daquela tabela."""
    mapa = MAPAS[tabela]
    lida = palavra.translate({ord(a): b for a, b in mapa.items()})
    if lida == palavra or any(not c.isascii() and c not in PORTUGUES for c in LETRA.findall(lida)) or TEM.search(lida):
        return None
    return lida if plausivel(lida) else None


def prova(palavra, lida):
    """A terminação própria do português está na parte da palavra que mudou? A troca é de uma letra por outra, e a posição é a mesma."""
    m = FORTE.search(lida)
    return bool(m and TEM.search(palavra[m.start():m.end()]))


def ler(texto):
    """O texto com as letras trocadas pelas do português, nas tabelas que ele prova usar."""
    if not TEM.search(texto):
        return texto
    palavras = set(PALAVRA.findall(texto))
    for tabela in TABELAS:
        novas = {p: lida for p in palavras for lida in [trocada(p, tabela)] if lida}
        provas = {p: lida for p, lida in novas.items() if prova(p, lida)}
        if provas:
            novas = novas if len({lida.lower() for lida in provas.values()}) >= PROVAS else provas
            texto = PALAVRA.sub(lambda m: novas.get(m[0], m[0]), texto)
            texto = CEDILHA_PERDIDA.sub(lambda m: "Ç" if m[1].isupper() else "ç", texto)
    return texto
