"""Baixa os enunciados consolidados dos tribunais superiores e grava um arquivo por enunciado.

Súmula não é lei, mas vincula: a súmula vinculante obriga a administração e o Judiciário (art.
103-A da Constituição), e as demais orientam de tal modo que ignorá-las é perder a causa. Por isso
entram no acervo.

Os temas, os incidentes de assunção de competência e os pedidos de uniformização do STJ e as súmulas do
TCU vêm dos dados abertos oficiais. As súmulas do STM vêm dos PDFs individuais de sua biblioteca digital.
As súmulas, as orientações jurisprudenciais e os precedentes normativos do TST vêm do livro dele em RTF.
As súmulas vinculantes, a repercussão geral e o controle concentrado do STF, os temas da TNU e os
precedentes dos tribunais regionais e estaduais vêm do Banco Nacional de Precedentes, do CNJ. Para as
súmulas do STF e do STJ, a fonte é o **caderno oficial de cada tribunal** — o PDF consolidado que o próprio
tribunal publica — e, para o que mudou depois dele, o banco do CNJ. O caderno
é a melhor fonte disponível: traz, além do enunciado, a data de aprovação, o
órgão julgador, a fonte de publicação, a referência legislativa e os precedentes. Os portais de
busca dos tribunais seriam melhores por serem estruturados, mas o do STF carrega por JavaScript e
o do STJ (`scon.stj.jus.br`) devolve 403 a acesso automatizado — que este repositório não contorna.

Cada caderno tem um corte próprio, então há um analisador por tribunal. Todos devolvem pares
(número, texto) e o resto do caminho é igual.

    python3 -I scripts/baixar_jurisprudencia.py              # tudo que falta
    python3 -I scripts/baixar_jurisprudencia.py --refazer

Requer `pdftotext` (poppler), o mesmo que o resto do acervo já usa.
"""
import argparse
import csv
import functools
import html
import hashlib
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.request
import urllib.parse
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import caracteres_invisiveis  # noqa: E402
import windows1252  # noqa: E402
from comum import Limitador, comando_textutil, yaml_str  # noqa: E402
from hifen_de_linha import unir  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jurisprudencia"))
UA = "Mozilla/5.0 (compatible; constituicao-md/1.0)"


FALHAS = 0


def registrar_falha(fonte, erro, url=""):
    global FALHAS
    FALHAS += 1
    os.makedirs(RAIZ, exist_ok=True)
    with open(os.path.join(RAIZ, "_falhas.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"fonte": fonte, "url": url, "erro": str(erro),
                            "data": dt.datetime.now().isoformat()}, ensure_ascii=False) + "\n")
    print(f"{fonte}: falhou: {str(erro)[:160]}", flush=True)


def cortar(texto, cabecalho):
    """Divide o caderno em (número, bloco) a cada linha que é só o cabeçalho de um enunciado.

    O cabeçalho precisa casar a linha inteira: nos sumários do início do PDF a mesma palavra
    aparece com o número da página ao lado ("SÚMULA 320   184   SÚMULA 354   203"), e essas linhas
    não podem virar enunciado.

    `\x0c` entra no espaço admitido à esquerda porque é o caractere de quebra de página que o
    pdftotext emite, e ele fica grudado na primeira linha da página seguinte — que é justamente
    onde um enunciado costuma começar.
    """
    marcas = [(m.start(), m.group(1)) for m in cabecalho.finditer(texto)]
    for i, (pos, numero) in enumerate(marcas):
        fim = marcas[i + 1][0] if i + 1 < len(marcas) else len(texto)
        yield numero, texto[pos:fim]


def limpar(bloco):
    """Tira numeração de página solta e espaço de layout, preservando os parágrafos."""
    linhas = []
    for ln in bloco.split("\n"):
        ln = ln.rstrip()
        if re.fullmatch(r"\s*\d{1,4}\s*", ln):  # número de página isolado
            continue
        if re.fullmatch(r"\s*(SÚMULAS?|Súmulas do Superior Tribunal de Justiça)\s*", ln):
            continue
        linhas.append(re.sub(r"[ \t]{2,}", " ", ln).strip())
    # colapsa linhas em branco repetidas
    saida = re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip()
    return saida


def stf_sumulas(texto):
    return cortar(texto, re.compile(r"^[ \t\x0c]*SÚMULA[ \t]+(\d+)[ \t]*$", re.M))


def stj_sumulas(texto):
    return cortar(texto, re.compile(r"^[ \t\x0c]*Súmula[ \t]+(\d+)[ \t]*$", re.M))


# (tribunal, pasta, prefixo do arquivo, url do caderno, analisador, tipo, molde do título)
CADERNOS = [
    ("stf", "sumulas", "sumula", "https://www.stf.jus.br/arquivo/cms/jurisprudenciaSumula/anexo/"
     "Enunciados_Sumulas_STF_1_a_736_Completo.pdf", stf_sumulas, "Súmula", "Súmula nº {} do STF"),
    ("stj", "sumulas", "sumula", "https://www.stj.jus.br/docs_internet/SumulasSTJ.pdf",
     stj_sumulas, "Súmula", "Súmula nº {} do STJ"),
]

DATA_APROVACAO = re.compile(r"(?:Data de Aprovação|Data da Decisão)\s*\n\s*(?:Sessão Plenária de\s*)?"
                            r"(\d{2})/(\d{2})/(\d{4})", re.I)

# a linha que abre a seção no caderno → o título dela no documento e como são as linhas: texto corrido, um item terminado
# em ponto que pode ocupar mais de uma, ou um dado cada
SECOES_DO_CADERNO = {
    "stf": {"Data de Aprovação": ("Data de aprovação", "texto"), "Fonte de Publicação": ("Fonte de publicação", "itens"),
            "Referência Legislativa": ("Referência legislativa", "itens"), "Precedentes": ("Precedentes", "linhas"),
            "Observação": ("Observação", "texto")},
    "stj": {"Enunciado": ("Enunciado", "texto"), "Órgão Julgador": ("Órgão julgador", "texto"),
            "Data da Decisão": ("Data da decisão", "texto"), "Fonte": ("Fonte", "linhas"),
            "Referências Legislativas": ("Referências legislativas", "linhas"),
            "Excerto dos Precedentes Originários": ("Excerto dos precedentes originários", "texto"), "Precedentes": ("Precedentes", "linhas")},
}
RODAPE_DO_CADERNO = re.compile(r"\n\s*(?:Página \d+ de \d+|embranco)[ \t]*(?=\n|\Z)")
FIM_DE_FRASE = re.compile(r"[.:;!?)\]\"”][ \t]*\Z")


def corrido(texto):
    """Os parágrafos do texto, cada um numa linha só, com inteiro o que a virada de página partiu no meio."""
    saida = []
    for bloco in re.split(r"\n\s*\n", re.sub(r"(REDAÇÃO ANTERIOR[^:]*(?:PG: ?\d+)?[^:]*:)\n", r"\n\n\1\n\n", texto).strip()):
        linhas = [" ".join(l.split()) for l in bloco.split("\n") if l.strip()]
        # as aspas abrem o trecho do precedente seguinte, mesmo que o anterior tenha ficado sem o ponto ou o parêntese
        if saida and linhas and linhas[0][0] not in '"“' and (not FIM_DE_FRASE.search(saida[-1]) or linhas[0][0].islower() or
                                                              saida[-1][-1] == '"' and linhas[0][0] == "(" or saida[-1].rfind("(") > saida[-1].rfind(")")):
            linhas.insert(0, saida.pop())
        if linhas:
            saida.append(functools.reduce(unir, linhas))
    return "\n\n".join(saida)


def em_linhas(texto, itens=False):
    """Os blocos com a quebra de linha da fonte; com `itens`, o que não termina em ponto continua na linha seguinte."""
    blocos = []
    for bloco in re.split(r"\n\s*\n", texto.strip()):
        linhas = []
        for linha in (" ".join(l.split()) for l in bloco.split("\n")):
            if itens and linhas and not re.search(r"(?<!\bart)\.\Z", linhas[-1]):
                linhas[-1] += " " + linha
            elif linha:
                linhas.append(linha)
        blocos.append("  \n".join(linhas))
    return "\n\n".join(blocos)


