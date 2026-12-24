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
import functools
import gzip
import hashlib
import itertools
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
from marcacao_site import ocultar_cpf  # noqa: E402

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
RELACOES = ("federal/_relacoes/", "estaduais/_relacoes/")  # relacoes_federais.py e relacoes_estaduais.py
COM_RELACOES = tuple(r.partition("_")[0] for r in RELACOES)
# as pastas federais das normas recentes, na ordem em que saem as do mesmo dia. Os decretos legislativos, quase todos de concessão de rádio, encheriam a lista
RECENTES = ("emendas-constitucionais", "leis-complementares", "leis-ordinarias", "medidas-provisorias", "decretos")
RECENTES_NA_CAPA, RECENTES_NO_FEED = 6, 60
LIMITE_RELACOES = 500  # normas listadas em que uma norma mexeu: um decreto de 1991 revoga, sozinho, 49 mil. As que mexeram nela são poucas (até 1.154) e vão todas
LETRA_DA_RELACAO = {"revoga": "r", "altera": "a", "acrescenta": "c", "regulamenta": "g", "retifica": "t", "consolida": "o", "sucede": "s", "menciona": "m",
                    "converte": "v"}
ROMANOS = ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))
ARTIGO_NA_BASE = r"Art\. ?(\d+(?:\.\d{3})*)[º°]?(?:-([A-Z]{1,2}))?"

VERSAO_CACHE = "catalogo-site 1"
VERSAO_JULGADO = "2"        # de assunto_do_julgado(): mudando, só os julgados são lidos de novo, e não o acervo
VERSAO_DO_INICIO = "2"     # de inicio_do_texto(): mudando, só as normas sem ementa no cabeçalho são lidas de novo
VERSAO_DA_GRAFIA = "1"      # de em_caixa_normal() e de site/grafia.tsv: mudando, só as normas com o resumo em maiúsculas na fonte são lidas de novo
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
EM_MAIUSCULAS = 32   # a fonte traz a ementa, ou o começo do texto, em maiúsculas: aqui o resumo vai em caixa normal (o 16 é de paginas_site.py)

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


# --- o assunto de quem não tem ementa no cabeçalho ----------------------------------------------------

# Com que palavra começa uma ementa. Em caixa alta, só o parágrafo que começa por uma delas serve de resumo:
# os outros são nomes, órgãos e tabelas.
COMECOS_DE_EMENTA = frozenset("""
abona abre acrescenta adapta adiciona adita admite adota agrega altera amplia anula aplica aposenta aprova arquiva assegura
atribui atualiza aumenta autoriza cancela cede celebra classifica complementa compoe concede conforme considera consolida
constitui convalida converte convoca cria credencia declara decreta define delega delimita denomina desafeta desapropria
designa desincorpora desmembra destina destitui determina dilata disciplina dispensa dispoe divulga doa edita efetiva eleva
encampa equipara especifica estabelece estatui estende estima exclui exonera extingue faculta fica ficam fixa habilita
homologa implanta impoe inclui incorpora insere institui integra introduz isenta libera majora mantem modifica movimenta
muda nomeia normatiza obriga oficializa orca organiza outorga padroniza passa permite permuta poe preve proibe promove
prorroga ratifica readapta reabre reajusta realoca recepciona reclassifica reconduz reconhece recria redefine redenomina
reduz reedita reestrutura referenda reformula regula regulamenta regulariza reintegra relota remaneja remite renova
reorganiza reserva restabelece restaura restringe retifica reverte revigora revisa revoga simplifica subdelega substitui
subvenciona sujeita suplementa suprime suspende tomba torna transfere transforma transpoe trata unifica uniformiza valida
veda vincula abertura adocao alteracao ampliacao autorizacao concessao criacao declaracao denominacao desafetacao doacao
fixacao inclusao instituicao isencao modificacao obrigatoriedade prorrogacao reajuste regulamentacao revogacao titulo
""".split())
DA_NOME = re.compile(r"\W*D[ÁáAa] (?i:o nome|denomina|nova|outra|reda|aos?\b|às?\b|a\b)")   # "DÁ DENOMINAÇÃO", com ou sem o acento
MES = r"(?:janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)"
NUMERO_DA_NORMA = re.compile(   # "Nº 5", e "LEI 5/2020" no começo
    r"(?i)(?:\bn\s*[.º°ºªo]*\s*\.?\s*|^\W*(?:lei|decreto|resolu[çc][ãa]o|portaria|emenda|ato)(?:\s+[^\W\d]+){0,4}\s+)(\d[\d.]*)")
ESPECIE = re.compile(r"(?i)\b(?:lei|decreto|resolu|portaria|emenda|ato|instru|delibera|provimento|conv[êe]nio|protocolo|circular|consolida)")
OUTRA_NORMA = re.compile(   # "Altera a Lei [nº 5]", "do Decreto [nº 5]": o número não é o da própria norma
    r"(?i)\b(?:altera|revoga|que|para|d[ao]s?|[ao]|ao|à|pel[oa]|n[oa])\s+(?:(?:presente|referid[oa]|mesm[oa]|citad[oa])\s+)?"
    r"(?:lei|decreto|resolu|portaria|emenda|ato|instru)[^\W\d]*(?:\s+[^\s\d]+){0,4}\s*$")
RESTO_DA_EPIGRAFE = re.compile(  # "/2022", ", de 23 de dezembro de 2022", "(republicada por incorreção)", "- LEI N.567"
    r"(?i)^(?:\s*[/-]\s*(?:\d{2,4}|\d\.\d{3}|[a-z])\b)?(?:\s*[-–/]?\s*[A-ZÀ-Ü]{2,}(?:[/-][A-ZÀ-Ü]{2,})*[/-]?(?=\s*,?\s*de\s+\d))?"
    r"(?:[\s,.–-]*(?:datad[oa]\s+)?(?:de\s*){0,2}\d{1,2}\s*[º°ªo]?\s*(?:de|/|\.|-)\s*(?:" + MES + r"|\w{3}|\d{1,2})\s*(?:de|/|\.|-)?\s*\d[\d.]{1,5}\d)?"
    r"(?:[\s.,:;–-]*(?:\((?:revogad|vide|regulamentad|alterad|republicad|retificad|projeto|origem|autoria|iniciativa|d\.?\s?o)[^)]{0,160}\)"
    r"|(?:republicad|retificad)[^.)]{0,60}?incorre[çc][ãa]o))?"
    r"(?:[\s.,:;–-]*lei\s+n[.º°]*\s*\d[\d./]*(?=\s+(?-i:[A-ZÀ-Ü][a-zà-ü])))?[\s.,:;)–-]*")
