#!/usr/bin/env python3
"""Leva para o cabeçalho a nota de revogação que a fonte escreveu no alto do texto ou no fim da ementa.

O portal da Casa Civil do Paraná, a Assembleia de Mato Grosso, a Câmara de Campinas e outras fontes não têm um campo com a situação da norma, e
escrevem no texto, antes do primeiro artigo: "(Revogado pelo Decreto 3438 de 15/09/2023)". Sem o campo no cabeçalho, o site e a busca não sabem
que a norma perdeu o vigor. Este script põe a frase em `situacao` e marca `revogada: true`.

    git ls-files 'estaduais/PR/*.md' | python3 -I scripts/situacao_da_nota.py            # só conta
    git ls-files 'estaduais/PR/*.md' | python3 -I scripts/situacao_da_nota.py --gravar

Rode depois de cada coleta dessas fontes: o arquivo que já tem a situação fica como está. O texto da norma não muda.
"""
import argparse
import collections
import re
import sys
from pathlib import Path

ATO = r"(?:lei|lc\b|decreto|dec\b|resolu|res\b|portaria|port\b|conv|ajuste|protocolo|emenda|instru|ato\b|delibera|\d)"
ARTIGO = r"(?:art(?:igo)?s?\.? ?[\d.]+[º°ª]?,? (?:e [\d.]+[º°ª]? )?d[aeo]s? )?"
A_PARTIR = r"(?:a partir de [\dº°/.]+(?: de \w+ de [\d.]+)?,? ?)?"
NOTA = re.compile(rf"(?:(?:esta |a |o )?(?:norma|lei|decreto|resolução|portaria|ato)(?: complementar)? )?(?P<ato>revogad[ao])(?: totalmente| integralmente| expressamente)?,? ?"
                  rf"{A_PARTIR}pel[ao]s?(?:\(a\))? (?:o )?{ARTIGO}{ATO}", re.I)
INCONSTITUCIONAL = re.compile(r"(?:lei |norma |decreto )?declarad[ao] inconstitucional,? (?:pel|por|atrav|em)", re.I)
RESSALVA = re.compile(r"\b(?:exceto|exce[cç][aã]o|salvo|ressalvad|parcial|no que|na parte|quanto a)", re.I)
REVIVIDA = re.compile(r"\b(?:repristinad|revigorad|restabelecid[ao] a vig|volta a vigorar)", re.I)
PRAZO = re.compile(r"\bpor mais\b", re.I)  # "REVOGADA PELA LEI Nº 2126 POR MAIS SESSENTA DIAS": a lei nova prorrogou o prazo, e a nota errou a palavra
# daqui para baixo a nota é do dispositivo, e não da norma
INICIO_DO_TEXTO = re.compile(r"(?:art(?:igo)?s?\b\.?|§|par[aá]grafo\b|cap[ií]tulo\b|t[ií]tulo\b|se[cç][aã]o\b|anexo\b|livro\b|parte\b)", re.I)
LINHAS_DO_ALTO = 14
# a frase acaba no número e na data do último ato citado: "REVOGADA PELA LEI 3.667/17-5-68 VER DEC. 2.365/61", "... de 21/12/2001 DISPÕE SOBRE"
SOBRA = re.compile(r"(?:(?<=[\d)])\s*[.;]?\s+(?:\(?VER\b|DISP[ÕO]E|AUTORIZA|INSTITUI|CONSIDERA|LEI N\S* ?[\d.]+,? DE).*|\)\s*\(.*)$")
DATA_DE_VIGOR = re.compile(r"(?:a partir de|vigor em) (\d{1,2})[º°]?[/.](\d{1,2})[º°]?[/.](\d{4}|\d{2})(?!\d)", re.I)


def _limpa(linha):
    return re.sub(r"\s+", " ", re.sub(r"[*_~\\]+", "", linha)).strip()


def situacao_da_nota(corpo, hoje):
    """A situação dita pela nota no alto do corpo (o texto depois do cabeçalho YAML), ou None. `hoje` é a data da coleta: a revogação que só vale
    depois dela não conta. A norma que voltou a valer também não, e a revogação com ressalva é parcial. A nota riscada já não vale: o Paraná risca a
    da revogação quando a norma é revigorada."""
    nota, vistas = None, 0
    for bruta in corpo.split("\n"):
        linha = _limpa(bruta).lstrip("(>- ")
        if not linha:
            continue
        vistas += 1
        if vistas > LINHAS_DO_ALTO or INICIO_DO_TEXTO.match(linha) or bruta.startswith("##"):
            break
        if re.fullmatch(r"\s*~~.*~~\s*", bruta):
            continue
        if REVIVIDA.match(linha):
            return None
        if nota is None and (NOTA.match(linha) or INCONSTITUCIONAL.match(linha)):
            nota = linha
    if nota is None or PRAZO.search(nota):
        return None
    frase = SOBRA.sub("", nota).strip()
    if frase.count(")") > frase.count("("):
        frase = frase[:frase.rindex(")")] + frase[frase.rindex(")") + 1:]
    frase = frase.rstrip(" .,;)" if frase.count("(") == 0 else " .,;")
    vigor = DATA_DE_VIGOR.search(frase)
    if vigor:
        dia, mes, ano = (int(x) for x in vigor.groups())
        ano += 0 if ano > 99 else 1900 if ano > 30 else 2000
        if f"{ano:04d}-{mes:02d}-{dia:02d}" > hoje:
            return None
    return _frase(frase[re.search(r"(?i)revogad|declarad", frase).start():])


