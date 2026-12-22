"""Identidade de um decreto confirmada pela ementa, quando a epígrafe ou o fecho da transcrição têm erro de digitação.

A ementa do índice do Senado e a do texto são registros independentes: um indexador escreveu a primeira, e a segunda veio do
Diário Oficial. Com a ementa concordando, um erro num só dos outros sinais (o número, a data da epígrafe, a data do fecho) não
troca o decreto. Página que traz outro decreto não passa, porque a ementa dela é outra; e ementa que se repete em decretos do mesmo
dia ("Suprime cargo extinto") não confirma nada quando é o número que diverge.
"""
import datetime as dt
import difflib
import re
import unicodedata

from identidade_decreto import MESES, extrair_epigrafe_decreto, numero_normalizado

SEMELHANTE, MARGEM = 0.8, 0.05
SEM_PUBLICACAO = "A fonte não traz o texto do decreto, só a ementa e a nota de que ele não foi publicado no Diário Oficial."
# "Rio do Janeiro", "Rio de Janceiro" e "Palacio do Governo Provisorio da Republica dos Estados Unidos do Brazil, 17 de janeiro de 1891"
FECHO = re.compile(r"^(?:RIO [A-Z]{0,2}\.? ?JAN?[A-Z]{3,6}|BRASILIA|CAPITAL FEDERAL|PETROPOLIS|PALACIO|SALA DAS SESSOES)\b[^\n]{0,90}?"
                   r"(?:\b(\d{1,2})\b|\bDE [A-Z]{4,9} DE [12]\d{3})")
# no Império o fecho vem no fim do parágrafo: "assim o tenha entendido e faça executar. Palacio do Rio de Janeiro em 16 de Março de 1889"
FECHO_IMPERIAL = re.compile(r"\bPALACIO DO RIO D[EO] JANEIRO,? (?:EM|AOS?) (\d{1,2})\b")
# quem assina o decreto; sem a linha do fecho, é a assinatura que mostra que o texto chegou ao fim
CHEFE_DE_ESTADO = re.compile(r"^(?:MANOEL DEODORO|FLORIANO PEIXOTO|PRUDENTE J|MANOEL VICTORINO|M\. FERRAZ|FRANCISCO DE (?:ASSIS ROSA|PAULA RODRIGUES)|AFF?ONSO AUGUSTO MOREIRA|"
                             r"NILO PECANHA|HERMES R|WENCESLAU B|DELFIM MOREIRA|EPITACIO|ARTH?UR (?:DA SILVA )?BERNARDES|WASHINGTON LUI|GETULIO VARGAS|JOSE LINHARES|"
                             r"EURICO G|JOAO CAFE|CARLOS (?:COIMBRA DA )?LUZ|NEREU RAMOS|JUSCELINO|JANIO QUADROS|RANIERI MAZZILLI|JOAO GOULART|H\. CASTELLO|A\. COSTA E SILVA|"
                             r"EMILIO G|ERNESTO GEISEL|JOAO FIGUEIREDO|AURELIANO CHAVES|JOSE SARNEY|FERNANDO COLLOR|ITAMAR FRANCO)")
NAO_PUBLICADO = re.compile(r"\bNAO FOI PUBLICAD[OA]\b")
PREAMBULO = re.compile(r"^(?:[OA] (?:VICE-?\s?)?PRESIDENTE|[OA] CHEFE DO GOVERNO|[OA] GOVERNO PROVISORIO|[OA] JUNTA|[OA] CONSELHO DE MINISTROS|USANDO D|ATTENDENDO|"
                       r"ATENDENDO|TENDO |HEI POR|EM NOME|A PRINCEZA|A PRINCESA|[OA] MINISTRO|DECRETA|ART(?:IGO)?\b|FACO SABER)")
