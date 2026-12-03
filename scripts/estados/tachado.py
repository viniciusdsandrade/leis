"""O que a página mostra tachado ou esconde, e o que o Markdown traz tachado: as duas pontas da conferência do tachado."""
import html as htmllib
import re
from html.parser import HTMLParser


def classes_tachadas(html):
    """Classes de CSS do cabeçalho cuja regra tacha o texto."""
    classes = set()
    for seletores, regra in re.findall(r"([^{}]+)\{([^{}]*)\}", " ".join(re.findall(r"<style\b.*?</style>", html, re.S | re.I))):
        if "line-through" in regra.lower():
            classes |= set(re.findall(r"\.([\w-]+)", seletores))
    return classes


class Marcado(HTMLParser):
    """Junta o texto que a página mostra tachado e o que ela esconde (elemento próprio ou estilo na linha)."""
    VAZIOS = {"br", "hr", "img", "meta", "link", "input", "wbr", "col"}
    OCULTO = re.compile("display:none|visibility:hidden")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.tachado, self.oculto = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VAZIOS:
            estilo = re.sub(r"\s+", "", (dict(attrs).get("style") or "").lower())
            self.pilha.append((tag, tag in ("s", "strike", "del") or "line-through" in estilo, bool(self.OCULTO.search(estilo))))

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
