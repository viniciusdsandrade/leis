"""Maranhão — GED da Assembleia Legislativa (arquivos.al.ma.leg.br:8443/ged/legislacao/{TIPO}_{numero}).

Não há índice público completo: percorre a numeração de cada tipo (os inexistentes dão 404).
Texto: PDF (OCR quando escaneado). Título, data e ementa saem do próprio texto: a data é a da epígrafe ou, quando ela não traz
data legível, a do fecho. Entre as leis, o GED serve também resolução legislativa, que vai para a pasta dela.

    python3 -I scripts/estados/ma.py [LEI_9992,EC_24]       coleta (tudo, ou só o que se pede)
    python3 -I scripts/estados/ma.py --datas [--aplica]     data e pasta dos atos publicados sem data
"""
import collections
import datetime as dt
import glob
import gzip
import json
import os
import threading
from pathlib import Path
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum import RAIZ_ESTADUAIS, Rede, caminhos, documento_para_md, executar, gravar  # noqa: E402
from datas import data_do_texto, mes_do_nome  # noqa: E402

UF = "MA"
B = "https://arquivos.al.ma.leg.br:8443/ged/legislacao"
# prefixo no GED -> (pasta, nome, maior número a tentar)
TIPOS = {
    "EC": ("emendas-constitucionais", "Emenda Constitucional", 150),
    "LC": ("leis-complementares", "Lei Complementar", 400),
    "LEI": ("leis-ordinarias", "Lei Ordinária", 13500),
}
RESOLUCAO = ("resolucoes", "Resolução Legislativa", "res")
EPIGRAFES = {"EC": r"EMENDA\s+(?:CONSTITUCIONAL|À\s+CONSTITUIÇÃO)(?:\s+ESTADUAL)?", "LC": r"LEI\s+COMPLEMENTAR",
             # há epígrafe que perdeu a primeira letra, e "LEI ORDINÁRIA"
             "LEI": r"L?EI(?:\s+ORDINÁRIA)?(?!\s+COMPLEMENTAR)"}
# a epígrafe destas é de outro número ou traz o ano ou o mês errado; a data é a do fecho, ou a que a numeração e a contagem da
# Independência indicam, sempre entre as das leis vizinhas
DATAS_CONFERIDAS = {
    "LEI_2119": "1961-03-03", "LEI_2664": "1966-07-04", "LEI_2673": "1966-08-11", "LEI_2744": "1967-07-04", "LEI_2985": "1969-09-30",
    "LEI_2986": "1969-09-30", "LEI_2992": "1969-10-23", "LEI_3036": "1970-05-29", "LEI_3037": "1970-05-29", "LEI_3072": "1970-09-01",
    "LEI_3077": "1970-10-12", "LEI_3287": "1972-10-20", "LEI_5150": "1991-07-18", "LEI_5154": "1991-07-18", "LEI_5156": "1991-07-18",
    "LEI_5631": "1993-01-22", "LEI_5664": "1993-04-26", "LEI_5942": "1994-05-30", "LEI_6923": "1997-06-05", "LEI_7393": "1999-06-30",
    "LC_013": "1991-10-25"}  # a epígrafe da LC 13 diz 12/01/1998; as leis que a citam, 25/10/1991
# "PALÁCIO DO GOVÊRNO DO ESTADO DO MARANHÃO, EM SÃO LUÍS, 12 DE AGÔSTO DE 1964, 142º DA INDEPENDÊNCIA"
FECHO = re.compile(r"(?:PLEN[ÁA]RIO|PAL[ÁA]CIO|AL[ÁA]CIO DO GOVERN)[^\n]{0,200}?\b(\d{1,2})[º°]?\s+DE\s+([A-ZÀ-Ý]{4,9})\s+DE\s+(\d{4})\b", re.I)
rede = Rede(rps=2, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})
bloqueado = threading.Event()


def data_do_fecho(plano):
    """A data do fecho do ato, se todos os fechos do fim do texto concordam."""
    datas = set()
    for dia, mes, ano in FECHO.findall(plano[-4000:]):
        try:
            datas.add(dt.date(int(ano), mes_do_nome(mes) or 0, int(dia)).isoformat())
        except ValueError:
            return ""
    return datas.pop() if len(datas) == 1 else ""


