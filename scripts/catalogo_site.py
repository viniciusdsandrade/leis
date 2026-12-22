#!/usr/bin/env python3
"""Gera os dados do site de consulta ao acervo (a pasta `site/`, publicada no GitHub Pages).

O site é estático: navega pelas pastas do acervo, lista as normas de cada pasta, busca palavras
no título e na ementa e abre o texto, lido do raw.githubusercontent.com no commit do catálogo.
Este script produz o catálogo e o índice de busca que o site consome.

Lê o acervo direto do git, sem checkout: a lista de arquivos vem de `git ls-tree` e o cabeçalho
de cada norma, de `git cat-file --batch`. No CI o clone é parcial (sem blobs): com
--buscar-ausentes, o script baixa do origin, em lotes, só os blobs que faltam no --cache. O
cache guarda o que foi extraído de cada blob, pelo id do blob, e torna a atualização incremental.

    python3 -I scripts/catalogo_site.py --saida /tmp/site --estatico site
    python3 -I scripts/catalogo_site.py --saida "$RUNNER_TEMP/site" --estatico site \\
        --cache "$RUNNER_TEMP/catalogo.jsonl.gz" --buscar-ausentes

Saída, dentro de --saida (com --estatico, os arquivos do site vão junto):

    dados/atual.json                 a versão publicada; o site o lê sem cache
    dados/<versão>/estado.json       commit, datas, totais e parâmetros da busca
    novidades.xml                    feed Atom das normas federais mais recentes (só com --estatico)
    dados/<versão>/arvore.json       árvore de pastas, com contagens e intervalos de ids
    dados/<versão>/datas.json        ano e vigência de cada norma, em sequências na ordem dos ids
    dados/<versão>/p/<pasta>.json.gz    normas da pasta (`p/_raiz.json.gz` para a Constituição)
    dados/<versão>/r/<pasta>.json.gz    relações das normas da pasta com as outras (só na pasta federal)
    dados/<versão>/b/<prefixo>.json.gz  índice invertido dos termos com o mesmo prefixo
    dados/<versão>/t/<termo>.json.gz    lista de um termo frequente
    *.html, sitemap.xml, llms.txt…   a capa e as páginas das normas (paginas_site.py; só com --estatico)

O que há em p/, r/, b/ e t/ sai em gzip: são 550 MB abertos e 115 MB assim, e o GitHub Pages aceita 1 GB por site.

Ids: as pastas em pré-ordem, ordenadas pelos componentes do caminho, e, dentro de cada pasta, os
arquivos em ordem de nome. Assim cada subárvore é um intervalo contíguo de ids, o que dá ao
site o filtro por pasta e as facetas da busca sem dado extra.

Índice: cada termo tem uma lista crescente de valores id*2 + 1, se o termo está no título, no
número, no tipo, no ano, no município ou no órgão da norma, ou id*2, se só aparece no resumo.
A lista vai em diferenças sucessivas (o primeiro valor, depois cada um menos o anterior).
"""
import argparse
import collections
import datetime
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
from array import array
from xml.sax.saxutils import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(RAIZ, "scripts"))  # python3 -I não procura módulos na pasta do script
AREAS = {  # as pastas do acervo, na ordem em que o site as mostra, e o que há em cada uma
    "federal": "Leis, decretos, decretos-leis, medidas provisórias, emendas e atos institucionais, de 1808 a hoje.",
    "estaduais": "Constituições e legislação das 27 unidades da federação.",
    "municipais": "Leis orgânicas, leis, decretos e resoluções municipais.",
    "reguladores": "Atos de agências, conselhos e ministérios: CONTRAN, ANVISA, Receita, Banco Central…",
    "jurisprudencia": "Súmulas, repercussão geral, recursos repetitivos, incidentes de demandas repetitivas e controle concentrado, dos tribunais superiores, regionais e estaduais.",
    "tratados": "Tratados internacionais internalizados.",
}
SOLTOS = ("constituicao.md",)
PENDENCIAS = "scripts/dados/pendencias-integralidade-publicadas/"
RELACOES = "federal/_relacoes/"  # relacoes_federais.py
# as pastas federais das normas recentes, na ordem em que saem as do mesmo dia. Os decretos legislativos, quase todos de concessão de rádio, encheriam a lista
RECENTES = ("emendas-constitucionais", "leis-complementares", "leis-ordinarias", "medidas-provisorias", "decretos")
RECENTES_NA_CAPA, RECENTES_NO_FEED = 6, 60
LIMITE_RELACOES = 500  # relações listadas por norma: um decreto de 1991 revoga, sozinho, 49 mil
LETRA_DA_RELACAO = {"revoga": "r", "altera": "a", "acrescenta": "c", "regulamenta": "g", "retifica": "t", "consolida": "o", "sucede": "s", "menciona": "m",
                    "converte": "v"}
ROMANOS = ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))
ARTIGO_NA_BASE = r"Art\. ?(\d+(?:\.\d{3})*)[º°]?(?:-([A-Z]{1,2}))?"

VERSAO_CACHE = "catalogo-site 1"
VERSAO_JULGADO = "2"        # de assunto_do_julgado(): mudando, só os julgados são lidos de novo, e não o acervo
VERSAO_FEDERAL = "2"        # do que só vale para as normas federais (forca_legal_fonte): mudando, só elas são lidas de novo
VERSAO_TERMOS = 2           # regras de termos() e formato do índice; o site confere antes de buscar
LIMITE_CABECALHO = 16384    # bytes lidos do começo de cada norma
LIMITE_RESUMO = 300         # caracteres do resumo nas listas do site
LIMITE_INDICE = 1000        # caracteres da ementa que entram no índice
PREFIXO = 3                 # termos com o mesmo prefixo dividem um arquivo do índice
LIMITE_BALDE = 20000        # lista de ids maior que isso (em JSON) vai para arquivo próprio
TENTATIVAS = 3              # pedidos de git fetch por lote em --buscar-ausentes

# Marcas de cada norma, somadas num inteiro.
SEM_VIGOR = 1        # revogada ou sem vigor, segundo o cabeçalho
INICIO_DO_TEXTO = 2  # sem ementa: o resumo é o começo do texto
OCR = 4              # texto obtido por OCR
PENDENTE = 8         # no registro de pendências de integralidade

