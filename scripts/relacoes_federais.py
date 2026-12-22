#!/usr/bin/env python3
"""Relações entre normas federais: o que cada uma revoga, altera, acrescenta, regulamenta e menciona.

`exportar` transforma o que coletar_relacoes_federais.py leu da base do Senado (federal/_fonte/relacoes/, fora do git) no arquivo versionado
federal/_relacoes/<pasta>/<década>.jsonl, uma linha por norma que age:

  {"norma": "leis-ordinarias/1999/lei-9876-1999-11-26",
   "altera": {"leis-ordinarias/1991/lei-8213-1991-07-24": ["Art. 29, § 5", "Art. 55"]}, "revoga": {...}, ...,
   "assuntos": ["Previdência Social"], "sem_vigor": true}

Os caminhos são os do acervo, sem "federal/" e ".md". O dispositivo vai como a base o escreve; a lista vazia é a relação com a norma
inteira, e "" no começo da lista de "revoga" diz que a base dá as duas coisas: a revogação da norma e a dos dispositivos.
"converte" liga a lei à medida provisória que lhe deu origem (ver `conversoes`): a base chama isso de alteração.
O site traduz o dispositivo para a citação usual (`ler_dispositivo`, em catalogo_site.py).

    python3 -I scripts/relacoes_federais.py --brutos federal/_fonte/relacoes
"""
import argparse
import collections
import datetime as dt
import glob
import json
import os
import re
import sys

RELACOES = ("revoga", "altera", "acrescenta", "regulamenta", "retifica", "consolida", "sucede", "menciona", "converte")


def reunir(linhas, caminho_de):
    """{norma que age: registro} a partir das linhas do coletor. `caminho_de` leva a URN sem prefixo ao caminho no acervo. A relação que a base
    só dá do lado de quem a sofre ("para") entra no registro de quem age."""
    normas = collections.defaultdict(lambda: {r: collections.defaultdict(list) for r in RELACOES})
    extras, sem_caminho, inteiras = {}, collections.Counter(), set()

    def ligar(quem, relacao, alvo, dispositivo):
        lista = normas[quem][relacao][alvo]
        if not dispositivo:
            inteiras.add((quem, relacao, alvo))
        elif dispositivo not in lista:
            lista.append(dispositivo)

    for x in linhas:
        eu = caminho_de.get(x["urn"])
        if not eu:
            sem_caminho[x["urn"]] += 1
            continue
        extras[eu] = {**({"assuntos": sorted(set(x["assuntos"]))} if x.get("assuntos") else {}),
                      **({"sem_vigor": True} if "NotInForce" in (x.get("forca") or ()) else {})}
        for lado in ("de", "para"):
            for relacao, itens in (x.get(lado) or {}).items():
                for urn, dispositivo in itens:
                    outro = caminho_de.get(urn)
                    if relacao not in RELACOES or not outro or outro == eu:
                        sem_caminho[urn] += not outro
                        continue
                    ligar(*((eu, relacao, outro) if lado == "de" else (outro, relacao, eu)), dispositivo)
    saida = {}
    for eu in sorted(set(extras) | set(normas)):
        reg = {"norma": eu}
        for relacao in RELACOES:
            if eu in normas and normas[eu][relacao]:
                reg[relacao] = {alvo: [""] * (relacao == "revoga" and bool(lista) and (eu, relacao, alvo) in inteiras) + lista
                                for alvo, lista in sorted(normas[eu][relacao].items())}
        reg.update(extras.get(eu, {}))
        if len(reg) > 1:
            saida[eu] = reg
    return saida, sem_caminho


ADOTOU = re.compile(r"adotou\s+a\s+Medida\s+Provis[óo]ria\s+n?[ºo°.\s]*(\d[\d.]*(?:\s*-\s*\d+)?)", re.I)
MPS = "medidas-provisorias/"


def dia_de(caminho):
    return dt.date.fromisoformat(caminho[-10:])