def cabecalho_proprio(corpo, prefixo, numero):
    """{pasta, tipo, sigla, data, ano, ementa, data_na_fonte} pela epígrafe do próprio ato, nunca por lei citada; None se não a acha."""
    plano = re.sub(r"[*\\#>]", "", corpo)
    flex = r"N[º°oO.\s]*0*" + r"\.?".join(str(numero)).replace(r"\.?", r"(?:\.\s?)?") + r"\b(?P<resto>[^\n]*)"
    (pasta, tipo, _), sigla = TIPOS[prefixo], prefixo.lower()
    cab = re.search(r"^" + EPIGRAFES[prefixo] + r"\s+" + flex, plano, re.I | re.M)
    if not cab and prefixo == "LEI":
        cab = re.search(r"^RESOLUÇÃO\s+LEGISLATIVA\s+" + flex, plano, re.I | re.M)
        pasta, tipo, sigla = RESOLUCAO
    if not cab:
        return None
    anos = re.findall(r"\b((?:18|19|20)\d{2})\b", cab["resto"])
    data, raw_data = data_do_texto(re.sub(r"^EI\b", "LEI", cab[0]), numero=numero, mes_aproximado=True) or "", ""
    if not data:
        fecho = data_do_fecho(plano)
        data = fecho if not anos or fecho[:4] in anos else ""
    candidato = re.search(r"(\d{1,2})[º°]?\s+DE\s+([A-Za-zÀ-ÿ]+)\s+DE\s+(\d{4})", cab["resto"], re.I)
    if candidato and not data and mes_do_nome(candidato[2]):
        raw_data = f"{candidato[3]}-{mes_do_nome(candidato[2]):02d}-{int(candidato[1]):02d}"
    ano = data[:4] or (anos[0] if anos else "sem-ano")
    na_linha = re.search(r"\b(?:18|19|20)\d{2}\b\W*([A-ZÀ-Ý].{14,})$", cab["resto"])
    ementa = " ".join(na_linha[1].split())[:600] if na_linha else ""
    for paragrafo in plano[cab.end():].split("\n\n"):
        paragrafo = " ".join(paragrafo.split()).lstrip(".,;:- ")
        if ementa and paragrafo[:1].islower() and ementa[-1] not in ".;:":  # a ementa segue no parágrafo de baixo
            ementa = f"{ementa} {paragrafo}"[:600]
            continue
        if ementa or re.match(r"Art\b|Artigo|Mand[oa]\b", paragrafo, re.I):
            break
        if len(paragrafo) > 20 and not re.match(r"(O|A) (GOVERNADOR|GOVERNADORA|PRESIDENTE|MESA)|(Faço|Fica|Fiz) saber|decretou", paragrafo, re.I):
            ementa = paragrafo[:600]
    return {"pasta": pasta, "tipo": tipo, "sigla": sigla, "data": data, "ano": ano, "ementa": ementa, "data_na_fonte": raw_data}


def titulo_do_ato(info, numero):
    data = info["data"]
    return f"{info['tipo']} nº {numero}" + (f", de {data[8:10]}/{data[5:7]}/{data[:4]}" if data else "")


def codigos(prefixo, maximo):
    """Os números como o GED os escreve no nome do arquivo, do maior para o menor. As emendas e as leis complementares até a 99
    têm três algarismos ("LC_014"), e o nome curto pode ser de outra lei: LC_1 é de 2003, e LC_001, de 1977."""
    saida = [str(n) for n in range(maximo, 0, -1)]
    return saida + [f"{n:03d}" for n in range(99, 0, -1)] if prefixo in ("EC", "LC") else saida


def processar(item):
    prefixo, codigo = item
    numero, pasta = int(codigo), TIPOS[prefixo][0]
    url = f"{B}/{prefixo}_{codigo}"
    cache = Path(RAIZ_ESTADUAIS) / UF / "_indice" / "ged" / f"{prefixo}_{codigo}.pdf.gz"
    cache.parent.mkdir(parents=True, exist_ok=True)
    anteriores = list((Path(RAIZ_ESTADUAIS) / UF / "_fonte" / pasta).glob(f"*/{prefixo.lower()}-{codigo}-*.html.gz"))
    if cache.exists():
        doc, ctype, st = gzip.decompress(cache.read_bytes()), "application/pdf", 200
    elif anteriores:
        doc, ctype, st = gzip.decompress(anteriores[0].read_bytes()), "application/pdf", 200
    else:
        if bloqueado.is_set():
            return "fonte_bloqueada", None
        st, doc, ctype = rede.get(url, timeout=90, tentativas=2)
    if st in (401, 403, 429):
        bloqueado.set()
    if st == 404:
        return "inexistente", None
    if st != 200 or not doc:
        return "sem_texto", {"norma": f"{prefixo}_{codigo}", "http": st}
    cache.write_bytes(gzip.compress(doc))
    corpo, motivo = documento_para_md(doc, url, ctype)
    if corpo is None:
        return "sem_texto", {"norma": f"{prefixo}_{codigo}", "url": url, "motivo": motivo}
    info = cabecalho_proprio(corpo, prefixo, numero)
    if info is None:
        return "sem_texto", {"norma": f"{prefixo}_{codigo}", "url": url, "motivo": "epígrafe própria não reconhecida"}
    if f"{prefixo}_{codigo}" in DATAS_CONFERIDAS:
        info["data"] = DATAS_CONFERIDAS[f"{prefixo}_{codigo}"]
        info["ano"] = info["data"][:4]
    data, ano, ementa = info["data"], info["ano"], info["ementa"]
    titulo = titulo_do_ato(info, numero)
    md, fonte = caminhos(UF, info["pasta"], ano, f"{info['sigla']}-{numero}-{ano}")
    if os.path.exists(md):
        return "pulado", None
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", info["tipo"]),
        ("numero", str(numero)),
        ("data", data),
        ("ementa", ementa),
        ("versao_texto", "PDF do GED da Assembleia Legislativa"),
        ("fonte", url),
    ]
    if info["data_na_fonte"]:
        meta.append(("data_na_fonte", info["data_na_fonte"]))
    gravar(md, fonte, doc, meta, f"# {titulo}\n\n{corpo}")
    return "ok", None


