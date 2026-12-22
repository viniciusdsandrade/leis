"""Monta o texto da página escaneada pela posição de cada linha que o OCR leu (ocr.swift --dupla, juntada por leitura_dupla.py).

O texto corrido do OCR perde o leiaute: a epígrafe, a ementa recuada, a fórmula, o fecho, a assinatura e o carimbo de
publicação saem num parágrafo só, com o timbre no meio, e as células de uma tabela saem embaralhadas. Na página, o que
separa um do outro é o vão entre as linhas, o recuo e o alinhamento, e é por eles que `montar` devolve os parágrafos e as
tabelas.

As medidas são frações da página, com a origem no canto de cima, à esquerda."""
import difflib
import functools
import re
import statistics
import typing
import unicodedata

VAO = 1.45  # distância entre duas linhas, em entrelinhas, a partir da qual há parágrafo novo
RECUO = 0.028  # recuo mínimo da primeira linha do parágrafo
CALHA = 0.018  # vão mínimo entre duas células na mesma altura
FIM_DE_FRASE = re.compile(r"[.;:!?][\"”'’)]*$")
ROTULO = re.compile(r"^\W{0,3}(?:art(?:igo)?\b\.?\s*\d|§|par[áa]grafo\s+[úu]nico|[IVXLC1l]{1,6}\s?[-–—.)]|[a-z]\s?\)|"
                    r"\d{1,2}(?:\.\d+)*\s?[-–—.)]\s)", re.I)
TITULO = re.compile(r"^\W{0,3}(?:livro|t[íi]tulo|cap[íi]tulo|se[çc][ãa]o|subse[çc][ãa]o|anexo)\b", re.I)
TITULO_SO = re.compile(r"^\W{0,3}(?:livro|t[íi]tulo|cap[íi]tulo|se[çc][ãa]o|subse[çc][ãa]o)\s+[IVXLC1l\d]+(?:-[A-Z])?\W*$", re.I)
EPIGRAFE = re.compile(r"^\W{0,3}(?:projeto de )?(?:lei|decreto|resolu[çc][ãa]o|emenda|portaria)\b.{0,40}?(?:\bn|\d)", re.I)
AUTORIA = re.compile(r"^\W{0,3}autori?a\b", re.I)
NUMERO_DE_PAGINA = re.compile(r"^\W*(?:p[áa]g(?:ina|\.)?\s*)?\d{1,3}(?:\s*(?:de|/)\s*\d{1,3})?\W*$", re.I)
CARIMBO = re.compile(r"\W*p?ublicad[oa]\b\W*(?:n[oa]\b\W*(?:seman[áa]ri|di[áa]rio|d\.?o\.?[em]\b|$)|$)", re.I)
SO_ROTULO = re.compile(r"\W{0,3}(?:art(?:igo)?\b\.?\s*\d+[\Wºª]{0,3}|§\s*\d+[\Wºª]{0,3}|par[áa]grafo\s+[úu]nico\W*|[IVXLC1l]{1,6}\W{0,3}|[a-z]\s?\)\W*)", re.I)
ARTIGO_COM_TEXTO = re.compile(r"\W{0,3}art\.? ?\d{1,3}[\Wºª]{0,3} [A-ZÀ-Ü]\w* \w+", re.I)
# o fecho com as palavras espalhadas e o carimbo ao lado da assinatura: "PAÇO DA PREFEITURA | MUNICIPAL | JOÃO"
NAO_E_TABELA = re.compile(r"\W*(?:pa[çc]o d[aeo]\b|gabinete d[aeo] prefeit|publicado n[oa]\b)", re.I)
DATA_DO_CARIMBO = re.compile(r"\bde\b.*\d{2,4}\W*$", re.I)


class Caixa(typing.NamedTuple):
    """Um pedaço de linha lido pelo OCR. `inclinacao` é quanto a ponta direita desce; `letra`, a altura sem ela."""
    x: float
    y: float
    largura: float
    altura: float
    confianca: float
    inclinacao: float
    letra: float
    texto: str

    @property
    def x1(self):
        return self.x + self.largura

    @property
    def meio(self):
        return self.y + self.altura / 2


