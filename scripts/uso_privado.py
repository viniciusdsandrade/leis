"""Lê os caracteres da área de uso privado do Unicode (U+E000 a U+F8FF) que os conversores deixam no texto.

O PDF e o Word dão a uma fonte "de símbolos" (Symbol, Wingdings ou uma fonte comum embutida sem mapa Unicode) os códigos de
U+F020 a U+F0FF: o código do caractere na fonte mais 0xF000. O extrator copia esse número, e o leitor vê um quadrado, ou nada.
São dois casos:

- a fonte é de letras, e o trecho inteiro está deslocado: U+F041 U+F06E U+F06F é "Ano", em Windows-1252 (`trechos`);
- o caractere é um símbolo solto, quase sempre o marcador de uma lista (`SIMBOLOS`). O mesmo código pode ser um símbolo na
  Symbol e outro na Wingdings, e o texto já não diz qual era a fonte: a tabela traz só os que o acervo usa, com o sentido
  que têm nele. U+F0A7, por exemplo, é marcador de lista ("▪"), salvo antes do número de um parágrafo, em que é o "§".

O que fica de fora da tabela continua no texto, e scripts/auditar.py conta como caractere sem leitura. Os códigos abaixo de
U+F020 são, em geral, o número do glifo numa fonte recortada, e não dizem que letra é: `numeros_de_glifo`.

A caixa de marcar dos formulários (Wingdings 0x7F) chega também sem o 0xF000, como o caractere de controle U+007F: `caixas`.
"""
import re

PRIVADO = re.compile("[\ue000-\uf8ff]")
SIMBOLOS = {
    0xF020: " ", 0xF022: "✂", 0xF025: "%", 0xF026: "&", 0xF02A: "*", 0xF02B: "+", 0xF02C: ",", 0xF02D: "-", 0xF02E: ".",
    0xF02F: "/", 0xF03A: ":", 0xF03B: ";", 0xF03C: "&lt;", 0xF03D: "=", 0xF03E: ">", 0xF049: "I", 0xF05B: "[", 0xF05D: "]",
    0xF053: "Σ", 0xF05C: "∴", 0xF063: "☐", 0xF066: "φ", 0xF06C: "●", 0xF06E: "■", 0xF071: "❑", 0xF076: "❖", 0xF07F: "☐", 0xF0A3: "≤", 0xF0A7: "▪",
    0xF0A8: "◻", 0xF0AE: "→", 0xF0B0: "°", 0xF0B1: "±", 0xF0B3: "≥", 0xF0B4: "×", 0xF0B7: "•", 0xF0B8: "÷",
    0xF0BE: "—", 0xF0C6: "∅", 0xF0D5: "∏", 0xF0D6: "√", 0xF0D8: "➢", 0xF0DB: "⇔", 0xF0DE: "⇒", 0xF0E0: "→", 0xF0E5: "∑",
    0xF0E8: "➔", 0xF0F0: "⇨", 0xF0FC: "✓",
    # pedaços dos parênteses altos da fonte Symbol, nos códigos que a Adobe lhes deu
    0xF8EB: "⎛", 0xF8EC: "⎜", 0xF8ED: "⎝", 0xF8F6: "⎞", 0xF8F7: "⎟", 0xF8F8: "⎠",
}
DESLOCADO = re.compile("[\uf020-\uf0ff]+(?:[ \xa0]+[\uf020-\uf0ff]+)*")
PARAGRAFO = re.compile("\uf0a7(?=[ \xa0]?(?:\\d+[ \xa0]?(?:[ºª°\uf0b0]|o\\b)|[ÚúUu]nico\\b))")
CAIXA = re.compile(r"(?<![^\W_])\x7f|(?<=[A-ZÀ-Ý])\x7f(?=[A-ZÀ-Ý])")
OUTRO_CONTROLE = re.compile(r"[\x00-\x08\x0e-\x1f\x80-\x9f]")
LETRA_OU_ALGARISMO = re.compile(r"[^\W_]")


def deslocado(trecho):
    """O trecho em Windows-1252, com o 0xF000 descontado; None se algum código não existe nessa página."""
    saida = []
    for c in trecho:
        codigo = ord(c) - 0xF000
        if codigo < 0:
            saida.append(c)
            continue
        try:
            saida.append(bytes([codigo]).decode("cp1252"))
        except UnicodeDecodeError:
            return None
    return "".join(saida)


def trechos(texto):
    """Troca os trechos de letras deslocadas. Um trecho é de letras se tem três ou mais letras ou algarismos diferentes, que
    são a maioria do que não é espaço; senão são marcadores de lista, um depois do outro."""
    def trocar(m):
        lido = deslocado(m[0])
        if lido is None:
            return m[0]
        visiveis = [c for c in lido if not c.isspace()]
        letras = LETRA_OU_ALGARISMO.findall(lido)
        comuns = [c for c in letras if c.isascii() or c in "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇºª"]
        if len(set(comuns)) < 3 or len(comuns) * 2 < len(visiveis):
            return m[0]
        return lido
    return DESLOCADO.sub(trocar, texto)


def numeros_de_glifo(texto):
    """Quantos códigos U+F000 a U+F01F o texto tem: com vários deles, o documento traz uma fonte recortada, em que nem os
    códigos de U+F020 em diante são caracteres."""
    return len(re.findall("[\uf000-\uf01f]", texto))


def caixas(texto):
    """Troca por "☐" o U+007F dos formulários, o que está solto ou entre duas opções ("☐ Sim", "☐PARCIAL☐TOTAL").

    Um só no texto, ou no fim de uma palavra ("JÂNIO\x7f QUADROS"), é sobra de digitação. Com outros caracteres de controle,
    a fonte não tem mapa, e o U+007F é uma letra qualquer. Nos dois casos ele fica, para scripts/auditar.py contar."""
    if texto.count("\x7f") < 2 or OUTRO_CONTROLE.search(texto):
        return texto
    trocado = CAIXA.sub("☐", texto)
    return trocado if trocado.count("☐") - texto.count("☐") > 1 else texto


def ler(texto, simbolos=None):
    """O texto com os caracteres privados trocados pelos que representam. `simbolos` acrescenta à tabela os códigos que só
    fazem sentido num documento, como a ligadura "fi" de uma fonte recortada."""
    texto = caixas(texto)
    if not PRIVADO.search(texto):
        return texto
    tabela = {**SIMBOLOS, **(simbolos or {})}
    if numeros_de_glifo(texto) and not simbolos:
        return texto
    linhas = []
    for linha in trechos(texto).split("\n"):
        if PRIVADO.search(linha):
            titulo = linha.startswith("#")
            linha = PARAGRAFO.sub("§", linha).translate(tabela).rstrip()
            if linha.startswith("#") and not titulo:  # o "#" que era um símbolo não abre título
                linha = "\\" + linha
        linhas.append(linha)
    return "\n".join(linhas)