AREA_ROTULO = {
    "federal": "Federal", "estaduais": "Estadual", "municipais": "Municipal",
    "reguladores": "Reguladores", "jurisprudencia": "Jurisprudência", "tratados": "Tratados",
}
UF_ROTULO = {
    "AC": "Acre", "AL": "Alagoas", "AM": "Amazonas", "AP": "Amapá", "BA": "Bahia", "CE": "Ceará",
    "DF": "Distrito Federal", "ES": "Espírito Santo", "GO": "Goiás", "MA": "Maranhão",
    "MG": "Minas Gerais", "MS": "Mato Grosso do Sul", "MT": "Mato Grosso", "PA": "Pará",
    "PB": "Paraíba", "PE": "Pernambuco", "PI": "Piauí", "PR": "Paraná", "RJ": "Rio de Janeiro",
    "RN": "Rio Grande do Norte", "RO": "Rondônia", "RR": "Roraima", "RS": "Rio Grande do Sul",
    "SC": "Santa Catarina", "SE": "Sergipe", "SP": "São Paulo", "TO": "Tocantins",
}
PASTA_ROTULO = {
    "ajustes": "Ajustes", "alvaras-e-cartas": "Alvarás, cartas e proclamações da Corte", "assuncao-de-competencia": "Assunção de competência (IAC)", "atos-complementares": "Atos complementares", "atos-cotepe": "Atos COTEPE", "atos-declaratorios": "Atos declaratórios",
    "atos-institucionais": "Atos institucionais", "atos-normativos": "Atos normativos", "bitributacao": "Bitributação", "cartas-circulares": "Cartas circulares",
    "circulares": "Circulares", "codigo-tributario": "Código Tributário", "codigos": "Códigos",
    "constituicao": "Constituição", "constituicoes-historicas": "Constituições históricas",
    "controle-concentrado": "Controle concentrado", "convenios": "Convênios", "decretos": "Decretos",
    "decretos-legislativos": "Decretos legislativos", "decretos-lei": "Decretos-leis",
    "decretos-lei-complementares": "Decretos-leis complementares", "decretos-nao-numerados": "Decretos não numerados",
    "deliberacoes": "Deliberações", "despachos": "Despachos", "direitos-humanos": "Direitos humanos",
    "emendas-constitucionais": "Emendas constitucionais", "emendas-lei-organica": "Emendas à Lei Orgânica",
    "instrucoes-normativas": "Instruções normativas", "irdr": "Resolução de demandas repetitivas (IRDR)", "lei-organica": "Lei Orgânica",
    "leis-complementares": "Leis complementares", "leis-constitucionais": "Leis constitucionais",
    "leis-delegadas": "Leis delegadas", "leis-ordinarias": "Leis ordinárias", "leis-promulgadas": "Leis promulgadas",
    "medidas-provisorias": "Medidas provisórias", "oit": "Convenções da OIT",
    "orientacoes-jurisprudenciais": "Orientações jurisprudenciais", "outros-tribunais": "STM e TCU",
    "pareceres-normativos": "Pareceres normativos", "plano-diretor": "Plano Diretor", "portarias": "Portarias",
    "precedentes-normativos": "Precedentes normativos",
    "protocolos": "Protocolos", "provimentos": "Provimentos", "recomendacoes": "Recomendações",
    "regimentos": "Regimentos", "relevancia": "Relevância da questão federal", "regulamentos": "Regulamentos", "repercussao-geral": "Repercussão geral",
    "repetitivos": "Recursos repetitivos", "resolucoes": "Resoluções",
    "resolucoes-camara": "Resoluções da Câmara dos Deputados", "resolucoes-congresso": "Resoluções do Congresso Nacional",
    "resolucoes-senado": "Resoluções do Senado Federal", "sem-ano": "Sem ano",
    "solucoes-de-consulta": "Soluções de consulta", "sumulas": "Súmulas", "sumulas-vinculantes": "Súmulas vinculantes",
    "uniformizacao": "Uniformização de jurisprudência",
    # tribunais
    "stm": "STM", "tcu": "TCU",
}
ORGAO_ROTULO = {
    "atos-do-poder-executivo": "Atos do Poder Executivo", "bcb": "Banco Central e CMN",
    "cidades": "Ministério das Cidades", "comunicacoes": "Ministério das Comunicações",
    "conselhos-profissionais": "Conselhos profissionais", "cultura": "Ministério da Cultura",
    "defesa": "Ministério da Defesa", "editais-e-avisos": "Editais e avisos",
    "empreendedorismo": "Empreendedorismo", "entidades-de-fiscalizacao-dos-profission":
    "Entidades de fiscalização das profissões", "esporte": "Esporte", "fazenda": "Ministério da Fazenda",
    "gestao": "Gestão", "icmbio": "ICMBio", "igualdade-racial": "Igualdade Racial", "integracao": "Integração",
    "ministerio-da-cidadania": "Ministério da Cidadania", "ministerio-da-economia": "Ministério da Economia",
    "ministerio-da-industria-comercio-exterio": "Ministério da Indústria e Comércio Exterior",
    "ministerio-da-infraestrutura": "Ministério da Infraestrutura",
    "ministerio-da-mulher-da-familia-e-dos-di": "Ministério da Mulher, da Família e dos Direitos Humanos",
    "ministerio-da-seguranca-publica": "Ministério da Segurança Pública",
    "ministerio-do-desenvolvimento-regional": "Ministério do Desenvolvimento Regional",
    "ministerio-extraordinario-da-seguranca-p": "Ministério Extraordinário da Segurança Pública",
    "ms": "Ministério da Saúde", "mulheres": "Mulheres", "pesca": "Pesca", "planejamento": "Planejamento",
    "poder-judiciario": "Poder Judiciário", "poder-legislativo": "Poder Legislativo",
    "portos-aeroportos": "Portos e Aeroportos", "presidencia": "Presidência da República",
    "rfb": "Receita Federal", "secretaria-especial-da-cultura": "Secretaria Especial da Cultura",
    "transportes": "Transportes", "turismo": "Turismo",
}

STOP = frozenset("""
a o as os e de da do das dos em no na nos nas num numa um uma uns umas por para pra pelo pela pelos pelas
com sem que se ao aos ou sobre sua seu suas seus entre ate apos como mais nao sao ser sera este esta estes
estas esse essa isso the of and dispoe outras providencias art arts
""".split())
DIACRITICOS = re.compile("[̀-ͯ]")
# ASCII e espaço simples (o texto chega com os espaços normalizados): o mesmo comportamento das
# expressões de app.js, onde \b e \d só conhecem ASCII
MESES = "janeiro|fevereiro|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
DATA_NUMERICA = re.compile(r"\b\d{1,2}[/.-]\d{1,2}[/.-](\d{4})\b", re.A)
DATA_EXTENSO = re.compile("\\b\\d{1,2}[oº°]? ?de (?:%s) de (\\d{4})\\b" % MESES, re.A)
PONTO_MILHAR = re.compile(r"(\d)\.(?=\d{3}(?!\d))", re.A)
SEPARADOR = re.compile(r"[^a-z0-9]+")
ANO = re.compile(r"(?<!\d)(\d{4})(?!\d)", re.A)
REFERENCIA = re.compile(r'(\b(?:src|href)=")([^":?#]+\.(?:js|css))(")')

CAMPO = re.compile(r"^([A-Za-z_][\w-]*):[ \t]?(.*)$")
FIM_CABECALHO = re.compile(r"\n---[ \t]*\r?(?:\n|$)")
TITULO_MD = re.compile(r"^#\s+(.+?)\s*#*\s*$", re.M)
BLOCO_SEM_TEXTO = re.compile(r"<(style|script|head)\b.*?</\1\s*>", re.S | re.I)
ETIQUETA = re.compile(r"<[^>]*>")
MARCA_MD = re.compile(r"\\(?=[\\`*_{}\[\]()#+\-.!|~<>])|[*_~`]+|!?\[([^\]]*)\]\([^)]*\)")
ENTIDADE = re.compile(r"&(nbsp|amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+);")
PREAMBULO = re.compile(
    r"(?i)^(?:o|a)\s+(?:prefeit|president|governador|vice|secret[áa]ri|c[âa]mara|assembl|mesa|ministr|diretor)"
    r"|no uso d[ae]s? (?:suas )?atribui|fa[çc]o saber|decreta\s*:|promulgo|resolve\s*:|sanciono")
REVOGADA = re.compile(r"^(?:revogad|cancelad|anulad|caducad|extint|declarad[ao] (?:a )?inconstitucional|sem efeito|tornad[ao] sem efeito)")

# Jurisprudência. Na ação com mais de uma decisão, vale a ementa da primeira desta ordem (a de app.js).
DECISOES = ("MERITO", "REFERENDO", "MEDIDA_CAUTELAR", "QUESTAO_DE_ORDEM", "AGRAVO_REGIMENTAL",
            "EMBARGOS_DE_DECLARACAO", "OUTROS")
