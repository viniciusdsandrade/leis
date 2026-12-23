"""Baixa a legislação federal (normas.leg.br) e grava em Markdown.

Índice: listas do Senado em federal/_indice/*.json.
Texto: versão compilada vigente ("Current") quando existe; senão a última publicação da norma inteira (a original ou a
republicação integral), seguida das retificações e dos vetos rejeitados que a fonte publicou depois dela.
Norma de que a fonte só tem a errata, e decreto sem artigo próprio, ficam pendentes de revisão da íntegra.
Retomável: pula normas cujo .md já existe. HTML bruto fica em federal/_fonte (gzip).

Uso: python3 -I scripts/baixar_federal.py [--limite N] [--tipos LEI,LCP,...] [--workers 4] [--rps 4]
"""
import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import sys
import threading
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import AVISO_OCR, AVISO_SEM_TEXTO, extrair_texto, ocr_pdf, texto_pdf_para_md  # noqa: E402
from html2md import convert  # noqa: E402
from integridade_html_federal import Visivel
from integridade_anexos_decreto import anexo_proprio_ausente
import identidade_decreto_ementa as pela_ementa  # noqa: E402
from identidade_decreto import MESES, divergencia_epigrafe_decreto, extrair_epigrafe_decreto, numero_normalizado  # noqa: E402

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "federal")
RAIZ = os.path.abspath(RAIZ)
UA = "Mozilla/5.0 (compatible; constituicao-md/1.0)"
API_NORMA = "https://normas.leg.br/api/public/normas?urn={}&tipo_documento=maior-detalhe"
API_SENADO = "https://legis.senado.leg.br/dadosabertos/legislacao/{}.json"

# tipo do Senado -> (pasta, prefixo do arquivo, autoridade e tipo na URN LexML, nome legível).
# A autoridade quase sempre é `federal`, mas as resoluções pertencem à Casa que as editou — é o
# que o próprio portal responde: `urn:lex:br:senado.federal:resolucao:2024-12-19;55`. Errar a
# autoridade não perde a norma (há o recuo pela API do Senado, em `obter_metadados`), só gasta uma
# requisição a mais por item.
TIPOS = {
    "LEI-n": ("leis-ordinarias", "lei", "federal", "lei", "Lei Ordinária"),
    "LEI-sn": ("leis-ordinarias", "lei-sn", "federal", "lei", "Lei (não numerada)"),
    "LCP": ("leis-complementares", "lcp", "federal", "lei.complementar", "Lei Complementar"),
    "LDL": ("leis-delegadas", "ldl", "federal", "lei.delegada", "Lei Delegada"),
    "LCT": ("leis-constitucionais", "lct", "federal", "lei.constitucional", "Lei Constitucional"),
    "DEL": ("decretos-lei", "del", "federal", "decreto.lei", "Decreto-Lei"),
    "DEL-mpv": ("decretos-lei", "del", "federal", "decreto.lei", "Decreto-Lei"),
    "EMC-n": ("emendas-constitucionais", "emc", "federal", "emenda.constitucional",
              "Emenda Constitucional"),
    "EMC-sn": ("emendas-constitucionais", "emc-sn", "federal", "emenda.constitucional", "Emenda Constitucional"),
    "EMR": ("emendas-constitucionais", "emr", "federal", "emenda.constitucional.revisao",
            "Emenda Constitucional de Revisão"),
    "DEC-n": ("decretos", "dec", "federal", "decreto", "Decreto"),
    "DEC-sn": ("decretos-nao-numerados", "dec-sn", "federal", "decreto", "Decreto (não numerado)"),
    "DEC-cl": ("decretos", "dec", "federal", "decreto", "Decreto"),  # "Decreto A de 17/11/1834"
    "DLG": ("decretos-legislativos", "dlg", "federal", "decreto.legislativo", "Decreto Legislativo"),
    "DPL-n": ("decretos-legislativos", "dpl", "federal", "decreto.legislativo",
              "Decreto do Poder Legislativo"),
    "DPL-sn": ("decretos-legislativos", "dpl-sn", "federal", "decreto.legislativo", "Decreto do Poder Legislativo (não numerado)"),
    "MPV-ss": ("medidas-provisorias", "mpv", "federal", "medida.provisoria", "Medida Provisória"),
    "MPV-cs": ("medidas-provisorias", "mpv", "federal", "medida.provisoria", "Medida Provisória"),
    "MPV-n": ("medidas-provisorias", "mpv", "federal", "medida.provisoria", "Medida Provisória"),
    "RSF": ("resolucoes-senado", "rsf", "senado.federal", "resolucao", "Resolução do Senado Federal"),
    "RCN": ("resolucoes-congresso", "rcn", "congresso.nacional", "resolucao",
            "Resolução do Congresso Nacional"),
    "RRC": ("resolucoes-congresso", "rrc", "congresso.nacional", "resolucao",
            "Resolução da Revisão Constitucional"),
    "AIT": ("atos-institucionais", "ait", "federal", "ato.institucional", "Ato Institucional"),
    "ACP": ("atos-complementares", "acp", "federal", "ato.complementar", "Ato Complementar"),
    "ACR": ("atos-institucionais", "acr", "federal", "ato.comando.supremo.revolucao", "Ato do Comando Supremo da Revolução"),
    # a legislação da Corte no Brasil e do Primeiro Reinado que não é lei nem decreto, numa pasta só
    "ALV": ("alvaras-e-cartas", "alv", "federal", "alvara", "Alvará"),
    "CAI": ("alvaras-e-cartas", "cai", "federal", "carta.imperial", "Carta Imperial"),
    "CDL-sn": ("alvaras-e-cartas", "cdl", "federal", "carta.lei", "Carta de Lei"),
    "CRE": ("alvaras-e-cartas", "cre", "federal", "carta.regia", "Carta Régia"),
    "MAN": ("alvaras-e-cartas", "man", "federal", "manifesto", "Manifesto"),
    "PRL": ("alvaras-e-cartas", "prl", "federal", "proclamacao", "Proclamação"),
    "PRT": ("alvaras-e-cartas", "prt", "federal", "portaria", "Portaria Real"),
    "RCA": ("alvaras-e-cartas", "rca", "federal", "reclamacao", "Reclamação"),
    "REG-sn": ("alvaras-e-cartas", "reg", "federal", "regulamento", "Regulamento"),
}