# "EDECRETO nº 26 430", "DECRETO. N. 7.560", "DECRETO N. DE 7.373", "Copia – Decreto n. 1.348", "N. 1 – DE 1 DE JANEIRO", "Nº 41.352 “A”"
EPIGRAFE = re.compile(r"^(?=.*\bDE?\b)\W*(?:COPIA\W*)?(?:[A-Z]?\s?D\s?E\s?C[A-Z0 ]{2,6}[.\s]*)?(?:DE\s+)?N?[UMERO.º°\s\uf0b0]*?(?:DE\s+)?(\d{1,3}(?:[.,\s]\s?\d{3})+|\d+)"
                      r"(?:\s*[-–\s\"“”']*([A-NP-Z])[\"“”']?(?=[\s,–-]))?")
# grafia anterior a 1943 na transcrição, e a atual no índice
GRAFIA = [(r"PH", "F"), (r"TH", "T"), (r"RH", "R"), (r"Y", "I"), (r"([BCDFGLMNPT])\1", r"\1"), (r"CT", "T"), (r"PT", "T"), (r"MN", "N"), (r"GN", "N"),
          (r"K", "C"), (r"Z", "S"), (r"SC", "C"), (r"\bH", ""), (r"(?<=[AEIOU])H(?=[AEIOU])", ""), (r"W", "V")]