class Linha:
    """Os pedaços lidos na mesma altura, da esquerda para a direita."""

    def __init__(self, caixas):
        self.caixas = sorted(caixas)
        self.x0, self.x1 = self.caixas[0].x, max(c.x1 for c in self.caixas)
        self.letra = statistics.median(c.letra for c in self.caixas)
        self.meio = statistics.fmean(c.meio for c in self.caixas)
        self.texto = " ".join(c.texto.strip() for c in self.caixas)
        self.celulas = [[self.caixas[0]]]
        for a, b in zip(self.caixas, self.caixas[1:]):
            if b.x - a.x1 >= CALHA:
                self.celulas.append([b])
            else:  # o OCR partiu a frase: é a mesma célula
                self.celulas[-1].append(b)
        self.celulas = [(p[0].x, p[-1].x1, " ".join(c.texto.strip() for c in p)) for p in self.celulas]

    @property
    def largura(self):
        return self.x1 - self.x0


def chave(texto):
    """O texto em minúsculas, sem acentos, sinais e espaços: "PREFEITURA DE" e "Prefeitura  de" dão a mesma."""
    limpo = unicodedata.normalize("NFD", texto.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in limpo if not unicodedata.combining(c)))


def do_timbre(texto, frases):
    """O pedaço lido é uma das `frases`, ou parte dela, mesmo com letra trocada pelo OCR ("crescimentc")?"""
    k = chave(texto)
    return len(k) >= 3 and _do_timbre(k, tuple(map(chave, frases)))


@functools.lru_cache(maxsize=1 << 16)
def _do_timbre(k, frases):
    return any(k == f or len(k) >= 4 and k in f or f in k and len(k) <= len(f) + 3
               or abs(len(k) - len(f)) <= 3 + len(f) // 6
               and difflib.SequenceMatcher(None, k, f, autojunk=False).ratio() >= 0.8 for f in frases)


def _ruido(texto):
    """O que o OCR tira do desenho do brasão: até três palavras curtas, sem nada de dispositivo ("CABERI", "(E")."""
    return (len(texto) <= 25 and len(texto.split()) <= 3
            and not any(rx.match(texto) for rx in (ROTULO, TITULO, EPIGRAFE)))


def endireitar(caixas):
    """As caixas da página escaneada torta, com a altura corrigida pela inclinação mediana das linhas largas."""
    tortas = [c.inclinacao / c.largura for c in caixas if c.largura > 0.35]
    desvio = statistics.median(tortas) if len(tortas) >= 3 else 0
    if abs(desvio) < 0.002:
        return caixas
    return [c._replace(y=c.y + c.altura / 2 - desvio * (c.x + c.largura / 2 - 0.5) - c.letra / 2, altura=c.letra,
                       inclinacao=c.inclinacao - desvio * c.largura) for c in caixas]


def sem_texto_vertical(caixas):
    """Tira o carimbo escrito de baixo para cima na margem, e o que o OCR leu dentro da faixa dele."""
    verticais = [c for c in caixas if c.altura > 1.5 * c.largura and len(c.texto) > 3 and (c.x > 0.85 or c.x1 < 0.12)]
    direita = min((c.x for c in verticais if c.x > 0.85), default=2) - 0.004
    esquerda = max((c.x1 for c in verticais if c.x1 < 0.12), default=-1) + 0.004
    return [c for c in caixas if c not in verticais and c.x < direita and c.x1 > esquerda]


