#!/usr/bin/env python3
"""Baixa do Senado o texto da norma federal que o normas.leg.br não tem.

O normas.leg.br, de onde sai o resto da legislação federal, não traz os decretos do Poder Legislativo do Império, os Atos
Institucionais e Complementares nem as cartas e os alvarás da Corte. O índice do Senado tem a ficha deles, e a ficha aponta a
transcrição da publicação (`idBinario`), que a página pública https://legis.senado.leg.br/norma/ID/publicacao/BINARIO mostra.

Entra a norma do índice (`federal/_indice`, de scripts/indice_federal.py) que não está no acervo e tem transcrição. A epígrafe do
texto não pode ter número nem data diferentes dos do índice. A que não tem transcrição, ou que não passa nas conferências, vai para
`federal/_falhas_senado.jsonl`, com o motivo. A ficha e a página ficam em `federal/_fonte/senado-publicacoes/`. Retomável.

    python3 -I scripts/baixar_senado_publicacoes.py --tipos AIT,ACP,ACR,DPL-n,DPL-sn --ate 1978
"""
import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_federal as federal  # noqa: E402
from comum import yaml_str  # noqa: E402
from html2md import convert  # noqa: E402
from integridade_anexos_decreto import anexo_proprio_ausente  # noqa: E402
from integridade_html_federal import Visivel  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

PAGINA = "https://legis.senado.leg.br/norma/{}"
AVISO_DO_SENADO = "Este texto não substitui o original publicado no Diário Oficial."
MESES = {m: n for n, m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
MES_ANTIGO = {"settembro": "setembro", "septembro": "setembro", "outobro": "outubro", "octubro": "outubro", "marso": "marco", "dezenbro": "dezembro"}
ESPECIE = r"(?:decretos?|resolucao|lei|ato|carta|alvara|manifesto|proclamacao|portaria|regulamento|reclamacao|emenda)\b"
DATA = re.compile(r"\b(\d{1,2})\s*[ºo°.]?\s*de\s+([a-z]+)\s*,?\s*(?:de|do anno de)?\s*(1[789]\d\d)\b")
NUMERO = re.compile(r"\bn\s*[.ºo°]*\s*(\d[\d.]*)(?:\s*[-–]?\s*([a-z])\b(?=\s*[-–.,]))?")


def simples(texto):
    """Minúsculas, sem acento e sem as marcas do Markdown."""
    texto = re.sub(r"[*_~\\]+", "", texto).lower().replace("º", "o").replace("°", "o")
    return " ".join("".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c)).split())


def em_iso(dia, mes, ano):
    mes = MESES.get(MES_ANTIGO.get(mes, mes))
    return f"{ano}-{mes:02d}-{int(dia):02d}" if mes and 1 <= int(dia) <= 31 else None


def epigrafe(corpo):
    """(número ou None, data ISO ou None) da primeira linha do texto que começa pela espécie da norma, ou None, se não há essa linha."""
    for linha in [x for x in corpo.split("\n") if x.strip()][:6]:
        s = simples(linha)
        if not re.match(r"[^a-z\d]*" + ESPECIE, s):
            continue
        s = s[:200]
        numero, data = NUMERO.search(s), DATA.search(s)
        # "Ato nº 9, dispõe sobre o art. 8º do Ato Institucional de 9 de abril de 1964": a data longe do número é de outra norma
        if data and data.start() - (numero.end() if numero else 0) > (25 if numero else 45):
            data = None
        return numero and re.sub(r"\D", "", numero[1]) or None, data and em_iso(*data.groups())
    return None