REPUBLICADA = re.compile(r"(?i)^\W*(?:republicad|retificad)[oa]s?(?:\s+por\s+(?:incorre[çc][ãa]o|[a-z]+))?\W*")
ROTULO_DA_EMENTA = re.compile(r"(?i)\b(?:s[úu]mula|ementa|assunto)\s*[:.–-]\s*(?=\S.{14})")
LUGAR_E_DATA = re.compile(r"(?i)^\W*[^\W\d](?:[^\W\d]|[' ]){2,40}(?:\s*[-–/]\s*[A-Z]{2})?\s*,\s*(?:em\s+|aos\s+)?\d{1,2}\s*[º°]?\s*de\s+" + MES + r"\s+de\s+[\d.]{4,5}\W*")
NOME = r"[A-ZÀ-Ü](?:\.|[\wÀ-ü'’]+)"
QUEM = (r"(?:PREFEIT|Prefeit|C[ÂAÃ]MARA|C[âa]mara|PRESIDENT|President|GOVERNADOR|Governador|VICE|Vice|MESA|Mesa|ASSEMBL|Assembl|POVO|Povo"
        r"|CHEFE|SECRET|Secret|MINISTR|Ministr|DIRETOR|Diretor|SUPERINT|Superint)")
CLAUSULA = re.compile(  # onde a ementa acaba e começa quem fez a norma, no mesmo parágrafo
    r"(?<=[\w.;:!?\"”’')»])[\s–-]+(?:(?:[OA]|[OA]\([AO]\)|Eu|EU)(?:,|\s)\s*(?:[A-ZÀ-Ü][\wÀ-ü.ªº()-]*,?\s+){0,9}?" + QUEM +
    r"|" + NOME + r"\s+(?:(?:d[aeo]s?|D[AEO]S?|e|E|" + NOME + r")\s+){0,7}?" + NOME +
    r"\s*,\s*(?:PREFEIT|Prefeit|PRESIDENTE\s+D|Presidente\s+d|GOVERNADOR|Governador|VICE-|Vice-)"
    r"|(?i:fa[çc]o\s+saber|faz\s+saber))")
FORMULA = re.compile(  # o que faz de um parágrafo o preâmbulo, e não a ementa
    r"(?i)\b(?:no\s+uso|no\s+exerc[íi]cio|usando\s+d|em\s+pleno\s+exerc|no\s+desempenho|na\s+qualidade|em\s+uso|tendo\s+em\s+vista|considerando"
    r"|com\s+(?:base|fulcro|fundamento|amparo)|mediante\s+atribui|atendendo|de\s+acordo\s+com|em\s+conformidade|nos\s+termos|fa[çc]o\s+saber"
    r"|faz(?:em)?\s+saber|decret[ao]|resolve|sancion|promulg|aprov(?:ou|a)\s+e|neste\s+ato|torna\s+p[úu]blic|delibera|faz\s+publicar)")
AUTORIDADE = re.compile(
    r"^\W*(?:(?:[OoAa][Ss]?|[OA]\([AO]\))\s+(?:[A-ZÀ-Ü][\wÀ-ü()-]*|[Pp]refeit|[Pp]resident|[Gg]overnador|[Ss]ecret|[Dd]iretor|[Cc][âa]mara|[Mm]esa"
    r"|[Cc]onselho|[Ss]uperint|[Cc]hefe|[Mm]inistr|[Cc]oorden|[Gg]erent|[Cc]omiss)|(?:Eu|EU|N[óo]s|N[ÓO]S)\b,?\s"
    r"|[A-ZÀ-Ü][^.;:]{3,140}?,\s*(?:[Pp]refeit|PREFEIT|[Pp]resident|PRESIDENT|[Gg]overnador|GOVERNADOR|[Ss]ecret[áa]ri|SECRET[ÁA]RI|[Vv]ice-))")
NO_USO = re.compile(r"(?i)^[^.;:]{3,300}?\b(?:no\s+uso|no\s+exerc[íi]cio|usando)\s+d[aeo]s?\s+(?:suas\s+)?(?:atribui|compet|prerrog|poder|faculdade|delega)")
MOTIVO = re.compile(
    r"(?i)^\W*(?:(?:e\s+)?considerando|tendo\s+em\s+vista|de\s+acordo\s+com|em\s+conformidade|em\s+cumprimento|nos\s+termos"
    r"|com\s+(?:base|fulcro|fundamento)|atendendo|no\s+uso|usando\s+d|na\s+forma)")
ORDEM = (r"(?:resolve(?:m|u|ram)?|decreta(?:m|ram)?|decid(?:e|em|iu|iram)|determin(?:a|am|ou|aram)|deliber(?:a|am|ou|aram)|promulgam?|sanciona|faz\s+publicar)"
         r"(?:\s+[oa]\s+seguinte\s+[\w -]{3,40}?)?")
DEPOIS_DA_ORDEM = re.compile(  # "resolve: ...", "resolve nomear...", "decide pela..."
    r"(?is)\b(?:" + ORDEM + r"\s*(?:[:,]|\s-|\s(?=art))[\s:,.–-]*|(?:resolve[mu]?|decidem?)\s*(?=[a-zà-ü]{2,}[aei]r\b)|(?:decide[m]?|deliber[aou])\s+(?=(?:pel|por)))(.{25,})$")
FIM_DO_PREAMBULO = re.compile(r"(?i)\b" + ORDEM + r"\W*$")
EXPEDIENTE = re.compile(  # a publicação, a tramitação, o papel timbrado, o fecho: linhas que não dizem do que a norma trata
    r"""(?ix)^\W*(?:
      (?:proced[êe]ncia|natureza|fonte|notas?)\s*[:–-].{0,400}$
    | (?:origem|autor(?:ia|es)?|iniciativa|c[óo]digo\ identificador|data|protocol(?:o|ado)|proc(?:esso)?|publica[çc][ãa]o|publicado\ por
        |assinado\ digitalmente\ por|vers[ãa]o)\s*(?::|n?[º°.]\s*\d|\d).{0,140}$
    | (?:\d+\W{0,3})?(?:processo|interessad[oa]s?|delibera[çc][ãa]o)\s*:.{0,140}$
    | (?:lei\ )?(?:re)?publi(?:cad[oa]|que-se|ca[çc][ãa]o\ (?:n[oa]\ )?d(?:\.?o|i[áa]rio))
    | retifica[çc][ãa]o\ no\ d(?:\.?o|i[áa]rio).{0,60}$ | (?:em|aos?)\ \d{1,2}\s*[º°]?\ de\ \w+\ de\ [\d.]{4,5}\W*$ | registr(?:ad[oa]|e-se)\b
    | (?:(?:revogad|retificad|convalidad|consolidad|prorrogad|regulamentad|alterad)[oa]s?(?:\ e\ )?)+\b
        (?:\W*$|\W+(?:pel[oa]s?|por|em|n[oa]|at[ée]|parcial\w*|tacit\w*|conforme|ver|vide)\b.{0,240}$)
    | regulamenta[çc][ãa]o\W+(?:lei|decreto)\b.{0,80}$ | ver\ retifica[çc][ãa]o\b.{0,60}$
    | \(?complementar\ [àa]\ publicad.{0,200}$ | ratifica[çc][ãa]o\ nacional | d\.?\ ?o\.?\ ?[emu]?\.?\s*(?:n?[º°.]|\d|de\b) | d\.?a\.?\s*(?:n?[º°.]|\d)
    | (?:https?:|www\.) | \(?(?:origem\ do\ )?projeto\ de\ (?:lei|resolu|decreto|emenda) | ver\ (?:lei|decreto|lc|adi)\b | adi\b | vide\b.{0,240}$
    | p[áa]g(?:ina)?\W{0,2}\s*\d | clique\ para | [oe]ste?\ texto | o\ texto\ d | \(?texto\ compl?(?:ilado|eto) | documento\b | anexo\b | icp\ n | (?:\d+ª\ )?promotoria\ de
    | (?:estado|munic[íi]pio|prefeitura|c[âa]mara|assembl[ée]ia|pa[çc]o|pal[áa]cio|gabinete|secretaria|minist[ée]rio|departamento|diretoria
        |superintend[êe]ncia|di[áa]rio\ oficial|poder\ (?:executivo|legislativo)|atos?\ d[oe])\b[^.;]{0,110}\.?$
    | (?:estado|munic[íi]pio|prefeitura|c[âa]mara)\b.{0,400}\b(?:cep|cnpj|c\.n\.p\.j|fones?|telefones?|fax)\b.{0,200}$
    | (?:gabinete|pal[áa]cio|pa[çc]o|prefeitura|c[âa]mara|sala\ das|munic[íi]pio|secretaria)\b[^.;]{0,140}?,\s*(?:em|aos?)?\s*\d{1,2}\s*[º°]?\s*(?:de|/)
    | (?:prefeit[oa]|president[ea]|governador[a]?|secret[áa]ri[oa]|diretor[a]?|ministr[oa]|superintendente|gerente|chefe)\b[^.;:]{0,70}$
    )""")