def _frase(frase):
    if frase.isupper() or re.match(r"[A-Z]{4}", frase):
        frase = frase.lower()
        frase = re.sub(r"\b(lei|leis|decreto|resolução|portaria|complementar|legislativo)\b", lambda x: x[1].capitalize(), frase)
        frase = re.sub(r"\b(?:adin?|adpf)\b", lambda x: x[0].upper(), frase)
    frase = frase[:1].upper() + frase[1:]
    return re.sub(r"^(Revogad|Declarad)", lambda x: "Parcialmente " + x[1].lower(), frase) if RESSALVA.search(frase) else frase


# "… - ( LEI REVOGADA ATRAVÉS DA LEI COMPLEMENTAR Nº 053, DE 23 DE DEZEMBRO DE 2008)", no fim da ementa. O parêntese logo depois do número de uma
# lei fala dela, e não da norma: "Altera a Lei nº 5/1990 (revogada pela Lei nº 6/1991)"
NOTA_DA_EMENTA = re.compile(r"(?:^\(|(?<!\d)(?<!\d )\(|[-–] ?\(?) ?(?:(?:esta )?(?:lei|norma|decreto|resolução) )?((?:revogad[ao]|declarad[ao] inconstitucional)\b"
                            r"(?:,? (?:pel[ao]|atrav[ée]s d[aeo]|em|- adin?) ?[^()]*)?)\)?\.?$", re.I)


def situacao_da_ementa(ementa):
    m = NOTA_DA_EMENTA.search(" ".join(ementa.split()))
    return m and _frase(m[1].rstrip(" .,;"))


# As palavras da própria fonte para a norma que perdeu o vigor sem que o cabeçalho o diga em `revogada`
REVOGACAO_NA_FONTE = re.compile(r"(?i)revogação (?:expressa|t[áa]cita|por consolidação)$")
SEM_VIGOR_NA_FONTE = re.compile(r"(?i)(?:(?:declarad[ao] )?inconstitucional(?: total)?|efeitos cessados|tornad[ao](?:\(a\))? sem efeito|anulad[ao]|cancelad[ao]|caducad[ao]|"
                                r"sustad[ao](?:\(a\))?|declarad[ao] insubs?isi?s?tente|"
                                # a medida provisória que não vale mais: outra ou a lei tomou o lugar dela, ou o Congresso não a aprovou
                                r"reeditada(?: com alteração)?|convertida em lei|sem eficácia|rejeitada|prejudicada)$")


def _pela_situacao_da_fonte(cabecalho, situacao):
    if REVOGACAO_NA_FONTE.match(situacao) and "\nrevogada: true" not in cabecalho:
        return re.sub(r"\nrevogada:.*", "", cabecalho) + "\nrevogada: true"
    if SEM_VIGOR_NA_FONTE.match(situacao) and not re.search(r"\n(?:revogada: true|vigente_fonte:)", cabecalho):
        return cabecalho + "\nvigente_fonte: false"
    return None


def com_a_situacao(texto):
    """O arquivo com a situação no cabeçalho, ou None, se não há o que acrescentar. A situação que a fonte informa num campo próprio vale mais do que
    a nota no texto; dela só sai a marca de vigência que faltava."""
    fim = texto.find("\n---\n", 4)
    if not texto.startswith("---\n") or fim < 0:
        return None
    cabecalho, resto = texto[:fim], texto[fim:]
    na_fonte = re.search(r'(?m)^situacao: "?([^"\n]+)', cabecalho)
    if na_fonte and na_fonte[1] != "null":
        novo = _pela_situacao_da_fonte(cabecalho, na_fonte[1])
        return novo and novo + resto
    if re.search(r"(?m)^(?:revogada: (?:true|false)|vigente_fonte: )", cabecalho):
        return None
    coletado = re.search(r'(?m)^baixado_em: "?(\d{4}-\d{2}-\d{2})', cabecalho)
    situacao = situacao_da_nota(re.sub(r"\A\n---\n+(?:# [^\n]*\n)?", "", resto), coletado[1] if coletado else "9999-12-31")
    ementa = re.search(r'(?m)^ementa: "?(.*?)"?$', cabecalho)
    situacao = situacao or ementa and situacao_da_ementa(ementa[1])
    if not situacao:
        return None
    linhas = [x for x in cabecalho.split("\n") if not re.match(r"(?:situacao|revogada):", x)]
    linhas.append('situacao: "' + situacao.replace("\\", "").replace('"', "'") + '"')
    linhas.append("revogada: true" if situacao.startswith("Revogad") else "revogada: null")
    return "\n".join(linhas) + resto


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava os arquivos (sem isto, só conta)")
    ap.add_argument("--listar", action="store_true", help="escreve o caminho e a situação de cada um")
    args = ap.parse_args(argv)
    contagem = collections.Counter()
    for caminho in (Path(x.rstrip("\n")) for x in sys.stdin):
        novo = com_a_situacao(caminho.read_text(encoding="utf-8"))
        if novo is None:
            continue
        contagem["/".join(caminho.parts[:2])] += 1
        if args.listar:
            print(caminho, re.search(r"(?m)^situacao: (.*)", novo)[1], sep="\t")
        if args.gravar:
            caminho.write_text(novo, encoding="utf-8")
    print(sum(contagem.values()), "normas", dict(contagem), file=sys.stderr)


if __name__ == "__main__":
    main()