def conferir_datas(aplicar):
    """Data, título e pasta dos atos publicados sem data, ou com a de uma lei que o texto só cita."""
    conta, raiz = collections.Counter(), os.path.dirname(RAIZ_ESTADUAIS)
    for caminho in sorted(glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "[a-z]*", "*", "*.md"))):
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        cab, _, corpo = texto.partition("\n---\n")
        m = re.search(r'^fonte: ".*/legislacao/((EC|LC|LEI)_(\d+))"$', cab, re.M)
        if not m:
            continue
        titulo_antigo, gravada = json.loads(re.search(r"^titulo: (.*)$", cab, re.M)[1]), re.search(r"^data: (.*)$", cab, re.M)[1].strip('"')
        info = cabecalho_proprio(corpo.replace(f"# {titulo_antigo}\n", "", 1), m[2], int(m[3]))
        if info is None and m[1] not in DATAS_CONFERIDAS:
            conta["epígrafe de outro número"] += 1
            continue
        if info is None:
            info = {"pasta": TIPOS[m[2]][0], "tipo": TIPOS[m[2]][1], "sigla": m[2].lower(), "data": "", "ano": "", "ementa": ""}
        info["data"] = DATAS_CONFERIDAS.get(m[1], info["data"])
        info["ano"] = info["data"][:4] or info["ano"]
        titulo = titulo_do_ato(info, m[3])
        destino = os.path.join(RAIZ_ESTADUAIS, UF, info["pasta"], info["ano"], f"{info['sigla']}-{m[3]}-{info['ano']}.md")
        if not info["data"] or (info["data"], info["tipo"]) == (gravada, json.loads(re.search(r"^tipo: (.*)$", cab, re.M)[1])):
            conta["igual" if info["data"] else "sem data"] += 1
            continue
        conta["corrigida" if gravada else "preenchida"] += 1
        print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {gravada or 'sem data'} -> {info['data']}", flush=True)
        if destino != caminho and os.path.exists(destino):
            raise FileExistsError(destino)
        if not aplicar:
            continue
        for campo, valor in (("titulo", json.dumps(titulo, ensure_ascii=False)), ("tipo", json.dumps(info["tipo"], ensure_ascii=False)),
                             ("data", info["data"])):
            cab = re.sub(rf"^{campo}: .*$", lambda _, v=f"{campo}: {valor}": v, cab, count=1, flags=re.M)
        if info["ementa"]:
            cab = re.sub(r"^ementa: .*$", lambda _: "ementa: " + json.dumps(info["ementa"], ensure_ascii=False), cab, count=1, flags=re.M)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        os.replace(caminho, destino)
        with open(destino + ".tmp", "w", encoding="utf-8") as f:
            f.write(cab + "\n---\n" + corpo.replace(f"# {titulo_antigo}\n", f"# {titulo}\n", 1))
        os.replace(destino + ".tmp", destino)
    print(f"[{UF}]", dict(conta), flush=True)


if __name__ == "__main__":
    if "--datas" in sys.argv:
        conferir_datas(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens = [(p, n) for p, (_, _, maximo) in TIPOS.items() for n in codigos(p, maximo)]
    if len(sys.argv) > 1:
        itens = [tuple(x.split("_")) for x in sys.argv[1].split(",")]
    executar(UF, itens, processar, workers=3)
