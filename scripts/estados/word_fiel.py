"""Transcrição fiel de anexo em Word, DOC (do Word 97 em diante) e DOCX, ou em LibreOffice, ODT, sem programa externo.

O DOC é lido pela especificação do formato ([MS-CFB] e [MS-DOC]): a tabela de trechos dá o texto do corpo, as propriedades
de parágrafo dizem o que é célula e fim de linha de tabela, a definição da linha dá as células juntadas e as propriedades
de caractere, o negrito, o itálico e o tachado. O DOCX e o ODT são lidos do XML. O resultado é HTML simples (p, table, b, i,
s), que o html2md converte.

O que o arquivo tem e este leitor não representa impede a transcrição (`NaoTranscrito`, com o motivo): caixa de texto, nota
de rodapé, nota final, comentário, texto em revisão, texto oculto, fórmula, numeração automática e tabela dentro de tabela.
Imagem ou objeto no corpo é informado em separado: cabe a quem chama decidir.
"""
import bisect
import collections
import html as htmllib
import io
import os
import re
import struct
import sys
import zipfile
import xml.etree.ElementTree as ET

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")]
from comum import html_para_md  # noqa: E402
from releitura import ITALICO, mesmo_texto, sem_ordinal_tachado  # noqa: E402
from tachado import marcado_na_fonte, tachado_do_markdown  # noqa: E402

OLE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
LIVRE = 0xFFFFFFFE  # a partir daqui o número não é de setor
TAMANHO_DO_OPERANDO = {0: 1, 1: 1, 2: 2, 3: 4, 4: 2, 5: 2, 7: 3}
IMAGEM_NO_TEXTO = re.compile("[\x01\x08]")
RISCO = re.compile(r"\s*\d?[*+][-=*+]{20,}[*+]\s*")  # "+-------+-----+" ou "*------*---*"


class NaoTranscrito(ValueError):
    """O arquivo não dá transcrição fiel: o motivo vai para o registro."""


def formato(bruto):
    if bruto[:8] == OLE:
        return "doc"
    if bruto[:4] == b"PK\x03\x04":
        return "odt" if b"mimetypeapplication/vnd.oasis.opendocument.text" in bruto[:200] else "docx"
    return "rtf" if bruto[:5] == b"{\\rtf" else ""


def u16(dados, i):
    return struct.unpack_from("<H", dados, i)[0]


def u32(dados, i):
    return struct.unpack_from("<I", dados, i)[0]


