#!/usr/bin/env python3
"""Situação e relações das normas federais na base do Senado (normas.leg.br): quem revoga, altera, acrescenta ou regulamenta quem.

A base dá a relação na norma que age e, quando ela age sobre um dispositivo, diz qual ("Art. 11, § 5 de Lei nº 8.213 de 24/07/1991").
Quem sofre a mudança num artigo não a traz no próprio registro: para saber o que mudou uma lei é preciso ler todas as outras.

Cada norma do índice vira uma linha de <saida>/<tipo>.jsonl:
  norma, urn          identificação no índice do Senado
  forca               legislationLegalForce ("NotInForce" ou nada)
  de                  {relação: [[urn, dispositivo ou null], ...]}, o que ela faz com as outras (RELACOES)
  para                a mesma coisa no sentido inverso, só no nível da norma inteira
  termos, assuntos    indexação feita pelo Senado
  textos              [[nome, versão, data da publicação], ...] dos textos que a base tem
  sha256, em          hash da resposta e dia da leitura
A URN vai sem o começo comum ("urn:lex:br:"). A resposta sem a norma pedida e a falha de rede ficam em <saida>/_falhas.jsonl e são
pedidas de novo na próxima execução, que pula o que já está nos arquivos.

Uso: coletar_relacoes_federais.py [--tipos LEI,LCP] [--em-vigor] [--saida DIR] [--rps 4] [--limite N]
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_federal as federal  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

PREFIXO = "urn:lex:br:"
RELACOES = {"legislationRepeals": "revoga", "legislationAmends": "altera", "legislationCommences": "acrescenta",
            "legislationApplies": "regulamenta", "legislationCorrects": "retifica", "legislationConsolidates": "consolida",
            "legislationSucceeds": "sucede", "legislationForeseesChanges": "propoe", "mentions": "menciona"}
# "Art. 11, caput, Inciso 3  de Lei nº 8.213 de 24/07/1991" -> o dispositivo
DISPOSITIVO = re.compile(r"\s+d[eao]s?\s+(?:Lei|Decreto|Medida|Emenda|Constitui|Resolu|Ato|Consolida|C[óo]digo)\b")
# os textos das normas mais procuradas primeiro
ORDEM = ["LEI-n", "LCP", "LDL", "LCT", "EMC-n", "EMR", "MPV-ss", "MPV-cs", "MPV-n", "DEL", "DEL-mpv", "DEC-n", "DEC-sn", "DLG", "RSF", "RCN",
         "RRC", "LEI-sn", "DPL-n"]


def item(relacao):
    """[urn, dispositivo] de uma relação da base; None quando ela não aponta para uma norma."""
    m = re.search(r"[?&]urn=" + re.escape(PREFIXO) + r"([^!&\s]+)(!\S+)?", str(relacao.get("@id") or "")) if isinstance(relacao, dict) else None
    if not m:
        return None
    nome = " ".join(str(relacao.get("name") or "").split())
    return [m[1], (DISPOSITIVO.split(nome)[0] or None) if m[2] and nome else None]


def relacoes(registro):
    saida = {}
    for chave, valor in registro.items():
        if chave not in RELACOES and not (chave.startswith("legislation") and isinstance(valor, list)):
            continue
        itens = [i for i in map(item, federal.como_lista(valor)) if i]
        if itens:
            saida[RELACOES.get(chave, chave)] = itens
    return saida


def nomes(valor):
    return [x if isinstance(x, str) else x.get("name") for x in federal.como_lista(valor) if isinstance(x, str) or isinstance(x, dict) and x.get("name")]


def resumir(norma, urn, bruto):
    """A linha de uma norma, ou ValueError quando a resposta é de outra ou não traz registro."""
    meta = json.loads(bruto) if bruto.strip() else {}
    if meta.get("legislationIdentifier") != urn:
        raise ValueError(f"a base não respondeu com a norma pedida: {str(meta.get('legislationIdentifier'))[:120]}")
    linha = {"norma": norma, "urn": urn.removeprefix(PREFIXO) if hasattr(urn, "removeprefix") else urn[len(PREFIXO):],
             "forca": nomes(meta.get("legislationLegalForce")), "de": relacoes(meta), "para": relacoes(meta.get("@reverse") or {}),
             "termos": nomes(meta.get("keywords")), "assuntos": nomes(meta.get("about")),
             "textos": [[e.get("name"), e.get("version"), e.get("datePublished")] for e in federal.como_lista(meta.get("encoding"))],
             "sha256": hashlib.sha256(bruto).hexdigest(), "em": dt.date.today().isoformat()}
    return {k: v for k, v in linha.items() if v}


def lidas(saida):
    feitas = set()
    for arq in os.listdir(saida):
        if arq.endswith(".jsonl") and not arq.startswith("_"):
            with open(os.path.join(saida, arq), encoding="utf-8") as f:
                feitas.update(re.findall(r'(?m)^\{"norma": "([^"]+)"', f.read()))
    return feitas


def sem_vigor(md):
    try:
        with open(md, encoding="utf-8") as f:
            return "NotInForce" in f.read(6000).split("\n---\n", 1)[0]
    except OSError:
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tipos", default="", help="tipos do índice (LEI,LCP,DEC-n...); vazio lê todos")
    ap.add_argument("--em-vigor", action="store_true", help="deixa para depois as normas que o acervo já sabe estarem sem vigor")
    ap.add_argument("--saida", default=os.path.join(federal.RAIZ, "_fonte", "relacoes"))
    ap.add_argument("--rps", type=float, default=4)
    ap.add_argument("--limite", type=int, default=0)
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    feitas = lidas(a.saida)
    alvos = [d for d in federal.carregar_indice(a.tipos) if d["norma"] not in feitas]
    if a.em_vigor:
        alvos = [d for d in alvos if not sem_vigor(federal.montar(d)["md"])]
    alvos.sort(key=lambda d: federal.montar(d)["data"], reverse=True)
    alvos.sort(key=lambda d: ORDEM.index(d["tipo"]) if d["tipo"] in ORDEM else len(ORDEM))
    alvos = alvos[:a.limite or None]
    print(f"{len(feitas)} já lidas; {len(alvos)} a ler", flush=True)
    rede = RedeConformeRobots(a.rps)

    def ler(d):
        urn = federal.montar(d)["urn"]
        try:
            st, bruto, _ = rede.get(federal.API_NORMA.format(urllib.parse.quote(urn, safe=":;@!~$-.")), "application/json")
            if st != 200:
                raise ValueError(f"HTTP {st}")
            return d, resumir(d["norma"], urn, bruto), None
        except Exception as e:  # rede, resposta sem a norma
            return d, None, str(e)[:300]

    cont, arquivos = {"ok": 0, "erro": 0}, {}
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(alvos), 600):  # em blocos: a fila inteira na memória prenderia as respostas
            for d, linha, erro in ex.map(ler, alvos[i:i + 600]):
                nome = "_falhas" if erro else d["tipo"]
                if nome not in arquivos:
                    arquivos[nome] = open(os.path.join(a.saida, nome + ".jsonl"), "a", encoding="utf-8")
                arquivos[nome].write(json.dumps(linha or {"norma": d["norma"], "erro": erro, "em": dt.date.today().isoformat()}, ensure_ascii=False) + "\n")
                cont["erro" if erro else "ok"] += 1
            for f in arquivos.values():
                f.flush()
            print(dt.datetime.now().isoformat(timespec="seconds"), cont, "de", len(alvos), flush=True)
    for f in arquivos.values():
        f.close()
    print("FIM", cont, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