def conversoes(normas, mps, texto_de):
    """Troca por "converte" a relação da lei com a medida provisória de que ela veio. A base a dá como alteração da medida provisória inteira,
    e uma lei só tem uma assim. Nas poucas que a base não liga, vale o texto da lei promulgada pelo Congresso ("o Presidente da República
    adotou a Medida Provisória nº ..."); havendo as duas coisas, a base acerta mais: a Lei 11.469/2007 copiou o número da 11.468. As medidas
    em vigor em 11/09/2001 valem até hoje (EC 32): mudá-las não é convertê-las. `mps` são os caminhos das medidas provisórias, e `texto_de`
    dá o começo do texto de uma norma."""
    por_numero, origem = collections.defaultdict(list), {}
    for mp in mps:
        por_numero[mp.rsplit("/", 1)[1][len("mpv-"):-len("-2001-09-11")]].append(mp)

    def pode(lei, mp):
        dias = (dia_de(lei) - dia_de(mp)).days
        return 0 <= dias <= 250 and not dia_de(mp) <= dt.date(2001, 9, 11) < dia_de(lei)

    for lei, reg in normas.items():
        if not lei.startswith("leis-ordinarias/"):
            continue
        outras = {alvo for r in RELACOES if r != "altera" for alvo in reg.get(r, ())}
        candidatas = [a for a, disp in reg.get("altera", {}).items() if a.startswith(MPS) and not disp and a not in outras and pode(lei, a)]
        if len(candidatas) == 1:
            origem[lei] = candidatas[0]
            del reg["altera"][candidatas[0]]
            if not reg["altera"]:
                del reg["altera"]
    for lei in normas:
        if lei.startswith("leis-ordinarias/") and lei not in origem:
            diz = ADOTOU.search(re.sub(r"[*_\\]", "", texto_de(lei) or ""))
            certas = [mp for mp in por_numero[re.sub(r"[.\s]", "", diz[1])] if pode(lei, mp) and mp not in origem.values()] if diz else []
            if len(certas) == 1:
                origem[lei] = certas[0]
    for lei, mp in origem.items():
        normas[lei]["converte"] = {mp: []}
    return len(origem)


def arquivo_de(caminho):
    pasta, ano = caminho.split("/")[:2]
    return f"{pasta}/{ano[:3]}0.jsonl"


def exportar(brutos, destino, caminho_de, texto_de=lambda caminho: None):
    linhas = []
    for arq in sorted(glob.glob(os.path.join(brutos, "[A-Z]*.jsonl"))):
        with open(arq, encoding="utf-8") as f:
            linhas += [json.loads(l) for l in f if l.strip()]
    normas, sem_caminho = reunir(linhas, caminho_de)
    conversoes(normas, [c for c in caminho_de.values() if c.startswith(MPS)], texto_de)
    por_arquivo = collections.defaultdict(list)
    for caminho, reg in normas.items():
        por_arquivo[arquivo_de(caminho)].append(json.dumps(reg, ensure_ascii=False, separators=(",", ":")))
    for nome, registros in por_arquivo.items():
        alvo = os.path.join(destino, nome)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8") as f:
            f.write("".join(r + "\n" for r in registros))
    return len(linhas), normas, sem_caminho, len(por_arquivo)


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import baixar_federal as federal
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--brutos", default=os.path.join(federal.RAIZ, "_fonte", "relacoes"), help="saída de coletar_relacoes_federais.py")
    ap.add_argument("--destino", default=os.path.join(federal.RAIZ, "_relacoes"))
    a = ap.parse_args()
    caminho_de = {}
    for d in federal.carregar_indice(set()):
        info = federal.montar(d)
        caminho_de[info["urn"][len("urn:lex:br:"):]] = os.path.relpath(info["md"], federal.RAIZ).replace(os.sep, "/")[:-3]

    def texto_de(caminho):
        arq = os.path.join(federal.RAIZ, caminho + ".md")
        if not os.path.exists(arq):
            return None
        with open(arq, encoding="utf-8") as f:
            return f.read(8000)
    lidas, normas, sem_caminho, arquivos = exportar(a.brutos, a.destino, caminho_de, texto_de)
    conta = collections.Counter(r for reg in normas.values() for r in RELACOES for _alvo in reg.get(r, ()))
    print(f"{lidas} normas lidas; {len(normas)} com relação, assunto ou situação, em {arquivos} arquivos; relações: {dict(conta)}; "
          f"{sum(sem_caminho.values())} apontam para fora do índice: {sem_caminho.most_common(5)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