def so_letras(texto):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFD", texto.lower()))


def secoes_do_caderno(tribunal, corpo, enunciado=""):
    """{título: texto} do verbete no caderno do STF ou do STJ, com `enunciado`, o do CNJ, no lugar do que é igual a ele.

    O caderno do STJ, de 2021, tem 207 súmulas em maiúsculas e sem parte dos acentos.
    """
    corpo = RODAPE_DO_CADERNO.sub("\n", corpo)
    # a página acaba no meio de um precedente ou de uma lei indexada
    corpo = re.sub(r"\n\s*\n(?=(?:DJE? DATA|[A-Z]+ VOL\.|ART:|\*{5} ))", "\n", corpo)
    secoes = SECOES_DO_CADERNO[tribunal]
    # em seis súmulas do STF o primeiro precedente está na linha do rótulo
    corpo = re.sub(r"(?m)^Precedentes (?=[A-Z][A-Za-z]+ \d)", "Precedentes\n", corpo)
    antes, *partes = re.split("(?m)^(%s)$" % "|".join(secoes), corpo)
    antes = re.sub(r"(?i)\A\s*súmula \d+[ \t]*(?:\n|\Z)", "", antes).strip()
    lidas = {}
    for rotulo, texto in zip(partes[::2], partes[1::2]):
        titulo, forma = secoes[rotulo]
        if titulo in lidas:
            raise RuntimeError(f"seção repetida no caderno: {rotulo}")
        lidas[titulo] = corrido(texto) if forma == "texto" else em_linhas(texto, forma == "itens")
    saida, observacao = {}, []
    if tribunal == "stj":  # antes do enunciado vem o assunto, e depois, no mesmo bloco, a alteração ou o cancelamento
        saida["Enunciado"], *observacao = lidas.pop("Enunciado").split("\n\n")
        if enunciado and so_letras(saida["Enunciado"]).startswith(so_letras(enunciado)):
            resto = saida["Enunciado"]
            while so_letras(enunciado) and len(so_letras(saida["Enunciado"])) - len(so_letras(resto)) < len(so_letras(enunciado)):
                resto = resto[1:]
            saida["Enunciado"] = enunciado
            if so_letras(resto):
                observacao.insert(0, re.sub(r"\A[\W_]+", "", resto))
        if observacao:
            saida["Observação"] = "\n\n".join(observacao)
        if antes:
            saida["Assunto"] = corrido(antes)
    else:
        saida["Enunciado"] = corrido(antes)
    saida.update(lidas)
    return saida


def situacao_no_caderno(secoes, numero):
    """O que o caderno diz do próprio verbete, sem propagar o cancelamento de um precedente citado."""
    m = re.search(r"\((Cancelada|Revogada|Superada|Alterada)\)\Z", secoes["Enunciado"])
    if m:
        return m[1]
    m = re.search(r"(CANCELAMENTO|REVOGAÇÃO|ALTERAÇÃO|MODIFICAÇÃO)\s+d[aeo]\s+(?:enunciado\s+da\s+)?súmula\s+(?:n[.ºo°]*\s*)?%s\b" % numero,
                  secoes.get("Observação", ""), re.I)
    return {"CANCELAMENTO": "Cancelada", "REVOGAÇÃO": "Revogada", None: ""}.get(m and m[1].upper(), "Alterada")


def documento_do_caderno(tribunal, numero, tipo, titulo, url, corpo, registro=None, baixado_em=None):
    """O verbete em seções. Do `registro` do CNJ, mais novo que o caderno, saem o enunciado do STJ e o cancelamento posterior."""
    secoes = secoes_do_caderno(tribunal, corpo, paragrafos_bnp(registro["tese"]) if registro and tribunal == "stj" else "")
    situacao = situacao_no_caderno(secoes, numero)
    if registro and not FORA_DE_VIGOR.match(situacao) and FORA_DE_VIGOR.match(registro["situacao"]):
        situacao = re.sub("o\\Z", "a", registro["situacao"]) + ", segundo o Banco Nacional de Precedentes do CNJ"
    cab = ["---", f"titulo: {yaml_str(titulo)}", f"tribunal: {yaml_str(tribunal.upper())}", f"tipo: {yaml_str(tipo)}",
           f"numero: {yaml_str(numero)}", f"data: {data_do_enunciado(corpo)}"]
    if situacao:
        cab.append(f"situacao: {yaml_str(situacao)}")
    cab += [f"revogada: {'true' if FORA_DE_VIGOR.match(situacao) else 'false'}", 'versao_texto: "caderno consolidado do tribunal"',
            f"fonte: {yaml_str(url)}", f"baixado_em: {baixado_em or dt.date.today().isoformat()}", "---", "", f"# {titulo}", ""]
    for nome, texto in secoes.items():
        if texto:
            cab += [f"## {nome}", "", texto, ""]
    return "\n".join(cab)


def data_do_enunciado(corpo):
    m = DATA_APROVACAO.search(corpo)
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else ""


def baixar_arquivo(url, destino, limite, formato, assinatura):
    """Baixa `url` em `destino`, se ainda não estiver lá e se a resposta começar pela `assinatura` do formato."""
    if os.path.exists(destino):
        return
    limite.esperar()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*",
                                               "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=300) as r:
        dados = r.read()
    if not dados.startswith(assinatura):
        raise RuntimeError(f"a resposta não é {formato} ({len(dados)} bytes): {url}")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    tmp = destino + ".tmp"
    with open(tmp, "wb") as f:
        f.write(dados)
    os.replace(tmp, destino)


def baixar_pdf(url, destino, limite):
    baixar_arquivo(url, destino, limite, "PDF", b"%PDF")