REGISTRO_JSON = re.compile(r"^```json\n(.*?)\n```", re.S | re.M)
SECAO_MD = re.compile(r"^#{2,3} (.+?)[ \t]*\n(.*?)(?=^#{1,3} |\Z)", re.S | re.M)
ROTULO_DO_JULGADO = re.compile(  # "SÚMULA 430", "SÚMULA TCU 1:", "E M E N T A:"
    r"^(?:S[ÚU]MULA(?:\s+TCU)?\s+(?:N\s*[º°o.]*\s*)?\d+|E ?M ?E ?N ?T ?A\b|Enunciado\b)[\s:;.–-]*", re.I)
# "**SUM-10 PROFESSOR. AVISO PRÉVIO (redação alterada em…) – Res. 185/2012, DEJT divulgado em…**", do livro do TST
VERBETE_TST = re.compile(r"^\*\*(?:SUM|PN|OJ-[A-Z0-9/]+)-\d+ (.+)\*\*$", re.M)
PUBLICACAO_TST = re.compile(r"\((?=[^()]*[a-zà-ú]|DJ|DEJT)|[-–] (?=Res\.)")
SO_PUBLICACAO = re.compile(r"^\(?DJ[^)]*\)?\.?$")


# --- leitura do cabeçalho -------------------------------------------------------------------------

def valor_yaml(bruto):
    """Valor de uma linha `chave: valor` do cabeçalho, como `comum.cabecalho` o grava."""
    v = bruto.strip()
    if not v or v in ("null", "~"):
        return None
    if v == "true":
        return True
    if v == "false":
        return False
    if v[0] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v.strip('"')
    if v[0] == "'" and len(v) > 1 and v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def ler_cabecalho(texto):
    """(campos, corpo). Sem cabeçalho YAML, os campos ficam vazios e o texto inteiro é o corpo."""
    if not texto.startswith("---"):
        return {}, texto
    fim = FIM_CABECALHO.search(texto, 3)
    if not fim:
        return {}, texto
    campos = {}
    for linha in texto[3:fim.start()].splitlines():
        m = CAMPO.match(linha)
        if m:
            campos[m.group(1)] = valor_yaml(m.group(2))
    return campos, texto[fim.end():]


def texto_simples(s):
    """Texto de um trecho de Markdown/HTML: sem etiquetas, marcas e espaços repetidos."""
    s = BLOCO_SEM_TEXTO.sub(" ", s)
    s = ETIQUETA.sub(" ", s)
    s = MARCA_MD.sub(lambda m: m.group(1) or "", s)
    s = ENTIDADE.sub(lambda m: {"nbsp": " ", "amp": "&", "lt": "<", "gt": ">", "quot": '"'}.get(m.group(1), " "), s)
    return " ".join(s.split())


def maiusculo(s):
    letras = [c for c in s if c.isalpha()]
    return len(letras) >= 8 and sum(c.isupper() for c in letras) > 0.7 * len(letras)


def chave(s):
    return " ".join(SEPARADOR.split(DIACRITICOS.sub("", unicodedata.normalize("NFD", s.lower())))).strip()


def inicio_do_texto(corpo, titulo):
    """O primeiro parágrafo que diz do que a norma trata, para quem não tem ementa no cabeçalho.

    Pula o título, a epígrafe e o preâmbulo (em caixa alta ou com as fórmulas de praxe), os avisos
    em citação, as tabelas e os blocos de código. Devolve "" quando nada serve.
    """
    corpo = BLOCO_SEM_TEXTO.sub("\n", corpo)
    corpo = re.sub(r"```.*?(?:```|$)", "\n", corpo, flags=re.S)
    tit = chave(titulo or "")
    vistos = 0
    for paragrafo in re.split(r"\n\s*\n|<br\s*/?>|</p>|</div>", corpo):
        bruto = paragrafo.strip()
        if not bruto or bruto[0] in "#>|":
            continue
        vistos += 1
        if vistos > 15:
            break
        t = texto_simples(bruto)
        if len(t) < 15 or maiusculo(t) or PREAMBULO.search(t[:160]):
            continue
        if tit and chave(t).startswith(tit[:40]):
            continue
        return t[:LIMITE_INDICE]
    return ""


def assunto_do_julgado(corpo):
    """De que trata o julgado: a ementa do acórdão, a questão e a tese do tema, o enunciado da súmula.

    O texto dos tribunais é um registro de banco de dados (o JSON do CNJ, os campos do STJ e do TCU) ou
    um caderno em PDF, e começa pelo nome de um campo, pela situação ou pelo cabeçalho da página.
    """
    decisoes = []
    for bloco in REGISTRO_JSON.findall(corpo):
        try:
            reg = json.loads(bloco)
        except ValueError:
            continue
        if isinstance(reg, dict) and reg.get("textoEmenta"):
            decisao = reg.get("decisao")
            decisoes.append((DECISOES.index(decisao) if decisao in DECISOES else len(DECISOES), reg["textoEmenta"]))
    if decisoes:
        return ROTULO_DO_JULGADO.sub("", " ".join(min(decisoes, key=lambda d: d[0])[1].split()))

    secoes = {}
    for nome, texto in SECAO_MD.findall(corpo):
        texto = texto_simples(texto)
        if texto and texto.lower().rstrip(".") != "não informado":
            secoes.setdefault(nome, texto)
    assunto = secoes.get("Enunciado") or secoes.get("ENUNCIADO") or secoes.get("questaoSubmetidaAJulgamento") or secoes.get("Questão")
    tese = secoes.get("teseFirmada") or secoes.get("Tese")
    if assunto or tese:
        return " Tese: ".join(filter(None, (ROTULO_DO_JULGADO.sub("", assunto or ""), tese)))

    m = VERBETE_TST.search(corpo)
    if m:  # o assunto e o enunciado em vigor, sem a referência da publicação, a tese que o reafirma e o histórico
        enunciado = re.split(r"^(?:## |\*\*IRR-)", corpo[m.end():], maxsplit=1, flags=re.M)[0]
        return texto_simples(PUBLICACAO_TST.split(m.group(1), maxsplit=1)[0].rstrip(" .–-") + ". " + re.sub(r"~~.*?~~", "", enunciado))
    partes = []
    for paragrafo in re.split(r"\n\s*\n", re.split(r"^(?:Data de Aprovação|Referência|Precedentes)", corpo, flags=re.M)[0]):
        t = texto_simples(paragrafo)
        if paragrafo.strip()[:1] == "#" or not t or t.startswith("PODER JUDICIÁRIO"):
            continue
        t = ROTULO_DO_JULGADO.sub("", t)
        if t and not SO_PUBLICACAO.match(t):
            partes.append(t)
        if sum(map(len, partes)) > 80:
            break
    return " ".join(partes)


def sem_vigor(campos):
    if campos.get("revogada") is True or campos.get("vigente_fonte") is False:
        return True
    # a situação na base do Senado, que não diz o motivo (revogação, prazo vencido, efeito esgotado); `revogada: false` é a exceção
    # conferida à mão
    if "NotInForce" in str(campos.get("forca_legal_fonte") or "") and campos.get("revogada") is not False:
        return True
    situacao = campos.get("situacao")
    if isinstance(situacao, str):
        s = chave(situacao)
        return bool(REVOGADA.match(s)) and "parcial" not in s
    return False