# ------------------------------------------------------------------------------------------- arquivo composto (MS-CFB)
def fluxos_ole(bruto):
    """{caminho: bytes} dos fluxos do arquivo; a pasta interna termina em barra."""
    if bruto[:8] != OLE:
        raise NaoTranscrito("não é arquivo composto do Office")
    setor, mini = 1 << u16(bruto, 30), 1 << u16(bruto, 32)
    n_fat, inicio_dir, corte, inicio_mini, inicio_dif, n_dif = struct.unpack_from("<II4xII4xII", bruto, 44)

    def ler(n):
        return bruto[(n + 1) * setor : (n + 2) * setor]

    def inteiros(b):
        return struct.unpack(f"<{len(b) // 4}I", b[: len(b) // 4 * 4])

    difat, s = list(struct.unpack_from("<109I", bruto, 76)), inicio_dif
    for _ in range(n_dif):
        if s >= LIVRE - 1:
            break
        bloco = inteiros(ler(s))
        difat += bloco[:-1]
        s = bloco[-1]
    fat = [n for s in difat[:n_fat] for n in inteiros(ler(s))]

    def cadeia(inicio, tabela):
        saida, vistos = [], set()
        while inicio < LIVRE - 1:
            if inicio in vistos or inicio >= len(tabela):
                raise NaoTranscrito("arquivo composto danificado")
            vistos.add(inicio)
            saida.append(inicio)
            inicio = tabela[inicio]
        return saida

    diretorio = b"".join(ler(s) for s in cadeia(inicio_dir, fat))
    entradas = []
    for i in range(0, len(diretorio) - 127, 128):
        nome = diretorio[i : i + max(0, u16(diretorio, i + 64) - 2)].decode("utf-16-le", "replace")
        entradas.append((nome, diretorio[i + 66], *struct.unpack_from("<III", diretorio, i + 68), *struct.unpack_from("<II", diretorio, i + 116)))
    if not entradas:
        raise NaoTranscrito("arquivo composto danificado")
    minifat = [n for s in cadeia(inicio_mini, fat) for n in inteiros(ler(s))]
    pequenos = b"".join(ler(s) for s in cadeia(entradas[0][5], fat))
    saida, pilha, vistas = {}, [(entradas[0][4], "")], set()
    while pilha:
        i, prefixo = pilha.pop()
        if i >= len(entradas) or i in vistas:
            continue
        vistas.add(i)
        nome, tipo, esquerda, direita, filho, inicio, tamanho = entradas[i]
        pilha += [(esquerda, prefixo), (direita, prefixo)]
        if tipo == 1:
            saida[prefixo + nome + "/"] = b""
            pilha.append((filho, prefixo + nome + "/"))
        elif tipo == 2 and tamanho < corte:
            saida[prefixo + nome] = b"".join(pequenos[s * mini : (s + 1) * mini] for s in cadeia(inicio, minifat))[:tamanho] if tamanho else b""
        elif tipo == 2:
            saida[prefixo + nome] = b"".join(ler(s) for s in cadeia(inicio, fat))[:tamanho]
    return saida


# ----------------------------------------------------------------------------------------------------- DOC (MS-DOC)
def sprms(grpprl):
    """(código, operando) de cada modificador de uma lista de propriedades."""
    i = 0
    while i + 2 <= len(grpprl):
        codigo = u16(grpprl, i)
        i += 2
        if codigo == 0xD608:  # definição da tabela: tamanho em dois bytes
            if i + 2 > len(grpprl):
                return
            tamanho, i = u16(grpprl, i) - 1, i + 2
        elif codigo >> 13 == 6:
            if i >= len(grpprl):
                return
            tamanho, i = grpprl[i], i + 1
            if codigo == 0xC615 and tamanho == 255:  # tabulações em excesso: o tamanho depende das duas listas
                apagadas = grpprl[i]
                tamanho = 2 + 4 * apagadas + 3 * grpprl[i + 1 + 4 * apagadas]
        else:
            tamanho = TAMANHO_DO_OPERANDO[codigo >> 13]
        yield codigo, grpprl[i : i + tamanho]
        i += tamanho


def ligado(operando):
    return bool(operando) and operando[0] in (1, 0x81)


class Doc:
    """Corpo de um DOC: caracteres com a posição no arquivo, e propriedades de parágrafo e de caractere por posição."""

    def __init__(self, bruto):
        fluxos = fluxos_ole(bruto)
        self.doc = fluxos.get("WordDocument", b"")
        self.dados = fluxos.get("Data", b"")
        if len(self.doc) < 0x1AA or u16(self.doc, 0) != 0xA5EC:
            raise NaoTranscrito("documento do Word em formato não reconhecido")
        if u16(self.doc, 2) < 0xC1:
            raise NaoTranscrito("documento anterior ao Word 97")
        marcas = u16(self.doc, 0x0A)
        if marcas & 0x0100:
            raise NaoTranscrito("documento cifrado")
        self.tabela = fluxos.get("1Table" if marcas & 0x0200 else "0Table", b"")
        corpo, notas, _, _, comentarios, finais, caixas = struct.unpack_from("<7I", self.doc, 0x4C)
        for tem, motivo in ((caixas, "caixa de texto"), (notas, "nota de rodapé"), (finais, "nota final"), (comentarios, "comentário")):
            if tem:
                raise NaoTranscrito("documento com " + motivo)
        self.letras = self._letras()[:corpo]
        if len(self.letras) < corpo:
            raise NaoTranscrito("documento truncado")
        self.paragrafos = self._corridas(0x102, 13, self._papx)
        self.caracteres = self._corridas(0xFA, 1, self._chpx)
        self.estilos = self._estilos()

    def _letras(self):
        """[(caractere, posição no arquivo)] pela tabela de trechos."""
        inicio, tamanho = struct.unpack_from("<II", self.doc, 0x1A2)
        clx, i = self.tabela[inicio : inicio + tamanho], 0
        while i < len(clx) and clx[i] == 1:
            i += 3 + u16(clx, i + 1)
        if i >= len(clx) or clx[i] != 2:
            raise NaoTranscrito("documento sem a tabela de trechos")
        tamanho = u32(clx, i + 1)
        plc, n = clx[i + 5 : i + 5 + tamanho], (tamanho - 4) // 12
        cps, saida = struct.unpack_from(f"<{n + 1}I", plc, 0), []
        for k in range(n):
            fc, quantos = u32(plc, 4 * (n + 1) + 8 * k + 2), cps[k + 1] - cps[k]
            if fc & 0x40000000:
                fc = (fc & 0x3FFFFFFF) // 2
                texto = self.doc[fc : fc + quantos].decode("cp1252", "replace")
                saida += [(c, fc + j) for j, c in enumerate(texto)]
            else:
                texto = self.doc[fc : fc + 2 * quantos].decode("utf-16-le", "replace")
                saida += [(c, fc + 2 * j) for j, c in enumerate(texto)]
        return saida

    def _corridas(self, fib, passo, ler):
        """([começo de cada corrida], [propriedades]) das páginas de 512 bytes que o índice em `fib` aponta."""
        inicio, tamanho = struct.unpack_from("<II", self.doc, fib)
        plc, n = self.tabela[inicio : inicio + tamanho], (tamanho - 4) // 8
        corridas = []
        for k in range(n):
            p = (u32(plc, 4 * (n + 1) + 4 * k) & 0x3FFFFF) * 512
            pagina = self.doc[p : p + 512]
            if len(pagina) < 512:
                raise NaoTranscrito("documento truncado")
            total = pagina[511]
            for j in range(total):
                de, ate = struct.unpack_from("<II", pagina, 4 * j)
                corridas.append((de, ate, ler(pagina, 4 * (total + 1) + passo * j)))
        corridas.sort(key=lambda c: c[0])
        return [c[0] for c in corridas], corridas

    @staticmethod
    def _papx(pagina, i):
        b = pagina[i] * 2
        if not b:
            return b""
        if pagina[b]:
            return pagina[b + 1 : b + 2 * pagina[b]]
        return pagina[b + 2 : b + 2 + 2 * pagina[b + 1]]

    @staticmethod
    def _chpx(pagina, i):
        b = pagina[i] * 2
        return pagina[b + 1 : b + 1 + pagina[b]] if b else b""

    def _estilos(self):
        """{estilo: modificadores de parágrafo e de caractere próprios dele, com os do estilo em que se baseia}."""
        inicio, tamanho = struct.unpack_from("<II", self.doc, 0xA2)
        dados = self.tabela[inicio : inicio + tamanho]
        if len(dados) < 6:
            return {}
        base_no_arquivo = u16(dados, 4)
        i, proprios, n = 2 + u16(dados, 0), {}, 0
        while i + 2 <= len(dados):
            cb = u16(dados, i)
            std = dados[i + 2 : i + 2 + cb]
            i += 2 + cb + (cb & 1)
            if cb > base_no_arquivo:
                tipo, baseado = u16(std, 2) & 0xF, u16(std, 2) >> 4
                quantos = u16(std, 4) & 0xF
                j = base_no_arquivo
                j += 2 + 2 * u16(std, j) + 2
                upx = []
                for _ in range(quantos):
                    j += j & 1
                    if j + 2 > len(std):
                        break
                    t = u16(std, j)
                    upx.append(std[j + 2 : j + 2 + t])
                    j += 2 + t
                par = upx[0][2:] if tipo == 1 and upx else b""
                car = (upx[1] if tipo == 1 and len(upx) > 1 else upx[0] if tipo == 2 and upx else b"")
                proprios[n] = (baseado, par, car)
            n += 1
        saida = {}
        for k in proprios:
            par, car, atual, vistos = {}, {}, k, set()
            while atual in proprios and atual not in vistos:
                vistos.add(atual)
                baseado, p, c = proprios[atual]
                for alvo, grp in ((par, p), (car, c)):
                    for codigo, operando in sprms(grp):
                        alvo.setdefault(codigo, operando)
                atual = baseado
            saida[k] = (par, car)
        return saida

    @staticmethod
    def _achar(corridas, fc):
        comecos, lista = corridas
        k = bisect.bisect_right(comecos, fc) - 1
        return lista[k][2] if k >= 0 and lista[k][0] <= fc < lista[k][1] else b""

    def do_paragrafo(self, fc):
        """(estilo, modificadores, junções verticais) do parágrafo que termina na posição."""
        papx = self._achar(self.paragrafos, fc)
        estilo = u16(papx, 0) if len(papx) >= 2 else 0
        proprios = list(sprms(papx[2:]))
        for codigo, operando in list(proprios):
            if codigo in (0x6646, 0x6645):  # propriedades longas, guardadas no fluxo de dados
                p = u32(operando, 0)
                proprios += sprms(self.dados[p + 2 : p + 2 + u16(self.dados, p)])
        verticais = {o[0]: o[1] for c, o in proprios if c == 0xD62B and len(o) >= 2}
        return estilo, dict(proprios), verticais

    def do_caractere(self, fc):
        return dict(sprms(self._achar(self.caracteres, fc)))


def marcas_do_caractere(doc, fc, estilo):
    """((negrito, itálico, tachado), por que o caractere não se transcreve ou "")."""
    proprias = doc.do_caractere(fc)
    do_estilo = doc.estilos.get(estilo, ({}, {}))[1]

    def vale(codigo):
        operando = proprias.get(codigo)
        herdado = ligado(do_estilo.get(codigo))
        if not operando or operando[0] == 0x80:
            return herdado
        return not herdado if operando[0] == 0x81 else bool(operando[0])

    impede = ("texto em revisão" if vale(0x0800) or vale(0x0801) else "texto oculto" if vale(0x083C)
              else "símbolo de fonte especial" if 0x6A09 in proprias else "")
    return (vale(0x0835), vale(0x0836), vale(0x0837) or vale(0x2A53)), impede


def html_das_letras(doc, letras, estilo):
    """HTML de um trecho, com as marcas de caractere."""
    saida, abertas = [], ()
    for c, fc in letras:
        marca, impede = marcas_do_caractere(doc, fc, estilo)
        if c in "\x01\x08":
            continue
        if impede and (c.strip() or impede == "símbolo de fonte especial"):
            raise NaoTranscrito("documento com " + impede)
        if impede or "\uf000" <= c <= "\uf0ff":
            if impede:
                continue
            raise NaoTranscrito("documento com símbolo de fonte especial")
        if c.isspace():
            marcas = abertas  # o espaço não abre nem fecha marca
        else:
            marcas = tuple(m for m, tem in zip("bis", marca) if tem)
        if marcas != abertas:
            saida += [f"</{m}>" for m in reversed(abertas)] + [f"<{m}>" for m in marcas]
            abertas = marcas
        if c in "\x0b\x0e":
            saida.append("<br>")
        elif c == "\x1e":
            saida.append("-")
        elif c in "\t\xa0":
            saida.append(" ")
        elif c >= " " and c != "\xad":
            saida.append(htmllib.escape(c, quote=False))
    return "".join(saida + [f"</{m}>" for m in reversed(abertas)])


def paragrafos_do_doc(doc):
    """[(letras sem o código dos campos, caractere que fecha, estilo, propriedades, junções verticais)]."""
    saida, campo, inicio = [], [], 0
    for k, (c, fc) in enumerate(doc.letras):
        if c not in "\r\x07\x0c":
            continue
        atual = []
        for letra, pos in doc.letras[inicio:k]:
            if letra == "\x13":
                campo.append(True)
            elif letra == "\x14" and campo:
                campo[-1] = False
            elif letra == "\x15" and campo:
                campo.pop()
            elif not any(campo):
                atual.append((letra, pos))
        saida.append((atual, c, *doc.do_paragrafo(fc)))
        inicio = k + 1
    return saida


def definicao_da_linha(prop, verticais):
    """([limites das células], [(juntada à anterior, continua a de cima)]) da definição da linha de tabela."""
    dados = prop.get(0xD608, b"")
    if not dados or any(c in prop for c in (0x5624, 0x7621, 0x5622)):  # linha redefinida depois: os limites não valem
        return [], []
    n = dados[0]
    if len(dados) < 1 + 2 * (n + 1):
        return [], []
    limites, celulas, i = list(struct.unpack_from(f"<{n + 1}h", dados, 1)), [], 1 + 2 * (n + 1)
    for k in range(n):
        marcas = u16(dados, i + 20 * k) if i + 20 * k + 2 <= len(dados) else 0
        celulas.append((bool(marcas & 0x2), verticais[k] == 1 if k in verticais else bool(marcas & 0x20) and not marcas & 0x40))
    return limites, celulas


def html_da_tabela(linhas):
    """[([html das células], [limites], [junções])] -> <table>, com colspan e rowspan quando a definição os dá."""
    marcos = []
    for x in sorted({x for _, limites, _ in linhas for x in limites}):
        if not marcos or x - marcos[-1][-1] > 57:  # limites a menos de 1 mm um do outro são o mesmo
            marcos.append([x])
        else:
            marcos[-1].append(x)
    coluna = {x: k for k, grupo in enumerate(marcos) for x in grupo}
    montadas = []
    for celulas, limites, juncoes in linhas:
        inteira = len(limites) == len(celulas) + 1
        linha = []
        for k, conteudo in enumerate(celulas):
            juntada, continua = juncoes[k] if inteira else (False, False)
            de, ate = (coluna[limites[k]], coluna[limites[k + 1]]) if inteira else (k, k + 1)
            if juntada and linha:
                linha[-1]["ate"] = ate
                linha[-1]["html"] += conteudo
            else:
                linha.append({"de": de, "ate": max(ate, de + 1), "html": conteudo, "continua": continua, "altura": 1})
        montadas.append(linha)
    return html_das_celulas(montadas)


def html_das_celulas(montadas):
    """Linhas de células já na grade ({de, ate, html, continua, altura}) -> <table>."""
    acima, saida = {}, []
    for linha in montadas:
        agora, html = {}, []
        for c in linha:
            dona = acima.get((c["de"], c["ate"])) if c["continua"] else None
            if dona and not re.sub(r"<[^>]+>", "", c["html"]).strip():
                dona["altura"] += 1
                agora[c["de"], c["ate"]] = dona
            else:
                agora[c["de"], c["ate"]] = c
                html.append(c)
        acima = agora
        saida.append(html)
    partes = ["<table>"]
    for linha in saida:
        partes.append("<tr>")
        for c in linha:
            largura = c["ate"] - c["de"]
            partes.append("<td" + (f' colspan="{largura}"' if largura > 1 else "") + (f' rowspan="{c["altura"]}"' if c["altura"] > 1 else "")
                          + f">{c['html']}</td>")
        partes.append("</tr>")
    return "".join(partes + ["</table>"])


def html_do_doc(bruto):
    """(HTML, texto do corpo, tem imagem ou objeto) de um DOC."""
    doc = Doc(bruto)
    saida, linhas, celulas, celula, texto, com_imagem = [], [], [], [], [], False

    def fechar_tabela():
        nonlocal linhas, celulas, celula
        if celula or celulas:
            raise NaoTranscrito("tabela sem fim de linha")
        if linhas:
            saida.append(html_da_tabela(linhas))
        linhas, celulas, celula = [], [], []

    for letras, fim, estilo, prop, verticais in paragrafos_do_doc(doc):
        do_estilo = doc.estilos.get(estilo, ({}, {}))[0]
        lista = prop.get(0x460B, do_estilo.get(0x460B, b"\0\0"))
        puro = "".join(c for c, _ in letras)
        com_imagem = com_imagem or bool(IMAGEM_NO_TEXTO.search(puro))
        texto.append(puro)
        if re.sub("[\x00-\x20]", "", puro) and (u16(lista, 0) not in (0, 0xF801) or any(prop.get(c, b"\0")[0] not in (0, 255) for c in (0xC63E,))):
            raise NaoTranscrito("documento com numeração automática")
        if ligado(prop.get(0x244B)) or len(prop.get(0x6649, b"")) >= 4 and u32(prop[0x6649], 0) > 1:
            raise NaoTranscrito("documento com tabela dentro de tabela")
        if not ligado(prop.get(0x2416)):
            fechar_tabela()
            trecho = html_das_letras(doc, letras, estilo)
            if trecho.strip():
                saida.append(f"<p>{trecho}</p>")
            continue
        if ligado(prop.get(0x2417)):
            if celula or puro.strip():
                raise NaoTranscrito("fim de linha de tabela com texto")
            linhas.append((celulas, *definicao_da_linha(prop, verticais)))
            celulas = []
            continue
        trecho = html_das_letras(doc, letras, estilo)
        celula.append(trecho)
        if fim == "\x07":
            while celula and not celula[-1].strip():
                celula.pop()
            celulas.append("<br>".join(celula))
            celula = []
    fechar_tabela()
    return "".join(saida), "\n".join(texto), com_imagem


# --------------------------------------------------------------------------------------------------------------- DOCX
ESPACO_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
IMPEDE_NO_DOCX = {"txbxContent": "caixa de texto", "footnoteReference": "nota de rodapé", "endnoteReference": "nota final",
                  "commentReference": "comentário", "oMath": "fórmula", "ins": "texto em revisão", "del": "texto em revisão",
                  "AlternateContent": "desenho", "sym": "símbolo de fonte especial", "altChunk": "trecho externo"}


def html_do_docx(bruto):
    """(HTML, texto do corpo, tem imagem ou objeto) de um DOCX."""
    try:
        with zipfile.ZipFile(io.BytesIO(bruto)) as z:
            raiz = ET.fromstring(z.read("word/document.xml"))
            estilos = ET.fromstring(z.read("word/styles.xml")) if "word/styles.xml" in z.namelist() else None
    except (KeyError, zipfile.BadZipFile, ET.ParseError) as e:
        raise NaoTranscrito("arquivo ZIP que não é documento do Word") from e
    nome = lambda e: e.tag.rsplit("}", 1)[-1]  # noqa: E731
    etiquetas = collections.Counter(nome(e) for e in raiz.iter())
    for etiqueta, motivo in IMPEDE_NO_DOCX.items():
        if etiquetas[etiqueta]:
            raise NaoTranscrito("documento com " + motivo)
    atributo = lambda e, n: e.get(ESPACO_W + n) if e is not None else None  # noqa: E731
    com_lista = {}
    for e in estilos.iter(ESPACO_W + "style") if estilos is not None else ():
        num = e.find(f"{ESPACO_W}pPr/{ESPACO_W}numPr/{ESPACO_W}numId")
        com_lista[atributo(e, "styleId")] = atributo(num, "val") not in (None, "0"), atributo(e.find(ESPACO_W + "basedOn"), "val")

    def numerado(p):
        num = p.find(f"{ESPACO_W}pPr/{ESPACO_W}numPr/{ESPACO_W}numId")
        if num is not None:
            return atributo(num, "val") != "0"
        estilo, vistos = atributo(p.find(f"{ESPACO_W}pPr/{ESPACO_W}pStyle"), "val"), set()
        while estilo in com_lista and estilo not in vistos:
            vistos.add(estilo)
            if com_lista[estilo][0]:
                return True
            estilo = com_lista[estilo][1]
        return False

    def ativo(rpr, campo):
        e = rpr.find(ESPACO_W + campo) if rpr is not None else None
        return e is not None and atributo(e, "val") not in ("0", "false", "off")

    texto = []

    def do_paragrafo(p):
        saida, abertas, campo = [], (), []
        for r in p.iter(ESPACO_W + "r"):
            rpr = r.find(ESPACO_W + "rPr")
            for e in r:
                etiqueta = nome(e)
                if etiqueta == "fldChar":
                    tipo = atributo(e, "fldCharType")
                    if tipo == "begin":
                        campo.append(True)
                    elif tipo == "separate" and campo:
                        campo[-1] = False
                    elif tipo == "end" and campo:
                        campo.pop()
                    continue
                trecho = {"t": e.text or "", "tab": " ", "br": "\n", "cr": "\n", "noBreakHyphen": "-"}.get(etiqueta)
                if trecho is None or any(campo):
                    continue
                if ativo(rpr, "vanish") and trecho.strip():
                    raise NaoTranscrito("documento com texto oculto")
                texto.append(trecho)
                marcas = abertas if not trecho.strip() else tuple(
                    m for m, tem in (("b", ativo(rpr, "b")), ("i", ativo(rpr, "i")), ("s", ativo(rpr, "strike") or ativo(rpr, "dstrike"))) if tem)
                if marcas != abertas:
                    saida.extend([f"</{m}>" for m in reversed(abertas)] + [f"<{m}>" for m in marcas])
                    abertas = marcas
                saida.append(htmllib.escape(trecho, quote=False).replace("\n", "<br>"))
        texto.append("\n")
        html = "".join(saida + [f"</{m}>" for m in reversed(abertas)])
        if re.sub(r"<[^>]+>", "", html).strip() and numerado(p):
            raise NaoTranscrito("documento com numeração automática")
        return html

    def da_tabela(t):
        linhas = []
        for tr in t.findall(ESPACO_W + "tr"):
            linha, de = [], 0
            antes = atributo(tr.find(f"{ESPACO_W}trPr/{ESPACO_W}gridBefore"), "val")
            if antes:
                linha.append({"de": 0, "ate": int(antes), "html": "", "continua": False, "altura": 1})
                de = int(antes)
            for tc in tr.findall(ESPACO_W + "tc"):
                if tc.find(ESPACO_W + "tbl") is not None:
                    raise NaoTranscrito("documento com tabela dentro de tabela")
                pr = tc.find(ESPACO_W + "tcPr")
                span = atributo(pr.find(ESPACO_W + "gridSpan"), "val") if pr is not None else None
                junta = pr.find(ESPACO_W + "vMerge") if pr is not None else None
                partes = [do_paragrafo(p) for p in tc.findall(ESPACO_W + "p")]
                while partes and not partes[-1].strip():
                    partes.pop()
                ate = de + int(span or 1)
                linha.append({"de": de, "ate": ate, "html": "<br>".join(partes), "altura": 1,
                              "continua": junta is not None and atributo(junta, "val") in (None, "continue")})
                de = ate
            linhas.append(linha)
        return html_das_celulas(linhas)

    saida = []
    corpo = raiz.find(ESPACO_W + "body")
    for e in corpo if corpo is not None else ():
        if nome(e) == "p":
            trecho = do_paragrafo(e)
            if trecho.strip():
                saida.append(f"<p>{trecho}</p>")
        elif nome(e) == "tbl":
            saida.append(da_tabela(e))
        elif nome(e) == "sdt":
            raise NaoTranscrito("documento com controle de conteúdo")
    return "".join(saida), "".join(texto), bool(etiquetas["drawing"] or etiquetas["pict"] or etiquetas["object"])


# ------------------------------------------------------------------------------------------------------------------ ODT
IMPEDE_NO_ODT = {"text:tracked-changes": "texto em revisão", "text:note": "nota de rodapé", "office:annotation": "comentário",
                 "drawing:text-box": "caixa de texto", "text:list": "numeração automática", "drawing:control": "controle de formulário",
                 "text:table-of-content": "índice automático", "text:ruby": "texto anotado"}
SEM_TEXTO_NO_ODT = {"text:soft-page-break", "text:bookmark", "text:bookmark-start", "text:bookmark-end", "text:reference-mark",
                    "text:reference-mark-start", "text:reference-mark-end", "text:sequence-decls", "text:variable-decls",
                    "text:user-field-decls", "office:forms", "table:table-column", "table:table-columns", "table:covered-table-cell"}
PARTES_DO_ODT = {"text:span", "text:a", "text:sequence", "text:page-number", "text:page-count", "text:date", "text:time", "text:title",
                 "text:bookmark-ref", "text:reference-ref", "text:text-input", "text:author-name", "text:file-name"}


def nome_odf(etiqueta):
    """ "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}p" -> "text:p"."""
    espaco, _, local = etiqueta[1:].rpartition("}")
    partes = espaco.split(":")
    return f"{partes[-2]}:{local}" if len(partes) > 3 else local


def atributos_odf(e):
    return {nome_odf(k) if k.startswith("{") else k: v for k, v in e.attrib.items()}


def estilos_do_odt(*raizes):
    """{(família, nome): ({marca: ligada}, estilo de que vem)}."""
    estilos = {}
    for raiz in raizes:
        for e in raiz.iter():
            if nome_odf(e.tag) != "style:style":
                continue
            a, marcas = atributos_odf(e), {}
            for filho in e:
                if nome_odf(filho.tag) != "style:text-properties":
                    continue
                p = atributos_odf(filho)
                if peso := p.get("xsl-fo-compatible:font-weight"):
                    marcas["b"] = peso == "bold" or (peso.isdigit() and int(peso) >= 600)
                if italico := p.get("xsl-fo-compatible:font-style"):
                    marcas["i"] = italico != "normal"
                for campo in ("style:text-line-through-style", "style:text-line-through-type"):
                    if campo in p:
                        marcas["s"] = p[campo] != "none"
                if "text:display" in p:
                    marcas["oculto"] = p["text:display"] == "none"
            estilos[(a.get("style:family"), a.get("style:name"))] = marcas, a.get("style:parent-style-name")
    return estilos


def html_do_odt(bruto):
    """(HTML, texto do corpo, tem imagem ou objeto) de um ODT."""
    try:
        with zipfile.ZipFile(io.BytesIO(bruto)) as z:
            xml = z.read("content.xml")
            raiz, estilos = ET.fromstring(xml), ET.fromstring(z.read("styles.xml"))
    except (KeyError, zipfile.BadZipFile, ET.ParseError) as e:
        raise NaoTranscrito("arquivo ZIP que não é documento do LibreOffice") from e
    corpo = next((e for e in raiz.iter() if nome_odf(e.tag) == "office:text"), None)
    if corpo is None:
        raise NaoTranscrito("arquivo ZIP que não é documento do LibreOffice")
    etiquetas = collections.Counter(nome_odf(e.tag) for e in corpo.iter())
    for etiqueta, motivo in IMPEDE_NO_ODT.items():
        if etiquetas[etiqueta]:
            raise NaoTranscrito("documento com " + motivo)
    niveis = [atributos_odf(e) for e in estilos.iter() if nome_odf(e.tag) == "text:outline-level-style"]
    if etiquetas["text:h"] and any(n.get("style:num-format") for n in niveis):
        raise NaoTranscrito("documento com numeração automática")
    estilos = estilos_do_odt(estilos, raiz)

    def marcas_de(familia, nome, herdadas):
        marcas, vistos = dict(herdadas), []
        while (familia, nome) in estilos and nome not in vistos:
            vistos.append(nome)
            nome = estilos[(familia, nome)][1]
        for nome in reversed(vistos):
            marcas.update(estilos[(familia, nome)][0])
        return marcas

    def trechos(e, marcas):
        yield e.text or "", marcas
        for filho in e:
            etiqueta, a = nome_odf(filho.tag), atributos_odf(filho)
            if etiqueta in PARTES_DO_ODT:
                yield from trechos(filho, marcas_de("text", a.get("text:style-name"), marcas))
            elif etiqueta == "text:s":
                yield " " * int(a.get("text:c", 1)), marcas
            elif etiqueta in ("text:tab", "text:line-break"):
                yield " " if etiqueta == "text:tab" else "\n", marcas
            elif etiqueta not in SEM_TEXTO_NO_ODT and not etiqueta.startswith(("drawing:", "text:change")):
                raise NaoTranscrito(f"documento com {etiqueta}")
            yield filho.tail or "", marcas

    def do_paragrafo(e):
        saida, abertas = [], ()
        for trecho, marcas in trechos(e, marcas_de("paragraph", atributos_odf(e).get("text:style-name"), {})):
            if marcas.get("oculto") and trecho.strip():
                raise NaoTranscrito("documento com texto oculto")
            vale = abertas if not trecho.strip() else tuple(m for m in "bis" if marcas.get(m))
            if vale != abertas:
                saida += [f"</{m}>" for m in reversed(abertas)] + [f"<{m}>" for m in vale]
                abertas = vale
            saida.append(htmllib.escape(trecho, quote=False).replace("\n", "<br>"))
        return "".join(saida + [f"</{m}>" for m in reversed(abertas)])

    def linhas_de(tabela):
        for e in tabela:
            if nome_odf(e.tag) == "table:table-row":
                yield e
            elif nome_odf(e.tag) in ("table:table-header-rows", "table:table-rows", "table:table-row-group"):
                yield from linhas_de(e)

    def da_tabela(tabela):
        saida = []
        for tr in linhas_de(tabela):
            celulas = []
            for tc in tr:
                if nome_odf(tc.tag) != "table:table-cell":
                    continue
                a, partes = atributos_odf(tc), []
                for e in tc:
                    if nome_odf(e.tag) not in ("text:p", "text:h"):
                        raise NaoTranscrito("documento com tabela dentro de tabela" if "table" in e.tag else f"documento com {nome_odf(e.tag)}")
                    partes.append(do_paragrafo(e))
                while partes and not partes[-1].strip():
                    partes.pop()
                junta = "".join(f' {n}="{a[k]}"' for k, n in (("table:number-columns-spanned", "colspan"), ("table:number-rows-spanned", "rowspan"))
                                if a.get(k, "1") != "1")
                celulas += [f"<td{junta}>{'<br>'.join(partes)}</td>"] * int(a.get("table:number-columns-repeated", 1))
            saida += [f"<tr>{''.join(celulas)}</tr>"] * int(atributos_odf(tr).get("table:number-rows-repeated", 1))
        return f"<table>{''.join(saida)}</table>"

    def blocos(e):
        for filho in e:
            etiqueta = nome_odf(filho.tag)
            if etiqueta in ("text:p", "text:h"):
                trecho = do_paragrafo(filho)
                if re.sub(r"<[^>]+>", "", trecho).strip():
                    yield f"<p>{trecho}</p>"
            elif etiqueta == "table:table":
                yield da_tabela(filho)
            elif etiqueta == "text:section" and atributos_odf(filho).get("text:display", "true") == "true":
                yield from blocos(filho)
            elif etiqueta not in SEM_TEXTO_NO_ODT and not etiqueta.startswith("drawing:"):
                raise NaoTranscrito(f"documento com {etiqueta}")

    cru = xml.decode("utf-8")
    cru = re.sub(r"<text:(?:s|tab|line-break|p|h)\b[^>]*>", " ", cru[max(0, cru.find("<office:text")) :])
    texto = htmllib.unescape(re.sub(r"<[^>]+>", "", cru))
    return "".join(blocos(corpo)), texto, bool(etiquetas["drawing:image"] or etiquetas["drawing:object"] or etiquetas["drawing:object-ole"])


# --------------------------------------------------------------------------------------------------------- transcrição
def palavras(texto):
    return collections.Counter(re.findall(r"[^\W_]+", texto))


def texto_do_html(html):
    return htmllib.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(?:p|td|tr|table)>|<br>", "\n", html)))


def html_fiel(bruto):
    """(HTML, tem imagem ou objeto que ele não traz); NaoTranscrito se as palavras não são as do arquivo."""
    leitor = {"doc": html_do_doc, "docx": html_do_docx, "odt": html_do_odt}.get(formato(bruto))
    if not leitor:
        raise NaoTranscrito("o arquivo não é DOC, DOCX nem ODT")
    try:
        html, texto, com_imagem = leitor(bruto)
    except (struct.error, IndexError) as e:
        raise NaoTranscrito("arquivo danificado") from e
    a, b = palavras(texto), palavras(texto_do_html(html))
    if not a:
        raise NaoTranscrito("documento sem texto")
    if a != b:
        raise NaoTranscrito(f"o texto montado difere do arquivo (faltam {sum((a - b).values())} palavras, sobram {sum((b - a).values())})")
    return html, com_imagem


def quadro_desenhado(html):
    """O anexo que desenha o quadro com sinais ("+----+", "*----*", "|") vai em bloco de texto, linha por linha e com os
    espaços do arquivo, que são o que alinha as colunas; "" nos demais anexos."""
    if re.search(r"<(?:table|s|i)\b", html):
        return ""
    linhas = [htmllib.unescape(re.sub(r"<[^>]+>", "", p)).rstrip()
              for p in re.findall(r"<p>(.*?)</p>", html.replace("<br>", "</p><p>"), re.S)]
    riscos = sum(bool(RISCO.fullmatch(linha)) for linha in linhas)
    return "```text\n" + "\n".join(linhas) + "\n```" if riscos > 2 and "```" not in html else ""


def markdown_fiel(bruto):
    """(Markdown, tem imagem ou objeto que ele não traz); NaoTranscrito se as letras ou o tachado não são os do arquivo."""
    html, com_imagem = html_fiel(bruto)
    quadro = quadro_desenhado(html)
    if quadro:
        return quadro, com_imagem
    html = sem_ordinal_tachado(html)
    tachado, _ = marcado_na_fonte(html)
    for fragmento in (html, ITALICO.sub("", html)):
        try:
            md = html_para_md(fragmento)
        except ValueError as e:
            raise NaoTranscrito(f"conversão: {str(e)[:80]}") from e
        if mesmo_texto(html, md) and tachado_do_markdown(md) == tachado:
            return md.strip(), com_imagem
    raise NaoTranscrito("o texto do Markdown difere do do arquivo")