def simples(texto):
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    texto = "".join(c for c in unicodedata.normalize("NFD", texto.upper()) if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[*_`\\#>|~]", " ", texto)).strip()


def comparavel(texto):
    texto = re.sub(r"[^A-Z0-9 ]", " ", re.sub(r"(?<=\d)[.,\s](?=\d{3})", "", simples(texto)))
    for a, b in GRAFIA:
        texto = re.sub(a, b, texto)
    return re.sub(r"\s+", " ", texto).strip()


def semelhanca(a, b):
    """De 0 a 1, quanto as duas ementas dizem a mesma coisa. O índice corta ementa longa e o texto às vezes traz um complemento, então a
    comparação é até o fim da mais curta."""
    a, b = comparavel(a), comparavel(b)
    if min(len(a), len(b)) < 12:
        return 0.0
    n = min(len(a), len(b)) + 12
    return difflib.SequenceMatcher(None, a[:n], b[:n], autojunk=False).ratio()


def valores(ementa):
    """Os números de três algarismos ou mais da ementa: o crédito aberto, o decreto alterado."""
    return set(re.findall(r"\d{3,}", comparavel(ementa)))


def ementa_do_texto(corpo):
    """O que está entre a epígrafe e o preâmbulo."""
    partes, depois = [], False
    for bloco in corpo.split("\n\n")[:12]:
        s = simples(bloco)
        if not s:
            continue
        if not depois:
            depois = bool(EPIGRAFE.match(s))
            continue
        if PREAMBULO.match(s):
            break
        partes.append(bloco)
        if len(partes) == 3:
            break
    return " ".join(partes)


def mesma_data(trecho, data):
    """Se `trecho` começa pela data. O dia e o ano têm de ser os mesmos; no mês e nos "de" passa um erro de digitação ("6 DE NOVEMDRO DE
    1957", "20 DE EZEMBRO DE 1955"), desde que o mês mais parecido seja o da data e só ele: "JUMHO" tanto pode ser junho quanto julho."""
    m = re.match(r"(\d{1,2})[º°O]?(\D{3,30}?)([12])[. ]?(\d{3})(?!\d)", trecho)
    ano, mes, dia = map(int, data.split("-"))
    if not m or (int(m[1]), int(m[3] + m[4])) != (dia, ano):
        return False
    letras = re.sub(r"[^A-Z]", "", m[2])
    notas = {n: max(difflib.SequenceMatcher(None, letras, a + nome + b, autojunk=False).ratio() for a, b in (("DE", "DE"), ("", ""), ("DE", "")))
             for nome, n in MESES.items()}
    return notas[mes] >= 0.8 and all(v < notas[mes] for n, v in notas.items() if n != mes)


def fecho(corpo, data):
    """(o fecho do decreto traz `data`; o texto vai até o fim: há fecho e assinatura). Só o primeiro fecho vale: os outros são de anexo
    ou de errata."""
    linhas = [l for l in (simples(x) for x in corpo.split("\n")) if l]
    for i, linha in enumerate(linhas):
        m = FECHO.match(linha) or FECHO_IMPERIAL.search(linha)
        if m:
            return bool(m[1]) and mesma_data(linha[m.start(1):], data), i + 1 < len(linhas)
        if CHEFE_DE_ESTADO.match(linha):
            return False, True
    return False, False


def epigrafe(corpo):
    """(número, texto da epígrafe em maiúsculas) do primeiro bloco com cara de epígrafe, mesmo com erro de digitação."""
    for bloco in corpo.split("\n\n")[:4]:
        s = simples(bloco)
        m = EPIGRAFE.match(s)
        if m:
            return numero_normalizado(m[1]).lstrip("0") + (f"-{m[2]}" if m[2] else ""), s
    return None, ""


def com_ponto(numero):
    """"25037-A" → "25.037-A"."""
    return re.sub(r"(?<=\d)(?=(?:\d{3})+(?!\d))", ".", numero)


def confirmar(corpo, numero, data, ementa, outras):
    """Como a identidade se confirma, ou None. `outras` são as ementas dos demais decretos do índice com a mesma data.

    Devolve {"sinais": [...], "observacao": texto para o cabeçalho ou None}."""
    numero = numero_normalizado(numero)
    do_texto = ementa_do_texto(corpo)
    nota = semelhanca(do_texto, ementa)
    if nota < SEMELHANTE or re.match(r"^\W*DECRETO[- ]LEI\b", simples(corpo)):
        return None
    lida = extrair_epigrafe_decreto(corpo)
    n_texto, cabeca = epigrafe(corpo)
    n_texto = lida["numero"].lstrip("0") if lida else n_texto
    data_certa = lida["data"] == data if lida else any(mesma_data(cabeca[m.start():], data) for m in re.finditer(r"\d{1,2}\b", cabeca))
    fecha, assinado = fecho(corpo, data)
    if n_texto == numero and data_certa and not assinado and len(corpo) < 1000 and NAO_PUBLICADO.search(simples(corpo)):
        return {"sinais": {"numero": True, "epigrafe": True, "fecho": False, "ementa": round(nota, 2)}, "observacao": SEM_PUBLICACAO}
    if not n_texto or not assinado:  # sem fecho nem assinatura não se sabe se o texto está inteiro
        return None
    sinais = {"numero": n_texto == numero, "epigrafe": data_certa, "fecho": fecha, "ementa": round(nota, 2)}
    if sinais["numero"]:
        ok = data_certa or fecha or bool(lida and lida["data"][:4] == data[:4])
    else:  # aqui a ementa responde sozinha pelo decreto: os mesmos valores, e longe da ementa de qualquer outro do mesmo dia
        ok = (data_certa and fecha and nota >= 0.9 and valores(do_texto) == valores(ementa)
              and all(semelhanca(do_texto, e) <= nota - MARGEM for e in outras))
    if not ok:
        return None
    observacao = None
    if not sinais["numero"]:
        observacao = f"A epígrafe da transcrição traz o nº {com_ponto(n_texto)}, mas a data e a ementa são as do nº {com_ponto(numero)} na base do Senado."
    elif lida and not data_certa:
        na_epigrafe, certa = ("/".join(reversed(x.split("-"))) for x in (lida["data"], data))
        observacao = (f"A epígrafe da transcrição traz a data de {na_epigrafe}; o fecho e a base do Senado trazem a de {certa}." if fecha else
                      f"A transcrição data o decreto de {na_epigrafe}; a base do Senado, de {certa}.")
    return {"sinais": sinais, "observacao": observacao}