def sem_timbre(caixas, topo, pe, da_primeira=None):
    """(caixas sem o timbre do alto da página e sem o rodapé, {frase do timbre tirada: altura dela}).

    De cima para baixo, até um quarto da página, saem as frases do timbre (`topo`) e o ruído do brasão que vem antes da
    última delas; a primeira caixa que não é nem uma coisa nem outra o fecha. De baixo para cima, no último sexto, saem as
    frases do rodapé (`pe`) e o número da página. Uma frase só ("Gabinete do Prefeito") pode ser do texto, como na tabela
    de órgãos: sai quando vem antes da epígrafe ou quando estava na mesma altura do timbre da primeira página
    (`da_primeira`)."""
    ordem = sorted(caixas, key=lambda c: c.meio)
    achadas, fecha = [], None
    for c in ordem:
        if c.y > 0.25 or not (do_timbre(c.texto, topo) or _ruido(c.texto)):
            fecha = c
            break
        if do_timbre(c.texto, topo):
            achadas.append(c)
    if len(achadas) == 1:
        c, vista = achadas[0], (da_primeira or {}).get(chave(achadas[0].texto))
        if not (fecha and EPIGRAFE.match(fecha.texto) or vista is not None and abs(vista - c.y) < 0.04):
            achadas = []
    fim = max((c.y + c.altura for c in achadas), default=0)
    if da_primeira is None:  # acima da epígrafe só há o timbre, mesmo o que o OCR leu mal ("Câmaas de Napol de Laure Pessoa.")
        epigrafe = next((c for c in ordem if c.y < 0.3 and EPIGRAFE.match(c.texto)), None)
        acima = [c for c in ordem if epigrafe and c.meio < epigrafe.meio - epigrafe.letra / 2]
        if any(do_timbre(c.texto, topo) for c in acima) and not any(rx.match(c.texto) for c in acima for rx in (ROTULO, TITULO, AUTORIA, CARIMBO)):
            fim, achadas = max(fim, max(c.meio for c in acima)), acima
    else:
        achadas += [c for c in ordem if c not in achadas and c.y < 0.2 and any(
            abs(y - c.y) < 0.015 and difflib.SequenceMatcher(None, k, chave(c.texto), autojunk=False).ratio() > 0.6 for k, y in da_primeira.items())]
    ordem = [c for c in ordem if c.meio > fim and c not in achadas]
    while ordem and ordem[-1].y > 0.84:
        ultima = [c for c in ordem if c is ordem[-1] or c.y + c.altura > ordem[-1].meio]
        if not all(do_timbre(c.texto, pe) or NUMERO_DE_PAGINA.match(c.texto) for c in ultima):
            break
        ordem = [c for c in ordem if c not in ultima]
    # o brasão grande que fecha o ato, com o lema em letras bem maiores que as do texto
    ordem = [c for c in ordem if not (c.letra > 0.03 and do_timbre(c.texto, topo))]
    return ordem, {chave(c.texto): c.y for c in achadas}


def separar_carimbo(caixas, topo=()):
    """(caixas sem o carimbo de publicação, texto dele, o que saiu com ele). "PUBLICADO NO SEMANÁRIO / OFICIAL N.º 1747 / de 19 a
    25 de 07 de 2020" vai para um parágrafo no fim da página; a rubrica e o nome de quem carimbou, abaixo da data, saem. O
    aviso digitado, com a data na mesma linha, e o "publicado no Diário Oficial" do meio da frase não são carimbo."""
    inicio = next((c for c in sorted(caixas, key=lambda c: c.meio) if CARIMBO.match(c.texto) and c.largura < 0.42
                   and not re.search(r"\d{4}\W*$", c.texto)
                   and not any(o is not c and abs(o.meio - c.meio) < 0.5 * c.letra and o.largura > 0.42 for o in caixas)), None)
    if not inicio:
        return caixas, "", []
    dentro = [c for c in caixas if c is inicio or inicio.meio - inicio.letra <= c.meio <= inicio.meio + 0.17
              and c.x >= inicio.x - 0.07 and c.x1 <= inicio.x1 + 0.12 and c.largura < 0.42
              and not (c is not inicio and (do_timbre(c.texto, topo) or ROTULO.match(c.texto) or EPIGRAFE.match(c.texto)))]
    linhas = linhas_da_pagina(endireitar_carimbo(dentro))
    fim = next((i for i, ln in enumerate(linhas) if i and DATA_DO_CARIMBO.search(ln.texto)), min(2, len(linhas) - 1))
    return ([c for c in caixas if c not in dentro], " ".join(ln.texto for ln in linhas[:fim + 1]),
            [ln.texto for ln in linhas[fim + 1:]])


