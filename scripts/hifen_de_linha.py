"""A palavra que a fonte hifeniza no fim da linha, inteira de novo: "publi-" + "cação" é "publicação", e "pós-" + "graduação", "pós-graduação".

`unir` serve aos conversores, que sabem onde a linha quebra. `juntar` corrige o texto já publicado, em que a quebra virou um espaço
("publi- cação"): como ali "II- a" e "Campinas- continuação" têm a mesma cara, só junta o que o vocabulário do acervo conhece."""
import functools
import os
import re

COMPOSTAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "palavras-compostas.txt")
LETRA = r"[^\W\d_ºª¹²³]"
ENCLISE = {"se", "lhe", "lhes", "lo", "la", "los", "las", "me", "nos", "vos"}
LIGACAO = {"a", "o", "e", "as", "os", "de", "da", "do", "das", "dos", "em", "na", "no", "nas", "nos", "que", "ou", "para", "com", "por", "à", "ao", "às", "aos", "se"}
PREFIXOS = {"infra", "contra", "extra", "supra", "intra", "ultra", "sub", "super", "inter", "hiper", "auto", "anti", "semi", "co", "sócio", "macro", "micro", "mini",
            "agro", "socio", "salva", "bi", "tri", "re", "pre", "pré", "pro", "pró", "foto", "radio", "rádio", "tele", "video", "vídeo", "moto", "eletro", "electro",
            "hidro", "termo", "neuro", "psico", "bio", "geo", "para", "multi", "pluri", "poli", "ante", "arqui", "circum", "ex", "monte", "audio", "áudio", "não", "recém", "bem", "mal", "outro"}
VERBO = re.compile(r"(?:[áéíóúâêô]|a|e|i|am|em|ar|er|ir|ou|eu|iu|ndo|ram|rem|rão|rá|mos)\Z", re.I)
ITEM = re.compile(r"(?:[IVXLCDMl1]+|[A-ZÀ-Ú]|[Aa]rt|§)\Z")
_ABERTA = re.compile(rf"(?<!\w)({LETRA}{{1,20}})-\Z")
_PARTIDA = re.compile(rf"(?<![\w/@.&=-])({LETRA}{{1,20}})- ({LETRA}{{1,20}})(?![\w@/]|\.\w)")
_INTEIRA = re.compile(rf"(?<![\w/@.&=-])({LETRA}{{2,20}})-([a-zà-ú]{{2,20}})(?![\w@/-]|\.\w)")
_BLOCO = re.compile(r"(?ms)^```.*?^```[ \t]*$|^---\n.*?^---\n")


@functools.lru_cache(maxsize=1)
def compostas():
    """As palavras com hífen do acervo que não têm forma corrente sem ele."""
    with open(COMPOSTAS, encoding="utf-8") as f:
        return frozenset(f.read().split())


def _enclise(a, b):
    b = b.lower()
    return len(a) >= 3 and b in ENCLISE and bool(VERBO.search(a)) and (b in ("se", "lhe", "lhes", "me") or a[-1].lower() in "áéíóúâêô")


def unir(linha, proxima):
    """As duas linhas numa só, com a palavra partida inteira."""
    m, p = _ABERTA.search(linha), re.match(rf"{LETRA}+", proxima)
    if not m or not p or ITEM.match(m[1]):
        return f"{linha} {proxima}"
    if f"{m[1]}-{p[0]}".lower() in compostas() or p[0].islower() and _enclise(m[1], p[0]):
        return linha + proxima
    if p[0][0].isupper() and not (m[1].isupper() and p[0].isupper()):
        return f"{linha} {proxima}"
    return linha[:-1] + proxima


def continua(linha, proxima):
    """A linha termina no meio de uma palavra que a próxima completa."""
    return unir(linha, proxima) != f"{linha} {proxima}"


def decidir(a, b, vocabulario, hifenadas, antes=""):
    """"" (uma palavra só), "-" (composta) ou None (deixa como está)."""
    if ITEM.match(a) or (b[0].isupper() and not (a.isupper() and b.isupper() and len(b) > 1)) or (a.isupper() and len(a) > 1 and b.islower()):
        return None
    if len(a) == 1 and (not antes.strip() or antes.rstrip()[-1] in ";:.*("):  # "a- executar": é a letra do item
        return None
    inteira, composta, pb = (a + b).lower(), f"{a}-{b}".lower(), b.lower()
    n, c = vocabulario.get(inteira, 0), hifenadas.get(composta, 0)
    na, nb = vocabulario.get(a.lower(), 0), vocabulario.get(pb, 0)
    if c >= 2 and c > n or a.lower() in PREFIXOS and nb >= 200 and c * 20 > n > 0:
        return "-" if len(a) > 1 else None
    if len(inteira) < 4 and not (inteira in ("sua", "seu", "dos", "das", "são", "não", "lei", "por", "que", "foi", "ser") and na < 2000):
        return None
    minimo = 3
    if len(a) == 1 or len(b) == 1:
        if len(b) == 1 and na >= 200:
            return None
        minimo = 50
    elif pb in LIGACAO:
        minimo = 50
    elif na >= 200 and nb >= 200:
        minimo = 20
    if n >= minimo:
        return ""
    return "-" if _enclise(a, b) and len(a) >= 4 and na >= 10 and n < 3 else None


def sobra(a, b, vocabulario, hifenadas):
    """O hífen de "publi-cação", que ficou no meio da palavra quando a quebra de linha sumiu sem deixar espaço."""
    n, na, nb = (vocabulario.get(x.lower(), 0) for x in (a + b, a, b))
    return (n >= 50 and n > 10 * hifenadas.get(f"{a}-{b}".lower(), 0) and not (na >= 200 and nb >= 200) and not ITEM.match(a)
            and a.lower() not in PREFIXOS and not _enclise(a, b) and a[1:].islower())


def juntar(texto, vocabulario, hifenadas):
    """O texto publicado com as palavras partidas inteiras. Não mexe em bloco de texto alinhado."""
    def troca(m):
        j = decidir(m[1], m[2], vocabulario, hifenadas, m.string[max(0, m.start() - 3):m.start()].rpartition("\n")[2])
        return m[0] if j is None else m[1] + j + m[2]

    def trecho(t):
        t = _PARTIDA.sub(troca, t) if "- " in t else t
        return _INTEIRA.sub(lambda m: m[1] + m[2] if sobra(m[1], m[2], vocabulario, hifenadas) else m[0], t)

    saida, i = [], 0
    for b in _BLOCO.finditer(texto):
        saida += [trecho(texto[i:b.start()]), b[0]]
        i = b.end()
    return "".join(saida) + trecho(texto[i:])
