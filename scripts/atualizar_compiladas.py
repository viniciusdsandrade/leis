#!/usr/bin/env python3
"""Põe no acervo o texto compilado das normas federais que mudaram depois do texto que ele tem.

federal/_relacoes (relacoes_federais.py) diz quem mudou cada norma e quando. Entra na lista a norma em vigor cujo texto é o da publicação,
ou foi copiado da fonte antes da última mudança. O texto da página do Portal da Legislação toma o lugar do atual se:

  - a epígrafe tem o número da norma, e o texto atual está inteiro na página, vigente ou riscado: a redação antiga vem riscada, e no arquivo
    fica entre "~~" (se o arquivo só tem uma errata, não há o que comparar, e a data da epígrafe também tem de ser a mesma);
  - a página cita cada lei ou decreto que, segundo a base do Senado, mudou dispositivos dela depois do texto atual.

Às vezes a base só diz que uma lei mudou a norma, sem o dispositivo, e a página não mostra mudança nenhuma: o arquivo fica com o texto original e
ganha `texto_conferido_em`, o dia da conferência. O que não passa também fica como está, com o motivo em federal/_compiladas_pendentes.jsonl.
As páginas ficam em federal/_fonte/planalto-compiladas/, fora do git: rodar de novo não as pede outra vez.

    python3 -I scripts/atualizar_compiladas.py --ver     # as normas, sem baixar nada
    python3 -I scripts/atualizar_compiladas.py           # um pedido por segundo
"""
import argparse
import collections
import datetime as dt
import difflib
import glob
import gzip
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar_decretos_planalto import ALTERACAO, BASE, corpo_da_pagina, em_markdown, endereco, preparar  # noqa: E402
from comum import decodificar, yaml_str  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "federal"))
ESPECIES = {"leis-ordinarias": "LEI", "leis-complementares": "LEI COMPLEMENTAR", "decretos-lei": "DECRETO-LEI", "decretos": "DECRETO",
            "leis-delegadas": "LEI DELEGADA"}
DO_TEXTO_ANTERIOR = ("texto_conferido_em", "imagens_nao_transcritas", "recuperacao_integralidade", "sha256_md_historico")  # campos que saem com ele
ORIGINAL = re.compile(r"original|publica|republica", re.I)
PARTE_DA_NORMA = re.compile(r"(?i)\b(?:art(?:s|igos?)?\b|incisos?|al[íi]neas?|par[áa]grafos?|anexos?|item|itens)|§")
# o parágrafo que só avisa onde saíram os anexos ou por que o texto foi republicado, e o dispositivo que só tem uma nota: "Art. 19-X (Vide Lei nº 15.390)"
ACESSORIO = re.compile(r"(?im)^.*\b(?:publicad[oa]s?|republica-se|republicad[oa]|republica[çc][ãa]o)\b.*\b(?:suplement|incorre[çc])\S*.*$|^\W*Art\.?\s*[\d.]+[ºo°]?(?:-[A-Z]{1,2})?\W*\([^()]*\)\W*$")
MESES = ("janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")
SECAO_POSTERIOR = re.compile(r"\n## ")
RISCADO = re.compile(r"~~.*?~~", re.S)
ARTIGO = re.compile(r"(?m)^[*“‘'\"_ ~|]*Art\.?\s*(\d[\d.]*)(?:\s*[ºo°])?(?:(?:-\s?|\s-|(?<=[\dº]))([A-Z]{1,2})\b)?(.*)")
SEM_EFEITO = re.compile(r"vetado|revogam-se as disposi[çc][õo]es em contr[áa]rio|^\W*\([^()]*\)\W*$", re.I)  # o Planalto deixa fora alguns destes
MINIMO_DO_TEXTO = 0.95     # parte do texto atual que a página tem de trazer, em sequências de cinco palavras
MINIMO_DE_PALAVRAS = 0.85  # ou em palavras na mesma ordem: a grafia atualizada e os erros de digitação partem as sequências
MAIOR_FALTA = 25           # palavras seguidas do texto atual que podem não estar na página