def endireitar_carimbo(caixas):
    """O carimbo batido torto tem a sua própria inclinação, a mediana das linhas dele."""
    desvio = statistics.median(c.inclinacao / c.largura for c in caixas)
    return [c._replace(y=c.meio - desvio * (c.x + c.largura / 2 - 0.5) - c.letra / 2, altura=c.letra) for c in caixas]


def linhas_da_pagina(caixas):
    """As caixas na mesma altura formam uma linha, se não se sobrepõem na horizontal."""
    grupos = []
    for c in sorted(caixas, key=lambda c: c.meio):
        for g in reversed(grupos[-4:]):
            perto = min(abs(c.meio - d.meio) / min(c.letra, d.letra) for d in g)
            colide = any(min(c.x1, d.x1) - max(c.x, d.x) > 0.25 * min(c.largura, d.largura) for d in g)
            if perto <= 0.45 and not colide:
                g.append(c)
                break
        else:
            grupos.append([c])
    return sorted(map(Linha, grupos), key=lambda ln: ln.meio)


def entrelinha(linhas):
    """A distância usual entre o meio de duas linhas seguidas do mesmo parágrafo."""
    letra = statistics.median(ln.letra for ln in linhas)
    passos = sorted(b.meio - a.meio for a, b in zip(linhas, linhas[1:])
                    if min(a.x1, b.x1) - max(a.x0, b.x0) > 0.2 and letra * 0.8 <= b.meio - a.meio <= letra * 2.6)
    return passos[len(passos) // 4] if len(passos) >= 4 else letra * 1.2


def margens(linhas):
    """A margem esquerda e a direita do corpo, pelas linhas largas da página."""
    largas = [ln for ln in linhas if ln.largura > 0.5] or linhas
    esquerda, direita = sorted(ln.x0 for ln in largas), sorted(ln.x1 for ln in largas)
    return esquerda[len(esquerda) // 10], direita[-1 - len(direita) // 10]


def _justificada(linhas, i, passo):
    """A linha com vãos é de prosa justificada ("REFERENTE   A   DATAS")? No parágrafo dela, com a mesma largura, há linha
    inteira."""
    ln = linhas[i]
    for sentido in (-1, 1):
        a, k = ln, i + sentido
        while 0 <= k < len(linhas) and abs(linhas[k].meio - a.meio) <= VAO * passo:
            v = linhas[k]
            if abs(v.x0 - ln.x0) > 0.02 or abs(v.x1 - ln.x1) > 0.02:
                break
            if len(v.celulas) == 1:
                return True
            a, k = v, k + sentido
    return False


def tabelas(linhas, passo):
    """[(primeira linha, última linha, colunas)] dos trechos com três ou mais linhas de duas ou mais células.

    As colunas [(x0, x1)] são as células da linha mais completa, quase sempre o cabeçalho."""
    trechos = []
    for i, ln in enumerate(linhas):
        # "Art. 3º | É vedada a cobrança" é o rótulo com o espaço largo, e "Art. 2° O recurso necessário à" abre o dispositivo que vem
        # depois do quadro
        if ARTIGO_COM_TEXTO.match(ln.celulas[0][2]):
            continue
        if len(ln.celulas) > (2 if SO_ROTULO.fullmatch(ln.celulas[0][2]) else 1) and not _justificada(linhas, i, passo):
            if trechos and ln.meio - linhas[trechos[-1][-1]].meio <= 5 * passo:
                trechos[-1].append(i)
            else:
                trechos.append([i])
    achadas = []
    for trecho in trechos:
        modelo = max((linhas[i] for i in trecho), key=lambda ln: len(ln.celulas))
        if len(trecho) <= 4 and any(NAO_E_TABELA.match(texto) for i in trecho for _, _, texto in linhas[i].celulas):
            continue
        if len(trecho) >= 3 or len(trecho) == 2 and len(modelo.celulas) >= 3:
            fim, colunas = trecho[-1], [(a, b) for a, b, _ in modelo.celulas]
            while fim + 1 < len(linhas):  # a última célula que continua na linha de baixo
                a, b = linhas[fim], linhas[fim + 1]
                if ARTIGO_COM_TEXTO.match(b.celulas[0][2]) or b.meio - a.meio > VAO * passo or b.largura > 0.5 or not any(x0 - 0.01 <= b.x0 and b.x1 <= x1 + 0.03 for x0, x1 in colunas[1:]):
                    break
                fim += 1
            achadas.append((trecho[0], fim, colunas))
    return achadas


def tabela_md(linhas, colunas):
    """A tabela em Markdown, com uma linha para cada linha da página: sem os fios, não há como saber onde acaba a célula
    escrita em várias linhas."""
    def coluna(a, b):
        return max(range(len(colunas)), key=lambda k: (min(b, colunas[k][1]) - max(a, colunas[k][0]),
                                                       -abs(a + b - sum(colunas[k]))))
    saida = []
    for ln in linhas:
        celulas = [""] * len(colunas)
        for a, b, texto in ln.celulas:
            k = coluna(a, b)
            celulas[k] = f"{celulas[k]} {texto}".strip().replace("|", "/")
        saida.append("| " + " | ".join(celulas) + " |")
    saida.insert(1, "|" + "---|" * len(colunas))
    return "\n".join(saida)


def novo_paragrafo(a, b, passo, esquerda, direita):
    """A linha `b`, que vem depois de `a`, começa outro parágrafo?"""
    centrada = abs((b.x0 + b.x1) / 2 - (esquerda + direita) / 2) < 0.03 and b.x0 > esquerda + 0.05
    if TITULO_SO.match(a.texto) and centrada and b.meio - a.meio < 3 * passo and not ROTULO.match(b.texto):
        return False  # "CAPÍTULO II / DA ESTRUTURA" é um título só
    if b.meio - a.meio > VAO * passo or AUTORIA.match(b.texto):
        return True
    if EPIGRAFE.match(a.texto) and re.search(r"\d{4}\W*$", a.texto) and not re.match(r"[a-z]", b.texto):
        return True
    if (ROTULO.match(b.texto) or TITULO.match(b.texto)) and FIM_DE_FRASE.search(a.texto):
        return True
    if a.x0 > 0.36 and b.x0 < a.x0 - 0.1:  # acaba a ementa recuada, ou a assinatura
        return True
    if centrada and a.largura < (direita - esquerda) * 0.75 and abs(a.x0 - b.x0) > 0.015:
        return True
    if esquerda + RECUO < b.x0 <= 0.36 and b.x0 > a.x0 + RECUO:  # recuo da primeira linha
        return True
    return bool(a.x1 < direita - 0.08 and FIM_DE_FRASE.search(a.texto) and abs(b.x0 - esquerda) < RECUO)


MARCA_DA_TABELA = "TABELA\u27e6{}\u27e7"


def montar(paginas, topo=(), pe=()):
    """(texto, tabelas, o que foi tirado) das páginas, cada uma uma lista de Caixa.

    O texto tem linha em branco entre os parágrafos, \\f entre as páginas e, no lugar de cada tabela, a marca que
    `com_tabelas` troca depois da conversão. `topo` e `pe` são as frases do timbre e do rodapé do órgão."""
    saida, prontas, anterior, timbre, tirados, carimbos = [], [], None, None, [], []
    for caixas in paginas:
        todas = [c._replace(letra=c.letra or c.altura) for c in (Caixa(*c) for c in caixas)]
        caixas = endireitar(sem_texto_vertical(todas))
        sem_margem = {c.texto for c in caixas}
        tirados += [c.texto for c in todas if c.texto not in sem_margem]
        caixas, carimbo, rubrica = separar_carimbo(caixas, topo)
        antes = [c.texto for c in caixas]
        caixas, tirado = sem_timbre(caixas, topo, pe, timbre)
        timbre = tirado if timbre is None else timbre
        for c in caixas:
            antes.remove(c.texto)
        tirados += antes + rubrica
        carimbos += [carimbo] if carimbo else []
        linhas = linhas_da_pagina(caixas)
        texto = []
        if linhas:
            passo = entrelinha(linhas)
            esquerda, direita = margens(linhas)
            quadros = {i: (fim, colunas) for i, fim, colunas in tabelas(linhas, passo)}
            i, a = 0, None
            while i < len(linhas):
                b = linhas[i]
                if i in quadros:
                    fim, colunas = quadros[i]
                    texto += ["", MARCA_DA_TABELA.format(len(prontas)), ""]
                    prontas.append(tabela_md(linhas[i:fim + 1], colunas))
                    i, a = fim + 1, None
                    continue
                if a is not None:
                    separa = novo_paragrafo(a, b, passo, esquerda, direita)
                else:  # a primeira linha da página continua a frase da anterior, salvo sinal em contrário
                    separa = not texto and anterior is not None and bool(
                        FIM_DE_FRASE.search(anterior.texto) or b.x0 > esquerda + RECUO or ROTULO.match(b.texto) or TITULO.match(b.texto))
                texto += ["", b.texto] if separa else [b.texto]
                i, a = i + 1, b
            anterior = linhas[-1]
        # o carimbo do alto da página só entra onde a frase acabou
        if carimbos and (not linhas or FIM_DE_FRASE.search(linhas[-1].texto)):
            texto += [x for c in carimbos for x in ("", c, "")]
            carimbos = []
        saida.append("\n".join(texto))
    return "\f".join(saida) + "".join(f"\n\n{c}\n" for c in carimbos), prontas, tirados


ARTIGO_NO_COMECO = re.compile(r"(?m)^(\W{0,3}Art\.?\s*)([\dIlO]{1,4})((?:[^\w\s]|[ºª]){0,2})(?=[\sA-ZÀ-Ü])")
ARTIGO_COLADO = re.compile(r"(?<=[.;:])[ \n]?(Art\. ?(\d{1,3}))(?=\s?[°º.\"']?\s[A-ZÀ-Ü])")


def separar_artigos(texto):
    """Põe em parágrafo próprio o artigo que o OCR emendou no anterior ("...de Uso. Art. 3º Constituem"), quando o número é o
    que segue o último e o artigo seguinte continua dele."""
    abertos = [(m.start(1), int(m.group(1))) for m in re.finditer(r"(?m)^\W{0,3}Art\.?\s*(\d{1,3})", texto)]
    cortes = []
    for m in ARTIGO_COLADO.finditer(texto):
        n = int(m.group(2))
        antes = next((k for i, k in reversed(abertos) if i < m.start()), 0)
        depois = next((k for i, k in abertos if i > m.end()), n + 1)
        if antes == n - 1 and depois == n + 1:
            cortes.append(m.start(1))
            abertos = sorted(abertos + [(m.start(1), n)])
    for i in reversed(cortes):
        texto = texto[:i].rstrip() + "\n\n" + texto[i:]
    return texto


NOME_DO_ATO = re.compile(r"(?m)^\W{0,3}[A-ZÀ-Ü]{0,4}[ \t]?ORDIN[ÁA]RIA(?= ?N)")


def sem_restos_do_timbre(texto):
    """O texto sem o pedaço de timbre que sobrou antes da epígrafe ("JOÃO PESSOA CARAMETEI", "âmara Municipal de João Pesso") e
    com o nome do ato inteiro, quando a marca ao lado comeu a primeira letra ("EI ORDINÁRIA N° 14.908", "OLEI ORDINÁRIA"). O que
    traz número, como o carimbo da publicação, fica."""
    comeco = NOME_DO_ATO.sub("LEI ORDINÁRIA", texto[:700], count=1)
    texto = comeco + texto[700:]
    m = re.search(r"(?m)^\W{0,3}LEI (?:ORDIN[ÁA]RIA |COMPLEMENTAR )?N\W", texto[:700])
    if m and m.start() and not re.search(r"\d|\b(?:art|lei)\b", texto[:m.start()], re.I):
        texto = texto[m.start():]
    return texto


def artigos_que_faltam(texto):
    """Acha pelo número o artigo que falta entre o anterior e o seguinte, com o rótulo mal lido: "1rt. 3° O Poder", "Ari. 2\" O",
    ", 2° - O", ou no meio da linha, "de João Pessoa rt. 2° Os"."""
    achados = [(int(m.group(1)), m.start(), m.end()) for m in re.finditer(r"(?m)^\W{0,3}Art\.?\s?(\d{1,3})(?=\D)", texto)]
    trocas = []
    for (antes, _, inicio), (depois, fim, _) in zip([(0, 0, 0)] + achados, achados):
        if depois != antes + 2:
            continue
        n = antes + 1
        numero = rf"{'[1Il]' if n == 1 else n}\s?[º°ª\"'”’*.]{{0,2}}[-–\s]+(?=[A-ZÀ-Ü])"
        torto = (re.search(rf"(?m)^\W{{0,4}}(?:[A-Za-z1]{{1,3}}[.,;:]{{1,2}}\s?|, ?){numero}", texto[inicio:fim])
                 or re.search(rf"(?<=\w)\s\W{{0,2}}[A1Ii]?rt[.,;:]\s?{numero}", texto[inicio:fim]))
        if torto:
            trocas.append((inicio + torto.start(), inicio + torto.end(), n))
    for a, b, n in reversed(trocas):
        texto = texto[:a].rstrip() + f"\n\nArt. {n}{'º' if n < 10 else '.'} " + texto[b:]
    return texto


def artigo_ausente(corpo, saltos=()):
    """O número do artigo que falta entre dois dos dispositivos do Markdown ("**Art. 3º**", "**Art. 5º**"), ou None. O começo da lei
    conta: a que abre no art. 2º perdeu o 1º. `saltos`: os números que a própria lei não tem, conferidos na imagem."""
    numeros = [int(n) for n in re.findall(r"(?m)^(?:\*\*Art\. ?|\**Artigo )(\d{1,3})\b", corpo.replace("º", " ").replace("°", " "))]
    if numeros and numeros[0] == 2 and 1 not in saltos and not re.search(r"(?i)\*\*artigo [úu]nico|\*\*art\. [úu]nico", corpo):
        return 1
    return next((a + 1 for a, b in zip(numeros, numeros[1:]) if b == a + 2 and a + 1 not in numeros and a + 1 not in saltos), None)


def rotulos_em_sequencia(texto):
    """Acerta pela sequência o número que o OCR leu com o "º" virado algarismo ou o "§" virado 8: "Art. 19 ... Art. 2º" é o art. 1º,
    e "81°. ... 82." dentro de um artigo são os §§ 1º e 2º."""
    # "Art. 7°O Poder", "Art 10 O Município", "Art. 3" Para a consecução"
    # "- Art. 1°", "Art, 1°", "rt. 1°", 'Art. 1". Fica'
    texto = re.sub(r"(?m)^(?:[-–—•*_.|]+ ?)?(?:[Aa]rt|rt|ART)[.,;:] ?(?=\d{1,3}\D)", "Art. ", texto)
    texto = re.sub(r"(?m)^(Art\. [1-9])[\"'”’*ª](?=[.\s-])", r"\1º", texto)
    texto = re.sub(r"(?m)^(\W{0,3}Art\. ?[1-9])e(?= ?[-–])", r"\1º", texto)       # "Art. 4e - As eleições"
    texto = re.sub(r"(?m)^(Art\. ?\d{1,3})(?=\.{3}|…|•)", r"\1 ", texto)          # "Art. 38... (VETADO)"
    texto = re.sub(r"(?m)^(Art\. ?\d{1,3}[º°.]?)[-–](?=\s)", r"\1 -", texto)
    texto = artigos_que_faltam(texto)
    texto = re.sub(r"(?m)^(\W{0,3})(Art)\.?\s*(\d{1,3})\s?([º°])(?=[A-ZÀ-Ü])", r"\1\2. \3\4 ", texto)
    texto = re.sub(r"(?m)^(\W{0,3})(Art)\s+(\d{1,3})(?=\s?[º°.]|\s+[A-ZÀ-Ü])", r"\1\2. \3", texto)
    achados = list(ARTIGO_NO_COMECO.finditer(texto))
    numeros, trocas = [int(m.group(2)) if m.group(2).isdigit() else None for m in achados], []
    anterior = 0
    for i, m in enumerate(achados):
        n, esperado = numeros[i], anterior + 1
        lido = m.group(2).replace("I", "1").replace("l", "1").replace("O", "0")
        seguinte = numeros[i + 1] if i + 1 < len(achados) else None
        # o "º" vira 8, 9, 0, 2, 5 ou 6; o rótulo de antes pode ter ficado ilegível, e aí o que vale é o seguinte ("Art. 1e", "Art. 28", "Art. 38")
        certo = next((e for e in (esperado, esperado + 1) if n != esperado and e < 10 and lido[:1] == str(e) and lido[1:] in ("", "0", "2", "5", "6", "8", "9")
                      and e not in numeros[i + 1:] and (seguinte is None or str(seguinte).startswith(str(e + 1)) or seguinte > 9 and str(seguinte)[0] == str(e + 2))), None)
        if certo:
            trocas.append((m.start(2), m.end(3), f"{certo}º"))
            n = certo
        elif n is not None and n == esperado and n < 10 and m.group(3) in ('"', "'", "*", "”", "’"):
            trocas.append((m.start(3), m.end(3), "º"))
        if n and not (anterior < 9 and n >= 10 and n != esperado):  # o artigo citado de outra lei não muda a conta
            anterior = n
    # "Art. A"' As despesas", entre o art. 3º e o art. 5º, é o art. 4º
    for m in re.finditer(r"(?m)^(\W{0,3}Art\.?\s*)(\S{1,4})\s+(?=[A-ZÀ-Ü])", texto):
        antes = next((n for a, n in zip(reversed(achados), reversed(numeros)) if a.start() < m.start()), None)
        depois = next((n for a, n in zip(achados, numeros) if a.start() > m.start()), None)
        if antes and depois == antes + 2 and not re.match(r"\d+\W*$", m.group(2)):
            trocas.append((m.start(2), m.end(2), f"{antes + 1}º" if antes < 9 else f"{antes + 1}."))
    artigos = [m.start() for m in achados] + [len(texto)]
    for a, b in zip([0] + artigos, artigos):
        esperado = 1
        for m in re.finditer(r"(?m)^\W{0,2}(?:§\s*(\d{1,2})|([8S5])(\d{1,2})\s?[°º\"'*.]{1,2})[-–.\s]*(?=[A-ZÀ-Ü])", texto[a:b]):
            n = int(m.group(1) or m.group(3))
            if n != esperado:
                break
            if m.group(2):
                trocas.append((a + m.start(2), a + m.end(), f"§ {n}º " if n < 10 else f"§ {n}. "))
            esperado += 1
    for i, j, novo in sorted(trocas, reverse=True):
        texto = texto[:i] + novo + texto[j:]
    return texto


def com_tabelas(corpo, prontas):
    for i, tabela in enumerate(prontas):
        corpo = corpo.replace(MARCA_DA_TABELA.format(i), tabela)
    return corpo
