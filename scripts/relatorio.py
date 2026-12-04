"""Gera COBERTURA.md: quantas normas foram convertidas por esfera/tipo e o que ficou de fora (e por quê)."""
import collections
import json
import os
import re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
UFS = "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split()


def contar(base):
    por_tipo, ocr = collections.Counter(), 0
    for dirpath, dirs, arquivos in os.walk(base):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        for a in arquivos:
            if a.endswith(".md"):
                por_tipo[os.path.relpath(dirpath, base).split(os.sep)[0]] += 1
                with open(os.path.join(dirpath, a), encoding="utf-8") as f:
                    ocr += "Texto obtido por OCR" in f.read(4000)
    return por_tipo, ocr


# o identificador da norma na fonte, dentro do texto do item que o coletor registrou ("{'id': '31722', 'tipo': ...")
ID_NO_ITEM = re.compile(r"'(?:IdNorma|id|cod)': '?(\d+)'?[,}]|'(?:ch_norma|urn|url|pdf)': '([^']+)'")
ID_NA_URL = re.compile(r"[?&]id=(\d+)\b|/norma/(\d+)\b")
NUMERO_E_DATA_NA_URL = re.compile(r"-(\d+)-(\d\d)\.(\d\d)\.(\d{4})\.html")


def chave_da_falha(d):
    """Identificador da norma na fonte, para contar cada norma uma vez; sem identificador, a linha inteira."""
    for campo in ("id", "cod", "codAto", "ch", "urn", "pdf", "norma"):
        if d.get(campo):
            return str(d[campo])
    item = d.get("item") or ""
    if re.fullmatch(r"\d+", item):
        return item
    if m := ID_NO_ITEM.search(item):
        return m[1] or m[2]
    url = d.get("url") or (re.search(r"https?://\S+?(?=: |$)", d.get("erro") or "") or [""])[0]
    if m := ID_NA_URL.search(url):
        return m[1] or m[2]
    return url or json.dumps({k: v for k, v in d.items() if k != "status"}, ensure_ascii=False, sort_keys=True)


def ja_tem_arquivo(chave, nomes):
    """A norma entrou depois: o arquivo termina no identificador, é ele inteiro (MG) ou tem o número e a data da URL."""
    if f"id{chave}" in nomes or chave in nomes:
        return True
    m = NUMERO_E_DATA_NA_URL.search(chave)
    if m:
        return f"{m[1]}-{m[4]}-{m[3]}-{m[2]}" in nomes
    m = re.search(r":(\d{4}-\d\d-\d\d);(\w+)$", chave)  # URN do MT
    return bool(m) and f"{m[2]}-{m[1]}" in nomes


def nomes_dos_arquivos(base):
    """Os nomes dos .md, o sufixo `id<identificador>` e o par `<número>-<data>` de cada um."""
    nomes = set()
    for _, dirs, arquivos in os.walk(base):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        for a in arquivos:
            if a.endswith(".md"):
                nome = a[:-3]
                nomes.add(nome)
                if m := re.search(r"-(id\w+)$", nome):
                    nomes.add(m[1])
                if m := re.search(r"-(\w+-\d{4}-\d\d-\d\d)(?:-id\w+)?$", nome):
                    nomes.add(m[1])
    return nomes


def falhas(base):
    """Motivos das normas sem texto: a linha mais recente de cada norma, sem as que já têm arquivo no acervo.

    O registro guarda todas as rodadas (a mesma norma aparece em cada uma, e continua lá depois de entrar)."""
    caminho = os.path.join(base, "_falhas.jsonl")
    if not os.path.exists(caminho):
        return collections.Counter()
    ultimas = {}
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            d = json.loads(linha)
            if d.get("status") in ("sem_texto", "erro", "indice"):
                ultimas[chave_da_falha(d)] = d
    nomes = nomes_dos_arquivos(base) if ultimas else set()
    c = collections.Counter()
    for chave, d in ultimas.items():
        if ja_tem_arquivo(chave, nomes):
            continue
        motivo = d.get("motivo") or (f"HTTP {d['http']}" if d.get("http") else d.get("status"))
        motivo = re.sub(r"repete o ato do item \d+", "repete o ato de outro item", str(motivo))  # um motivo, não um por item
        c[re.sub(r"\s+", " ", motivo)[:70]] += 1
    return c


def main():
    linhas = ["# Cobertura", "", "Gerado por `scripts/relatorio.py`. Números de arquivos `.md` convertidos.", ""]
    # a Constituição Federal fica na raiz, fora de federal/ e de estaduais/
    total = 1 if os.path.exists(os.path.join(RAIZ, "constituicao.md")) else 0
    linhas += ["## Constituição Federal", "",
               "A `constituicao.md` na raiz: texto vigente, do Planalto.", ""]
    tipos, ocr = contar(os.path.join(RAIZ, "federal"))
    total += sum(tipos.values())
    linhas += ["## Federal", "", "| Tipo | Normas |", "| --- | ---: |"]
    linhas += [f"| {t} | {n:,} |".replace(",", ".") for t, n in sorted(tipos.items())]
    linhas += ["", "## Estados e Distrito Federal", "",
               "| UF | Normas | Constituição | Leis ord. | Leis compl. | Emendas | Outras | Via OCR | Sem texto (principais motivos) |",
               "| --- | ---: | :---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    for uf in UFS:
        base = os.path.join(RAIZ, "estaduais", uf)
        if not os.path.isdir(base):
            linhas.append(f"| {uf} | 0 | | | | | | | não coletado |")
            continue
        tipos, ocr = contar(base)
        n = sum(tipos.values())
        total += n
        # as pastas são canônicas (ver scripts/normalizar.py), então os grupos são conjuntos exatos
        CONST = {"constituicao", "constituicoes-historicas", "lei-organica"}
        ORD = {"leis-ordinarias", "leis-promulgadas"}
        COMPL = {"leis-complementares"}
        EMENDAS = {"emendas-constitucionais", "emendas-lei-organica"}
        n_const = sum(v for k, v in tipos.items() if k in CONST)
        const = "sim" if n_const else "não"
        lo = sum(v for k, v in tipos.items() if k in ORD)
        lc = sum(v for k, v in tipos.items() if k in COMPL)
        ec = sum(v for k, v in tipos.items() if k in EMENDAS)
        outras = n - lo - lc - ec - n_const
        motivos = "; ".join(f"{m}: {q}" for m, q in falhas(base).most_common(3))
        linhas.append(f"| {uf} | {n} | {const} | {lo} | {lc} | {ec} | {outras} | {ocr} | {motivos} |")
    linhas += ["", f"**Total: {total:,} normas em Markdown.**".replace(",", "."), ""]
    with open(os.path.join(RAIZ, "COBERTURA.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