PROCESSO = re.compile(   # "Processo nº 48500.1/2025-11. Interessado: Fulano. Objeto: Declarar de utilidade pública..."
    r"(?is)^\W*processos?\s*(?:n[º°os.]*)?\s*:?\s*[\d./ e,-]{8,}\W*(?P<quem>(?:interessad|fiscalizad)[oa]s?\b.*?)?"
    r"\s*(?:objeto(?:\s+e\s+fundamento\s+lega[li])?\s*:\s*(?P<objeto>.*))?$")
SO_NOMES = re.compile(r"^\W*(?:(?:" + NOME + r"|d[aeo]s?|D[AEO]S?|e|E|em|n[ao])(?:\s+|[-/.,]\s*|\W*$)){1,12}$")   # assinatura, órgão, título de quadro
UM_ARTIGO = re.compile(r"(?i)^\W*(?:art(?:igo|\.)?\s*(?:\d|[úu]nico)|§|par[áa]grafo\s+[úu]nico|[ivx]+\s*[-–])")
ARTIGO_1 = re.compile(r"(?i)^\W*art(?:igo|\.)?\s*(?:1\s*[.º°o]*|[úu]nico)[\s.:–-]+(?=\S)")
SO_O_NUMERO = re.compile(r"(?i)^\W*art(?:igo|\.)?\s*(?:1\s*[.º°o]*|[úu]nico)\W*$")
FICA = re.compile(r"(?i)^\W*(?=ficam?\s)")   # o artigo 1º de quem não numera o único que tem
OUTRO_ARTIGO_1 = re.compile(r"(?<=[.:;])\s+(?:Art(?:igo|\.)?|ART(?:IGO|\.)?)\s*1\s*[º°o.]")
ONDE_SE_LE = re.compile(r"(?i)\bonde\s+se\s+l[êe]\b|\bleia-se\b")
NO_ATO = re.compile(r"(?i)^\W*n[oa]s?\s")   # "No Ato nº 5, publicado no DOU...": é a retificação do próprio ato, e não a epígrafe dele
LETRAS_SOLTAS = re.compile(r"\b(?:[A-ZÀ-Ü] ){4,}[A-ZÀ-Ü]\b")   # "R E S O L V E"
PONTILHADO = re.compile(r"(?:\s*\.){4,}")
FIM_DE_FRASE = re.compile(r"[.;:!?]\W{0,8}$")
LIGA = re.compile(r"(?i)(?:,|\b(?:d[aeo]s?|n[ao]s?|e|a|o|as|os|à|ao|aos|em|com|para|por|que|n[º°o]\.?|lei|decreto|artigo|art\.))$")
RECORTE = re.compile(r"diariomunicipal\.(?:com|org)|(?m:^Publicado por:)")   # diário coletivo: colunas e atos vizinhos misturados
EMENTA_CURTA = 100      # abaixo disto ("DENOMINA VIA PÚBLICA") o artigo 1º pode ir junto: é ele que traz os nomes
PARAGRAFOS_LIDOS = 24


def comeca_como_ementa(t):
    palavras = chave(t[:60]).split()
    return bool(palavras) and (palavras[0] in COMECOS_DE_EMENTA or palavras[0] == "da" and bool(DA_NOME.match(t)))


def sem_epigrafe(t, numero):
    """`t` sem "LEI Nº 123, DE 4 DE MAIO DE 2020" no começo, quando o número é o do título."""
    for m in NUMERO_DA_NORMA.finditer(t[:220]):
        if m[1].replace(".", "").lstrip("0") == numero:
            antes = t[:m.start(1)]
            if not ESPECIE.search(antes) or OUTRA_NORMA.search(antes) and not ESPECIE.match(antes.lstrip(" \"“'(*-–")):
                break
            return REPUBLICADA.sub("", t[m.end() + RESTO_DA_EPIGRAFE.match(t[m.end():]).end():])
    return t


def sem_clausula(t):
    """`t` até onde começa quem fez a norma ("... e dá outras providências. O PREFEITO MUNICIPAL, no uso...") ou o artigo 1º."""
    for m in CLAUSULA.finditer(t, 12):
        antes, resto = t[:m.start()], t[m.end():m.end() + 260]
        # "AUTORIZA O PREFEITO MUNICIPAL A..." não é o começo da cláusula: sem o ponto antes, é preciso o "no uso", o "faço saber"...
        if antes[-1] in ".;:!?\"”’')»" or re.match(r"(?i)\W*fa[çcz]", m[0]) or FORMULA.search(resto) and not (maiusculo(antes) and maiusculo(resto[:40])):
            t = antes.rstrip(" ,;–-")
            break
    m = OUTRO_ARTIGO_1.search(t, 30)
    return t[:m.start()] if m else t


def acrescenta(ementa, artigo):
    """O artigo 1º diz algo que a ementa curta não diz? "Revogar a Portaria 5, publicada em..." não, depois de "Revoga a Portaria 5"."""
    raizes = {w[:5] for w in chave(ementa).split() if len(w) > 3}
    if len(raizes) <= 4 and not re.search(r"\d", ementa):   # "Concede título de cidadão honorário": falta dizer a quem
        return True
    return len(raizes & {w[:5] for w in chave(artigo).split()}) < 0.7 * len(raizes)