def extrair(texto, nome):
    """Registro de uma norma: [título, resumo, data, número, tipo, marcas, município]."""
    campos, corpo = ler_cabecalho(texto)

    def campo(k):
        v = campos.get(k)
        return " ".join(str(v).split()) if v not in (None, "", True, False) else ""

    titulo = campo("titulo")
    if not titulo:
        m = TITULO_MD.search(corpo)
        titulo = texto_simples(m.group(1)) if m else nome[:-3]
    marcas = 0
    resumo = campo("ementa")[:LIMITE_INDICE]
    if not resumo:
        if not campo("tribunal"):
            resumo = inicio_do_texto(corpo, titulo)
        elif not titulo.startswith("Regimento"):  # o do tribunal começa pelo expediente do caderno
            resumo = assunto_do_julgado(corpo)[:LIMITE_INDICE]
        if resumo:
            marcas |= INICIO_DO_TEXTO
    if sem_vigor(campos):
        marcas |= SEM_VIGOR
    if "OCR" in campo("versao_texto") or "obtido por OCR" in corpo[:4000]:
        marcas |= OCR
    if campo("integralidade").lower() == "pendente":
        marcas |= PENDENTE
    data = campo("data")
    if re.match(r"\d{4}-\d{2}-\d{2}", data):
        data = data[:10]
    return [titulo, resumo, data[:12], campo("numero")[:40], campo("tipo")[:80], marcas, campo("municipio")[:80]]


# --- termos da busca -------------------------------------------------------------------------------

def termos(texto):
    """Termos de busca de um texto. O site aplica as mesmas regras à consulta (app.js, termos()).

    Caixa e acentos não contam; "8.078" vira "8078"; das datas fica só o ano; números perdem os
    zeros à esquerda; palavras de uma letra e as de STOP ficam de fora.
    """
    t = " ".join(DIACRITICOS.sub("", unicodedata.normalize("NFD", texto.lower())).split())
    t = DATA_NUMERICA.sub(r"\1", t)
    t = DATA_EXTENSO.sub(r"\1", t)
    t = PONTO_MILHAR.sub(r"\1", t)
    saida = []
    for p in SEPARADOR.split(t):
        if not p:
            continue
        if p.isdigit():
            p = p.lstrip("0") or "0"
        elif len(p) < 2 or p in STOP:
            continue
        saida.append(p)
    return saida


def termos_da_norma(caminho, reg):
    """{termo: 1 se identifica a norma, 0 se só aparece no resumo}.

    Identificam a norma o título, o número, o tipo, o ano da data, o município e a sigla do órgão
    regulador. O site põe primeiro as normas em que a consulta casa com esses campos: quem busca
    "Lei 8.078/1990" quer a própria lei antes das que só a citam na ementa.
    """
    titulo, resumo, data, numero, tipo, _marcas, municipio = reg
    identidade = [titulo, numero, tipo, municipio]
    ano = ANO.search(data)
    if ano:
        identidade.append(ano.group(1))
    componentes = caminho.split("/")
    if componentes[0] == "reguladores" and len(componentes) > 2:
        identidade.append(componentes[1].replace("-", " "))  # sigla do órgão: anvisa, cvm, rfb...
    saida = dict.fromkeys(termos(resumo), 0)
    saida.update(dict.fromkeys(termos(" ".join(identidade)), 1))
    return saida


# --- git ---------------------------------------------------------------------------------------------

def git(repo, *args, **kw):
    return subprocess.run(["git", "-C", repo, *args], check=True, stdout=subprocess.PIPE, **kw).stdout


def listar(repo, commit, escopo=()):
    """[(caminho, blob)] das normas do commit, do registro de pendências e das relações entre normas."""
    normas, pendencias, relacoes = [], [], []
    saida = git(repo, "ls-tree", "-r", "-z", "--full-tree", commit)
    for item in saida.split(b"\0"):
        if not item:
            continue
        info, _, caminho = item.partition(b"\t")
        _modo, tipo, blob = info.split(b" ")
        if tipo != b"blob":
            continue
        try:
            caminho = caminho.decode("utf-8")
        except UnicodeDecodeError:
            print(f"aviso: caminho fora de UTF-8 ignorado: {caminho!r}", file=sys.stderr)
            continue
        blob = blob.decode()
        if caminho.startswith(PENDENCIAS) and caminho.endswith(".json"):
            pendencias.append((caminho, blob))
            continue
        if caminho.startswith(RELACOES) and caminho.endswith(".jsonl"):
            relacoes.append((caminho, blob))
            continue
        if not caminho.endswith(".md"):
            continue
        partes = caminho.split("/")
        if len(partes) == 1:
            if caminho not in SOLTOS:
                continue
        elif partes[0] not in AREAS or any(p[:1] in ("_", ".") for p in partes):
            continue
        if escopo and not any(caminho.startswith(e) for e in escopo):
            continue
        normas.append((caminho, blob))
    return normas, pendencias, relacoes


def buscar_ausentes(repo, blobs, lote):
    """Baixa os blobs do origin em lotes (clone parcial). Os que já estão no clone vêm de novo."""
    blobs = sorted(set(blobs))
    for i in range(0, len(blobs), lote):
        parte = blobs[i:i + lote]
        print(f"buscando blobs {i + 1}-{i + len(parte)} de {len(blobs)}", file=sys.stderr, flush=True)
        for tentativa in range(1, TENTATIVAS + 1):
            r = subprocess.run(["git", "-C", repo, "-c", "fetch.negotiationAlgorithm=noop", "fetch", "--no-tags",
                                "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "origin",
                                "--stdin"], input="\n".join(parte).encode() + b"\n")
            if r.returncode == 0:
                break
            if tentativa == TENTATIVAS:
                raise SystemExit(f"git fetch falhou {TENTATIVAS} vezes no lote {i + 1}-{i + len(parte)}")
            print(f"git fetch falhou (código {r.returncode}); nova tentativa em {30 * tentativa} s",
                  file=sys.stderr, flush=True)
            time.sleep(30 * tentativa)


def ler_blobs(repo, blobs, limite=LIMITE_CABECALHO, inteiros=frozenset()):
    """Gera (blob, começo do conteúdo em bytes) na ordem pedida, via `git cat-file --batch`.

    Dos blobs em `inteiros` vem o conteúdo todo.
    """
    proc = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, bufsize=1 << 20)

    def escrever():
        try:
            for b in blobs:
                proc.stdin.write(b.encode() + b"\n")
            proc.stdin.close()
        except OSError:  # o git foi encerrado antes de ler tudo (erro no consumidor)
            pass

    escritor = threading.Thread(target=escrever, daemon=True)
    escritor.start()
    completo = False
    try:
        for b in blobs:
            cab = proc.stdout.readline().split()
            if len(cab) != 3 or cab[1] != b"blob":
                raise RuntimeError(f"git cat-file: {b} ausente ({b' '.join(cab).decode(errors='replace')})")
            tamanho = int(cab[2])
            inicio = proc.stdout.read(tamanho if b in inteiros else min(tamanho, limite))
            resto = tamanho - len(inicio)
            while resto > 0:
                resto -= len(proc.stdout.read(min(resto, 1 << 20)))
            proc.stdout.read(1)
            yield b, inicio
        completo = True
    finally:
        if not completo and proc.poll() is None:
            proc.kill()  # parou no meio: o git e o escritor podem estar bloqueados no pipe
        proc.stdout.close()
        escritor.join()
        if proc.wait() and completo:
            raise RuntimeError(f"git cat-file terminou com código {proc.returncode}")