def campo(cabecalho, nome):
    m = re.search(rf'(?m)^{nome}: *"?([^"\n]*)', cabecalho)
    return m[1].strip() if m else ""


def em_vigor(cabecalho):
    if campo(cabecalho, "revogada") == "false":
        return True
    return campo(cabecalho, "revogada") != "true" and campo(cabecalho, "vigente_fonte") != "false" and "NotInForce" not in cabecalho


def texto_desde(cabecalho):
    """O dia do texto do arquivo: as mudanças de depois dele não estão no texto. Vazio no texto original."""
    copia = "" if ORIGINAL.match(campo(cabecalho, "versao_texto")) else campo(cabecalho, "baixado_em")
    return max(copia, campo(cabecalho, "texto_conferido_em"))


def mudancas(pasta_relacoes):
    """{norma: {quem a mudou: a base diz o dispositivo?}}; os caminhos vão sem "federal/" e ".md"."""
    saida = collections.defaultdict(dict)
    for arq in sorted(glob.glob(os.path.join(pasta_relacoes, "**", "*.jsonl"), recursive=True)):
        with open(arq, encoding="utf-8") as f:
            for reg in map(json.loads, f):
                for relacao in ("altera", "acrescenta", "revoga"):
                    for alvo, dispositivos in reg.get(relacao, {}).items():
                        if relacao == "revoga" and not any(dispositivos):
                            continue  # revogar a norma inteira não lhe muda o texto
                        saida[alvo][reg["norma"]] = saida[alvo].get(reg["norma"], False) or any(dispositivos)
    return saida


def alvos(raiz, pasta_relacoes):
    """[(norma, texto do arquivo, {quem a mudou depois do texto: a base diz o dispositivo?})], da mais nova para a mais velha."""
    saida = []
    for norma, quem in mudancas(pasta_relacoes).items():
        arq = os.path.join(raiz, norma + ".md")
        if norma.split("/")[0] not in ESPECIES or not os.path.exists(arq):
            continue
        with open(arq, encoding="utf-8") as f:
            texto = f.read()
        cabecalho = texto.split("\n---", 1)[0]
        novas = {q: d for q, d in quem.items() if q[-10:] > texto_desde(cabecalho)}
        if novas and em_vigor(cabecalho):
            saida.append((norma, texto, novas))
    return sorted(saida, key=lambda x: x[0][-10:], reverse=True)


def numero_e_data(norma):
    m = re.fullmatch(r"[a-z]+-(\d.*)-(\d{4}-\d\d-\d\d)", norma.rsplit("/", 1)[1])
    if not m:
        raise ValueError("a norma não tem número")
    return m.groups()


