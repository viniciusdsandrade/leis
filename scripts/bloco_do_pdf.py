"""Refaz os parágrafos das normas que estão inteiras num bloco de texto corrido, com as quebras de linha do PDF.

A coleta de 2026-10 gravou a saída do `pdftotext -layout` como estava: "Página 1 da camada textual do PDF:" e um bloco ```text. No site a
norma sai em letra de máquina, com a linha quebrada onde o papel acabava. Aqui a linha volta ao parágrafo pelo recuo e pelo fim da
anterior, e `comum.texto_pdf_para_md` marca artigos e títulos. O trecho em colunas (tabela, assinaturas lado a lado) continua em bloco.

Só saem o timbre, o rodapé e o número da página (TIMBRE). As letras e os números que ficam têm de ser os mesmos, na mesma ordem; se não
forem, o arquivo não muda.

    git ls-files 'estaduais/RS/*.md' | python3 -I scripts/bloco_do_pdf.py            # só conta
    git ls-files 'estaduais/RS/*.md' | python3 -I scripts/bloco_do_pdf.py --gravar
"""
import collections
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import FIM_CONECTIVO, texto_pdf_para_md  # noqa: E402

AVISO = re.compile(r"> Transcrição da camada textual do PDF oficial com a disposição de linhas preservada\.[^\n]*\n+")
PAGINA = re.compile(r"(?ms)^Página \d+ da camada textual do PDF:\n\n(`{3,})text\n(.*?)^\1[ \t]*(?:\n+|\Z)")
# o que cada Casa põe no alto e no pé das páginas, e a linha só com o número da página
TIMBRE = re.compile(r"\s*(?:ESTADO DO RIO GRANDE DO SUL|ASSEMBL[EÉ]IA LEGISLATIVA(?: DO ESTADO DO (?:RIO GRANDE DO SUL|ESP[IÍ]RITO SANTO|TOCANTINS))?|"
                    r"Gabinete de Consultoria Legislativa|https?://www\.al\.rs\.gov\.br/legis/?(?:\s+\d{1,3})?|FIM DO DOCUMENTO|ESTADO DO ESP[IÍ]RITO SANTO|"
                    r"(?:P[áa]g(?:ina|\.)?\s*)?-?\s*\d{1,3}\s*-?(?:\s*(?:/|de)\s*\d{1,3})?)\s*", re.I)
VAO = re.compile(r"\S {3,}(?=\S)")
ROTULO = re.compile(r"(?:Art\.? ?\d|§|Par[áa]grafo [úu]nico|[IVXLCDM]+ ?[-–—.)]|[a-z] ?\)|\d+(?:\.\d+)* ?[-–—.)])", re.I)
DISPOSITIVO = re.compile(r"\s*(?:Art(?:igo)?\b|§|Par[áa]grafo [úu]nico)", re.I)
PUBLICACAO = re.compile(r"\(?publicad[ao]\b", re.I)  # a linha que segue a epígrafe
APOS_ROTULO = re.compile(rf"^(?:{ROTULO.pattern}|[-•–])[º°ªo.]*\s+", re.I)  # "a)   ecológico-econômico"
FIM_DE_FRASE = re.compile(r"[.;:!?](?:[\"”’')]*)$")


def recuo(linha):
    return len(linha) - len(linha.lstrip())


def em_colunas(linhas):
    """Os índices das linhas de trechos em colunas: duas ou mais linhas com vão no meio, sem parágrafo entre elas, e as que seguem
    coladas a elas até a linha em branco ou o artigo (a última linha de uma célula não tem vão)."""
    com_vao = [i for i, x in enumerate(linhas) if VAO.search(APOS_ROTULO.sub("", x.strip()))]
    trechos, atual = [], []
    for i in com_vao:
        if atual and sum(1 for x in linhas[atual[-1] + 1:i] if x.strip()) > 1:
            trechos.append(atual)
            atual = []
        atual.append(i)
    if atual:
        trechos.append(atual)
    dentro = set()
    for trecho in trechos:
        if len(trecho) > 1:
            a, b = trecho[0], trecho[-1]
            while a and linhas[a - 1].strip() and not DISPOSITIVO.match(linhas[a - 1]):
                a -= 1
            while b + 1 < len(linhas) and linhas[b + 1].strip() and not DISPOSITIVO.match(linhas[b + 1]):
                b += 1
            dentro.update(range(a, b + 1))
    return dentro


