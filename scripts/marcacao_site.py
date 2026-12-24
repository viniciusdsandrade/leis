"""O texto de uma norma, do Markdown do acervo ao HTML das páginas estáticas do site (paginas_site.py).

Faz o caminho do leitor do site (site/app.js): Markdown, árvore limpa, estrutura da norma. Daí saem as âncoras de artigo
(`art-49`, `art-adct-97`) e de seção (`sec-titulo-ii`), que têm de ser as mesmas nos dois, o recuo de incisos e alíneas, as notas
de alteração discretas e os títulos do sumário.

Segurança: a árvore só aceita as etiquetas de PERMITIDAS, com atributos escritos aqui, e todo texto é escapado na saída. Nada do
acervo chega à página como código, e não há um passo de limpeza depois que possa ser esquecido.

O Markdown é o que o acervo usa (medido em 25 mil normas): títulos, negrito, itálico, riscado, tabelas de barra e em HTML, listas,
citações, blocos de código, entidades e escapes, com as regras do CommonMark. Imagem vira o texto alternativo.
"""
import collections
import html
import re
import unicodedata
from html.parser import HTMLParser

PERMITIDAS = frozenset("""a abbr b blockquote br caption cite code col colgroup dd del div dl dt em h1 h2 h3 h4 h5 h6 hr i ins kbd li mark ol p
pre q s small span strike strong sub sup table tbody td tfoot th thead tr u ul""".split())
DESCARTAR = frozenset("""applet audio button canvas form frameset head iframe math noscript object option portal script select style svg
template textarea title video""".split())  # saem com tudo o que têm dentro
VAZIAS = frozenset("area base br col embed frame hr img input link meta param source track wbr".split())
TITULOS = frozenset(("h1", "h2", "h3", "h4", "h5", "h6"))
DE_TABELA = frozenset("table thead tbody tfoot tr colgroup".split())  # não têm texto direto, só células
FECHAM_PARAGRAFO = frozenset("blockquote div dl h1 h2 h3 h4 h5 h6 hr ol p pre table ul".split())
RISCO = frozenset(("s", "del", "strike"))


CPF = re.compile(r"(?<![\d.])(\d{3})\.(\d{3})\.(\d{3})(\s?[-–/]\s?)(\d{2})(?!\d)")
CPF_DE_OUTRO_JEITO = re.compile(r"(\bC\.?P\.?F\b\D{0,20})(\d{3})([. ]?\d{3}[. ]?\d{3}\s?[-–/.]?\s?)(\d{2})(?!\d)", re.I)  # sem ponto ou sem traço: só com a sigla antes


def cpf_valido(numero):
    """Os dois últimos algarismos conferem com os outros nove?"""
    d = [int(x) for x in numero]
    return all(sum(n * peso for n, peso in zip(d, range(k + 1, 1, -1))) * 10 % 11 % 10 == d[k] for k in (9, 10))


# letras que não aparecem na tela, mas que um agente lê: espaço de largura zero, inversão da direção do texto e as "tags" do Unicode, com as quais dá para
# escrever uma frase inteira sem ninguém ver. O hífen opcional (U+00AD) fica: só marca onde a palavra pode quebrar
INVISIVEIS = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\U000e0000-\U000e007f]")


def ocultar_cpf(s):
    """"•••.456.789-••": a lei de homenagem ou de pensão traz às vezes o CPF de alguém, que o site não precisa espalhar.

    Vale para as páginas e para as listas; o leitor faz o mesmo com o texto que busca no GitHub (app.js, ocultarCpf()).
    """
    def trocar(m):
        perto = m.string[max(0, m.start() - 40):m.start()]
        return f"•••.{m[2]}.{m[3]}{m[4]}••" if cpf_valido(m[1] + m[2] + m[3] + m[5]) or re.search(r"\bc\.?p\.?f\b", perto, re.I) else m[0]
    return CPF_DE_OUTRO_JEITO.sub(r"\1•••\3••", CPF.sub(trocar, s))


class No:
    __slots__ = ("tag", "attrs", "filhos")

    def __init__(self, tag, filhos=None, attrs=None):
        self.tag, self.attrs, self.filhos = tag, attrs or {}, filhos if filhos is not None else []


def texto_de(no):
    if type(no) is str:
        return no
    filhos = no.filhos
    if len(filhos) == 1 and type(filhos[0]) is str:
        return filhos[0]
    return "".join(map(texto_de, filhos))


def percorrer(no, tags):
    """Os elementos com uma das `tags` dentro de `no`, na ordem do documento."""
    for f in no.filhos:
        if type(f) is not str:
            if f.tag in tags:
                yield f
            yield from percorrer(f, tags)


# --- saída ---------------------------------------------------------------------------------------------

