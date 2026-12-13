"""Separa as palavras que o HTML do Word deixou coladas ("LeiComplementar", "doMunicípio", "desteartigo").

O Word quebra a linha dentro de um <span> e o conversor junta as duas pontas sem espaço. Só separa a palavra que o
vocabulário do acervo não conhece e que se parte em duas que ele conhece bem; na dúvida, fica como está."""
import re

CURTAS = {"a", "o", "e", "à", "ao", "as", "os", "às", "aos", "de", "da", "do", "das", "dos", "em", "na", "no", "nas", "nos",
          "por", "pela", "pelo", "pelas", "pelos", "para", "com", "sem", "que", "se", "ou", "um", "uma", "sua", "seu"}
_PALAVRA = re.compile(r"(?<![\w@/.-])[^\W\d_]{5,40}(?![\w@/-]|\.\w)")


ACENTOS = {"a": "áâãà", "e": "éê", "i": "í", "o": "óôõ", "u": "úü", "c": "ç"}


def _acentuada(w, vocabulario):
    """Alguma forma de `w` com um acento a mais é palavra do acervo ("terao" é "terão", não "ter ao")."""
    w = w.lower()
    return any(vocabulario.get(w[:i] + x + w[i + 1:], 0) >= 20 for i, ch in enumerate(w) for x in ACENTOS.get(ch, ""))


def separar_palavra(w, vocabulario, minimo=2000):
    """`w` em duas palavras, ou None. Junção conhecida ou parte rara: None."""
    if vocabulario.get(w.lower(), 0) >= 3 or _acentuada(w, vocabulario):
        return None
    melhor = None
    for i in range(1, len(w)):
        a, b = w[:i], w[i:]
        if a[-1].isupper() and b[0].islower() and not a.isupper():
            continue  # "LEIComplementar" não; "LeiC|omplementar" não
        fa, fb = vocabulario.get(a.lower(), 0), vocabulario.get(b.lower(), 0)
        camel = a[-1].islower() and b[0].isupper()
        limite_a = 50 if camel else (minimo if len(a) > 2 or a.lower() in CURTAS else 10**12)
        limite_b = 50 if camel else max(500, minimo // 4)
        if len(b) < 2 or b.lower() in ("al", "es", "is") or fa < limite_a or fb < limite_b:
            continue
        if len(w) <= 6 and not camel and fb < 20000:
            continue  # "acasos", "portem": palavra curta e rara, mas pode ser só rara
        if a.isupper() != b.isupper() and not camel:
            continue
        nota = min(fa, fb)
        if not melhor or nota > melhor[0]:
            melhor = (nota, a, b)
    return (melhor[1], melhor[2]) if melhor else None


def separar(texto, vocabulario):
    """O texto com as palavras coladas separadas. Não mexe em bloco de texto alinhado nem no cabeçalho YAML."""
    def troca(m):
        r = separar_palavra(m[0], vocabulario)
        return f"{r[0]} {r[1]}" if r else m[0]

    partes = re.split(r"(?ms)(^```.*?^```[ \t]*$|\A---\n.*?^---\n)", texto)
    return "".join(p if k % 2 else _PALAVRA.sub(troca, p) for k, p in enumerate(partes))