class Limitador:
    """Limita requisições por segundo entre todas as threads."""

    def __init__(self, rps):
        self.intervalo = 1.0 / rps
        self.prox = time.monotonic()
        self.lock = threading.Lock()

    def esperar(self):
        with self.lock:
            agora = time.monotonic()
            espera = self.prox - agora
            self.prox = max(agora, self.prox) + self.intervalo
        if espera > 0:
            time.sleep(espera)


LIMITE = None


def http_get(url, accept="*/*", tentativas=4):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept, "Accept-Encoding": "gzip"})
    ultimo = None
    for n in range(tentativas):
        LIMITE.esperar()
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                dados = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    dados = gzip.decompress(dados)
                return r.status, dados
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):
                raise RuntimeError(f"fonte recusou HTTP {e.code}: {url}") from e
            if e.code in (400, 404):
                return e.code, b""
            ultimo = e
        except Exception as e:  # rede, IncompleteRead, timeout
            ultimo = e
        time.sleep(2 * (n + 1) ** 2)
    raise RuntimeError(f"falhou após {tentativas} tentativas: {url}: {ultimo}")


def expandir_tipos(tipos):
    if not tipos:
        return set(TIPOS)
    if isinstance(tipos, str):
        tipos = tipos.split(",")
    selecionados = set()
    for valor in tipos:
        tipo = valor.strip()
        if not tipo:
            raise ValueError("seleção de tipos vazia")
        if tipo in {"LEI", "MPV", "DPL", "EMC", "DEC", "DEL", "CDL", "REG"}:
            selecionados.update(t for t in TIPOS if t == tipo or t.startswith(tipo + "-"))
        elif tipo in TIPOS:
            selecionados.add(tipo)
        else:
            raise ValueError("tipo/alias desconhecido: " + tipo)
    return selecionados


# Datas que o índice do Senado traz erradas: a "norma" dele e a data certa. A URN continua com a data errada, porque é por ela que
# a API responde.
DATAS_CORRIGIDAS = {
    "DEC-13162-2026-12-13": "12/11/2026",  # o fecho do próprio texto, a sequência dos decretos e o Planalto
    "AIT-12-1969-08-31": "01/09/1969",  # a epígrafe, o fecho e o Planalto
    "AIT-15-1969-09-09": "11/09/1969",  # idem
}


def com_a_data_certa(d):
    certa = DATAS_CORRIGIDAS.get(d.get("norma"))
    if not certa:
        return d
    return {**d, "dataassinatura": certa, "data_na_fonte": d["dataassinatura"],
            "normaNome": d["normaNome"].replace(d["dataassinatura"], certa)}


def carregar_indice(tipos):
    selecionados = expandir_tipos(tipos)
    itens = []
    for arq in sorted(os.listdir(os.path.join(RAIZ, "_indice"))):
        if not arq.endswith(".json"):
            continue
        docs = json.load(open(os.path.join(RAIZ, "_indice", arq), encoding="utf-8"))
        docs = docs["ListaDocumento"]["documentos"]["documento"]
        for d in docs if isinstance(docs, list) else [docs]:
            if d["tipo"] not in selecionados:
                continue
            itens.append(com_a_data_certa(d))
    if not itens:
        raise ValueError("seleção de tipos sem documentos no índice oficial")
    return itens


def numero_oficial(d):
    numero = str(d.get("numero") or d.get("identificacaoLetra") or "")
    if d.get("complemento"):
        numero += "-" + str(d["complemento"]).upper()
    if d.get("reedicao"):
        numero += "-" + str(d["reedicao"])
    return numero


def montar(d):
    pasta, prefixo, autoridade, tipo_urn, nome = TIPOS[d["tipo"]]
    dia, mes, ano = d["dataassinatura"].split("/")
    data = f"{ano}-{mes}-{dia}"
    data_urn = "-".join(reversed(d["data_na_fonte"].split("/"))) if d.get("data_na_fonte") else data
    # as séries "sem número" (lei e decreto não numerados) se identificam pela data mais um
    # sequencial do próprio Senado, que entra na URN como `seq-sf-N`
    if d["tipo"].endswith("-sn") or not numero_oficial(d):
        seq = d.get("sequencia", "0")
        urn = f"urn:lex:br:{autoridade}:{tipo_urn}:{data_urn};seq-sf-{seq}"
        slug = f"{prefixo}-{data}-s{seq}"
    else:
        # medida provisória reeditada: o número oficial carrega a reedição ("1.463-2"), e é assim
        # que ela entra na URN. Antes da EC 32/2001 uma MP podia ser reeditada dezenas de vezes,
        # e cada reedição é uma norma distinta, com texto próprio.
        numero = numero_oficial(d).lower()
        urn = f"urn:lex:br:{autoridade}:{tipo_urn}:{data_urn};{numero}"
        slug = f"{prefixo}-{numero}-{data}"
    md = os.path.join(RAIZ, pasta, ano, slug + ".md")
    fonte = os.path.join(RAIZ, "_fonte", pasta, ano, slug + ".html.gz")
    return {"urn": urn, "slug": slug, "md": md, "fonte": fonte, "data": data, "nome": nome}


class MetadadosFonte(dict):
    pass


def registrar_metadados(urn, bruto):
    sha = hashlib.sha256(bruto).hexdigest()
    pasta = os.path.join(RAIZ, "_fonte", "metadados-normas", hashlib.sha256(urn.encode()).hexdigest())
    os.makedirs(pasta, exist_ok=True)
    path = os.path.join(pasta, sha + ".json.gz")
    if not os.path.exists(path):
        with tempfile.NamedTemporaryFile(dir=pasta, suffix=".tmp", delete=False) as f:
            f.write(gzip.compress(bruto))
            tmp = f.name
        os.replace(tmp, path)
    with gzip.open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != sha:
            raise ValueError("captura imutável de metadados corrompida")
    return {"path": path, "sha256": sha}