def texto_do_pdf(caminho):
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as t:
        saida = t.name
    try:
        subprocess.run(["pdftotext", "-layout", caminho, saida], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with open(saida, encoding="utf-8", errors="replace") as f:
            return f.read()
    finally:
        os.unlink(saida)


def texto_do_xml_com_tachados(xml, cor, faixa=(0.075, 0.91)):
    """Texto de um `pdftohtml -xml`, linha a linha, com `~~` em volta dos trechos impressos na cor `cor`.

    `pdftotext` devolve a redação tachada como texto comum; o XML do poppler informa a cor de cada trecho,
    e é por ela que a edição do STF distingue a redação revogada. `faixa` é a fração da altura da página
    que guarda o corpo: o que fica acima (cabeçalho corrido) ou abaixo (rodapé) sai.
    """
    cores, paginas = {}, []
    for pagina in re.split(r"<page ", xml)[1:]:
        cores.update({i: c.lower() for i, c in re.findall(r'<fontspec id="(\d+)"[^>]*color="(#[0-9a-fA-F]{6})"', pagina)})
        altura = int(re.search(r'height="(\d+)"', pagina).group(1))
        trechos = []
        for topo, esq, larg, alt, fonte, bruto in re.findall(
                r'<text top="(\d+)" left="(\d+)" width="(\d+)" height="(\d+)" font="(\d+)">(.*?)</text>', pagina, re.S):
            txt = html.unescape(re.sub(r"<[^>]+>", "", bruto)).replace("\xa0", " ")
            if txt.strip() and faixa[0] * altura <= int(topo) < faixa[1] * altura:
                trechos.append((int(topo), int(esq), int(larg), int(alt), cores.get(fonte) == cor, txt))
        trechos.sort()
        linhas = []  # [topo, altura, [trechos]]: trechos de uma mesma linha diferem poucos pontos no topo
        for t in trechos:
            if linhas and t[0] - linhas[-1][0] <= 5:
                linhas[-1][2].append(t)
            else:
                linhas.append([t[0], t[3], [t]])
        saida, anterior = [], None
        for topo, alt, da_linha in linhas:
            if anterior is not None and topo - anterior > 1.6 * alt:  # salto maior que a entrelinha: parágrafo novo
                saida.append("")
            anterior = topo
            partes, fim = [], None  # [tachado, texto, separador antes]: trechos vizinhos de mesma condição
            for _, esq, larg, _, tachado, txt in sorted(da_linha, key=lambda t: t[1]):
                # Na página, palavras distintas distam 3 pontos ou mais; pontuação colada dista até 1.
                sep = " " if fim is not None and (esq - fim > 1 or txt[0].isspace() or partes[-1][1][-1].isspace()) else ""
                if partes and partes[-1][0] == tachado:
                    partes[-1][1] += sep + txt
                else:
                    partes.append([tachado, txt, sep])
                fim = esq + larg
            saida.append("".join(sep + (f"~~{' '.join(txt.split())}~~" if tachado else " ".join(txt.split()))
                                 for tachado, txt, sep in partes))
        paginas.append("\n".join(saida))
    return "\n\n".join(paginas)


def texto_do_pdf_com_tachados(caminho, cor):
    xml = subprocess.run(["pdftohtml", "-xml", "-i", "-stdout", caminho], check=True,
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
    return texto_do_xml_com_tachados(xml, cor)


# O Livro de Súmulas, OJs e PNs do TST também sai em RTF, e nele a formatação diz o que cada parágrafo é: o título do verbete
# é negrito, o que foi cancelado é vermelho e a redação antiga é itálica. O PDF do mesmo livro mistura às frases o cabeçalho,
# a aba lateral e o número da página, e parte as palavras no fim da linha.
LIVRO_TST = "https://www.tst.jus.br/documents/d/guest/livrointernet-12-rtf"
EDICAO_DO_LIVRO_TST = "Livro de Súmulas, OJs e PNs do TST, edição de setembro de 2025"
# sigla do verbete: (pasta, prefixo do arquivo, tipo, molde do título, quantos o livro traz)
VERBETES_TST = {
    "SUM": ("sumulas", "sumula-", "Súmula", "Súmula nº {} do TST", 463),
    "PN": ("precedentes-normativos", "pn-", "Precedente Normativo", "Precedente Normativo nº {} do TST", 120),
    **{f"OJ-{orgao}": ("orientacoes-jurisprudenciais", f"oj-{orgao.lower().replace('/', '-')}-", "Orientação Jurisprudencial",
                       f"Orientação Jurisprudencial {orgao}-{{}} do TST", quantos)
       for orgao, quantos in (("TP/OE", 13), ("SDI1", 421), ("SDI1T", 79), ("SDI2", 158), ("SDC", 38))},
}
VERBETE_TST = re.compile("(%s)-(\\d+)" % "|".join(sorted(VERBETES_TST, key=len, reverse=True)))
VERMELHO = "#ff0000"


class LivroTST(HTMLParser):
    """Parágrafos do HTML que o textutil faz do livro: (estilo, [(texto, negrito, itálico, vermelho)])."""

    def __init__(self, pagina):
        super().__init__()
        self.estilos = dict(re.findall(r"\n\s*(\S+) \{([^}]*)\}", pagina.partition("</style>")[0]))
        self.paragrafos, self.abertas = [], []
        self.feed(pagina)

    def handle_starttag(self, tag, attrs):
        estilo = self.estilos.get(f"{tag}.{dict(attrs).get('class')}", "")
        if tag == "p":
            self.paragrafos.append((estilo, []))
        if tag in ("p", "span", "b", "i"):
            self.abertas.append((tag, estilo))

    def handle_endtag(self, tag):
        if tag in ("p", "span", "b", "i"):
            self.abertas.pop()

    def handle_data(self, texto):
        tags = [t for t, _ in self.abertas]
        if "p" in tags:
            estilos = " ".join(e for _, e in self.abertas)
            cores = re.findall(r"(?<!-)color: (#\w+)", estilos)
            texto = texto.upper() if "line-through" in estilos else texto  # ver html_do_livro_tst
            self.paragrafos[-1][1].append((texto.replace("\xa0", " "), "b" in tags, "i" in tags, cores[-1:] == [VERMELHO]))


def paragrafo_tst(trechos, marcar_cancelado=False):
    """Texto do parágrafo em Markdown; com `marcar_cancelado`, o trecho em vermelho sai entre `~~`."""
    texto, dentro = "", False
    for t, _negrito, _italico, vermelho in trechos:
        if marcar_cancelado and vermelho != dentro and re.search(r"\w", t):
            texto, dentro = texto + ("\ue001" if dentro else "\ue000"), vermelho
        texto += re.sub(r"([\\*_`~\[\]<>])", r"\\\1", t)
    texto = " ".join((texto + ("\ue001" if dentro else "")).split())
    return re.sub("\ue000( ?)(.*?)( ?)\ue001", r"\1~~\2~~\3", texto)


def verbetes_tst(pagina):
    """(sigla, número, cancelado, título, corpo em Markdown) de cada verbete, na ordem do livro."""
    verbetes, rosto = [], True
    for estilo, trechos in LivroTST(pagina).paragrafos:
        texto = paragrafo_tst(trechos)
        if not texto:
            continue
        negrito = next(t[1] for t in trechos if t[0].strip())
        inicio = VERBETE_TST.match(texto) if negrito else None
        rosto = not inicio and (rosto or "font: 24" in estilo)  # a folha de rosto de cada parte, até o primeiro verbete dela
        if rosto and verbetes and texto == "Índice Remissivo":
            break
        if inicio:
            cancelado = next(t[3] for t in trechos if t[0].strip())
            titulo = f"{inicio[0]} {texto[inicio.end():].lstrip()}"  # o livro cola "SUM-228ADICIONAL"
            verbetes.append((inicio[1], inicio[2], cancelado, titulo, [f"**{titulo}**"]))
        elif not rosto:
            _s, _n, cancelado, _t, blocos = verbetes[-1]
            if negrito and re.match(r"IRR-\d+\b", texto):  # a tese de recurso repetitivo que reafirma o verbete
                blocos.append(f"**{texto}**")
            elif re.fullmatch(r"(Histórico|Legislação) ?[:.]?", texto):
                blocos.append("## " + texto.rstrip(" :."))
            else:
                italico = sum(len(t) if i else -len(t) for t, _n, i, _v in trechos) > 0  # a redação antiga
                texto = paragrafo_tst(trechos, not cancelado)
                blocos.append(f"*{texto}*" if italico else texto)
    return [(s, n, c, t, "\n\n".join(b)) for s, n, c, t, b in verbetes]


def data_do_verbete_tst(titulo):
    """Data de publicação da redação em vigor, ou do cancelamento: a que vem depois da última resolução citada no título."""
    depois = titulo[titulo.rfind("Res. "):] if "Res. " in titulo else ""
    for trecho in (depois, *re.findall(r"\b(?:DEJT|DJ|[Ii]nserid[ao] em)\b.*", titulo), titulo):
        m = re.search(r"\b(\d{2})[./](\d{2})[./](\d{4})\b", trecho)
        if m:
            return f"{m[3]}-{m[2]}-{m[1]}"
    return ""


def html_do_livro_tst(rtf):
    """HTML do livro pelo textutil, que descarta a letra "todas em maiúsculas"; como tachado, que o livro não usa, ela chega."""
    with tempfile.TemporaryDirectory() as pasta:
        copia = os.path.join(pasta, "livro.rtf")
        with open(copia, "wb") as f:
            f.write(re.sub(rb"\\caps(?![a-z])", rb"\\strike", rtf))
        r = subprocess.run(comando_textutil("-convert", "html", "-stdout", copia), capture_output=True, check=True, timeout=300)
    return r.stdout.decode("utf-8")


def tst_livro(limite, refazer=False):
    """Súmulas, orientações jurisprudenciais e precedentes normativos do TST, um arquivo por verbete do livro."""
    fonte = os.path.join(RAIZ, "_fonte", "tst", "livrointernet-12.rtf")
    baixar_arquivo(LIVRO_TST, fonte, limite, "RTF", b"{\\rtf")
    with open(fonte, "rb") as f:
        rtf = f.read()
    verbetes = verbetes_tst(html_do_livro_tst(rtf))
    for sigla, (*_, quantos) in VERBETES_TST.items():
        if [int(v[1]) for v in verbetes if v[0] == sigla] != list(range(1, quantos + 1)):
            raise RuntimeError(f"livro do TST: a sequência {sigla} não vai de 1 a {quantos}")
    cont, sha = {"ok": 0, "pulado": 0}, hashlib.sha256(rtf).hexdigest()
    for sigla, numero, cancelado, titulo, corpo in verbetes:
        pasta, prefixo, tipo, molde, _ = VERBETES_TST[sigla]
        md = os.path.join(RAIZ, "tst", pasta, f"{prefixo}{numero}.md")
        if os.path.exists(md) and not refazer:
            cont["pulado"] += 1
            continue
        nome = molde.format(numero)
        cab = ["---", f"titulo: {yaml_str(nome)}", 'tribunal: "TST"', f"tipo: {yaml_str(tipo)}",
               f"numero: {yaml_str((sigla[3:] + '-' if sigla.startswith('OJ-') else '') + numero)}",
               f"data: {data_do_verbete_tst(titulo)}".rstrip(), f"revogada: {'true' if cancelado else 'false'}",
               f"versao_texto: {yaml_str(EDICAO_DO_LIVRO_TST)}", f"fonte: {yaml_str(LIVRO_TST)}",
               f'sha256_fonte: "{sha}"', f"baixado_em: {dt.date.today().isoformat()}", "---", ""]
        os.makedirs(os.path.dirname(md), exist_ok=True)
        with open(md + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(cab) + f"# {nome}\n\n{corpo}\n")
        os.replace(md + ".tmp", md)
        cont["ok"] += 1
    return cont


# ------------------------------------------------------- Banco Nacional de Precedentes, do CNJ
#
# Reúne os precedentes qualificados dos tribunais superiores e dos regionais e estaduais que os cadastram. A listagem
# devolve um registro por precedente; o relator, as ementas e os acórdãos dos temas e incidentes saem de outro endereço,
# um pedido por precedente. O número do processo, a suspensão e o resto do registro ficam no JSON do fim do documento.

BNP = "https://pangeabnp.pdpj.jus.br/api/v1/"
PAGINA_BNP = "https://pangeabnp.pdpj.jus.br/pesquisa?orgao={}&tipo={}&nr={}"  # o link que o botão de copiar do portal dá

# espécie no CNJ → pasta, prefixo do arquivo, tipo e molde do título. Ficam de fora a controvérsia e a nota técnica, que
# não firmam tese, e a suspensão nacional em IRDR, que é andamento.
ESPECIES_BNP = {
    "SV": ("sumulas-vinculantes", "sumula-vinculante", "Súmula vinculante", "Súmula vinculante nº {}"),
    "RG": ("repercussao-geral", "tema", "Tema de repercussão geral", "Tema de repercussão geral nº {}"),
    "ADI": ("controle-concentrado", "adi", "ADI", "ADI nº {}"),
    "ADPF": ("controle-concentrado", "adpf", "ADPF", "ADPF nº {}"),
    "ADC": ("controle-concentrado", "adc", "ADC", "ADC nº {}"),
    "ADO": ("controle-concentrado", "ado", "ADO", "ADO nº {}"),
    "PUIL": ("uniformizacao", "puil", "PUIL", "Tema nº {}"),
    "IRR": ("repetitivos", "tema", "Tema repetitivo", "Tema repetitivo nº {}"),
    "IRDR": ("irdr", "irdr", "IRDR", "IRDR nº {}"),
    "IAC": ("assuncao-de-competencia", "iac", "IAC", "IAC nº {}"),
    "SUM": ("sumulas", "sumula", "Súmula", "Súmula nº {}"),
    "OJ": ("orientacoes-jurisprudenciais", "oj", "Orientação jurisprudencial", "Orientação jurisprudencial nº {}"),
}
ENUNCIADOS_BNP = "SV", "SUM", "OJ"  # um enunciado só, sem questão submetida nem tese firmada
ACOES_BNP = "ADI", "ADPF", "ADC", "ADO"
COM_ACORDAO_BNP = "IRR", "IRDR", "IAC"
TEXTOS_BNP = "questao", "tese", "textoEmenta", "textoDecisao", "textoAtoImpugnado"
LIMITE_DO_ACORDAO_BNP = 4000  # caracteres: o CNJ corta aí as ementas e os acórdãos
SITUACOES_BNP = {"APROVADO": "Aprovado", "ALTERADO": "Alterado", "PUBLICACAO_SUSPENSA": "Publicação suspensa",
                 "ADMITIDO_POSSIVEL_REVISAO_TESE": "Admitido - possível revisão de tese"}
FORA_DE_VIGOR = re.compile("Cancelad|Revogad|Superad")
ASPAS_DO_TJPR = str.maketrans("\u035a\u035b\u035e\u035f", "“”“”")  # as que o PDF das súmulas dele troca por acentos
QUEBRA_HTML = re.compile(r"(?i)<br\s*/?>|</?(?:p|div|li|ul|ol|tr|table|h\d)\b[^<>]*>")
ITEM_DE_LISTA = re.compile(r"(?:\d{1,2}|[a-z]|[ivx]{1,5}|[IVX]{1,5})\s?[).–-]")
CONTROLE_C1 = re.compile("[\x7f-\x9f]")  # aspas e travessão do Windows-1252: no registro cru, escritos como o JSON os escapa
SEM_TEXTO = re.compile(r"\.?|[-_*–—= ]+")  # a linha vazia, a de traços e o "." com que o TJMG preenche o campo sem texto
FRASE_ABERTA = re.compile(r"(?i)(?:,|\b(?:[aeo]|as|os|à|ao|às|aos|ou|d[aeo]s?|em|n[ao]s?|por|para|com|que|se|sem|sob|sobre|arts?|nº|lei))\Z")
ENDERECO = re.compile(r"(https?://[^\s<>()\"'“”]+[^\s<>()\"'“”.,;:])")


def pedir_bnp(caminho, limite, filtro=None):
    """A resposta do CNJ, que de vez em quando é um 502 e na tentativa seguinte vem."""
    for tentativa in range(4):
        limite.esperar()
        req = urllib.request.Request(BNP + caminho, data=filtro and json.dumps({"filtro": filtro}).encode(),
                                     headers={"Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except OSError as e:
            if tentativa == 3 or getattr(e, "code", 500) < 500:
                raise
            time.sleep(10 * (tentativa + 1))


def cache_bnp(nome, atualizar, pedir):
    """O arquivo do cache ou, na falta dele e com `atualizar`, a resposta nova; a que sai fica nas capturas."""
    caminho = os.path.join(RAIZ, "_fonte", "bnp", nome)
    if atualizar or not os.path.exists(caminho):
        bruto = pedir()
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        if os.path.exists(caminho):
            with open(caminho, "rb") as f:
                captura = os.path.join(RAIZ, "_fonte", "bnp-capturas", hashlib.sha256(f.read()).hexdigest() + ".json")
            os.makedirs(os.path.dirname(captura), exist_ok=True)
            os.replace(caminho, captura)
        with open(caminho + ".tmp", "wb") as f:
            f.write(bruto)
        os.replace(caminho + ".tmp", caminho)
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def tribunais_bnp(limite, atualizar=False):
    """{sigla: espécies} dos tribunais que cadastram precedente que o acervo guarda; os eleitorais e militares, nenhum."""
    dados = cache_bnp("parametros.json", atualizar, lambda: pedir_bnp("parametros", limite))
    grupos = {g["id"]: [e for e in ESPECIES_BNP if e in g["especies"]] for g in dados["gruposEspecies"]}
    return {o["sigla"]: grupos[o["grupoEspecies"]] for o in dados["orgaos"] if grupos[o["grupoEspecies"]]}


def registros_bnp(limite, orgao, especies, atualizar=False):
    """Os registros dessas espécies num tribunal."""
    registros, pagina = {}, 1
    while True:
        filtro = {"buscaGeral": "", "todasPalavras": "", "quaisquerPalavras": "", "semPalavras": "", "trechoExato": "",
                  "atualizacaoDesde": "", "atualizacaoAte": "", "cancelados": True, "ordenacao": "Text", "nr": "",
                  "pagina": pagina, "tamanhoPagina": 50, "orgaos": [orgao], "tipos": list(especies)}
        dados = cache_bnp(f"{orgao}-{'-'.join(especies)}/pagina-{pagina}.json".lower(), atualizar,
                          lambda: pedir_bnp("precedentes", limite, filtro))
        if not isinstance(dados.get("resultados"), list) or "total" not in dados:
            raise RuntimeError("BNP sem esquema de resultados esperado")
        for r in dados["resultados"]:
            if r["orgao"] != orgao or r["tipo"] not in especies:
                raise RuntimeError("BNP retornou registro fora do filtro")
            if r["id"] in registros:
                raise RuntimeError("BNP repetiu registro entre páginas")
            if not str(r["nr"]).isdigit():
                raise RuntimeError(f"BNP sem número válido em {r['id']}")
            registros[r["id"]] = r
        if len(registros) >= int(dados["total"]):
            return list(registros.values())
        if not dados["resultados"]:
            raise RuntimeError("BNP encerrou paginação antes do total informado")
        pagina += 1


def decisoes_bnp(limite, registro):
    """{"relator", "textos": [{"tipo", "texto"}]} do precedente; o cache vale enquanto o registro tem a mesma data."""
    data = "-".join(reversed((registro.get("ultimaAtualizacao") or "sem/data").split("/")))
    resposta = cache_bnp(f"decisoes/{registro['id']}-{data}.json", False,
                         lambda: pedir_bnp(f"precedentes/{registro['id']}/decisoes", limite))
    if not isinstance(resposta.get("textos"), list):
        raise RuntimeError(f"BNP sem as decisões de {registro['id']}")
    return resposta


def escapar_md(texto):
    texto = re.sub(r"[\\`*<>\[\]]", r"\\\g<0>", texto)
    return re.sub(r"\A(\d+)([.)])(?=\s|\Z)", r"\1\\\2", re.sub(r"\A#", r"\\#", texto))


def paragrafos_bnp(valor):
    """O campo de texto em parágrafos Markdown, com a frase inteira onde o tribunal quebrou a linha no meio dela."""
    texto = re.sub(r"</?[a-zA-Z][^<>]*>", "", QUEBRA_HTML.sub("\n", (valor or "").replace("\\r\\n", "\n")))
    texto = windows1252.ler(html.unescape(texto).translate(ASPAS_DO_TJPR))
    linhas = []
    for linha in caracteres_invisiveis.limpar(texto).split("\n"):
        linha = " ".join(linha.split())
        if SEM_TEXTO.fullmatch(linha):
            continue
        if linhas and not ITEM_DE_LISTA.match(linha) and (linha[0].islower() or FRASE_ABERTA.search(linhas[-1])):
            linhas[-1] = unir(linhas[-1], linha)
        else:
            linhas.append(linha)
    if len(linhas) == 1 and re.fullmatch(r"(?i)n[ãa]o informad[oa]\.?", linhas[0]):
        return ""
    if len(linhas) == 1 and ENDERECO.fullmatch(linhas[0]):
        return f"[Inteiro teor]({linhas[0]})"
    return "\n\n".join("".join(f"<{p}>" if k % 2 else escapar_md(p) for k, p in enumerate(ENDERECO.split(l))) for l in linhas)


def data_bnp(registro):
    """"14/02/1996" como 19960214, para ordenar."""
    m = re.match(r"(\d\d)/(\d\d)/(\d{4})", registro.get("ultimaAtualizacao") or "")
    return int(m[3] + m[2] + m[1]) if m else 0


def versoes_bnp(registro, documento=""):
    """O registro de hoje e os que o documento já tem com outro texto, do mais novo para o mais velho.

    A listagem só dá uma decisão de cada ação do STF, com a data dela, e um dia é a cautelar, no outro o mérito ou os
    embargos: o documento junta todas. O `highlight` só destaca os termos da busca. O `historico` fica de fora porque
    já veio trocado, o mesmo em todos os registros, e em parte dos tribunais repete a mesma situação dia após dia.
    """
    versoes, textos = [], []
    for r in [registro, *map(json.loads, re.findall(r"```json\n(.*?)\n```", documento, re.S))]:
        texto = [" ".join((r.get(c) or "").split()) for c in TEXTOS_BNP]
        if texto not in textos:
            textos.append(texto)
            versoes.append({k: v for k, v in r.items() if k not in ("highlight", "historico")})
    return sorted(versoes, key=data_bnp, reverse=True)


def documento_bnp(especie, tribunal, versoes, decisoes):
    registro, numero = versoes[0], str(versoes[0]["nr"])
    _pasta, _prefixo, tipo, molde = ESPECIES_BNP[especie]
    titulo = f"{molde.format(numero)} {'da' if tribunal == 'TNU' else 'do'} {tribunal}"
    situacao = SITUACOES_BNP.get(registro.get("situacao"), registro.get("situacao") or "")
    cab = ["---", f"titulo: {yaml_str(titulo)}", f"tribunal: {yaml_str(tribunal)}", f"tipo: {yaml_str(tipo)}",
           f"numero: {yaml_str(numero)}", "data:"]
    if situacao:
        cab.append(f"situacao: {yaml_str(situacao)}")
    if especie in ENUNCIADOS_BNP:
        cab.append(f"revogada: {'true' if FORA_DE_VIGOR.match(situacao) else 'false'}")
    if decisoes.get("relator"):
        cab.append(f"relator: {yaml_str(' '.join(decisoes['relator'].split()))}")
    cab += [f"id_bnp: {yaml_str(registro['id'])}", f"atualizacao_fonte: {yaml_str(registro.get('ultimaAtualizacao') or '')}",
            'versao_texto: "Banco Nacional de Precedentes do CNJ"',
            f"fonte: {yaml_str(PAGINA_BNP.format(registro['orgao'].lower(), registro['tipo'], numero))}",
            f"baixado_em: {dt.date.today().isoformat()}", "---", "", f"# {titulo}", ""]
    questao, tese = paragrafos_bnp(registro.get("questao")), paragrafos_bnp(registro.get("tese"))
    if especie in ENUNCIADOS_BNP:  # o STF põe o dele no campo da questão, e os outros tribunais, no da tese
        secoes = [("Enunciado", questao or tese)]
    else:
        secoes = [("Questão", questao), ("Tese", tese), ("Situação", situacao)]
    for t in decisoes.get("textos") or []:
        bruto = t.get("texto") or ""
        texto = paragrafos_bnp(bruto)
        if any(texto == outro for _nome, outro in secoes):  # a decisão, a ementa e o acórdão com o mesmo link
            continue
        if len(bruto) >= LIMITE_DO_ACORDAO_BNP - 10:
            texto += "\n\n> O texto termina aqui na fonte, que o corta em 4.000 caracteres."
        secoes.append((t["tipo"].capitalize(), texto))
    for nome, texto in secoes:
        if texto:
            cab += [f"## {nome}", "", texto, ""]
    for k, versao in enumerate(versoes):
        nome = "Registro original do CNJ" if not k else (
            "Outra decisão, no registro do CNJ" if especie in ACOES_BNP else "Registro anterior do CNJ")
        registro_cru = CONTROLE_C1.sub(lambda c: f"\\u{ord(c[0]):04x}", json.dumps(versao, ensure_ascii=False, indent=2))
        cab += [f"## {nome}", "", "```json", registro_cru, "```", ""]
    return "\n".join(cab)


def bnp(limite, orgao, especies, atualizar=False):
    """Um arquivo por precedente do tribunal; o que o acervo já tem da página do próprio tribunal fica como está."""
    tribunal = "TJDFT" if orgao == "TJDF" else re.sub(r"0(?=\d)", "", orgao)
    cont = {"ok": 0, "pulado": 0}
    for registro in registros_bnp(limite, orgao, especies, atualizar):
        especie = registro["tipo"]
        if especie == "SV" and orgao != "STF":  # o TRT18 cadastrou como vinculantes duas súmulas dele
            especie = "SUM"
        pasta, prefixo = ESPECIES_BNP[especie][:2]
        pasta = os.path.join("outros-tribunais", "stm") if orgao == "STM" else os.path.join(tribunal.lower(), pasta)
        destino = os.path.join(RAIZ, pasta, f"{prefixo}-{registro['nr']}.md")
        anterior = ""
        if os.path.exists(destino):
            with open(destino, encoding="utf-8") as f:
                anterior = f.read()
        decisoes = {}
        if especie in COM_ACORDAO_BNP or especie == "PUIL" and registro.get("possuiDecisoes"):
            try:
                decisoes = decisoes_bnp(limite, registro)
            except Exception as e:  # fica para a próxima rodada, sem perder o acórdão que o documento já tem
                registrar_falha(f"bnp/{registro['id']}", e, f"{BNP}precedentes/{registro['id']}/decisoes")
                continue
        novo = documento_bnp(especie, tribunal, versoes_bnp(registro, anterior), decisoes)
        coleta = re.compile("(?m)^baixado_em: .*$")
        if anterior and ("\nid_bnp: " not in anterior or coleta.sub("", novo) == coleta.sub("", anterior)):
            cont["pulado"] += 1
            continue
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write(novo)
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print(f"bnp/{tribunal}:", cont, flush=True)
    return cont


def tnu_sumulas(limite, refazer=False):
    url = "https://www.cjf.jus.br/cjf/corregedoria-da-justica-federal/turma-nacional-de-uniformizacao/publicacoes-1/comentarios-as-sumulas-da-turma-nacional-de-uniformizacao.pdf"
    pdf = os.path.join(RAIZ, "_fonte", "tnu", "sumulas-edicao-2016.pdf")
    baixar_pdf(url, pdf, limite)
    texto = texto_do_pdf(pdf)
    # A seção inicial contém os enunciados; os comentários autorais ficam fora do acervo.
    secao = texto.split("SÚMULAS DA TNU", 1)[1].split("COMENTÁRIOS ÀS SÚMULAS", 1)[0]
    secao = re.sub(r"\f[ \t]*\d+[ \t]*\n", "\n", secao)
    itens = list(re.finditer(r"(?m)^Súmula (\d+)\s*$", secao))
    if [int(m.group(1)) for m in itens] != list(range(1, 84)):
        raise RuntimeError("seção histórica TNU não contém exatamente os enunciados 1 a 83")
    cont = {"ok": 0, "pulado": 0}
    for i, m in enumerate(itens):
        numero = m.group(1)
        corpo = limpar(secao[m.end():itens[i + 1].start() if i + 1 < len(itens) else len(secao)])
        destino = os.path.join(RAIZ, "tnu", "sumulas", f"sumula-{numero}.md")
        if os.path.exists(destino) and not refazer:
            cont["pulado"] += 1
            continue
        titulo = f"Súmula nº {numero} da TNU"
        cab = ["---", f"titulo: {yaml_str(titulo)}", 'tribunal: "TNU"', 'tipo: "Súmula"',
               f"numero: {yaml_str(numero)}", 'data:',
               'versao_texto: "enunciado reproduzido na edição histórica CJF de 2016"',
               'situacao: "situação atual não verificada; texto histórico de 2016"',
               f"fonte: {yaml_str(url)}", f"baixado_em: {dt.date.today().isoformat()}"]
        if re.search(r"[Cc]ancelad[ao]", corpo):
            cab.append('revogada: true')
        cab.extend(["---", "", f"# {titulo}", "", corpo, ""])
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(cab))
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print("tnu/sumulas (edição 2016):", cont, flush=True)
    return cont


def tnu_sumulas_complementares(limite, refazer=False):
    pasta = os.path.join(RAIZ, "_fonte", "tnu")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "tnu-sumulas-manual2026.json"), encoding="utf-8") as f:
        dados = json.load(f)
    pdf = os.path.join(pasta, "manual-admissibilidade-recursal.pdf")
    baixar_pdf(dados["fonte"], pdf, limite)
    with open(pdf, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != dados["sha256"]:
            raise RuntimeError("PDF CJF mudou; transcrição manual precisa ser novamente conferida")
    if [n["numero"] for n in dados["sumulas"]] != list(range(84, 90)):
        raise RuntimeError("complemento TNU sem sequência 84–89")
    cont = {"ok": 0, "pulado": 0}
    for n in dados["sumulas"]:
        destino = os.path.join(RAIZ, "tnu", "sumulas", f"sumula-{n['numero']}.md")
        if os.path.exists(destino) and not refazer:
            cont["pulado"] += 1
            continue
        titulo = f"Súmula nº {n['numero']} da TNU"
        meta = {"titulo": titulo, "tribunal": "TNU", "tipo": "Súmula", "numero": str(n["numero"]),
                "data": n.get("data", ""), "data_publicacao": n["data_publicacao"],
                "versao_texto": "enunciado no Manual de Admissibilidade Recursal TNU, 11ª edição, junho de 2026",
                "fonte": dados["fonte"], "pagina_pdf": str(n["pagina_pdf"]),
                "baixado_em": dt.date.today().isoformat()}
        if n.get("data_cancelamento"):
            meta["data_cancelamento"] = n["data_cancelamento"]
        cab = ["---"] + [f"{k}: {yaml_str(v)}" for k, v in meta.items()]
        if n.get("data_cancelamento"):
            cab.append("revogada: true")
        cab.extend(["---", "", f"# {titulo}", "", n["texto"], ""])
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(cab))
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print("tnu/sumulas (complemento 2026):", cont, flush=True)
    return cont


# STJ e TSE: os portais oficiais recusam este coletor (HTTP 404 e 403 em 13/11/2026) ou respondem
# com casca JS/WAF, e ele não contorna. Ficam de fora até haver PDF direto (HTTP 200 e corpo `%PDF`).
REGIMENTOS = [
    ("tst", "Tribunal Superior do Trabalho", "2017-11-20",
     "https://juslaboris.tst.jus.br/bitstream/handle/20.500.12178/116169/2017_ra1937_ri_tst_livro_vigente.pdf?sequence=22&isAllowed=y",
     "Última alteração: Emenda Regimental n. 11, de 20 de maio de 2026."),
    ("tcu", "Tribunal de Contas da União", "2011-11-30",
     "https://portal.tcu.gov.br/uploads/RITCU_2025_a6a18744fc.pdf", "Edição consolidada de 2025."),
    ("stm", "Superior Tribunal Militar", "2020-02-12",
     "https://dspace.stm.jus.br/xmlui/bitstream/handle/123456789/197174/Regimento_Interno_5__Ed._v6_PDFA.pdf?sequence=5&isAllowed=y",
     "5ª ed. 2025, compilado até a Emenda Regimental n. 4/2025."),
    # A data é a da publicação no Diário da Justiça, a que a própria edição registra.
    ("stf", "Supremo Tribunal Federal", "1980-10-27",
     "https://www.stf.jus.br/arquivo/cms/legislacaoRegimentoInterno/anexo/RISTF.pdf",
     "Edição de 2023, atualizada até a Emenda Regimental n. 58/2022; emendas posteriores não constam."),
]


# Edições que imprimem a redação revogada tachada: a cor do texto tachado, para marcá-lo com `~~`.
TACHADO_POR_COR = {"stf": "#7b7879"}


def regimentos(limite, refazer=False):
    cont = {"ok": 0, "pulado": 0}
    for slug, nome, data, url, versao in REGIMENTOS:
        destino = os.path.join(RAIZ, "regimentos", f"regimento-{slug}.md")
        if os.path.exists(destino) and not refazer:
            cont["pulado"] += 1
            continue
        try:
            pdf = os.path.join(RAIZ, "_fonte", "regimentos", f"regimento-{slug}.pdf")
            baixar_pdf(url, pdf, limite)
            cor = TACHADO_POR_COR.get(slug)
            corpo = limpar(texto_do_pdf_com_tachados(pdf, cor) if cor else texto_do_pdf(pdf))
            if len(corpo) < 10000 or "REGIMENTO" not in corpo.upper():
                raise RuntimeError("PDF sem regimento completo reconhecível")
            titulo = f"Regimento Interno do {nome}"
            cab = ["---", f"titulo: {yaml_str(titulo)}", f"tribunal: {yaml_str(slug.upper())}",
                   'tipo: "Regimento interno"', 'numero: ""', f"data: {data}", 'revogada: false',
                   f"versao_texto: {yaml_str(versao)}", f"fonte: {yaml_str(url)}",
                   f"baixado_em: {dt.date.today().isoformat()}", "---", "", f"# {titulo}", "", corpo, ""]
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino + ".tmp", "w", encoding="utf-8") as f:
                f.write("\n".join(cab))
            os.replace(destino + ".tmp", destino)
            cont["ok"] += 1
        except Exception as e:
            registrar_falha(f"regimento/{slug}", e, url)
    print("regimentos:", cont, flush=True)
    return cont