SEM_O_ANEXO = "O ato remete a um anexo que a página da fonte não traz (projeto, orçamento, planta, tabela, estatuto ou regulamento)."
# O registro guarda o motivo nas palavras da revisão que achou a lacuna; quem lê a norma precisa saber só o que falta.
MOTIVOS_LEGIVEIS = [(re.compile(padrao, re.I), frase) for padrao, frase in (
    (r"Suplemento próprio (?:referido|baixado) pelo decreto ausente|Comando proprio remete a anexo deste decreto|Aprovação própria aponta suplemento|"
     r"Projeto, planta ou especificações próprias|Aprovação de objeto identificado sem reprodução|Tabela ou relação própria determinada pelo decreto|"
     r"Relação própria que determina a alteração da tabela|Anexo próprio referido pelo normativo ausente", SEM_O_ANEXO),
    (r"Ponteiro (?:bibliográfico|CLBR)", "No lugar de um anexo, a fonte traz só a indicação de onde ele foi publicado (volume e página da Coleção das Leis)."),
    (r"Marcador editorial explícito", "A fonte troca um trecho do ato por uma nota editorial."),
    (r"Relação prometida pelo comando próprio substituída por pontilhado", "A fonte traz pontilhado no lugar de uma relação de nomes ou dados do ato."),
    (r"Objeto gráfico (?:do regulamento )?próprio", "O ato remete a desenhos ou modelos que a página da fonte não traz."),
    (r"Aprovação própria de documento sem remissão explícita", "O ato aprova um documento que a página da fonte não traz; falta conferir se ele foi publicado junto."),
    (r"Objeto próprio aprovado: representação integral|Remissão a anexo próprio sem representação identificada",
     "O ato aprova ou cita um anexo que não foi achado no texto da fonte; falta conferir."),
    (r"Aviso explícito de material não reproduzido|Objeto próprio aprovado: aviso explícito de omissão", "A fonte avisa que uma parte do ato não foi reproduzida na página."),
    (r"Alerta conservador de renderização", "A conversão de uma lista ou de um quadro da página ainda não foi conferida."),
)]


def motivo_legivel(motivo):
    return next((frase for padrao, frase in MOTIVOS_LEGIVEIS if padrao.match(motivo)), motivo)


def ler_pendencias(repo, itens):
    """{caminho: motivo} do registro de pendências de integralidade."""
    pendentes = {}
    blobs = [b for _c, b in itens]
    for (caminho, _b), (_blob, bruto) in zip(itens, list(ler_blobs(repo, blobs, limite=1 << 40))):
        try:
            dados = json.loads(bruto.decode("utf-8"))
        except ValueError:
            print(f"aviso: {caminho} não é JSON", file=sys.stderr)
            continue
        for p in dados.get("pendentes", []) if isinstance(dados, dict) else []:
            if isinstance(p, dict) and isinstance(p.get("path"), str):
                pendentes[p["path"]] = motivo_legivel(str(p.get("motivo") or p.get("estado") or "integralidade não validada"))[:400]
    return pendentes


def romano(n):
    saida = ""
    for valor, letra in ROMANOS:
        while n >= valor:
            saida, n = saida + letra, n - valor
    return saida


def ordinal(numero, letra=""):
    n = int(numero.replace(".", ""))
    return (f"{n}º" if n < 10 else f"{n:,}".replace(",", ".")) + (f"-{letra}" if letra else "")


def parte_do_dispositivo(texto):
    """Uma parte do dispositivo na grafia usual: "Inciso 3" -> "III", "§ 5" -> "§ 5º", "Alínea a" -> "a"."""
    texto = texto.strip()
    m = re.fullmatch(r"§ ?(\d+)[º°]?(?:-([A-Z]{1,2}))?", texto)
    if m:
        return "§ " + ordinal(m[1], m[2] or "")
    m = re.fullmatch(r"Inciso (\d+|[IVXLC]+)(?:-([A-Z]{1,2}))?", texto)
    if m:
        return (romano(int(m[1])) if m[1].isdigit() else m[1]) + (f"-{m[2]}" if m[2] else "")
    m = re.fullmatch(r"Al[íi]nea ([a-z]{1,2}(?:-[A-Z])?)", texto)
    if m:
        return m[1]
    m = re.fullmatch(r"(?i)(?:apenas o )?caput", texto)
    if m:
        return "caput"
    if re.fullmatch(r"(?i)par[áa]grafo [úu]nico", texto):
        return "parágrafo único"
    m = re.fullmatch(r"Item (\d+)", texto)
    if m:
        return "item " + m[1]
    return {"Pena/Penalidade": "pena", "Inciso Único": "inciso único"}.get(texto, texto)


def ler_dispositivo(texto):
    """(id do artigo no site ou "", dispositivo por extenso). Em "§ 6º do Art. 206 na Alteração 1 no Caput do Art. 1º", o dispositivo é o do
    começo; o resto diz em que ponto da norma que o criou ele está."""
    texto = re.sub(r" na Altera[çc][ãa]o \d+ (?:no|na|do|da) .+$", "", " ".join(texto.split()))
    anexo = re.fullmatch(r"Anexo (\d+)(-[A-Z]{1,2})?(?:[ ,]+(.+))?", texto)
    if anexo and int(anexo[1]) < 200:  # o artigo citado depois é o do anexo, não o da norma
        resto = ler_dispositivo(anexo[3])[1] if (anexo[3] or "").startswith("Art") else ", ".join(parte_do_dispositivo(p) for p in re.split(r",\s*", anexo[3])) if anexo[3] else ""
        return "", f"Anexo {romano(int(anexo[1]))}{anexo[2] or ''}" + (f", {resto}" if resto else "")
    # "Inciso IX do Caput do Art. 7º" -> "Art. 7º, Caput, Inciso IX"
    if re.search(r" d[oae] ", texto) and re.search(r"\bArt\. ?\d", texto):
        partes = re.split(r" d[oae] ", texto)
        artigo = next(i for i, p in enumerate(partes) if re.match(r"Art\. ?\d", p))  # a seção e o capítulo do artigo não entram na citação
        texto = ", ".join(reversed(partes[:artigo + 1]))
    m = re.match(ARTIGO_NA_BASE, texto)
    if not m:
        return "", re.sub(r"\b(CAPÍTULO|TÍTULO|LIVRO|PARTE|SEÇÃO|SUBSEÇÃO)\b", lambda n: n[0].capitalize(), texto)
    partes = [parte_do_dispositivo(p) for p in re.split(r",\s*", texto[m.end():].strip(" ,")) if p.strip()]
    if len(partes) > 1:  # "caput, III" é o inciso III do artigo; "§ 5º, caput" fica
        partes = [p for i, p in enumerate(partes) if p != "caput" or i == len(partes) - 1]
    artigo = str(int(m[1].replace(".", ""))) + (f"-{m[2].lower()}" if m[2] else "")
    return artigo, ", ".join([f"art. {ordinal(m[1], m[2] or '')}"] + partes)


def ler_relacoes(repo, itens, normas):
    """(o que cada norma sofre, o que cada norma faz): {caminho: {outro caminho: {letra da relação: dispositivos}}}, só entre as `normas` do
    catálogo, {caminho: (título, data, sem vigor?)}. Os caminhos vão sem "federal/" e ".md". Os dispositivos vão por extenso; "" é a norma
    inteira, e "?" é a revogação que a base dá sem dispositivo a uma norma em vigor: não se sabe de que parte."""
    registros = [json.loads(linha) for _blob, bruto in ler_blobs(repo, [b for _c, b in itens], limite=1 << 40)
                 for linha in bruto.decode("utf-8").splitlines()]
    sem_vigor = {c for c, n in normas.items() if n[2]} | {reg["norma"] for reg in registros if reg.get("sem_vigor")}
    sofre, faz = collections.defaultdict(dict), collections.defaultdict(dict)
    for reg in registros:
        quem = reg["norma"]
        if quem not in normas:
            continue
        for relacao, letra in LETRA_DA_RELACAO.items():
            for alvo, dispositivos in reg.get(relacao, {}).items():
                if alvo not in normas:
                    continue
                onde = "; ".join(dict.fromkeys(ler_dispositivo(d)[1] for d in dispositivos if d))
                if letra == "r" and (not dispositivos or "" in dispositivos):
                    onde = "" if alvo in sem_vigor else onde or "?"
                faz[quem].setdefault(alvo, {})[letra] = sofre[alvo].setdefault(quem, {})[letra] = onde
    return sofre, faz