def obter_metadados(urn, id_senado):
    st, corpo = http_get(API_NORMA.format(urllib.parse.quote(urn, safe=":;@!~$-.")), "application/json")
    meta = MetadadosFonte(json.loads(corpo)) if st == 200 and corpo.strip() else MetadadosFonte()
    if meta.get("legislationIdentifier") == urn:
        meta.captura = registrar_metadados(urn, corpo)
    if meta.get("encoding") and meta.get("legislationIdentifier") == urn:
        return urn, meta
    # URN montada não bateu: pergunta ao Senado qual é a URN oficial
    st, corpo = http_get(API_SENADO.format(id_senado), "application/json")
    if st == 200 and corpo:
        ident = json.loads(corpo)["DetalheDocumento"]["documentos"]["documento"][0]["identificacao"]
        url = ident.get("urlDocumento") or ""
        if "urn=" in url and url.split("urn=", 1)[1] and url.split("urn=", 1)[1] != urn:
            urn2 = urllib.parse.unquote(url.split("urn=", 1)[1])
            st, corpo = http_get(API_NORMA.format(urllib.parse.quote(urn2, safe=":;@!~$-.")), "application/json")
            meta = MetadadosFonte(json.loads(corpo)) if st == 200 and corpo.strip() else MetadadosFonte()
            if meta.get("legislationIdentifier") == urn2:
                meta.captura = registrar_metadados(urn2, corpo)
            return urn2, meta if meta.get("legislationIdentifier") == urn2 else {}
    return urn, meta if meta.get("legislationIdentifier") == urn else {}


def como_lista(v):
    # JSON-LD: um único valor vem como objeto, vários como lista
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


# O nome que a fonte dá a cada publicação da norma: "Publicação Original", "Republicação Integral", "Retificação" e
# "Publicação de Veto Parcialmente Rejeitado" (os trechos que o Congresso manteve). As duas últimas não trazem a norma.
REPUBLICACAO = re.compile(r"\s*republica[çc][ãa]o", re.I)
SO_UM_TRECHO = re.compile(r"\s*(?:retifica[çc][ãa]o|publica[çc][ãa]o de veto)", re.I)
VEICULO = re.compile(r"\[([^\]]+)\]\s*(?:\((p\.[^)]*)\))?\s*$")


def textos_da_norma(meta):
    """As publicações em HTML que a fonte tem da norma, da mais antiga para a mais nova."""
    encs = [
        e
        for e in como_lista(meta.get("encoding"))
        if isinstance(e, dict) and e.get("contentUrl") and "html" in (e.get("encodingFormat") or "text/html")
    ]
    return sorted(encs, key=lambda e: e.get("datePublished") or "")


def norma_inteira(enc):
    return enc.get("version") == "Original" or bool(REPUBLICACAO.match(enc.get("name") or ""))


def escolher_texto(meta):
    encs = textos_da_norma(meta)
    atual = [e for e in encs if e.get("version") == "Current"]
    if atual:
        return atual[0]
    return ([e for e in encs if norma_inteira(e)] or encs or [None])[-1]


def publicacoes_posteriores(meta, enc):
    """O que completa o texto escolhido: as retificações e os vetos rejeitados que saíram depois dele."""
    if not norma_inteira(enc):
        return []
    desde = enc.get("datePublished") or ""
    return [e for e in textos_da_norma(meta) if e.get("version") != "Current" and not norma_inteira(e)
            and (e.get("datePublished") or "") >= desde]


def nome_da_publicacao(enc):
    """"Retificação (Diário Oficial da União de 12/12/2011, p. 2, col. 1)", do nome que a fonte dá à publicação."""
    nome = " ".join((enc.get("name") or "Publicação posterior").split())
    especie = re.split(r"\s*[\[(]", nome, maxsplit=1)[0]
    onde = VEICULO.search(nome)
    return especie[:1] + especie[1:].lower() + (f" ({', '.join(filter(None, onde.groups()))})" if onde else "")


_MESES_FECHO = "|".join(MESES)
# Fecho datado do próprio decreto, com a marca da era logo depois da data ("Rio de Janeiro, 23 de dezembro de 1925,
# 104º da Independencia e 37º da Republica"; "Palacio do Rio de Janeiro aos 9 de Março de 1889, 68º da Independencia
# e do Imperio"; "Palacio do Governo Provisorio, 17 de janeiro de 1891, 3º da Republica"). A data citada no corpo não
# traz a marca da era.
FECHO_DATADO = re.compile(
    r"\b(?:RIO DE JANEIRO|BRASILIA|CAPITAL FEDERAL|PETROPOLIS|PALACIO DO GOVERNO PROVISORIO"
    r"|SALA DAS SESSOES DO GOVERNO PROVISORIO)[,.;\s]*(?:EM\s+|AOS?\s+)?(?:DE\s*)?"
    r"(?P<dia>\d{1,2})[º°O]?\s*(?:DE\s*)?(?P<mes>" + _MESES_FECHO + r")\s*[,;]?\s*(?:DE\s*)?"
    r"(?P<ano>[12]\.?\d{3})(?!\d)[,.;\s]+(?:\d+\s*[º°O]?\s*(?:ANNO\s+)?DA\s+(?:INDEPENDENCIA|REPUBLICA))")
# O fecho imperial traz a data por extenso ("em trinta e um de Agosto de mil oitocentos setenta e quatro, quinquagesimo
# terceiro da Independencia e do Imperio"), na grafia da época e com o defeito da digitação ("miI", "Lndependencia").
POR_EXTENSO = {"PRIMEIRO": 1, "HUM": 1, "UM": 1, "DOUS": 2, "DOIS": 2, "TREZ": 3, "TRES": 3, "QUATRO": 4, "CINCO": 5, "SEIS": 6, "SETE": 7, "OITO": 8,
               "NOVE": 9, "DEZ": 10, "ONZE": 11, "DOZE": 12, "TREZE": 13, "QUATORZE": 14, "QUATORSE": 14, "CATORZE": 14, "QUINZE": 15,
               "DEZASEIS": 16, "DESASEIS": 16, "DESAZEIS": 16, "DEZESEIS": 16, "DEZESSEIS": 16, "DEZASETE": 17, "DEZESETE": 17, "DEZESSETE": 17, "DEZOITO": 18, "DEZANOVE": 19,
               "DEZENOVE": 19, "VINTE": 20, "TRINTA": 30, "QUARENTA": 40, "CINCOENTA": 50, "CINCOENTRA": 50, "CINQUENTA": 50, "SESSENTA": 60,
               "SETENTA": 70, "OITENTA": 80}
