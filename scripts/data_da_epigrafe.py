#!/usr/bin/env python3
"""A data da norma pela epígrafe, quando a ficha da fonte traz a da publicação.

As fichas do Amazonas, de Rondônia e de Mato Grosso dão muitas vezes a data do Diário Oficial: a Lei 5.509/2021 do Amazonas é "de 1.º de julho", e a
ficha diz 5 de julho. Este script põe a data da epígrafe em `data` e no título e guarda a da ficha em `data_da_ficha`, que é a que o coletor compara
com o índice. Só mexe quando o texto não vem de OCR, a epígrafe tem o número da norma e a data dela é de 1 a 15 dias antes da outra.

Com --pelo-fecho a prova é outra, e serve a qualquer fonte: a data da epígrafe tem de ser também a do fecho ("Palácio Paiaguás, em Cuiabá, 26 de junho
de 2013"), e a da ficha não pode estar em nenhum fecho. Só vale dentro do mesmo ano: em janeiro é comum a própria lei errar o ano nas duas datas.
Também não vale em texto de OCR, nem quando a data nova sai da ordem das normas de número vizinho e a da ficha não sai: aí o erro é da transcrição.

    git -c core.quotepath=off ls-files 'estaduais/AM/*.md' | python3 -I scripts/data_da_epigrafe.py [--pelo-fecho] [--gravar]
"""
import argparse
import collections
import datetime as dt
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import juntar_letras  # noqa: E402

MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
MAIOR_INTERVALO = 15


FECHO = re.compile(r"(?im)^\W{0,4}(?:pal[áa]cio|pa[çc]o|sala|gabinete|assembl[ée]ia|c[âa]mara|prefeitura|governo|em |aos |[a-zà-ú]+(?: [a-zà-ú]+){0,3}, )[^\n]{0,200}")
POR_EXTENSO = re.compile(rf"(?i)(\d{{1,2}})\s?[º°ªo.]{{0,2}}\s*de\s*({'|'.join(MESES)}|marco)\s*(?:de|do ano de)\s*(\d\.?\d{{3}})(?!\d)")


def datas_do_fecho(corpo):
    """As datas ISO das linhas com cara de fecho, depois do começo do texto."""
    datas = set()
    for linha in FECHO.findall(re.sub(r"[*_~\\]+", "", corpo)[400:]):
        for dia, mes, ano in POR_EXTENSO.findall(linha):
            datas.add(f"{int(ano.replace('.', '')):04d}-{MESES.index(mes.lower().replace('marco', 'março')) + 1:02d}-{int(dia):02d}")
    return datas


def data_pelo_fecho(data, corpo, numero):
    """A data da epígrafe, se o fecho diz a mesma e nenhum diz a da ficha; senão, None."""
    epigrafe = None if "Texto obtido por OCR" in corpo[:1500] else data_da_epigrafe(corpo, numero)
    if not epigrafe or not re.fullmatch(r"\d{4}-\d\d-\d\d", data or "") or epigrafe == data or epigrafe[:4] != data[:4]:
        return None
    fecho = datas_do_fecho(corpo)
    return epigrafe if epigrafe in fecho and data not in fecho else None


def fora_de_ordem(numero, data, vizinhas):
    """Quantas vizinhas [(número, datas possíveis)] desmentem a data: número menor com data maior, ou o contrário."""
    return sum(all(x > data for x in datas) if n < numero else all(x < data for x in datas) for n, datas in vizinhas if n != numero)


def cabe_na_sequencia(numero, velha, nova, serie):
    """Se a data nova não piora a ordem entre as normas do mesmo tipo e ano com número a até 5 de distância."""
    vizinhas = [(n, datas) for n in range(numero - 5, numero + 6) for datas in serie.get(n, ())]
    return fora_de_ordem(numero, nova, vizinhas) <= fora_de_ordem(numero, velha, vizinhas)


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


def arquivo_corrigido(texto, regra=data_da_norma):
    """O arquivo com a data da epígrafe, ou None, se não há o que mudar."""
    fim = texto.find("\n---\n", 4)
    if fim < 0 or "\ndata_da_ficha:" in texto[:fim]:
        return None
    cabecalho, corpo = texto[:fim], texto[fim + 5:]
    campo = {k: re.search(rf'(?m)^{k}: "?([^"\n]*)', cabecalho) for k in ("titulo", "numero", "data")}
    if not all(campo.values()):
        return None
    titulo, velha = campo["titulo"][1], campo["data"][1]
    nova = regra(velha, corpo, campo["numero"][1])
    # "Lei Ordinária nº 10/1950" só traz o ano, que não muda
    titulo_novo = nova and (titulo_com_a_data(titulo, velha, nova) or (titulo if regra is data_pelo_fecho and titulo.endswith("/" + nova[:4]) else None))
    if not titulo_novo or not corpo.lstrip("\n").startswith("# " + titulo + "\n"):
        return None
    cabecalho = cabecalho.replace(titulo, titulo_novo, 1)
    cabecalho = re.sub(rf'(?m)^data: ("?){velha}"?$', lambda m: f"data: {m[1]}{nova}{m[1]}\ndata_da_ficha: {m[1]}{velha}{m[1]}", cabecalho, count=1)
    return cabecalho + "\n---\n" + corpo.replace("# " + titulo, "# " + titulo_novo, 1)


def data_e_numero(texto):
    """(data, número inteiro) do cabeçalho, ou None."""
    cabecalho = texto[:max(texto.find("\n---\n", 4), 0)]
    data, numero = re.search(r'(?m)^data: "?(\d{4}-\d\d-\d\d)', cabecalho), re.search(r'(?m)^numero: "?([\d.]+)"?$', cabecalho)
    return (data[1], int(numero[1].replace(".", "") or 0)) if data and numero else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava os arquivos (sem isto, só lista)")
    ap.add_argument("--pelo-fecho", action="store_true", help="aceita a data da epígrafe quando o fecho a confirma")
    args = ap.parse_args(argv)
    contagem, hashes, mudam = collections.Counter(), {}, []
    series = collections.defaultdict(lambda: collections.defaultdict(list))
    for caminho in (Path(x.rstrip("\n")) for x in sys.stdin):
        texto = caminho.read_text(encoding="utf-8")
        novo = arquivo_corrigido(texto, data_pelo_fecho if args.pelo_fecho else data_da_norma)
        velha, nova, numero = data_e_numero(texto), data_e_numero(novo or texto), 0
        if args.pelo_fecho and velha:
            chave, numero = (*caminho.parts[:3], velha[0][:4]), velha[1]
            series[chave][numero].append({velha[0], nova[0]})
        if novo:
            mudam.append((caminho, texto, novo, chave if numero else None, numero, velha, nova))
    for caminho, texto, novo, chave, numero, velha, nova in mudam:
        if chave and not cabe_na_sequencia(numero, velha[0], nova[0], series[chave]):
            contagem["fora da sequência"] += 1
            continue
        contagem["/".join(caminho.parts[:2])] += 1
        hashes[hashlib.sha256(texto.encode()).hexdigest()] = hashlib.sha256(novo.encode()).hexdigest()
        print(caminho) if not args.gravar else caminho.write_text(novo, encoding="utf-8")
    if args.gravar and hashes:
        print(juntar_letras.atualizar_integridade(Path(__file__).resolve().parent.parent, hashes), "registros de integralidade atualizados")
    print(len(hashes), "normas", dict(contagem), file=sys.stderr)


if __name__ == "__main__":
    main()