def relacoes_da_pasta(pasta, stems, sofre, faz, normas):
    """O arquivo r/<pasta>.json.gz: {"n": [[caminho, título, data], ...], "r": {arquivo: [o que sofre, o que faz, quantas são ao todo]}}, em que
    cada relação é [posição em "n", {letra: dispositivos}], da mais recente para a mais antiga. None sem relação nenhuma."""
    outras, lugar, r = [], {}, {}

    def listar_lado(lado):
        ordem = sorted(lado, key=lambda c: (normas[c][1] or "", c), reverse=True)[:LIMITE_RELACOES]
        for c in ordem:
            if c not in lugar:
                lugar[c] = len(outras)
                outras.append([c, *normas[c][:2]])
        return [[lugar[c], lado[c]] for c in ordem]

    for stem in stems:
        eu = f"{pasta}/{stem}"[len("federal/"):]
        s, f = sofre.get(eu, {}), faz.get(eu, {})
        if s or f:
            r[stem] = [listar_lado(s), listar_lado(f), [len(s), len(f)]]
    return {"n": outras, "r": r} if r else None


# --- cache por blob -----------------------------------------------------------------------------------

def chave_do_cache(pasta, blob):
    if pasta.startswith("jurisprudencia/"):
        return f"{blob}:{VERSAO_JULGADO}"
    return f"{blob}:f{VERSAO_FEDERAL}" if pasta.startswith("federal/") else blob


def carregar_cache(arquivo):
    cache = {}
    if not arquivo or not os.path.exists(arquivo):
        return cache
    try:
        with gzip.open(arquivo, "rt", encoding="utf-8") as f:
            if f.readline().rstrip("\n") != VERSAO_CACHE:
                print("cache de outra versão: ignorado", file=sys.stderr)
                return {}
            for linha in f:
                blob, _, reg = linha.rstrip("\n").partition("\t")
                cache[blob] = json.loads(reg)
    except (OSError, EOFError, ValueError) as e:  # corrompido: lê tudo de novo
        print(f"cache ilegível ({e}): ignorado", file=sys.stderr)
        return {}
    return cache


def gravar_cache(arquivo, registros):
    tmp = arquivo + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8", compresslevel=6) as f:
        f.write(VERSAO_CACHE + "\n")
        for blob in sorted(registros):
            f.write(blob + "\t" + json.dumps(registros[blob], ensure_ascii=False, separators=(",", ":")) + "\n")
    os.replace(tmp, arquivo)


# --- árvore e saída -----------------------------------------------------------------------------------

def nome_do_municipio(nome):
    """O nome como se escreve: muitas câmaras cadastram tudo em maiúsculas ("PORTO REAL DO COLÉGIO")."""
    if nome != nome.upper():
        return nome
    palavras = [p if k and p in ("da", "das", "de", "do", "dos", "e") else
                re.sub(r"(^|[-'’])(\w)", lambda m: m.group(1) + m.group(2).upper(), p) for k, p in enumerate(nome.lower().split())]
    return re.sub(r"\bD(?=['’])", "d", " ".join(palavras))


def rotulo(partes, municipios):
    """Rótulo de uma pasta pelo caminho; None quando o nome basta (anos)."""
    nome = partes[-1]
    if len(partes) == 1:
        return AREA_ROTULO.get(nome)
    if partes[0] in ("estaduais", "municipais") and len(partes) == 2:
        return UF_ROTULO.get(nome)
    if partes[0] == "municipais" and len(partes) == 3:
        return nome_do_municipio(municipios.get("/".join(partes)) or "") or nome.replace("-", " ").title()
    if partes[0] == "reguladores" and len(partes) == 2:
        if nome in ORGAO_ROTULO:
            return ORGAO_ROTULO[nome]
        return nome.upper() if len(nome) <= 6 and "-" not in nome else nome.replace("-", " ").capitalize()
    if re.fullmatch(r"\d{3,4}", nome):
        return None
    if partes[0] == "jurisprudencia" and len(partes) == 2 and nome not in PASTA_ROTULO:
        return nome.upper()
    return PASTA_ROTULO.get(nome) or nome.replace("-", " ").capitalize()


def chave_pasta(pasta):
    return tuple(pasta.split("/")) if pasta else ()


def arquivo_pasta(pasta, tipo="p"):
    return tipo + "/" + (pasta or "_raiz") + ".json.gz"


def gravar_json(caminho, dados):
    """Grava em gzip se o nome termina em .gz; sem a hora no cabeçalho, para o mesmo conteúdo dar sempre os mesmos bytes."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    bruto = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with open(caminho, "wb") as f:
        f.write(gzip.compress(bruto, 9, mtime=0) if caminho.endswith(".gz") else bruto)


def sequencias(valores):
    """[valor, quantas vezes seguidas, valor, quantas...]. As normas de uma pasta de ano têm quase todas o mesmo ano: 1,7 milhão de normas
    cabem em 23 mil sequências."""
    saida = []
    for v in valores:
        if saida and saida[-2] == v:
            saida[-1] += 1
        else:
            saida += [v, 1]
    return saida


def deltas(ids):
    anterior, saida = 0, []
    for i in ids:
        saida.append(i - anterior)
        anterior = i
    return saida


def normas_recentes(por_pasta_docs, hoje):
    """[(pasta, doc), …] das normas federais mais novas, da mais recente à mais antiga. A data depois de `hoje` é erro do cadastro."""
    lista = []
    for pasta, docs in por_pasta_docs.items():
        partes = pasta.split("/")
        if partes[0] == "federal" and len(partes) > 1 and partes[1] in RECENTES:
            lista += [(pasta, d) for d in docs if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d[3] or "") and d[3] <= hoje]
    lista.sort(key=lambda x: (x[1][3], -RECENTES.index(x[0].split("/")[1]), int(re.sub(r"\D", "", x[1][4]) or 0)), reverse=True)
    return lista[:RECENTES_NO_FEED]


def feed(recentes, url, data_commit, link=None):
    """O Atom das normas recentes. A data de cada entrada é a da norma, e não a da coleta. `link` dá o endereço da norma (sem ele, o do
    leitor); o id é sempre o do leitor, para a entrada não voltar como nova quando a norma ganha página."""
    link = link or (lambda caminho: f"{url}#/d/{caminho}.md")
    entradas = "".join(f"""<entry>
<id>{escape(url)}#/d/{escape(pasta)}/{escape(d[0])}.md</id>
<title>{escape(d[1])}</title>
<link href="{escape(link(f'{pasta}/{d[0]}'))}"/>
<updated>{d[3]}T00:00:00-03:00</updated>
<summary>{escape(d[2])}</summary>
</entry>
""" for pasta, d in recentes)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="pt-BR">
<id>{escape(url)}novidades.xml</id>
<title>Legislação brasileira: normas federais recentes</title>
<link rel="self" href="{escape(url)}novidades.xml"/>
<link href="{escape(url)}"/>
<updated>{data_commit}</updated>
<author><name>Legislação brasileira em texto aberto</name></author>
{entradas}</feed>
"""


