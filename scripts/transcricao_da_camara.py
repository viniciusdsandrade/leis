"""Recorta, do PDF anexado no SAPL de Manaus, a transcrição do ato feita pela Câmara.

O PDF traz primeiro a transcrição digitada pela Diretoria Legislativa, com o cabeçalho da casa em cada página, e depois as
páginas do Diário Oficial, com os atos vizinhos nas colunas, ou a digitalização do original. Só a transcrição vira texto.
Ela acaba na nota "Este texto não substitui o publicado no DOM..." ou, nas leis antigas, no fecho com a data e nas
assinaturas; depois disso vêm só os anexos e as notas da Câmara sobre a situação da lei ("Revogada pela Lei n. 2.416...")."""
import os
import re
import subprocess
import tempfile
import typing
from pathlib import Path

_NOME = r"(?:câmara municipal de manaus|diretoria legislativa|poder leg\w+tivo)"
CABECALHO = re.compile(rf"(?i){_NOME}(?:\s+{_NOME})*")
CABECALHO_SEM_ESPACOS = "câmaramunicipaldemanausdiretorialegislativa"  # em versalete, o PDF parte as palavras ("C ÂMARA")
# "Ester texto não substitui..." aparece assim em decretos de 2026; em outras, o PDF perdeu a primeira letra ("ste texto")
NOTA_DE_FECHO = re.compile(r"(?i)\b(?:e?ster?|esse) texto não substitui o publicado\b")
# o resto da nota, quando ela quebra a linha: "N. 4.700, Ano XX.", "Ano XCIII.", "LXXI."
RESTO_DA_NOTA = re.compile(r"(?i)(?:de )?(?:[\d./]+)?\W*(?:edição\W*)?(?:n[.º°]*)?\s*[\d.]*\W*(?:ano\W*)?[ivxlc\d]*\W*")
MES = "(?:janeiro|fevereiro|mar[çc]o|mar|abril|maio|junho|julho|ag[oô]sto|setembro|outubro|novembro|dezembro)"
# o lugar e a data que fecham o ato: "Paço da Liberdade, Manaus, 15 de junho de 1971.", "Manaus, 22 setembro de 2009"
LUGAR_E_DATA = re.compile(r"(?i)\W*.{0,120}?\b(?:manaus|pa[çc]o|pal[áa]cio|prefeitura|gabinete|plen[áa]rio|sala|c[âa]mara)\b.{0,90}?"
                          r"\b(?:\d{1,3}[.º°ª]*\s*)?(?:de\s*)?" + MES + r"\s*(?:de\s*)?\d[\d.]{3,4}\W*")
# o anexo transcrito depois do fecho: "ANEXO ÚNICO", "Anexo I", "TABELA EXPLICATIVA", "LISTA DE SERVIÇOS:"; na Lei
# 3.665/2026, o "GRUPO I" e o título da tabela vêm antes do "ANEXO II"
TITULO_DE_ANEXO = re.compile(r"\W*(?:(?:ANEXOS?|TABELAS?|QUADROS?|LISTA|RELAÇÃO|DEMONSTRATIVO|ORÇAMENTO|BALANCETE)\b(?!\s+[a-zà-ÿ])|Anexo\b(?! (?:à|a|ao|da|do)\b))")
SITUACAO = re.compile(r"(?i)\W*(?:.{0,70}?\b)?(?:revog|alte(?:ra|a)d|altera\b|acrescid|regulament|republica|publicad|declarad|consolidad|"
                      r"repristinad|prorrogad|promulgad|suspens|cancelad|inconstitucional|numeração|trata do|não consta|substitu[ií]d|ver\b|vide\b)")