def stm_sumulas(limite, refazer=False):
    base = "https://dspace.stm.jus.br"
    links = {}
    for offset in (0,):
        url = base + "/handle/123456789/247/browse?type=title"
        indice = os.path.join(RAIZ, "_fonte", "stm", "indice.html")
        if os.path.exists(indice) and not refazer:
            with open(indice, encoding="utf-8") as f:
                pagina = f.read()
        else:
            limite.esperar()
            with urllib.request.urlopen(url, timeout=90) as r:
                pagina = r.read().decode("utf-8", errors="replace")
            os.makedirs(os.path.dirname(indice), exist_ok=True)
            with open(indice, "w", encoding="utf-8") as f:
                f.write(pagina)
        for href in re.findall(r'href="([^"]*bitstream[^"]+)"', pagina):
            href = html.unescape(href)
            nome = urllib.parse.unquote(href)
            m = re.search(r"Súmula\s+n[°º]\s*(\d+)", nome, re.I)
            if m:
                links[m.group(1)] = base + href
    if not links:
        raise RuntimeError("coleção STM sem PDFs de súmulas")
    cont = {"ok": 0, "pulado": 0}
    for numero, url in links.items():
        destino = os.path.join(RAIZ, "outros-tribunais", "stm", f"sumula-{numero}.md")
        if os.path.exists(destino) and not refazer:
            cont["pulado"] += 1
            continue
        pdf = os.path.join(RAIZ, "_fonte", "stm", f"sumula-{numero}.pdf")
        try:
            baixar_pdf(url, pdf, limite)
        except Exception as e:
            registrar_falha(f"stm/sumula-{numero}", e, url)
            continue
        corpo = limpar(texto_do_pdf(pdf))
        if len(corpo) < 50:
            raise RuntimeError(f"PDF STM {numero} sem texto suficiente")
        cancelada = bool(re.search(r"S[ÚU]MULA[^\n]*Cancelada", corpo, re.I))
        titulo = f"Súmula nº {numero} do STM"
        cab = ["---", f"titulo: {yaml_str(titulo)}", 'tribunal: "STM"', 'tipo: "Súmula"',
               f"numero: {yaml_str(numero)}", "data:",
               f"revogada: {'true' if cancelada else 'false'}",
               'versao_texto: "publicação do tribunal"', f"fonte: {yaml_str(url)}",
               f"baixado_em: {dt.date.today().isoformat()}", "---", "", f"# {titulo}", "", corpo, ""]
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(cab))
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print("outros-tribunais/stm:", cont, flush=True)
    return cont