def versao_do_arquivo(arquivo):
    """"?v=<hash do conteúdo>", para o endereço de um .js ou .css."""
    with open(arquivo, "rb") as f:
        return "?v=" + hashlib.sha256(f.read()).hexdigest()[:10]


def versionar_referencias(pagina, estatico):
    """Acrescenta ?v=<hash do conteúdo> aos .js e .css locais da página.

    O GitHub Pages manda o navegador guardar cada arquivo por 10 minutos: sem isso, logo depois de
    uma publicação a página nova podia rodar com o app.js velho, ou o contrário.
    """
    if not os.path.isfile(pagina):
        return
    with open(pagina, encoding="utf-8") as f:
        html = f.read()

    def versionar(m):
        arquivo = os.path.join(estatico, m.group(2))
        if not os.path.isfile(arquivo):
            return m.group(0)
        return m.group(1) + m.group(2) + versao_do_arquivo(arquivo) + m.group(3)

    with open(pagina, "w", encoding="utf-8") as f:
        f.write(REFERENCIA.sub(versionar, html))


def endereco_do_site(pagina):
    """O endereço público, que a página declara em og:url, ou None."""
    if not os.path.isfile(pagina):
        return None
    with open(pagina, encoding="utf-8") as f:
        m = re.search(r'<meta property="og:url" content="([^"]+/)">', f.read())
    return m and m[1]


def tamanho_da_pasta(pasta):
    """Bytes de tudo o que há na pasta, com 1 KB por arquivo pelo que o pacote da publicação acrescenta."""
    return sum(1024 + os.path.getsize(os.path.join(raiz, nome)) for raiz, _dirs, arquivos in os.walk(pasta) for nome in arquivos)


def repo_github(repo):
    if os.environ.get("GITHUB_REPOSITORY"):
        return os.environ["GITHUB_REPOSITORY"]
    url = git(repo, "remote", "get-url", "origin").decode().strip()
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$", url)
    if not m:
        raise SystemExit(f"origin não é do GitHub ({url}); use --repo-github")
    return m.group(1)