DISPOSITIVO = re.compile(r"[\W_]*(?:Art\.?\s*\d|ART\.?\s*\d|§\s*\d|Par[áa]grafo [úu]nico|FAÇO SABER|Faço saber|FAÇO saber)")
PREFEITO = re.compile(r"(?i)(?:vice-)?(?:prefeit[oa]|interventor)(?: municipal| do munic[íi]pio)?(?: de manaus)?(?:,? em exerc[íi]cio| interin[oa])?\W*")
EPIGRAFE = re.compile(r"\W*(?:LEI|DECRETO|RESOLUÇÃO|EMENDA|PORTARIA)\b.{0,40}\bN.{0,60}\bDE \d{4}\W*")
# o que a Câmara transcreve inteiro depois do fecho: a errata e a promulgação da parte vetada, quando o veto foi rejeitado
COMPLEMENTO = re.compile(r"(?i)\W*(?:errata|publicação da rejeição do veto)\W*")
# a mensagem com que o Prefeito justifica o veto parcial, transcrita depois da lei, é outro documento
MENSAGEM_DE_VETO = re.compile(r"(?:MENSAGEM|OFÍCIO)\b.{0,20}(?:\bN|DE VETO)|(?i:senhor(?:a)? presidente\W*$)")
# a primeira linha da página do Diário Oficial depois da transcrição: a data da edição do DOM ("Manaus, segunda-feira, 19 de
# outubro de 2026. Ano XXVII, Edição 6419 - R$ 1,00", às vezes sem a edição), o título ou o carimbo do D.O.E. digitalizado
# (o dos anos 1970 e 1980 vem com a camada de texto de um OCR ruim: "Diario 40VERNO HENOCH DA SILVA REIS")
ABERTURA_DO_DIARIO = re.compile(r"(?i)(?:\bd ?i ?[áa] ?r ?i ?o\s+o ?f ?i ?c ?i ?a ?l\b|órgão oficial do município|válido somente com autenticação|"
                                r"manaus, ?'?[^\W\d]{4,}\W{0,3}(?:feira)? ?,? ?\d{1,2}[º°.]? (?:de )?\w+ (?:de )?\d{4}\b|"
                                r"\w+\s*-\s*feira, \d{1,2}[º°.]? de \w+|\b.?overno (?:amazonino|henoch|f\w+och|gilberto|danilo|jos[ée] lindoso|eduardo)|"
                                r"^\W*atos do poder|^\W*d(?:iario|iário)\b|rep[úu]blica federativa do|^projeto de lei n)")
# a lei tem anexo seu: "Anexo I", "anexo desta Lei", "anexos integrantes desta Lei", "tabelas anexas", "conforme anexo"; não
# "taxas anexas", "anexo ao processo", "demonstrativos e anexos", nem o "anexo 12" do balanço (Lei 4.320/1964)
_DESTA = r"(?:d?est[ea]|(?:d?[ao] )?presente) (?:lei|decreto|código|resolução|ato)\b"
CITA_ANEXO = re.compile(r"(?i)\banexos? (?:[IVXLC]+\b|únicos?\b|n[.º°] ?|(?:\d{1,2} |integrantes? )?" + _DESTA + r"|que (?:d|f|é|são|acompanha))|"
                        r"\b(?:tabela|lista|quadro|planta|rela[çc][ãa]o|minuta|mapa|demonstrativo|discrimina[çc][ãa]o|memorial|regulamento|or[çc]amento)s?\b"
                        r"(?:(?!\btaxas?\b|\be anexos?\b|\ba ela )[^.;]){0,40}\b(?:em )?anex[oa]s?\b(?! (?:às?|aos?|a) (?!est[ea]|presente|lei)| obrigatório| próprio)|"
                        r"\b(?:conforme|consta(?:nte)? do|na forma do|no|do) anexo\b(?! (?:às?|aos?|a|da|do|próprio)\b)")
DESTA = re.compile(r"(?i).{0,40}?\banex[oa]s?\b.{0,40}?\b" + _DESTA)
# o anexo de outra norma ("o Anexo Único da Lei n. 1.296, de 02 de dezembro"): a lei que o altera não tem anexo por isso
ANEXO_DE_OUTRA = re.compile(r"(?i)[^;]{0,60}?\banex[oa]s?\b(?:(?!\bdest[ea]\b)[^;]){0,60}?\b(?:d[ao]s?|à|a|ao|integrantes? d[ao]|parte d[ao])\s+"
                            r"(?:mesm[ao] |referid[ao] |citad[ao] )?(?:lei|decreto|resolução|loman|edital|constituição|portaria)\b(?! complementar (?:art|§))")
