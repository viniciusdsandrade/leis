"""O que a página mostra tachado ou esconde, e o que o Markdown traz tachado: as duas pontas da conferência do tachado."""
import html as htmllib
import re
import string
import unicodedata
from html.parser import HTMLParser


CONDICIONAL = re.compile(r"<!--\[if\b.*?<!\[endif\]-->", re.S | re.I)  # o que só o Word lê
FOLHA = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.S | re.I)
REGRA = re.compile(r"([^{}]+)\{([^{}]*)\}")
SELETOR = re.compile(r"([a-z][a-z0-9]*)?\.([\w-]+)", re.I)
DECORACAO = re.compile(r"(?:^|;)text-decoration(?:-line)?:([^;]*)")
MARCA = re.compile(r"""<(/?)([a-z][\w:-]*)((?:"[^"]*"|'[^']*'|[^'">])*)>""", re.I)
CLASSE = re.compile(r"""\bclass\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
ESTILO = re.compile(r"""(\bstyle\s*=\s*)(?:"([^"]*)"|'([^']*)'|([^\s>"']+))""", re.I)
ABRE_ANTES_DO_FECHO = re.compile(r"(<(?:s|strike)\b[^>]*>)((?:\s*</span>)+)", re.I)
VAZIOS = {"br", "hr", "img", "meta", "link", "input", "wbr", "col"}


def tacha(estilo):
    """Se o estilo tacha o texto; None se ele não fala da decoração do texto. O "text-line-through" do Word não vale na página."""
    valores = DECORACAO.findall(re.sub(r"\s+", "", estilo.lower()))
    return "line-through" in valores[-1] if valores else None


def folha_de_estilo(html):
    """(seletores, se tacha) de cada regra da folha que fala da decoração do texto. O Word guarda a folha dentro de um comentário."""
    css = " ".join(FOLHA.findall(CONDICIONAL.sub("", html)))
    css = re.sub(r"/\*.*?\*/", "", re.sub(r"<!--|-->", " ", css), flags=re.S)
    for seletores, regra in REGRA.findall(css):
        decoracao = tacha(regra.strip())
        if decoracao is not None:
            yield [s.strip() for s in seletores.split(",")], decoracao


def classes_de(atributos):
    return [c.lower() for m in CLASSE.findall(atributos) for c in " ".join(m).split()]


def tachado_explicito(html):
    """A página com o tachado que a folha de estilo dá por classe escrito no estilo do próprio elemento, e com o <s> que abre logo
    antes de um </span> passado para depois dele, onde o navegador o reabre. Vem antes de se tirarem os comentários. ValueError
    se um seletor que não é só elemento e classe tacha uma classe usada."""
    html = ABRE_ANTES_DO_FECHO.sub(r"\2\1", html)
    regras, outras = {}, set()
    for ordem, (seletores, decoracao) in enumerate(folha_de_estilo(html)):
        for seletor in seletores:
            if m := SELETOR.fullmatch(seletor):
                regras[(m[1] or "").lower(), m[2].lower()] = (bool(m[1]), ordem, decoracao)
            elif decoracao:
                outras |= {c.lower() for c in re.findall(r"\.([\w-]+)", seletor)}
    if not outras and not any(d for _, _, d in regras.values()):
        return html

    def trocar(m):
        classes = classes_de(m[3])
        if m[1] or not classes:
            return m[0]
        if outras.intersection(classes):
            raise ValueError("tachado por seletor de CSS que não é só de classe: " + " ".join(classes))
        valem = [regras[k] for c in classes for k in ((m[2].lower(), c), ("", c)) if k in regras]
        estilo = ESTILO.search(m[3])
        proprio = "".join(filter(None, estilo.groups()[1:])) if estilo else ""
        if not valem or not max(valem)[2] or tacha(proprio.strip()) is not None:
            return m[0]
        if not estilo:
            return f'<{m[2]} style="text-decoration:line-through"{m[3]}>'
        aspas = "'" if estilo[3] is not None else '"'
        return f"<{m[2]}{m[3][: estilo.start()]}{estilo[1]}{aspas}{proprio.rstrip('; ')};text-decoration:line-through{aspas}{m[3][estilo.end() :]}>"

    return MARCA.sub(trocar, html)


