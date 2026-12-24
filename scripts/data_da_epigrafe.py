#!/usr/bin/env python3
"""A data da norma pela epígrafe, quando a ficha da fonte traz a da publicação.

As fichas do Amazonas, de Rondônia e de Mato Grosso dão muitas vezes a data do Diário Oficial: a Lei 5.509/2021 do Amazonas é "de 1.º de julho", e a
ficha diz 5 de julho. Este script põe a data da epígrafe em `data` e no título e guarda a da ficha em `data_da_ficha`, que é a que o coletor compara
com o índice. Só mexe quando o texto não vem de OCR, a epígrafe tem o número da norma e a data dela é de 1 a 15 dias antes da outra. Se é a data da
ficha que está no fecho, e a da epígrafe não, quem erra é a epígrafe: o Decreto 48.012/2011 do RS diz "1 de maio" no alto e "11 de maio" no fim.

Com --pelo-fecho a prova é outra, e serve a qualquer fonte: a data da epígrafe tem de ser também a do fecho ("Palácio Paiaguás, em Cuiabá, 26 de junho
de 2013"), e a da ficha não pode estar em nenhum fecho. Só vale dentro do mesmo ano: em janeiro é comum a própria lei errar o ano nas duas datas.
Também não vale em texto de OCR, nem quando a data nova sai da ordem das normas de número vizinho e a da ficha não sai: aí o erro é da transcrição.

Com --sem-data cuida só das normas de `data` vazia, quase todas tiradas de diário municipal: põe a data da epígrafe ou, sem ela, a única do fecho, e diz
qual das duas em `data_obtida_de`. Ela tem de ser do ano da norma e de no máximo 60 dias antes da publicação, que vem de `data_publicacao` ou do rodapé
do texto ("DOE Nº 25.462, DE 02/04/1985"). Sem a publicação para conferir, só vale a data que está na epígrafe e no fecho. Texto com a epígrafe de outra norma,
ementa que traz outra data e epígrafe e fecho com datas diferentes deixam a norma sem data.

    git -c core.quotepath=off ls-files 'estaduais/AM/*.md' | python3 -I scripts/data_da_epigrafe.py [--pelo-fecho | --sem-data] [--gravar]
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
DIAS = {d: i for i, d in enumerate("um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove vinte".split(), 1)}
DIAS.update({f"vinte e {d}": 20 + i for d, i in list(DIAS.items())[:9]}, primeiro=1, tres=3, catorze=14, trinta=30, **{"vinte e tres": 23, "trinta e um": 31})
MAIOR_INTERVALO = 15
MAIOR_ESPERA = 60  # dias entre a assinatura e o diário


FECHO = re.compile(r"(?im)^\W{0,4}(?:pal[áa]cio|pa[çc]o|sala|gabinete|assembl[ée]ia|c[âa]mara|prefeitura|governo|em |aos |[a-zà-ú]+(?: [a-zà-ú]+){0,3}, )[^\n]{0,200}")
POR_EXTENSO = re.compile(rf"(?i)(\d{{1,2}})\s?[º°ªo.]{{0,2}}\s*de\s*({'|'.join(MESES)}|marco)\s*(?:de|do ano de)\s*(\d\.?\d{{3}})(?!\d)")


# o que vem antes da data quando ela é de outra coisa: "a contar de 1º de janeiro", "Lei nº 10, de", "publicado em"
NAO_E_FECHO = re.compile(r"(?i)\d|\b(?:lei|decreto|portaria|resolu\w+|publica\w*|registr\w*|afixad\w*|partir|contar|até|desde|dia|ocorrid\w*|falecid\w*|vig\w+|"
                         r"efeitos?|retroa\w*|data|assinad\w*|celebrad\w*|firmad\w*|homologad\w*|aprovad\w*|sess[ãa]o|reuni[ãa]o|nascid\w*|prazo|per[íi]odo|e|a|de)\s*$"
                         r"|\b(?:contar|partir|publica\w*|lei n|decreto n)")


def datas_do_fecho(corpo):
    """As datas ISO das linhas com cara de fecho, depois do começo do texto."""
    datas = set()
    for linha in FECHO.findall(re.sub(r"[*_~\\]+", "", corpo)[400:]):
        for dia, mes, ano in POR_EXTENSO.findall(linha):
            datas.add(f"{int(ano.replace('.', '')):04d}-{MESES.index(mes.lower().replace('marco', 'março')) + 1:02d}-{int(dia):02d}")
    return datas


RODAPE_DO_DIARIO = re.compile(rf"(?im)^\W*D\.?O\.?E\.?\s*N[º°o.]*\s*[\d.]+(?:-?[A-Z])?\s*,?\s*de\s*(?:(\d\d?)/(\d\d?)/(\d{{4}})|(\d\d?)[º°]?\s+de\s+({'|'.join(MESES)})\s+de\s+(\d{{4}}))\W*$")


def datas_do_fecho_isolado(corpo):
    """As datas das linhas que são só lugar e data: "Gabinete do Prefeito de Goiana, 09 de março de 2026." """
    datas = set()
    for linha in re.sub(r"[*_~\\]+", "", corpo)[200:].split("\n"):
        m = POR_EXTENSO.search(linha) if len(linha) <= 160 else None
        if m and not re.search(r"\w", linha[m.end():]) and FECHO.match(linha) and not NAO_E_FECHO.search(linha[:m.start()]):
            datas |= {f"{int(m[3].replace('.', '')):04d}-{MESES.index(m[2].lower().replace('marco', 'março')) + 1:02d}-{int(m[1]):02d}"}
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
    dias = "|".join(sorted(DIAS, key=len, reverse=True))
    m = re.search(rf"(?i)(?:^|\n)\W{{0,4}}(?:LEI|DECRETO|RESOLU[ÇC][ÃA]O|EMENDA)\b[^\n\d]{{0,40}}?0*{numero}(?!\d)(?:\s?/\s?\d{{4}}(?!\d))?[^\n\d]{{0,12}}?"
                  rf"(?:(?:(\d{{1,2}})\s?[º°ªo.]{{0,2}}|\b({dias}))\s*de\s*({meses}|marco)\s*de\s*(\d\.?\d{{3}})|(\d\d?)/(\d\d?)/(\d{{4}}))(?!\d)", alto)
    if not m:
        return None
    try:
        if m[5]:  # "DECRETO Nº 3831/2026, DE 25/03/2026"
            return dt.date(int(m[7]), int(m[6]), int(m[5])).isoformat()
        mes = MESES.index(m[3].lower().replace("marco", "março")) + 1
        return dt.date(int(m[4].replace(".", "")), mes, int(m[1] or DIAS[m[2].lower()])).isoformat()
    except ValueError:
        return None


def epigrafe_de_outra(corpo, numero):
    """Se a primeira epígrafe do texto tem outro número: a fonte pôs ali o texto de outra norma, como o da Lei 5.809/1994 do Pará na ficha da 5.810."""
    alto = re.sub(r"[*_~\\]+", "", re.sub(r"\A\s*# [^\n]*\n", "", corpo)[:3000])
    m = re.search(r"(?m)^\W{0,4}(?:LEI|DECRETO|RESOLUÇÃO|EMENDA)\b[^\n\d]{0,40}?(\d(?:[\d.]*\d)?)", alto)
    return bool(m) and re.sub(r"\D", "", m[1]).lstrip("0") != re.sub(r"\D", "", str(numero or "")).lstrip("0")


def data_da_norma(data, corpo, numero):
    """A data da epígrafe, se ela for de poucos dias antes de `data`, a da ficha; senão, None."""
    if "Texto obtido por OCR" in corpo[:1500] or not re.fullmatch(r"\d{4}-\d\d-\d\d", data or ""):
        return None
    epigrafe = data_da_epigrafe(corpo, numero)
    if not epigrafe:
        return None
    fecho = datas_do_fecho(corpo)
    if data in fecho and epigrafe not in fecho:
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
    # a data já conferida com o fecho ou com a retificação vence a da epígrafe
    if re.search(rf'(?m)^observacao_fonte: .*A fonte dá a data [^;"]*;[^"]*{velha}', cabecalho):
        return None
    nova = regra(velha, corpo, campo["numero"][1])
    # "Lei Ordinária nº 10/1950" só traz o ano, que não muda
    titulo_novo = nova and (titulo_com_a_data(titulo, velha, nova) or (titulo if regra is data_pelo_fecho and titulo.endswith("/" + nova[:4]) else None))
    if not titulo_novo or not corpo.lstrip("\n").startswith("# " + titulo + "\n"):
        return None
    cabecalho = cabecalho.replace(titulo, titulo_novo, 1)
    cabecalho = re.sub(rf'(?m)^data: ("?){velha}"?$', lambda m: f"data: {m[1]}{nova}{m[1]}\ndata_da_ficha: {m[1]}{velha}{m[1]}", cabecalho, count=1)
    return cabecalho + "\n---\n" + corpo.replace("# " + titulo, "# " + titulo_novo, 1)


def publicacao_no_rodape(corpo):
    """A data do Diário Oficial que a fonte põe no fim do texto: "DOE Nº 25.462, DE 02/04/1985." """
    achadas = set()
    for m in RODAPE_DO_DIARIO.finditer(corpo[-1500:]):
        dia, mes = (m[1], int(m[2])) if m[2] else (m[4], MESES.index(m[5].lower()) + 1)
        try:
            achadas.add(dt.date(int(m[3] or m[6]), mes, int(dia)).isoformat())
        except ValueError:
            return None
    return achadas.pop() if len(achadas) == 1 else None


def data_que_falta(corpo, numero, ano, publicacao):
    """(data ISO, "epígrafe" ou "fecho") de uma norma sem data, ou None."""
    if "Texto obtido por OCR" in corpo[:1500] or epigrafe_de_outra(corpo, numero):
        return None
    epigrafe, fecho = data_da_epigrafe(corpo, numero), datas_do_fecho_isolado(corpo)
    if epigrafe and fecho and epigrafe not in fecho:
        return None
    data = epigrafe or (next(iter(fecho)) if len(fecho) == 1 else None)
    if not data or data[:4] != ano:
        return None
    try:
        dia = dt.date.fromisoformat(data)
    except ValueError:
        return None
    publicacao = publicacao or publicacao_no_rodape(corpo)
    if publicacao:
        if not 0 <= (dt.date.fromisoformat(publicacao) - dia).days <= MAIOR_ESPERA:
            return None
    elif not (epigrafe and fecho):
        return None
    return data, "epígrafe" if epigrafe else "fecho"


def arquivo_datado(texto):
    """O arquivo de `data` vazia com a data que o texto prova, ou None."""
    fim = texto.find("\n---\n", 4)
    cabecalho = texto[:max(fim, 0)]
    vazia = re.search(r'(?m)^data:[ \t]*(?:""|null)?[ \t]*$', cabecalho)
    campo = {k: re.search(rf'(?m)^{k}: "?([^"\n]*)', cabecalho) for k in ("numero", "ano", "data_publicacao", "ementa")}
    if not vazia or not campo["numero"] or not campo["ano"]:
        return None
    publicacao = campo["data_publicacao"] and re.fullmatch(r"\d{4}-\d\d-\d\d", campo["data_publicacao"][1])
    achada = data_que_falta(texto[fim + 5:], campo["numero"][1], campo["ano"][1], publicacao and publicacao[0])
    if achada and campo["ementa"] and data_da_epigrafe(campo["ementa"][1], campo["numero"][1]) not in (None, achada[0]):
        return None  # a ficha traz a epígrafe com outra data
    return achada and f'{texto[:vazia.start()]}data: {achada[0]}\ndata_obtida_de: "{achada[1]}"{texto[vazia.end():]}'


def data_e_numero(texto):
    """(data, número inteiro) do cabeçalho, ou None."""
    cabecalho = texto[:max(texto.find("\n---\n", 4), 0)]
    data, numero = re.search(r'(?m)^data: "?(\d{4}-\d\d-\d\d)', cabecalho), re.search(r'(?m)^numero: "?([\d.]+)"?$', cabecalho)
    return (data[1], int(numero[1].replace(".", "") or 0)) if data and numero else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava os arquivos (sem isto, só lista)")
    ap.add_argument("--pelo-fecho", action="store_true", help="aceita a data da epígrafe quando o fecho a confirma")
    ap.add_argument("--sem-data", action="store_true", help="só as normas de data vazia: a data que a epígrafe ou o fecho provam")
    args = ap.parse_args(argv)
    contagem, hashes, mudam = collections.Counter(), {}, []
    series = collections.defaultdict(lambda: collections.defaultdict(list))
    for caminho in (Path(x.rstrip("\n")) for x in sys.stdin):
        texto = caminho.read_text(encoding="utf-8")
        novo = arquivo_datado(texto) if args.sem_data else arquivo_corrigido(texto, data_pelo_fecho if args.pelo_fecho else data_da_norma)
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