ALTERA_OUTRA = re.compile(r"(?i)\b(?:alter|modific|acresc|inclu[ií]|revog|nova redação|retific|ratific|prorrog)\w*\b.{0,160}?\b(?:lei|decreto)\b")
# as notas da Câmara saem num parágrafo só, depois do fecho: "Este texto não substitui o publicado no DOM de 30.04.2008 – Edição
# n. 1951, Ano IX. Revogada pela Lei n. 2.313 de 03.05.2018. Publicada no DOM de 03.05.2018."
REVOGADA = re.compile(r"(?im)(?:^\W*|[.;:)]\s+|(?<=[\w,])\s(?=(?-i:Revogada)))(?:a partir de [\d./º]+,? (?:fica )?|(?:esta )?lei (?:foi )?)?(revogada (?:integralmente |totalmente )?"
                      r"pel[ao]s? (?:lei|decreto|emenda|loman)[^\n]*?)(?=\W*\bpublicad[ao]\b|\.\s+[A-ZÀ-Ü]|\.?\W*$)")


def _limpas(texto):
    return [" ".join(linha.split()) for linha in texto.splitlines() if linha.strip()]


def _so_numero(linha):
    return not re.sub(r"[\s\d]", "", linha)


def _ilegivel(linhas):
    """A página em que o PDF não diz que letra é cada desenho sai em sinais: '!"#$ %& (' (Diário Oficial de 2000 a 2009)."""
    palavras = [p for p in re.findall(r"[^\W\d_]{3,}", " ".join(linhas)) if re.search(r"(?i)[aeiouáéíóúâêôãõ]", p)]
    return sum(map(len, palavras)) < 0.4 * len(re.sub(r"[\s\d_.]", "", "".join(linhas))) or not linhas


def _do_diario(linhas):
    return any(map(ABERTURA_DO_DIARIO.search, linhas[:9]))


def anexo_citado_sem_transcricao(linhas):
    """O trecho em que a lei manda ver um anexo dela, quando a transcrição não o traz, ou None. O que ela cita entre aspas é da
    lei que ela altera; fora das aspas, na lei que altera outra só conta o "anexo desta Lei"."""
    if any(TITULO_DE_ANEXO.match(linha) for linha in linhas):
        return None  # vem no próprio artigo: "passando a vigorar da seguinte forma: "ANEXO I CARGOS..."
    texto = re.sub(r"[“\"][^“”\"]{40,}[”\"]", "“…”", " ".join(linhas))
    altera = ALTERA_OUTRA.search(texto[:700])
    for m in CITA_ANEXO.finditer(texto):
        if altera and not DESTA.match(texto, m.start()):
            continue
        if not ANEXO_DE_OUTRA.match(texto, m.start()) and not re.search(r"(?i)\b(?:edital|processo)\b[^.;]{0,40}$", texto[:m.start()]):
            return texto[max(0, m.start() - 60):m.end() + 40].strip()
    return None


class Recorte(typing.NamedTuple):
    paginas: int  # quantas, a partir da primeira, são a transcrição
    ate: str = ""  # a linha em que começa, na última delas, a mensagem de veto, que não é da lei
    falta: tuple = ()  # (estado, motivo) do que a lei tem e a transcrição não traz
    imagens: tuple = ()  # as páginas dela que são só imagem