def tachado_do_word(html):
    """A página com cada texto tachado entre <s> e </s>, menos o que o Word marca com "text-line-through:none" dentro de um trecho
    tachado: o navegador o tacha assim mesmo. Vem depois de tachado_explicito e de se tirarem os comentários."""
    saida, pilha, fim = [], [], 0
    for m in MARCA.finditer(html):
        texto, nome = html[fim : m.start()], m[2].lower()
        decisoes = [d for _, d in pilha if d is not None]
        saida.append(f"<s>{texto}</s>" if decisoes and decisoes[-1] and texto.strip() else texto)
        fim = m.end()
        marca = m[0]
        if m[1]:
            for k in range(len(pilha) - 1, -1, -1):
                if pilha[k][0] == nome:
                    del pilha[k:]
                    break
        else:
            estilo = ESTILO.search(m[3])
            proprio = re.sub(r"\s+", "", "".join(filter(None, estilo.groups()[1:])).lower()) if estilo else ""
            tachado = nome in ("s", "strike", "del") or bool(tacha(proprio))
            if nome not in VAZIOS:
                pilha.append((nome, True if tachado else False if "text-line-through:none" in proprio else None))
            if tachado and estilo:
                marca = m[0].replace(estilo[0], re.sub(r"text-decoration(?:-line)?\s*:[^;\"']*", "", estilo[0], flags=re.I))
        saida.append("" if nome in ("s", "strike", "del") else marca)
    return "".join(saida) + html[fim:]


class Marcado(HTMLParser):
    """Junta o texto que a página mostra tachado e o que ela esconde (elemento próprio ou estilo na linha)."""
    OCULTO = re.compile("display:none|visibility:hidden")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.tachado, self.oculto = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VAZIOS:
            estilo = re.sub(r"\s+", "", (dict(attrs).get("style") or "").lower())
            self.pilha.append((tag, tag in ("s", "strike", "del") or bool(tacha(estilo)), bool(self.OCULTO.search(estilo))))

    def handle_endtag(self, tag):
        for k in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[k][0] == tag:
                del self.pilha[k:]
                break

    def handle_data(self, data):
        if any(t in ("head", "style", "script", "title", "xml") for t, _, _ in self.pilha):
            return
        if any(s for _, s, _ in self.pilha):
            self.tachado.append(data)
        if any(o for _, _, o in self.pilha):
            self.oculto.append(data)


def so_letras(texto):
    return re.sub(r"[\W_]+", "", texto)


def marcado_na_fonte(html):
    """(letras tachadas, letras ocultas)."""
    p = Marcado()
    p.feed(html)
    p.close()
    return so_letras("".join(p.tachado)), so_letras("".join(p.oculto))


def tachado_do_markdown(md):
    trechos = re.findall(r"~~(.*?)~~|<del>(.*?)</del>", md, re.S)
    return so_letras(htmllib.unescape(re.sub(r"<[^>]+>", "", "".join(a or b for a, b in trechos))))


def _tipo(c):
    """O que o caractere é para o delimitador do Markdown. O símbolo fora do ASCII conta de um jeito ou de outro conforme a versão."""
    if not c or c.isspace():
        return "espaço"
    if c in string.punctuation or unicodedata.category(c)[0] == "P":
        return "pontuação"
    return "símbolo" if unicodedata.category(c)[0] == "S" else "letra"


def _flanqueia(dentro, fora):
    """Se o sinal entre os dois caracteres abre (ou fecha) um trecho: a pontuação do lado de dentro pede espaço ou pontuação fora."""
    d, f = _tipo(dentro), _tipo(fora)
    return d != "espaço" and (d == "letra" or f in ("espaço", "pontuação"))


def tachado_que_aparece(md):
    """O Markdown com <del> no lugar do par de ~~ que o leitor de Markdown não reconhece ("04/12/~~56", "d~~) Auditoria")."""
    paragrafos = md.split("\n\n")
    for k, paragrafo in enumerate(paragrafos):
        sinais = [m.start() for m in re.finditer("~~", paragrafo)]
        if len(sinais) % 2 or "<t" in paragrafo:
            continue
        for abre, fecha in reversed(list(zip(sinais[::2], sinais[1::2]))):
            if not (_flanqueia(paragrafo[abre + 2], paragrafo[abre - 1 : abre])
                    and _flanqueia(paragrafo[fecha - 1], paragrafo[fecha + 2 : fecha + 3])):
                paragrafo = paragrafo[:abre] + "<del>" + paragrafo[abre + 2 : fecha] + "</del>" + paragrafo[fecha + 2 :]
        paragrafos[k] = paragrafo
    return "\n\n".join(paragrafos)