def enderecos(norma):
    """As páginas em que a norma pode estar, da mais provável para a menos, relativas ao ccivil_03."""
    pasta, ano = norma.split("/")[:2]
    numero, ano = numero_e_data(norma)[0], int(ano)
    quatro, com_ponto = re.sub(r"^\d+", lambda m: m[0].zfill(4), numero), re.sub(r"(?<=\d)(?=\d{3}(?:\D|$))", ".", numero)
    if pasta == "leis-complementares":
        return [f"leis/lcp/lcp{numero}.htm", f"leis/lcp/lcp{numero.zfill(2)}.htm"][:1 + (len(numero) == 1)]
    if pasta == "leis-delegadas":
        return [f"leis/ldl/ldl{numero.zfill(2)}.htm", f"leis/ldl/ldl{numero}.htm"]
    if pasta == "decretos-lei":
        return [f"decreto-lei/{'1937-1946' if ano <= 1946 else '1965-1988'}/del{quatro}.htm", f"decreto-lei/del{quatro}.htm", f"decreto-lei/del{quatro}-{ano % 100}.htm"]
    if pasta == "decretos":
        periodo = "1930-1949" if ano < 1950 else "1950-1969" if ano < 1970 else "1970-1979" if ano < 1980 else "1980-1989" if ano < 1990 else "1990-1994"
        return [endereco(numero, ano)[len(BASE):]] + ([f"decreto/{periodo}/d{quatro}.htm", f"decreto/d{numero}cons.htm", f"decreto/antigos/d{numero}.htm"] if ano < 1995 else [])
    if ano >= 2007:
        inicio = (ano - 2007) // 4 * 4 + 2007
        return [f"_ato{inicio}-{inicio + 3}/{ano}/lei/l{numero}.htm"]
    if ano >= 2004:
        return [f"_ato2004-2006/{ano}/lei/l{numero}.htm", f"_ato2004-2006/{ano}/lei/l{com_ponto}.htm"]
    if ano >= 2001:
        return [f"leis/{ano}/l{numero}.htm", f"leis/leis_{ano}/l{numero}.htm", f"leis/{ano}/l{com_ponto}.htm"]
    if ano >= 1970:
        decada = "1970-1979" if ano < 1980 else "1980-1988" if ano < 1989 else "1989_1994" if ano < 1995 else None
        return [f"leis/l{numero}.htm"] + ([f"leis/{decada}/l{numero}.htm"] if decada else []) + [f"leis/l{numero}cons.htm"]
    if ano >= 1950:
        return [f"leis/1950-1969/l{numero}.htm", f"leis/l{numero}.htm"]
    if ano < 1930:
        return [f"leis/lim/lim{numero}.htm", f"leis/lim/lim-{numero}.htm", f"leis/l{quatro}.htm"]
    return [f"leis/1930-1949/l{quatro}.htm", f"leis/l{quatro}.htm", f"leis/1930-1949/l{numero}.htm", f"leis/1930-1949/l{quatro}-{ano % 100}.htm"]


def sem_acentos(texto):
    return "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))


def achatar(texto):
    """Só letras e algarismos, sem acento: "Nº 14.133, DE 1º DE ABRIL" -> "no14133de1odeabril"."""
    return re.sub(r"[^a-z0-9]", "", sem_acentos(texto.lower()))


def epigrafe_confere(corpo, especie, numero, data=None):
    ano, mes, dia = (data or "0-1-0").split("-")
    palavras_do_topo = " ".join(re.findall(r"[a-z0-9]+", sem_acentos(corpo[:1500].lower())))
    com_espaco = " ?".join(re.findall(r"\d{1,3}(?=(?:\d{3})*(?:\D|$))|[a-z]+", numero.lower()))
    quando = rf" (?:de )?0?{int(dia)}o? (?:de )?{MESES[int(mes) - 1]} (?:de )?{ano}\b" if data else ""
    return bool(re.search(rf"\b{' '.join(re.findall('[a-z]+', sem_acentos(especie.lower())))} (?:n ?[oa]? ?)?{com_espaco}\b(?! ?\d{{3}}\b){quando}", palavras_do_topo))


def separar(texto, numero):
    """(versões do texto inteiro, erratas): a fonte às vezes junta num documento a publicação, a republicação e as retificações."""
    algarismos = f"{int(numero):,}".replace(",", r"\.?") if numero.isdigit() else re.escape(numero)
    marca = re.compile(rf"(?im)^\W*(?:(?:lei|decreto)\b[^\n]{{0,40}}?\b{algarismos}\b[^\n]{{0,60}}|(?:retifica(?:ção|ções)|errata)\W*|\(\\?\*\)[^\n]{{0,80}}retificação publicada[^\n]*)$")
    cortes = [0] + [m.start() for m in marca.finditer(texto) if m.start()] + [len(texto)]
    versoes, erratas = [], []
    for a, b in zip(cortes, cortes[1:]):
        parte = texto[a:b].strip()
        errata = re.search(r"onde se l[êe]", parte, re.I) or not re.search(r"(?m)^\W*Art\.?\s*\d", parte) and (a or len(palavras(parte)) < 60)
        (erratas if errata else versoes).append(parte)
    return versoes, [e for e in erratas if e]


