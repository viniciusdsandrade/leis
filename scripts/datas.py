"""Recupera a data de uma norma a partir da epígrafe do texto.

Algumas fontes não informam a data no índice (SC e PE nas emendas, PA nas leis antigas), mas o
texto abre com a epígrafe oficial — "EMENDA CONSTITUCIONAL Nº 38, DE 16 DE DEZEMBRO DE 2013".
A data é lida só dessa linha: solta, a busca casaria com a data de publicação no Diário Oficial
ou com a primeira lei citada no corpo.
"""
import datetime as dt
import re
from zoneinfo import ZoneInfo

MESES = {m: i + 1 for i, m in enumerate(
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split())}
MESES.update({"marco": 3, "setembro": 9, "agôsto": 8})

# os tipos infralegais entraram com o acervo do Diário Oficial: a epígrafe de uma resolução ou
# de uma portaria tem a mesma forma da de uma lei ("RESOLUÇÃO ANM Nº 249, DE 13 DE OUTUBRO DE 2026")
TIPO_EPIGRAFE = re.compile(
    r"\b(LEI|EMENDA|DECRETO|CONSTITUI[ÇC][ÃA]O|ATO|RESOLU[ÇC][ÃA]O|PORTARIA|INSTRU[ÇC][ÃA]O"
    r"|CIRCULAR|DELIBERA[ÇC][ÃA]O|PROVIMENTO|S[ÚU]MULA|PARECER|SOLU[ÇC][ÃA]O"
    r"|CONV[ÊE]NIO|PROTOCOLO|AJUSTE|RECOMENDA[ÇC][ÃA]O)\b", re.I)
# "Nº 38, DE 16 DE DEZEMBRO DE 2013" / "Nº 07, 29 de dezembro de 1993" / "Nº 1.033, DE 22 outubro DE 2026"
# (o DOU às vezes omite o "de" antes do mês; o nome do mês continua obrigatório e validado em MESES)
POR_EXTENSO = re.compile(
    r"(?:DE\s+)?(\d{1,2})[º°]?\s+(?:DE\s+)?([A-Za-zÀ-ÿ]+)\s+DE\s+(\d{4})", re.I)
# "Nº 18.204, DE 3 DE JULHO 2023" / "Nº 11.911 DE 22 DEDEZEMBRO DE 2000": sem o "de" do ano, ou com o "de" colado
EXTENSO_SOLTO = re.compile(r"(\d{1,2})[º°]?\s+((?:DE\s+)?[A-Za-zÀ-ÿ]+)(?:\s+D?E)?\s*(\d{4})\b", re.I)
NUMERICA = re.compile(r"\b(\d{1,2})[./](\d{1,2})[./](\d{4})\b")


def _a_uma_letra(a, b):
    """Se uma palavra vira a outra trocando, tirando ou pondo uma letra só."""
    if len(a) > len(b):
        a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]:
        i += 1
    return a[i + (len(a) == len(b)):] == b[i + 1:]


def mes_do_nome(nome, aproximado=False):
    """Número do mês, ou None. Aceita o "de" colado ("DEDEZEMBRO", "MAIODE"). Com `aproximado`, também o nome com uma
    letra errada ("SETEMRO"), se só um mês fica a uma letra dele ("JUHO" pode ser junho ou julho: None)."""
    nome = re.sub(r"^de\s+", "", nome.lower())
    sem_inicio = nome[2:] if nome.startswith("de") else nome
    for n in (nome, sem_inicio, nome[:-2] if nome.endswith("de") else nome, sem_inicio[:-2] if sem_inicio.endswith("de") else nome):
        if n in MESES:
            return MESES[n]
    perto = {n for m, n in MESES.items() if aproximado and len(nome) > 3 and _a_uma_letra(nome, m)}
    return perto.pop() if len(perto) == 1 else None


def numero_flexivel(numero):
    """Expressão que acha o número como a epígrafe o escreve: "07", "1.033", "57. 600", "11,220", "11 632", "5.534- A"."""
    digitos = len(re.match(r"\d*", str(numero))[0])
    partes = [r"\s?-\s?" if c == "-" else re.escape(c) for c in str(numero)]
    for i in range(1, digitos):  # entre os algarismos, um ponto; no milhar, também espaço ou vírgula
        partes[i] = (r"(?:\.\s?|,|\s)?" if (digitos - i) % 3 == 0 else r"\.?") + partes[i]
    return r"0*" + "".join(partes)


def _iso(dia, mes, ano):
    # a legislação federal começa em 1821; nada fora disso é data de norma
    if not 1800 <= ano <= dt.datetime.now(ZoneInfo("America/Recife")).year:
        return None
    try:
        return dt.date(ano, mes, dia).isoformat()
    except ValueError:
        return None


def data_do_texto(corpo, numero=None, linhas=6, mes_aproximado=False):
    """AAAA-MM-DD a partir da epígrafe, ou None.

    Só considera as primeiras `linhas` linhas úteis do corpo e, entre elas, as que parecem a
    epígrafe da norma (traz o tipo e, se `numero` for dado, o próprio número).
    """
    uteis = [ln.strip() for ln in corpo.split("\n") if ln.strip()]
    uteis = [ln for ln in uteis if not ln.startswith(("#", ">"))][:linhas]
    for ln in uteis:
        if not TIPO_EPIGRAFE.search(ln):
            continue
        if numero:
            if not re.search(r"N[º°o.\s]*" + numero_flexivel(numero) + r"\b", ln, re.I):
                continue
        for forma in (POR_EXTENSO, EXTENSO_SOLTO):
            m = forma.search(ln)
            mes = m and mes_do_nome(m.group(2), mes_aproximado)
            if mes:
                d = _iso(int(m.group(1)), mes, int(m.group(3)))
                if d:
                    return d
        m = NUMERICA.search(ln)
        if m:
            d = _iso(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            if d:
                return d
    return None