def tcu_sumulas(limite, refazer=False):
    url = "https://sites.tcu.gov.br/dados-abertos/jurisprudencia/arquivos/sumula/sumula.csv"
    cache = os.path.join(RAIZ, "_fonte", "tcu", "sumula.csv")
    if not os.path.exists(cache) or refazer:
        limite.esperar()
        with urllib.request.urlopen(url, timeout=120) as r:
            dados = r.read()
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache + ".tmp", "wb") as f:
            f.write(dados)
        os.replace(cache + ".tmp", cache)
    with open(cache, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f, delimiter="|"))
    if not linhas or "ENUNCIADO" not in linhas[0]:
        raise RuntimeError("CSV de súmulas do TCU sem esquema esperado")
    grupos = {}
    for linha in linhas:
        if not linha["NUMERO"].isdigit():
            raise RuntimeError("Súmula TCU sem número válido")
        grupos.setdefault(linha["NUMERO"], []).append(linha)
    cont = {"ok": 0, "pulado": 0}
    for numero, historico in grupos.items():
        destino = os.path.join(RAIZ, "outros-tribunais", "tcu", f"sumula-{numero}.md")
        if os.path.exists(destino) and not refazer:
            cont["pulado"] += 1
            continue
        historico.sort(key=lambda r: dt.datetime.strptime(r["DATASESSAOFORMATADA"], "%d/%m/%Y"), reverse=True)
        atual = historico[0]
        data = dt.datetime.strptime(atual["DATASESSAOFORMATADA"], "%d/%m/%Y").date().isoformat()
        titulo = f"Súmula nº {numero} do TCU"
        cab = ["---", f"titulo: {yaml_str(titulo)}", 'tribunal: "TCU"', 'tipo: "Súmula"',
               f"numero: {yaml_str(numero)}", f"data: {data}",
               f"revogada: {'true' if atual['VIGENTE'] == 'false' else 'false'}",
               'versao_texto: "dados abertos do tribunal"', f"fonte: {yaml_str(url)}",
               f"baixado_em: {dt.date.today().isoformat()}", "---", "", f"# {titulo}", ""]
        for registro in historico:
            cab.extend(["## Registro " + registro["KEY"], ""])
            for campo, valor in registro.items():
                if valor:
                    valor = re.sub(r"</(?:p|div|li)>|<br\s*/?>", "\n\n", valor, flags=re.I)
                    valor = html.unescape(re.sub(r"<[^>]+>", "", valor)).strip()
                    cab.extend([f"### {campo}", "", valor, ""])
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write("\n".join(cab))
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print("outros-tribunais/tcu:", cont, flush=True)
    return cont