def palavras(texto):
    """As palavras do texto, sem marcas, notas, acentos e pontuação."""
    limpo = re.sub(r"\*\([^*]*\)\*|\([^()]{0,160}\)|<[^>]+>|\.{4,}", " ", re.sub(r"(?<!\*)\*[ ,;]+\*(?!\*)", " ", texto.replace("~~", " ")))
    limpo = re.sub(r"(?<!\w)(?:[^\W\d_] +){3,}[^\W\d_](?!\w)", lambda m: m[0].replace(" ", ""), limpo)  # "D E C R E T A"
    return re.findall(r"[a-z0-9]+", sem_acentos(limpo.lower()))


def seguidas(lista, n):
    return list(zip(*(lista[i:] for i in range(n))))


def parte_presente(antigo, novo):
    """(quanto das sequências de cinco palavras do texto antigo está no novo, quanto das palavras está na mesma ordem), de 0 a 1."""
    a, b = palavras(antigo), palavras(novo)
    x, y = collections.Counter(seguidas(a, 5)), collections.Counter(seguidas(b, 5))
    sequencias = sum(min(n, y[s]) for s, n in x.items()) / sum(x.values()) if x else 1.0
    if sequencias >= MINIMO_DO_TEXTO or len(a) > 30000:
        return sequencias, sequencias
    return sequencias, sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / len(a)


def trecho_ausente(antigo, novo):
    """O maior trecho do texto antigo, de mais de MAIOR_FALTA palavras, que não está no novo nem com outra grafia; "" se não há."""
    a, b = palavras(antigo), palavras(novo)
    cinco, tres = set(seguidas(b, 5)), set(seguidas(b, 3))
    faltas, maior = [i for i, s in enumerate(seguidas(a, 5)) if s not in cinco], []
    while faltas:
        k = 1
        while k < len(faltas) and faltas[k] - faltas[k - 1] <= 3:
            k += 1
        trecho = a[faltas[0]:faltas[k - 1] + 5]
        presentes = [s in tres for s in seguidas(trecho, 3)]
        if len(trecho) > max(MAIOR_FALTA, len(maior)) and sum(presentes) < 0.35 * len(presentes):
            maior = trecho
        faltas = faltas[k:]
    return " ".join(maior)


def artigos(texto):
    """{"5-A": o que vem depois do número}, com os riscados."""
    saida = {}
    for numero, letra, resto in ARTIGO.findall(texto):
        saida.setdefault(numero.replace(".", "") + ("-" + letra if letra else ""), resto)
    return saida


def numero_citado(quem, corpo):
    """A página cita a norma `quem` pelo número: "leis-ordinarias/2026/lei-15523-2026-09-28" -> "15.523" ou "15523"."""
    m = re.fullmatch(r"[a-z]+-(\d+)(-[a-z\d]+)?-\d{4}-\d\d-\d\d", quem.rsplit("/", 1)[1])
    if not m:
        return True  # sem número (decreto não numerado): não há o que procurar
    algarismos = f"{int(m[1]):,}".replace(",", r"\.?")
    return bool(re.search(rf"(?<!\d){algarismos}(?!\d)", corpo))