_EXTENSO = "(?:" + "|".join(sorted(POR_EXTENSO, key=len, reverse=True)) + ")"
_EXTENSO = rf"{_EXTENSO}(?:\s+(?:E\s+)?{_EXTENSO})?"
FECHO_IMPERIAL = re.compile(
    rf"\b(?P<dia>{_EXTENSO}|\d{{1,2}}[º°O]?)\s*,?\s+(?:DIAS?\s+)?(?:DO\s+ME[ZS]\s+)?(?:D[EOA]\s+)?(?P<mes>{_MESES_FECHO})\s*,?\s+(?:DE\s+|DO\s+ANNO\s+DE\s+)?"
    rf"(?:MI[LI]\s+OITO[\s-]?CENT[OE]S\s*,?\s*(?:E\s+)?(?P<extenso>{_EXTENSO})(?!\s+E\b)|(?P<ano>1\.?8\d\d))[,.;:\s]+[A-Z\dº°, ]{{0,60}}?\b[IL]N?DEPENDENCIA")
# Fórmula de quem decreta: a imperial ("Hei por bem Decretar", "o Regente em Nome do Imperador ha por bem approvar") ou a
# republicana, com o Presidente (ou o Governo Provisório, a Junta, o Conselho de Ministros) e o verbo dispositivo.
FORMULA_IMPERIAL = re.compile(r"\bH(?:EI|A) POR [BH]EM\b")
AUTORIDADE = re.compile(r"\b(?:(?:VICE-)?PRESIDENTE DA REPUBLICA|CHEFE DO GOVERNO PROVISORIO|GOVERNO PROVISORIO"
                        r"|JUNTA GOVERNATIVA|CONSELHO DE MINISTROS)\b")
VERBO_DISPOSITIVO = re.compile(r"\b(?:RESOLVE|RESOLVEM|DECRETA|DECRETAM|DETERMINA)\b")
# Decreto de publicação: a autoridade não decreta nem resolve, "faz público" (ou "torna público", "faz saber") o
# depósito de uma ratificação, a adesão de um país a uma convenção, a denúncia de um tratado. A fórmula tem de vir
# depois da autoridade: a da ementa ("Faz público o depósito...") não conta.
FORMULA_PUBLICACAO = re.compile(r"\b(?:FAZ|TORNA)\s+PUBLIC(?:[OA]S?|AR)\b|\bFAZ\s+SABER\b")
# Esses decretos costumam trazer a nota diplomática depois das assinaturas ("cuja tradução oficial acompanha o
# presente decreto", "apensa, por cópia, ao presente decreto"). Quando o texto diz que ela o acompanha, ela tem de
# estar lá: nos 1.080 medidos em 23/11/2026 a cauda depois do fecho tem menos de 150 caracteres (só as assinaturas) ou
# mais de 450 (a nota); nada no intervalo. A cauda conta do fim da marca da era em diante.
ACOMPANHAMENTO = re.compile(r"\b(?:ACOMPANHAM?|APP?ENS[OA]S?|ANN?EX[OA]S?|POR\s+COPIA|TRADUC\w+)\b")
CAUDA_COM_ACOMPANHAMENTO = 300


def _maiusculas_sem_acento(texto):
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    texto = re.sub(r"[*_`\\#>|]", " ", texto)
    return re.sub(r"\s+", " ", "".join(c for c in unicodedata.normalize("NFD", texto.upper())
                                       if not unicodedata.combining(c))).strip()


def _por_extenso(palavras):
    return sum(POR_EXTENSO[p] for p in palavras.split() if p != "E")


def fechos_datados(texto):
    """[(data ISO ou "", início, fim)] dos fechos com a marca da era, em algarismos ou por extenso, na ordem do texto."""
    achados = {}
    for m in FECHO_DATADO.finditer(texto):
        achados[m.end()] = (m["dia"], m["mes"], m["ano"].replace(".", ""), m.start())
    for m in FECHO_IMPERIAL.finditer(texto):
        dia = re.sub(r"\D", "", m["dia"]) or _por_extenso(m["dia"])
        ano = m["ano"].replace(".", "") if m["ano"] else 1800 + _por_extenso(m["extenso"])
        if not any(inicio <= m.start() < fim for fim, (*_, inicio) in achados.items()):
            achados[m.end()] = (dia, m["mes"], ano, m.start())
    fechos = []
    for fim, (dia, mes, ano, inicio) in achados.items():
        try:
            fechos.append((dt.date(int(ano), MESES[mes], int(dia)).isoformat(), inicio, fim))
        except ValueError:
            fechos.append(("", inicio, fim))
    return sorted(fechos, key=lambda f: f[1])


def dispositivo_unico_integro(corpo, numero, data):
    """Decreto sem artigo cujo texto se mostra inteiro: o do Império e muitos da República têm dispositivo único
    ("Hei por bem derogar...", "resolve abrir o credito...").

    Exige, todos juntos: epígrafe própria com o número e a data do índice; a fórmula de quem decreta antes do fecho
    (imperial, ou a autoridade republicana com o verbo dispositivo); e o fecho datado com a data do índice e a marca
    da era. A trava de anexo próprio (`anexo_proprio_ausente`) roda antes e continua valendo.

    O decreto de publicação ("O Presidente da República faz público o depósito...") entra pelas mesmas exigências, com
    a fórmula de publicação depois da autoridade no lugar do verbo dispositivo, e mais uma: se o texto diz que uma nota,
    cópia ou tradução o acompanha, ela tem de vir depois do fecho.
    """
    epigrafe = extrair_epigrafe_decreto(corpo)
    if not epigrafe or epigrafe["numero"] != numero_normalizado(numero) or epigrafe["data"] != data:
        return False
    texto = _maiusculas_sem_acento(corpo)
    fechos = [(inicio, fim) for quando, inicio, fim in fechos_datados(texto) if quando == data]
    if not fechos:
        return False
    antes, depois = texto[:fechos[0][0]], texto[fechos[0][1]:]
    autoridade = AUTORIDADE.search(antes)
    if FORMULA_IMPERIAL.search(antes) or (autoridade and VERBO_DISPOSITIVO.search(antes)):
        return True
    if not autoridade or not FORMULA_PUBLICACAO.search(antes, autoridade.end()):
        return False
    return not ACOMPANHAMENTO.search(antes) or len(depois) >= CAUDA_COM_ACOMPANHAMENTO