# tipo no conjunto de dados → pasta, prefixo do arquivo, tipo e molde do título. A controvérsia ainda não é precedente, e a
# suspensão nacional em IRDR (SIRDR) é andamento.
PRECEDENTES_STJ = {
    "Tema": ("repetitivos", "tema", "Tema repetitivo", "Tema repetitivo nº {} do STJ"),
    "Relevância": ("relevancia", "tema", "Tema de relevância", "Tema de relevância nº {} do STJ"),
    "IAC": ("assuncao-de-competencia", "iac", "IAC", "IAC nº {} do STJ"),
    "PUIL": ("uniformizacao", "puil", "PUIL", "PUIL nº {} do STJ"),
}
SEM_TESE_STJ = "Controvérsia", "SIRDR"
PRIMEIRO_TEMA_DE_RELEVANCIA = 1475


def tipo_do_precedente_stj(linha):
    """O tipo do registro. O regime da relevância da questão federal (Lei 15.484/2026), que segue a numeração dos temas
    repetitivos a partir do 1475, veio sem tipo na fonte, e com ele dois temas repetitivos julgados na mesma época."""
    if linha["tipoPrecedente"]:
        return linha["tipoPrecedente"]
    return "Relevância" if int(linha["numeroPrecedente"]) >= PRIMEIRO_TEMA_DE_RELEVANCIA else "Tema"


