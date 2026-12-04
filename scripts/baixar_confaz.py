"""CONFAZ: convênios ICM/ICMS, protocolos, ajustes SINIEF, despachos e atos COTEPE do portal oficial, em Markdown.

Fonte: www.confaz.fazenda.gov.br/legislacao, o portal do Conselho Nacional de Política Fazendária. O `robots.txt`
permite tudo (`User-agent: *` com `Disallow:` vazio, conferido em 23/11/2026). A coleta usa um cliente só, a meia
requisição por segundo.

Índice: `sitemap.xml.gz`, o mapa do site que o próprio `robots.txt` aponta; em 1975 e 2015 ele traz exatamente os atos
que a página de índice do ano lista. Entram os endereços regulares de cinco seções:

    /legislacao/convenios/<ano>/CV013_75, CVM021_89, convenio-icms-122-26
    /legislacao/protocolos/<ano>/pt146_12, protocolo-icms-51-18
    /legislacao/ajustes/<ano>/AJ_014_14, AJ029_22, ajuste-sinief-48-21
    /legislacao/despacho/<ano>/dp032_24, despacho-48-26
    /legislacao/atos/<ano>/ac065_21, ac_49_21, ato-cotepe-icms-84-22, ato-cotepe-54-22

Ficam fora do recorte, listados em reguladores/confaz/_indice/fora-do-recorte.json: retificações avulsas, redações
anteriores, índices de ano, anexos em PDF, modelos de documentos e os convênios sem número de 1966 a 1970.

O texto é o que o portal publica: o ato com as notas de alteração, prorrogação e revogação que o CONFAZ acrescenta
("Revogado pelo Conv. ICMS 12/90", "Nova redação dada à cláusula ..."). O arquivo só é gravado quando, todos juntos:

- a epígrafe do próprio texto traz a espécie, o número e o ano do endereço ("CONVÊNIO ICMS 106/04", "PROTOCOLO ICMS
  146, DE 28 DE SETEMBRO DE 2012");
- a data do ato sai da epígrafe ou, nos antigos, do fecho ("Aracaju, SE, 24 de setembro de 2004.") ou do preâmbulo
  ("realizada em Brasília, DF, no dia 15 de julho de 1975"), no ano do endereço; a data do preâmbulo, quando existe,
  tem de ser a mesma, e a da publicação no DOU não pode ser anterior; quando a epígrafe e o preâmbulo discordam, o
  fecho desempata e a data desmentida vai para o cabeçalho (`data_na_epigrafe_da_fonte` ou
  `data_no_preambulo_da_fonte`);
- o corpo tem cláusula ou artigo (ou, no ato antigo de dispositivo único, o verbo de quem celebra e o fecho com a
  data do ato) e não traz imagem (a tabela ou o modelo em imagem não vira texto).

O que não passa fica em reguladores/confaz/_falhas.jsonl, com o motivo.

Com `--imagem-pendente`, o ato retido só pela imagem no corpo (o modelo de documento, o mapa ou a tabela escaneada)
entra sem ela: todas as outras condições continuam valendo, o front matter diz quantas imagens ficaram de fora
(`imagens_nao_transcritas`) e o arquivo é anotado em reguladores/confaz/_imagens_pendentes.jsonl, de onde vai para o
registro de pendências de integralidade
(scripts/dados/pendencias-integralidade-publicadas/reguladores/confaz.json).

Despachos e atos COTEPE (`--secoes despacho,atos`, desde 28/11/2026): os despachos do Secretário-Executivo e da
Diretoria do CONFAZ (/legislacao/despacho/<ano>/dp032_24, despacho-48-26) e os atos da Comissão Técnica Permanente do
ICMS (/legislacao/atos/<ano>/ac065_21, ato-cotepe-icms-84-22), em reguladores/confaz/despachos e
reguladores/confaz/atos-cotepe. Valem as mesmas exigências, com a epígrafe de cada série (`ler_epigrafe_dc`): o número
e o ano do endereço; a data da epígrafe, da linha "Em <data>" dos despachos de 2007 a 2017 ou do fecho, sem fecho que a
desminta; quem assina ou decide (o Presidente da COTEPE, o Secretário-Executivo, o Diretor) no alto do texto, no lugar
da cláusula ou do artigo; nenhuma imagem. O ato que já está no acervo pelo DOU, em reguladores/confaz/atos-normativos,
não ganha um segundo arquivo.

    python3 -I scripts/baixar_confaz.py --indice
    python3 -I scripts/baixar_confaz.py --secoes convenios --de 1975 --ate 1975 --despejar
    python3 -I scripts/baixar_confaz.py --de 1966 --ate 2026
    python3 -I scripts/baixar_confaz.py --imagem-pendente
    python3 -I scripts/baixar_confaz.py --secoes despacho,atos --de 1977 --ate 2026
"""
import argparse
import collections
import datetime as dt
import gzip
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import Rede, gravar  # noqa: E402
from html2md import convert  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "reguladores" / "confaz"
FONTE = RAIZ / "reguladores" / "_fonte" / "confaz"
INDICE = PASTA / "_indice"
FALHAS = PASTA / "_falhas.jsonl"
IMAGENS_PENDENTES = PASTA / "_imagens_pendentes.jsonl"
IMAGEM_NO_CORPO = "imagem no corpo do ato: tabela ou modelo que não vira texto"
IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
BASE = "https://www.confaz.fazenda.gov.br/"
SITEMAP = BASE + "sitemap.xml.gz"
RPS = 0.5
ORGAO = "Conselho Nacional de Política Fazendária (CONFAZ)"
VERSAO = ("texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação "
          "que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União")
MESES = "janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split()
MESES_RE = "|".join(MESES)
NOMES_MES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
# seção do portal -> (pasta do acervo, espécie básica)
SECOES = {"convenios": "Convênio", "protocolos": "Protocolo", "ajustes": "Ajuste SINIEF",
          "despacho": "Despacho", "atos": "Ato COTEPE"}
# Seções em que a pasta do acervo tem outro nome que a do portal (despachos do Secretário-Executivo e atos da COTEPE)
PASTAS = {"despacho": "despachos", "atos": "atos-cotepe"}
# Endereço regular: a sigla (ou o nome por extenso), o número e os dois algarismos do ano. "CVM" é o Convênio ICM de
# 1989, quando a numeração do ICM e a do ICMS correram juntas.
ENDERECO = {
    "convenios": re.compile(r"(?:cvm?[-_]?|convenio-icms-)0*(\d{1,4})[-_](\d\d)"),
    "protocolos": re.compile(r"(?:pt[-_]?|protocolo-icms-(?:ndeg-)?)0*(\d{1,4})[-_](\d\d)"),
    "ajustes": re.compile(r"(?:aj[-_]?|ajuste-sinief-)0*(\d{1,4})[-_](\d\d)"),
    # /legislacao/despacho/2024/dp032_24, despacho-48-26
    "despacho": re.compile(r"(?:dp[-_]?|despacho-)0*(\d{1,4})[-_](\d\d)"),
    # /legislacao/atos/2021-1/ac065_21, ac_49_21, ac-79-21, aco53_21, ato-cotepe-icms-84-22, ato-cotepe-54-22,
    # ato-cotepe-icms-no-16-20, atos-cotepe-icms-7-18
    "atos": re.compile(r"(?:ac[-_]?|aco|ato-cotepe-(?:icms-)?(?:no-)?|atos-cotepe-icms-)0*(\d{1,4})[-_](\d\d)"),
}


