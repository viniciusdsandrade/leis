"""Lê a pontuação do Windows-1252 e os acentos em UTF-8 que a fonte publicou com a codificação trocada.

São dois defeitos da página oficial, que os conversores copiavam:

- a página diz ser ISO-8859-1 (ou já foi convertida dela) e traz os bytes 0x80 a 0x9F. Nessa faixa a ISO-8859-1 só tem
  caracteres de controle, que ninguém vê; o que o autor digitou está no Windows-1252: aspas curvas, travessão, "•", "™".
  O navegador lê assim (https://encoding.spec.whatwg.org/#names-and-labels), e `pontuacao` faz o mesmo;
- o texto em UTF-8 foi lido como Windows-1252, uma ou duas vezes: "aquisiÃ§Ã£o", "Â§ 9º", "EDIÃ\\x87Ã\\x83O" (`acentos`).

Ficam como estão, para scripts/auditar.py contar:

- o texto com muitos caracteres de controle abaixo de U+0020: a fonte do PDF não tem mapa, e cada código é uma letra qualquer;
- os códigos que o Windows-1252 não define, e os vizinhos deles ("PROFEMUR\\x8f®"), salvo o "§" e o "°" do Shift-JIS.
"""
import re

# o navegador lê as páginas com estes rótulos como Windows-1252
ROTULOS = {"iso-8859-1", "iso8859-1", "iso88591", "iso_8859-1", "latin1", "latin-1", "l1"}
DEFINIDOS = {c: bytes([c]).decode("cp1252") for c in range(0x80, 0xA0) if c not in (0x81, 0x8D, 0x8F, 0x90, 0x9D)}
GLIFOS = re.compile(r"[\x00-\x08\x0e-\x1f]")
LIMITE_GLIFOS = 5
CONTROLE = re.compile("[\x80-\x9f]+")
PONTUACAO = {c: DEFINIDOS[c] for c in (0x80, 0x84, 0x85, 0x8A, *range(0x91, 0x98), 0x99, 0x9A, 0x9C)}
SHIFT_JIS = {"\x81\x98": "§", "\x81\x8b": "°"}
# o caractere que cada byte de continuação do UTF-8 (0x80 a 0xBF) vira no Windows-1252 ou na ISO-8859-1
CONTINUACAO = {chr(c): c for c in range(0x80, 0xC0)}
CONTINUACAO |= {letra: c for c, letra in DEFINIDOS.items()}
CONTINUACAO["μ"] = 0xB5  # o "µ" (micro), que a fonte trocou pela letra grega
PORTUGUES = "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ"
ASPAS = "‘’“”–—"  # depois de "Ã" e "Â", quase sempre são mesmo aspas e travessão: "JARDIM MARACANÃ”", "GRÃ– CRUZ"


def _classe(codigos):
    return "[" + re.escape("".join(c for c in CONTINUACAO if CONTINUACAO[c] in codigos and c not in ASPAS)) + "]"


LETRA = re.compile(f"(?!(?<=Ç)Ãº)Ã(?:Â?[\x83ƒ])?Â?({_classe({ord(c) - 0x40 for c in PORTUGUES})})")
LETRA_AMBIGUA = re.compile(f"Ã([{ASPAS}])")
LETRA_RARA = re.compile(f"ÃÂ?({_classe(set(range(0x80, 0xC0)))})")
SINAL = re.compile(r"Â([\x80-\x9f\xa0€§²³])|(?<!\S)Â(·)|(?<=[\dnN.])Â([ºª])|(?<=\d)Â(°)")
TRES_BYTES = re.compile("âÂ?([€\x80])Â?([{0}])".format(re.escape("".join(CONTINUACAO))))


def decodificar(dados):
    """Os bytes de uma página ISO-8859-1 como o navegador os lê; os cinco códigos que o Windows-1252 não define ficam."""
    return dados.decode("latin-1").translate(DEFINIDOS)


def pontuacao(texto):
    """O texto com os caracteres de U+0080 a U+009F trocados pela pontuação do Windows-1252."""
    def trocar(m):
        if m[0] in SHIFT_JIS:
            return SHIFT_JIS[m[0]]
        codigos = [ord(c) for c in m[0]]
        return "".join(PONTUACAO[c] for c in codigos) if all(c in PONTUACAO for c in codigos) else m[0]
    return CONTROLE.sub(trocar, texto.replace("Á\x81", "Á"))


def acentos(texto):
    """O texto com os acentos em UTF-8 que foram lidos como Windows-1252."""
    def letra(m):
        return chr(CONTINUACAO[m[1]] + 0x40)

    def tres(m):
        try:
            return bytes([0xE2, 0x80, CONTINUACAO[m[2]]]).decode("utf-8")
        except UnicodeDecodeError:
            return m[0]
    todo = len(LETRA.findall(texto)) > 2  # o texto todo está assim, e "Ã“rgÃ£o" é "Órgão"
    if todo or texto.count('Â"') > 1:  # a fonte trocou as aspas curvas e o travessão por '"' e "-", e sobrou o "Â"
        texto = re.sub('(?<!Ã)Â(?=")|(?<= )Â(?=- )', "", TRES_BYTES.sub(tres, texto))
    if todo:
        texto = re.sub("Ã(?=[a-df-np-z])", "í", texto)  # o segundo byte do "í" é o hífen opcional, que a fonte tirou
        texto = re.sub('ÃÂ?"(?=NI)', "Ô", texto)  # "SINFÔNICA"; nas demais, como "REPERTÓRIO", é "Ó"
        texto = re.sub('ÃÂ?"(?=[CGLRp])', "Ó", texto)
        for padrao in (LETRA, LETRA_AMBIGUA, LETRA_RARA):
            texto = padrao.sub(letra, texto)
    else:
        texto = LETRA.sub(letra, texto)
    return SINAL.sub(lambda m: chr(CONTINUACAO[m[m.lastindex]]), texto)


def ler(texto):
    """O texto com a pontuação e os acentos lidos."""
    if len(GLIFOS.findall(texto)) > LIMITE_GLIFOS:
        return texto
    return pontuacao(acentos(texto))