def revogadora_confirma(nota, norma):
    """O texto da norma que a `nota` diz ter revogado `norma` está no acervo e a revoga inteira: ela é um item da lista ("LXIX – Decreto nº
    2.984, de 5 de março de 1999;") ou vem logo depois de "Fica revogado", sem artigo, inciso ou anexo antes."""
    m = re.search(r"(Decreto|Lei)\s+n\S*\s+([\d.]*\d)(?:/|\D*?(?:\d{1,2}\.\d{1,2}\.)?)(\d{4})\b", nota, re.I)
    if not m:
        return False
    pasta, sigla = ("decretos", "dec") if m[1].lower() == "decreto" else ("leis-ordinarias", "lei")
    numero, data = numero_e_data(norma)
    citada = re.compile(rf"(?<![\d.]){re.escape(f'{int(numero):,}'.replace(',', '.'))}(?!\.?\d)[^;\n]{{0,40}}?\b{data[:4]}\b") if numero.isdigit() else None
    for arq in glob.glob(os.path.join(RAIZ, pasta, m[3], f"{sigla}-{m[2].replace('.', '')}-*.md")) if citada else ():
        with open(arq, encoding="utf-8") as f:
            texto = f.read().split("\n---\n", 1)[1]
        for paragrafo in texto.split("\n"):
            for achada in citada.finditer(paragrafo):
                antes = re.split(r"(?i)\brevoga(?:d[oa]s?|[çc][ãa]o)\b", paragrafo[:achada.start()])[-1]
                if re.search(r"(?i)\brevoga(?:d[oa]|[çc][ãa]o)", texto[:texto.index(paragrafo) + achada.start()]) and not PARTE_DA_NORMA.search(antes):
                    return True
    return False


def conferir(norma, atual, novas, pagina):
    """(texto novo ou None se o original é o que vale, nota de revogação, imagens, erratas), ou ValueError com o que impede a troca."""
    pasta, (numero, data) = norma.split("/")[0], numero_e_data(norma)
    corpo, nota, imagens = corpo_da_pagina(pagina, numero, ESPECIES[pasta])
    corpo = re.sub(r"(?m)^(\W{0,4})([A-ZÀ-Ú]\w{0,2})~~(?=\w)", r"\1~~\2", corpo)  # o risco às vezes começa depois da primeira letra
    versoes, erratas = separar(SECAO_POSTERIOR.split(atual.split("\n---\n", 1)[1])[0].split("\n", 2)[-1], numero)
    versoes = [ACESSORIO.sub("", v) for v in versoes]
    if not epigrafe_confere(corpo, ESPECIES[pasta], numero, None if versoes else data):
        raise ValueError("a epígrafe da página não é a da norma")
    if versoes:
        da_fonte = ACESSORIO.sub("", corpo)
        sequencias, em_ordem, versao = max(parte_presente(v, da_fonte) + (v,) for v in versoes)
        if sequencias < MINIMO_DO_TEXTO and em_ordem < MINIMO_DE_PALAVRAS:
            raise ValueError(f"a página só traz {em_ordem:.0%} das palavras do texto atual")
        ausente = trecho_ausente(versao, da_fonte)
        if ausente:
            raise ValueError(f"a página não traz um trecho de {ausente.count(' ') + 1} palavras do texto atual: {ausente[:120]}")
        da_pagina = artigos(corpo)
        ausentes = [n for n, resto in artigos(versao).items() if n not in da_pagina and not SEM_EFEITO.search(resto)
                    and not re.search(rf"\bArt\.?\s*{n.split('-')[0]}\b", RISCADO.sub("", corpo).replace(".", "") if "-" not in n else "")]
        if ausentes:
            raise ValueError("a página não tem o art. " + ", ".join(ausentes[:5]))
    # a medida provisória que mudou a norma costuma dar lugar, na página, à lei em que foi convertida
    certas = [q for q, com_dispositivo in novas.items() if com_dispositivo and not q.startswith("medidas-provisorias/")]
    faltam = [q for q in certas if not numero_citado(q, corpo)]
    mostra = ALTERACAO.search(corpo) or RISCADO.search(corpo)
    if faltam and (mostra or not nota):
        raise ValueError("a página não cita " + ", ".join(q.rsplit("/", 1)[1] for q in sorted(faltam)))
    if not mostra and not nota:
        if certas:
            raise ValueError("a página cita sem mostrar a mudança: " + ", ".join(q.rsplit("/", 1)[1] for q in sorted(certas)))
        if not versoes:
            return corpo, None, imagens, erratas  # o arquivo só tinha a errata: a página traz o texto que faltava
        return None, None, 0, []
    vigentes = artigos(RISCADO.sub("", "\n".join(em_markdown(preparar(pagina))))) if nota else artigos(RISCADO.sub("", corpo))
    if nota and len(vigentes) > len(artigos(corpo)) / 3:  # nos decretos que revogaram centenas de uma vez, o Planalto só pôs a nota
        if not revogadora_confirma(nota, norma):
            raise ValueError("a página diz que a norma foi revogada, mas deixa artigos sem risco")
        return corpo_da_pagina(pagina, numero, ESPECIES[pasta], manter_risco=True)[0], f"{nota}.", imagens, erratas
    if not nota and artigos(corpo) and not vigentes:
        raise ValueError("a página risca todos os artigos e não diz que a norma foi revogada")
    return corpo, nota and f"{nota}. O Planalto risca o texto inteiro da norma revogada; aqui ela está sem o risco.", imagens, erratas