def _da_casa(linhas):
    """As linhas da página sem o cabeçalho da Câmara, ou None quando a página não abre com ele. O número da página pode vir
    antes; "ESTADO DO AMAZONAS", só com o nome do Poder ou da Diretoria abaixo (a capa do processo digitalizado não tem)."""
    i = 0
    while i < len(linhas) and _so_numero(linhas[i]):
        i += 1
    if linhas[i:i + 1] == ["ESTADO DO AMAZONAS"] and any(re.search(r"(?i)poder leg|diretoria leg", linha) for linha in linhas[i + 1:i + 4]):
        i += 1
    if i == len(linhas) or not CABECALHO.fullmatch(linhas[i]) or re.match("(?i)poder", linhas[i]):
        return None  # "PODER LEGISLATIVO" sozinho abre a página do Diário Oficial
    while i < len(linhas) and CABECALHO.fullmatch(linhas[i]):
        i += 1
    return [linha for linha in linhas[i:] if re.search(r"[^\W_]", linha) and not _so_numero(linha) and not CABECALHO.fullmatch(linha)]


def _abre_ato(linhas):
    return any(EPIGRAFE.fullmatch(linha) or re.match(r"(?i)fa[çc]o saber", linha) for linha in linhas[:1])


def _paginas_proprias(linhas):
    """As linhas das páginas da transcrição, que são as primeiras do PDF. Abrem com o cabeçalho da Câmara; sem ele, valem:
    a primeira página, quando abre com a epígrafe ou com o "FAÇO SABER" e a nota de fecho aparece; a que continua a numeração
    do pé; e as que ficam antes de outra com o cabeçalho ou com a nota de fecho, no mesmo ato: as assinaturas da Mesa, nas
    leis promulgadas de 2009 e 2010, e a que é só imagem no meio da transcrição (o organograma da Lei 772/2004), que sai vazia."""
    com_nota = [any(map(NOTA_DE_FECHO.search, pagina)) for pagina in linhas]
    proprias, fechada, i = [], False, 0
    while i < len(linhas):
        fim = i + 1  # as páginas de i até fim entram
        if _da_casa(linhas[i]) is None:
            sem_numero = [linha for linha in linhas[i] if not _so_numero(linha)]
            segue = (i and linhas[i] and linhas[i][-1] == str(i + 1) and linhas[i - 1][-1:] == [str(i)] and not _do_diario(linhas[i])
                     and (not any(com_nota[:i]) or any(TITULO_DE_ANEXO.match(linha) for pagina in proprias[-1:] + [linhas[i]] for linha in pagina)))
            if not segue and (i or not _abre_ato(sem_numero) or not any(com_nota)):
                seguinte = next((j for j in range(i, len(linhas)) if com_nota[j] or _da_casa(linhas[j]) is not None), None)
                if not i or seguinte is None or any(com_nota[:i]) and com_nota[seguinte]:
                    break
                if fechada and (_da_casa(linhas[seguinte]) is None or _abre_ato(_da_casa(linhas[seguinte]))):
                    break
                if any(pagina and (_ilegivel(pagina) or _do_diario(pagina)) for pagina in linhas[i:seguinte + 1] if _da_casa(pagina) is None):
                    break
                fim = seguinte + 1
        for pagina in linhas[i:fim]:
            propria = _da_casa(pagina)
            if propria is None:
                propria = [linha for linha in pagina if re.search(r"[^\W_]", linha) and not _so_numero(linha)]
            proprias.append(propria)
            fechada = fechada or any(LUGAR_E_DATA.fullmatch(linha) or NOTA_DE_FECHO.search(linha) for linha in propria)
        i = fim
    return proprias


def _numero_e_ano(epigrafe):
    m = re.search(r"\bN\S*\s*([\d.]+)", epigrafe)
    return m and (m.group(1).replace(".", ""), re.sub(r"\D+$", "", epigrafe)[-4:])