def verbo_no_preambulo(t):
    """O fim de "O Diretor, no uso da competência..., aplica à empresa Tal a penalidade...", em que tudo é um parágrafo só."""
    m = re.search(r"(?i)\btornam?\s+p[úu]blic[oa]s?\s(?=.{25})", t)
    if m:
        return t[m.start():]
    for m in re.finditer(r"[,;]\s+([^\W\d_]{4,})\s(?=.{40})", t):
        if chave(m[1]) in COMECOS_DE_EMENTA:
            return t[m.start(1):]
    return ""


def assunto_do_texto(corpo, titulo):
    tit = chave(titulo or "")
    m = NUMERO_DA_NORMA.search(titulo or "")
    numero = m and m[1].replace(".", "").lstrip("0")
    recorte = bool(RECORTE.search(corpo))
    achado = reserva = motivo = interessado = ""
    vistos = 0
    continua = preambulo = False   # o parágrafo anterior ficou aberto: a ementa, ou o preâmbulo
    motivos = False                # já houve preâmbulo, e a ordem ("resolve:") ainda não veio
    numero_do_artigo = ""          # "Art. 1º" sozinho num parágrafo, e o texto dele no seguinte
    for paragrafo in re.split(r"\n\s*\n|<br\s*/?>|</p>|</div>", corpo):
        bruto = paragrafo.strip()
        if not bruto or bruto[0] in "#>|":
            continua = preambulo = False
            continue
        vistos += 1
        if vistos > PARAGRAFOS_LIDOS:
            break
        t = LETRAS_SOLTAS.sub(lambda m: m[0].replace(" ", ""), texto_simples(bruto))
        if SO_O_NUMERO.match(t):
            numero_do_artigo, continua = "Art. 1º ", False
            continue
        t, numero_do_artigo = numero_do_artigo + t, ""
        if continua:   # a ementa que a fonte quebrou em mais de um parágrafo, ou o que vem depois de "Aprovar:"
            continua = False
            if t and bruto[0] != "<" and (achado[-1] == ":" or t[0].islower() or LIGA.search(achado) or ONDE_SE_LE.match(t)) and not AUTORIDADE.match(t):
                achado += " " + t
                continua = len(achado) < (250 if achado[-1] == ":" else 0 if FIM_DE_FRASE.search(achado) else LIMITE_INDICE)
                continue
        if achado and (len(achado) >= EMENTA_CURTA or UM_ARTIGO.match(achado)):
            break

        # a epígrafe, os rótulos, o lugar e a data, o número do processo
        for _vez in range(3 if numero and not NO_ATO.match(t) else 0):   # há quem repita a epígrafe
            t, antes = sem_epigrafe(t, numero), t
            if t == antes:
                break
        m = ROTULO_DA_EMENTA.search(t[:300])
        t = LUGAR_E_DATA.sub("", t[m.end():] if m else t)
        m = PROCESSO.match(t)
        if m and (m["quem"] or m["objeto"]):
            interessado, t = m["quem"] or "", m["objeto"] or ""
        artigo = UM_ARTIGO.match(t)
        ementa = not artigo and comeca_como_ementa(t) and not EXPEDIENTE.match(t)
        if sum(x.isalpha() for x in t[:400]) < (8 if artigo else 12) or tit and chave(t).startswith(tit[:40]):
            if FIM_DO_PREAMBULO.search(t):   # "RESOLVE" sozinho na linha
                preambulo = motivos = False
            continue

        # o expediente e o preâmbulo, de que só serve o que vem depois de "resolve:"
        if not artigo and not ementa:
            if EXPEDIENTE.match(t) or len(t) < 120 and SO_NOMES.match(t):
                vistos -= 1   # há convênio com trinta linhas de "Prorrogado, até..., pelo..."
                continue
            quem = AUTORIDADE.match(t) and FORMULA.search(t[:1500]) or NO_USO.match(t)
            if quem or preambulo or motivos and t[0].islower() or FIM_DO_PREAMBULO.search(t) or MOTIVO.match(t):
                m = DEPOIS_DA_ORDEM.search(t)
                motivos = not m and not FIM_DO_PREAMBULO.search(t)
                if not m:
                    preambulo = motivos and not FIM_DE_FRASE.search(t)
                    motivo = motivo or (verbo_no_preambulo(t) if quem else "" if preambulo or not MOTIVO.match(t) else t)
                    continue
                t = m[1].strip()
                artigo, ementa = UM_ARTIGO.match(t), comeca_como_ementa(t)
                if not artigo and not ementa and FIM_DO_PREAMBULO.search(t):   # "faz publicar o seguinte: A Assembleia decreta:"
                    preambulo = False
                    continue
            if not artigo and not ementa and maiusculo(t) and not ONDE_SE_LE.search(t):
                continue
        preambulo = False
        primeiro = ARTIGO_1.match(t) or achado and FICA.match(t)
        if achado:   # é ementa curta: só falta o artigo 1º
            if primeiro:
                caput = sem_clausula(t[primeiro.end():])
                if acrescenta(achado, caput):
                    achado += ("" if FIM_DE_FRASE.search(achado) else ".") + " " + caput
                break
            continue
        t = sem_clausula(t)
        if len(t) < 12:
            continue
        if recorte and not ementa and not primeiro:   # pode ser pedaço de outro ato: só vale se não aparecer coisa melhor
            reserva = reserva or t
            continue
        achado = t
        continua = not FIM_DE_FRASE.search(achado) or achado[-1] == ":" and len(achado) < 250
    achado = achado or reserva or motivo
    if interessado:
        achado = (achado + ("" if not achado or FIM_DE_FRASE.search(achado) else ".") + " " + interessado).strip()
    achado = PONTILHADO.sub(" …", achado)
    return (achado[:1].upper() + achado[1:])[:LIMITE_INDICE]


def inicio_do_texto(corpo, titulo):
    """Do que a norma trata, tirado do começo do texto, para quem não tem ementa no cabeçalho.

    Procura a ementa, em caixa alta ou não, e fica com ela sem a epígrafe, o rótulo e a cláusula de quem fez a
    norma. Sem ementa, vale o artigo 1º, ou o que vem depois de "resolve:". Pula o preâmbulo, os considerandos, as
    linhas de expediente ("Procedência:", "Publicado no DOE"), as assinaturas, as citações, as tabelas e os blocos de
    código. Devolve "" quando nada serve: melhor sem resumo do que com o nome de quem assinou.
    """
    corpo = BLOCO_SEM_TEXTO.sub("\n", corpo)
    achado = assunto_do_texto(re.sub(r"```.*?(?:```|$)", "\n", corpo, flags=re.S), titulo)
    if not achado and "```" in corpo:   # há fonte em que a norma toda está num bloco de texto corrido
        achado = assunto_do_texto(re.sub(r"```\w*", "\n\n", corpo), titulo)
    return achado


