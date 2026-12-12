"""A planilha do Excel embutida no documento do Word: as células dela, como o Word as mostra.

O textutil não traz o objeto embutido: as tabelas da receita e da despesa dos orçamentos do Acre (Leis 1.347/2000,
1.470/2002 e 1.522/2003) são planilhas, e a lei saía sem elas. O objeto guarda duas coisas: a planilha inteira (o fluxo
Workbook, em BIFF8) e a figura da parte dela que aparece na página (\\x03PRINT, em WMF, ou \\x03EPRINT, em EMF). A
tabela sai das células, e a figura é a prova: a planilha só vale quando os textos das duas são os mesmos.

As estruturas são as do MS-CFB, do MS-XLS e do MS-WMF."""
import collections
import html
import re
import struct

MARCA_OLE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
_FIM = 0xFFFFFFFA  # a partir daqui o número não é de setor
# os formatos de número que o Excel não grava, pelo código
_FORMATOS = {0: "General", 1: "0", 2: "0.00", 3: "#,##0", 4: "#,##0.00", 9: "0%", 10: "0.00%", 37: "#,##0_);(#,##0)",
             38: "#,##0_);(#,##0)", 39: "#,##0.00_);(#,##0.00)", 40: "#,##0.00_);(#,##0.00)", 49: "@"}
Folha = collections.namedtuple("Folha", "celulas mescladas colunas_ocultas linhas_ocultas")


class PlanilhaIlegivel(ValueError):
    """A planilha embutida não se lê, ou não é a que a figura dela mostra."""


def fluxos_ole(bruto):
    """{(pasta, ..., nome): bytes} de todos os fluxos do arquivo composto."""
    try:
        if bruto[:8] != MARCA_OLE:
            raise PlanilhaIlegivel("objeto embutido que não é arquivo composto")
        tamanho, tamanho_mini = 1 << struct.unpack_from("<H", bruto, 30)[0], 1 << struct.unpack_from("<H", bruto, 32)[0]
        (diretorio, _, corte, inicio_mini, _, setor_difat, quantos_difat) = struct.unpack_from("<7I", bruto, 48)

        def setor(i):
            return bruto[(i + 1) * tamanho:(i + 2) * tamanho].ljust(tamanho, b"\0")

        def numeros(dados):
            return struct.unpack(f"<{len(dados) // 4}I", dados)

        difat = list(struct.unpack_from("<109I", bruto, 76))
        for _ in range(quantos_difat):
            *da_vez, setor_difat = numeros(setor(setor_difat))
            difat += da_vez
        fat = [n for i in difat if i < _FIM for n in numeros(setor(i))]

        def cadeia(i, tabela, ler):
            pedacos = []
            while i < _FIM:
                if len(pedacos) > len(tabela):
                    raise PlanilhaIlegivel("objeto embutido com a cadeia de setores em círculo")
                pedacos.append(ler(i))
                i = tabela[i]
            return b"".join(pedacos)

        entradas = cadeia(diretorio, fat, setor)
        mini = cadeia(struct.unpack_from("<I", entradas, 116)[0], fat, setor)
        minifat = numeros(cadeia(inicio_mini, fat, setor))
        fluxos, pilha, vistos = {}, [(struct.unpack_from("<I", entradas, 76)[0], ())], set()
        while pilha:
            k, pasta = pilha.pop()
            if k >= _FIM or k in vistos:
                continue
            vistos.add(k)
            entrada = entradas[128 * k:128 * (k + 1)]
            nome = entrada[:max(0, struct.unpack_from("<H", entrada, 64)[0] - 2)].decode("utf-16-le")
            esquerda, direita, filho = struct.unpack_from("<3I", entrada, 68)
            pilha += [(esquerda, pasta), (direita, pasta)]
            if entrada[66] == 2:
                inicio, quantos = struct.unpack_from("<2I", entrada, 116)
                dados = (cadeia(inicio, fat, setor) if quantos >= corte else
                         cadeia(inicio, minifat, lambda i: mini[i * tamanho_mini:(i + 1) * tamanho_mini]))
                fluxos[(*pasta, nome)] = dados[:quantos]
            else:
                pilha.append((filho, (*pasta, nome)))
        return fluxos
    except (struct.error, IndexError, UnicodeDecodeError):
        raise PlanilhaIlegivel("objeto embutido com o arquivo composto truncado") from None


