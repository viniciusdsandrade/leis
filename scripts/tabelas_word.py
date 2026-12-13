"""As tabelas do .doc do Word 97 em diante, lidas do binário.

O textutil se perde nas linhas de tabela irregulares ou com propriedades demais: cola as células delas num parágrafo só
e, quando são as primeiras, come a abertura da tabela, e as linhas seguintes saem sem tabela, uma célula por parágrafo
(a relação de bens da Lei 1.602/2004 do Acre, de 2.500 linhas, saía assim). O binário traz tudo: cada célula acaba numa
marca, e a marca do fim da linha traz as posições das colunas e as células mescladas. comum.refazer_tabelas remonta
com isso a tabela que o textutil desfez.

As estruturas são as do MS-DOC (sprmTDefTable e TC80)."""
import collections
import struct

from numeracao_word import (_SPRM_EM_TABELA, _SPRM_FIM_DE_LINHA, _SPRM_FIM_DE_LINHA_INTERNA, MESCLA_CONTINUADA,
                            MESCLA_VERTICAL, definicao_da_linha, paragrafos_crus, propriedades)

# `linhas`, [[Celula]]; `aninhada`, se há outra tabela dentro de alguma célula
Tabela = collections.namedtuple("Tabela", "linhas aninhada")
# o texto de cada parágrafo da célula, e quantas colunas e quantas linhas ela ocupa
Celula = collections.namedtuple("Celula", "paragrafos colunas linhas")

_SPRM_CELULA_INTERNA = 0x244B
# as fronteiras de coluna de linhas diferentes que distam até isto (em vigésimos de ponto, quase 1 mm) são a mesma
_FOLGA_DE_COLUNA = 50


class TabelaIlegivel(ValueError):
    """O documento tem tabela cuja estrutura não fecha."""


def _bordas_e_marcas(grpprl, quantas):
    """([posição de cada fronteira de coluna], [marcas do TC80 de cada célula]) da linha, das propriedades da marca do
    fim dela; `quantas` são as células que o texto da linha tem."""
    bordas, marcas = definicao_da_linha(grpprl)
    if not bordas or len(marcas) != quantas or any(a > b for a, b in zip(bordas, bordas[1:])):
        raise TabelaIlegivel(f"linha de tabela com {quantas} células e {len(marcas)} colunas")
    return bordas, marcas


def _indice_das_colunas(linhas_de_bordas):
    """{posição: coluna} das fronteiras de todas as linhas da tabela, juntas as que distam até _FOLGA_DE_COLUNA, a não
    ser que sejam as duas de uma mesma célula."""
    posicoes = sorted({b for bordas in linhas_de_bordas for b in bordas})
    da_mesma_linha = {(a, b) for bordas in linhas_de_bordas for a, b in zip(bordas, bordas[1:]) if a != b}
    indices, coluna, grupo = {}, 0, posicoes[:1]
    for p in posicoes:
        if p - grupo[0] > _FOLGA_DE_COLUNA or any((q, p) in da_mesma_linha for q in grupo):
            coluna, grupo = coluna + 1, [p]
        elif p != grupo[0]:
            grupo.append(p)
        indices[p] = coluna
    return indices


def _vazia(celula):
    return not any(conteudo.strip("\0 ") or numerado for conteudo, _, numerado in celula)


def _tabela(linhas, aninhada, omitidos):
    """Tabela das linhas cruas, [([[(texto do parágrafo, posição, se tem número)] da célula], bordas, marcas)]. Põe em
    `omitidos` a posição dos parágrafos da célula vazia que continua a de cima."""
    indices = _indice_das_colunas([bordas for _, bordas, _ in linhas])
    saida, abertas = [], {}  # abertas: {(coluna, colunas): (linha, posição) da célula que a mescla vertical estende}
    for celulas, bordas, marcas in linhas:
        da_linha, novas = [], {}
        if indices[bordas[0]]:  # a linha que começa mais à direita que a tabela
            da_linha.append(Celula([], indices[bordas[0]], 1))
        for k, celula in enumerate(celulas):
            coluna = indices[bordas[k]]
            lugar = (coluna, max(1, indices[bordas[k + 1]] - coluna))
            vertical = marcas[k] & MESCLA_VERTICAL
            if vertical == MESCLA_CONTINUADA and lugar in abertas and _vazia(celula):
                linha, posicao = novas[lugar] = abertas[lugar]
                saida[linha][posicao] = saida[linha][posicao]._replace(linhas=len(saida) - linha + 1)
                omitidos.update(ordem for _, ordem, _ in celula)
            else:
                if vertical:
                    novas[lugar] = (len(saida), len(da_linha))
                da_linha.append(Celula([conteudo for conteudo, _, _ in celula], lugar[1], 1))
        saida.append(da_linha)
        abertas = novas
    return Tabela(saida, aninhada)


def blocos_do_doc(doc, texto, numerados=()):
    """([str ou Tabela], omitidos): os parágrafos fora de tabela e as tabelas do documento principal do .doc, na ordem;
    e a posição, em numeracao_word.paragrafos_crus, dos parágrafos das tabelas que elas não trazem. São os da linha toda
    oculta e os da célula vazia que continua a de cima. `doc` e `texto` são os de paragrafos_crus; `numerados`, a
    posição dos parágrafos com número de lista, que não deixam a célula vazia."""
    blocos, omitidos, linhas, celulas, celula, aninhada = [], set(), [], [], [], False

    def fechar_tabela():
        nonlocal linhas, aninhada
        if linhas:
            blocos.append(_tabela(linhas, aninhada, omitidos))
        linhas, aninhada = [], False

    try:
        for ordem, (conteudo, marca, _, grpprl) in enumerate(paragrafos_crus(doc, texto)):
            ligadas = {codigo for codigo, operando in propriedades(grpprl) if operando == b"\x01"}
            if _SPRM_EM_TABELA not in ligadas:
                if celulas or celula:
                    raise TabelaIlegivel("parágrafo fora de tabela no meio da linha")
                fechar_tabela()
                blocos.append(conteudo)
                continue
            aninhada = aninhada or bool(ligadas & {_SPRM_CELULA_INTERNA, _SPRM_FIM_DE_LINHA_INTERNA})
            if _SPRM_FIM_DE_LINHA in ligadas:
                if celula or conteudo.strip("\0 ") or not celulas:
                    raise TabelaIlegivel("fim de linha de tabela depois de texto")
                da_linha = [paragrafo for c in celulas for paragrafo in c]
                # a linha só com texto oculto o Word não mostra
                if any("\0" in p for p, _, _ in da_linha) and not any(p.strip("\0 \xa0") for p, _, _ in da_linha):
                    omitidos.update(posicao for _, posicao, _ in da_linha)
                else:
                    linhas.append((celulas, *_bordas_e_marcas(grpprl, len(celulas))))
                celulas = []
                continue
            celula.append((conteudo, ordem, ordem in numerados))
            if marca == "\x07":
                celulas.append(celula)
                celula = []
        if celulas or celula:
            raise TabelaIlegivel("linha de tabela sem fim")
        fechar_tabela()
    except (struct.error, IndexError, UnicodeDecodeError):
        raise TabelaIlegivel("propriedades de tabela ilegíveis") from None
    return blocos, omitidos