def paragrafos(linhas):
    """As linhas com uma em branco onde começa cada parágrafo e sem a que a troca de página pôs no meio da frase."""
    cheias = [x for x in linhas if x.strip()]
    if not cheias:
        return []
    direita = sorted(len(x.rstrip()) for x in cheias)[int(len(cheias) * .8)]
    saida, antes = [], None  # antes: a última linha escrita
    for x in linhas:
        if not x.strip():
            saida.append("")
            continue
        if antes is not None and saida[-1] != "" and not re.match(r"\s*[a-zà-ú]{2}", x):
            fim, largura = FIM_DE_FRASE.search(antes.rstrip()), len(antes.rstrip())
            # a linha que volta à margem segue o parágrafo; a que avança, só se a de cima ia até o fim
            muda = recuo(x) > recuo(antes) + 2 and largura < direita - 12 or abs(recuo(x) - recuo(antes)) > 2 and fim
            if (muda or largura < direita * .6) and not FIM_CONECTIVO.search(antes.rstrip()) or fim and ROTULO.match(x.strip()) \
                    or PUBLICACAO.match(x.strip()):
                saida.append("")
        saida.append(x)
        antes = x
    return saida


def junta_paginas(paginas):
    """As linhas do documento, sem timbre, e com a frase que a troca de página partiu continuando na linha seguinte."""
    linhas = []
    for pagina in paginas:
        uteis = pagina.split("\n")
        i, j = 0, len(uteis)
        while i < j and (not uteis[i].strip() or TIMBRE.fullmatch(uteis[i])):
            i += 1
        while j > i and (not uteis[j - 1].strip() or TIMBRE.fullmatch(uteis[j - 1])):
            j -= 1
        uteis = uteis[i:j]
        if linhas and uteis:
            ultima = linhas[-1].rstrip()
            if FIM_DE_FRASE.search(ultima) or not re.match(r"\s*[a-zà-ú(]", uteis[0]):
                linhas.append("")
        linhas += uteis
    return linhas


def so_texto(s):
    return re.sub(r"[\W_]+", "", s)


def refeito(corpo):
    """O corpo em parágrafos, ou None se ele não está em bloco ou não sai igual."""
    achadas = list(PAGINA.finditer(corpo))
    if not achadas:
        return None
    # só o corpo que é todo de páginas em sequência
    if PAGINA.sub("", AVISO.sub("", corpo)).strip():
        return None
    linhas = junta_paginas([m[2] for m in achadas])
    colunas = em_colunas(linhas)
    partes, i = [], 0
    while i < len(linhas):
        j = i
        while j < len(linhas) and (j in colunas) == (i in colunas):
            j += 1
        trecho = linhas[i:j]
        if i in colunas:
            margem = min(recuo(x) for x in trecho if x.strip())
            partes.append("```text\n" + "\n".join(x[margem:].rstrip() for x in trecho) + "\n```")
        elif any(x.strip() for x in trecho):
            # o número solto na ponta do trecho é célula da tabela vizinha, e a conversão o tiraria como número de página
            antes, meio, depois = re.fullmatch(r"(?s)(\s*\d{1,3}[ \t]*\n)?(.*?)(\n[ \t]*\d{1,3}\s*)?", "\n".join(paragrafos(trecho))).groups("")
            partes += antes.strip(), texto_pdf_para_md(meio, manter_numeros=True).strip(), depois.strip()
        i = j
    novo = "\n\n".join(p for p in partes if p) + "\n"
    return novo if so_texto(re.sub(r"(?m)^```text$", "", novo)) == so_texto("".join(linhas)) else None


def com_o_hash_do_texto(cabecalho, corpo):
    """O cabeçalho com o `sha256_texto`, se ele tem o campo, do corpo novo (o texto depois do título)."""
    return re.sub(r'(?m)^(sha256_texto: "?)[0-9a-f]{64}', lambda m: m[1] + hashlib.sha256(corpo.encode("utf-8")).hexdigest(), cabecalho, count=1)


def arquivo_refeito(texto):
    """O arquivo com o corpo em parágrafos, ou None."""
    cabecalho, sep, resto = texto.partition("\n---\n")
    titulo = re.match(r"\n*# [^\n]*\n+", resto)
    if not sep or not titulo:
        return None
    corpo = refeito(resto[titulo.end():])
    if corpo is None:
        return None
    cabecalho = cabecalho.replace('representacao_corpo: "camada-textual-preformatada-pdf-aleto-v1"',
                                  'representacao_corpo: "camada-textual-em-paragrafos-pdf-aleto-v2"')
    cabecalho = cabecalho.replace("Camada textual inteira preservada com linhas, números e paginação;", "Camada textual inteira, em parágrafos;")
    return com_o_hash_do_texto(cabecalho, corpo) + sep + titulo[0] + corpo


def main():
    conta = collections.Counter()
    for caminho in map(str.strip, sys.stdin):
        with open(caminho, encoding="utf-8") as f:
            velho = f.read()
        if "da camada textual do PDF:" not in velho:
            continue
        novo = arquivo_refeito(velho)
        conta["não muda" if novo is None else "em parágrafos, com trecho em colunas" if "\n```text\n" in novo else "em parágrafos"] += 1
        if novo is None and "--ver" in sys.argv:
            print(caminho)
        if novo is not None and "--gravar" in sys.argv:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(novo)
    print(dict(conta))


if __name__ == "__main__":
    main()