def _fecho(corpo):
    """(índice da linha que fecha o ato, se é a nota da Câmara). Sem a nota, é a do lugar e da data, que pode quebrar no ano;
    sem as duas, a do cargo de quem assinou ou a primeira nota da Câmara sobre a lei, depois do último artigo."""
    nota = next((j for j, (_, linha) in enumerate(corpo) if NOTA_DE_FECHO.search(linha)), None)
    if nota is not None:
        return nota, True
    fechos = [j for j, (_, linha) in enumerate(corpo) if j > 3 and (
        LUGAR_E_DATA.fullmatch(linha) or re.fullmatch(r"\d[\d.]{3,4}\W*", linha) and LUGAR_E_DATA.fullmatch(corpo[j - 1][1] + " " + linha))]
    if not fechos:
        artigo = max((j for j, (_, linha) in enumerate(corpo) if DISPOSITIVO.match(linha)), default=len(corpo))
        return next((j for j in range(artigo, len(corpo)) if PREFEITO.fullmatch(corpo[j][1]) or re.match(r"(?:Revogad|Alterad)a pela ", corpo[j][1])), None), False
    com_anexo = any(TITULO_DE_ANEXO.match(linha) for _, linha in corpo[fechos[0]:])  # o anexo pode ter o seu próprio fecho
    return (fechos[0] if com_anexo else fechos[-1]), False


def recorte_da_transcricao(paginas):
    """Recorte com as páginas da transcrição do ato.

    `paginas`: o texto de cada página (pdftotext -layout). A mensagem de veto transcrita depois da lei fica de fora. Sem a
    nota de fecho nem data, o PDF inteiro é a transcrição se todas as páginas forem dela. Em dúvida, RuntimeError: a página
    seguinte que não é do Diário Oficial nem digitalizada, quando falta a nota, e o texto solto depois do fecho. O anexo que a
    lei cita e a transcrição não traz, e a página que só tem o cabeçalho e o número, cujo resto é imagem (os anexos da LDO de
    2027), saem em `falta`."""
    linhas = [_limpas(texto) for texto in paginas]
    proprias = _paginas_proprias(linhas)
    k = len(proprias)
    if not k:
        raise RuntimeError("página 1 do PDF não abre com o cabeçalho da transcrição da Câmara; conferir onde está o ato")
    copia = next((i for i in range(1, k) if len(proprias[i]) > 5 and proprias[i][:6] == proprias[0][:6]), None)
    if copia:  # a mesma transcrição, repetida
        k, proprias = copia, proprias[:copia]
    corpo = [(i, linha) for i in range(k) for linha in proprias[i]]
    fim, nota = _fecho(corpo)
    if fim is None and k < len(paginas):
        raise RuntimeError(f"a transcrição não tem a nota nem a data que a fecham, e a página {k + 1} do PDF não abre com o "
                           "cabeçalho; conferir onde termina o ato")
    ate, corte = "", copia
    if fim is not None:
        depois = corpo[fim + 1:]
        veto = next((j for j, (_, linha) in enumerate(depois) if MENSAGEM_DE_VETO.match(linha)), None)
        if veto is not None:
            corte, (pagina, linha) = True, depois[veto]
            depois = depois[:veto]
            if any(p == pagina for p, _ in corpo[:fim + 1] + depois):
                k, ate = pagina + 1, linha
            else:
                k = pagina
        while depois and (nota and RESTO_DA_NOTA.fullmatch(depois[0][1]) or re.fullmatch("PREFEITURA (?:MUNICIPAL )?DE MANAUS", depois[0][1])):
            depois = depois[1:]
        if not any(TITULO_DE_ANEXO.match(linha) or COMPLEMENTO.fullmatch(linha) for _, linha in depois):
            estranha = next((linha for _, linha in depois if DISPOSITIVO.match(linha) or EPIGRAFE.fullmatch(linha)
                             and _numero_e_ano(linha) != _numero_e_ano(corpo[0][1])), None)
            if (nota and depois and not SITUACAO.match(depois[0][1])
                    and not (depois[0][0] > corpo[fim][0] and any(re.search(r"(?i)\banex", linha) for _, linha in corpo[:fim]))):
                estranha = depois[0][1]  # solta; em página própria, é o anexo citado, sem o título
            if estranha:
                raise RuntimeError(f"texto depois do fecho da transcrição, na página {corpo[fim][0] + 1}, sem título de anexo "
                                   f"(\"{estranha[:60]}\"); conferir o recorte")
    # o anexo pode vir sem título, em página própria depois do fecho (as fichas dos cargos da Lei 1.137/1972)
    com_anexo = fim is not None and any(TITULO_DE_ANEXO.match(linha) or nota and pagina > corpo[fim][0] and not SITUACAO.match(linha)
                                        for pagina, linha in corpo[fim + 1:])
    if (k < len(paginas) and not corte and (not nota or com_anexo)
            and not any(_ilegivel(pagina) or _do_diario(pagina) for pagina in linhas[k:k + 2])):
        raise RuntimeError(f"página {k + 1} do PDF, depois da transcrição, não abre com o cabeçalho da Câmara nem com "
                           "a data do Diário Oficial; conferir onde termina o ato")
    so_imagem = [i + 1 for i in range(k) if not proprias[i]]
    if so_imagem:
        return Recorte(k, ate, ("conteudo_visual_sem_transcricao", "A transcrição da Câmara traz como imagem "
                                + (f"a página {so_imagem[0]}" if len(so_imagem) == 1 else f"as páginas {', '.join(map(str, so_imagem))}")
                                + ": o arquivo traz só o texto das outras."), tuple(so_imagem))
    if fim is not None and not com_anexo:
        citado = anexo_citado_sem_transcricao([linha for _, linha in corpo[:fim]])
        if citado:
            return Recorte(k, ate, ("suplemento_ausente_na_transcricao", f"O ato cita um anexo que a transcrição da Câmara não traz (\"{citado}\")"
                                    + ("; pode estar nas páginas seguintes do PDF, digitalizadas ou do Diário Oficial." if k < len(paginas) else ".")))
    return Recorte(k, ate)