def stj_precedentes(limite, refazer=False):
    """Temas, IACs e PUILs do conjunto oficial CKAN; inclui a situação para distinguir teses e afetações."""
    catalogo = "https://dadosabertos.web.stj.jus.br/api/3/action/package_show?id=precedentes-qualificados"
    cache = os.path.join(RAIZ, "_fonte", "stj", "Temas.csv")
    meta = cache + ".json"
    if not os.path.exists(cache) or refazer:
        limite.esperar()
        with urllib.request.urlopen(catalogo, timeout=90) as r:
            pacote = json.load(r)
        # o conjunto guarda versões antigas com o mesmo nome
        recurso = max((r for r in pacote["result"]["resources"] if r["name"].lower() == "temas.csv"), key=lambda r: r["last_modified"] or "")
        limite.esperar()
        with urllib.request.urlopen(recurso["url"], timeout=120) as r:
            dados = r.read()
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache + ".tmp", "wb") as f:
            f.write(dados)
        os.replace(cache + ".tmp", cache)
        with open(meta, "w", encoding="utf-8") as f:
            json.dump(recurso, f, ensure_ascii=False)
    with open(meta, encoding="utf-8") as f:
        recurso = json.load(f)
    with open(cache, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f))
    if not linhas or "tipoPrecedente" not in linhas[0]:
        raise RuntimeError("CSV de temas sem esquema esperado")
    cont = {"ok": 0, "pulado": 0}
    grupos = {}
    for linha in linhas:
        tipo = tipo_do_precedente_stj(linha)
        if tipo in SEM_TESE_STJ:
            continue
        if tipo not in PRECEDENTES_STJ or not linha["numeroPrecedente"].isdigit():
            raise RuntimeError(f"precedente do STJ de tipo novo ou sem número: {tipo} {linha['numeroPrecedente']}")
        grupos.setdefault((tipo, linha["numeroPrecedente"]), []).append(linha)
    for (especie, numero), registros in grupos.items():
        pasta, prefixo, tipo, molde = PRECEDENTES_STJ[especie]
        destino = os.path.join(RAIZ, "stj", pasta, f"{prefixo}-{numero}.md")
        linha, titulo = registros[0], molde.format(numero)
        cab = ["---", f"titulo: {yaml_str(titulo)}", 'tribunal: "STJ"', f"tipo: {yaml_str(tipo)}", f"numero: {yaml_str(numero)}",
               f"data: {linha['dataJulgamento']}", f"situacao: {yaml_str(linha['situacao'])}",
               f"sequencial_precedente: {yaml_str(linha['sequencialPrecedente'])}",
               'versao_texto: "dados abertos do tribunal"', f"fonte: {yaml_str(recurso['url'])}",
               f"fonte_atualizada_em: {yaml_str(recurso['last_modified'])}",
               f"baixado_em: {dt.date.today().isoformat()}", "---", "", f"# {titulo}", ""]
        # Todos os campos não vazios são preservados; nenhuma data de afetação vira julgamento. O precedente ligado a mais
        # de um tema do STF vem numa linha para cada, e delas só entra o que muda.
        cab.extend(["## Registro " + linha["sequencialPrecedente"], ""])
        escritos = set()
        for registro in registros:
            if registro["sequencialPrecedente"] != linha["sequencialPrecedente"]:
                raise RuntimeError(f"dois registros do STJ com o mesmo número: {titulo}")
            for campo, valor in registro.items():
                valor = valor.replace("\r\n", "\n").strip()
                if valor and (campo, valor) not in escritos:
                    escritos.add((campo, valor))
                    cab.extend([f"### {campo}", "", valor, ""])
        novo = "\n".join(cab)
        coleta = re.compile("(?m)^(?:baixado_em|fonte|fonte_atualizada_em): .*$")
        if os.path.exists(destino):
            with open(destino, encoding="utf-8") as f:
                if coleta.sub("", f.read()) == coleta.sub("", novo):
                    cont["pulado"] += 1
                    continue
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write(novo)
        os.replace(destino + ".tmp", destino)
        cont["ok"] += 1
    print("stj/precedentes:", cont, flush=True)
    return cont


