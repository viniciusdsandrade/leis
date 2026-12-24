"""Tira de uma tabela já saneada pelo conversor o que é só leiaute: <col>, <p> e recuo em toda célula, moldura de uma coluna."""
import re
from html.parser import HTMLParser


class _Tabela(HTMLParser):
    """As linhas de uma tabela já saneada pelo conversor: [[(etiqueta, colunas, linhas, conteúdo)]], com o negrito, o itálico e o riscado em Markdown."""

    MARCAS = {"strong": "**", "b": "**", "em": "*", "i": "*", "del": "~~", "s": "~~", "strike": "~~"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.linhas, self.celula, self.simples = [], None, True

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr":
            self.linhas.append([])
        elif tag in ("td", "th"):
            colunas, linhas = (int(attrs.get(k) or 1) if (attrs.get(k) or "1").isdigit() else 1 for k in ("colspan", "rowspan"))
            self.celula = [tag, colunas, linhas, []]
            if not self.linhas:
                self.linhas.append([])
            self.linhas[-1].append(self.celula)
        elif self.celula is not None:
            if tag in self.MARCAS:
                self.celula[3].append((tag, True))
            elif tag in ("p", "br", "div", "li"):
                self.celula[3].append("\n")
            elif tag in ("table", "ul", "ol", "img", "a", "sup", "sub"):
                self.simples = False

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.celula = None
        elif self.celula is not None:
            if tag in self.MARCAS:
                self.celula[3].append((tag, False))
            elif tag in ("p", "div", "li"):
                self.celula[3].append("\n")

    def handle_data(self, texto):
        if self.celula is not None:
            self.celula[3].append(re.sub(r"\s+", " ", texto))
        elif texto.strip():
            self.simples = False  # texto fora das células: melhor não mexer

    def handle_entityref(self, nome):
        self.handle_data(f"&{nome};")

    def handle_charref(self, nome):
        self.handle_data(f"&#{nome};")


def _celula(pedacos, marcas):
    """O conteúdo da célula numa linha: parágrafos separados por <br>, e cada marca colada ao que ela marca."""
    linhas, abertas = [[]], []
    for p in pedacos:
        if p == "\n":
            linhas.append([])
        elif isinstance(p, tuple):
            abertas = abertas + [p[0]] if p[1] else [x for x in abertas if x != p[0]]
        else:
            chave = tuple(sorted(set(marcas[x] for x in abertas), key=len, reverse=True)) if p.strip() else None
            if linhas[-1] and (chave is None or linhas[-1][-1][0] in (chave, None)):
                antes = linhas[-1].pop()
                linhas[-1].append((antes[0] if chave is None else chave, antes[1] + p))
            else:
                linhas[-1].append((chave, p))
    saida = []
    for linha in linhas:
        texto = ""
        for chave, p in linha:
            meio = re.sub(r"\s+", " ", p)
            if meio.strip() and chave:
                abre, fecha = "".join(chave), "".join(x.replace("<", "</") for x in reversed(chave))
                meio = meio[:len(meio) - len(meio.lstrip())] + abre + meio.strip() + fecha + meio[len(meio.rstrip()):]
            texto += meio
        texto = re.sub(r" {2,}", " ", texto).strip()
        if texto:
            saida.append(texto)
    return "<br>".join(saida)


def tabelas_enxutas(md):
    """Sem célula mesclada, a tabela vira tabela de Markdown; com mescla, HTML só com o que a forma pede. A de uma coluna só é moldura: ficam os parágrafos.
    Nenhuma letra muda."""
    def troca(html):
        t = _Tabela()
        t.feed(html)
        t.close()
        if not t.simples or html.count("<table") != 1:
            return re.sub(r"\s{2,}", " ", re.sub(r"<col(?:group)?\b[^>]*>|</colgroup>", "", html))
        linhas = [[(tag, c, li, pedacos) for tag, c, li, pedacos in linha] for linha in t.linhas]
        tem = [any(isinstance(p, str) and p.strip() for cel in linha for p in cel[3]) for linha in linhas]
        mescla = any(cel[1] > 1 or cel[2] > 1 for linha in linhas for cel in linha)
        if not any(tem):
            return ""
        if not mescla:
            linhas = [linha for linha, cheia in zip(linhas, tem) if cheia]
            largura = max(len(linha) for linha in linhas)
            textos = [[_celula([re.sub(r"([*_~`])", r"\\\1", p) if isinstance(p, str) else p for p in cel[3]], _Tabela.MARCAS).replace("|", "\\|") for cel in linha] + [""] * (largura - len(linha)) for linha in linhas]
            colunas = [k for k in range(largura) if any(linha[k] for linha in textos)]
            textos = [[linha[k] for k in colunas] for linha in textos]
            if len(colunas) == 1:
                return "\n\n".join(linha[0].replace("<br>", "\n\n").replace("\\|", "|") for linha in textos)
            return "\n".join(["| " + " | ".join(textos[0]) + " |", "|" + " --- |" * len(colunas)] + ["| " + " | ".join(linha) + " |" for linha in textos[1:]])
        etiquetas = {k: f"<{'strong' if v == '**' else 'em' if v == '*' else 'del'}>" for k, v in _Tabela.MARCAS.items()}
        corpo = "\n".join("<tr>" + "".join(f"<{tag}" + (f' colspan="{c}"' if c > 1 else "") + (f' rowspan="{li}"' if li > 1 else "") + f">{_celula(p, etiquetas)}</{tag}>"
                                           for tag, c, li, p in linha) + "</tr>" for linha in linhas)
        return f"<table>\n{corpo}\n</table>"
    saida, fim, comeco, fundo = [], 0, 0, 0
    for m in re.finditer(r"<table\b|</table>", md):  # a tabela de dentro de outra fica com a de fora: em Markdown, quebraria o HTML em volta
        if m[0] != "</table>":
            comeco = comeco if fundo else m.start()
            fundo += 1
        elif fundo:
            fundo -= 1
            if not fundo:
                antes, nova = md[fim:comeco], troca(md[comeco:m.end()])
                fim = m.end()
                if nova and not nova.startswith("<table"):  # a tabela de Markdown pede linha em branco em volta, e recuo faria dela código
                    antes = antes.rstrip(" \t")
                    antes += "\n\n" if antes.strip() and not antes.endswith("\n\n") else ""
                    nova += "" if re.match(r"[ \t]*(?:\n[ \t]*\n|\n?\Z)", md[fim:]) else "\n\n"
                saida += antes, nova
    return re.sub(r"\n{3,}", "\n\n", "".join(saida) + md[fim:])
