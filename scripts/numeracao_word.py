"""A numeração automática dos parágrafos do Word: no .doc do Word 97 em diante, no .docx e no RTF.

O Word guarda o número da lista fora do texto. O parágrafo diz a lista e o nível, e o número ("a)", "II -", "3.1.1.1")
é a conta dos parágrafos de antes, no formato do nível. O textutil não o escreve: as alíneas da Lei 1.669/2005 do Acre
saíam sem a letra, e as despesas da Lei 181/1968, sem o código ("- PESSOAL CIVIL" no lugar de "3.1.1.1 - PESSOAL
CIVIL"). Aqui cada parágrafo sai com o número que o Word mostra, e comum.com_numeracao o leva ao HTML do textutil.

As estruturas são as do MS-DOC (PlfLst, PlfLfo, STSH e PapxFkp) e do ECMA-376 (parte 1, 17.9)."""
import bisect
import collections
import io
import itertools
import re
import struct
import xml.etree.ElementTree as ET
import zipfile

# o texto do parágrafo, sem a marca que o fecha; o número da lista, ou "" no parágrafo sem número; se ele está numa
# célula de tabela; e, no .doc, a posição dele em paragrafos_crus
Paragrafo = collections.namedtuple("Paragrafo", "texto numero celula ordem", defaults=(False, None))
# Um nível da lista: o número inicial; o formato (o nfc do MS-DOC); o texto, em que os caracteres de 0 a 8 são o lugar
# do número de cada nível; `legal`, que põe em algarismos os números dos níveis de cima; e `reinicio`, quantos dos
# níveis de cima, a partir do primeiro, fazem este recomeçar
Nivel = collections.namedtuple("Nivel", "inicio formato texto legal reinicio")
NIVEIS = 9
ALGARISMO, ROMANO, ROMANO_MINUSCULO, LETRA, LETRA_MINUSCULA, COM_ZERO, SIMBOLO, SEM_NUMERO = 0, 1, 2, 3, 4, 22, 23, 255
_ROMANOS = ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"),
            (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))


class NumeracaoIlegivel(ValueError):
    """O documento tem parágrafo de lista cujo número não se deduz com segurança; a mensagem diz o motivo."""