class Recusa(RuntimeError):
    pass


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c))


def plano(bloco):
    """O bloco do Markdown sem ênfase, sem acento e com um espaço só."""
    bloco = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", bloco)
    return re.sub(r"\s+", " ", sem_acento(re.sub(r"[*_\\`#]", "", bloco))).strip()


def itens_do_sitemap(xml):
    """(itens regulares, endereços fora do recorte por motivo) das três seções, a partir do mapa do site."""
    itens, fora, vistos = [], collections.defaultdict(list), {}
    for url in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml):
        m = re.match(re.escape(BASE) + r"legislacao/(convenios|protocolos|ajustes|despacho|atos)/(.+)$", url)
        if not m:
            continue
        secao, resto = m.group(1), m.group(2)
        partes = resto.split("/")
        pasta = re.fullmatch(r"(\d{4})(?:-\d)?", partes[0])
        if pasta and ".pdf" in resto.lower():
            fora["arquivo anexo (PDF)"].append(url)
            continue
        if not pasta or len(partes) != 2:
            fora["fora das pastas de ano (modelos, índices, anexos)"].append(url)
            continue
        ano, nome = int(pasta.group(1)), partes[1].lower()
        regular = ENDERECO[secao].fullmatch(nome)
        if not regular:
            motivo = ("retificação avulsa" if re.search(r"ret[ie][fg]", nome) else
                      "índice do ano" if re.fullmatch(r"(?:convenios?|protocolos?|despachos?(?:secf)?|atocotepe|atodeclaratorio)_?"
                                                      r"(?:icms)?_?\d{4}|\d{4}", nome) else
                      "redação anterior ou republicação" if re.search(r"anterior|republic", nome) else
                      "convênio sem número (1966 a 1970)" if re.match(r"cv_[a-z]", nome) else
                      "endereço fora do padrão")
            fora[motivo].append(url)
            continue
        numero = int(regular.group(1))
        if int(regular.group(2)) != ano % 100:
            fora["ano do endereço diferente do da pasta"].append(url)
            continue
        icm = secao == "convenios" and nome.startswith("cvm")
        chave = (secao, ano, numero, icm)
        if chave in vistos:
            # a pasta "2017-1" repete atos de 2017: vale o primeiro endereço, na ordem do mapa
            fora["número repetido no mapa do site"].append(url)
            continue
        vistos[chave] = url
        itens.append({"secao": secao, "ano": ano, "numero": numero, "icm": icm, "url": url})
    return sorted(itens, key=lambda i: (i["secao"], i["ano"], i["numero"], i["icm"])), dict(fora)


def corpo_da_pagina(html):
    """O `<div id="parent-fieldname-text">` da página do Plone, inteiro, ou ""."""
    inicio = html.find('<div id="parent-fieldname-text"')
    if inicio < 0:
        return ""
    nivel = 0
    for m in re.finditer(r"<(/?)div\b[^>]*>", html[inicio:]):
        nivel += -1 if m.group(1) else 1
        if nivel == 0:
            return html[inicio:inicio + m.end()]
    return ""


def _data(dia, mes, ano):
    try:
        return dt.date(int(re.sub(r"\s", "", ano)), MESES.index(mes) + 1, int(dia)).isoformat()
    except ValueError:
        return ""


# "CONVÊNIO AE 01/70" e "CONVÊNIO AE-1/73" (a série de 1970 a 1974, antes do CONFAZ), "CONVÊNIO ICM 13/75", "CONVÊNIO ICMS 106/04",
# "PROTOCOLO 02/68", "AJUSTE SINIEF 07/71", "PROTOCOLO ICMS 146, DE 28 DE
# SETEMBRO DE 2012", "CONVÊNIO ICMS Nº 122, DE 23 DE OUTUBRO DE 2026", "AJUSTE SINIEF 23/19, DE 10 DE OUTUBRO DE 2019",
# "AJUSTE SINIEF Nº 48, 09 DE DEZEMBRO DE 2021" (sem o "DE"), "CONVÊNIO ICMS 07, DE27 DE MARÇO DE 1997" e
# "PROTOCOLO ICMS 99, DE 30 DE SETEMBRO DE 200 8" (espaço no meio do ano, da fonte), "AJUSTE SINIEF 3, DE 3 ABRIL DE
# 2009" e "AJUSTE SINIEF 23/17, DE 15 DE DEZEMBRO DE2017" (sem o "de" ou sem o espaço), "CONVÊNIO ICMS 14 , DE 1º DEABRIL
# DE 2011", "CONVÊNIO ICMS 80/18, DE05DE JULHO DE 2018", "CONVÊNIO ICMS 29, DE 3 DE ABRIL 2009", "CONVÊNIO ICMS 89, DE 12
# DE SETEMBRO DE DE 2016" e "CONVÊNIO/ICMS Nº 2, DE 24 DE JANEIRO DE 2023". O número e a data inteira continuam tendo de
# sair da epígrafe, e a data ainda é confrontada com a do preâmbulo. Também "PROTOCOLOICMS 117, DE 26 DE DEZEMBRO DE
# 2011", "PROTOCOLO ICMS 91, DE 16 DE DEZEMBRODE 2011" e "PROTOCOLO ICMS 100, DE 5 DE AGOSTO DE 2009 ()".
EPIGRAFE = re.compile(
    r"^(?P<especie>convenio|protocolo|ajuste sinief)(?:[ /]?(?P<imposto>icms?|ae))?[ -]?(?:n[º°o.]* ?)?0*(?P<numero>\d{1,4}) ?"
    r"(?:/ ?(?P<aa>\d{2}|\d{4}))? ?"
    r"(?:,? ?(?:de ?)?(?P<dia>\d{1,2})[º°o]? ?(?:de ?)?(?P<mes>" + MESES_RE + r") ?(?:de ?)*(?P<ano>\d ?\d ?\d ?\d))?\b")


def ler_epigrafe(blocos):
    """A epígrafe do ato nos primeiros blocos: espécie, imposto, número, ano e, quando ela a traz, a data.

    O portal às vezes quebra a epígrafe em dois blocos ("PROTOCOLO ICMS" e "21/97") ou põe antes dela a marca
    "REVOGADO": vale o primeiro bloco, ou par de blocos vizinhos, que casa inteiro com a forma da epígrafe.
    """
    # "C ONVÊNIO AE 10/72" e "CON VÊNIO ICMS 51": o começo da palavra solto; "04 D E AGOSTO": o "de" partido;
    # "‘PROTOCOLO ICM 48/76": uma aspa solta antes da epígrafe. Da fonte.
    planos = [re.sub(r"\bd e\b", "de", re.sub(r"^(c|con) (?=[a-z]{4})", r"\1", plano(b).lower().lstrip("‘’'\"“” "))) for b in blocos[:6]]
    for i, bloco in enumerate(planos):
        for candidato in (bloco, bloco + " " + planos[i + 1] if i + 1 < len(planos) else ""):
            m = EPIGRAFE.match(candidato)
            if not m or not (m["aa"] or m["ano"]):
                continue
            resto = re.sub(r"\(\s*\)", "", candidato[m.end():]).strip(" .")  # "()": a chamada de nota vazia
            if resto:  # "Convênio ICMS 12/90, que dispõe sobre..." é citação, não epígrafe
                continue
            ano = int(re.sub(r"\s", "", m["ano"])) if m["ano"] else None
            if m["aa"]:
                aa = int(m["aa"])
                if ano is not None and aa % 100 != ano % 100:
                    continue
                if ano is None:
                    ano = aa if aa > 99 else None
            return {"especie": m["especie"], "imposto": m["imposto"] or "", "numero": int(m["numero"]),
                    "aa": int(m["aa"]) % 100 if m["aa"] else None, "ano": ano,
                    "data": _data(m["dia"], m["mes"], m["ano"]) if m["ano"] else "", "bloco": i}
    return None