def trocar_campos(cabecalho, **valores):
    """O cabeçalho com os campos trocados no lugar; os novos entram antes de `urn`, e os de valor None saem."""
    for nome, valor in valores.items():
        linha = None if valor is None else f"{nome}: {valor}"
        if re.search(rf"(?m)^{nome}:", cabecalho):
            cabecalho = re.sub(rf"(?m)^{nome}:.*\n?", lambda _m: linha + "\n" if linha else "", cabecalho, count=1)
        elif linha:
            cabecalho = re.sub(r"(?m)^(?=urn:)", lambda _m: linha + "\n", cabecalho, count=1)
    return cabecalho.rstrip("\n")


def ementa_nova(corpo, ementa):
    """A ementa em vigor, se a página riscou a que o arquivo tem; "" se não."""
    blocos = [b.strip() for b in corpo.split("\n\n")[:20]]
    blocos = blocos[:next((i for i, b in enumerate(blocos) if re.search(r"PRESIDENTE|MINISTROS?\b|Fa[çc]o saber|\bArt\.? ?1\b", b, re.I)), 0)]
    for i, b in enumerate(blocos):
        if b.startswith("~~") and achatar(re.sub(r"\([^()]*\)", "", b)) == achatar(ementa):
            nova = next((x for x in blocos[i + 1:] if not re.match(r"~~|\W*vide\b", x, re.I)), "")
            return re.sub(r"\s*\((?:Reda[çc][ãa]o|Vide)[^()]*\)|\*|\s*Vig[êe]ncia$", "", nova).strip()
    return ""


def texto_novo(atual, corpo, nota, imagens, erratas, url, hoje):
    cabecalho, resto = atual.split("\n---\n", 1)
    if corpo is None:
        return trocar_campos(cabecalho, texto_conferido_em=hoje) + "\n---\n" + resto
    titulo = re.search(r"(?m)^# .+$", resto)[0]
    depois = SECAO_POSTERIOR.search(resto)
    valores = {"versao_texto": yaml_str("compilada até a revogação" if nota else "compilada (texto vigente)"), "fonte": yaml_str(url), "baixado_em": hoje,
               **dict.fromkeys(DO_TEXTO_ANTERIOR)}
    ementa = ementa_nova(corpo, campo(cabecalho, "ementa"))
    if ementa:
        valores["ementa"] = yaml_str(ementa)
    if nota:
        valores.update(revogada="true", observacao_fonte=yaml_str(nota))
    if imagens:
        valores["imagens_nao_transcritas"] = yaml_str(f"{imagens} {'imagem' if imagens == 1 else 'imagens'} na página da fonte, sem transcrição neste arquivo")
    junto = "".join(f"\n## Retificação\n\n{e}\n" for e in erratas)  # as que a fonte trazia no corpo do texto
    return trocar_campos(cabecalho, **valores) + f"\n---\n{titulo}\n\n{corpo.strip()}\n{junto}" + (resto[depois.start():] if depois else "")


