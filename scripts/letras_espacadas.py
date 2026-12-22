"""Linha de PDF em que o pdftotext põe um espaço entre as letras ("Dis p õe s obr e a Se ma na"), com os espaços certos de volta.

O PDF que posiciona as letras uma a uma, com a letra pequena e a página ampliada, tem entre elas um vão que o `pdftotext` e o
`pdftotext -layout` tomam por espaço. O `pdftotext -raw`, que segue a ordem do arquivo, lê a mesma linha com os espaços certos.
`corrigir` troca só a linha em pedaços, e só quando a leitura crua tem as mesmas letras, na mesma ordem, em menos pedaços: a
quebra de linha e a posição das outras continuam as do `-layout`."""
import re

PALAVRA = re.compile(r"[^\W\d_]+")
ESPACOS = re.compile(r"\s+")
PEDACO = re.compile(r"(?<=[^\W\d_] )(?<!alínea )(?<!alíneas )(?<!item )(?<!letra )[a-zà-ÿ]{1,2}(?= [a-zà-ÿ])")
PONTUACAO = ".,;:!?()[]\"'“”‘’-–/"
# as palavras de uma ou duas letras que o texto comum traz, e os números romanos
CURTAS = set("º ª a à o e é as às os ao de da do em na no se um ou já só eu há lá nº n art cr rs i ii iv v vi ix x xi xv xx l c d m".split())
SO_EM_MAIUSCULAS = {"l", "c", "d", "m", "cr"}  # número romano e cifrão: em minúsculas, no meio da frase, são pedaço
RARAS = {"me", "dá", "ar", "si", "te", "ré", "pé", "vi", "eu", "ir", "km", "kg", "cm", "mm", "ml", "ha", "in", "ad"}  # curtas de verdade, que a linha espaçada quase não tem
COMPRIDA = 20


def espacada(linha):
    """Um terço ou mais das palavras da linha são pedaços de uma ou duas letras que não são palavra ("Dis p õe s obr e a")."""
    palavras = PALAVRA.findall(linha.lower())
    return len(palavras) >= 6 and sum(len(p) <= 2 and p not in CURTAS for p in palavras) >= len(palavras) / 3


def fragmentado(texto):
    """O PDF em que o vão cai no meio de uma palavra ou outra de quase toda linha ("Or gâ nica d o Municíp io"), sem que nenhuma linha
    chegue a `espacada`: há um pedaço de uma ou duas letras, entre palavras minúsculas, a cada quarenta palavras. A alínea, a unidade de
    medida e a sigla não são pedaço: vêm antes de pontuação, depois de número ou em maiúsculas."""
    pedacos = sum(p in SO_EM_MAIUSCULAS or p not in CURTAS and p not in RARAS for p in PEDACO.findall(texto))
    return pedacos >= 5 and pedacos >= len(PALAVRA.findall(texto)) / 40


def ha(texto):
    return any(map(espacada, texto.split("\n"))) or fragmentado(texto)


def cortes(linha):
    """Em que letra acaba cada pedaço da linha, sem contar os espaços."""
    fins, n = [], 0
    for pedaco in linha.split():
        n += len(pedaco)
        fins.append(n)
    return fins


def colou(linha, trecho, palavras):
    """A leitura crua às vezes cola as palavras ("QUADRA16 LOTEAMENTOALIANÇA", "recursosfinanceirosparacusteio").

    A palavra nova está colada quando passa de 20 letras ou quando todos os pedaços dela são `palavras` que a própria leitura crua
    traz separadas em outro ponto: "LOTEAMENTO" e "ALIANÇA" são, e os de "incorpor ação" não."""
    letras, antes, de = ESPACOS.sub("", linha), cortes(linha), 0
    for ate in cortes(trecho):
        pontos = [de, *(c for c in antes if de < c < ate), ate]
        pedacos = [p for p in (letras[a:b].lower().strip(PONTUACAO) for a, b in zip(pontos, pontos[1:])) if p]
        if len(pedacos) > 1 and (ate - de > COMPRIDA or max(map(len, pedacos)) > 2 and all(p in palavras for p in pedacos)):
            return True
        de = ate
    return False


def corrigir(texto, cru):
    """`texto` com as linhas em pedaços trocadas pelo mesmo trecho de `cru`, a leitura do `pdftotext -raw`.

    Só é chamada para o documento que tem linha espaçada (`ha`). As outras linhas dele também mudam quando a leitura crua tem pelo
    menos dois pedaços a menos ("revogadas as disposições em co n trár io") e não cola palavras; no documento `fragmentado`, basta um
    ("Especial dos Direit os")."""
    folga = 1 if fragmentado(texto) else 2
    juntas, posicoes = [], []
    for i, c in enumerate(cru):
        if not c.isspace():
            juntas.append(c)
            posicoes.append(i)
    juntas = "".join(juntas)
    # a consoante sozinha é letra de lista ou pedaço de palavra ("Tem p o"), e não palavra
    palavras = {p for p in (p.strip(PONTUACAO) for p in cru.lower().split()) if len(p) > 1 or p in "aeoàé" or p.isdigit()}
    saida, de = [], 0
    for linha in texto.split("\n"):
        letras = ESPACOS.sub("", linha)
        # a busca segue de onde a última linha parou; a que não está dali em diante é procurada desde o começo
        i = juntas.find(letras, de) if letras else -1
        i = i if i >= 0 or not letras else juntas.find(letras)
        if i >= 0:
            de = i + len(letras)
            trecho = ESPACOS.sub(" ", cru[posicoes[i]:posicoes[de - 1] + 1])
            antes, agora = len(linha.split()), len(trecho.split())
            if agora <= .75 * antes if espacada(linha) else agora <= antes - folga and not colou(linha, trecho, palavras):
                linha = linha[:len(linha) - len(linha.lstrip())] + trecho
        saida.append(linha)
    return "\n".join(saida)