def data_da_epigrafe_desmentida_pelo_fecho(divergencia, corpo, data):
    """A data que a epígrafe traz, quando o erro é só dela; None quando a divergência se mantém.

    A transcrição do Senado às vezes erra a data na epígrafe ("DECRETO Nº 30.301, DE 20 DE SETEMBRO DE 1951" no
    decreto de 20 de dezembro, que fecha em "Rio de Janeiro, 20 de dezembro de 1951; 130º da Independência e 63º da
    República"). O decreto entra quando, todos juntos: o número da epígrafe é o do índice; o primeiro fecho datado
    com a marca da era (o do próprio decreto, antes de qualquer anexo) traz a data do índice; e nenhum fecho traz a
    data da epígrafe. Número diferente, fecho ausente ou fecho com a data da epígrafe continuam retendo.
    """
    esperada, encontrada = divergencia["identidade_esperada"], divergencia["epigrafe_encontrada"]
    if encontrada["numero"] != esperada["numero"] or encontrada["data"] == data:
        return None
    fechos = [quando for quando, _, _ in fechos_datados(_maiusculas_sem_acento(corpo))]
    return encontrada["data"] if fechos and fechos[0] == data and encontrada["data"] not in fechos else None


ERRATA_AVULSA = "Documento de retificação avulsa; buscar a versão integral da norma"


def motivo_texto_parcial_decreto(tipo, corpo, numero=None, data=None):
    """Motivo para reter o texto como parcial, ou None. Sem `numero` e `data` do índice, o decreto sem artigo fica em
    revisão, como antes; com eles, entra o de dispositivo único que `dispositivo_unico_integro` comprova."""
    if tipo != "DEC-n":
        return None
    limpo = re.sub(r"[*_`\\]", "", corpo)
    artigo = re.search(r"^\s*(?:Artigo|Art\.?)\s*[.º°o]*\s*(?:\d|[úu]nico)", limpo, re.I | re.M)
    errata = re.search(r"^\s*RETIFICA[ÇC][ÃA]O\s*$", limpo, re.I | re.M)
    # A errata pode estar anexada depois da norma completa. O problema é o
    # documento que começa como retificação, mesmo quando cita um artigo inteiro.
    if errata and (not artigo or errata.start() < artigo.start()):
        return ERRATA_AVULSA
    if not artigo:
        if numero and data and dispositivo_unico_integro(corpo, numero, data):
            return None
        return "Sem artigo normativo próprio; íntegra/comando decisório exige revisão específica"
    return None


def yaml_str(v):
    return json.dumps(v if v is not None else "", ensure_ascii=False)


def _e_so_republicacao(md):
    """Arquivo gravado antes da correção que preferia o Original: só a retificação/veto, sem o texto."""
    with open(md, encoding="utf-8") as f:
        cab = f.read(4000)
    return 'versao_texto: "republicação/retificação"' in cab


IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
VISUAL_PENDENTE = "_conteudo_visual_pendente.jsonl"
ANEXO_PENDENTE = "_anexo_pendente.jsonl"
_trava_pendentes = threading.Lock()


def anotar_pendente(arquivo, md, registro):
    """Anota em federal/`arquivo` o decreto gravado em `md` sem as imagens da página ou sem o anexo (uma linha por norma), de
    onde scripts/registrar_lacunas_federais.py o leva para o registro de pendências de integralidade."""
    destino = os.path.join(RAIZ, arquivo)
    registro = {"path": os.path.relpath(md, os.path.dirname(RAIZ)).replace(os.sep, "/"), **registro}
    with _trava_pendentes:
        antes = ""
        if os.path.exists(destino):
            with open(destino, encoding="utf-8") as f:
                antes = f.read()
        linha = json.dumps(registro, ensure_ascii=False, sort_keys=True)
        if json.dumps(registro["path"]) in antes:
            linhas = [l for l in antes.splitlines() if l.strip() and json.loads(l)["path"] != registro["path"]]
            with open(destino, "w", encoding="utf-8") as f:
                f.write("".join(l + "\n" for l in sorted(linhas + [linha])))
        else:  # num lote de milhares, regravar o arquivo a cada decreto custaria gigabytes; `main` o ordena no fim
            with open(destino, "a", encoding="utf-8") as f:
                f.write(linha + "\n")


def ordenar_pendentes():
    for arquivo in (ANEXO_PENDENTE, VISUAL_PENDENTE):
        destino = os.path.join(RAIZ, arquivo)
        if os.path.exists(destino):
            with open(destino, encoding="utf-8") as f:
                linhas = f.read().splitlines()
            if linhas != sorted(linhas):
                with open(destino, "w", encoding="utf-8") as f:
                    f.write("".join(l + "\n" for l in sorted(linhas)))


def retirar_resolvidas(falhas_path):
    """Deixa em `_falhas.jsonl` só o que o acervo ainda não tem, com a última falha de cada norma."""
    with open(falhas_path, encoding="utf-8") as f:
        linhas = [l for l in f.read().splitlines() if l.strip()]
    normas = [json.loads(l).get("norma") for l in linhas]
    ultima = {n: i for i, n in enumerate(normas) if n}
    tem = {d["norma"] for d in carregar_indice(set()) if d["norma"] in ultima and os.path.exists(montar(d)["md"])}
    ficam = [l for i, (l, n) in enumerate(zip(linhas, normas)) if not n or (n not in tem and ultima[n] == i)]
    if ficam != linhas:
        with open(falhas_path + ".tmp", "w", encoding="utf-8") as f:
            f.write("".join(l + "\n" for l in ficam))
        os.replace(falhas_path + ".tmp", falhas_path)
    return len(linhas) - len(ficam)