def escapar(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def atributo(s):
    return escapar(str(s)).replace('"', "&quot;")


def _escrever(no, partes):
    if type(no) is str:
        partes.append(escapar(no))
        return
    partes.append("<" + no.tag)
    for nome, valor in no.attrs.items():
        partes.append(f' {nome}="{atributo(valor)}"')
    partes.append(">")
    if no.tag in VAZIAS:
        return
    for f in no.filhos:
        _escrever(f, partes)
    partes.append(f"</{no.tag}>")


def html_de(nos):
    partes = []
    for no in nos:
        _escrever(no, partes)
        if type(no) is not str:
            partes.append("\n")
    return "".join(partes)


# --- Markdown: o que vai dentro de um parágrafo ----------------------------------------------------------

ESPECIAL = re.compile(r"[\\`*_~<&\[!\n]")
PONTUACAO = frozenset("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")
ENTIDADE = re.compile(r"&(?:#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});")
_ATRIBUTO = r"""\s+[A-Za-z_:][A-Za-z0-9:._-]*(?:\s*=\s*(?:[^"'=<>`\x00-\x20]+|'[^']*'|"[^"]*"))?"""
ABERTURA = rf"<[A-Za-z][A-Za-z0-9\-]*(?:{_ATRIBUTO})*\s*/?>"
FECHAMENTO = r"</[A-Za-z][A-Za-z0-9\-]*\s*>"
ETIQUETA = re.compile(rf"(?:{ABERTURA}|{FECHAMENTO}|<!---?>|<!--(?:[^-]|-[^-]|--[^>])*-->|<\?.*?\?>|<![A-Za-z][^>]*>|<!\[CDATA\[.*?\]\]>)", re.S)
AUTOLINK = re.compile(r"<([A-Za-z][A-Za-z0-9+.\-]{1,31}:[^<>\x00-\x20]*|[A-Za-z0-9.!#$%&'*+/=?^_`{|}~\-]+@[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?)>")
LINK = re.compile(r"""\[((?:[^\[\]\\]|\\.)*)\]\(\s*(?:<([^<>\n]*)>|((?:[^\s()\\]|\\.|\([^\s()]*\))*))(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)""")


class _Marca:
    """Uma sequência de *, _ ou ~~ que pode abrir ou fechar destaque."""
    __slots__ = ("c", "n", "total", "abre", "fecha")

    def __init__(self, c, n, abre, fecha):
        self.c, self.n, self.total, self.abre, self.fecha = c, n, n, abre, fecha


def _pontuacao(c):
    return c in PONTUACAO or (c > "\x7f" and unicodedata.category(c)[0] in "PS")


def _lados(s, i, j):
    """(abre, fecha) da sequência s[i:j], pelas regras de flanco do CommonMark."""
    antes, depois = s[i - 1] if i else " ", s[j] if j < len(s) else " "
    branco_antes, branco_depois = antes.isspace(), depois.isspace()
    ponto_antes, ponto_depois = _pontuacao(antes), _pontuacao(depois)
    esquerda = not branco_depois and (not ponto_depois or branco_antes or ponto_antes)
    direita = not branco_antes and (not ponto_antes or branco_depois or ponto_depois)
    if s[i] == "_":
        return esquerda and (not direita or ponto_antes), direita and (not esquerda or ponto_depois)
    return esquerda, direita


def _montar_destaques(itens):
    """Casa as marcas de abrir e fechar: ** vira strong, * vira em, ~~ vira s. A marca sem par é texto."""
    saida, abertas = [], []  # abertas: posições, em `saida`, das marcas que ainda podem ser fechadas
    for item in itens:
        if type(item) is not _Marca:
            saida.append(item)
            continue
        while item.n and item.fecha:
            k = len(abertas) - 1
            while k >= 0:
                a = saida[abertas[k]]
                if a.c == item.c and not (a.c == "~" and abertas[k] == len(saida) - 1) and not (a.c != "~" and (a.fecha or item.abre) and (a.total + item.total) % 3 == 0 and (a.total % 3 or item.total % 3)):
                    break
                k -= 1
            if k < 0:
                break
            pos, a = abertas[k], saida[abertas[k]]
            for p in abertas[k + 1:]:
                saida[p] = saida[p].c * saida[p].n
            del abertas[k + 1:]
            usa = 2 if a.n >= 2 and item.n >= 2 else 1
            no = No("s" if a.c == "~" else "strong" if usa == 2 else "em", saida[pos + 1:])
            del saida[pos + 1:]
            a.n -= usa
            item.n -= usa
            if a.n:
                saida.append(no)
            else:
                saida[pos] = no
                abertas.pop()
        if item.n and item.abre:
            abertas.append(len(saida))
            saida.append(item)
        elif item.n:
            saida.append(item.c * item.n)
    for p in abertas:
        saida[p] = saida[p].c * saida[p].n
    return saida


def _casar_etiquetas(itens):
    """Põe dentro de cada etiqueta HTML aberta no meio do texto o que vem até a que a fecha."""
    if not any(type(x) is tuple for x in itens):
        return itens
    raiz = No("div")
    pilha = [raiz]
    for x in itens:
        if type(x) is not tuple:
            pilha[-1].filhos.append(x)
            continue
        fecha, tag, attrs = x
        if fecha:
            for k in range(len(pilha) - 1, 0, -1):
                if pilha[k].tag == tag:
                    del pilha[k:]
                    break
            continue
        no = No(tag, None, attrs)
        pilha[-1].filhos.append(no)
        if tag not in VAZIAS:
            pilha.append(no)
    return raiz.filhos


def _etiqueta(bruta):
    """(fecha?, etiqueta, atributos) de uma etiqueta HTML solta no texto, ou None se ela não entra na página."""
    m = re.match(r"<(/?)([A-Za-z][A-Za-z0-9\-]*)", bruta)
    if not m or m[2].lower() not in PERMITIDAS:
        return None
    tag = m[2].lower()
    if m[1]:
        return True, tag, {}
    attrs = {}
    if tag in ATRIBUTOS and len(bruta) > len(tag) + 2:
        leitor = _SoAtributos()
        leitor.feed(bruta)
        attrs = atributos_limpos(tag, leitor.attrs)
    return False, tag, attrs


def linha(s):
    """Os nós do texto de um parágrafo, título, item ou célula."""
    if not ESPECIAL.search(s):
        return [s] if s else []
    itens, i, n = [], 0, len(s)
    destaque = False
    while i < n:
        m = ESPECIAL.search(s, i)
        if not m:
            itens.append(s[i:])
            break
        j = m.start()
        c = s[j]
        if c == "\n":
            antes = s[i:j]
            sem_espaco = antes.rstrip(" ")
            if sem_espaco:
                itens.append(sem_espaco)
            if len(antes) - len(sem_espaco) >= 2:
                itens.append(No("br"))
            itens.append("\n")
            i = j + 1
            while i < n and s[i] == " ":
                i += 1
            continue
        if j > i:
            itens.append(s[i:j])
        i = j + 1
        if c in "*_~":
            while i < n and s[i] == c:
                i += 1
            quantas = i - j
            if c == "~":
                if quantas % 2:
                    itens.append("~")
                    quantas -= 1
                if not quantas:
                    continue
            abre, fecha = _lados(s, j, i)
            if c == "~":
                itens.extend(_Marca("~", 2, abre, fecha) for _ in range(quantas // 2))
            else:
                itens.append(_Marca(c, quantas, abre, fecha))
            destaque = True
        elif c == "\\":
            if i < n and s[i] == "\n":
                itens.append(No("br"))
            elif i < n and s[i] in PONTUACAO:
                itens.append(s[i])
                i += 1
            else:
                itens.append("\\")
        elif c == "&":
            m = ENTIDADE.match(s, j)
            solto = html.unescape(m[0]) if m else "&"
            itens.append(solto)
            i = m.end() if m else i
        elif c == "`":
            while i < n and s[i] == "`":
                i += 1
            cerca = s[j:i]
            fim = re.compile(r"(?<!`)" + cerca + r"(?!`)").search(s, i)
            if fim:
                codigo = s[i:fim.start()].replace("\n", " ")
                if codigo.strip() and codigo[0] == codigo[-1] == " ":
                    codigo = codigo[1:-1]
                itens.append(No("code", [codigo]))
                i = fim.end()
            else:
                itens.append(cerca)
        elif c == "<":
            m = AUTOLINK.match(s, j)
            if m:
                href = url_segura(m[1] if ":" in m[1] else "mailto:" + m[1])
                itens.append(No("a", [m[1]], _link(href)) if href else m[1])
                i = m.end()
                continue
            m = ETIQUETA.match(s, j)
            if m:
                etiqueta = _etiqueta(m[0])
                if etiqueta:
                    itens.append(etiqueta)
                i = m.end()
            else:
                itens.append("<")
        else:  # [ ou !
            imagem = c == "!"
            if imagem and s[i:i + 1] != "[":
                itens.append("!")
                continue
            m = LINK.match(s, i if imagem else j)
            if not m:
                itens.append(c)
                continue
            dentro = linha(re.sub(r"\\([\[\]])", r"\1", m[1]))
            if imagem:
                itens.append("".join(map(texto_de, dentro)))
            else:
                href = url_segura(html.unescape(m[2] if m[2] is not None else m[3] or ""))
                itens.append(No("a", dentro, _link(href)) if href else No("span", dentro))
            i = m.end()
    if destaque:
        itens = _montar_destaques(itens)
    return _juntar_textos(_casar_etiquetas(itens))


def _juntar_textos(nos):
    saida = []
    for x in nos:
        if type(x) is str:
            if saida and type(saida[-1]) is str:
                saida[-1] += x
            elif x:
                saida.append(x)
        else:
            if any(type(f) is not str for f in x.filhos) or len(x.filhos) > 1:
                x.filhos = _juntar_textos(_casar_etiquetas(x.filhos))
            saida.append(x)
    return saida


# --- HTML do acervo --------------------------------------------------------------------------------------

ATRIBUTOS = {"a": ("href",), "td": ("colspan", "rowspan"), "th": ("colspan", "rowspan"), "ol": ("start",), "li": ("value",)}


def url_segura(valor):
    """O endereço, se for http(s) ou mailto absoluto; None para o resto. O caminho relativo ao acervo não tem página garantida."""
    v = re.sub(r"[\x00-\x20\x7f]", "", valor or "")
    return v if re.match(r"(?i)(?:https?://[^/]|mailto:[^@]+@)", v) else None


def _link(href):
    return {"href": href, "rel": "noopener noreferrer", "target": "_blank"} if href.lower().startswith("http") else {"href": href}


def atributos_limpos(tag, brutos):
    saida = {}
    for nome, valor in brutos:
        if nome not in ATRIBUTOS.get(tag, ()) or not valor:
            continue
        if nome == "href":
            href = url_segura(valor)
            if href:
                saida.update(_link(href))
        elif re.fullmatch(r"\s*[0-9]{1,4}\s*", valor):
            saida[nome] = valor.strip()
    return saida


class _SoAtributos(HTMLParser):
    attrs = ()

    def handle_starttag(self, tag, attrs):
        self.attrs = attrs


class Montagem(HTMLParser):
    """A árvore do documento. Os blocos do Markdown entram prontos (bloco()); os de HTML são lidos aqui, e uma etiqueta aberta num
    bloco continua aberta no seguinte: há tabelas do acervo com linha em branco no meio."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.raiz = No("div")
        self.pilha = [self.raiz]
        self.fora = 0  # quantas etiquetas de DESCARTAR estão abertas

    def bloco(self, no):
        while self.pilha[-1].tag in DE_TABELA:
            self.pilha.pop()
        self.pilha[-1].filhos.append(no)

    def html(self, texto):
        self.feed(texto)

    def fechar(self, tags, ate=()):
        """Fecha o elemento aberto mais interno que esteja em `tags`, sem passar de um de `ate`."""
        for k in range(len(self.pilha) - 1, 0, -1):
            if self.pilha[k].tag in tags:
                del self.pilha[k:]
                return
            if self.pilha[k].tag in ate:
                return

    def handle_starttag(self, tag, attrs):
        if tag in DESCARTAR:
            self.fora += 1
            return
        if self.fora or tag not in PERMITIDAS:
            return
        if tag in FECHAM_PARAGRAFO:
            self.fechar(("p",), ("td", "th", "table"))
        if tag in ("td", "th"):
            self.fechar(("td", "th"), ("table",))
        elif tag == "tr":
            self.fechar(("tr",), ("table",))
        elif tag in ("tbody", "thead", "tfoot"):
            self.fechar(("tbody", "thead", "tfoot"), ("table",))
        elif tag == "li":
            self.fechar(("li",), ("ul", "ol"))
        if tag in ("td", "th") and self.pilha[-1].tag in ("table", "tbody", "thead", "tfoot"):
            self._abrir(No("tr"))
        elif self.pilha[-1].tag in DE_TABELA and tag not in DE_TABELA and tag not in ("td", "th", "col", "caption"):
            while self.pilha[-1].tag in DE_TABELA:  # conteúdo solto na tabela: sai dela, como no navegador
                self.pilha.pop()
        no = No(tag, None, atributos_limpos(tag, attrs))
        if tag in VAZIAS:
            self.pilha[-1].filhos.append(no)
        else:
            self._abrir(no)

    def _abrir(self, no):
        self.pilha[-1].filhos.append(no)
        self.pilha.append(no)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in DESCARTAR:
            self.fora = max(0, self.fora - 1)
        elif not self.fora and tag in PERMITIDAS and tag not in VAZIAS:
            self.fechar((tag,), () if tag == "table" else ("table",))

    def handle_data(self, dados):
        if self.fora:
            return
        if self.pilha[-1].tag in DE_TABELA:
            if not dados.strip():
                return
            while self.pilha[-1].tag in DE_TABELA:
                self.pilha.pop()
        self.pilha[-1].filhos.append(dados)


# --- Markdown: blocos --------------------------------------------------------------------------------------

TITULO = re.compile(r" {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
SUBLINHADO = re.compile(r" {0,3}(=+|-+)[ \t]*$")
REGUA = re.compile(r" {0,3}(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})$")
CERCA = re.compile(r" {0,3}(`{3,}|~{3,})([^`]*)$")
CITACAO = re.compile(r" {0,3}> ?")
ITEM = re.compile(r"( {0,3})(?:([-*+])|([0-9]{1,9})([.)]))(?:( +)(.*)|)$")
SEPARADOR = re.compile(r" {0,3}\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
HTML_CRU = re.compile(r" {0,3}<(script|pre|style|textarea)(?=[\s>]|$)", re.I)
HTML_BLOCO = re.compile(r"""[ ]{0,3}(?:</?(?:address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|dialog|dir|
div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|h1|h2|h3|h4|h5|h6|head|header|hr|html|iframe|legend|li|link|main|menu|
menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|title|tr|track|ul)(?=\s|/?>|$)|<!--|<\?|<![A-Za-z])""",
                        re.I | re.X)
HTML_SOLTO = re.compile(rf" {{0,3}}(?:{ABERTURA}|{FECHAMENTO})[ \t]*$")
PODE_INTERROMPER = re.compile(r" {0,3}[#>`~<*+\-_0-9|]|.*\|")


def _celulas(l):
    l = l.strip()
    if l.startswith("|"):
        l = l[1:]
    if l.endswith("|") and not l.endswith("\\|"):
        l = l[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l)]


def _comeca_tabela(linhas, i):
    return (i + 1 < len(linhas) and "|" in linhas[i] and SEPARADOR.match(linhas[i + 1]) is not None
            and len(_celulas(linhas[i])) == len(_celulas(linhas[i + 1])))


def _interrompe(linhas, i):
    """A linha i começa um bloco novo no meio de um parágrafo?"""
    l = linhas[i]
    if not PODE_INTERROMPER.match(l):
        return False
    if TITULO.match(l) or CERCA.match(l) or CITACAO.match(l) or REGUA.match(l) or HTML_CRU.match(l) or HTML_BLOCO.match(l):
        return True
    m = ITEM.match(l)
    if m and m[6] and (m[2] or m[3] == "1"):
        return True
    return _comeca_tabela(linhas, i)


def _recuo(l):
    return len(l) - len(l.lstrip(" "))


def ler_blocos(linhas, montagem):
    i, n = 0, len(linhas)
    while i < n:
        l = linhas[i]
        if not l.strip(" "):
            i += 1
            continue
        if l[0] == " " and _recuo(l) >= 4:
            codigo = []
            while i < n and (not linhas[i].strip() or _recuo(linhas[i]) >= 4):
                codigo.append(linhas[i][4:])
                i += 1
            while codigo and not codigo[-1].strip():
                codigo.pop()
            montagem.bloco(No("pre", ["\n".join(codigo)]))
            continue
        c = l.lstrip(" ")[0]
        if c == "#":
            m = TITULO.match(l)
            if m:
                montagem.bloco(No(f"h{len(m[1])}", linha((m[2] or "").strip())))
                i += 1
                continue
        elif c in "`~":
            m = CERCA.match(l)
            if m:
                fim = re.compile(r" {0,3}" + re.escape(m[1][0]) + "{%d,}[ \t]*$" % len(m[1]))
                recuo, codigo = _recuo(l), []
                i += 1
                while i < n and not fim.match(linhas[i]):
                    codigo.append(linhas[i][min(recuo, _recuo(linhas[i])):])
                    i += 1
                i += 1
                montagem.bloco(No("pre", ["\n".join(codigo)]))
                continue
        elif c == ">":
            dentro = []
            while i < n:
                m = CITACAO.match(linhas[i])
                if m:
                    dentro.append(linhas[i][m.end():])
                elif linhas[i].strip() and dentro and dentro[-1].strip() and not _interrompe(linhas, i):
                    dentro.append(linhas[i])  # continuação do parágrafo sem o ">"
                else:
                    break
                i += 1
            montagem.bloco(No("blockquote", _ler(dentro)))
            continue
        if c in "*-_" and REGUA.match(l):
            montagem.bloco(No("hr"))
            i += 1
            continue
        if c in "-*+" or c.isdigit():
            m = ITEM.match(l)
            if m:
                i = _ler_lista(linhas, i, montagem)
                continue
        if c == "<":
            cru = HTML_CRU.match(l)
            if cru or HTML_BLOCO.match(l) or HTML_SOLTO.match(l):
                trecho = [l]
                if cru:
                    fim = re.compile(r"</(?:script|pre|style|textarea)>", re.I)
                    while not fim.search(trecho[-1]) and i + 1 < n:
                        i += 1
                        trecho.append(linhas[i])
                else:
                    while i + 1 < n and linhas[i + 1].strip():
                        i += 1
                        trecho.append(linhas[i])
                i += 1
                montagem.html("\n".join(trecho) + "\n")
                continue
        if "|" in l and _comeca_tabela(linhas, i):
            i = _ler_tabela(linhas, i, montagem)
            continue
        paragrafo, nivel = [l.lstrip(" ")], 0
        i += 1
        while i < n and linhas[i].strip(" "):
            m = SUBLINHADO.match(linhas[i])
            if m:
                nivel = 1 if m[1][0] == "=" else 2
                i += 1
                break
            if _recuo(linhas[i]) < 4 and _interrompe(linhas, i):
                break
            paragrafo.append(linhas[i].lstrip(" "))
            i += 1
        montagem.bloco(No(f"h{nivel}" if nivel else "p", linha("\n".join(paragrafo).rstrip(" "))))


def _ler(linhas):
    montagem = Montagem()
    ler_blocos(linhas, montagem)
    return montagem.raiz.filhos


def _ler_tabela(linhas, i, montagem):
    cabeca = _celulas(linhas[i])
    colunas = len(cabeca)
    corpo = []
    i += 2
    while i < len(linhas) and linhas[i].strip() and _recuo(linhas[i]) < 4:
        if "|" not in linhas[i] and _interrompe(linhas, i):
            break
        celulas = (_celulas(linhas[i]) + [""] * colunas)[:colunas]
        corpo.append(No("tr", [No("td", linha(c)) for c in celulas]))
        i += 1
    tabela = No("table", [No("thead", [No("tr", [No("th", linha(c)) for c in cabeca])])])
    if corpo:
        tabela.filhos.append(No("tbody", corpo))
    montagem.bloco(tabela)
    return i


def _ler_lista(linhas, i, montagem):
    n = len(linhas)
    m = ITEM.match(linhas[i])
    tipo = m[2] or m[4]
    lista = No("ol" if m[3] else "ul")
    if m[3] and int(m[3]) != 1:
        lista.attrs["start"] = int(m[3])
    itens, solta = [], False
    while i < n:
        m = ITEM.match(linhas[i])
        if not m or (m[2] or m[4]) != tipo or REGUA.match(linhas[i]):
            break
        espacos = len(m[5] or "")
        sobra = "" if m[6] is None else m[6]
        if espacos > 4:
            sobra, espacos = " " * (espacos - 1) + sobra, 1
        corte = len(m[1]) + len(m[2] or m[3] + m[4]) + max(espacos, 1)
        dentro, vazias = [sobra], False
        i += 1
        while i < n:
            l = linhas[i]
            if not l.strip():
                dentro.append("")
                vazias = True
            elif _recuo(l) >= corte:
                dentro.append(l[corte:])
                vazias = False
            elif vazias or not dentro[-1].strip() or ITEM.match(l) or _interrompe(linhas, i):
                break
            else:
                dentro.append(l.lstrip(" "))
            i += 1
        fim = len(dentro)
        while fim and not dentro[fim - 1].strip():
            fim -= 1
        filhos = _ler(dentro[:fim])
        blocos = sum(type(f) is not str for f in filhos)
        if blocos > 1 and "" in dentro[1:fim]:
            solta = True
        itens.append(filhos)
        if vazias and i < n:
            proximo = ITEM.match(linhas[i])
            if proximo and (proximo[2] or proximo[4]) == tipo:
                solta = True
    for filhos in itens:
        if not solta:  # lista justa: o parágrafo do item não aparece
            filhos = [x for f in filhos for x in (f.filhos if type(f) is not str and f.tag == "p" else [f])]
        lista.filhos.append(No("li", filhos))
    montagem.bloco(lista)
    return i


def arvore(markdown):
    """A árvore limpa de um texto em Markdown: um No "div" com os blocos."""
    markdown = markdown.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "\ufffd")
    linhas = markdown.split("\n")
    if "\t" in markdown:
        linhas = [re.sub(r"^[ \t]+", lambda m: m[0].expandtabs(4), l) for l in linhas]
    raiz = No("div", _ler(linhas))
    return raiz


# --- estrutura da norma: o que "estrutura do texto" faz em app.js -----------------------------------------------

_ALFA = "A-Za-z0-9_"  # \b e \w de JavaScript são ASCII
ARTIGO = re.compile(rf"\s*(?:art(?:igo)?\.?)\s*([0-9]{{1,3}}(?:\.[0-9]{{3}})+(?![0-9])|[0-9]+)\s*(?:[ºo°]|\.)?"
                    rf"(?:(?:[-–](?=[a-z](?![{_ALFA}]))|(?=[a-z](?:\.|\s[-–])))([a-z]))?", re.I)
ROMANO = re.compile(r"M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})")
PARAGRAFO = re.compile(r"(?:§\s*[0-9]|par[áa]grafo\s+[úu]nico)", re.I)
INCISO = re.compile(r"([IVXLCDM]+)\s*[-–—]\s")
ALINEA = re.compile(r"[a-z]{1,2}\)\s")
SUBITEM = re.compile(r"[0-9]{1,2}\s?[-–.)]\s")
TITULO_DO_ADCT = re.compile(r"\s*ato das disposi[çc][õo]es (?:constitucionais )?(?:gerais e )?transit[óo]rias\s*$", re.I)
DIACRITICOS = re.compile("[\u0300-\u036f]")


def sem_acento(s):
    return DIACRITICOS.sub("", unicodedata.normalize("NFD", s))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", sem_acento(s.lower())).strip("-")


def caixa_alta(s, minimo=14):
    maiusculas = sum(c != c.lower() for c in s)
    return maiusculas >= minimo and sum(c != c.upper() and c == c.lower() for c in s) <= maiusculas * 0.2


def chave_de_texto(s):
    return re.sub(r"[^a-z0-9]+", "", sem_acento((s or "").lower()))


def _com_classe(no, classe):
    no.attrs["class"] = (no.attrs["class"] + " " if "class" in no.attrs else "") + classe


# O texto compilado traz a redação antiga, riscada, antes da nova. Ver marcarRiscados() e classesDosRiscos() em app.js.
SOBRA_DO_RISCO = re.compile(r"\([^()]*(?:\)|$)|revogad[oa]s? pel[oa] .*$|vig[êe]ncia(?: encerrada)?|produ[çc][ãa]o de efeitos?|regulamento", re.I)
NOTA_DE_REVOGACAO = re.compile(r"\((?:revogad|suprimid|exclu[íi]d)[oa]s?\s+pel", re.I)
ROTULOS = [re.compile(r) for r in (
    r"(?i)((?:sub)?se[çc][ãa]o|cap[íi]tulo|t[íi]tulo|livro|anexo)\s+([A-Za-z0-9_Úú]+(?:-[A-Za-z]+)?)",
    rf"(?i)art(?:igo)?s?\.?\s*([0-9][0-9.]*)(?:\s*[ºo°])?((?:(?:-\s?|\s-)[A-Za-z]{{1,2}}(?![{_ALFA}])|[A-Za-z](?=\.|\s[-–]))*)",
    rf"(?i)(?:§\s*([0-9]+)(?:\s*[ºo°])?((?:(?:-\s?|\s-)[A-Za-z]{{1,2}}(?![{_ALFA}]))*)|par[áa]grafo\s+[úu]nico)",
    rf"([IVXLCDM]+(?:-[A-Z]{{1,2}})?)\s*[-–—.]|(pena)(?![{_ALFA}])", r"([a-z]{1,2})\)", r"([0-9]+(?:\.[0-9]+)*)\s*[.)–-]")]


def _rotulo_do_trecho(texto):
    t = texto.lstrip()
    citado = t[:1] in ('"', "“", "‘", "'")
    t = t.lstrip("\"“‘' \t\n\u00a0")
    for nivel, r in enumerate(ROTULOS):
        m = r.match(re.sub(rf"^Pena(?![{_ALFA}])", "pena", t) if nivel == 3 else t)
        if m:
            nome = "".join(g or "" for g in m.groups())
            return nivel, ('"' if citado else "") + (re.sub(r"[\s.–—-]", "", sem_acento(nome.lower())) or "1")
    return None


def classes_dos_riscos(blocos):
    """Para cada bloco (texto, o que ficou fora do risco ou None): "", "riscado" (revogado) ou "riscado trocado" (deu lugar a outro)."""
    rotulos = [_rotulo_do_trecho(t) for t, _fora in blocos]
    classes = []
    for t, fora in blocos:
        classe = ""
        if fora is not None:
            fora = fora.strip()
            caduca = re.search(r"encerrada[^A-Za-z0-9_]*$", t, re.I) is not None
            resto = re.sub(r"[^a-zà-ú0-9]", "", SOBRA_DO_RISCO.sub(" ", fora), flags=re.I)
            if len(resto) <= 3 or (caduca and fora.find(t.strip()[:6]) != 0):
                classe = "riscado trocado" if caduca else "riscado"
        classes.append(classe)
    for i, classe in enumerate(classes):
        if classe != "riscado" or NOTA_DE_REVOGACAO.search(blocos[i][0]):
            continue
        r = rotulos[i]
        trocado = False
        if r:
            for j in range(i + 1, min(len(blocos), i + 400)):
                if classes[j] or not rotulos[j]:
                    continue
                if rotulos[j] == r:
                    trocado = True
                    break
                if rotulos[j][0] < r[0] or (r[0] < 2 and rotulos[j][0] == r[0]):
                    break
        if trocado:
            classes[i] = "riscado trocado"
            continue
        j = i - 1
        while j >= 0 and classes[j]:  # o que está dentro de um dispositivo trocado sai com ele
            if not r or (rotulos[j] and rotulos[j][0] < r[0]):
                classes[i] = classe if NOTA_DE_REVOGACAO.search(blocos[j][0]) else classes[j]
                break
            j -= 1
    return classes


def _sem_risco(no):
    if type(no) is str:
        return no
    return "" if no.tag in RISCO else "".join(map(_sem_risco, no.filhos))


def _tem_risco(no):
    return any(type(f) is not str and (f.tag in RISCO or _tem_risco(f)) for f in no.filhos)


def tirar_redacoes_antigas(raiz):
    """Tira da árvore os trechos riscados que deram lugar a outros e marca com a classe "riscado" os revogados. Devolve quantos saíram.

    O leitor do site mostra a redação antiga a pedido. Aqui ela sai: quem lê a página sem o estilo (um buscador, um agente) não vê
    o risco e tomaria por vigente a regra que já mudou.
    """
    if not any(True for _ in percorrer(raiz, RISCO)):
        return 0
    blocos = []

    def juntar(no):
        for f in no.filhos:
            if type(f) is str:
                continue
            if f.attrs.get("class") == "tabela":
                blocos.append((f, no))
            elif f.tag == "p" or f.tag == "li" or f.tag in TITULOS:
                blocos.append((f, no))
                if f.tag == "li":
                    juntar(f)
            else:
                juntar(f)
    juntar(raiz)
    blocos = [(b, pai) for b, pai in blocos if texto_de(b).strip()]
    classes = classes_dos_riscos([(texto_de(b), _sem_risco(b) if _tem_risco(b) else None) for b, _pai in blocos])
    fora = {id(b) for (b, _pai), c in zip(blocos, classes) if c == "riscado trocado"}
    pais = {id(pai): pai for b, pai in blocos if id(b) in fora}
    for (b, _pai), c in zip(blocos, classes):
        if c == "riscado":
            _com_classe(b, "riscado")
        elif b.tag == "div" and not c:  # a linha riscada inteira, na tabela que segue valendo
            for grupo in percorrer(b, ("table", "tbody", "thead", "tfoot")):
                for tr in grupo.filhos:
                    if type(tr) is not str and tr.tag == "tr" and texto_de(tr).strip() and not _sem_risco(tr).strip():
                        fora.add(id(tr))
                        pais[id(grupo)] = grupo
    for pai in pais.values():
        pai.filhos = [f for f in pai.filhos if id(f) not in fora]
    return len(fora)


def rotular_riscos(no):
    """O que continua riscado (revogado sem outro no lugar, ou um trecho no meio da frase) ganha um rótulo para quem não vê o risco:
    o leitor de tela, o buscador, o agente."""
    if "riscado" in no.attrs.get("class", "").split():
        no.filhos.insert(0, No("span", ["[Riscado na fonte: revogado ou substituído] "], {"class": "visualmente-oculto"}))
        return
    for f in no.filhos:
        if type(f) is str:
            continue
        if f.tag not in RISCO:
            rotular_riscos(f)
        elif texto_de(f).strip():
            f.filhos.insert(0, No("span", ["[riscado na fonte: "], {"class": "visualmente-oculto"}))
            f.filhos.append(No("span", ["]"], {"class": "visualmente-oculto"}))


def _envolver_tabelas(no):
    for k, f in enumerate(no.filhos):
        if type(f) is str:
            continue
        _envolver_tabelas(f)
        if f.tag == "table":
            no.filhos[k] = No("div", [f], {"class": "tabela"})


def _rotular_artigo(e, alvo):
    """Faz do rótulo "Art. N" o link para o próprio artigo."""
    k = 0
    while k < len(e.filhos) and type(e.filhos[k]) is str and not e.filhos[k].strip():
        k += 1
    if k == len(e.filhos):
        return
    primeiro = e.filhos[k]
    if type(primeiro) is str:
        m = ARTIGO.match(primeiro)
        if m:
            corte = len(m[0].rstrip())
            e.filhos[k:k + 1] = [No("a", [primeiro[:corte]], {"class": "art-rotulo", "href": alvo})] + ([primeiro[corte:]] if primeiro[corte:] else [])
    elif primeiro.tag in ("strong", "b") and ARTIGO.match(texto_de(primeiro)):
        e.filhos[k] = No("a", [primeiro], {"class": "art-rotulo", "href": alvo})


COM_ARTIGO = frozenset(("p", "li", "td", "h1", "h2", "h3", "h4", "h5", "h6"))


def ancorar_artigos(raiz):
    """O id "art-N" (ou "art-N-a") de cada artigo; os do ato das disposições transitórias são "art-adct-N". Devolve os ids na ordem."""
    usados, ato, antigos = {}, "", []

    def ancorar(e, id_):
        if id_ in usados:
            return
        usados[id_] = e
        e.attrs["id"] = id_
        if e.tag in ("p", "li"):
            _rotular_artigo(e, "#" + id_)
    for e in percorrer(raiz, COM_ARTIGO):
        inicio = texto_de(e)[:80]
        m = ARTIGO.match(inicio[:40])
        if not m:
            if "art-1" in usados and TITULO_DO_ADCT.match(inicio):
                ato = "adct-"
            continue
        id_ = f"art-{ato}{int(m[1].replace('.', ''))}" + (f"-{m[2].lower()}" if m[2] else "")
        if "riscado" in e.attrs.get("class", ""):
            antigos.append((e, id_))
        else:
            ancorar(e, id_)
    for e, id_ in antigos:  # a âncora é a da redação em vigor; sem ela, a do artigo revogado
        ancorar(e, id_)
    return list(usados)


def classificar(raiz):
    """Artigo, parágrafo, inciso, alínea e item: cada nível ganha a sua classe, que o estilo recua."""
    anterior = ""
    for e in raiz.filhos:
        if type(e) is str:
            continue
        classe = ""
        if e.tag == "p":
            t = texto_de(e)[:28].lstrip()
            if e.attrs.get("id", "").startswith("art-"):
                classe = "d-art"
            elif PARAGRAFO.match(t):
                classe = "d-par"
            elif ALINEA.match(t):
                classe = "d-ali"
            elif SUBITEM.match(t):
                classe = "d-item" if anterior in ("d-ali", "d-item") else ""
            else:
                m = INCISO.match(t)
                if m and ROMANO.fullmatch(m[1]) and (len(m[1]) > 1 or m[1] in "IVX" or anterior == "d-inc"):
                    classe = "d-inc"
            if classe:
                _com_classe(e, classe)
        anterior = classe


def abertura(raiz, titulo, ementa):
    """Tira a repetição do título e da ementa no começo do texto, que já estão no cabeçalho da página."""
    do_titulo, da_ementa, vistos, fora = chave_de_texto(titulo), chave_de_texto(ementa), 0, set()
    for e in raiz.filhos:
        if type(e) is str:
            continue
        if vistos >= 6 or e.tag in TITULOS or "id" in e.attrs:
            break
        if e.tag == "p":
            t = texto_de(e)
            chave = chave_de_texto(t)
            if chave and (chave == do_titulo or (len(da_ementa) > 12 and chave == da_ementa)):
                fora.add(id(e))
            elif vistos == 0 and len(t) < 200 and re.search(r"[0-9]", t) and caixa_alta(t, 8):
                _com_classe(e, "d-epigrafe")
        vistos += 1
    if fora:
        raiz.filhos = [f for f in raiz.filhos if id(f) not in fora]


# Notas de quem compilou o texto: "(Redação dada pela Lei nº…)", "(Incluído pela…)", "(Vide…)", "(VETADO)". Ver "nota de alteração" em app.js.
PARENTESES = re.compile(r"\(([^()]{2,300}(?:\([^()]{0,80}\)[^()]{0,200})?)\)")
_FIM = rf"(?![{_ALFA}])"
_INICIO = rf"(?<![{_ALFA}])"
NOTA_DE_SITUACAO = re.compile(rf"\s*(?:revogad[oa]s?|vetad[oa]s?|suprimid[oa]s?|cancelad[oa]s?){_FIM}|"
                              rf".*?{_INICIO}(?:revogad[oa]s?|vetad[oa]s?|suprimid[oa]s?) (?:pel[oa]s?|por){_FIM}", re.I | re.S)
ALTERACAO = re.compile(rf"{_INICIO}(?:reda[çc][ãa]o dada|nova reda[çc][ãa]o|inclu[íi]d[oa]s? (?:pel[oa]s?|por|dada)|acrescid[oa]s? (?:pel[oa]s?|por)|"
                       r"acrescentad[oa]s? (?:pel[oa]s?|por)|renumerad[oa]s?|alterad[oa]s? (?:pel[oa]s?|por)|declarad[oa]s? inconstitucional)", re.I)
DISPOSITIVO_ALTERADO = re.compile(r"(?:par[áa]grafo|inciso|al[íi]nea|artigo|caput|item|subitem|n[úu]mero|letra|anexo|quadro|tabela|se[çc][ãa]o|"
                                  r"subse[çc][ãa]o|cap[íi]tulo|t[íi]tulo|livro|primitiv)", re.I)
ROTULO_DE_NOTA = re.compile(
    r"(?:nr\.?|regulamento|regulamenta[çc][ãa]o|texto compilado|vide|"
    rf"vig[êe]ncia(?:\s*:.*|\s+(?:encerrada|prorrogada|esgotada){_FIM}.*)?|promulga[çc][ãa]o(?:\s+(?:de\s+)?partes?\s+vetadas?|\s+publicada{_FIM}.*)?|"
    rf"produ[çc][ãa]o de efeitos?{_FIM}.*|mensagem de veto{_FIM}.*|"
    rf"vide{_FIM}.*{_INICIO}(?:leis?|lcp|decretos?(?:-lei)?|del|dlg|medidas? provis[óo]rias?|mpv|emendas?|emc|ec|constitui[çc][ãa]o|adct|ad(?:i|in|pf|c|o)s?|"
    r"s[úu]mulas?|decis(?:[ãa]o|[õo]es)|ac[óo]rd[ãa]os?|argui[çc][ãa]o|resolu[çc](?:[ãa]o|[õo]es)|portarias?|instru[çc](?:[ãa]o|[õo]es)|atos?|"
    rf"regulamento|mensagem|retifica[çc][ãa]o){_FIM}.*)", re.I)
TALVEZ_NOTA = re.compile(r"\((?=[\s\"“”'‘’*_]*(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ]|revogad|vetad|suprimid|cancelad))|(?:revogad|vetad|suprimid)[oa]s? p(?:el|or)")
SO_PONTUACAO = " \t\n\u00a0.…;:,\"“”'‘’*_~|–—()[]-"


def _nota_de_alteracao(miolo):
    t = re.sub(r"[\s.*_]+$", "", re.sub(r"^[\s\"“”'‘’*_]+", "", miolo))
    if not t or t[0] == t[0].lower():
        return False  # a nota começa por maiúscula; a citação no meio da frase, não
    if ROTULO_DE_NOTA.fullmatch(t):
        return True
    m = ALTERACAO.search(t)
    if not m:
        return False
    antes = t[:m.start()]
    return len(antes) <= 60 and "," not in antes and (DISPOSITIVO_ALTERADO.match(t) is not None or not re.search(r"[0-9]", antes))


def _classe_da_nota(miolo):
    return "nota situacao" if NOTA_DE_SITUACAO.match(miolo) else "nota" if _nota_de_alteracao(miolo) else None


def _fecha_a_linha(resto):
    if not resto:
        return True
    sobra = PARENTESES.sub(lambda m: "" if _classe_da_nota(m[1]) else m[0], resto)
    sobra = re.sub(r"vig[êe]ncia|regulamento|produ[çc][ãa]o de efeitos?", "", sobra, flags=re.I).strip(SO_PONTUACAO)
    return not sobra or _nota_de_alteracao(sobra)


def _textos(no, saida):
    """[(lista de filhos, posição, texto)] dos textos de um bloco, na ordem, com None em cada quebra de linha."""
    for k, f in enumerate(no.filhos):
        if type(f) is str:
            saida.append((no.filhos, k, f))
        elif f.tag == "br" or f.tag in COM_ARTIGO or f.tag in FECHAM_PARAGRAFO:
            saida.append(None)
        elif f.tag not in ("pre", "code") and "nota" not in f.attrs.get("class", ""):
            _textos(f, saida)
        else:
            saida.append((None, 0, texto_de(f)))


def marcar_notas(raiz):
    """Põe as notas de alteração em <span class="nota">, que o estilo mostra discretas. Devolve quantas são."""
    quantas = 0
    for bloco in percorrer(raiz, COM_ARTIGO):
        inteiro = texto_de(bloco)
        if "(" not in inteiro or not TALVEZ_NOTA.search(inteiro):
            continue
        for e in percorrer(bloco, ("em", "i")):  # "*(Incluído pela Lei nº…)*"
            t = texto_de(e).strip()
            if 4 <= len(t) <= 400 and t[0] == "(" and t[-1] == ")":
                classe = _classe_da_nota(t[1:-1])
                if classe:
                    e.attrs["class"] = classe
                    quantas += classe == "nota"
        textos = []
        _textos(bloco, textos)
        for k in range(len(textos) - 1, -1, -1):
            if textos[k] is None or textos[k][0] is None or "(" not in textos[k][2]:
                continue
            lista, pos, t = textos[k]
            novos, ultimo = [], 0
            for m in PARENTESES.finditer(t):
                classe = _classe_da_nota(m[1])
                if not classe:
                    continue
                if classe == "nota":
                    depois, quebra, _ = t[m.end():].partition("\n")
                    if not quebra:
                        for x in textos[k + 1:]:
                            if x is None:
                                break
                            pedaco, quebra, _ = x[2].partition("\n")
                            depois += pedaco
                            if quebra:
                                break
                    if not _fecha_a_linha(depois):
                        continue
                    quantas += 1
                if m.start() > ultimo:
                    novos.append(t[ultimo:m.start()])
                novos.append(No("span", [m[0]], {"class": classe}))
                ultimo = m.end()
            if novos:
                if ultimo < len(t):
                    novos.append(t[ultimo:])
                lista[pos:pos + 1] = novos
    return quantas


def secoes(raiz):
    """[(id, nível, texto)] dos títulos do texto. O id sai dos rótulos do título e dos que o contêm: "sec-titulo-ii-capitulo-i".
    O h1 da página é o título da norma: aqui os títulos começam no h2 e descem um nível por vez."""
    titulos = list(percorrer(raiz, TITULOS))
    niveis = sorted({int(h.tag[1]) for h in titulos})
    abertos, pilha, usados, lista = [], [], set(), []
    for h in titulos:
        marcado = int(h.tag[1])
        nivel = niveis.index(marcado)
        while abertos and abertos[-1] >= marcado:
            abertos.pop()
        h.tag = f"h{min(len(abertos) + 2, 6)}"
        abertos.append(marcado)
        texto = " ".join(texto_de(h).split())
        _com_classe(h, f"nv{min(nivel, 4)}" + (" caixa-alta" if caixa_alta(texto, 4) else ""))
        if not texto or "id" in h.attrs:
            continue  # título que é um artigo fica fora do sumário
        while pilha and pilha[-1][0] >= nivel:
            pilha.pop()
        proprio = slug(re.split(r"\s[—–-]\s", texto)[0])[:32] or "secao"
        base = id_ = ("sec-" + "-".join([p[1] for p in pilha] + [proprio]))[:96]
        k = 2
        while id_ in usados:
            id_ = f"{base}-{k}"
            k += 1
        usados.add(id_)
        h.attrs["id"] = id_
        pilha.append((nivel, proprio))
        lista.append((id_, nivel, " ".join(_sem_risco(h).split()) or texto))
    return lista


# Citação de outra norma pelo número e pela data (ou, dentro da mesma esfera, pelo ano).
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")
_MES = {sem_acento(m): k + 1 for k, m in enumerate(MESES)}
CITACAO_DE_NORMA = re.compile(
    rf"{_INICIO}(lei\s+complementar|lei\s+delegada|lei|decreto-lei|decreto\s+legislativo|decreto|medida\s+provis[óo]ria|emenda\s+constitucional)"
    r"(\s+federal)?(?:\s*,)?\s+(?:n\s?[º°o.]{0,2}\s*)?([0-9]{1,3}(?:\.[0-9]{3})+|[0-9]{1,6})(-[0-9]{1,3}|-[A-Z])?(?![0-9])"
    r"(?:\s*,?\s*(?:de|em)\s+([0-9]{1,2})\s?[º°o]?\s+de\s+(janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\s+de\s+([0-9]\.?[0-9]{3})"
    r"|\s*,?\s*de\s+([0-9]{1,2})[./]([0-9]{1,2})[./]([0-9]{4})"
    r"|\s*,?\s*de\s+([0-9]{4})|\s?/\s?([0-9]{4}|[0-9]{2}))(?![0-9/])", re.I)


def _data_da_citacao(m):
    """("1990-09-11", "1990") ou (None, "1990")."""
    if m[7]:
        ano = m[7].replace(".", "")
        return f"{ano}-{_MES[sem_acento(m[6].lower())]:02d}-{int(m[5]):02d}", ano
    if m[10]:
        return f"{m[10]}-{int(m[9]):02d}-{int(m[8]):02d}", m[10]
    ano = m[11] or m[12]
    return None, ano if len(ano) == 4 else ("19" if int(ano) > 30 else "20") + ano


def ligar_citacoes(no, resolver):
    """Faz link das normas citadas que `resolver(tipo, federal?, número, data ou None, ano)` conhece. Devolve quantas ligou."""
    quantas = 0
    novos = []
    for f in no.filhos:
        if type(f) is not str:
            if f.tag not in ("a", "pre", "code"):
                quantas += ligar_citacoes(f, resolver)
            novos.append(f)
            continue
        ultimo = 0
        if len(f) > 8:
            for m in CITACAO_DE_NORMA.finditer(f):
                data, ano = _data_da_citacao(m)
                tipo = re.sub(r"\s+", " ", sem_acento(m[1].lower()))
                href = resolver(tipo, bool(m[2]), m[3].replace(".", "").lstrip("0") + (m[4] or "").upper(), data, ano)
                if not href:
                    continue
                if m.start() > ultimo:
                    novos.append(f[ultimo:m.start()])
                novos.append(No("a", [m[0]], {"class": "citada", "href": href}))
                ultimo = m.end()
                quantas += 1
        if ultimo < len(f):
            novos.append(f[ultimo:])
    no.filhos = novos
    return quantas


def anotar_mudancas(no, mudancas):
    """Põe depois de cada artigo a nota de quem o mudou, no texto que não traz a mudança. Ver marcarMudancas() em app.js."""
    novos = []
    for f in no.filhos:
        novos.append(f)
        if type(f) is str:
            continue
        nota = mudancas.get(f.attrs.get("id")) if f.tag in ("p", "li") else None
        if nota and f.tag == "li":
            f.filhos.append(No("div", nota.filhos, nota.attrs))
        elif nota:
            novos.append(nota)
        else:
            anotar_mudancas(f, mudancas)
    no.filhos = novos


Texto = collections.namedtuple("Texto", "html secoes artigos trocadas notas citadas")


def texto_da_norma(corpo, titulo, ementa, resolver=None, mudancas=None):
    """O corpo da norma, sem o cabeçalho, pronto para a página: Texto(html, seções, ids dos artigos, redações antigas tiradas, notas, citações).

    resolver(tipo, federal?, número, data ou None, ano) devolve o endereço de uma norma citada; mudancas é {id do artigo: No da nota}."""
    raiz = arvore(re.sub(r"^\s*#\s+[^\n]*(?:\n|$)", "", corpo, count=1))  # o título já vai no h1
    _envolver_tabelas(raiz)
    trocadas = tirar_redacoes_antigas(raiz)
    artigos = ancorar_artigos(raiz)
    classificar(raiz)
    abertura(raiz, titulo, ementa)
    notas = marcar_notas(raiz)
    citadas = ligar_citacoes(raiz, resolver) if resolver else 0
    titulos = secoes(raiz)
    if mudancas:
        anotar_mudancas(raiz, mudancas)
    if trocadas or any(True for _ in percorrer(raiz, RISCO)):
        rotular_riscos(raiz)
    return Texto(html_de(f for f in raiz.filhos if type(f) is not str or f.strip()), titulos, artigos, trocadas, notas, citadas)
