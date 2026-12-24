#!/usr/bin/env python3
"""Relações entre normas do mesmo estado, tiradas do texto: que norma altera, acrescenta, revoga ou regulamenta qual.

Quem abre uma lei estadual de texto original não tem como saber que outra a mudou depois. A lei que muda diz isso em três lugares, e este script lê os três:

  na ementa               "Altera o art. 5º da Lei nº 1.234, de 5 de maio de 1990, que dispõe sobre..."
  no artigo que altera    "Art. 1º O art. 5º da Lei nº 1.234, de 5 de maio de 1990, passa a vigorar com a seguinte redação:"
  na cláusula revogatória "Art. 9º Ficam revogados o art. 7º da Lei nº 1.234, de 5 de maio de 1990, e o Decreto nº 50, de 2 de abril de 1991."

A norma citada é procurada no acervo e a relação vai para estaduais/_relacoes/<UF>.jsonl, no formato de relacoes_federais.py, uma linha por norma que age:

  {"norma": "SP/leis-ordinarias/2001/lei-10001-2001", "altera": {"SP/leis-ordinarias/1990/lei-1234-1990": ["Art. 5"]}}

Os caminhos vão sem "estaduais/" e ".md". A lista vazia é a relação sem dispositivo; [""] em "revoga" é a revogação da norma inteira.

Só entra o que o texto prova: a norma citada tem de ser o objeto do verbo, com o número e a data (ou o ano) que só um ato da UF tem, e não pode ser mais
nova do que a que a muda. A citada depois de "que" ("que altera a Lei...") é assunto de outra norma, e a que está entre aspas é texto da norma alterada: as
duas ficam de fora.

    python3 -I scripts/relacoes_estaduais.py [--uf SP] [--gravar] [--faltam faltam.json]

--faltam grava as normas citadas que o acervo não tem, da mais citada para a menos.
"""
import argparse
import collections
import concurrent.futures
import functools
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MESES = {m: i for i, m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
PASTAS = {"lei complementar": ("leis-complementares", "decretos-lei-complementares"), "lei delegada": ("leis-delegadas",), "decreto-lei": ("decretos-lei",), "decreto legislativo": ("decretos-legislativos",),
          "emenda constitucional": ("emendas-constitucionais",), "lei promulgada": ("leis-promulgadas", "leis-ordinarias"), "lei": ("leis-ordinarias", "leis-promulgadas"),
          "decreto": ("decretos", "decretos-nao-numerados"), "resolucao": ("resolucoes",), "portaria": ("portarias",), "instrucao normativa": ("instrucoes-normativas",),
          "deliberacao": ("deliberacoes",)}
# Em Santa Catarina a lei promulgada pela Assembleia segue a numeração das outras: o número e o ano bastam para achá-la. No Amazonas ela tem a sua.
MESMA_SERIE = {("SC", "lei"): 2}
POR_ORGAO = {"portaria", "resolucao", "instrucao normativa", "deliberacao"}
VERBOS = (("revoga", r"revogam?(?:-se)?"),
          ("acrescenta", r"acrescentam?(?:-se)?|acrescem?|acresc[ei]a?|adicionam?|incluem?|inclui|inserem?|adita"),
          ("altera", r"alteram?(?:-se)?|modificam?|d[áa](?:-se)? (?:uma )?(?:nova|outra) reda[çc][ãa]o|(?:introduz|promove|faz|efetua|procede)(?: [àa]s?)? (?:altera|modifica)[çc](?:[ãa]o|[õo]es)|altera[çc][ãa]o"
                     r"|introduz"),
          ("regulamenta", r"regulamentam?(?:-se)?"))
VERBO = re.compile(r"(?P<antes>^|[;.]\s+|,?\s+e,?\s+(?:tamb[ée]m\s+)?|,\s+(?=revoga|acresc|inclu|modific|d[áa] nova))(?:" + "|".join(f"(?P<{n}>{v})" for n, v in VERBOS) + r")\b(?!-)", re.I)
MES = r"janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
DATA = (rf"(?:,?\s*(?:datad[oa]\s+)?(?:de\s+)?(?:(?P<dia>\d{{1,2}})\s?[º°o]?\s*(?:de\s+)?(?P<mes>{MES})\s*(?:de\s+)?(?P<ano>\d{{1,2}}\.?\d{{3}})\b|(?P<d2>\d{{1,2}})[./-](?P<m2>\d{{1,2}})[./-](?P<a2>\d{{4}}|\d{{2}})(?!\d)"
        r"|(?P<so_ano>(?:18|19|20)\d\d)\b(?!\.\d)))?")
NUMERO = r"(?P<numero>\d[\d.]*\d|\d)(?:\s?[-–]\s?(?P<letra>[A-Z])\b(?!\.))?(?:\s?/\s?(?P<barra>\d{4}|\d{2})(?!\d))?"
SINAL = r"n(?:[úu]mero|\s?[.º°ºo]{0,3}s?\.?)"
NORMA = re.compile(r"\b(?P<tipo>leis?\s+complementar(?:es)?|leis?\s+delegadas?|leis?\s+promulgadas?|leis?(?:\s+ordin[áa]rias?)?|decretos?\s?[-–]\s?leis?|decretos?\s+legislativos?|decretos?"
                   r"|emendas?\s+(?:constituciona(?:l|is)|[àa]\s+constitui[çc][ãa]o(?:\s+estadual)?)|resolu(?:[çc][ãa]o|[çc][õo]es)|portarias?|instru(?:[çc][ãa]o|[çc][õo]es)\s+normativas?|delibera(?:[çc][ãa]o|[çc][õo]es))"
                   r"(?P<meio>(?:\s+(?:estadua(?:l|is)|numerado|distrita(?:l|is)))?(?:\s+(?-i:(?!QUE\b)[A-Z]{2}[\w/.-]*)){0,3})\s*,?\s*"
                   rf"(?:{SINAL}\s*)?" + NUMERO + DATA, re.I)
# "as Leis nº 1.234, de 1990, e nº 1.300, de 1991": a segunda não repete o tipo
SEGUNDA = re.compile(rf"\s*(?:,\s*e\b|,|;|\be\b)\s*(?:[ao]s?\s+)?(?:de\s+)?(?:{SINAL}\s*)?" + NUMERO + DATA, re.I)
CONSTITUICAO = re.compile(r"\bconstitui[çc][ãa]o\s+(?:pol[íi]tica\s+)?(?:do\s+estado|estadual)\b|\blei\s+org[âa]nica\s+do\s+distrito\s+federal\b", re.I)
# onde acaba o objeto do verbo: daí em diante a ementa conta o que a norma citada faz, por que muda ou que outra já a tinha mudado
FIM = re.compile(r"""[,\s:]\s*(?:que|o\ qual|a\ qual|os\ quais|as\ quais|cuj[oa]s?|para|a\ fim|visando|objetivando|com\ (?:o\ |a\ )?(?:objetivo|finalidade|fim|(?:nova\ )?reda[çc][ãa]o|altera|modifica|vig[êe]ncia)|na\ forma|
    no\ que|relativ[oa]s?|referentes?|\w{2,}[aei]ndo(?:-\w+)?|(?:n|com)\ ?as?\ reda[çc][ãa]o|(?:n|com)\ ?as?\ reda[çc][õo]es|modificad[oa]s?|alterad[oa]s?|regulamentad[oa]s?|prorrogad[oa]s?|acrescid[oa]s?|acrescentad[oa]s?|inclu[íi]d[oa]s?|j[áa]|conforme|de\ acordo|nos\ termos|em\ (?:face|virtude|decorr|raz[ãa]o)|
    por\ for[çc]a|mediante|originad[oa]s?|tendo|considerando|em\ cumprimento|decorrentes?|institu[íi]d[oa]s?|criad[oa]s?|concedid[oa]s?|previst[oa]s?|estabelecid[oa]s?|fixad[oa]s?|autorizad[oa]s?|denominad[oa]s?|homolog\w+|
    de\ que\ trata\w*|a\ que\ se\ refere\w*|e\ d[áa]|e\ outr[oa]s|e\ suas|e\ seus|e\ adota|e\ estabelece|e\ institui|e\ cria|e\ disp[õo]e|e\ autoriza|e\ fixa)\b|;|\.\s+(?=(?-i:[A-ZÀ-Ú"“]))|["“]|(?P<solto>\s[–-]\s|\()""", re.I | re.X)
DE_OUTRO = re.compile(r"\b(?:por\s+interm[ée]dio|pel[ao]|mediante|atrav[ée]s\s+d[ao])\s+qual\b|\bfederal\b", re.I)
APROVADO = re.compile(r"[\s,–-]*(?:aprovad|baixad|institu[íi]d|consolidad)[oa]s?\s+pel[oa]s?\s*$", re.I)
OUTRO_TEXTO = re.compile(r"\b(?:regulamentos?|estatutos?|regimentos?|c[óo]digos?|consolida[çc][ãa]o|ato das disposi[çc][õo]es|ADCT|conv[êe]nios?|protocolos?|ajustes?)\b", re.I)
RESSALVA = re.compile(r"\b(?:exceto|salvo|ressalvad[oa]s?|excetuad[oa]s?|exce[çc][ãa]o|na parte|parcialmente|no tocante|no que)\b", re.I)
ARTIGOS = re.compile(r"\bart(?:igo)?s?\b\.?\s*((?:\d[\d.]*\s?[º°oª]?(?:\s?[-–]\s?[A-Z]{1,2}\b)?(?:\s*,\s*(?=\d)|\s*,?\s+e\s+(?=\d)|\s+(?:a|ao|à)\s+(?=\d))?)+)", re.I)
UM = re.compile(r"(\d[\d.]*)\s?[º°oª]?(?:\s?[-–]\s?([A-Z]{1,2})\b)?")
PARTE = re.compile(r"(?:§+\s*(\d+)\s?[º°oª]?(?:\s?-\s?([A-Z])\b)?|\bpar[áa]grafo\s+(\d+)\s?[º°oª]?|\b(par[áa]grafo\s+[úu]nico)|\binciso\s+([IVXLCDM]+)(?:\s?-\s?([A-Z])\b)?|\b(caput))", re.I)
ANEXO = re.compile(r"\bAnexo(?:\s+([IVXLCDM]+|\d+|[ÚU]nico)(?:\s?-\s?([A-Z])\b)?)?(?!\w)", re.I)


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def numero_puro(numero, letra=""):
    m = re.fullmatch(r"\s*(\d[\d.]*)(?:\s?-\s?([A-Za-z]))?\s*", numero or "")
    return m[1].replace(".", "").lstrip("0") + ("-" + (m[2] or letra).upper() if m[2] or letra else "") if m else None


def data_citada(m):
    """(data ISO ou "", ano ou "") da citação."""
    g = m.groupdict()
    if g["dia"]:
        ano = g["ano"].replace(".", "")
        return f"{ano}-{MESES[sem_acento(g['mes'])]:02d}-{int(g['dia']):02d}", ano
    if g["d2"] and 1 <= int(g["m2"]) <= 12:
        ano = g["a2"] if len(g["a2"]) == 4 else ("19" if int(g["a2"]) > 30 else "20") + g["a2"]
        return f"{ano}-{int(g['m2']):02d}-{int(g['d2']):02d}", ano
    ano = g["so_ano"] or g["barra"] or ""
    return "", ano if len(ano) == 4 else ("19" if int(ano) > 30 else "20") + ano if ano else ""


def dispositivos(trecho):
    """(lista de dispositivos, o artigo é o próprio objeto?) do pedaço da ementa entre o verbo e a norma: "o § 2º do art. 10" -> ["Art. 10, § 2"]."""
    saida, listas = [], list(ARTIGOS.finditer(trecho))
    for i, m in enumerate(listas):
        antes = trecho[listas[i - 1].end() if i else 0:m.start()]
        numeros, fim = [], 0
        for u in UM.finditer(m[1]):
            n = int(u[1].replace(".", "") or 0)
            if re.fullmatch(r"\s+(?:a|ao|à)\s+", m[1][fim:u.start()], re.I) and numeros and not u[2] and 0 < n - numeros[-1][0] <= 40:
                numeros += [(k, "") for k in range(numeros[-1][0] + 1, n)]
            numeros.append((n, (u[2] or "").upper()))
            fim = u.end()
        artigos = [f"Art. {n}{'-' + l if l else ''}" for n, l in numeros if n]
        partes = [(f"§ {p[1] or p[3]}{'-' + p[2] if p[2] else ''}" if p[1] or p[3] else "Parágrafo Único" if p[4] else f"Inciso {p[5].upper()}{'-' + p[6] if p[6] else ''}" if p[5] else "Caput")
                  for p in PARTE.finditer(antes)]
        if len(artigos) == 1 and len(partes) == 1:
            saida.append(f"{artigos[0]}, {partes[0]}")
        else:
            saida += artigos
    saida += [("Anexo " + (m[1].upper() if m[1] and m[1].lower() not in ("único", "unico") else "Único" if m[1] else "") + (f"-{m[2].upper()}" if m[2] else "")).strip() for m in ANEXO.finditer(trecho)]
    return list(dict.fromkeys(saida))


def ler_objetos(resto):
    """As normas citadas em sequência como objeto do verbo: [(alvo, trecho antes dela, aprovou um regulamento?, resto do texto)]. `alvo` é (tipo, número, data, ano)."""
    saida, cursor = [], 0  # cursor: onde começa o que ainda não foi lido
    while True:
        m = min(filter(None, (NORMA.search(resto, cursor), CONSTITUICAO.search(resto, cursor))), key=lambda x: x.start(), default=None)
        if not m:
            break
        objeto = resto[cursor:m.start()]
        regulamento = APROVADO.search(objeto)
        fim = FIM.search(objeto[:regulamento.start()] if regulamento else objeto)
        while fim and regulamento and fim["solto"]:
            fim = FIM.search(objeto[:regulamento.start()], fim.end())
        if fim or VERBO.search(objeto) or "federal" in resto[m.end():m.end() + 12].lower():
            break
        if m.re is CONSTITUICAO:
            saida.append((("constituicao", "", "", ""), objeto, False, m.end()))
            cursor = m.end()
        else:
            tipo = tipo_citado(m["tipo"])
            saida.append(((tipo, numero_puro(m["numero"], m["letra"] or ""), *data_citada(m)), objeto, bool(regulamento), m.end()))
            cursor = m.end()
            while (s := SEGUNDA.match(resto, cursor)) and data_citada(s)[1]:
                saida.append(((tipo, numero_puro(s["numero"], s["letra"] or ""), *data_citada(s)), "" if re.fullmatch(INTEIRA, objeto, re.I) else "?", bool(regulamento), s.end()))
                cursor = s.end()
        if not re.match(r"\s*(?:,|e\b|,\s*e\b|bem como\b)", resto[cursor:]):
            break
    return saida


INTEIRA = (r"[\s,:]*(?:e\s*,?|bem como\s*)?(?:parcialmente\s+|integralmente\s+|totalmente\s+|expressamente\s+|em\s+todos\s+os\s+seus\s+termos,?\s*)?(?:[ao]s?\s*)?(?:presentes?\s*|seguintes?\s*:?\s*)?"
           r"(?:disposto\s+n[ao]s?\s*)?")


def classificar(relacao, objeto, regulamento):
    """(relação, dispositivos) ou None: "revoga" + "o art. 5º da" é a revogação do artigo; "acrescenta" + "inciso ao art. 10 da" muda o art. 10."""
    onde = [] if objeto == "?" else dispositivos(objeto)
    if regulamento or OUTRO_TEXTO.search(objeto):  # o artigo é do regulamento, não do decreto que o aprovou
        return None if relacao == "regulamenta" else ("altera", [])
    if relacao == "revoga":
        if objeto != "?" and re.fullmatch(INTEIRA, objeto, re.I) and "parcialmente" not in objeto.lower():
            return "revoga", [""]
        return ("revoga", onde) if onde and tudo_revogado(objeto, onde) else ("altera", onde)
    if relacao == "acrescenta" and not nasce_ali(objeto, onde):
        return "altera", onde
    return relacao, onde


def tudo_revogado(objeto, onde):
    """Em "revoga as alíneas a e b do art. 5º" e "revoga os §§ 1º e 2º do art. 8º" o artigo continua: só muda."""
    if any("," in d for d in onde):
        return len(onde) == 1 and not re.search(r"al[íi]nea|\bitens?\b|\bitem\b|\bletras?\b|express[ãa]o|express[õo]es|n[úu]mero", objeto, re.I)
    return re.match(r"[\s,:]*(?:e\s*,?\s*)?(?:[oa]s?\s+)?(?:arts?\b|artigos?\b|anexos?\b)", objeto, re.I) is not None and not re.search(
        r"par[áa]grafo|§|inciso|al[íi]nea|\bitens?\b|\bitem\b|\bletras?\b|\bcaput\b|express[ãa]o", objeto, re.I)


def sem_os_de_fora(texto):
    """O SINJ-DF põe entre colchetes a ementa que ele mesmo escreveu. Sai o par que abre a frase; os de dentro contam outra norma: "Altera a Portaria nº 5 [que cria o comitê]"."""
    texto = texto.strip(" .")
    if texto[:1] != "[":
        return texto
    nivel = 0
    for i, c in enumerate(texto):
        nivel += (c == "[") - (c == "]")
        if not nivel:
            return texto[1:i] + texto[i + 1:]
    return texto[1:]


# a alínea “e”, os itens "1" e "2.1", o inciso ‘XI-A’: as aspas são da letra ou do número, não de uma citação
LETRA_ENTRE_ASPAS = re.compile(r"[“\"‘'’]([a-z]{1,2}|[IVXLCDM]{1,7}(?:-[A-Z])?|\d{1,3}(?:\.\d{1,3}){0,3})[”\"’'‘]", re.I)


def sem_citacao(texto):
    """A frase com as aspas e os parênteses vazios. O que vai dentro é o nome ou a ementa de outra norma: 'Altera a Lei nº 5, que "Dispõe sobre X, revoga a Lei nº 4"'."""
    texto = LETRA_ENTRE_ASPAS.sub(r"\1", texto.strip(" ."))
    if texto[:1] in ("\"", "“") and (texto.count("\"") + texto.count("“") + texto.count("”") == 1 or re.fullmatch(r"[\"“][^\"“”]*[\"”]", texto)):
        texto = texto.strip("\"“”")
    texto = re.sub(r"“[^”]*(?:”|$)|\"[^\"]*(?:\"|$)", '""', texto)
    antes = None
    while texto != antes:  # de dentro para fora: "[que regulamenta a Lei nº 4 [que cria o fundo]]"
        antes, texto = texto, re.sub(r"\([^()\[\]]+(?:\)|$)|\[(?:[^\[\]()]|\(\))*(?:\]|$)", "()", texto)
    return texto


def da_frase(texto, confirma=lambda relacao, numero: False):
    """[(relação, tipo da norma citada ou "constituicao", número, data, ano, dispositivos)] da ementa, ou da rubrica.

    Depois de "que", o verbo pode ser de outra norma: "Altera a Lei nº 5, de 1990, que cria o fundo e revoga a Lei nº 4, de 1980". Só vale se confirma(), que procura nos artigos."""
    if not AGE.search(texto):
        return []
    texto = re.sub(r"\s+", " ", re.sub(r"(?<=\b[Nn])\]|[*_~\\]+", "", texto)).strip()  # "LEI COMPLEMENTAR N] 827"
    texto = sem_citacao(sem_os_de_fora(texto)).strip(" \"“”'‘’.[]")
    saida, pendentes = [], []
    for v in VERBO.finditer(texto):
        antes = texto[:v.start()]
        relacao = next(n for n, _ in VERBOS if v[n])
        duvida = v["antes"].strip()[:1] not in ("", ";", ".") and re.search(r"\bque\b", antes, re.I)
        # em "que altera e acrescenta dispositivos da Lei" os dois verbos são da outra norma, e os artigos desta a citam sem mudá-la
        if DE_OUTRO.search(antes) or duvida and (v["antes"].strip(" ,")[:1].lower() == "e" and relacao != "revoga" or CADEIA.search(antes)):
            pendentes = []
            continue
        resto = texto[v.end():]
        achados = ler_objetos(resto)
        if not achados:  # "altera o art. 5º e revoga o art. 6º da Lei...": o primeiro verbo tem o objeto do segundo
            outro = VERBO.search(resto)
            pendentes = pendentes + [(relacao, resto[:outro.start()])] if outro and not FIM.search(resto[:outro.start()]) and outro["antes"].strip(" ,") in ("e", "") else []
            continue
        for r, trecho in pendentes:
            c = classificar(r, trecho, achados[0][2]) if dispositivos(trecho) or r == "altera" else None
            if c and c != ("revoga", [""]) and not (duvida and not confirma(r, achados[0][0][1])):
                saida.append((c[0], *achados[0][0], c[1]))
        pendentes = []
        for alvo, objeto, regulamento, _fim in achados:
            c = classificar(relacao, objeto, regulamento)
            if c and not (duvida and not confirma(relacao, alvo[1])):
                saida.append((c[0], *alvo, c[1]))
    return saida


MUDA = r"(?:alter|modific|acresc|inclu|adit|revog|unific|introduz|suprim)\w*"
CADEIA = re.compile(rf"\bque\s+{MUDA}(?:(?:\s*,\s*|\s+e\s+){MUDA})*$", re.I)
AGE = re.compile(r"\b(?:alter|modific|reda[çc]|acresc|adit|adicion|inclu|inser|introdu|revog|regulament|promove|efetua|procede|faz\b)", re.I)
ARTIGO = re.compile(r"^[ \t>*_#]*(?:art(?:igo)?\b\.?\s*\d[\d.]*\s*[º°ªo]?(?:-[A-Z]{1,2}\b)?|par[áa]grafo\s+[úu]nico|§\s*\d+\s*[º°o]?)[ \t*_.:–—-]*", re.I)
ITEM = re.compile(r"^[ \t>*_-]*(?:[IVXLC]{1,7}|[a-z]|\d{1,2}(?:\.\d{1,2})?)\s*[-–—.)][ \t*_]*(?=\S)")
REVOGA_SE = re.compile(r"(?:revogam-se|revoga-se|(?:ficam?|s[ãa]o|[ée]|est(?:á|ão))\s*,?\s*(?:(?:expressamente|tamb[ée]m|igualmente|ainda|assim|totalmente|integralmente|desde\s+j[áa]|(?:a\s+(?:partir|contar)|em)\s[^,;]{4,40}),?\s+)*revogad[oa]s?)\b[\s,]*"
                       r"(?:(?:a\s+(?:partir|contar)\s[^,;]{4,40}|expressamente|a\s+saber),?\s*)?", re.I)
CONTRARIO = re.compile(r"^[\s,]*(?:todas\s+)?as\s+(?:demais\s+)?disposi[çc][õo]es\s+(?:legais\s+)?em\s+contr[áa]rio(?:[\s,]*(?:e\s*,?\s*)?(?:(?:em\s+)?especial(?:mente)?|notadamente|particularmente|inclusive|designadamente|nomeadamente)|\s*,?\s*(?:bem\s+(?:como|assim)|e))[\s,:]*", re.I)
PASSA = re.compile(r"[^;:]{0,320}?\b(?:passam?\s+a\s+(?:vigorar|viger|vig[êe]r|ter|constar|conter)|ficam?\s+(?:assim\s+)?(?:alterad|acrescid|modificad|redigid)[oa]s?|vigorar[ãa]o?\s+com)", re.I)
# "Passam a vigorar com a seguinte redação os dispositivos adiante indicados da Lei nº 1.234, de 1990:"
REDACAO = re.compile(r"(?:passam?\s+a\s+(?:vigorar|viger|vig[êe]r|ter)|(?:fica|[ée])\s+dada)\b[^;:.]{0,90}?(?:reda[çc][ãa]o(?:\s+(?:que\s+se\s+segue|a\s+seguir|abaixo|adiante))?|altera[çc][õo]es)?,?\s+(?=(?:[oa]s?|aos?|[àa]s?)\s)(?!as?\s+(?:seguintes?\s+)?(?:reda|altera|modifica))", re.I)
FICA = re.compile(r"(?:ficam?|s[ãa]o|[ée])\s+(?:(?P<acrescenta>acrescentad|acrescid|inclu[íi]d|adicionad|inserid)|(?P<altera>alterad|modificad|introduzid|procedid|promovid))[oa]s?\b|(?:(?P<acrescenta2>acrescentam?|acrescem?|incluem?|inclua|acresça)|alteram?|modificam?)(?:m?-se)\b", re.I)


# o OCR põe aspas no lugar do "º": 'Art. 1" O Conselho', '§ 2" Nos locais', 'a Lei n" 8.691'. A aspa que fecha uma citação vem antes de pontuação ou de "(NR)"
VIGOR = re.compile(r"(?i)\best[ae] (?:lei|decreto|resolu[çc][ãa]o|portaria|emenda|ato)\b[^.;\n]{0,40}\bentrar?[áa]? em vigor")
NUMERO_DO_ARTIGO = re.compile(r"(?i)([ \t>*_#]*|[^\n]*?[\"“]\s*)art(?:igo)?\b\s?\.?\s*(\d{1,3}|[úu]nico)")
ORDINAL_DO_OCR = re.compile(r"(?i)(?:\bart(?:igo)?\.?|§|^[ \t>*_#]*ar.{0,3}?\.?)\s*\d{1,3}\s?[\"”](?=\**\s+[\w-])|\bn\s?[\"”](?=\s*\d)")


def paragrafos(corpo):
    """Os parágrafos do corpo fora de aspas. O texto novo da norma alterada vem entre aspas, e o que ele revoga não é esta norma que revoga.

    O OCR perde e inventa aspas. Por isso o artigo que continua a numeração desta norma, e não a do texto citado, é dela mesmo com a citação aberta."""
    aberta, proprio, citado = False, 0, None
    for p in re.split(r"\n[ \t]*\n", re.sub(r"~~.*?~~", "", corpo, flags=re.S)):
        a = NUMERO_DO_ARTIGO.match(p)
        numero = (int(a[2]) if a[2].isdigit() else 1) if a else None
        na_frente = bool(a) and not a[1].strip(" \t>*_#")
        if aberta and na_frente and (proprio < numero <= proprio + 2 and (citado is None or numero != citado + 1) or numero > proprio and VIGOR.search(p[:160])):
            aberta = False
        estava = aberta
        contadas = ORDINAL_DO_OCR.sub(" ", p)
        abre, fecha, retas = contadas.count("“"), contadas.count("”"), contadas.count('"')
        aberta = abre > fecha or aberta and fecha <= abre if abre or fecha else aberta != bool(retas % 2)
        if na_frente and not estava:
            proprio, citado = max(proprio, numero), None
        if aberta:  # o último artigo do texto citado: 'a seguinte redação: "Art. 5º ...'
            dentro = re.findall(r"(?i)[\"“]\s*art(?:igo)?\b\s?\.?\s*(\d{1,3})", p)
            citado = numero if estava and na_frente else int(dentro[-1]) if dentro else citado
        if not estava and not re.match(r"[ \t>*_#]*[\"“'‘]", p):
            yield p


def do_corpo(corpo):
    """O mesmo que da_frase(), dos artigos: os que alteram outra norma e a cláusula revogatória."""
    saida, itens = [], False  # itens: a cláusula revogatória está aberta à espera dos incisos
    for p in paragrafos(corpo):
        a = ARTIGO.match(p)
        i = None if a else ITEM.match(p)
        if not a and not (i and itens):
            itens = itens and not p.strip()
            continue
        texto = re.sub(r"\s+", " ", re.sub(r"[*_\\]+", "", p[(a or i).end():])).strip()
        if a:
            itens = False
            r = REVOGA_SE.match(texto)
            if not r:
                saida += artigo_que_altera(texto)
                continue
            texto = CONTRARIO.sub("", texto[r.end():])
            itens = texto.rstrip().endswith(":")
        for pedaco in re.split(r";\s*(?:e\s+)?(?:[IVXLC]+\s*[-–—.)]|[a-z]\s*\))?", texto):
            pedaco = re.sub(r"^\s*(?:[IVXLC]{1,7}|[a-z]|\d{1,2})\s*[-–—)]\s*", "", re.sub(r"^.{0,60}?:\s*(?=[IVXLCaoAO])", "", pedaco) if a else pedaco)
            for alvo, objeto, regulamento, fim in ler_objetos(pedaco):
                c = classificar("revoga", objeto, regulamento)
                if c[1] == [""] and RESSALVA.search(re.split(r"\bque\b|\. ", pedaco[fim:])[0]):
                    c = "altera", []
                if c[1] or regulamento:
                    saida.append((c[0], *alvo, c[1]))
    return saida


def artigo_que_altera(texto):
    """"O art. 5º da Lei nº 1.234, de 1990, passa a vigorar..." e "Fica acrescentado o § 3º ao art. 5º da Lei nº 1.234, de 1990"."""
    f = FICA.match(texto) or REDACAO.match(texto)
    achados = ler_objetos(texto[f.end():] if f else texto[:600])
    if not achados or not f and not PASSA.match(texto[achados[-1][3]:]):
        return []
    saida = []
    for alvo, objeto, regulamento, _fim in achados:
        c = classificar("acrescenta" if f and f.re is FICA and (f["acrescenta"] or f["acrescenta2"]) else "altera", objeto, regulamento)
        saida.append((c[0], *alvo, c[1]))
    return saida


def rubrica(corpo):
    """A frase que faz as vezes da ementa quando o cabeçalho não a traz: o parágrafo, antes do primeiro artigo, que começa pelo verbo."""
    for p in re.split(r"\n[ \t]*\n", corpo[:4000]):
        if ARTIGO.match(p):
            break
        texto = re.sub(r"[*_#>\\]+", "", p).strip(" \n\t\"“”'")
        if VERBO.match(texto) and len(texto) < 1200:
            return texto
    return ""


def nasce_ali(objeto, onde):
    """Em "acrescenta o art. 5º-A à lei" e "acrescenta o § 3º ao art. 10" o dispositivo citado é o novo; em "acrescenta inciso ao art. 10", não."""
    if not onde or len(onde) > 1 and any("," in d for d in onde):
        return False
    if all("," in d for d in onde):
        return True
    return re.match(r"\s*(?:mais\s+)?(?:[oa]s?\s+)?(?:arts?\b|artigos?\b|anexos?\b)", objeto, re.I) is not None and not re.search(r"\b(?:ao|aos|no|nos|do|dos)\s+(?:arts?\b|artigos?\b|anexos?\b)", objeto, re.I)


def tipo_citado(tipo):
    t = re.sub(r"\s+", " ", sem_acento(tipo)).replace("–", "-").replace(" - ", "-").replace("decreto lei", "decreto-lei")
    for plural, um in (("leis", "lei"), ("decretos", "decreto"), ("complementares", "complementar"), ("resolucoes", "resolucao"), ("instrucoes", "instrucao"), ("deliberacoes", "deliberacao"),
                       ("delegadas", "delegada"), ("promulgadas", "promulgada"), ("legislativos", "legislativo"), ("portarias", "portaria"), ("normativas", "normativa")):
        t = re.sub(rf"\b{plural}\b", um, t)
    return "emenda constitucional" if t.startswith("emenda") else "decreto-lei" if re.fullmatch(r"decreto ?- ?lei", t) else "lei" if t.startswith("lei ordinaria") else t


# O cadastro que não é o ato: a correção da publicação e a parte vetada que a Assembleia promulgou depois.
CORRIGENDA = re.compile(r"\b(?:corrigenda|errata|retifica[çc][ãa]o)\b|\bonde se l[êeé]\b|\b(?:partes?|dispositivos?|textos?)\s+vetad[oa]s?\b|\bvetad[oa]s?\s+pel[oa]\b[^.;]{0,80}\bmantid[oa]s?\b", re.I)
TITULO_E_AVISO = re.compile(r"\A\s*# [^\n]*\n+(?:> [^\n]*\n+)*")


def sequencias(texto):
    """As sequências de quatro palavras do texto, contadas: medem quanto dois textos têm em comum."""
    palavras = re.findall(r"\w+", sem_acento(texto.lower()))
    return collections.Counter(tuple(palavras[i:i + 4]) for i in range(max(1, len(palavras) - 3)))


class Indice:
    """Acha a norma da UF pelo tipo, número e data. De duas com os mesmos dados não dá para saber, a não ser que sejam o mesmo ato em dois cadastros da
    fonte (a publicação e a republicação): aí valem as duas. Nos atos que cada órgão numera por si, desempata o órgão de quem cita. `texto` devolve o
    corpo de uma norma pelo caminho, e `orgao`, o órgão que a fez ("see", "ses_cg"), ou None."""

    def __init__(self, texto=None, orgao=None):
        self.exatas, self.pelo_ano, self.constituicao, self.datas, self.texto, self.lidas = {}, {}, {}, {}, texto, {}
        self.orgao = functools.lru_cache(maxsize=None)(orgao or (lambda caminho: None))

    def por(self, caminho, numero, data):
        uf, pasta = caminho.split("/")[:2]
        if pasta in ("constituicao", "lei-organica"):
            self.constituicao[uf] = None if uf in self.constituicao else caminho
        n = numero_puro(numero)
        if not n:
            return
        self.datas[caminho] = data[:10]
        ano = data[:4] or next((p for p in caminho.split("/") if re.fullmatch(r"\d{4}", p)), "")
        for indice, quando in ((self.exatas, data[:10]), (self.pelo_ano, ano)):
            if quando:
                chave = uf, pasta, n, quando
                indice.setdefault(chave, []).append(caminho)

    def do_orgao(self, caminhos, quem, so_o_ano):
        """O ato do órgão de `quem`, entre os de mesmo número. Um só serve ainda que seja de outro órgão, que muda de nome ("sef", "sefp", "seec"),
        a não ser que a citação só dê o ano."""
        meu = self.orgao(quem) if quem else None
        if len(caminhos) == 1:
            dele = self.orgao(caminhos[0]) if so_o_ano and meu and caminhos != [""] else None
            return [] if dele and dele.split("_")[0] != meu.split("_")[0] else caminhos
        do_mesmo = [c for c in caminhos if meu and self.orgao(c) == meu]
        return do_mesmo if len(do_mesmo) == 1 else []

    def do_ato(self, caminhos):
        """Os cadastros do ato citado, ou [] se são atos diferentes. A corrigenda só conta o que mudou na publicação: não é o ato."""
        if len(caminhos) == 1:
            return caminhos
        if not self.texto or len({self.datas[c] for c in caminhos}) > 1:
            return []
        chave = tuple(caminhos)
        if chave not in self.lidas:
            textos = {c: self.texto(c) for c in caminhos}
            atos = [c for c in caminhos if not CORRIGENDA.search(TITULO_E_AVISO.sub("", textos[c])[:900])] or caminhos
            # A republicação pode mudar muito o texto, mas abre com a mesma epígrafe, ementa e preâmbulo. Só o número e a data não bastam: São Paulo
            # cadastra sem a letra o 19.347 e o 19.347-A.
            aberturas = [sequencias(TITULO_E_AVISO.sub("", textos[c])[:900]) for c in atos]
            iguais = any(all(sum((a & b).values()) >= 0.6 * sum((a | b).values()) for i, a in enumerate(partes) for b in partes[:i]) for partes in (aberturas, [sequencias(textos[c]) for c in atos]))
            self.lidas[chave] = atos if iguais else []
        return self.lidas[chave]

    def achar(self, uf, tipo, numero, data, ano, quem=None):
        """Os caminhos da norma que `quem` cita: nenhum, um ou os vários cadastros do mesmo ato."""
        if tipo == "constituicao":
            return [self.constituicao[uf]] if self.constituicao.get(uf) else []
        if not numero:
            return []

        def escolher(caminhos, so_o_ano):
            return self.do_orgao(caminhos, quem, so_o_ano) if tipo in POR_ORGAO else self.do_ato(caminhos)
        for pasta in PASTAS[tipo]:
            if data and (achadas := escolher(self.exatas.get((uf, pasta, numero, data), [""]), False)) and achadas != [""]:
                return achadas
        if data and tipo in POR_ORGAO:  # cada órgão tem a sua numeração: a do mesmo número e outra data pode ser de outro
            return []
        for pasta in PASTAS[tipo][:MESMA_SERIE.get((uf, tipo), 1)]:
            if ano and (achadas := escolher(self.pelo_ano.get((uf, pasta, numero, ano), [""]), True)) and achadas != [""]:
                return achadas
        return []


# "https://www.sinj.df.gov.br/sinj/Norma/7eb6…/see_secex_prt_16_2023.html": o órgão vem antes do tipo no nome do arquivo do SINJ-DF
ORGAO_NO_ARQUIVO = re.compile(r'(?m)^fonte: "https?://www\.sinj\.df\.gov\.br/[^"]*/([a-z_]+?)_(?:prt|poc|res|int|dlb|ors|[a-z]{3})_[^/"]*"')


def ligar(uf, normas, texto=None, orgao=None):
    """[(caminho, número, data, o que faz)] das normas da UF -> (registros, contagem, citadas que faltam)."""
    indice = Indice(texto, orgao)
    for caminho, numero, data, _faz in normas:
        indice.por(caminho, numero, data)
    datas = {c: d for c, _n, d, _f in normas}
    registros, conta, faltam = [], collections.Counter(), collections.Counter()
    for caminho, _numero, data, faz in normas:
        registro = {}
        for relacao, tipo, numero, dia, ano, onde in faz:
            alvos = indice.achar(uf, tipo, numero, dia, ano, caminho)
            if not alvos:
                conta["fora do acervo"] += 1
                if ano and numero:
                    faltam[tipo, numero, dia or ano] += 1
                continue
            if caminho in alvos or tipo != "constituicao" and data and datas.get(alvos[0]) and datas[alvos[0]] > data:
                conta["ela mesma ou mais nova"] += 1
                continue
            for alvo in alvos:
                ja = registro.setdefault(relacao, {}).setdefault(alvo, [])
                ja += [d for d in onde if d not in ja]
        # a mudança sem dispositivo já está nas outras, e quem revoga a norma inteira não a altera
        revogadas = {a for a, o in registro.get("revoga", {}).items() if "" in o}
        for alvo in revogadas:
            registro["revoga"][alvo] = [""]
        for relacao in ("altera", "acrescenta"):
            for alvo in list(registro.get(relacao, {})):
                if alvo in revogadas:
                    del registro[relacao][alvo]
            if relacao in registro and not registro[relacao]:
                del registro[relacao]
        if registro:
            registros.append({"norma": caminho, **{r: registro[r] for r in ("altera", "acrescenta", "revoga", "regulamenta") if r in registro}})
            conta.update({r: len(a) for r, a in registro.items()})
    return registros, conta, faltam


def ler(raiz, uf, mais=None):
    """(caminho sem estaduais/ e .md, número, data, o que faz) das normas da UF. As de `mais`, a pasta de trabalho de um PR, entram junto e valem no lugar
    das do mesmo caminho em `raiz`."""
    if mais:
        novas = {n[0]: n for n in ler(mais, uf)}
        return sorted([n for n in ler(raiz, uf) if n[0] not in novas] + list(novas.values()), key=lambda n: n[0].split("/"))
    base = os.path.join(raiz, "estaduais")
    normas = []
    for pasta, pastas, arquivos in os.walk(os.path.join(base, uf)):
        pastas[:] = sorted(p for p in pastas if not p.startswith("_"))
        for nome in sorted(a for a in arquivos if a.endswith(".md")):
            arquivo = os.path.join(pasta, nome)
            with open(arquivo, encoding="utf-8") as f:
                cabecalho, _, corpo = f.read().partition("\n---\n")
            valor = {}
            for campo in ("numero", "data", "ementa"):
                m = re.search(rf"(?m)^{campo}: (.*)$", cabecalho)
                v = m[1].strip() if m else ""
                valor[campo] = json.loads(v) if len(v) > 1 and v[0] == v[-1] == '"' else v
            normas.append((os.path.relpath(arquivo, base)[:-3].replace(os.sep, "/"), valor["numero"], valor["data"], o_que_faz(valor["ementa"], corpo, valor["numero"])))
    return normas


# o que vem antes do tipo e do número da norma citada, quando o artigo só trata de uma parte dela
PARTE_DELA = re.compile(r"\b(?:al[íi]neas?|incisos?|ite(?:m|ns)|letras?)\b[^.;]*$|\bdesigna[çc](?:[ãa]o|[õo]es)\b[^.;]*\bpel[ao]s?\b[^.;]*$", re.I)
EPIGRAFE = re.compile(r"[\s\"“*\[]*(?:lei|decreto|resolu[çc][ãa]o|emenda|portaria)\b[a-zà-ú \t-]*?\s*n\s?[.º°ºo]*\s*(\d[\d. ]*\d|\d)", re.I)
FEITO = {"revoga": r"revog|sem efeito", "regulamenta": r"regulament"}


def nos_artigos(corpo):
    """confirma() de da_frase: diz se os artigos citam a norma perto do que se diz que esta faz com ela."""
    inicio = next((m.start() for m in re.finditer(r"(?mi)^[ \t>*_#]*(?:art(?:igo)?\b|a r t)\s?\.?\s*(?:1(?!\d)|[úu]nico)", corpo)), None)
    artigos = re.sub(r"\s+", " ", corpo[inicio:]) if inicio is not None else ""

    def confirma(relacao, numero):
        if not numero:
            return False
        citada = r"(?<![\d.])0*" + r"\.?".join(re.sub(r"\D", "", numero)) + r"(?!\.?\d)"
        if relacao == "só uma parte":
            citacoes = [artigos[max(0, m.start() - 200):m.start()] for m in re.finditer(citada, artigos)]
            return bool(citacoes) and all(PARTE_DELA.search(c) for c in citacoes)
        return any(re.search(FEITO.get(relacao, r"alter|modific|reda[çc]|acresc|acrescent|inclu|adit|vigorar|substitu"), artigos[max(0, m.start() - 1500):m.end() + 150], re.I)
                   for m in re.finditer(citada, artigos))
    return confirma


def o_que_faz(ementa, corpo, numero=""):
    epigrafe = EPIGRAFE.match(re.sub(r"\b([A-Z]) (?=[A-Z]\b(?!\s?[.°]))", r"\1", ementa[:60]))  # "D E C R E T O"
    if epigrafe and numero and re.sub(r"\D", "", epigrafe[1]).lstrip("0") != re.sub(r"\D", "", numero).lstrip("0"):
        ementa = ""  # a ficha traz a ementa de outro ato
    nos, do = nos_artigos(corpo), do_corpo(corpo)
    da = da_frase(ementa or rubrica(corpo), nos)
    inteiras = {(tipo, n) for relacao, tipo, n, _dia, _ano, onde in do if relacao == "revoga" and onde == [""]}
    # "revoga a Resolução nº 160", diz a ementa; o artigo só revoga a designação "efetivada pela alínea c do inciso XXI da Resolução nº 160"
    return [("altera", *x[1:5], []) if x[0] == "revoga" and x[5] == [""] and (x[1], x[2]) not in inteiras and nos("só uma parte", x[2]) else x for x in da] + do


def uma_uf(raiz, uf, mais=None):
    normas = ler(raiz, uf, mais)

    def inteira(caminho):
        return next(a for a in (Path(r, "estaduais", caminho + ".md") for r in (mais, raiz) if r) if a.exists()).read_text(encoding="utf-8")

    def texto(caminho):
        return inteira(caminho).split("\n---\n", 1)[1].lstrip("\n").split("\n\n", 1)[-1]

    def orgao(caminho):
        achado = ORGAO_NO_ARQUIVO.search(inteira(caminho)[:3000])
        return achado[1] if achado else None
    return uf, len(normas), *ligar(uf, normas, texto, orgao if uf == "DF" else None)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--uf", action="append", help="só estas UFs")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--faltam", type=Path, help="grava aqui as normas citadas que o acervo não tem")
    ap.add_argument("--raiz", type=Path, default=RAIZ, help="o acervo a ler")
    ap.add_argument("--mais", type=Path, help="outra raiz, com as normas novas ou mudadas que o acervo ainda não tem")
    ap.add_argument("--saida", type=Path, help="onde gravar (padrão: estaduais/_relacoes da raiz)")
    args = ap.parse_args(argv)
    ufs = args.uf or sorted((p.name for p in (args.raiz / "estaduais").iterdir() if re.fullmatch(r"[A-Z]{2}", p.name)), key=lambda u: u not in ("SP", "PR", "MG", "DF"))
    total, ausentes = collections.Counter(), []
    with concurrent.futures.ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as executor:
        for uf, quantas, registros, conta, faltam in executor.map(uma_uf, [args.raiz] * len(ufs), ufs, [args.mais] * len(ufs)):
            total.update(conta)
            ausentes += [[n, uf, *citada] for citada, n in faltam.items()]
            print(uf, quantas, "normas,", len(registros), "agem", dict(sorted(conta.items())), flush=True)
            if args.gravar:
                saida = (args.saida or args.raiz / "estaduais" / "_relacoes") / f"{uf}.jsonl"
                saida.parent.mkdir(parents=True, exist_ok=True)
                saida.write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in registros), encoding="utf-8")
    print("total", dict(sorted(total.items())))
    if args.faltam:
        args.faltam.write_text(json.dumps(sorted(ausentes, key=lambda x: (-x[0], x[1:])), ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