def resposta_guardada(info, fontes):
    """(metadados, texto, dia em que foi baixado) que uma execução anterior deixou em `fontes`, a pasta federal/_fonte. ValueError quando
    a base tem mais de um texto: o que foi guardado pode não ser o que `escolher_texto` escolheria hoje."""
    pasta = os.path.join(fontes, "metadados-normas", hashlib.sha256(info["urn"].encode()).hexdigest())
    texto = os.path.join(fontes, os.path.relpath(info["fonte"], os.path.join(RAIZ, "_fonte")))
    capturas = [os.path.join(pasta, a) for a in os.listdir(pasta) if a.endswith(".json.gz")] if os.path.isdir(pasta) else []
    if not capturas or not os.path.exists(texto):
        raise ValueError("a norma não está nas fontes guardadas")
    captura = max(capturas, key=os.path.getmtime)
    with gzip.open(captura, "rb") as f:
        bruto = f.read()
    meta = MetadadosFonte(json.loads(bruto))
    meta.captura = {"path": captura, "sha256": hashlib.sha256(bruto).hexdigest()}
    if len(como_lista(meta.get("encoding"))) != 1:
        raise ValueError("a base tem mais de um texto da norma: peça à API")
    with gzip.open(texto, "rb") as f:
        return meta, f.read(), dt.date.fromtimestamp(os.path.getmtime(texto))