def escrever_numero(n, formato):
    """O número `n` no formato do Word: 4 em LETRA_MINUSCULA é "d", e 28 é "bb", como o Word continua depois do z."""
    if formato in (SIMBOLO, SEM_NUMERO):
        return ""
    if formato == ALGARISMO:
        return str(n)
    if formato == COM_ZERO:
        return f"{n:02d}"
    if n > 0 and formato in (LETRA, LETRA_MINUSCULA):
        letras = chr(ord("A") + (n - 1) % 26) * ((n - 1) // 26 + 1)
        return letras if formato == LETRA else letras.lower()
    if 0 < n < 4000 and formato in (ROMANO, ROMANO_MINUSCULO):
        romano = ""
        for valor, algarismos in _ROMANOS:
            romano, n = romano + algarismos * (n // valor), n % valor
        return romano if formato == ROMANO else romano.lower()
    raise NumeracaoIlegivel(f"numeração automática do Word em formato não previsto ({formato}); conferir o documento")


def _marcador(texto):
    """O símbolo da lista sem número: o traço como ele é, e qualquer outro desenho como "•". O símbolo é um código
    que só vale na fonte dele (Symbol, Wingdings), e o círculo vazio é um "o" na Courier, que em português seria o
    artigo."""
    texto = texto.strip()
    return texto if texto in ("-", "–", "—") else "-" if texto == "\uf02d" else "•" if texto else ""


class Contagem:
    """A conta das listas de um documento, na ordem dos parágrafos."""

    def __init__(self):
        self.contas, self.iniciadas = {}, set()

    def numero(self, lista, referencia, ilvl, niveis, inicios):
        """O número do próximo parágrafo do nível `ilvl` da `lista`.

        Mais de uma `referencia` (o LFO do .doc, o num do .docx) usa a mesma lista e continua a conta dela. A que traz
        em `inicios` o número inicial de um nível recomeça a conta dele no primeiro parágrafo em que aparece. `niveis`
        são os da lista, com os que a referência troca: a troca só do formato não recomeça a conta. O nível de cima que
        o documento não usou vale o número inicial: as despesas da Lei 319/1970 do Acre só usam o quarto nível de uma
        lista que começa em 3, 1, 4 e 0, e são "3.1.4.0" e "3.1.4.1"."""
        conta = self.contas.setdefault(lista, [None] * NIVEIS)
        if conta[ilvl] is None or ilvl in inicios and (referencia, ilvl) not in self.iniciadas:
            conta[ilvl] = inicios.get(ilvl, niveis[ilvl].inicio)
        else:
            conta[ilvl] += 1
        self.iniciadas.add((referencia, ilvl))
        for k in range(ilvl):
            if conta[k] is None:
                conta[k] = inicios.get(k, niveis[k].inicio)
        for k in range(ilvl + 1, NIVEIS):
            if ilvl < niveis[k].reinicio:
                conta[k] = None
        nivel = niveis[ilvl]
        if nivel.formato == SIMBOLO:
            return _marcador(nivel.texto)

        def escrito(c):
            k = ord(c)
            if k >= NIVEIS:
                return c
            formato = niveis[k].formato
            if nivel.legal and k != ilvl and formato != COM_ZERO:
                formato = ALGARISMO
            return escrever_numero(conta[k], formato)

        return " ".join("".join(map(escrito, nivel.texto)).split())


# ---- .doc do Word 97 em diante

# o par do FIB com a posição e o tamanho de cada estrutura no fluxo de tabela
_STSH, _PLCF_SED, _PLCF_BTE_CHPX, _PLCF_BTE_PAPX, _PLF_LST, _PLF_LFO = 1, 6, 12, 13, 73, 74
# as propriedades do parágrafo: a lista (o número do LFO) e o nível; se ele está em tabela; e se é a marca de fim de
# linha de tabela, da de fora ou da que está dentro de uma célula
_SPRM_LISTA, _SPRM_NIVEL, _SPRM_EM_TABELA = 0x460B, 0x260A, 0x2416
_SPRM_FIM_DE_LINHA, _SPRM_FIM_DE_LINHA_INTERNA = 0x2417, 0x244C
# as propriedades que não cabem no lugar delas ficam no fluxo Data, e aqui só vem a posição lá
_SPRM_NO_FLUXO_DATA = 0x6646
# a linha de tabela: as fronteiras das colunas e as marcas das células; e nelas, as da mescla vertical (a célula que
# continua a de cima e a primeira)
_SPRM_DEFINICAO_DA_LINHA, MESCLA_CONTINUADA, MESCLA_VERTICAL = 0xD608, 0x20, 0x60
# a letra que o Word esconde; e os valores da propriedade de letra ligada: sim, e o contrário do estilo, que não a traz
_SPRM_OCULTO, _LIGADA = 0x083C, (b"\x01", b"\x81")
# os bytes do operando pelos três bits altos do código; o 6 é variável
_TAMANHO_DO_OPERANDO = {0: 1, 1: 1, 2: 2, 3: 4, 4: 2, 5: 2, 7: 3}


def propriedades(grpprl):
    """(código, operando) de cada propriedade (Prl) do grpprl."""
    i = 0
    while i + 2 < len(grpprl):
        codigo = struct.unpack_from("<H", grpprl, i)[0]
        i += 2
        tamanho = _TAMANHO_DO_OPERANDO.get(codigo >> 13)
        if tamanho is None:
            tamanho = grpprl[i] + 1
            if codigo == 0xD608:  # sprmTDefTable: dois bytes de tamanho
                tamanho = struct.unpack_from("<H", grpprl, i)[0] + 1
            elif codigo == 0xC615 and grpprl[i] == 255:  # sprmPChgTabs: as tabulações tiradas e as postas
                tiradas = grpprl[i + 1]
                tamanho = 3 + 4 * tiradas + 3 * grpprl[i + 2 + 4 * tiradas]
        yield codigo, grpprl[i:i + tamanho]
        i += tamanho


def _lista_e_nivel(grpprl, lista=0, nivel=0):
    """(lista, nível) do grpprl, a partir dos herdados. A lista é o número do LFO, a partir de 1; 0 é nenhuma."""
    for codigo, operando in propriedades(grpprl):
        if codigo == _SPRM_LISTA:
            lista = struct.unpack("<H", operando)[0]
            # 0xF801 tira o parágrafo da lista do estilo; daí para cima é o LFO com o recuo do próprio parágrafo
            lista = 0 if lista == 0xF801 else 0x10000 - lista if lista > 0xF801 else lista
        elif codigo == _SPRM_NIVEL:
            nivel = operando[0]
    return lista, nivel


def _estrutura(doc, par):
    posicao, tamanho = doc.estruturas[par] if par < len(doc.estruturas) else (0, 0)
    return doc.tabela[posicao:posicao + tamanho] if tamanho else b""


def _estilos(doc):
    """{estilo: (lista, nível)} dos estilos de parágrafo, com o que cada um herda do estilo de base."""
    stsh = _estrutura(doc, _STSH)
    if not stsh:
        return {}
    inicio, quantos, tamanho_da_base = struct.unpack_from("<3H", stsh)
    i, bases, proprios = 2 + inicio, {}, {}
    for estilo in range(quantos):
        tamanho = struct.unpack_from("<H", stsh, i)[0]
        std, i = stsh[i + 2:i + 2 + tamanho], i + 2 + tamanho + tamanho % 2
        if not std:
            continue
        tipo_e_base = struct.unpack_from("<H", std, 2)[0]
        bases[estilo] = tipo_e_base >> 4
        if tipo_e_base & 0xF == 1:  # o estilo de parágrafo: depois do nome, o UPX com o próprio número e o grpprl
            upx = tamanho_da_base + 2 + 2 * struct.unpack_from("<H", std, tamanho_da_base)[0] + 2
            upx += upx % 2
            proprios[estilo] = std[upx + 4:upx + 2 + struct.unpack_from("<H", std, upx)[0]]
    resolvidos = {}

    def resolver(estilo, vistos=()):
        if estilo not in bases or estilo in vistos:
            return 0, 0
        if estilo not in resolvidos:
            herdado = resolver(bases[estilo], (*vistos, estilo))
            resolvidos[estilo] = _lista_e_nivel(proprios.get(estilo, b""), *herdado)
        return resolvidos[estilo]

    return {estilo: resolver(estilo) for estilo in bases}


def _nivel_do_doc(dados, i, ilvl):
    """(Nivel, posição seguinte) do LVL em dados[i:]."""
    inicio, formato, marcas = struct.unpack_from("<iBB", dados, i)
    tamanhos, reinicio = dados[i + 24] + dados[i + 25], dados[i + 26]
    i += 28 + tamanhos
    letras = struct.unpack_from("<H", dados, i)[0]
    texto = dados[i + 2:i + 2 + 2 * letras].decode("utf-16-le", "surrogatepass")
    return (Nivel(inicio, formato, texto, bool(marcas & 4), reinicio if marcas & 8 else ilvl), i + 2 + 2 * letras)


def _listas_do_doc(doc):
    """({lista: [Nivel]}, [(lista, {nível: Nivel trocado}, {nível: número inicial trocado})]): as listas do documento e
    os LFO, a que o parágrafo se refere pelo número de ordem."""
    plf = _estrutura(doc, _PLF_LST)
    listas, lfos = {}, []
    if plf:
        # os níveis vêm logo depois do PlfLst, fora do tamanho que o FIB dá
        dados, i = doc.tabela[doc.estruturas[_PLF_LST][0]:], len(plf)
        for k in range(struct.unpack_from("<H", plf)[0]):
            lista, simples = struct.unpack_from("<i", plf, 2 + 28 * k)[0], plf[2 + 28 * k + 26] & 1
            listas[lista] = []
            for ilvl in range(1 if simples else NIVEIS):
                nivel, i = _nivel_do_doc(dados, i, ilvl)
                listas[lista].append(nivel)
            listas[lista] += listas[lista][-1:] * (NIVEIS - len(listas[lista]))
    plf = _estrutura(doc, _PLF_LFO)
    if plf:
        quantos = struct.unpack_from("<I", plf)[0]
        i = 4 + 16 * quantos
        for k in range(quantos):
            lista, trocas = struct.unpack_from("<i", plf, 4 + 16 * k)[0], plf[4 + 16 * k + 12]
            niveis, inicios = {}, {}
            i += 4
            for _ in range(trocas):
                inicio, marcas = struct.unpack_from("<iI", plf, i)
                i, ilvl = i + 8, marcas & 0xF
                if marcas & 0x20:
                    niveis[ilvl], i = _nivel_do_doc(plf, i, ilvl)
                    inicio = niveis[ilvl].inicio
                if marcas & 0x10:
                    inicios[ilvl] = inicio
            lfos.append((lista, niveis, inicios))
    return listas, lfos


def _trechos_com_propriedades(doc):
    """[(posição inicial, posição final, estilo, grpprl)] dos trechos do fluxo WordDocument, em ordem (PapxFkp)."""
    plc = _estrutura(doc, _PLCF_BTE_PAPX)
    quantas, trechos = (len(plc) - 4) // 8, []
    for k in range(quantas):
        pagina = struct.unpack_from("<I", plc, 4 * (quantas + 1) + 4 * k)[0] & 0x3FFFFF
        fkp = doc.wd[512 * pagina:512 * (pagina + 1)]
        quantos = fkp[511]
        posicoes = struct.unpack_from(f"<{quantos + 1}I", fkp)
        for j in range(quantos):
            estilo, grpprl, i = 0, b"", 2 * fkp[4 * (quantos + 1) + 13 * j]
            if i:
                # o tamanho em palavras, com o byte dele, ou sem ele, no byte seguinte; o estilo vem sempre, mesmo com o
                # tamanho de um byte (Lei 1.104/1993 do Acre)
                papx = fkp[i + 1:i + max(3, 2 * fkp[i])] if fkp[i] else fkp[i + 2:i + 2 + 2 * fkp[i + 1]]
                estilo, grpprl = struct.unpack_from("<H", papx)[0], papx[2:]
            trechos.append((posicoes[j], posicoes[j + 1], estilo, grpprl))
    return sorted(trechos, key=lambda trecho: trecho[:2])


def trechos_de_letra(doc):
    """[(posição inicial, posição final, grpprl)] dos trechos do fluxo WordDocument com a mesma formatação de letra, em
    ordem (ChpxFkp)."""
    plc = _estrutura(doc, _PLCF_BTE_CHPX)
    quantas, trechos = (len(plc) - 4) // 8, []
    for k in range(quantas):
        pagina = struct.unpack_from("<I", plc, 4 * (quantas + 1) + 4 * k)[0] & 0x3FFFFF
        fkp = doc.wd[512 * pagina:512 * (pagina + 1)]
        quantos = fkp[511]
        posicoes = struct.unpack_from(f"<{quantos + 1}I", fkp)
        for j in range(quantos):
            i = 2 * fkp[4 * (quantos + 1) + j]
            trechos.append((posicoes[j], posicoes[j + 1], fkp[i + 1:i + 1 + fkp[i]] if i else b""))
    return sorted(trechos)


def sem_texto_oculto(doc, texto):
    """`texto`, o de comum.texto_do_word, com "\\0" no lugar de cada caractere que a formatação do documento esconde
    (sprmCFVanish). O Word não o mostra, e o textutil o omite: a relação de bens da Lei 1.533/2004 do Acre esconde
    linhas inteiras da tabela. As marcas de parágrafo e de célula escondidas ficam."""
    trechos = [(de, ate) for de, ate, grpprl in trechos_de_letra(doc)
               if dict(propriedades(grpprl)).get(_SPRM_OCULTO) in _LIGADA]
    if not trechos:
        return texto
    fins = [fim for _, fim in trechos]
    unidades = [u for c in texto for u in ((c,) if c <= "\uffff" else (c, ""))]
    for primeiro, limite, fc, largura in doc.pecas:
        limite = min(limite, len(unidades))  # as peças seguem pelos cabeçalhos e notas, e `texto` é só o principal
        acaba = fc + (limite - primeiro) * largura
        for de, ate in itertools.takewhile(lambda t: t[0] < acaba, trechos[bisect.bisect_right(fins, fc):]):
            for k in range(primeiro + (max(de, fc) - fc) // largura, primeiro + (min(ate, acaba) - fc) // largura):
                if unidades[k] not in ("\r", "\x07", "\x0c"):
                    unidades[k] = "\0"
    return "".join(unidades)


def paragrafos_crus(doc, texto):
    """[(texto, marca, estilo, grpprl)] do documento principal do .doc, na ordem: cada parágrafo com a marca que o
    fecha, "\\r", "\\x07" (o fim da célula ou da linha de tabela) ou "\\x0c" (o fim da seção). `doc` é o DocumentoWord
    de comum; `texto`, o de comum.texto_do_word ou outro do mesmo tamanho, em que o chamador cobre o que não quer de volta (as
    instruções de campo)."""
    trechos = _trechos_com_propriedades(doc)
    sed = _estrutura(doc, _PLCF_SED)
    # o 0x0C fecha o parágrafo no fim da seção; no meio dele, é quebra de página
    secoes = set(struct.unpack_from(f"<{(len(sed) - 4) // 16 + 1}I", sed)) if sed else set()
    pecas = [peca[0] for peca in doc.pecas]
    comecos = [trecho[0] for trecho in trechos]
    # a posição no documento conta unidades de UTF-16: o caractere fora do plano básico ocupa duas
    unidades = [u for c in texto for u in ((c,) if c <= "\uffff" else (c, ""))]
    paragrafos, inicio = [], 0
    for i, c in enumerate(unidades):
        if c not in ("\r", "\x07") and not (c == "\x0c" and i + 1 in secoes):
            continue
        # as propriedades do parágrafo são as da marca que o fecha
        cp, _, fc, largura = doc.pecas[bisect.bisect_right(pecas, i) - 1]
        fc += (i - cp) * largura
        trecho = trechos[max(0, bisect.bisect_right(comecos, fc) - 1)] if trechos else (0, 0, 0, b"")
        estilo, grpprl = trecho[2:] if trecho[0] <= fc < trecho[1] else (0, b"")
        for codigo, operando in propriedades(grpprl):
            if codigo == _SPRM_NO_FLUXO_DATA:
                posicao = struct.unpack("<I", operando)[0]
                grpprl = doc.dados[posicao + 2:posicao + 2 + struct.unpack_from("<H", doc.dados, posicao)[0]]
                break
        paragrafos.append(("".join(unidades[inicio:i]), c, estilo, grpprl))
        inicio = i + 1
    return paragrafos


def definicao_da_linha(grpprl):
    """([posição de cada fronteira de coluna], [marcas do TC80 de cada célula]) da linha de tabela, das propriedades da
    marca do fim dela (sprmTDefTable); ([], []) sem elas."""
    for codigo, operando in propriedades(grpprl):
        if codigo == _SPRM_DEFINICAO_DA_LINHA:
            colunas = operando[2]
            celulas = operando[3 + 2 * (colunas + 1):]
            return (list(struct.unpack_from(f"<{colunas + 1}h", operando, 3)),
                    [struct.unpack_from("<H", celulas, 20 * k)[0] if 20 * k + 2 <= len(celulas) else 0
                     for k in range(colunas)])
    return [], []


def paragrafos_do_doc(doc, texto):
    """[Paragrafo] do documento principal do .doc, na ordem, sem as marcas de fim de linha de tabela; vazio no documento
    sem lista. `doc` e `texto` são os de paragrafos_crus."""
    if not _estrutura(doc, _PLF_LFO):
        return []
    try:
        listas, lfos = _listas_do_doc(doc)
        estilos, paragrafos, contagem = _estilos(doc), [], Contagem()
        for ordem, (conteudo, _, estilo, grpprl) in enumerate(paragrafos_crus(doc, texto)):
            marcas = {codigo for codigo, operando in propriedades(grpprl) if operando == b"\x01"}
            if marcas & {_SPRM_FIM_DE_LINHA, _SPRM_FIM_DE_LINHA_INTERNA}:
                continue
            lfo, ilvl = _lista_e_nivel(grpprl, *estilos.get(estilo, (0, 0)))
            numero = ""
            if 0 < lfo <= len(lfos) and ilvl < NIVEIS and lfos[lfo - 1][0] in listas:
                lista, trocados, inicios = lfos[lfo - 1]
                niveis = [trocados.get(k, nivel) for k, nivel in enumerate(listas[lista])]
                numero = contagem.numero(lista, lfo, ilvl, niveis, inicios)
            paragrafos.append(Paragrafo(conteudo, numero, _SPRM_EM_TABELA in marcas, ordem))
        return paragrafos
    except (struct.error, IndexError, UnicodeDecodeError):
        raise NumeracaoIlegivel("numeração automática do Word ilegível no .doc; conferir o documento") from None


# ---- .docx

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_FORMATOS_DOCX = {"decimal": ALGARISMO, "upperRoman": ROMANO, "lowerRoman": ROMANO_MINUSCULO, "upperLetter": LETRA,
                  "lowerLetter": LETRA_MINUSCULA, "decimalZero": COM_ZERO, "bullet": SIMBOLO, "none": SEM_NUMERO}
# o que está dentro do parágrafo e não é texto dele: as propriedades, o texto que a revisão excluiu, a instrução de
# campo e a cópia da caixa de texto para o leitor antigo
_FORA_DO_TEXTO_DOCX = {_W + nome for nome in ("pPr", "rPr", "del", "moveFrom", "instrText", "delText")} | {
    "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"}


def _valor(no, nome, padrao=None):
    """O atributo w:val do filho `nome` do elemento, ou `padrao` quando não há o filho."""
    filho = no.find(_W + nome) if no is not None else None
    return padrao if filho is None else filho.get(_W + "val", padrao)


def _niveis_do_docx(no):
    """{nível: Nivel} dos w:lvl dentro do elemento (abstractNum ou lvlOverride)."""
    niveis = {}
    for lvl in no.findall(_W + "lvl"):
        ilvl = int(lvl.get(_W + "ilvl"))
        legal = lvl.find(_W + "isLgl")
        niveis[ilvl] = Nivel(
            int(_valor(lvl, "start", 0)), _FORMATOS_DOCX.get(_valor(lvl, "numFmt", "decimal"), _valor(lvl, "numFmt")),
            re.sub(r"%([1-9])", lambda m: chr(int(m[1]) - 1), _valor(lvl, "lvlText", "") or ""),
            legal is not None and legal.get(_W + "val", "1") not in ("0", "false"),
            int(_valor(lvl, "lvlRestart", ilvl)))
    return niveis


def paragrafos_do_docx(bruto):
    """[Paragrafo] do documento principal do .docx, na ordem; vazio no documento sem lista e no que não é .docx."""
    try:
        with zipfile.ZipFile(io.BytesIO(bruto)) as z:
            if "word/numbering.xml" not in z.namelist():
                return []
            partes = {nome: z.read(f"word/{nome}.xml") for nome in ("document", "numbering", "styles")
                      if f"word/{nome}.xml" in z.namelist()}
    except (zipfile.BadZipFile, OSError):
        return []
    try:
        corpo, numeracao = ET.fromstring(partes["document"]), ET.fromstring(partes["numbering"])
        folha = ET.fromstring(partes.get("styles", b"<vazia/>"))
        estilos = {e.get(_W + "styleId"): e for e in folha.findall(_W + "style")}
        padrao = next((nome for nome, e in estilos.items() if e.get(_W + "type") == "paragraph"
                       and e.get(_W + "default") in ("1", "true")), None)
        nums = {n.get(_W + "numId"): n for n in numeracao.findall(_W + "num")}
        abstratos = {a.get(_W + "abstractNumId"): a for a in numeracao.findall(_W + "abstractNum")}

        def lista(num):
            """(abstractNum, {nível: Nivel}) do num; a lista que é só o nome de um estilo de lista é a do estilo."""
            abstrato = _valor(nums[num], "abstractNumId")
            apelido = _valor(abstratos[abstrato], "numStyleLink")
            if apelido in estilos:
                do_estilo = _valor(estilos[apelido].find(f"{_W}pPr/{_W}numPr"), "numId")
                if do_estilo in nums:
                    abstrato = _valor(nums[do_estilo], "abstractNumId")
            return abstrato, _niveis_do_docx(abstratos[abstrato])

        def do_estilo(nome, vistos=()):
            """(num, nível) que o estilo de parágrafo dá, ou herda do de base."""
            if nome not in estilos or nome in vistos:
                return None, None
            num_pr = estilos[nome].find(f"{_W}pPr/{_W}numPr")
            num, ilvl = _valor(num_pr, "numId"), _valor(num_pr, "ilvl")
            herdado = do_estilo(_valor(estilos[nome], "basedOn"), (*vistos, nome)) if num is None else (None, None)
            if num is not None and ilvl is None and num in nums:
                # o estilo de título não diz o nível: é o do nível da lista que traz o nome dele
                ilvl = next((lvl.get(_W + "ilvl") for lvl in abstratos[lista(num)[0]].findall(_W + "lvl")
                             if _valor(lvl, "pStyle") == nome), None)
            return num if num is not None else herdado[0], ilvl if ilvl is not None else herdado[1]

        paragrafos, contagem, listas = [], Contagem(), {}

        def percorrer(no, partes, celula=False):
            for filho in no:
                if filho.tag in _FORA_DO_TEXTO_DOCX:
                    continue
                if filho.tag == _W + "p":
                    lugar, texto = len(paragrafos), []
                    # antes dos parágrafos da caixa de texto que houver dentro dele
                    paragrafos.append(Paragrafo("", numero_do(filho), celula))
                    percorrer(filho, texto)
                    paragrafos[lugar] = paragrafos[lugar]._replace(texto="".join(texto))
                elif filho.tag == _W + "t":
                    partes.append(filho.text or "")
                elif filho.tag == _W + "noBreakHyphen":
                    partes.append("-")
                elif filho.tag in (_W + "tab", _W + "br", _W + "cr"):
                    partes.append(" ")
                else:
                    percorrer(filho, partes, celula or filho.tag == _W + "tc")

        def numero_do(paragrafo):
            ppr = paragrafo.find(_W + "pPr")
            num_pr = ppr.find(_W + "numPr") if ppr is not None else None
            num, ilvl = _valor(num_pr, "numId"), _valor(num_pr, "ilvl")
            num_do_estilo, ilvl_do_estilo = do_estilo(_valor(ppr, "pStyle", padrao))
            if num is None:
                num, ilvl = num_do_estilo, ilvl if ilvl is not None else ilvl_do_estilo
            ilvl = int(ilvl or 0)
            if num not in nums or ilvl >= NIVEIS:  # o num 0 tira o parágrafo da lista do estilo
                return ""
            if num not in listas:
                abstrato, niveis = lista(num)
                inicios = {}
                for troca in nums[num].findall(_W + "lvlOverride"):
                    niveis.update(_niveis_do_docx(troca))
                    if troca.find(_W + "startOverride") is not None:
                        inicios[int(troca.get(_W + "ilvl"))] = int(_valor(troca, "startOverride", 0))
                vazio = Nivel(0, SEM_NUMERO, "", False, 0)
                listas[num] = abstrato, [niveis.get(k, vazio) for k in range(NIVEIS)], inicios
            abstrato, niveis, inicios = listas[num]
            return contagem.numero(abstrato, num, ilvl, niveis, inicios)

        percorrer(corpo, [])
        return paragrafos
    except NumeracaoIlegivel:
        raise
    except (KeyError, TypeError, ValueError, ET.ParseError):
        raise NumeracaoIlegivel("numeração automática do Word ilegível no .docx; conferir o documento") from None


# ---- RTF

# o número da lista no texto que comum.texto_do_rtf lê: o Word o grava por extenso, para o leitor que não conta a lista
INICIO_NUMERO_RTF, FIM_NUMERO_RTF = "\x02", "\x03"


def paragrafos_do_rtf(texto):
    """[Paragrafo] do RTF, na ordem, do texto que comum.texto_do_rtf lê dele."""
    paragrafos = []
    for paragrafo in texto.split("\r"):
        antes, marca, resto = paragrafo.partition(INICIO_NUMERO_RTF)
        numero, _, depois = resto.partition(FIM_NUMERO_RTF)
        numero = " ".join(numero.split())
        # o símbolo da lista sem número é um caractere só: "·" na fonte Symbol, "o" na Courier
        if len(numero) == 1 and (not numero.isalnum() or numero == "o"):
            numero = _marcador(numero)
        paragrafos.append(Paragrafo(antes + depois if marca else paragrafo, numero))
    return paragrafos
