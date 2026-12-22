#!/usr/bin/env python3
"""A data da norma pela epígrafe, quando a ficha da fonte traz a da publicação.

As fichas do Amazonas, de Rondônia e de Mato Grosso dão muitas vezes a data do Diário Oficial: a Lei 5.509/2021 do Amazonas é "de 1.º de julho", e a
ficha diz 5 de julho. Este script põe a data da epígrafe em `data` e no título e guarda a da ficha em `data_da_ficha`, que é a que o coletor compara
com o índice. Só mexe quando o texto não vem de OCR, a epígrafe tem o número da norma e a data dela é de 1 a 15 dias antes da outra.

    git ls-files 'estaduais/AM/*.md' | python3 -I scripts/data_da_epigrafe.py [--gravar]
"""
import argparse
import collections
import datetime as dt
import re
import sys
from pathlib import Path

MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
MAIOR_INTERVALO = 15


def data_da_epigrafe(corpo, numero):
    """A data ISO da epígrafe com o número da norma, no alto do texto, ou None."""
    digitos = re.sub(r"\D", "", str(numero or "")).lstrip("0")
    if not digitos:
        return None
    numero, meses = r"[.\s]?".join(digitos), "|".join(MESES)
    alto = re.sub(r"[*_~\\]+", "", re.sub(r"\A\s*# [^\n]*\n", "", corpo)[:3000])
    m = re.search(rf"(?i)(?:^|\n)\W{{0,4}}(?:LEI|DECRETO|RESOLU[ÇC][ÃA]O|EMENDA)\b[^\n\d]{{0,40}}?0*{numero}(?!\d)[^\n\d]{{0,12}}"
                  rf"(\d{{1,2}})\s?[º°ªo.]{{0,2}}\s*de\s*({meses}|marco)\s*de\s*(\d\.?\d{{3}})(?!\d)", alto)
    if not m:
        return None
    mes = MESES.index(m[2].lower().replace("marco", "março")) + 1
    try:
        return dt.date(int(m[3].replace(".", "")), mes, int(m[1])).isoformat()
    except ValueError:
        return None


def data_da_norma(data, corpo, numero):
    """A data da epígrafe, se ela for de poucos dias antes de `data`, a da ficha; senão, None."""
    if "Texto obtido por OCR" in corpo[:1500] or not re.fullmatch(r"\d{4}-\d\d-\d\d", data or ""):
        return None
    epigrafe = data_da_epigrafe(corpo, numero)
    if not epigrafe:
        return None
    dias = (dt.date.fromisoformat(data) - dt.date.fromisoformat(epigrafe)).days
    return epigrafe if 1 <= dias <= MAIOR_INTERVALO else None


def titulo_com_a_data(titulo, velha, nova):
    """O título com a data nova, nas duas grafias das fontes: "05 de julho de 2021" e "05/07/2021"; None, se a velha não está nele."""
    for grafia in (lambda d: f"{d[8:]} de {MESES[int(d[5:7]) - 1]} de {d[:4]}", lambda d: f"{int(d[8:])} de {MESES[int(d[5:7]) - 1]} de {d[:4]}",
                   lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"):
        achado = re.search(rf"(?i)(?<!\d){re.escape(grafia(velha))}", titulo)
        if achado:
            return titulo[:achado.start()] + grafia(nova) + titulo[achado.end():]
    return None


def corrigir(titulo, meta, corpo):
    """(título, campos) de uma norma recém-coletada; `meta` é a lista [(campo, valor)] do coletor."""
    campos = dict(meta)
    nova = data_da_norma(campos.get("data"), corpo, campos.get("numero"))
    titulo_novo = nova and titulo_com_a_data(titulo, campos["data"], nova)
    if not titulo_novo:
        return titulo, meta
    trocado = {"titulo": titulo_novo, "data": nova}
    saida = []
    for campo, valor in meta:
        saida.append((campo, trocado.get(campo, valor)))
        if campo == "data":
            saida.append(("data_da_ficha", campos["data"]))
    return titulo_novo, saida


def arquivo_corrigido(texto):
    """O arquivo com a data da epígrafe, ou None, se não há o que mudar."""
    fim = texto.find("\n---\n", 4)
    if fim < 0 or "\ndata_da_ficha:" in texto[:fim]:
        return None
    cabecalho, corpo = texto[:fim], texto[fim + 5:]
    campo = {k: re.search(rf'(?m)^{k}: "?([^"\n]*)', cabecalho) for k in ("titulo", "numero", "data")}
    if not all(campo.values()):
        return None
    titulo, velha = campo["titulo"][1], campo["data"][1]
    nova = data_da_norma(velha, corpo, campo["numero"][1])
    titulo_novo = nova and titulo_com_a_data(titulo, velha, nova)
    if not titulo_novo or not corpo.lstrip("\n").startswith("# " + titulo + "\n"):
        return None
    cabecalho = cabecalho.replace(titulo, titulo_novo, 1)
    cabecalho = re.sub(rf'(?m)^data: ("?){velha}"?$', lambda m: f"data: {m[1]}{nova}{m[1]}\ndata_da_ficha: {m[1]}{velha}{m[1]}", cabecalho, count=1)
    return cabecalho + "\n---\n" + corpo.replace("# " + titulo, "# " + titulo_novo, 1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava os arquivos (sem isto, só lista)")
    args = ap.parse_args(argv)
    contagem = collections.Counter()
    for caminho in (Path(x.rstrip("\n")) for x in sys.stdin):
        novo = arquivo_corrigido(caminho.read_text(encoding="utf-8"))
        if novo:
            contagem["/".join(caminho.parts[:2])] += 1
            print(caminho) if not args.gravar else caminho.write_text(novo, encoding="utf-8")
    print(sum(contagem.values()), "normas", dict(contagem), file=sys.stderr)


if __name__ == "__main__":
    main()