# ---- o Workbook
def _registros(dados):
    """[(posição, tipo, conteúdo)] do fluxo em BIFF8."""
    registros, i = [], 0
    while i + 4 <= len(dados):
        tipo, quantos = struct.unpack_from("<HH", dados, i)
        registros.append((i, tipo, dados[i + 4:i + 4 + quantos]))
        i += 4 + quantos
    return registros


def _cadeia(dados, i=0, largura=2):
    """O texto do BIFF8 na posição `i`: o tamanho (em um ou dois bytes), o byte das opções e as letras."""
    quantos = dados[i] if largura == 1 else struct.unpack_from("<H", dados, i)[0]
    i += largura
    return (dados[i + 1:i + 1 + 2 * quantos].decode("utf-16-le") if dados[i] & 1
            else dados[i + 1:i + 1 + quantos].decode("latin-1"))


def _textos_comuns(blocos):
    """Os textos da tabela que as células partilham (SST): o registro dela e os CONTINUE, em que o texto partido repete o
    byte das opções."""
    quantos, (bloco, i), textos = struct.unpack_from("<I", blocos[0], 4)[0], (0, 8), []

    def ler(n):
        nonlocal bloco, i
        saida = b""
        while len(saida) < n:
            if i >= len(blocos[bloco]):
                bloco, i = bloco + 1, 0
            parte = blocos[bloco][i:i + n - len(saida)]
            saida, i = saida + parte, i + len(parte)
        return saida

    for _ in range(quantos):
        faltam, opcoes = struct.unpack("<HB", ler(3))
        formatos = struct.unpack("<H", ler(2))[0] if opcoes & 8 else 0
        extra = struct.unpack("<I", ler(4))[0] if opcoes & 4 else 0
        texto = ""
        while faltam:
            if i >= len(blocos[bloco]):
                bloco, i = bloco + 1, 1
                opcoes = blocos[bloco][0]
            largura = 2 if opcoes & 1 else 1
            cabem = min(faltam, (len(blocos[bloco]) - i) // largura)
            texto += ler(cabem * largura).decode("utf-16-le" if largura == 2 else "latin-1")
            faltam -= cabem
        ler(4 * formatos + extra)
        textos.append(texto)
    return textos


def _numero_rk(v):
    """O número do registro RK: um inteiro ou a metade alta de um real, às vezes em centésimos."""
    n = (struct.unpack("<i", struct.pack("<I", v))[0] >> 2 if v & 2
         else struct.unpack("<d", struct.pack("<Q", (v & 0xFFFFFFFC) << 32))[0])
    return n / 100 if v & 1 else n


def _celulas(registros, textos):
    """Folha dos registros de uma folha: {(linha, coluna): (texto ou número, formato da célula)} e o que ela esconde."""
    celulas, mescladas, colunas, linhas, da_formula = {}, [], set(), set(), None
    for _, tipo, dados in registros:
        if tipo == 0x0A:  # EOF
            break
        if tipo in (0xFD, 0x203, 0x27E, 0x06, 0x204):
            linha, coluna, formato = struct.unpack_from("<3H", dados)
            if tipo == 0xFD:
                valor = textos[struct.unpack_from("<I", dados, 6)[0]]
            elif tipo == 0x203:
                valor = struct.unpack_from("<d", dados, 6)[0]
            elif tipo == 0x27E:
                valor = _numero_rk(struct.unpack_from("<I", dados, 6)[0])
            elif tipo == 0x204:
                valor = _cadeia(dados, 6)
            elif dados[12:14] != b"\xff\xff":  # a fórmula, com o resultado em número
                valor = struct.unpack_from("<d", dados, 6)[0]
            elif dados[6] in (0, 3):  # em texto, que vem no registro seguinte, ou vazio
                valor, da_formula = "", (linha, coluna, formato)
            else:
                raise PlanilhaIlegivel("fórmula com resultado lógico ou de erro na planilha")
            celulas[linha, coluna] = (valor, formato)
        elif tipo == 0x207 and da_formula:
            celulas[da_formula[:2]], da_formula = (_cadeia(dados), da_formula[2]), None
        elif tipo == 0xBD:
            linha, primeira = struct.unpack_from("<2H", dados)
            for k in range((len(dados) - 6) // 6):
                formato, v = struct.unpack_from("<HI", dados, 4 + 6 * k)
                celulas[linha, primeira + k] = (_numero_rk(v), formato)
        elif tipo == 0xE5:
            mescladas += [struct.unpack_from("<4H", dados, 2 + 8 * k) for k in range(struct.unpack_from("<H", dados)[0])]
        elif tipo == 0x7D:
            primeira, ultima, largura, _, opcoes = struct.unpack_from("<5H", dados)
            if opcoes & 1 or not largura:
                colunas.update(range(primeira, ultima + 1))
        elif tipo == 0x208 and struct.unpack_from("<H", dados, 12)[0] & 0x20:
            linhas.add(struct.unpack_from("<H", dados)[0])
    return Folha(celulas, mescladas, colunas, linhas)


def escrever_valor(valor, formato):
    """O valor como o Excel em português o mostra no `formato`, sem os espaços de alinhamento."""
    if isinstance(valor, str):
        return valor
    if formato.upper() == "GENERAL":
        if valor != int(valor):
            return f"{valor:.10g}".replace(".", ",")
        return str(int(valor))
    secoes = formato.split(";")
    secao = secoes[1] if valor < 0 and len(secoes) > 1 else secoes[2] if not valor and len(secoes) > 2 else secoes[0]
    sinal = "-" if valor < 0 and len(secoes) == 1 else ""
    secao = re.sub(r"\[\$([^\]-]*)[^\]]*\]", r"\1", secao)  # a moeda: [$R$-416]
    secao = re.sub(r"_.|\*.|\[[^\]]*\]", "", secao).replace('"', "").replace("\\", "")
    lugar = re.search(r"[#0,?]*[0#?](?:\.[0#?]+)?", secao)
    if not lugar or re.search("[dmyhse]", secao[:lugar.start()] + secao[lugar.end():], re.I):
        if lugar or valor:
            raise PlanilhaIlegivel(f"número da planilha em formato não previsto ({formato})")
        return secao.strip()
    if lugar.group().strip("?") == "" and not valor:  # "-"??, o traço do zero nos formatos contábeis
        return (secao[:lugar.start()] + secao[lugar.end():]).strip()
    casas = len(lugar.group().partition(".")[2])
    numero = f"{abs(valor) * (100 if '%' in secao else 1):{',' if ',' in lugar.group() else ''}.{casas}f}"
    numero = numero.translate(str.maketrans(",.", ".,"))
    return sinal + (secao[:lugar.start()] + numero + secao[lugar.end():]).strip()


def _folha_visivel(workbook):
    """(Folha, formatos, (primeira linha, última, primeira coluna, última)) da parte da planilha que a figura mostra."""
    registros = _registros(workbook)
    inicios, formatos, das_celulas, textos, ativa, faixa = [], dict(_FORMATOS), [], [], 0, (0, 0xFFFF, 0, 0xFF)
    for k, (_, tipo, dados) in enumerate(registros):
        if tipo == 0x85:
            inicios.append(struct.unpack_from("<I", dados)[0])
        elif tipo == 0x3D:
            ativa = struct.unpack_from("<H", dados, 10)[0]
        elif tipo == 0xDE:
            faixa = struct.unpack_from("<2H2B", dados, 2)
        elif tipo == 0x41E:
            formatos[struct.unpack_from("<H", dados)[0]] = _cadeia(dados, 2)
        elif tipo == 0xE0:
            das_celulas.append(struct.unpack_from("<H", dados, 2)[0])
        elif tipo == 0xFC:
            blocos = [dados]
            for _, seguinte, continua in registros[k + 1:]:
                if seguinte != 0x3C:
                    break
                blocos.append(continua)
            textos = _textos_comuns(blocos)
    folha = _celulas([r for r in registros if r[0] >= inicios[ativa]], textos)
    return folha, [formatos.get(codigo, f"código {codigo}") for codigo in das_celulas], faixa


# ---- a figura
def textos_da_figura(figura):
    """Os textos que a figura da planilha escreve, na ordem dela: um por célula, por linha ou por palavra."""
    textos = []
    emf = figura.find(b" EMF", 40, 60)
    if emf >= 0:
        i = emf - 40
        while i + 8 <= len(figura):
            tipo, quantos = struct.unpack_from("<2I", figura, i)
            if quantos < 8:
                break
            if tipo in (83, 84):  # ExtTextOutA e ExtTextOutW
                letras, onde = struct.unpack_from("<2I", figura, i + 44)
                largura = tipo - 82
                textos.append(figura[i + onde:i + onde + letras * largura].decode("cp1252" if tipo == 83 else "utf-16-le"))
            i += quantos
        return textos
    inicio = next((i for i in (0, 8, 22) if figura[i:i + 4] in (b"\x01\0\x09\0", b"\x02\0\x09\0")), None)
    if inicio is None:
        raise PlanilhaIlegivel("figura da planilha em formato não previsto")
    i = inicio + 18
    while i + 6 <= len(figura):
        palavras, funcao = struct.unpack_from("<IH", figura, i)
        if palavras < 3:
            break
        dados = figura[i + 6:i + 2 * palavras]
        if funcao == 0x0A32:  # ExtTextOut, com o retângulo quando as opções o pedem
            quantos, opcoes = struct.unpack_from("<2H", dados, 4)
            onde = 16 if opcoes & 6 else 8
            textos.append(dados[onde:onde + quantos].decode("cp1252"))
        elif funcao == 0x0521:  # TextOut
            textos.append(dados[2:2 + struct.unpack_from("<H", dados)[0]].decode("cp1252"))
        i += 2 * palavras
    return textos


def _sem_espaco(texto):
    return re.sub(r"\s+", "", texto)


def tabela_da_planilha(workbook, figura):
    """[[(texto, colunas, linhas)]] da parte da planilha que aparece no documento, sem as linhas e as colunas vazias ou
    escondidas. Os textos das células têm de ser os da `figura`."""
    try:
        folha, formatos, (linha_1, linha_n, coluna_1, coluna_n) = _folha_visivel(workbook)
        da_figura = [t for t in map(_sem_espaco, textos_da_figura(figura)) if t]
        celulas = {}
        for (linha, coluna), (valor, formato) in folha.celulas.items():
            if (not linha_1 <= linha <= linha_n or coluna > coluna_n or linha in folha.linhas_ocultas
                    or coluna in folha.colunas_ocultas):
                continue
            # a célula à esquerda da parte visível entra quando o texto dela transborda para lá
            if coluna < coluna_1 and not (isinstance(valor, str) and _sem_espaco(valor) in da_figura):
                continue
            texto = " ".join(escrever_valor(valor, formatos[formato]).split())
            if texto:
                celulas[linha, coluna] = texto
    except (struct.error, IndexError, UnicodeDecodeError, KeyError):
        raise PlanilhaIlegivel("planilha embutida truncada") from None
    das_celulas = [_sem_espaco(t) for t in celulas.values()]
    if (collections.Counter("".join(da_figura)) != collections.Counter("".join(das_celulas))
            or not all(any(t in c for c in das_celulas) for t in da_figura)):
        raise PlanilhaIlegivel("planilha embutida com células diferentes das da figura dela")
    if not celulas:
        raise PlanilhaIlegivel("planilha embutida vazia")
    linhas, colunas = sorted({linha for linha, _ in celulas}), sorted({coluna for _, coluna in celulas})
    cobertas, tamanhos = set(), {}
    for de, ate, esquerda, direita in folha.mescladas:
        juntas = [(i, j) for i in linhas if de <= i <= ate for j in colunas if esquerda <= j <= direita]
        if juntas and (de, esquerda) in celulas:
            tamanhos[de, esquerda] = (len({j for _, j in juntas}), len({i for i, _ in juntas}))
            cobertas.update(set(juntas) - {(de, esquerda)})
    return [[(celulas.get((i, j), ""), *tamanhos.get((i, j), (1, 1))) for j in colunas if (i, j) not in cobertas]
            for i in linhas]


def tabela_em_html(linhas):
    """O HTML da tabela de tabela_da_planilha."""
    saida = ["<table>\n<tbody>\n"]
    for linha in linhas:
        saida.append("<tr>\n")
        for texto, colunas, altura in linha:
            mescla = "".join(f' {nome}="{n}"' for nome, n in (("colspan", colunas), ("rowspan", altura)) if n > 1)
            saida.append(f"<td{mescla}>\n  <p>{html.escape(texto, quote=False) or '<br>'}</p>\n</td>\n")
        saida.append("</tr>\n")
    return "".join(saida) + "</tbody>\n</table>\n"


def tabela_do_objeto(fluxos):
    """O HTML da tabela do objeto embutido, dos fluxos dele, {nome: bytes}."""
    figura = fluxos.get("\x03PRINT") or fluxos.get("\x03EPRINT")
    if not fluxos.get("Workbook") or not figura:
        raise PlanilhaIlegivel("objeto embutido sem a planilha ou sem a figura dela")
    return tabela_em_html(tabela_da_planilha(fluxos["Workbook"], figura))