def sumulas_do_caderno(limite, tribunal, pasta, prefixo, url, analisar, tipo, molde, refazer=False, atualizar=False):
    pdf = os.path.join(RAIZ, "_fonte", tribunal, os.path.basename(url.split("?")[0]))
    baixar_pdf(url, pdf, limite)
    # o mesmo número aparece mais de uma vez no caderno — no sumário por assunto e no corpo.
    # Fica o bloco mais longo, que é sempre o do enunciado de verdade; os outros são remissões.
    melhor = {}
    for numero, bloco in analisar(texto_do_pdf(pdf)):
        if len(bloco) > len(melhor.get(numero, "")):
            melhor[numero] = bloco
    # o banco do CNJ é mais novo que o caderno: tem as súmulas aprovadas e as canceladas depois dele
    cnj = {str(r["nr"]): r for r in registros_bnp(limite, tribunal.upper(), ("SUM",), atualizar)}
    cont = {"ok": 0, "pulado": 0}
    for numero in sorted({*melhor, *cnj}, key=int):
        md = os.path.join(RAIZ, tribunal, pasta, f"{prefixo}-{numero}.md")
        if os.path.exists(md) and not refazer:
            cont["pulado"] += 1
            continue
        if numero in melhor:
            documento = documento_do_caderno(tribunal, numero, tipo, molde.format(numero), url, limpar(melhor[numero]), cnj.get(numero))
        else:
            documento = documento_bnp("SUM", tribunal.upper(), versoes_bnp(cnj[numero]), {})
        os.makedirs(os.path.dirname(md), exist_ok=True)
        with open(md + ".tmp", "w", encoding="utf-8") as f:
            f.write(documento)
        os.replace(md + ".tmp", md)
        cont["ok"] += 1
    print(f"{tribunal}/{pasta}:", cont, flush=True)
    return cont


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refazer", action="store_true")
    ap.add_argument("--atualizar-indice", action="store_true", help="pede de novo ao CNJ as listagens do BNP e grava só o que mudou")
    ap.add_argument("--rps", type=float, default=1)
    ap.add_argument("--somente", choices=["cadernos", "stj-precedentes", "tcu-sumulas", "stm-sumulas", "tnu-sumulas", "regimentos", "tst-livro", "bnp-stf", "bnp-outros"], help="limita a coleta à fonte indicada")
    a = ap.parse_args()
    if not 0 < a.rps <= 4:
        ap.error("--rps deve ser maior que zero e no máximo 4")
    limite, atualizar = Limitador(a.rps), a.refazer or a.atualizar_indice
    cont = {"ok": 0, "pulado": 0}

    if a.somente in (None, "stj-precedentes"):
        try:
            resultado = stj_precedentes(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha("stj/precedentes", e)
    if a.somente in (None, "tcu-sumulas"):
        try:
            resultado = tcu_sumulas(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha("tcu/sumulas", e)
    if a.somente in (None, "stm-sumulas"):
        try:
            resultado = stm_sumulas(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha("stm/sumulas", e)
    if a.somente in (None, "tnu-sumulas"):
        try:
            resultado = tnu_sumulas(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
            resultado = tnu_sumulas_complementares(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha("tnu/sumulas", e)
    if a.somente in (None, "tst-livro"):
        try:
            resultado = tst_livro(limite, a.refazer)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha("tst/livro", e, LIVRO_TST)
    if a.somente in (None, "regimentos"):
        resultado = regimentos(limite, a.refazer)
        for chave in cont:
            cont[chave] += resultado[chave]
    if a.somente in (None, "bnp-stf", "bnp-outros"):
        try:
            tribunais = tribunais_bnp(limite, atualizar)
        except Exception as e:
            registrar_falha("bnp", e, BNP)
            tribunais = {}
        for orgao, especies in tribunais.items():
            # as súmulas do STF e do STJ saem dos cadernos deles, e os temas e incidentes do STJ, dos dados abertos
            if orgao == "STJ" or a.somente == ("bnp-outros" if orgao == "STF" else "bnp-stf"):
                continue
            try:
                resultado = bnp(limite, orgao, [e for e in especies if (orgao, e) != ("STF", "SUM")], atualizar)
                for chave in cont:
                    cont[chave] += resultado[chave]
            except Exception as e:
                registrar_falha(f"bnp/{orgao}", e, BNP)
    for caderno in CADERNOS if a.somente in (None, "cadernos") else []:
        try:
            resultado = sumulas_do_caderno(limite, *caderno, a.refazer, atualizar)
            for chave in cont:
                cont[chave] += resultado[chave]
        except Exception as e:
            registrar_falha(f"{caderno[0]}/{caderno[1]}", e, caderno[3])
    cont["erro"] = FALHAS
    print("FIM PARCIAL" if FALHAS else "FIM", cont, flush=True)
    return 1 if FALHAS else 0


if __name__ == "__main__":
    sys.exit(main())