def paginas(rede, norma, pasta):
    """(endereço, página) de cada endereço em que a norma pode estar, do que está guardado em `pasta` ou do portal. Os endereços sem página
    ficam em sem-pagina.txt, para não serem pedidos de novo."""
    os.makedirs(pasta, exist_ok=True)
    ausentes = os.path.join(pasta, "sem-pagina.txt")
    with open(ausentes, "a+", encoding="utf-8") as lista:
        lista.seek(0)
        sabidos = set(lista.read().split())
        for rel in enderecos(norma):
            arq = os.path.join(pasta, re.sub(r"[^\w.-]+", "_", rel) + ".gz")
            if os.path.exists(arq):
                with gzip.open(arq, "rb") as f:
                    yield BASE + rel, decodificar(f.read())
                continue
            if rel in sabidos:
                continue
            status, bruto, tipo = rede.get(BASE + rel, timeout=90)
            if status == 200 and bruto:
                with gzip.open(arq + ".tmp", "wb") as f:
                    f.write(bruto)
                os.replace(arq + ".tmp", arq)
                yield BASE + rel, decodificar(bruto, tipo)
            elif status == 404:
                lista.write(rel + "\n")


def procurar(rede, norma, atual, novas, pasta):
    """(endereço, resultado de conferir) da primeira página que serve; ValueError, com o endereço no segundo argumento, se nenhuma serve."""
    erro = ValueError("o Portal da Legislação não tem a página", None)
    for url, pagina in paginas(rede, norma, pasta):
        try:
            return url, conferir(norma, atual, novas, pagina)
        except ValueError as e:
            erro = erro if erro.args[1] else ValueError(str(e), url)  # o motivo que fica é o da página mais provável
    raise erro


def gravar_pendentes(arq, pendentes, vistas=None):
    """`vistas` são as normas de uma execução parcial: o que o arquivo diz das outras continua nele."""
    if vistas is not None and os.path.exists(arq):
        with open(arq, encoding="utf-8") as f:
            pendentes = pendentes + [p for p in map(json.loads, f) if p["norma"] not in vistas]
    with open(arq, "w", encoding="utf-8") as f:
        f.write("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in sorted(pendentes, key=lambda p: p["norma"])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ver", action="store_true", help="lista as normas e quem as mudou, sem baixar nem gravar")
    ap.add_argument("--rps", type=float, default=1)
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--so", help="só as normas cujo caminho traz este trecho")
    a = ap.parse_args()
    lista = [x for x in alvos(RAIZ, os.path.join(RAIZ, "_relacoes")) if not a.so or a.so in x[0]]
    lista = lista[:a.limite] if a.limite else lista
    print(f"{len(lista)} normas em vigor mudaram depois do texto do acervo", flush=True)
    if a.ver:
        for norma, _texto, novas in lista:
            print(norma, len(novas), max(novas, key=lambda q: q[-10:]))
        return 0
    rede, conta, pendentes = RedeConformeRobots(a.rps), collections.Counter(), []
    hoje = dt.date.today().isoformat()
    for i, (norma, atual, novas) in enumerate(lista, 1):
        try:
            url, (corpo, nota, imagens, erratas) = procurar(rede, norma, atual, novas, os.path.join(RAIZ, "_fonte", "planalto-compiladas"))
        except (ValueError, RuntimeError) as e:
            conta["pendente"] += 1
            pendentes.append({"norma": norma, "motivo": str(e.args[0]), "fonte": e.args[1] if len(e.args) > 1 else None,
                              "mudada_por": sorted(novas, key=lambda q: q[-10:], reverse=True)})
        else:
            conta["original confirmado" if corpo is None else "revogada" if nota else "compilada"] += 1
            arq = os.path.join(RAIZ, norma + ".md")
            with open(arq + ".tmp", "w", encoding="utf-8") as f:
                f.write(texto_novo(atual, corpo, nota, imagens, erratas, url, hoje))
            os.replace(arq + ".tmp", arq)
        if i % 50 == 0 or i == len(lista):
            print(f"{i}/{len(lista)} {dict(conta)}", flush=True)
    gravar_pendentes(os.path.join(RAIZ, "_compiladas_pendentes.jsonl"), pendentes, {norma for norma, _texto, _novas in lista} if a.so or a.limite else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
