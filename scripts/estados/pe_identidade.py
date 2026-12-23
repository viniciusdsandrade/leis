"""Identidade PE somente da epígrafe no campo normativo; sem ano de publicação."""
import datetime as dt
import re
from zoneinfo import ZoneInfo

from datas import data_do_texto, mes_do_nome, numero_flexivel

TIPOS_EPIGRAFE = {
    '13': r'EMENDA\s+CONSTITUCIONAL', '2': r'LEI\s+COMPLEMENTAR',
    '1': r'LEI(?!\s+COMPLEMENTAR)', '11': r'DECRETO\s*[-–]?\s*LEI',
    '6': r'DECRETO(?!\s+LEGISLATIVO)', '4': r'RESOLU[ÇC][ÃA]O',
    '5': r'DECRETO\s+LEGISLATIVO', '8': r'PORTARIA(?:\s+ADMINISTRATIVA)?',
}


# A epígrafe do texto traz o número errado, e a ficha, o certo: a data cai na sequência do número da ficha, a ementa é a
# mesma nos dois e o número da epígrafe é de outro decreto, com outra data.
NUMERO_ERRADO_NO_TEXTO = {'10977': '41580', '25652': '49500'}

# "DE14DEABRILDE 2020", "DE 5.DE OUTUBRODE 2017", "DE 1** º **DE JULHO": a data que vem logo depois do número, com o "de" colado,
# um ponto a mais ou a marca do negrito no meio.
DATA_COLADA = re.compile(r'[\s,.]*D?E?\s*(\d{1,2})\s*[º°.,]?\s*(?:DE\s*)?(JANEIRO|FEVEREIRO|MAR[ÇC]O|ABRIL|MAIO|JUNHO|JULHO|AGOSTO|SETEMBRO'
                         r'|OUTUBRO|NOVEMBRO|DEZEMBRO)\s*(?:DE)?\s*(\d{4})\b', re.I)


def data_colada(linha, epigrafe):
    linha = linha.replace('*', '')
    m = epigrafe.search(linha)
    m = m and DATA_COLADA.match(linha, m.end())
    try:
        return dt.date(int(m[3]), mes_do_nome(m[2]), int(m[1])).isoformat() if m else None
    except ValueError:
        return None


def numero_indice(item):
    m = re.search(r'n[°º]\s*([\d.]+(?:-[A-Za-z]+)?)\b', item['nome'], re.I)
    if not m:
        raise ValueError('número do índice não comprovado')
    return m[1].replace('.', '').upper()


def identidade_do_texto(item, corpo):
    numero = numero_indice(item)
    linhas = [re.sub(r'^#{1,6}\s+', '', ln.strip()) for ln in corpo.splitlines() if ln.strip()][:6]
    semzeros = NUMERO_ERRADO_NO_TEXTO.get(str(item.get('id'))) or numero.lstrip('0') or '0'
    ep = re.compile(r'^\s*\*{0,2}\s*' + TIPOS_EPIGRAFE[item['tipo']] + r'\s+N[º°o.\s]*' + numero_flexivel(semzeros) + r'\b', re.I)
    proprias = [ln for ln in linhas if ep.search(ln)]
    data = data_do_texto('\n'.join(proprias), numero=semzeros, mes_aproximado=True) or (proprias and data_colada(proprias[0], ep))
    if not data or dt.date.fromisoformat(data) > dt.datetime.now(ZoneInfo('America/Recife')).date():
        raise ValueError('tipo/número/data da epígrafe própria não comprovados')
    return numero, data, proprias[0]
