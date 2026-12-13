"""Hífen condicional (U+00AD) e caracteres de largura zero: o que a fonte mostra, e só isso.

O U+00AD é invisível no HTML, mas há PDF que usa o código dele para o traço comum: ali "Artigo 1º ¬ Fica" é "Artigo 1º - Fica". Nos
dois casos ele quebra a busca no meio da palavra. Sem o vocabulário do acervo, `limpar` só junta a palavra quando a fonte é HTML, e
só põe o traço onde ele é certo."""
import re

HIFEN = "­"
LARGURA_ZERO = "​‌‍⁠﻿‎‏‪‫‬‭‮"
OPCIONAL_DO_WORD = "\x02"  # o hífen opcional do Word, que alguns portais publicam cru no meio da palavra
_INVISIVEIS = re.compile(f"[{HIFEN}{LARGURA_ZERO}{OPCIONAL_DO_WORD}\u2028\u2029]")
_OUTRO_CONTROLE = re.compile(r"[\x01\x03-\x08\x0e-\x1f]")
_PALAVRA = r"[^\W\d_ºª¹²³]"
_EM_PALAVRA = re.compile(rf"{_PALAVRA}+(?:{HIFEN}{_PALAVRA}+)+")
_PARTIDA = re.compile(rf"({_PALAVRA}+){HIFEN} ({_PALAVRA}+)")
_SO_FIO = re.compile(rf"(?m)^([ \t]*)([-{HIFEN}]*{HIFEN}[-{HIFEN}]*)[ \t]*$")
_SERIE = re.compile(f"{HIFEN}{{2,}}")
_ENCLISE = {"se", "lhe", "lhes", "lo", "la", "los", "las", "me", "nos", "vos"}
_LIGACAO = {"a", "o", "e", "as", "os", "de", "da", "do", "das", "dos", "em", "na", "no", "nas", "nos", "que", "ou"}
_ROMANO = re.compile(r"[IVXLCDM]+\Z")
# composições correntes em ato normativo, para quando não há vocabulário
_COMPOSTO = re.compile(r"(?i)(?:decreto-lei|decretos-leis|vice-\w{5,}|ex-(?:prefeit|governador|servidor|combatent|alun|president|ofíci)\w*|"
                       r"pós-graduação|pré-escolar|(?:secretári[oa]|diretora?|procuradora?|delegad[oa]|corregedora?|inspetora?|comandante|"
                       r"contadora?|defensora?|auditora?|ouvidora?)-(?:geral|chefe|executiv[oa])|orçamento-programa|"
                       r"(?:segunda|terça|quarta|quinta|sexta)-feira|salário-(?:família|maternidade|educação|mínimo)|horas?-aula|cota-parte)\Z")


def _junta(a, b, vocabulario, compostos, traco_visivel):
    """Como escrever as duas metades: "" (uma palavra só), "-" (composta) ou None quando não dá para saber."""
    inteira, composta = (a + b).lower(), f"{a}-{b}".lower()
    n, c = vocabulario.get(inteira, 0), compostos.get(composta, 0)
    if _COMPOSTO.match(composta) or c >= 2 and c > n or a[-1].islower() and b[0].isupper() and not re.match("I[a-zà-ú]", b):
        return "-"
    if traco_visivel and c and c * 20 > n and vocabulario.get(b.lower(), 0) >= 200:
        return "-"
    if n >= 3:
        return ""
    if b.lower() in _ENCLISE and len(a) > 2 and (b.lower() in ("se", "lhe", "lhes", "me") or a[-1] in "áéíóúâêôÁÉÍÓÚÂÊÔ"):
        return "-"
    if min(len(a), len(b)) >= 5 and a.lower() != "trans" and min(vocabulario.get(x.lower(), 0) for x in (a, b)) >= 20:
        return "-"
    return None


def _junta_com_espaco(a, b, vocabulario, compostos):
    """O mesmo para "combina¬ do": só o que o vocabulário garante, porque "I¬ Conselho" e "Campinas¬ continuação" são duas coisas."""
    inteira, composta = (a + b).lower(), f"{a}-{b}".lower()
    if _ROMANO.match(a) or b.lower() in _LIGACAO and b != "do" and b != "dos":
        return None
    n, c = vocabulario.get(inteira, 0), compostos.get(composta, 0)
    if c >= 2 and c > n:
        return "-"
    return "" if n >= 3 and not (a[-1].islower() and b[0].isupper()) and not (a.isupper() and b.lower() in _LIGACAO) else None


def limpar(texto, traco_visivel=False, vocabulario=None, compostos=None):
    """O texto sem os invisíveis. `traco_visivel`: a fonte é um PDF em que o U+00AD aparece como traço."""
    if not _INVISIVEIS.search(texto):
        return texto
    vocabulario, compostos = vocabulario or {}, compostos or {}
    if not _OUTRO_CONTROLE.search(texto):  # com outros códigos por perto, é fonte sem mapa de caracteres, e não hífen
        texto = re.sub(f"(?<={_PALAVRA}){OPCIONAL_DO_WORD}(?={_PALAVRA})", HIFEN, texto)
        texto = re.sub(rf"(?<={_PALAVRA}{{2}}){OPCIONAL_DO_WORD}(?=\d)", "-", texto)  # "COVID-19", "CC-08"
    texto = re.sub(f"({_PALAVRA}*[a-zà-ú])[{LARGURA_ZERO}]+(?=[A-ZÀ-Ú])", r"\1 ", texto)
    texto = re.sub(f"[{LARGURA_ZERO}]+", "", texto)
    texto = re.sub("(?m)[ \t]*[  ]+[ \t]*$|^[ \t]*[  ]+[ \t]*", "", texto)
    texto = re.sub("[ \t]*[  ]+[ \t]*", " ", texto)
    if HIFEN not in texto:
        return texto

    def palavra(m):
        partes = m[0].split(HIFEN)
        s = partes[0]
        if len(partes) > 2 and vocabulario.get("".join(partes).lower(), 0) >= 3:
            return "".join(partes)
        for p in partes[1:]:
            j = _junta(s.split("-")[-1], p, vocabulario, compostos, traco_visivel)
            s += ("-" if j is None and traco_visivel else j or "") + p
        return s

    def partida(m):
        j = _junta_com_espaco(m[1], m[2], vocabulario, compostos)
        return m[0] if j is None else m[1] + j + m[2]

    if traco_visivel:  # linha só de traços é fio, não título nem separador do Markdown
        texto = _SO_FIO.sub(lambda m: m[1] + "\\" + m[2].replace(HIFEN, "-"), texto)
    texto = _SERIE.sub(lambda m: "-" * len(m[0]) if traco_visivel else "", texto)
    texto = re.sub(f"(?<=[-‑–—]){HIFEN}|{HIFEN}(?= ?[-‑–—])", "", texto)
    texto = _EM_PALAVRA.sub(palavra, texto)
    if vocabulario:
        texto = _PARTIDA.sub(partida, texto)
    if traco_visivel:
        return texto.replace(HIFEN, "-")
    # no HTML, o único que fica é o traço isolado entre dois termos da mesma linha: "Entidade ¬ SIGLA"
    texto = re.sub(rf"(?<=[^\s{HIFEN}] ){HIFEN}(?= [^\s{HIFEN}])", "-", texto)
    return texto.replace(HIFEN, "")


def do_pdf(texto):
    """O texto que o pdftotext dá, com o traço que a página mostra no lugar do U+00AD e sem os caracteres de largura zero."""
    return re.sub(f"[{LARGURA_ZERO}]", "", texto).replace(HIFEN, "-")