# "Aracaju, SE, 24 de setembro de 2004.", "Brasília, 31 de março de 1970.", "Rio de Janeiro (GB), 23 de novembro de
# 1972.", "Teresina, PI, 15 de dezembro 2000." (sem o "de" antes do ano, da fonte), "Brasília, (DF) em 14 de julho de
# 1971.", "Cidade do Salvador, Estado da Bahia, em 4 de junho de 1976.", "Brasília, DF, no dia 26 janeiro de 2006.",
# "Brasília, DF, de 21 de fevereiro de 1989.", o protocolo assinado em duas capitais ("Goiânia (GO)/Miracema do Norte
# (TO), 2 de janeiro de 1989.", "Curitiba, Pr/Goiânia, GO, 12 de fevereiro de 1982.", "Cuiabá, Florianópolis, 31 de
# agosto de 2004."), "Brasília, DF 12 de junho de 1982." (sem a vírgula depois da UF), "Rio de Janeiro aos 5 de julho
# de 1974.", "Em 30 de abril de 1979." e "Em, 21 de maio de 1982.".
# O lugar não tem algarismo, e sem a vírgula depois dele o fecho só vale com "aos": a frase de cláusula que termina
# numa data ("a partir de 1º de janeiro de 1979.") e a nota que cita outro ato não são fecho.
_LUGAR = r"[a-z(][a-z .'()/-]{1,40}"
FECHO = re.compile(r"^(?!clausula\b|art\b|artigo\b|paragrafo\b|est[ea]\b)"
                   r"(?:" + _LUGAR + r"(?:, ?" + _LUGAR + r"){0,2},(?: em| aos| no dia| de)? ?"
                   r"|" + _LUGAR + r"(?:, ?" + _LUGAR + r"){1,2} em |" + _LUGAR + r", ?\(?[a-z]{2}\)? |" + _LUGAR + r" aos |em,? )"
                   r"(\d{1,2})[º°o]? (?:de )?(" + MESES_RE + r") (?:de )?(\d{4}) ?\.?$")
PREAMBULO = re.compile(r"\b(?:no|em|do) dia (\d{1,2})[º°o]? de (" + MESES_RE + r") de (\d{4})\b")


def datas_do_texto(blocos, ano):
    """(datas dos fechos, datas dos preâmbulos), só as do ano do ato, na ordem do texto."""
    fechos, preambulos = [], []
    for n, bloco in enumerate(blocos):
        p = plano(bloco).lower()
        m = FECHO.match(p)
        if m and int(m.group(3)) == ano and _data(*m.groups()):
            fechos.append(_data(*m.groups()))
        if n < 14:  # o preâmbulo vem no alto; "no dia" mais abaixo é o texto de uma cláusula
            for m in PREAMBULO.finditer(p):
                if int(m.group(3)) == ano and _data(*m.groups()) and re.search(r"\breuni|\brealizad|\bcelebra", p):
                    preambulos.append(_data(*m.groups()))
    return fechos, preambulos


PUBLICACAO = re.compile(r"(?i)^[·•\s]*(Publica(?:d[oa]|[çc][ãa]o)\s+(?:n[oa]\s+)?D\.?O\.?U\.?.*)$")


def ler_publicacao(blocos, ano):
    """("Publicado no DOU de 30.09.04.", "2004-09-30") pelo bloco do alto do texto; a data quando é uma data."""
    for bloco in blocos[:9]:
        limpo = re.sub(r"\s+", " ", re.sub(r"[*_\\]", "", bloco)).strip()
        m = PUBLICACAO.match(limpo)
        if not m:
            continue
        texto, data = m.group(1).strip(), ""
        d = re.search(r"D\.?O\.?U\.?,?\s*(?:de|em)?\s*(\d{1,2})[./](\d{1,2})[./](\d{4}|\d{2})\b", texto)
        if d:
            aaaa = int(d.group(3))
            if aaaa < 100:
                aaaa += 1900 if aaaa >= 66 else 2000
            if ano <= aaaa <= ano + 2:
                try:
                    data = dt.date(aaaa, int(d.group(2)), int(d.group(1))).isoformat()
                except ValueError:
                    data = ""
        return texto, data
    return "", ""


INICIO_DO_TEXTO = re.compile(r"^(?:o|a|os|as) (?:conselho|ministr|secretari|estado|govern|conferencia|representante|uniao|distrito)")
NOTA = re.compile(r"(?i)^[·•\s]*(?:publica|ratifica|revogad|sem efic[áa]cia|rejeitad|prorrogad|alterad|vide\b|adesão|adesao|"
                  r"aderid|retifica|republica|dispensad|efeitos|nova reda|reda[çc][ãa]o|exclu[íi]d|inclu[íi]d|denunci|"
                  r"convalida|manifesta|ver\b|\(?a ementa n[ãa]o consta)")


def ler_cabecalho(blocos, inicio):
    """(ementa, notas de situação) entre a epígrafe e o preâmbulo.

    A ementa é o bloco logo antes do preâmbulo ("O Conselho Nacional de Política Fazendária...", "Os Estados de...");
    as notas de situação são as que o portal põe no alto ("Revogado pelo Conv. ICMS 12/90", "Sem eficácia...").
    """
    fim = None
    for n in range(inicio + 1, min(len(blocos), inicio + 30)):
        if INICIO_DO_TEXTO.match(plano(blocos[n]).lower()):
            fim = n
            break
    if fim is None:
        return "", []
    cabecalho = []
    for bloco in blocos[inicio + 1:fim]:
        limpo = re.sub(r"\s+", " ", re.sub(r"[*_\\]", "", bloco)).strip(" ·•")
        # o portal quebra a nota antes do número do ato: "Revogado pelo Conv. ICMS" e, no bloco seguinte, "12/90."
        if cabecalho and re.match(r"^\d{1,4}/\d{2}\b", limpo):
            cabecalho[-1] += " " + limpo
        elif limpo:
            cabecalho.append(limpo)
    ementa = ""
    if cabecalho and not NOTA.match(cabecalho[-1]) and len(cabecalho[-1]) > 25 and not re.match(r"^\d", cabecalho[-1]):
        ementa = cabecalho[-1].strip()
    situacao = [re.sub(r" +([.,;])", r"\1", c) for c in cabecalho if re.match(r"(?i)^(?:revogad|sem efic[áa]cia|rejeitad)", c)]
    return ementa, situacao