def conferir(corpo, numero, data):
    """(o motivo de não gravar, a data errada da epígrafe). O texto sem epígrafe própria passa: a ficha do Senado é que aponta para ele.
    O que traz outra data na epígrafe só passa se o fecho traz a do índice, e não a da epígrafe."""
    achada = epigrafe(corpo)
    if not achada:
        return None, None
    esperado = re.sub(r"\D", "", numero or "")
    if esperado and achada[0] and achada[0] != esperado:
        return f"a epígrafe traz o número {achada[0]}, e o índice, {numero}", None
    if achada[1] and achada[1] != data:
        fim = {em_iso(*x) for x in DATA.findall(simples(corpo[len(corpo) // 2:][-2500:]))}
        if data in fim and achada[1] not in fim:
            return None, achada[1]
        return f"a epígrafe traz a data {achada[1]}, e o índice, {data}", None
    return None, None


def transcricoes(ficha):
    """As publicações com texto, na ordem em que saíram: [(tipo, idBinario, nome)]."""
    pubs = federal.como_lista((ficha.get("publicacoes") or {}).get("publicacao"))
    com_texto = [p for p in pubs if p.get("temTexto") == "S" and p.get("idBinario")]
    return [(p.get("tipo") or "PUB", p["idBinario"], " ".join((p.get("dispositivo") or p.get("fonte") or "").split()))
            for p in sorted(com_texto, key=lambda p: "-".join(reversed((p.get("data") or "").split("/"))))]


def transcricao(pagina):
    """O HTML da transcrição, sem a moldura do portal."""
    inicio = pagina.find(AVISO_DO_SENADO)
    if inicio < 0:
        raise ValueError("a página não traz a transcrição")
    trecho = pagina[inicio + len(AVISO_DO_SENADO):]
    abre, fecha = re.search(r"<body\b[^>]*>", trecho, re.I), re.search(r"</body\s*>", trecho, re.I)
    if not abre or not fecha or fecha.start() < abre.end():
        raise ValueError("a página não traz a transcrição")
    return trecho[abre.end():fecha.start()]


def sem_o_anexo(pagina):
    """Se o texto do decreto manda ver um anexo que a transcrição não traz."""
    trecho, visivel = federal.IMAGEM.sub("", transcricao(pagina)), Visivel()
    visivel.feed(trecho)
    return bool(anexo_proprio_ausente(convert(trecho), visivel))


def corpo_da_pagina(pagina):
    """(Markdown da transcrição, número de imagens nela)."""
    trecho = transcricao(pagina)
    imagens = federal.IMAGEM.findall(trecho)
    return convert(federal.IMAGEM.sub("", trecho)).strip(), len(imagens)


def documento(d, info, ficha, textos, imagens=0):
    """O arquivo da norma. `textos` é [(tipo, nome da publicação, Markdown)]: a primeira é a norma, e as outras vêm depois dela."""
    corpo = textos[0][2]
    if len(re.sub(r"\W", "", corpo)) < 40:
        raise ValueError("transcrição vazia")
    motivo, data_na_epigrafe = conferir(corpo, federal.numero_oficial(d), info["data"])
    if motivo:
        raise ValueError(motivo)
    titulo = re.sub(r"\s+", " ", d["normaNome"]).strip()
    cab = ["---", f"titulo: {yaml_str(titulo)}", f"tipo: {yaml_str(info['nome'])}", f"numero: {yaml_str(federal.numero_oficial(d))}",
           f"data: {info['data']}", f"ementa: {yaml_str((d.get('ementa') or '').strip())}", "revogada: null",
           f"versao_texto: {yaml_str('republicação integral' if textos[0][0] == 'REP' else 'original')}"]
    if d.get("data_na_fonte"):
        cab.append("observacao_fonte: " + yaml_str(f"A base do Senado data a norma de {d['data_na_fonte']}; a data daqui é a da epígrafe e do fecho."))
    if data_na_epigrafe:
        cab.append(f"data_na_epigrafe_da_fonte: {yaml_str(data_na_epigrafe)}")
    if textos[0][1]:
        cab.append(f"publicacao: {yaml_str(textos[0][1])}")
    if textos[1:]:
        cab.append("publicacoes_posteriores: " + yaml_str("; ".join(nome for _, nome, _ in textos[1:])))
    if imagens:
        cab.append("imagens_nao_transcritas: " + yaml_str(f"{imagens} {'imagem' if imagens == 1 else 'imagens'} na página da fonte, sem transcrição neste arquivo"))
    cab += [f"fonte: {yaml_str(PAGINA.format(d['id']))}", f"id_senado: {yaml_str(d['id'])}", f"baixado_em: {dt.date.today().isoformat()}", "---", ""]
    partes = [corpo] + [f"## {nome or 'Publicação posterior'}\n\n{texto}" for _, nome, texto in textos[1:]]
    return "\n".join(cab) + f"# {titulo}\n\n" + "\n\n".join(partes) + "\n"


def ler(rede, url, nome):
    """O conteúdo de `url`, que fica guardado em `nome`.gz na pasta das fontes."""
    fonte = os.path.join(federal.RAIZ, "_fonte", "senado-publicacoes", nome + ".gz")
    if os.path.exists(fonte):
        with gzip.open(fonte, "rb") as f:
            return f.read()
    status, bruto, _ = rede.get(url, timeout=90)
    if status != 200 or not bruto:
        raise ValueError(f"HTTP {status} em {url}")
    os.makedirs(os.path.dirname(fonte), exist_ok=True)
    with gzip.open(fonte + ".tmp", "wb") as f:
        f.write(bruto)
    os.replace(fonte + ".tmp", fonte)
    return bruto


def baixar(rede, d, info):
    ficha = json.loads(ler(rede, federal.API_SENADO.format(d["id"]), info["slug"] + ".ficha.json"))
    ficha = federal.como_lista(ficha["DetalheDocumento"]["documentos"]["documento"])[0]
    pubs = transcricoes(ficha)
    # a norma é a republicação integral mais nova ou, sem ela, a publicação original
    inteiras = [p for p in pubs if p[0] == "REP"][-1:] or [p for p in pubs if p[0] == "PUB"][:1]
    if not inteiras:
        raise ValueError("o Senado só tem a ficha, sem a transcrição" if not pubs else "o Senado só transcreve " + "; ".join(p[2] for p in pubs))
    textos, imagens = [], 0
    for tipo, binario, nome in inteiras + [p for p in pubs[pubs.index(inteiras[0]) + 1:] if p[0] != "PUB"]:
        pagina = ler(rede, PAGINA.format(d["id"]) + "/publicacao/" + str(binario), f"{info['slug']}.{binario}.html").decode("utf-8")
        if d["tipo"].startswith(("DEC", "DPL")) and tipo in ("PUB", "REP") and sem_o_anexo(pagina):
            raise ValueError("a transcrição não traz o anexo do decreto")
        texto, n = corpo_da_pagina(pagina)
        imagens += n
        textos.append((tipo, nome, texto))
    texto = documento(d, info, ficha, textos, imagens)
    os.makedirs(os.path.dirname(info["md"]), exist_ok=True)
    with open(info["md"] + ".tmp", "w", encoding="utf-8") as f:
        f.write(texto)
    os.replace(info["md"] + ".tmp", info["md"])
    if imagens:
        federal.anotar_pendente(federal.VISUAL_PENDENTE, info["md"], {"norma": d["norma"], "urn": info["urn"], "url": PAGINA.format(d["id"]), "imagens": imagens,
                                                                     "sha256_html": hashlib.sha256(pagina.encode()).hexdigest()})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tipos", required=True, help="tipos do Senado (AIT, DPL-n, DEC-sn...)")
    ap.add_argument("--de", type=int, default=1808)
    ap.add_argument("--ate", type=int, default=dt.date.today().year)
    ap.add_argument("--amostra", default="", help="lista de normas do Senado (AIT-5-1968-12-13,...)")
    ap.add_argument("--sem-texto-no-normas", action="store_true", help="só as que federal/_falhas.jsonl dá como sem nenhum texto no normas.leg.br")
    ap.add_argument("--rps", type=float, default=1.5)
    ap.add_argument("--limite", type=int, default=0)
    a = ap.parse_args()
    if not 0 < a.rps <= 3:
        ap.error("rps deve estar entre 0 e 3")
    amostra = set(filter(None, a.amostra.split(",")))
    if a.sem_texto_no_normas:
        with open(os.path.join(federal.RAIZ, "_falhas.jsonl"), encoding="utf-8") as f:
            registros = [json.loads(x) for x in f if x.strip()]
        amostra = {r["norma"] for r in registros if r.get("norma") and r.get("status") == "sem_texto" and not r.get("motivo") and not r.get("url")}
    falhas = os.path.join(federal.RAIZ, "_falhas_senado.jsonl")
    vistas = set()
    if os.path.exists(falhas):
        with open(falhas, encoding="utf-8") as f:
            vistas = {json.loads(x)["norma"] for x in f if x.strip()}
    alvos = [(d, federal.montar(d)) for d in federal.carregar_indice(a.tipos)]
    alvos = [(d, i) for d, i in alvos if not os.path.exists(i["md"]) and
             (d["norma"] in amostra if amostra else a.de <= int(i["data"][:4]) <= a.ate and d["norma"] not in vistas)]
    alvos.sort(key=lambda x: x[1]["data"])
    alvos = alvos[:a.limite or None]
    rede, cont, seguidas = RedeConformeRobots(a.rps), {"ok": 0, "sem_texto": 0, "erro": 0}, 0
    for n, (d, info) in enumerate(alvos, 1):
        try:
            baixar(rede, d, info)
            cont["ok"] += 1
            seguidas = 0
        except ValueError as e:  # a fonte não tem o texto, ou ele não passou nas conferências
            cont["sem_texto"] += 1
            seguidas = seguidas + 1 if str(e).startswith("HTTP") else 0
            with open(falhas, "a", encoding="utf-8") as f:
                f.write(json.dumps({"id": d["id"], "norma": d["norma"], "url": PAGINA.format(d["id"]), "motivo": str(e)[:300]}, ensure_ascii=False) + "\n")
        except Exception as e:  # rede: fica para a próxima execução
            cont["erro"] += 1
            seguidas += 1
            print("erro", d["norma"], repr(e)[:200], flush=True)
        if n % 50 == 0:
            print(dt.datetime.now().strftime("%H:%M:%S"), f"{n}/{len(alvos)}", cont, flush=True)
        if seguidas >= 10:
            print("PAROU: dez falhas seguidas da fonte", flush=True)
            return 1
    if os.path.exists(falhas):  # a que entrou numa execução posterior sai da lista
        presentes = {d["norma"] for d in federal.carregar_indice(set()) if os.path.exists(federal.montar(d)["md"])}
        with open(falhas, encoding="utf-8") as f:
            restam = [x for x in f if x.strip() and json.loads(x)["norma"] not in presentes]
        with open(falhas, "w", encoding="utf-8") as f:
            f.writelines(restam)
    federal.ordenar_pendentes()
    print("FIM", cont, "de", len(alvos), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