def gerar(args):
    repo = os.path.abspath(args.repo)
    commit = git(repo, "rev-parse", "--verify", args.commit + "^{commit}").decode().strip()
    data_commit = git(repo, "show", "-s", "--format=%cI", commit).decode().strip()
    versao = commit[:12]
    saida = os.path.abspath(args.saida)
    if os.path.exists(saida) and os.listdir(saida):
        raise SystemExit(f"{saida} já existe e não está vazia")
    base = os.path.join(saida, "dados", versao)

    escopo = tuple(e for e in (args.escopo or "").split(",") if e)
    normas, itens_pendencias, itens_relacoes = listar(repo, commit, escopo)
    print(f"{len(normas)} normas no commit {versao}", file=sys.stderr, flush=True)

    # pastas em pré-ordem e arquivos por nome: os ids de cada subárvore ficam contíguos
    por_pasta = collections.defaultdict(list)
    for caminho, blob in normas:
        pasta, _, nome = caminho.rpartition("/")
        por_pasta[pasta].append((nome, blob))
    pastas = sorted(por_pasta, key=chave_pasta)
    for pasta in pastas:
        por_pasta[pasta].sort()

    cache = carregar_cache(args.cache)
    # na ordem dos ids, uma vez por chave: é a ordem em que o laço abaixo consome o cat-file
    por_chave = {}
    for p in pastas:
        for _n, b in por_pasta[p]:
            por_chave.setdefault(chave_do_cache(p, b), b)
    faltam = [b for k, b in por_chave.items() if k not in cache]
    print(f"cache: {len(cache)} registros; {len(faltam)} blobs a ler", file=sys.stderr, flush=True)
    if args.buscar_ausentes:
        buscar_ausentes(repo, faltam + [b for _c, b in itens_pendencias + itens_relacoes], args.lote)
    pendentes = ler_pendencias(repo, itens_pendencias)
    endereco = args.estatico and endereco_do_site(os.path.join(args.estatico, "index.html"))
    repo_publico = args.repo_github or repo_github(repo)
    site = None
    if endereco and os.path.isfile(os.path.join(args.estatico, "destaques.json")):
        import paginas_site  # só quem gera o site inteiro precisa dele
        site = paginas_site.Site(sys.modules[__name__], saida, args.estatico, endereco, repo_publico, data_commit, pendentes)

    novos, usados = {}, {}
    # a ementa do acórdão pode passar do limite: vem depois da decisão, no fim do registro em JSON
    julgados = {b for p in pastas if p.startswith("jurisprudencia/") for _n, b in por_pasta[p]}
    lidos = ler_blobs(repo, faltam, inteiros=julgados)
    postings = collections.defaultdict(lambda: array("I"))
    municipios = collections.defaultdict(collections.Counter)
    inicio_pasta = {}
    docs_federais = {}  # {pasta: docs}, para as normas recentes
    federais = {}  # {caminho: (título, data, sem vigor?)}, para as relações
    contagem = collections.Counter()
    anos, sem_vigor = array("H"), array("B")  # por id

    i = 0
    for pasta in pastas:
        inicio_pasta[pasta] = i
        tipos, docs, pend = [], [], {}
        for nome, blob in por_pasta[pasta]:
            caminho = pasta + "/" + nome if pasta else nome
            guardado = chave_do_cache(pasta, blob)
            reg = cache.get(guardado) or novos.get(guardado)
            if reg is None:
                b, bruto = next(lidos)
                if b != blob:
                    raise RuntimeError(f"ordem do cat-file: esperado {blob}, veio {b}")
                reg = extrair(bruto.decode("utf-8", "replace"), nome)
                novos[guardado] = reg
            usados[guardado] = reg
            titulo, resumo, data, numero, tipo, marcas, municipio = reg
            if caminho in pendentes:
                marcas |= PENDENTE
                pend[len(docs)] = pendentes[caminho]
            if site:
                site.considerar(caminho, blob, reg, marcas)
            if tipo not in tipos:
                tipos.append(tipo)
            if len(resumo) > LIMITE_RESUMO:
                resumo = resumo[:LIMITE_RESUMO - 1].rstrip() + "…"
            docs.append([nome[:-3], titulo, resumo, data, numero, tipos.index(tipo), marcas])
            if itens_relacoes and pasta.startswith("federal/"):
                federais[caminho[len("federal/"):-3]] = titulo, data, bool(marcas & SEM_VIGOR)
            for t, identifica in termos_da_norma(caminho, reg).items():
                postings[t].append(2 * i + identifica)
            if municipio and pasta.startswith("municipais/"):
                municipios["/".join(pasta.split("/")[:3])][municipio] += 1
            anos.append(int(data[:4]) if re.match(r"[12]\d{3}", data or "") else 0)
            sem_vigor.append(bool(marcas & SEM_VIGOR))
            contagem["sem_vigor"] += bool(marcas & SEM_VIGOR)
            contagem["ocr"] += bool(marcas & OCR)
            contagem["inicio_do_texto"] += bool(marcas & INICIO_DO_TEXTO)
            contagem["pendentes"] += bool(marcas & PENDENTE)
            i += 1
        dados = {"tipos": tipos, "docs": docs}
        if pasta.startswith("federal/"):
            docs_federais[pasta] = docs
        if pend:
            dados["pend"] = pend
        gravar_json(os.path.join(base, arquivo_pasta(pasta)), dados)
    total = i
    gravar_json(os.path.join(base, "datas.json"), {"anos": sequencias(anos), "sem_vigor": sequencias(sem_vigor)})
    for _resto in lidos:  # esgota o gerador e espera o git terminar
        raise RuntimeError("git cat-file devolveu blobs a mais")

    com_relacoes = set()
    sofre, faz = {}, {}
    if itens_relacoes:
        sofre, faz = ler_relacoes(repo, itens_relacoes, federais)
        for pasta in pastas:
            dados = relacoes_da_pasta(pasta, [n[:-3] for n, _b in por_pasta[pasta]], sofre, faz, federais) if pasta.startswith("federal/") else None
            if dados:
                gravar_json(os.path.join(base, arquivo_pasta(pasta, "r")), dados)
                com_relacoes.add(pasta)
                contagem["com_relacoes"] += len(dados["r"])

    # árvore: nó = {n: nome, r: rótulo, t: total, i: primeiro id, q: normas da própria pasta, x: 1 se há r/<pasta>.json.gz, s: filhos}
    rotulo_municipio = {k: c.most_common(1)[0][0] for k, c in municipios.items()}
    raiz = {"n": "", "t": 0, "i": 0, "s": []}
    nos = {(): raiz}
    for pasta in pastas:
        partes = chave_pasta(pasta)
        for k in range(1, len(partes) + 1):
            if partes[:k] not in nos:
                no = {"n": partes[k - 1]}
                r = rotulo(partes[:k], rotulo_municipio)
                if r and r != partes[k - 1]:
                    no["r"] = r
                if partes[:k] == partes[:1] and partes[0] in AREAS:
                    no["d"] = AREAS[partes[0]]
                no.update({"t": 0, "i": None, "s": []})
                nos[partes[:k - 1]]["s"].append(no)
                nos[partes[:k]] = no
        no = nos[partes]
        no["q"] = len(por_pasta[pasta])
        if pasta in com_relacoes:
            no["x"] = 1
        for k in range(len(partes) + 1):
            alvo = nos[partes[:k]]
            alvo["t"] += len(por_pasta[pasta])
            if alvo["i"] is None:
                alvo["i"] = inicio_pasta[pasta]

    def enxugar(no):
        for filho in no["s"]:
            enxugar(filho)
        if not no["s"]:
            del no["s"]
    enxugar(raiz)
    gravar_json(os.path.join(base, "arvore.json"), raiz)

    # índice invertido: termos agrupados por prefixo; listas grandes em arquivo próprio
    # no balde, cada termo leva a lista de ids em deltas ou, se ela for grande, o número de ids e a
    # lista em t/<termo>.json.gz
    baldes = collections.defaultdict(dict)
    proprios = tamanho_indice = 0
    for termo in sorted(postings):
        lista = deltas(postings[termo])
        texto = json.dumps(lista, separators=(",", ":"))
        tamanho_indice += len(texto)
        if len(texto) > LIMITE_BALDE:
            proprios += 1
            gravar_json(os.path.join(base, "t", termo + ".json.gz"), lista)
            baldes[termo[:PREFIXO]][termo] = len(lista)
        else:
            baldes[termo[:PREFIXO]][termo] = lista
    for prefixo, termos_balde in baldes.items():
        gravar_json(os.path.join(base, "b", prefixo + ".json.gz"), termos_balde)

    frequentes = sorted(postings, key=lambda t: -len(postings[t]))[:40]
    recentes = normas_recentes(docs_federais, data_commit[:10])
    estado = {
        "versao": versao, "commit": commit, "data_commit": data_commit,
        "gerado_em": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
        "repo": repo_publico, "total": total, "pastas": len(pastas),
        "marcas": {"sem_vigor": SEM_VIGOR, "inicio_do_texto": INICIO_DO_TEXTO, "ocr": OCR, "pendente": PENDENTE},
        "contagem": dict(contagem),
        "busca": {"versao_termos": VERSAO_TERMOS, "prefixo": PREFIXO, "stop": sorted(STOP),
                  "termos": len(postings), "arquivos_proprios": proprios, "baldes": len(baldes)},
    }
    gravar_json(os.path.join(saida, "dados", "atual.json"),
                {"versao": versao, "commit": commit, "data_commit": data_commit, "gerado_em": estado["gerado_em"]})

    if args.estatico:
        for raiz_est, _dirs, arquivos in os.walk(args.estatico):
            for nome in arquivos:
                origem = os.path.join(raiz_est, nome)
                destino = os.path.join(saida, os.path.relpath(origem, args.estatico))
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                shutil.copyfile(origem, destino)
        versionar_referencias(os.path.join(saida, "index.html"), args.estatico)
        open(os.path.join(saida, ".nojekyll"), "w").close()

    if site:
        blobs = site.escolher(sofre, faz, federais, docs_federais)
        if args.buscar_ausentes:
            buscar_ausentes(repo, blobs, args.lote)
        cortadas = site.caber(ler_blobs(repo, blobs, inteiros=set(blobs)), tamanho_da_pasta(saida))
        if cortadas:
            print(f"aviso: {cortadas} normas ficaram sem página, por falta de espaço no site", file=sys.stderr)
        contas = site.escrever(raiz, rotulo_municipio, contagem, recentes[:RECENTES_NA_CAPA], total)
        for pasta, com_pagina in site.por_pasta.items():  # a marca que diz ao leitor do site que a norma tem página
            arquivo = os.path.join(base, arquivo_pasta(pasta))
            with gzip.open(arquivo, "rt", encoding="utf-8") as f:
                dados = json.load(f)
            nomes = {n.arquivo for n in com_pagina}
            for doc in dados["docs"]:
                doc[6] |= paginas_site.TEM_PAGINA if doc[0] in nomes else 0
            gravar_json(arquivo, dados)
        estado["marcas"]["pagina"], estado["paginas"] = paginas_site.TEM_PAGINA, contas["paginas"]
        estado["codigos"] = [[d["sigla"], d["nome"], d["ref"], d["caminho"] + ".md", [d["slug"], *d.get("apelidos", ()), *d.get("buscas", ())]] for d in site.destaques["codigos"]]
        contagem.update(contas)
    if endereco:
        with open(os.path.join(saida, "novidades.xml"), "w", encoding="utf-8") as f:
            f.write(feed(recentes, endereco, data_commit, site and (lambda caminho: site.link(endereco, caminho))))
    gravar_json(os.path.join(base, "estado.json"), estado)

    if args.cache:
        gravar_cache(args.cache, usados)

    print(json.dumps({"normas": total, "pastas": len(pastas), "lidos_do_git": len(novos), "do_cache": total - len(novos),
                      "termos": len(postings), "baldes": len(baldes), "arquivos_proprios": proprios,
                      "indice_mb": round(tamanho_indice / 1e6, 1), **contagem,
                      "frequentes": [(t, len(postings[t])) for t in frequentes]}, ensure_ascii=False),
          file=sys.stderr)
    return estado


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--saida", required=True, help="pasta de saída (nova ou vazia)")
    ap.add_argument("--repo", default=RAIZ, help="repositório git do acervo (padrão: este)")
    ap.add_argument("--commit", default="HEAD")
    ap.add_argument("--estatico", help="pasta com os arquivos do site (index.html, app.js...) a copiar")
    ap.add_argument("--cache", help="cache .jsonl.gz do que foi extraído de cada blob; lido e regravado")
    ap.add_argument("--buscar-ausentes", action="store_true", help="baixar do origin os blobs fora do cache")
    ap.add_argument("--lote", type=int, default=50000, help="blobs por pedido em --buscar-ausentes")
    ap.add_argument("--escopo", help="prefixos de caminho, separados por vírgula (para testes)")
    ap.add_argument("--repo-github", help="dono/repositório no GitHub (padrão: o do origin)")
    gerar(ap.parse_args(argv))


if __name__ == "__main__":
    main()