def textos_das_paginas(bruto):
    """Texto de cada página do PDF, pelo pdftotext -layout, o mesmo modo do conversor do acervo."""
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        Path(pdf).write_bytes(bruto)
        r = subprocess.run(["pdftotext", "-q", "-layout", "-enc", "UTF-8", pdf, "-"], capture_output=True, timeout=300)
    if r.returncode:
        raise RuntimeError("o pdftotext não leu o PDF página a página")
    return r.stdout.decode("utf-8", "replace").split("\f")[:-1]


def primeiras_paginas_do_pdf(bruto, n, fora=()):
    """O PDF só com as n primeiras páginas, sem as de número em `fora`, pelo pdfseparate e pelo pdfunite do poppler."""
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "a.pdf")
        Path(pdf).write_bytes(bruto)
        subprocess.run(["pdfseparate", "-f", "1", "-l", str(n), pdf, os.path.join(tmp, "p%d.pdf")],
                       check=True, capture_output=True, timeout=300)
        partes = [os.path.join(tmp, f"p{i}.pdf") for i in range(1, n + 1) if i not in fora]
        if len(partes) == 1:
            return Path(partes[0]).read_bytes()
        saida = os.path.join(tmp, "recorte.pdf")
        subprocess.run(["pdfunite", *partes, saida], check=True, capture_output=True, timeout=300)
        return Path(saida).read_bytes()


def recortar(bruto):
    """(PDF, nota, Recorte): o PDF reduzido às páginas da transcrição e a nota para o versao_texto, None sem recorte.

    As páginas que são só imagem também saem do PDF: são mapas e tabelas, que o OCR embaralha, e com elas o conversor tomaria o
    PDF por digitalizado e leria por OCR até as que têm texto."""
    paginas = textos_das_paginas(bruto)
    recorte = recorte_da_transcricao(paginas)
    k = recorte.paginas
    resto = len(paginas) - k
    if resto <= 0:
        return primeiras_paginas_do_pdf(bruto, k, recorte.imagens) if recorte.imagens else bruto, None, recorte
    seguinte = _limpas(paginas[k])
    if recorte.ate or _da_casa(seguinte) is not None:
        copia = not recorte.ate and _abre_ato(_da_casa(seguinte))
        oque = "com outra cópia da transcrição" if copia else "com a mensagem de veto e o Diário Oficial"
    elif _ilegivel(seguinte):
        oque = "digitalização do original ou do Diário Oficial"
    else:
        oque = "do Diário Oficial em que o ato saiu"
    nota = ("transcrição da Câmara " + ("na primeira página" if k == 1 else f"nas {k} primeiras páginas")
            + " do PDF anexado no SAPL; " + ("a página seguinte" if resto == 1 else f"as {resto} páginas seguintes")
            + f", {oque}, " + ("ficou" if resto == 1 else "ficaram") + " fora do texto; o PDF inteiro está em fonte_texto")
    return primeiras_paginas_do_pdf(bruto, k, recorte.imagens), nota, recorte