def processar(d, *, revisao_identidade=False, refazer_republicacao=False, visual_pendente=False, anexo_pendente=False, fontes=None,
              ementas_do_dia=None):
    """Exige epígrafe própria; modo de revisão só prepara material privado.

    O modo explícito não invalida datas/números completos divergentes e marca
    epígrafes inconclusivas como pendentes. Publicação continua dependente de
    revisão documental complementar, registrada em manifesto separado.

    `fontes` lê as respostas guardadas em vez de pedir à API. `ementas_do_dia` ({data: [(norma, ementa), ...]}) deixa a ementa confirmar o
    decreto cuja epígrafe ou cujo fecho têm erro de digitação (identidade_decreto_ementa.py).
    """
    if revisao_identidade and '_fonte/auditorias/' not in os.path.abspath(RAIZ).replace(os.sep, '/'):
        raise ValueError('Revisão de identidade só pode gravar em área de auditoria, nunca na raiz publicável')
    info = montar(d)
    if os.path.exists(info["md"]) and not (refazer_republicacao and _e_so_republicacao(info["md"])):
        return "pulado", info["slug"], None
    baixado_em = dt.date.today()
    if fontes:
        try:
            meta, guardado, baixado_em = resposta_guardada(info, fontes)
        except ValueError as e:
            return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": info["urn"], "motivo": str(e)}
        urn = info["urn"]
    else:
        urn, meta = obter_metadados(info["urn"], d["id"])
    if urn != info["urn"]:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                                           "urn_esperada": info["urn"], "motivo": "URN oficial divergente; equivalência requer revisão"}
    enc = escolher_texto(meta)
    if not enc:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn}

    url = enc["contentUrl"].replace("/api/binario/", "/api/public/binario/")
    if SO_UM_TRECHO.match(enc.get("name") or ""):
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn, "url": url,
                                           "motivo": f"A fonte só tem um trecho da norma: {nome_da_publicacao(enc)}"}
    st, html = (200, guardado) if fontes else http_get(url, "text/html")
    if st != 200 or not html:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn, "url": url, "http": st}

    if not fontes:
        os.makedirs(os.path.dirname(info["fonte"]), exist_ok=True)
        with gzip.open(info["fonte"], "wb") as f:
            f.write(html)

    imagens, ausente = [], None
    # Algumas publicações vêm em PDF apesar do encoding anunciado como HTML pela API.
    if html.startswith(b"%PDF"):
        _, texto = extrair_texto(html, url)
        if not re.search(r"\bArt\.?\s*\d", texto, re.I):
            reconhecido = ocr_pdf(html)
            if re.search(r"\bArt\.?\s*\d", reconhecido, re.I):
                texto = reconhecido
                corpo = AVISO_OCR + texto_pdf_para_md(texto)
            else:
                return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                                                   "url": url, "motivo": "PDF sem corpo normativo extraível; OCR não recuperou artigos"}
        else:
            corpo = texto_pdf_para_md(texto)
    else:
        html_texto = html.decode("utf-8")
        # Com `visual_pendente`, o decreto com imagem na página (quase sempre traço ou chave de tabela, às vezes uma
        # figura ou um quadro escaneado) entra sem ela, como pendência de integralidade. Todas as outras travas
        # continuam valendo, inclusive a de anexo próprio e a dos outros elementos visuais (svg, vml, fórmula).
        imagens = IMAGEM.findall(html_texto) if visual_pendente and d["tipo"] == "DEC-n" else []
        if imagens:
            html_texto = IMAGEM.sub("", html_texto)
        corpo = convert(html_texto)
        if d["tipo"] == "DEC-n":
            parsed = Visivel()
            parsed.feed(html_texto)
            ausente = anexo_proprio_ausente(corpo, parsed)
            if parsed.visual or (ausente and not anexo_pendente):
                return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                    "url": url, "motivo": "Conteúdo visual exige validação" if parsed.visual else "Anexo próprio ausente do HTML",
                    "elementos_visuais": parsed.visual, "evidencia_anexo": ausente}
    if not corpo.strip() or "\x00" in corpo:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                                           "url": url, "motivo": "corpo vazio ou contém NUL; fonte preservada"}
    parcial = motivo_texto_parcial_decreto(d["tipo"], corpo, numero_oficial(d), info["data"])
    confirmada = None
    if d["tipo"] == "DEC-n" and ementas_do_dia is not None and parcial != ERRATA_AVULSA:
        confirmada = pela_ementa.confirmar(corpo, numero_oficial(d), info["data"], d.get("ementa") or "",
                                           [e for norma, e in ementas_do_dia.get(info["data"], ()) if norma != d["norma"]])
    if parcial and not confirmada:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                                           "url": url, "motivo": parcial}
    epigrafe_pendente = d["tipo"] == "DEC-n" and not extrair_epigrafe_decreto(corpo)
    if epigrafe_pendente and not revisao_identidade and not confirmada:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
            "url": url, "motivo": "Epígrafe própria inconclusiva; identidade exige revisão documental explícita"}
    divergencia = divergencia_epigrafe_decreto(d["tipo"], numero_oficial(d), info["data"], corpo)
    data_na_epigrafe = divergencia and data_da_epigrafe_desmentida_pelo_fecho(divergencia, corpo, info["data"])
    if divergencia and not data_na_epigrafe and not confirmada:
        return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn,
                                           "url": url, **divergencia}
    posteriores = []
    for n, e in enumerate(publicacoes_posteriores(meta, enc), 1):
        endereco = e["contentUrl"].replace("/api/binario/", "/api/public/binario/")
        st, trecho = http_get(endereco, "text/html")
        if st != 200 or not trecho:
            return "sem_texto", info["slug"], {"id": d["id"], "norma": d["norma"], "urn": urn, "url": endereco, "http": st,
                                               "motivo": "Publicação posterior indisponível na fonte"}
        with gzip.open(info["fonte"].replace(".html.gz", f".posterior-{n}.html.gz"), "wb") as f:
            f.write(trecho)
        texto = texto_pdf_para_md(extrair_texto(trecho, endereco)[1]) if trecho.startswith(b"%PDF") else convert(trecho.decode("utf-8"))
        if texto.strip():
            posteriores.append((nome_da_publicacao(e), texto.strip()))
    versao = {"Current": "compilada (texto vigente)", "Original": "original", "Intermediate": "republicação/retificação"}
    if REPUBLICACAO.match(enc.get("name") or ""):
        versao["Intermediate"] = "republicação integral"
    forca = como_lista(meta.get("legislationLegalForce"))
    revogada = False if forca == ["InForce"] else None
    with gzip.open(meta.captura["path"], "rb") as f:
        metadados_brutos = f.read()
    if hashlib.sha256(metadados_brutos).hexdigest() != meta.captura["sha256"]:
        raise ValueError("hash da captura de metadados diverge da resposta associada")
    cab = [
        "---",
        f"titulo: {yaml_str(d['normaNome'].strip())}",
        f"tipo: {yaml_str(info['nome'])}",
        f"numero: {yaml_str(numero_oficial(d))}",
        f"data: {info['data']}",
        f"ementa: {yaml_str((d.get('ementa') or '').strip())}",
        f"revogada: {'false' if revogada is False else 'null'}",
        f"forca_legal_fonte: {yaml_str(json.dumps(forca, ensure_ascii=False))}",
        f"fonte_metadados: {yaml_str(API_NORMA.format(urllib.parse.quote(urn, safe=':;@!~$-.')))}",
        f"sha256_metadados_fonte: {yaml_str(hashlib.sha256(metadados_brutos).hexdigest())}",
        f"versao_texto: {yaml_str(versao.get(enc.get('version'), enc.get('version')))}",
        f"urn: {yaml_str(urn)}",
        f"fonte: {yaml_str('https://normas.leg.br/?urn=' + urn)}",
        f"baixado_em: {baixado_em.isoformat()}",
        "---",
        "",
    ]
    if posteriores:
        cab.insert(-2, "publicacoes_posteriores: " + yaml_str("; ".join(nome for nome, _ in posteriores)))
    if epigrafe_pendente and not confirmada:
        cab.insert(-2, 'identidade_pendente_revisao: true')
    if data_na_epigrafe:  # a redação da fonte fica no corpo; o cabeçalho diz qual data ela traz
        cab.insert(-2, f"data_na_epigrafe_da_fonte: {yaml_str(data_na_epigrafe)}")
    elif confirmada and confirmada["observacao"]:
        cab.insert(-2, f"observacao_fonte: {yaml_str(confirmada['observacao'])}")
    if ausente:
        cab.insert(-2, "anexos_nao_transcritos: " + yaml_str("o anexo não está na página da fonte"))
    if imagens:
        n = len(imagens)
        cab.insert(-2, "imagens_nao_transcritas: " + yaml_str(
            f"{n} {'imagem' if n == 1 else 'imagens'} na página da fonte (traço ou chave de tabela, figura ou quadro "
            "escaneado), sem transcrição neste arquivo"))
    os.makedirs(os.path.dirname(info["md"]), exist_ok=True)
    tmp = info["md"] + ".tmp"
    # o corpo começa pelo título em H1, como nos arquivos estaduais
    titulo = d["normaNome"].strip()
    # o portal às vezes serve um documento vazio (só um espaço). Guarda os metadados e diz por quê.
    aviso = "" if corpo.strip() else AVISO_SEM_TEXTO
    if posteriores:
        corpo = "\n\n".join([corpo.strip()] + [f"## {nome}\n\n{texto}" for nome, texto in posteriores]) + "\n"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(cab) + f"# {titulo}\n\n" + aviso + corpo)
    os.replace(tmp, info["md"])
    registro = {"norma": d["norma"], "urn": urn, "url": url, "sha256_html": hashlib.sha256(html).hexdigest()}
    if ausente:
        anotar_pendente(ANEXO_PENDENTE, info["md"], {**registro, **{k: ausente[k] for k in ("estado", "motivo") if ausente.get(k)},
                                                     **({"remissao": ausente["remissao"][:300]} if ausente.get("remissao") else {})})
    elif imagens:
        tamanhos = [len(m.group(1)) * 3 // 4 for i in imagens for m in [re.search(r"base64,([^\"']*)", i)] if m]
        anotar_pendente(VISUAL_PENDENTE, info["md"], {**registro, "imagens": len(imagens), "maior_imagem_bytes": max(tamanhos, default=None)})
    return "ok", info["slug"], None


def completar_numeros(aplicar=False):
    import hashlib
    mudancas, conflitos = [], []
    for d in carregar_indice(set()):
        if not d.get("complemento") and not d.get("reedicao"):
            continue
        info = montar(d)
        if not os.path.exists(info["md"]):
            continue
        bruto = open(info["md"], "rb").read()
        partes = bruto.split(b"---", 2)
        if len(partes) != 3:
            conflitos.append({"arquivo": info["md"], "motivo": "frontmatter ausente"})
            continue
        cab = partes[1].decode("utf-8")
        urn = re.search(r"^urn:\s*(.+)$", cab, re.M)
        numero = re.search(r"^numero:\s*(.+)$", cab, re.M)
        if not urn or not numero or json.loads(urn[1]) != info["urn"]:
            conflitos.append({"arquivo": info["md"], "urn_esperada": info["urn"], "motivo": "URN não confere com índice"})
            continue
        atual = str(json.loads(numero[1]))
        esperado = numero_oficial(d)
        if atual == esperado:
            continue
        sha = hashlib.sha256(partes[2]).hexdigest()
        registro = {"arquivo": os.path.relpath(info["md"], RAIZ), "id_senado": d["id"], "urn": info["urn"],
                    "numero_anterior": atual, "numero_oficial": esperado, "complemento": d.get("complemento", ""),
                    "reedicao": d.get("reedicao", ""), "sha256_corpo": sha}
        mudancas.append(registro)
        if aplicar:
            partes[1] = re.sub(r"^numero:.*$", lambda _: "numero: " + yaml_str(esperado), cab, count=1, flags=re.M).encode()
            tmp = info["md"] + ".tmp"
            open(tmp, "wb").write(b"---".join(partes))
            os.replace(tmp, info["md"])
            assert hashlib.sha256(open(info["md"], "rb").read().split(b"---", 2)[2]).hexdigest() == sha
    resultado = {"aplicado": aplicar, "criterio": "URN exata do índice oficial; altera apenas numero no frontmatter",
                 "mudancas": mudancas, "conflitos": conflitos}
    if aplicar:
        destino = os.path.join(RAIZ, "_fonte", "auditorias", "numeros-completados-" + dt.datetime.now().strftime("%Y%m%d-%H%M%S") + ".json.gz")
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with gzip.open(destino, "wb") as f:
            f.write(json.dumps(resultado, ensure_ascii=False, indent=2).encode())
    else:
        destino = "/tmp/constituicao-numeros-manifesto.json"
        with open(destino, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)
    print("Números", len(mudancas), "conflitos", len(conflitos), "aplicado", aplicar, "manifesto", destino, flush=True)
    return int(bool(conflitos))


def main():
    global LIMITE
    ap = argparse.ArgumentParser()
    ap.add_argument("--auditar-numeros", action="store_true")
    ap.add_argument("--completar-numeros", action="store_true")
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--tipos", default=None)
    ap.add_argument("--de", type=int, default=0, help="primeiro ano")
    ap.add_argument("--ate", type=int, default=9999, help="último ano")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--rps", type=float, default=4)
    ap.add_argument("--refazer-republicacao", action="store_true",
                    help="regrava arquivos com versao_texto republicação/retificação usando Original/Current")
    ap.add_argument("--amostra", default="", help="lista de normas do Senado (ex.: LEI-10406-2002-01-10,...)")
    ap.add_argument("--visual-pendente", action="store_true",
                    help="grava o decreto com imagem na página sem ela e o anota em federal/" + VISUAL_PENDENTE)
    ap.add_argument("--fontes-guardadas", metavar="DIR", help="lê as respostas de uma execução anterior em DIR (federal/_fonte), sem pedir nada à API")
    ap.add_argument("--anexo-pendente", action="store_true",
                    help="grava também o decreto cuja página não traz o anexo e o anota em federal/" + ANEXO_PENDENTE)
    a = ap.parse_args()
    if not 0 < a.rps <= 4 or a.workers <= 0:
        ap.error("rps deve estar entre0 e4; workers deve ser positivo")
    try:
        tipos = set(a.tipos.split(",")) if a.tipos is not None else set()
        expandir_tipos(tipos)
    except ValueError as exc:
        ap.error(str(exc))
    if a.auditar_numeros or a.completar_numeros:
        return completar_numeros(a.completar_numeros)
    LIMITE = Limitador(a.rps)

    try:
        itens = carregar_indice(tipos)
    except ValueError as exc:
        ap.error(str(exc))
    if a.amostra:
        alvo = set(a.amostra.split(","))
        itens = [d for d in itens if d["norma"] in alvo]
    itens = [d for d in itens if a.de <= int(d["dataassinatura"][-4:]) <= a.ate]
    ementas_do_dia = {}
    for d in carregar_indice({"DEC-n"}):
        ementas_do_dia.setdefault(montar(d)["data"], []).append((d["norma"], d.get("ementa") or ""))
    # mais recentes primeiro: são as mais consultadas
    itens.sort(key=lambda d: d["dataassinatura"][6:] + d["dataassinatura"][3:5] + d["dataassinatura"][:2], reverse=True)
    if a.limite:
        itens = itens[: a.limite]

    falhas_path = os.path.join(RAIZ, "_falhas.jsonl")
    cont = {"ok": 0, "pulado": 0, "sem_texto": 0, "erro": 0}
    inicio = time.time()
    with ThreadPoolExecutor(a.workers) as ex, open(falhas_path, "a", encoding="utf-8") as falhas:
        futs = {ex.submit(processar, d, refazer_republicacao=a.refazer_republicacao,
                          visual_pendente=a.visual_pendente, anexo_pendente=a.anexo_pendente, fontes=a.fontes_guardadas,
                          ementas_do_dia=ementas_do_dia): d for d in itens}
        for n, fut in enumerate(as_completed(futs), 1):
            d = futs[fut]
            try:
                status, slug, extra = fut.result()
            except Exception as e:
                status, slug, extra = "erro", d["norma"], {"id": d["id"], "norma": d["norma"], "erro": str(e)[:300]}
            cont[status] += 1
            if extra and not a.fontes_guardadas:  # a falha do que já foi baixado está anotada desde então
                extra["status"] = status
                falhas.write(json.dumps(extra, ensure_ascii=False) + "\n")
                falhas.flush()
            if n % 50 == 0 or n == len(itens):
                taxa = n / max(1, time.time() - inicio)
                resta = (len(itens) - n) / max(taxa, 1e-9)
                print(f"{n}/{len(itens)} {cont} ~{resta / 60:.0f} min restantes", flush=True)
    ordenar_pendentes()
    print("FIM", cont, f"; {retirar_resolvidas(falhas_path)} anotações saíram de _falhas.jsonl", flush=True)


if __name__ == "__main__":
    sys.exit(main())