def nome_do_tipo(epigrafe, item):
    if epigrafe["especie"] == "ajuste sinief":
        return "Ajuste SINIEF"
    imposto = epigrafe["imposto"].upper()
    # "CONVÊNIO Nº 59, DE 8 DE MAIO DE 2026", sem o imposto na epígrafe, é o Convênio ICMS 59/26: o endereço é o da
    # série (CV059_26) e, de 1990 em diante, ela só tem convênios ICMS. O corpo guarda a epígrafe como a fonte a traz.
    # O mesmo no "PROTOCOLO 39/00" (pt039_00), entre os Protocolos ICMS 38/00 e 40/00.
    if not imposto and item["secao"] in ("convenios", "protocolos") and item["ano"] >= 1990:
        imposto = "ICMS"
    return (epigrafe["especie"].replace("convenio", "Convênio").replace("protocolo", "Protocolo")
            + (" " + imposto if imposto else ""))


def montar(item, html, imagem_pendente=False):
    """("ok", dados do arquivo) ou ("retido", motivo e detalhe), a partir do HTML da página.

    Com `imagem_pendente`, o ato com imagem no corpo é montado sem ela e os dados trazem "imagens" (quantas e o tamanho
    da maior): todas as outras condições continuam valendo."""
    corpo_html = corpo_da_pagina(html)
    if not corpo_html:
        return "retido", {"motivo": "página sem o bloco de texto do ato"}
    imagens = IMAGEM.findall(corpo_html)
    if imagens and not imagem_pendente:
        return "retido", {"motivo": IMAGEM_NO_CORPO}
    if imagens:
        corpo_html = IMAGEM.sub("", corpo_html)
    try:
        corpo = convert(corpo_html).strip()
    except ValueError as e:
        return "retido", {"motivo": "o conversor recusou a página", "detalhe": str(e)[:160]}
    blocos = [b for b in corpo.split("\n\n") if b.strip()]
    epigrafe = ler_epigrafe(blocos)
    if not epigrafe:
        return "retido", {"motivo": "epígrafe do ato não reconhecida", "inicio": plano(" / ".join(blocos[:3]))[:160]}
    ano = epigrafe["ano"] or (item["ano"] if epigrafe["aa"] == item["ano"] % 100 else None)
    if (epigrafe["especie"] != sem_acento(SECOES[item["secao"]]).lower() or epigrafe["numero"] != item["numero"]
            or ano != item["ano"] or (item["icm"] and epigrafe["imposto"] != "icm")):
        return "retido", {"motivo": "epígrafe com espécie, número ou ano diferentes dos do endereço",
                          "inicio": plano(blocos[epigrafe["bloco"]])[:160]}
    fechos, preambulos = datas_do_texto(blocos, ano)
    data = epigrafe["data"]
    # o portal erra a data na epígrafe ou no fecho ("DE 1º DE JULHO DE 2022" num ajuste da reunião de 13 de junho,
    # publicado em 14 de junho): as datas que o texto traz têm de concordar
    desmentida = None
    if data and preambulos and data != preambulos[0]:
        # O fecho do próprio texto desempata. "CONVÊNIO ICMS 121, DE 29 DE SETEMBRO DE 1992" traz na epígrafe a data da
        # publicação; a reunião foi "no dia 25 de setembro de 1992" e o ato fecha em "Cuiabá, MT, 25 de setembro de
        # 1992.": a data é a do fecho e a da epígrafe vai para o cabeçalho. O inverso também ("no dia 5 de novembro"
        # num convênio de 5 de dezembro, que fecha em 5 de dezembro). Sem fecho, ou com um fecho para cada data, retém.
        if fechos and fechos[0] == preambulos[0] and data not in fechos:
            desmentida, data = ("data_na_epigrafe_da_fonte", data), preambulos[0]
        elif fechos and fechos[0] == data and preambulos[0] not in fechos:
            desmentida = ("data_no_preambulo_da_fonte", preambulos[0])
        else:
            return "retido", {"motivo": "epígrafe e preâmbulo com datas diferentes", "epigrafe": data, "preambulo": preambulos[0]}
    if not data:
        if fechos and preambulos and fechos[0] != preambulos[0]:
            return "retido", {"motivo": "fecho e preâmbulo com datas diferentes", "fecho": fechos[0],
                              "preambulo": preambulos[0]}
        data = (fechos or preambulos or [""])[0]
    if not data:
        return "retido", {"motivo": "data do ato não encontrada na epígrafe, no fecho nem no preâmbulo"}
    publicacao, data_publicacao = ler_publicacao(blocos, ano)
    if data_publicacao and data_publicacao < data:
        return "retido", {"motivo": "publicação no DOU anterior à data do ato", "data": data, "publicacao": publicacao}
    if data_publicacao and (dt.date.fromisoformat(data_publicacao) - dt.date.fromisoformat(data)).days > 180:
        data_publicacao = ""  # "Publicado no DOU 17.12.04" num ajuste de 12.12.03: fica só o texto da nota
    # O ato antigo de dispositivo único não tem cláusula ("Os Estados signatários acordam em conceder suspensão de
    # ICM..."): vale quando o preâmbulo traz o verbo de quem celebra e o fecho repete a data do ato.
    limpo = re.sub(r"[*_\\]", "", corpo)
    unico = data in fechos and re.search(r"(?i)\b(?:resolvem?|acordam|convencionam|celebram|decidem)\b", limpo)
    if not re.search(r"(?im)^\W*(?:cl[áa]usula|art(?:igo)?\.?)\s", limpo) and not unico:
        return "retido", {"motivo": "texto sem cláusula nem artigo"}
    tipo = nome_do_tipo(epigrafe, item)
    a, m, d = (int(p) for p in data.split("-"))
    titulo = f"{tipo} nº {item['numero']}, de {'1º' if d == 1 else d} de {NOMES_MES[m - 1]} de {a}"
    ementa, situacao = ler_cabecalho(blocos, epigrafe["bloco"])
    marca = any(plano(b).upper() in ("REVOGADO", "REVOGADA") for b in blocos[:epigrafe["bloco"]])
    # "Revogado pelo Conv. ICMS 60/90" e "Revogado a partir de 02.01.78 pelo Conv. ICM 01/78" são do ato inteiro;
    # "Revogada a cláusula segunda pelo..." é parcial
    revogada = True if marca or any(re.match(r"(?i)^revogad[oa](?:[\s,.]|$)(?! *(?:a|o|as|os) (?!partir\b))", s)
                                    for s in situacao) else None
    meta = [("titulo", titulo), ("orgao", ORGAO), ("tipo", tipo), ("numero", str(item["numero"])), ("data", data)]
    if desmentida:  # a redação da fonte fica no corpo; o cabeçalho diz qual data ela traz e o fecho desmente
        meta.append(desmentida)
    if ementa:
        meta.append(("ementa", ementa))
    meta.append(("revogada", revogada))
    if situacao:
        meta.append(("situacao_fonte", " ".join(situacao)))
    meta.append(("versao_texto", VERSAO))
    if imagens:
        n = len(imagens)
        meta.append(("imagens_nao_transcritas", f"{n} {'imagem' if n == 1 else 'imagens'} no corpo do ato na página da "
                     "fonte (modelo de documento, mapa ou tabela escaneada), sem transcrição neste arquivo"))
    if publicacao:
        meta.append(("publicacao", publicacao))
        if data_publicacao:
            meta.append(("data_publicacao", data_publicacao))
    meta += [("fonte", item["url"]), ("sha256_html_fonte", hashlib.sha256(html.encode("utf-8")).hexdigest())]
    slug = f"{sem_acento(tipo).lower().replace(' ', '-')}-{item['numero']}-{ano}"
    dados = {"slug": slug, "meta": meta, "corpo": f"# {titulo}\n\n{corpo}\n"}
    if imagens:
        tamanhos = [len(m.group(1)) * 3 // 4 for i in imagens for m in [re.search(r"base64,([^\"']*)", i)] if m]
        dados["imagens"] = {"imagens": len(imagens), "maior_imagem_bytes": max(tamanhos, default=None)}
    return "ok", dados


# ------------------------------------------------------------------ despachos e atos COTEPE (28/11/2026)
# A epígrafe do despacho mudou de forma com os anos (o portal a reproduz como saiu no DOU):
#   "Despacho nº 04/00, de29.03.00, do Secretário-Executivo da COTEPE/ICMS." e "DESPACHO N o 09/99" (1999 a 2002);
#   "DESPACHO Nº 03, DE 18 DE FEVEREIRO DE 2003.", "DESPACHO nº 08/04, DE 04 OUTUBRO DE 2004", "DESPACHOnº 20/05, DE 9
#   DE JUNHO DE 2005" e "Despacho do Secretario Executivo nº 13/06" (2003 a 2006);
#   "DESPACHO DO SECRETÁRIO-EXECUTIVO", "Em 12 de setembro de 2007" e, no parágrafo da autoridade, "Nº 75 - O
#   Secretário Executivo do Conselho..." (2007 a 2017);
#   "DESPACHO 94, DE 16 DE JULHO DE 2018" e "DESPACHO Nº 74, DE 12 DE DEZEMBRO DE 2022" (2018 em diante).
DESPACHO = re.compile(
    r"^despacho(?: ?do ?secretario[- ]*executivo)? ?(?:n ?[º°o.]* ?)?0*(?P<numero>\d{1,4})(?: ?/ ?(?P<aa>\d{2}|\d{4}))?"
    r"(?:,? ?(?:de ?)?(?P<dia>\d{1,2})[º°o]? ?(?:de ?)?(?P<mes>" + MESES_RE + r") ?(?:de ?)*(?P<ano>\d ?\d ?\d ?\d)"
    r"|,? ?de ?(?P<d>\d{1,2})\.(?P<m>\d{1,2})\.(?P<a>\d{2}|\d{4}),? ?do ?secretari[oa][- ]*executiv[oa]\b.*)?\.?$")
DESPACHO_SEM_NUMERO = re.compile(r"^despacho ?do ?secretario[- ]*executivo\.?$")
EM_DATA = re.compile(r"^em,? (?P<dia>\d{1,2})[º°o]? ?(?:de ?)?(?P<mes>" + MESES_RE + r") ?(?:de ?)*(?P<ano>\d{4})\.?$")
NUMERO_DA_AUTORIDADE = re.compile(r"^n ?[º°o.]* ?0*(?P<numero>\d{1,4}) ?[-–] ?(?:o|a) ?(?:secretari|diretor|presidente)")
# "ATO COTEPE/ICM Nº 05/77, DE 06 DE OUTUBRO DE 1977.", "ATO COTEPE/ICM Nº 03/80, 03 DE JULHO DE 1980.", "ATO COTEPE ICMS
# Nº 09/97, DE 31 DE JULHO DE 1997.", "ATO COTEPE/ICMS Nº 50/98 DE 14 DE JULHO DE 1998.", "ATO COTEPE/ICMS 5, DE 2 DE
# FEVEREIRO DE 2017", "ATO COTEPE/ICMS N° 65, DE 14 DE OUTUBRO DE 2021", "ATO COTEPE/ICMS Nº 117, DE 1º DE DEZEMBRO DE
# 2022", "ATO COTEPE-ICM Nº 01/77" e "ATO/COTEPE/ICMS Nº 04/92" (com hífen ou barra, da fonte) e "ATO COTEPE/ICMS Nº 04/94,
# DE DE ABRIL DE 1994." (sem o dia: a data sai do fecho, que tem de ser do mesmo mês). O ato COTEPE/PMPF e o COTEPE/MVA
# são de outras seções do portal e não casam.
ATO_COTEPE = re.compile(
    r"^ato ?/? ?cotepe ?[/ -]?(?P<imposto>icms?)? ?(?:n ?[º°o.]* ?)?0*(?P<numero>\d{1,4})(?: ?/ ?(?P<aa>\d{2}|\d{4}))?"
    r"(?:,? ?(?:de ?)?(?P<dia>\d{1,2})[º°o]? ?(?:de ?)?(?P<mes>" + MESES_RE + r") ?(?:de ?)*(?P<ano>\d ?\d ?\d ?\d)"
    r"|,? ?de de (?P<mes_sem_dia>" + MESES_RE + r") de (?P<ano_sem_dia>\d{4}))?\.?$")
# quem assina ou decide: "O Presidente da Comissão Técnica Permanente do ICMS", "O Secretário Executivo do CONFAZ",
# "O Diretor da Secretaria-Executiva", "A Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 182ª Reunião",
# "A Secretaria de Fazenda do Estado de Sergipe informa..." (o despacho que publica o comunicado de um Estado)
AUTORIDADE = re.compile(r"^(?:o|a) ?(?:presidente|secretari[oa]|diretor|comissao tecnica|grupo de trabalho)\b")
PUBLICACAO_ENTRE_PARENTESES = re.compile(r"^\(DOU(?: DE)? ?(\d{1,2})\.(\d{1,2})\.(\d{2}|\d{4})\.?\)$")
# A ementa do despacho e do ato começa muitas vezes pelo verbo ("Publica os Laudos de Análise Funcional", "Ratifica os
# Convênios ICM de números 20 a 34/77"): só a nota de publicação, ratificação ou retificação ("Publicado no DOU...",
# "Ratificação Nacional...", "Retificado no DOU...") fica de fora, e não a ementa.
EMENTA_DC = re.compile(r"^(?:disp[oõ]e(?=\b|sobre)|altera|divulga|publica|ratifica|torna|homologa|prorroga|autoriza|concede|"
                       r"estabelece|aprova|revoga|fixa|define|institui|cria|registra|cancela|credencia|descredencia|"
                       r"denuncia|considera|regulamenta|acrescenta|inclui|exclui|informa|comunica|retifica)\b")
NOTA_DC = re.compile(NOTA.pattern.replace("publica|ratifica|", "publica(?:d|[çc])|ratifica(?:d|[çc])|")
                     .replace("retifica|", "retifica(?:d|[çc])|"), NOTA.flags)
# a nota do portal no despacho que publica convênios ou protocolos, às vezes com as palavras coladas ("Textocompleto",
# "emseparado")
TEXTO_EM_SEPARADO = re.compile(r"(?i)^texto ?completo,? ?em ?separado\b")


def ler_epigrafe_dc(secao, blocos):
    """{numero, aa, ano, data, imposto, bloco, fim} da epígrafe do despacho ou do ato COTEPE, ou None.

    `bloco` é onde a epígrafe está e `fim` o último bloco que ela ocupa (no despacho de 2007 a 2017, o "Em <data>" que
    vem logo abaixo). O número do despacho dessa época está no parágrafo da autoridade ("Nº 75 - O Secretário...")."""
    # o hífen suave e os caracteres de largura zero que o portal deixa no meio da data ("Em \xad\xad19 de agosto de 2014")
    planos = [re.sub(r"\s+", " ", re.sub(r"[\u00ad\u200b-\u200d\ufeff]", "", plano(b)).lower().lstrip("‘’'\"“” "))
              for b in blocos[:12]]
    for i, bloco in enumerate(planos[:8]):
        if secao == "atos":
            m = ATO_COTEPE.match(bloco)
            if m:
                ano = int(re.sub(r"\s", "", m["ano"])) if m["ano"] else (int(m["ano_sem_dia"]) if m["ano_sem_dia"] else None)
                return {"numero": int(m["numero"]), "aa": int(m["aa"]) % 100 if m["aa"] else None, "ano": ano,
                        "data": _data(m["dia"], m["mes"], m["ano"]) if m["ano"] else "", "imposto": m["imposto"] or "",
                        "bloco": i, "fim": i, "mes": MESES.index(m["mes_sem_dia"]) + 1 if m["mes_sem_dia"] else None}
            continue
        m = DESPACHO.match(bloco)
        if m:
            if m["ano"]:
                ano, data = int(re.sub(r"\s", "", m["ano"])), _data(m["dia"], m["mes"], m["ano"])
            elif m["a"]:
                ano = int(m["a"]) if len(m["a"]) == 4 else int(m["a"]) + (1900 if int(m["a"]) >= 66 else 2000)
                try:
                    data = dt.date(ano, int(m["m"]), int(m["d"])).isoformat()
                except ValueError:
                    data = ""
            else:
                ano, data = None, ""
            # "Despacho nº 04/00, de29.03.00, do Secretário-Executivo da COTEPE/ICMS." e "Despacho do Secretário Executivo
            # nº 13/06": a epígrafe já diz quem assina
            return {"numero": int(m["numero"]), "aa": int(m["aa"]) % 100 if m["aa"] else None, "ano": ano, "data": data,
                    "imposto": "", "bloco": i, "fim": i, "autoridade": bool(m["a"] or "secretario" in bloco)}
        if DESPACHO_SEM_NUMERO.match(bloco):
            em = next(((j, EM_DATA.match(planos[j])) for j in range(i + 1, min(i + 3, len(planos))) if EM_DATA.match(planos[j])),
                      None)
            numero = next((NUMERO_DA_AUTORIDADE.match(p) for p in planos[i + 1:i + 9] if NUMERO_DA_AUTORIDADE.match(p)), None)
            if not em or not numero:
                return None
            j, d = em
            return {"numero": int(numero["numero"]), "aa": None, "ano": int(d["ano"]), "data": _data(d["dia"], d["mes"], d["ano"]),
                    "imposto": "", "bloco": i, "fim": j, "autoridade": True}
    return None


def ler_publicacao_dc(blocos, ano):
    """A nota de publicação do alto do texto: a de sempre ("Publicado no DOU de 17.07.18.") ou a que o portal põe
    entre parênteses nos atos antigos ("(DOU 11.10.77)", "(DOU DE 05.10.04)")."""
    texto, data = ler_publicacao(blocos, ano)
    if texto:
        return texto, data
    for bloco in blocos[:9]:
        limpo = re.sub(r"\s+", " ", re.sub(r"[*_\\]", "", bloco)).strip()
        m = PUBLICACAO_ENTRE_PARENTESES.match(limpo)
        if m:
            aaaa = int(m.group(3)) if len(m.group(3)) == 4 else int(m.group(3)) + (1900 if int(m.group(3)) >= 66 else 2000)
            try:
                data = dt.date(aaaa, int(m.group(2)), int(m.group(1))).isoformat() if ano <= aaaa <= ano + 2 else ""
            except ValueError:
                data = ""
            return limpo.strip("()"), data
    return "", ""


def montar_dc(item, html, imagem_pendente=False):
    """("ok", dados) ou ("retido", motivo) do despacho ou do ato COTEPE: as mesmas exigências dos convênios, com a
    epígrafe e a forma de cada série. O número e o ano têm de ser os do endereço; a data sai da epígrafe, da linha "Em
    <data>" (despachos de 2007 a 2017) ou do fecho; o texto tem de trazer quem assina ou decide (a autoridade) e, no
    alto, nada de imagem (com `imagem_pendente`, entra sem ela, como nos convênios)."""
    corpo_html = corpo_da_pagina(html)
    if not corpo_html:
        return "retido", {"motivo": "página sem o bloco de texto do ato"}
    imagens = IMAGEM.findall(corpo_html)
    if imagens and not imagem_pendente:
        return "retido", {"motivo": IMAGEM_NO_CORPO}
    if imagens:
        corpo_html = IMAGEM.sub("", corpo_html)
    try:
        corpo = convert(corpo_html).strip()
    except ValueError as e:
        return "retido", {"motivo": "o conversor recusou a página", "detalhe": str(e)[:160]}
    blocos = [b for b in corpo.split("\n\n") if b.strip()]
    epigrafe = ler_epigrafe_dc(item["secao"], blocos)
    if not epigrafe:
        return "retido", {"motivo": "epígrafe do ato não reconhecida", "inicio": plano(" / ".join(blocos[:3]))[:160]}
    ano = epigrafe["ano"] or (item["ano"] if epigrafe["aa"] == item["ano"] % 100 else None)
    if epigrafe["numero"] != item["numero"] or (ano is not None and ano != item["ano"]) or \
            (epigrafe["aa"] is not None and epigrafe["aa"] != item["ano"] % 100):
        return "retido", {"motivo": "epígrafe com espécie, número ou ano diferentes dos do endereço",
                          "inicio": plano(blocos[epigrafe["bloco"]])[:160]}
    ano = item["ano"]
    fechos, _ = datas_do_texto(blocos, ano)
    data = epigrafe["data"]
    if data and not data.startswith(str(ano)):
        return "retido", {"motivo": "epígrafe com espécie, número ou ano diferentes dos do endereço",
                          "inicio": plano(blocos[epigrafe["bloco"]])[:160]}
    if data and fechos and data not in fechos:
        return "retido", {"motivo": "epígrafe e fecho com datas diferentes", "epigrafe": data, "fecho": fechos[0]}
    if not data and epigrafe.get("mes") and fechos and int(fechos[0][5:7]) != epigrafe["mes"]:
        return "retido", {"motivo": "epígrafe e fecho com datas diferentes", "epigrafe": f"mês {epigrafe['mes']:02d}",
                          "fecho": fechos[0]}
    data = data or (fechos or [""])[0]
    if not data:
        return "retido", {"motivo": "data do ato não encontrada na epígrafe nem no fecho"}
    planos = [plano(b).lower() for b in blocos]
    autoridade = next((n for n in range(epigrafe["fim"] + 1, min(len(blocos), epigrafe["fim"] + 12))
                       if AUTORIDADE.match(planos[n]) or NUMERO_DA_AUTORIDADE.match(planos[n])), None)
    if autoridade is None and not epigrafe.get("autoridade"):
        return "retido", {"motivo": "texto sem a autoridade que assina ou decide"}
    if autoridade is None:
        # A epígrafe diz quem assina. O texto começa logo abaixo dela, ou da ementa quando o primeiro bloco é uma
        # ("Dispõe sobre alteração de dados da conta corrente...", "Altera...", "Divulga...").
        primeiro = epigrafe["fim"] + 1
        while primeiro < len(blocos) and (NOTA_DC.match(blocos[primeiro]) or PUBLICACAO_ENTRE_PARENTESES.match(
                re.sub(r"[*_\\]", "", blocos[primeiro]).strip())):
            primeiro += 1
        autoridade = primeiro + 1 if primeiro < len(blocos) and EMENTA_DC.match(planos[primeiro]) else primeiro
    if len(re.sub(r"\W", "", plano(" ".join(blocos[autoridade:])))) < 80:
        return "retido", {"motivo": "texto vazio depois da autoridade"}
    publicacao, data_publicacao = ler_publicacao_dc(blocos, ano)
    if data_publicacao and data_publicacao < data:
        return "retido", {"motivo": "publicação no DOU anterior à data do ato", "data": data, "publicacao": publicacao}
    if data_publicacao and (dt.date.fromisoformat(data_publicacao) - dt.date.fromisoformat(data)).days > 180:
        data_publicacao = ""
    if item["secao"] == "atos":
        imposto = epigrafe["imposto"].upper() or ("ICMS" if ano >= 1989 else "ICM")
        tipo = f"Ato COTEPE/{imposto}"
    else:
        tipo = "Despacho"
    a, m, d = (int(p) for p in data.split("-"))
    titulo = f"{tipo} nº {item['numero']}, de {'1º' if d == 1 else d} de {NOMES_MES[m - 1]} de {a}"
    # ementa e notas de situação: entre a epígrafe (e a nota de publicação) e o bloco da autoridade
    cabecalho = []
    for bloco in blocos[epigrafe["fim"] + 1:autoridade]:
        limpo = re.sub(r"\s+", " ", re.sub(r"[*_\\]", "", bloco)).strip(" ·•")
        if cabecalho and re.match(r"^\d{1,4}/\d{2}\b", limpo):
            cabecalho[-1] += " " + limpo
        elif limpo and not PUBLICACAO.match(limpo) and not PUBLICACAO_ENTRE_PARENTESES.match(limpo):
            cabecalho.append(limpo)
    ementa = ""
    # o despacho que publica convênios ou protocolos não tem ementa: o bloco logo antes da autoridade é a nota do portal
    # "Texto completo, em separado, das normas que integram este Despacho", que aponta para as normas publicadas
    candidatos = [b for b in cabecalho if not TEXTO_EM_SEPARADO.match(b)]
    if candidatos and not NOTA_DC.match(candidatos[-1]) and len(candidatos[-1]) > 25 and not re.match(r"^\d", candidatos[-1]):
        ementa = candidatos[-1].strip()
    situacao = [re.sub(r" +([.,;])", r"\1", c) for c in cabecalho if re.match(r"(?i)^(?:revogad|sem efic[áa]cia|rejeitad)", c)]
    revogada = True if any(re.match(r"(?i)^revogad[oa](?:[\s,.]|$)(?! *(?:a|o|as|os) (?!partir\b))", s) for s in situacao) else None
    meta = [("titulo", titulo), ("orgao", ORGAO), ("tipo", tipo), ("numero", str(item["numero"])), ("data", data)]
    if ementa:
        meta.append(("ementa", ementa))
    meta.append(("revogada", revogada))
    if situacao:
        meta.append(("situacao_fonte", " ".join(situacao)))
    meta.append(("versao_texto", VERSAO))
    if imagens:
        n = len(imagens)
        meta.append(("imagens_nao_transcritas", f"{n} {'imagem' if n == 1 else 'imagens'} no corpo do ato na página da "
                     "fonte (modelo de documento, mapa ou tabela escaneada), sem transcrição neste arquivo"))
    if publicacao:
        meta.append(("publicacao", publicacao))
        if data_publicacao:
            meta.append(("data_publicacao", data_publicacao))
    meta += [("fonte", item["url"]), ("sha256_html_fonte", hashlib.sha256(html.encode("utf-8")).hexdigest())]
    slug = f"{sem_acento(tipo).lower().replace('/', '-').replace(' ', '-')}-{item['numero']}-{ano}"
    dados = {"slug": slug, "meta": meta, "corpo": f"# {titulo}\n\n{corpo}\n"}
    if imagens:
        tamanhos = [len(m.group(1)) * 3 // 4 for i in imagens for m in [re.search(r"base64,([^\"']*)", i)] if m]
        dados["imagens"] = {"imagens": len(imagens), "maior_imagem_bytes": max(tamanhos, default=None)}
    return "ok", dados


def caminho_md(item, slug):
    return PASTA / PASTAS.get(item["secao"], item["secao"]) / str(item["ano"]) / f"{slug}.md"


def slugs_possiveis(item):
    """Os nomes de arquivo que o ato pode ter, para pular o que já está no acervo sem ir à rede."""
    base = {"convenios": ["convenio-icm"] if item["icm"] else ["convenio-icms", "convenio-icm", "convenio-ae", "convenio"],
            "protocolos": ["protocolo-icms", "protocolo-icm", "protocolo-ae", "protocolo"], "ajustes": ["ajuste-sinief"],
            "despacho": ["despacho"], "atos": ["ato-cotepe-icms", "ato-cotepe-icm"]}[item["secao"]]
    return [f"{b}-{item['numero']}-{item['ano']}" for b in base]


def ja_no_acervo_pelo_diario(item):
    """O ato já está no acervo pela publicação original no Diário Oficial, no arquivo com o nome que o DOU lhe dá
    ("convenio-icms-n-84-de-31-de-maio-de-2021-323170484.md"): o texto do portal não entra como um segundo arquivo."""
    if item["secao"] in PASTAS:
        # o DOU dá o nome pela epígrafe e pela data ("ato-cotepe-icms-n-13-de-7-de-marco-de-2018-5758291.md",
        # "ato-cotepe-icms-n-70-19-de-23-de-dezembro-de-2019-...", "despacho-n-1-de-9-de-janeiro-de-2025-..."), na pasta
        # dos atos normativos do ano da publicação: vale o número e o ano do próprio ato
        prefixo = "despacho" if item["secao"] == "despacho" else "ato-cotepe-icms"
        nome = re.compile(rf"{prefixo}-n-0*{item['numero']}(?:-{item['ano'] % 100:02d})?-(?:de-)?\d{{1,2}}-de-[a-z]+-de-"
                          rf"{item['ano']}-\d+\.md")
        return any(nome.fullmatch(p.name) for p in (PASTA / "atos-normativos").glob(f"*/{prefixo}-n-*.md"))
    return any((PASTA / item["secao"] / str(item["ano"])).glob(f"*-n-{item['numero']}-de-*.md"))


def obter(rede, url):
    status, dados, _ = rede.get(url, accept="text/html")
    if status in (401, 403, 429):
        raise Recusa(f"a fonte recusou o acesso (HTTP {status}): {url}")
    return status, dados


def anotar_imagem_pendente(registro):
    """Anota em _imagens_pendentes.jsonl o ato gravado sem as imagens do corpo (uma linha por arquivo)."""
    linhas = []
    if IMAGENS_PENDENTES.exists():
        linhas = [l for l in IMAGENS_PENDENTES.read_text(encoding="utf-8").splitlines()
                  if l.strip() and json.loads(l)["path"] != registro["path"]]
    linhas.append(json.dumps(registro, ensure_ascii=False, sort_keys=True))
    IMAGENS_PENDENTES.write_text("".join(l + "\n" for l in sorted(linhas, key=lambda l: json.loads(l)["path"])),
                                 encoding="utf-8")


def processar(rede, item, imagem_pendente=False):
    falha = {"secao": item["secao"], "ano": item["ano"], "numero": item["numero"], "url": item["url"]}
    # a numeração do ICM e a do ICMS correram juntas em 1989: o arquivo que já existe só dispensa a rede quando é
    # deste endereço
    for slug in slugs_possiveis(item):
        md = caminho_md(item, slug)
        if md.exists():
            cabecalho = md.read_text(encoding="utf-8").split("\n---\n", 1)[0].lower()
            if item["url"].lower().rstrip("/") in cabecalho or item["secao"] != "convenios" or item["ano"] != 1989:
                return "pulado", None
    if ja_no_acervo_pelo_diario(item):
        return "pulado", None
    cache = FONTE / item["secao"] / str(item["ano"]) / (item["url"].rsplit("/", 1)[1].lower() + ".html.gz")
    if cache.exists():
        html = gzip.open(cache).read().decode("utf-8", "replace")
    else:
        status, dados = obter(rede, item["url"])
        if status != 200:
            return "retido", {**falha, "motivo": f"a página respondeu HTTP {status}"}
        html = dados.decode("utf-8", "replace")
    estado, r = (montar_dc if item["secao"] in PASTAS else montar)(item, html, imagem_pendente)
    if estado != "ok":
        cache.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(cache, "wb") as f:
            f.write(html.encode("utf-8"))
        return "retido", {**falha, **r}
    md = caminho_md(item, r["slug"])
    if md.exists():
        return "retido", {**falha, "motivo": "outro endereço do portal já deu origem ao arquivo deste número"}
    gravar(str(md), str(cache), html.encode("utf-8"), r["meta"], r["corpo"])
    if r.get("imagens"):
        anotar_imagem_pendente({"path": md.relative_to(RAIZ).as_posix(), "url": item["url"],
                                "sha256_html": hashlib.sha256(html.encode("utf-8")).hexdigest(), **r["imagens"]})
    return "ok", None


def registrar(falha, ja):
    chave = (falha["url"], falha["motivo"])
    if chave in ja:
        return
    ja.add(chave)
    FALHAS.parent.mkdir(parents=True, exist_ok=True)
    with open(FALHAS, "a", encoding="utf-8") as f:
        f.write(json.dumps(falha, ensure_ascii=False, sort_keys=True) + "\n")


def carregar_indice(rede, baixar):
    arquivo = INDICE / "sitemap.xml.gz"
    if baixar or not arquivo.exists():
        status, dados = obter(rede, SITEMAP)
        if status != 200:
            raise RuntimeError(f"mapa do site: HTTP {status}")
        INDICE.mkdir(parents=True, exist_ok=True)
        arquivo.write_bytes(dados if dados[:2] == b"\x1f\x8b" else gzip.compress(dados))
    itens, fora = itens_do_sitemap(gzip.open(arquivo).read().decode("utf-8", "replace"))
    (INDICE / "itens.json").write_text(json.dumps(itens, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    (INDICE / "fora-do-recorte.json").write_text(json.dumps(fora, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return itens, fora


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--indice", action="store_true", help="baixa o mapa do site de novo e mostra o recorte, sem coletar")
    ap.add_argument("--secoes", default="convenios,protocolos,ajustes")
    ap.add_argument("--de", type=int, default=1966)
    ap.add_argument("--ate", type=int, default=dt.date.today().year)
    ap.add_argument("--despejar", action="store_true", help="mostra o que sairia de cada página, sem gravar o acervo")
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--imagem-pendente", action="store_true",
                    help="refaz só os retidos por imagem no corpo, sem ela, como pendência de integralidade")
    a = ap.parse_args(argv)
    secoes = [s for s in a.secoes.split(",") if s]
    if any(s not in SECOES for s in secoes):
        ap.error(f"seções válidas: {', '.join(SECOES)}")
    rede = Rede(RPS)
    try:
        itens, fora = carregar_indice(rede, a.indice)
        por_secao = collections.Counter(i["secao"] for i in itens)
        print(f"[CONFAZ] mapa do site: {dict(por_secao)}; fora do recorte: { {k: len(v) for k, v in fora.items()} }", flush=True)
        if a.indice:
            return 0
        cont, ja = collections.Counter(), set()
        if FALHAS.exists():
            ja = {(d.get("url"), d.get("motivo")) for d in map(json.loads, FALHAS.read_text(encoding="utf-8").splitlines())}
        com_imagem = {url for url, motivo in ja if motivo == IMAGEM_NO_CORPO}
        alvo = [i for i in itens if i["secao"] in secoes and a.de <= i["ano"] <= a.ate
                and (not a.imagem_pendente or i["url"] in com_imagem)][: a.limite or None]
        for n, item in enumerate(alvo, 1):
            try:
                if a.despejar:
                    status, dados = obter(rede, item["url"])
                    estado, r = montar(item, dados.decode("utf-8", "replace")) if status == 200 else ("retido", {"motivo": f"HTTP {status}"})
                    print(f"    {item['url'].split('/legislacao/')[1]}: {estado} "
                          + (json.dumps(dict(r["meta"]), ensure_ascii=False)[:420] if estado == "ok" else json.dumps(r, ensure_ascii=False)), flush=True)
                    cont[estado] += 1
                    continue
                estado, falha = processar(rede, item, a.imagem_pendente)
            except Recusa:
                raise
            except Exception as e:  # rede ou página malformada: conta e segue
                estado, falha = "erro", None
                print(f"[CONFAZ] erro em {item['url']}: {str(e)[:200]}", flush=True)
            cont[estado] += 1
            if falha:
                registrar(falha, ja)
            if n % 100 == 0 or n == len(alvo):
                print(f"[CONFAZ] {n}/{len(alvo)} {dict(cont)}", flush=True)
    except Recusa as e:
        print(f"[CONFAZ] {e}. Coleta interrompida.", flush=True)
        return 2
    print(f"[CONFAZ] FIM {dict(cont)}", flush=True)
    return 1 if cont["erro"] else 0


if __name__ == "__main__":
    sys.exit(main())