def so_a_lei(corpo, ate=""):
    """O corpo em Markdown sem o cabeçalho da casa, que o conversor deixa quando a transcrição tem uma página só, e sem a
    mensagem de veto, que começa na linha `ate`."""
    paragrafos = [p for p in corpo.split("\n\n") if not CABECALHO.fullmatch(" ".join(p.strip("#* \n").split()))]
    if paragrafos:
        paragrafos[0] = re.sub(rf"(?i)^(?:estado do amazonas\s+)?(?:{_NOME}\s+)+(?=\S)", "", paragrafos[0])
    if ate:
        inicio = next((i for i, p in enumerate(paragrafos) if " ".join(p.replace("\\", "").strip("#* \n").split()).startswith(ate)), None)
        if inicio is None:
            raise RuntimeError(f"a mensagem de veto (\"{ate}\") não abre parágrafo no texto convertido; conferir o recorte")
        paragrafos = paragrafos[:inicio]
    return "\n\n".join(paragrafos).rstrip("\n") + "\n"


def situacao(corpo):
    """A frase com que a Câmara anota, depois do fecho, que a lei foi revogada inteira ("Revogada pela Lei n. 2416, de
    29.01.2019"), ou "". A lei repristinada não está revogada."""
    fim = max((m.start() for m in NOTA_DE_FECHO.finditer(corpo)), default=None)
    if fim is None:
        fim = len(corpo) * 2 // 3
    notas = corpo[fim:]
    m = REVOGADA.search(notas)
    if not m or re.search(r"(?i)repristinad", notas[m.end():]):
        return ""
    frase = m.group(1).strip(" .,:")
    if frase.lower().endswith("pelas leis"):  # "Revogada pelas Leis:", com uma lei por linha
        leis = re.findall(r"(?i)\blei (n[.º°]*\s*[\d.]+\d,? de [\d.]*\d(?: de \w+ de \d{4})?)", notas[m.end():])
        frase += " " + " e ".join(filter(None, [", ".join(leis[:-1]), *leis[-1:]])) if leis else ""
    return frase[0].upper() + frase[1:]


PROMULGACAO = re.compile(r"(?i)\bfa[çc]o saber\b|\bpromulg[ao]\b.{0,40}\blei\b|\(\s*D\.?O\.?M\.?\s*\d")


def de_outro_ato(corpo, alertas):
    """Dos `alertas` de granularidade_sapl.alertas_multiplos_atos, os que apontam outro ato dentro do texto. A transcrição abre com
    a epígrafe da norma e já veio cortada no fecho; a de outra norma no meio dela é a nota de alteração que quebrou a linha
    ("(Redação dada pela / Lei n. 2.404, de 16 de janeiro de 2019. Publicada no DOM…"), a lista "Alterada pelas Leis:" ou o título
    de um quadro ("SUBSÍDIOS… REFERENTE À / LEI N. 1.223"). Outro ato abre o texto ou traz, depois da fórmula de promulgação da norma, a
    sua."""
    propria = PROMULGACAO.search(corpo)
    return [a for a in alertas if a["posicao_no_corpo"] < 60 or propria and propria.start() < a["posicao_no_corpo"]
            and PROMULGACAO.search(corpo, a["posicao_no_corpo"], a["posicao_no_corpo"] + 1500)]