# --- o que a fonte traz em maiúsculas -----------------------------------------------------------------

# Uma norma em cada quatro tem a ementa toda em maiúsculas, e os decretos federais antigos, sem parte dos acentos: é ruim de ler
# na lista e no buscador. No catálogo e no alto da página ela vai em caixa normal, palavra por palavra. Vale a grafia que o texto
# da própria norma usa naquela vizinhança ("Conceição do Pará"); se ele não traz a palavra, a mais comum nas ementas do acervo,
# que está em site/grafia.tsv (feito por aprender_grafia.py). Só mudam a caixa e os acentos, e o texto da norma fica como a fonte
# o publicou.
GRAFIA = os.path.join(RAIZ, "site", "grafia.tsv")
COMECO_LIDO = 2500       # caracteres do texto da norma em que se procura a grafia
CERTEZA = 40             # em décimos de log-chance (98%): só com ela se muda uma letra de quem usa acentos
PALAVRA = re.compile(r"[^\W\d_ºª]+")
NUMERO = re.compile(r"\d")
MINUSCULA = re.compile(r"[a-zß-öø-ÿ]")
OITO_MAIUSCULAS = re.compile(r"(?:[A-ZÀ-ÖØ-Þ][^A-ZÀ-ÖØ-Þa-zß-öø-ÿ]*){8}")   # sem minúscula no meio
ABRE_FRASE = re.compile(r"[.!?;:]\s|\n")   # entre duas palavras
LIGACAO = frozenset("""a o as os à às e de da do das dos em no na nos nas ao aos com para por pelo pela pelos pelas que se um uma ou
sobre sob entre ate até como seu sua seus suas""".split())
UFS = frozenset("ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split())
PRONOMES = frozenset("se a o as os lo la los las lhe lhes".split())
VERBO = re.compile(r"(?:ndo|[aei]r|[ae]m)$")
ABREVIATURAS = frozenset("arts assoc cia coop dept eireli ltda port proc prof profa univ".split())   # o ponto delas não acaba a frase
ACENTO_AGUDO = re.compile(r"[ÁÉÍÓÚÂÊÔÀÜ]", re.I)   # há fonte que usa til e cedilha, mas nenhum destes
ROMANO = re.compile(r"(?!(?:DI|DIX|MIX)$)(?=[MDCLXVI]{2,}$)M*(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})$")
SEM_VOGAL = re.compile(r"[^AEIOUYÁÉÍÓÚÂÊÔÃÕ]+$")
COMECO_DE_SIGLA = re.compile(   # "PMERJ", "DPI": duas consoantes que não abrem palavra nem nome de gente
    r"(?!B[LR]|C[HLRZ]|D[JRZ]|F[LR]|G[HLNRU]|H|K|L|M[CN]|N|P[FHLNRST]|QU|R|S|T[CHRSZ]|V[LR]|W|Y|Z)[BCDFGJKLMNPQRSTVWXZ]{2}")
MES_DA_DATA = re.compile(r"(?i)(?<=\d)[º°]? de " + MES + r"(?= de \d)")
Palavra = collections.namedtuple("Palavra", "achado chave antes depois conteudo inicio lados")


@functools.lru_cache(maxsize=1 << 17)
def sem_acento(palavra):
    return DIACRITICOS.sub("", unicodedata.normalize("NFD", palavra.lower()))


def palavras(texto, so=None):
    """Cada palavra do texto, sem acento, com as vizinhas: a anterior, a seguinte e a última que não é de ligação.

    No lugar da vizinha, "^" e "$" são as pontas do texto, e "#", um número no meio. `inicio` diz se a palavra abre uma frase;
    `lados` são as duas vizinhas como o texto as escreve. `so` limita às palavras de um conjunto.
    """
    achados = list(PALAVRA.finditer(texto))
    chaves = [sem_acento(m[0]) for m in achados]
    conteudo = "^"
    for i, m in enumerate(achados):
        if so is None or chaves[i] in so:
            anterior, seguinte = achados[i - 1] if i else None, achados[i + 1] if i + 1 < len(achados) else None
            entre = texto[anterior.end():m.start()] if anterior else ""
            antes = "^" if not anterior else "#" if NUMERO.search(entre) else chaves[i - 1]
            depois = "$" if not seguinte else "#" if NUMERO.search(texto, m.end(), seguinte.start()) else chaves[i + 1]
            yield Palavra(m, chaves[i], antes, depois, conteudo, not anterior or bool(ABRE_FRASE.search(entre)),
                          (anterior[0] if anterior else "", seguinte[0] if seguinte else ""))
        if chaves[i] not in LIGACAO:
            conteudo = chaves[i]


def vizinhancas(letras, p, forma=""):
    """As linhas de grafia.tsv que falam da palavra naquele lugar: "de janeiro", "janeiro de>", "rio~janeiro" (a última que não é de
    ligação) e "A-janeiro" (a caixa dessa última: "A" maiúscula, "a" minúscula, "^" se abre a frase; "+" quando ela vem logo antes)."""
    ligada = p.antes in LIGACAO
    linhas = [f"{p.antes} {letras}", f"{letras} {p.depois}>"]
    if ligada:
        linhas.append(f"{p.conteudo}~{letras}")
    if forma:
        linhas.append(f"{forma}{'-' if ligada else '+'}{letras}")
    return linhas


@functools.lru_cache(maxsize=None)
def grafia():
    """As tabelas de grafia.tsv, {palavra ou vizinhança: (grafia, certeza)}: a das letras ("credito": "crédito") e a da caixa."""
    if not os.path.exists(GRAFIA):
        return ()
    with open(GRAFIA, encoding="utf-8") as f:
        return tuple({chave: (forma, int(certeza)) for chave, forma, certeza in (linha.split("\t") for linha in bloco.splitlines())}
                     for bloco in f.read().split("\n\n"))


def mais_provavel(tabela, letras, p, forma=""):
    """(grafia, certeza) da palavra naquele lugar: soma o que dizem as vizinhanças, em décimos de log-chance. (None, 0) se ninguém a conhece."""
    geral = tabela.get(letras)
    if not geral:
        return None, 0
    achadas = [x for x in map(tabela.get, vizinhancas(letras, p, forma)) if x]

    def soma(g):
        base = geral[1] if g == geral[0] else -geral[1]
        return base + sum((certeza if outra == g else -certeza) - base for outra, certeza in achadas)
    return max(((g, soma(g)) for g in {geral[0], *(g for g, _c in achadas)}), key=lambda x: (x[1], x[0]))


def pistas(p):
    """Os lugares do texto em que a grafia da palavra vale também para a ementa, do mais para o menos seguro."""
    tem_antes, tem_depois = p.antes not in ("^", "#"), p.depois not in ("$", "#")
    if tem_antes and tem_depois:
        yield p.antes, p.chave, p.depois
    if tem_antes:
        yield (p.conteudo, p.antes, p.chave, "") if p.antes in LIGACAO else (p.antes, p.chave)
    if tem_depois and p.depois not in LIGACAO:
        yield "", p.chave, p.depois


def grafias_do_texto(corpo, procuradas):
    """{pista: grafia} das palavras procuradas no começo do texto, sem as que abrem frase, em que a maiúscula não diz nada, e sem os
    trechos em maiúsculas."""
    das_letras, da_caixa = grafia()
    limpo = MARCA_MD.sub(lambda m: m.group(1) or "", ETIQUETA.sub(" ", corpo[:COMECO_LIDO]))
    achadas = {}
    for p in palavras(unicodedata.normalize("NFC", limpo), procuradas):
        g = p.achado[0]
        antes, alta, depois = (len(w) > 1 and w.isupper() for w in (p.lados[0], g, p.lados[1]))
        if p.inicio or alta and antes or depois and g[0].isupper():
            continue
        if alta:   # "a LEI nº 5" é destaque; sigla é a que a tabela conhece ou, se não a conhece, a que não tem acento
            usual = da_caixa.get(das_letras.get(p.chave, (g.lower(),))[0])
            if usual and not usual[0].isupper() or not usual and p.chave != g.lower():
                continue
            achadas["", p.chave, ""] = g   # a sigla vale em qualquer lugar
        for pista in pistas(p):
            if pista not in achadas or achadas[pista].islower() and not g.islower():   # escrita dos dois jeitos, vale a maiúscula
                achadas[pista] = g
    return achadas


def com_a_caixa_de(modelo, letras):
    """As letras na caixa do modelo; "" se ele mistura as duas ("PARAíBA") ou não existe."""
    if not modelo or modelo.islower():
        return modelo and letras
    if modelo == modelo.capitalize():
        return letras.capitalize()
    return letras.upper() if modelo.isupper() else ""


def caixa_pelo_lugar(p, letras, vem, antes, depois):
    """A palavra cuja caixa não depende do uso: sigla colada a número, letra solta, UF, algarismo romano. "" se não é o caso.

    `letras` é ela em minúsculas; `vem`, a palavra anterior, já escrita, ou "" se ela abre a frase; `antes` e `depois`, os três
    caracteres de cada lado.
    """
    fonte, chave = p.achado[0], p.chave
    esquerda, direita, colada = antes[-1:] or " ", depois[:1] or " ", bool(PALAVRA.match(antes[-2:-1]))
    if chave == "n" and direita in "º°." or chave == "s" and esquerda in "º°ª'’´":                       # "nº", "nºs", "APAE's"
        return chave
    if colada and esquerda == "(" and direita == ")":                                                     # "servidor(es)"
        return letras
    if colada and esquerda == "-" and chave in PRONOMES and (not vem[:1].isupper() or VERBO.search(vem)):   # "ausentar-se", e não "Aracaju-SE"
        return letras
    if chave not in ("art", "lei", "ex") and (len(fonte) <= 3 and esquerda.isdigit()                      # "5G"
                                              or len(fonte) <= 4 and re.match(r"[-/]\d", depois)          # "BR-101", "DAS-5"
                                              or len(fonte) <= 4 and direita.isdigit() and chave not in LIGACAO
                                              or chave == "das" and esquerda == "-"):                     # "Assessoramento Superiores-DAS"
        return fonte
    if len(fonte) == 1 and (chave not in LIGACAO or esquerda in "-./"                                     # "art. 2º-A", "S/A"
                            or direita in "./" and depois[1:3].lower() != "ou"                            # "A. Silva", mas "e/ou"
                            or letras in "ao" and direita in ",;)" and esquerda in ' "“'):                # "Conjunto A, Lote 1"
        return fonte
    if chave in UFS and re.search(r"[-/(–—]\s?$", antes) and not direita.isalnum() or ROMANO.match(fonte):   # "/RS", "- SP", "XIV"
        return fonte
    return ""


def parece_sigla(fonte, antes, depois):
    """Palavra que nem o texto nem a tabela conhecem: "(IRPEN)", "- FUNDOPIMES,", "SQS"."""
    return 1 < len(fonte) <= 10 and bool(SEM_VOGAL.match(fonte) or len(fonte) < 8 and COMECO_DE_SIGLA.match(fonte) or antes[-1:] == "(" and depois[:1] == ")"
                                         or re.search(r"\s[-–—]\s?$", antes) and re.match(r"[,.;)]|$|\s[-–—]", depois))


def em_caixa_normal(texto, corpo=""):
    """A ementa em maiúsculas passada a caixa normal, com os acentos que a fonte não usou. `corpo` é o texto da norma."""
    if not grafia():
        return texto
    das_letras, da_caixa = grafia()
    texto = unicodedata.normalize("NFC", texto)
    lidas, acentua = list(palavras(texto)), bool(ACENTO_AGUDO.search(texto))
    no_texto = grafias_do_texto(corpo, {p.chave for p in lidas})
    partes, fim, vem, forma, anterior = [], 0, "", "^", ""
    for p in lidas:
        inicio, fonte = p.achado.start(), p.achado[0]
        antes, depois = texto[max(0, inicio - 3):inicio], texto[p.achado.end():p.achado.end() + 3]
        pista = fonte if fonte.islower() or len(fonte) > 1 and fonte == fonte.capitalize() else next(filter(None, map(no_texto.get, [*pistas(p), ("", p.chave, "")])), "")
        # as letras são as do texto da norma ou as da ementa, salvo se é quase certo que falta ou sobra acento
        letras = (pista or fonte).lower()
        usual, certeza = mais_provavel(das_letras, p.chave, p)
        if usual and certeza >= (CERTEZA if pista or acentua else 1):
            letras = usual
        letras = {"á": "à", "ã": "à", "ás": "às", "ãs": "às"}.get(letras, letras)
        g = (caixa_pelo_lugar(p, letras, vem, antes, depois) or letras in LIGACAO and letras or com_a_caixa_de(pista, letras)
             or mais_provavel(da_caixa, letras, p, forma)[0] or com_a_caixa_de(mais_provavel(da_caixa, usual or p.chave, p, forma)[0], letras)
             or (fonte if parece_sigla(fonte, antes, depois) else letras.capitalize()))
        if p.chave not in LIGACAO:
            forma = "^" if p.inicio else "A" if g[0].isupper() else "a"
        vem = "" if p.inicio else g
        entre = texto[fim:inicio]
        if not partes or re.search(r"[.!?]\s+[\"“”'(]*$", entre) and len(anterior) > 3 and anterior not in ABREVIATURAS:
            g = g[0].upper() + g[1:]
        partes += (entre, g)
        fim, anterior = p.achado.end(), p.chave
    return MES_DA_DATA.sub(lambda m: m[0].lower(), "".join(partes) + texto[fim:])


def trechos(resumo):
    """[(se está em maiúsculas, trecho)], frase a frase. A que só destaca um nome ("Nomeia FULANO DE TAL para o cargo") não está."""
    if not OITO_MAIUSCULAS.search(resumo):
        return [(False, resumo)]
    frases = itertools.groupby(re.split(r"(?<=[.!?:;]) ", resumo), lambda f: maiusculo(f) or not MINUSCULA.search(f))
    juntas = [(altas, " ".join(grupo)) for altas, grupo in frases]
    return [(altas and maiusculo(trecho), trecho) for altas, trecho in juntas]


def em_maiusculas(resumo):
    return any(altas for altas, _trecho in trechos(resumo))


def resumo_legivel(resumo, corpo=""):
    return " ".join(em_caixa_normal(trecho, corpo) if altas else trecho for altas, trecho in trechos(resumo))


ESPECIES = frozenset("""ata ato atos autorizativa circular complementar conjunta conjuntas conjunto constitucional consolidada consulta convênio
declaratório decreto deliberação despacho edital emenda executiva executivo homologatória instrução interministerial interna legislativa
legislativo lei leis municipal normativa normativas normativo operacional ordinária orgânica parecer pareceres portaria portarias promulgada
protocolo provimento recomendação resolução resoluções retificação serviço solução súmula técnica""".split())
MESES_POR_EXTENSO = frozenset(MESES.split("|")) | {"março"}
EPIGRAFE = re.compile(r"(?i)\D*(?:\d\S*(?:[^,\d]{0,40},?\s*(?:de\s+)?(?:\d{1,2}[º°]?\s+de\s+" + MES + r"(?:\s+de\s+\d{4})?|\d{1,2}[./]\d{1,2}[./]\d{2,4}))?)?")


CODIGO_DO_SENADO = re.compile(r"\s*\( seq-sf: \d+ \)$")


def titulo_legivel(titulo):
    """"PORTARIA GM/MS Nº 5, DE 3 DE MAIO DE 2020" vira "Portaria GM/MS nº 5, de 3 de maio de 2020".

    Na epígrafe mudam a espécie, o "nº", as preposições e o mês, e a sigla fica como está. O que vem depois dela é ementa. Sai do título
    o código que a base do Senado dá às normas sem número: "Decreto de 02/10/1998 ( seq-sf: 1 )".
    """
    titulo = CODIGO_DO_SENADO.sub("", titulo)
    primeira, letras = PALAVRA.match(titulo), [c for c in titulo if c.isalpha()]
    if not primeira or primeira[0].lower() not in ESPECIES or 2 * sum(c.isupper() for c in letras) <= len(letras) or not grafia():
        return titulo
    caixa = grafia()[1]

    def trocar(m):
        palavra, letras, resto = m[0], m[0].lower(), titulo[m.end():]
        if letras in MESES_POR_EXTENSO or letras in ("de", "da", "dos", "das", "e", "n") or letras == "do" and re.match(r"\s+[^\s\d]", resto):
            return letras
        return palavra.capitalize() if letras in ESPECIES or len(palavra) > 6 and letras in caixa and not caixa[letras][0].isupper() else palavra
    fim = EPIGRAFE.match(titulo).end()
    ementa = titulo[fim:] if re.search(r"[^\W\d_]{4}", titulo[fim:]) else ""
    return PALAVRA.sub(trocar, titulo[:len(titulo) - len(ementa)]) + (ementa and em_caixa_normal(ementa))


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
    if em_maiusculas(resumo):
        resumo = resumo_legivel(resumo, corpo)
        marcas |= EM_MAIUSCULAS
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


ESTADUAL = re.compile(r"[A-Z]{2}/")


def ler_relacoes(repo, itens, normas):
    """(o que cada norma sofre, o que cada norma faz): {caminho: {outro caminho: {letra da relação: dispositivos}}}, só entre as `normas` do
    catálogo, {caminho: (título, data, sem vigor?)}. Os caminhos vão sem "federal/" ou "estaduais/" e sem ".md": o estadual começa pela UF. Os
    dispositivos vão por extenso; "" é a norma inteira, e "?" é a revogação que a base do Senado dá sem dispositivo a uma norma em vigor: não se
    sabe de que parte. Nas estaduais, a revogação da norma inteira está escrita na que revoga, mesmo quando a fonte não a registrou."""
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
                    onde = "" if alvo in sem_vigor or ESTADUAL.match(alvo) else onde or "?"
                faz[quem].setdefault(alvo, {})[letra] = sofre[alvo].setdefault(quem, {})[letra] = onde
    return sofre, faz


def relacoes_da_pasta(pasta, stems, sofre, faz, normas):
    """O arquivo r/<pasta>.json.gz: {"n": [[caminho, título, data], ...], "r": {arquivo: [o que sofre, o que faz, quantas são ao todo]}}, em que
    cada relação é [posição em "n", {letra: dispositivos}], da mais recente para a mais antiga. None sem relação nenhuma."""
    outras, lugar, r = [], {}, {}

    def listar_lado(lado, limite=None):
        ordem = sorted(lado, key=lambda c: (normas[c][1] or "", c), reverse=True)[:limite]
        for c in ordem:
            if c not in lugar:
                lugar[c] = len(outras)
                outras.append([c, *normas[c][:2]])
        return [[lugar[c], lado[c]] for c in ordem]

    for stem in stems:
        eu = f"{pasta}/{stem}".partition("/")[2]
        s, f = sofre.get(eu, {}), faz.get(eu, {})
        if s or f:
            r[stem] = [listar_lado(s), listar_lado(f, LIMITE_RELACOES), [len(s), len(f)]]
    return {"n": outras, "r": r} if r else None


# --- cache por blob -----------------------------------------------------------------------------------

def chave_do_cache(pasta, blob):
    if pasta.startswith("jurisprudencia/"):
        return f"{blob}:{VERSAO_JULGADO}"
    return f"{blob}:f{VERSAO_FEDERAL}" if pasta.startswith("federal/") else blob


def chave_no_arquivo(chave, reg):
    """A chave no arquivo do cache: a do registro que depende de inicio_do_texto() leva a versão dele."""
    julgado = chave.endswith(":" + VERSAO_JULGADO)
    return f"{chave}|{VERSAO_DO_INICIO}" if not julgado and (reg[5] & INICIO_DO_TEXTO or not reg[1]) else chave


def carregar_cache(arquivo):
    cache = {}
    if not arquivo or not os.path.exists(arquivo):
        return cache
    try:
        with gzip.open(arquivo, "rt", encoding="utf-8") as f:
            versao, _, da_grafia = f.readline().rstrip("\n").partition("\t")
            if versao != VERSAO_CACHE:
                print("cache de outra versão: ignorado", file=sys.stderr)
                return {}
            for linha in f:
                guardada, _, reg = linha.rstrip("\n").partition("\t")
                reg, chave = json.loads(reg), guardada.partition("|")[0]
                if chave_no_arquivo(chave, reg) != guardada or da_grafia != VERSAO_DA_GRAFIA and (reg[5] & EM_MAIUSCULAS or em_maiusculas(reg[1])):
                    continue
                cache[chave] = reg
    except (OSError, EOFError, ValueError) as e:  # corrompido: lê tudo de novo
        print(f"cache ilegível ({e}): ignorado", file=sys.stderr)
        return {}
    return cache


def gravar_cache(arquivo, registros):
    tmp = arquivo + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8", compresslevel=6) as f:
        f.write(f"{VERSAO_CACHE}\t{VERSAO_DA_GRAFIA}\n")
        for chave in sorted(registros):
            f.write(chave_no_arquivo(chave, registros[chave]) + "\t" + json.dumps(registros[chave], ensure_ascii=False, separators=(",", ":")) + "\n")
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
        site = paginas_site.Site(sys.modules[__name__], saida, args.estatico, endereco, repo_publico, data_commit, pendentes, bool(escopo))

    novos, usados = {}, {}
    # a ementa do acórdão pode passar do limite: vem depois da decisão, no fim do registro em JSON
    julgados = {b for p in pastas if p.startswith("jurisprudencia/") for _n, b in por_pasta[p]}
    lidos = ler_blobs(repo, faltam, inteiros=julgados)
    postings = collections.defaultdict(lambda: array("I"))
    municipios = collections.defaultdict(collections.Counter)
    inicio_pasta = {}
    docs_federais = {}  # {pasta: docs}, para as normas recentes
    ligaveis = {}  # {caminho sem a área: (título, data, sem vigor?)}, para as relações
    contagem = collections.Counter()
    anos, sem_vigor = array("H"), array("B")  # por id

    i = 0
    for pasta in pastas:
        inicio_pasta[pasta] = i
        tipos, docs, pend, inteiras = [], [], {}, {}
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
            reg = [ocultar_cpf(titulo_legivel(reg[0])), ocultar_cpf(reg[1]), *reg[2:]]
            titulo, resumo, data, numero, tipo, marcas, municipio = reg
            if caminho in pendentes:
                marcas |= PENDENTE
                pend[len(docs)] = pendentes[caminho]
            if site:
                site.considerar(caminho, blob, reg, marcas)
            if tipo not in tipos:
                tipos.append(tipo)
            if len(resumo) > LIMITE_RESUMO:
                if marcas & EM_MAIUSCULAS and not marcas & INICIO_DO_TEXTO and len(resumo) < LIMITE_INDICE:
                    inteiras[len(docs)] = resumo   # para o leitor, que no arquivo da norma só acha a ementa em maiúsculas
                resumo = resumo[:LIMITE_RESUMO - 1].rstrip() + "…"
            docs.append([nome[:-3], titulo, resumo, data, numero, tipos.index(tipo), marcas])
            if itens_relacoes and pasta.startswith(COM_RELACOES):
                ligaveis[caminho.partition("/")[2][:-3]] = titulo, data, bool(marcas & SEM_VIGOR)
            for t, identifica in termos_da_norma(caminho, reg).items():
                postings[t].append(2 * i + identifica)
            if municipio and pasta.startswith("municipais/"):
                municipios["/".join(pasta.split("/")[:3])][municipio] += 1
            anos.append(int(data[:4]) if re.match(r"[12]\d{3}", data or "") else 0)
            sem_vigor.append(bool(marcas & SEM_VIGOR))
            contagem["sem_vigor"] += bool(marcas & SEM_VIGOR)
            contagem["ocr"] += bool(marcas & OCR)
            contagem["inicio_do_texto"] += bool(marcas & INICIO_DO_TEXTO)
            contagem["em_maiusculas"] += bool(marcas & EM_MAIUSCULAS)
            contagem["pendentes"] += bool(marcas & PENDENTE)
            i += 1
        dados = {"tipos": tipos, "docs": docs}
        if pasta.startswith("federal/"):
            docs_federais[pasta] = docs
        if pend:
            dados["pend"] = pend
        if inteiras:
            dados["inteiras"] = inteiras
        gravar_json(os.path.join(base, arquivo_pasta(pasta)), dados)
    total = i
    gravar_json(os.path.join(base, "datas.json"), {"anos": sequencias(anos), "sem_vigor": sequencias(sem_vigor)})
    for _resto in lidos:  # esgota o gerador e espera o git terminar
        raise RuntimeError("git cat-file devolveu blobs a mais")

    com_relacoes = set()
    sofre, faz = {}, {}
    if itens_relacoes:
        sofre, faz = ler_relacoes(repo, itens_relacoes, ligaveis)
        for pasta in pastas:
            dados = relacoes_da_pasta(pasta, [n[:-3] for n, _b in por_pasta[pasta]], sofre, faz, ligaveis) if pasta.startswith(COM_RELACOES) else None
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
        "marcas": {"sem_vigor": SEM_VIGOR, "inicio_do_texto": INICIO_DO_TEXTO, "ocr": OCR, "pendente": PENDENTE, "em_maiusculas": EM_MAIUSCULAS},
        "contagem": dict(contagem),
        "busca": {"versao_termos": VERSAO_TERMOS, "prefixo": PREFIXO, "stop": sorted(STOP),
                  "termos": len(postings), "arquivos_proprios": proprios, "baldes": len(baldes)},
    }
    gravar_json(os.path.join(saida, "dados", "atual.json"),
                {"versao": versao, "commit": commit, "data_commit": data_commit, "gerado_em": estado["gerado_em"]})

    if args.estatico:
        for raiz_est, _dirs, arquivos in os.walk(args.estatico):
            for nome in arquivos:
                if nome == os.path.basename(GRAFIA):   # só a geração a usa
                    continue
                origem = os.path.join(raiz_est, nome)
                destino = os.path.join(saida, os.path.relpath(origem, args.estatico))
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                shutil.copyfile(origem, destino)
        versionar_referencias(os.path.join(saida, "index.html"), args.estatico)
        open(os.path.join(saida, ".nojekyll"), "w").close()

    if site:
        blobs = site.escolher(sofre, faz, ligaveis, docs_federais)
        if args.buscar_ausentes:
            buscar_ausentes(repo, blobs, args.lote)
        cortadas = site.caber(ler_blobs(repo, blobs, inteiros=set(blobs)), tamanho_da_pasta(saida))
        if cortadas:
            paginas_site.avisar(f"{cortadas} normas ficaram sem página, por falta de espaço no site")
        contas = site.escrever(raiz, rotulo_municipio, contagem, recentes[:RECENTES_NA_CAPA], total)
        for pasta, com_pagina in site.por_pasta.items():  # a marca que diz ao leitor do site que a norma tem página
            arquivo = os.path.join(base, arquivo_pasta(pasta))
            with gzip.open(arquivo, "rt", encoding="utf-8") as f:
                dados = json.load(f)
            nomes = {n.arquivo for n in com_pagina}
            for doc in dados["docs"]:
                doc[6] |= paginas_site.TEM_PAGINA if doc[0] in nomes else 0
            gravar_json(arquivo, dados)
        estado["marcas"]["pagina"], estado["paginas"], estado["espaco"] = paginas_site.TEM_PAGINA, contas["paginas"], site.espaco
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
