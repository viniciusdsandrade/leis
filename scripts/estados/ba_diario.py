"""Bahia: as leis e os decretos numerados que faltam no acervo, pelo Diário Oficial do Estado (dool.egba.ba.gov.br).

O Diário não tem robots.txt e abre sem cadastro a versão em HTML, "apenas para consulta", das edições de 28/7/2015 em diante; as anteriores
só existem em PDF, que pede login, e ficam de fora. O sumário de cada edição traz as matérias em pastas, e a dos decretos dá o número no
título ("Dec16991"). O que falta sai dos saltos da numeração do acervo, e só se pedem os dias em torno deles.

    python3 -I scripts/estados/ba_diario.py --pasta PASTA --coletar            # sumários em PASTA/sumarios e matérias em PASTA/materias; retoma
    python3 -I scripts/estados/ba_diario.py --pasta PASTA                      # confere e conta o que está em PASTA
    python3 -I scripts/estados/ba_diario.py --pasta PASTA --gravar             # e grava as normas

A norma retida vai para `estaduais/BA/_falhas-diario.jsonl` com o motivo.
"""
import argparse
import collections
import datetime as dt
import difflib
import gzip
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bloco_do_pdf  # noqa: E402
import comum  # noqa: E402
import uso_privado  # noqa: E402
from pdf_texto_fiel import extrair_camada_textual, imagens_alem_de  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402
from tabela_enxuta import tabelas_enxutas  # noqa: E402

UF, B = "BA", "https://dool.egba.ba.gov.br"
COMECO = dt.date(2015, 7, 28)  # a edição mais antiga com a versão em HTML
TIPOS = {"leis-ordinarias": "Lei Ordinária", "leis-complementares": "Lei Complementar", "decretos": "Decreto"}
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
EPIGRAFE = re.compile(r"(?im)^(DECRETO|LEI COMPLEMENTAR|LEI)\s+(?:ESTADUAL\s+)?N[º°o.\s]*\s*(\d[\d.]*)\s*,?\s*(?:DE|EM)\s+(\d{1,2})\s*[º°o]?\s*DE\s+([A-ZÇa-zç]+)\s+(?:DE\s+)?(\d{4})\s*\.?\s*$")
EPIGRAFE_FALHA = re.compile(r"(?i)\A(?:[^\n]{0,40}\n\n)?(DECRETO|LEI COMPLEMENTAR|LEI)\s+N[º°o.\s]*\s*(\d{1,3}\.\d{3}|\d{1,5})\b[^\n]{0,60}\n")
FECHO = re.compile(r"(?im)^PAL[ÁA]CIO D[OA] GOVERNO[^\n]*?(\d{1,2})\s*[º°o]?\s*de\s+([a-zç]+)\s+de\s+(\d{4})")
PASTAS = {"LEI": "leis-ordinarias", "LEI COMPLEMENTAR": "leis-complementares", "DECRETO": "decretos"}
AMOSTRA = 50  # das normas que o acervo já tem, vem uma em cada tantas, para comparar os dois textos
SALTO_MAXIMO = 400  # acima disso a numeração recomeçou ou o número do cabeçalho está errado
rede = RedeConformeRobots(rps=0.2, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})


def limpo(trecho):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", trecho)).split())


def ler_sumario(pagina):
    """[(pastas, id da matéria, título)] do sumário de uma edição."""
    materias, pastas, nivel = [], {}, 0
    for m in re.finditer(r'(?s)<(/?)ul\b[^>]*>|<span class="folder"[^>]*>(.*?)</span>|<a\b([^>]*\blinkMateria\b[^>]*)>(.*?)</a>', pagina):
        if m[2] is not None:
            pastas[nivel] = limpo(m[2])
        elif m[3] is not None:
            id_ = re.search(r'data-materia-id="(\d+)"', m[3]) or re.search(r'identificador="(\d+)"', m[3])
            if id_:
                materias.append((tuple(pastas[n] for n in sorted(pastas) if n < nivel), int(id_[1]), re.sub(r"^#\d+ - ", "", limpo(m[4]))))
        else:
            nivel += -1 if m[1] else 1
            pastas = {n: p for n, p in pastas.items() if n < nivel}
    return materias


def do_acervo(pasta):
    """{número: data} das normas da pasta com número inteiro e data."""
    datas = {}
    for raiz, _, arquivos in os.walk(os.path.join(comum.RAIZ_ESTADUAIS, UF, pasta)):
        for a in arquivos:
            with open(os.path.join(raiz, a), encoding="utf-8") as f:
                cab = f.read(6000).split("\n---\n")[0]
            numero, data = re.search(r'(?m)^numero: "?(\d[\d.]*)"?\s*$', cab), re.search(r'(?m)^data: "?(\d{4}-\d\d-\d\d)', cab)
            if numero and data:
                datas.setdefault(int(numero[1].replace(".", "")), dt.date.fromisoformat(data[1]))
    return datas


def saltos(datas, comeco=COMECO):
    """[(primeiro que falta, último, data do anterior, data do seguinte)] da numeração, do `comeco` em diante."""
    numeros, achados = sorted(datas), []
    for x, y in zip(numeros, numeros[1:]):
        if 1 < y - x <= SALTO_MAXIMO and datas[y] >= comeco and abs((datas[y] - datas[x]).days) <= 370:
            achados.append((x + 1, y - 1, min(datas[x], datas[y]), max(datas[x], datas[y])))
    return achados


def depois_da_ultima(datas, hoje):
    """O salto aberto no fim: os números que podem ter saído depois da norma mais nova do acervo."""
    ultima = max(datas.values())
    recentes = sorted(n for n, d in datas.items() if (ultima - d).days <= 60)
    topo = recentes[len(recentes) // 2]
    for n in recentes:
        if topo < n <= topo + SALTO_MAXIMO:
            topo = n
    return (topo + 1, topo + SALTO_MAXIMO, datas[topo], hoje)


def dias_dos(achados, hoje):
    """Os dias em que as normas dos saltos podem ter saído: da data da anterior a cinco dias depois da data da seguinte."""
    dias = set()
    for _, _, a, b in achados:
        a = max(a, COMECO)
        while a <= min(b + dt.timedelta(5), hoje):
            dias.add(a)
            a += dt.timedelta(1)
    return sorted(dias, reverse=True)


def guardado(arquivo, url, vale, pedir=True):
    """O conteúdo do endereço, guardado em `arquivo`; None se não veio ou não foi pedido."""
    if not os.path.exists(arquivo):
        if not pedir:
            return None
        st, dados, _ = rede.get(url, timeout=90)
        if st != 200 or not vale(dados):
            return None
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        with gzip.open(arquivo + ".parte", "wb") as f:
            f.write(dados)
        os.replace(arquivo + ".parte", arquivo)
    with gzip.open(arquivo) as f:
        return f.read().decode("utf-8", "replace")


def de_atos(pastas, titulo):
    """A matéria está na pasta das leis ou na dos decretos numerados do Executivo?"""
    return any(re.search(r"(?i)^(?:leis?\b|decretos? numerados?\b|emendas? constituciona)", p) for p in pastas)


def edicoes(pasta, dias, pedir=False):
    """Para cada dia, [(id da edição, matérias)]; o dia sem Diário fica com a lista vazia."""
    for dia in dias:
        lista = guardado(os.path.join(pasta, "dias", str(dia.year), f"{dia}.json.gz"), f"{B}/apifront/portal/edicoes/edicoes_from_data/{dia}.json",
                         lambda d: b'"itens"' in d, pedir)
        saida = []
        for item in json.loads(lista)["itens"] if lista else []:
            sumario = guardado(os.path.join(pasta, "sumarios", str(dia.year), f"{item['id']}.html.gz"), f"{B}/html/{item['id']}.html",
                               lambda d: b"filetree" in d, pedir)
            if sumario:
                saida.append((item, ler_sumario(sumario)))
        yield dia, saida


def data_de(dia, mes, ano):
    mes = mes.lower().replace("marco", "março")
    try:
        return dt.date(int(ano), MESES.index(mes) + 1, int(dia))
    except ValueError:
        return None


def em_markdown(pagina):
    """O texto da matéria. O negrito sai, porque no Diário ele cai até no meio dos números das coordenadas; o dos artigos volta pelo conversor."""
    corpo = comum.html_para_md(re.sub(r"(?i)</?(?:b|strong)\b[^>]*>", "", pagina))
    corpo = re.sub(r"(?m)^\*([^*\n]+)\*$", r"\1", tabelas_enxutas(corpo))  # a assinatura e o anexo inteiros em itálico
    return uso_privado.ler(corpo).strip()


def ler_materia(bruto):
    """(texto em Markdown, tem imagem?, motivo da retenção) da matéria, que vem em HTML do Word ou, às vezes, em PDF com uma página de erro do
    site grudada no fim."""
    if not bruto.startswith(b"%PDF"):
        pagina = comum.decodificar(bruto)
        return em_markdown(pagina), re.search(r"(?i)<img\b", pagina) is not None, None
    pdf = bruto[:bruto.rindex(b"%%EOF") + 6] if b"%%EOF" in bruto else bruto
    try:
        blocos, _ = extrair_camada_textual(pdf)
    except ValueError as e:
        return "", False, str(e)
    corpo = bloco_do_pdf.refeito(blocos)
    return uso_privado.ler(corpo or "").strip(), bool(imagens_alem_de(pdf, ())), None if corpo else "o texto em parágrafos não bate com o do PDF"


def atos_da(corpo):
    """[(tipo, número, data, texto)] dos atos de uma matéria, cada um da sua epígrafe até a do seguinte."""
    marcas, atos = list(EPIGRAFE.finditer(corpo)), []
    if not marcas and (falha := EPIGRAFE_FALHA.match(corpo)) and (fecho := FECHO.search(re.sub(r"[*\\]", "", corpo))):  # "DE0 09 DE DEZEMBRO": vale a data do fecho
        return [(PASTAS[falha[1].upper()], int(falha[2].replace(".", "")), data_de(*fecho.groups()), corpo[falha.start(1):].strip())]
    for m, seguinte in zip(marcas, marcas[1:] + [None]):
        atos.append((PASTAS[" ".join(m[1].upper().split())], int(m[2].replace(".", "")), data_de(m[3], m[4], m[5]), corpo[m.start():seguinte.start() if seguinte else len(corpo)].strip()))
    return atos


def ementa_de(texto):
    """O parágrafo entre a epígrafe e quem assina ("O GOVERNADOR DO ESTADO DA BAHIA")."""
    paragrafos = [p.strip() for p in texto.split("\n\n")[1:6]]
    fim = next((i for i, p in enumerate(paragrafos) if re.match(r"(?i)O (?:VICE-)?GOVERNADOR|A (?:VICE-)?GOVERNADORA|O PRESIDENTE", p)), None)
    antes = [p for p in paragrafos[:fim] if not re.match(r"[(*]", p)] if fim else []
    return " ".join(" ".join(antes).split()) if len(antes) in (1, 2) else ""


def motivo_da_retencao(data, texto, imagem=False):
    """Por que o ato não entra, ou None."""
    if not data:
        return "a epígrafe não traz uma data válida"
    if imagem:
        return "a matéria traz imagem que o texto não transcreve"
    if not re.search(r"(?im)^\W*Art\. ?1", texto):
        return "sem o art. 1º"
    fecho = FECHO.search(re.sub(r"[*\\]", "", texto))
    if not fecho:
        return "sem o fecho"
    if data_de(*fecho.groups()) != data:
        return f"a data da epígrafe ({data}) não é a do fecho ({'/'.join(fecho.groups())})"
    if not re.search(r"(?im)^\W*(?:VICE-)?GOVERNADORA?\b|^\W*Presidente", texto[re.search(r"(?i)PAL[ÁA]CIO D[OA] GOVERNO", texto).start():]):
        return "sem a assinatura"
    return None


def converter(ato, item, id_, bruto):
    """(pasta, slug, meta, texto) do ato."""
    pasta, numero, data, texto = ato
    por_extenso = f"{data.day:02d}-de-{MESES[data.month - 1].replace('ç', 'c')}-de-{data.year}"
    slug = {"decretos": "decreto", "leis-ordinarias": "lei", "leis-complementares": "lei-complementar"}[pasta] + f"-no-{numero}-de-{por_extenso}"
    titulo = f"{TIPOS[pasta]} nº {numero}, de {data:%d/%m/%Y}"
    meta = [("titulo", titulo), ("uf", UF), ("tipo", TIPOS[pasta]), ("numero", str(numero)), ("data", data.isoformat()), ("ementa", ementa_de(texto)),
            ("publicacao", f"DOE {item['data']}, edição nº {item['numero']}"), ("versao_texto", "texto original do Diário Oficial do Estado da Bahia, versão em HTML"),
            ("fonte", f"{B}/apifront/portal/edicoes/publicacoes_ver_conteudo/{id_}"), ("id_fonte", f"DOE-BA:{id_}"), ("sha256_fonte", hashlib.sha256(bruto).hexdigest())]
    return slug, meta, f"# {titulo}\n\n{texto}\n"


def letras(texto):
    return re.sub(r"[\W_]", "", re.sub(r"<[^>]+>", " ", texto)).lower().replace("º", "").replace("ª", "")


def igual_ao_acervo(ato, caminho):
    """Que parte das letras do ato do Diário bate, na ordem, com a do acervo."""
    with open(caminho, encoding="utf-8") as f:
        nosso = re.sub(r"(?m)^# .*$", "", f.read().split("\n---\n", 1)[1], count=1)
    return difflib.SequenceMatcher(None, letras(nosso), letras(ato[3]), autojunk=False).ratio()


def ler_e_gravar(a, faltam, dias):
    conta, falhas, normas = collections.Counter(), [], {}
    no_acervo = {(pasta, re.sub(r"\D", "", m[1])): os.path.join(raiz, x) for pasta in TIPOS for raiz, _, arquivos in os.walk(os.path.join(comum.RAIZ_ESTADUAIS, UF, pasta))
                 for x in arquivos for m in [re.search(r"-no-([\d-]+?)-de-", x)] if m}
    for _, do_dia in edicoes(a.pasta, dias):
        for item, materias in do_dia:
            for pastas, id_, titulo in materias:
                arquivo = os.path.join(a.pasta, "materias", item["data"][-4:], f"{id_}.html.gz")
                if not de_atos(pastas, titulo) or not os.path.exists(arquivo):
                    continue
                with gzip.open(arquivo) as f:
                    bruto = f.read()
                corpo, imagem, motivo = ler_materia(bruto)
                atos = atos_da(corpo)
                if not atos:
                    conta["sem epígrafe"] += 1
                    falhas.append({"id": id_, "titulo": titulo, "edicao": item["numero"], "motivo": motivo or "sem epígrafe que se leia"})
                for ato in atos:
                    if ato[1] not in faltam[ato[0]]:
                        conta["já no acervo"] += 1
                        caminho = no_acervo.get((ato[0], str(ato[1])))
                        if caminho and a.comparar and len(ato[3]) < 30000:
                            print(f"{igual_ao_acervo(ato, caminho):.4f} {os.path.basename(caminho)} {id_} {motivo_da_retencao(ato[2], ato[3], imagem)}", flush=True)
                        continue
                    motivo = motivo_da_retencao(ato[2], ato[3], imagem)
                    normas.setdefault(ato[:2], []).append((id_, motivo, ato, item, bruto))
    for (pasta, numero), versoes in sorted(normas.items()):
        boas = [v for v in versoes if not v[1]]
        if not boas:
            conta["retida"] += 1
            falhas.append({"id": versoes[-1][0], "titulo": f"{TIPOS[pasta]} nº {numero}", "edicao": versoes[-1][3]["numero"], "motivo": versoes[-1][1]})
            continue
        id_, _, ato, item, bruto = max(boas, key=lambda v: v[0])  # a republicação corrige a primeira
        conta[pasta] += 1
        conta["com mais de uma publicação"] += len(boas) > 1
        slug, meta, corpo = converter(ato, item, id_, bruto)
        conta["sem ementa"] += not dict(meta)["ementa"]
        if a.gravar:
            md, fonte = comum.caminhos(UF, pasta, str(ato[2].year), slug)
            comum.gravar(md, fonte, bruto, meta, corpo)
    for x in falhas:
        print(x, flush=True)
    print("[BA]", dict(conta), flush=True)
    if a.gravar:
        with open(os.path.join(comum.RAIZ_ESTADUAIS, UF, "_falhas-diario.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in falhas)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pasta", required=True)
    p.add_argument("--coletar", action="store_true")
    p.add_argument("--gravar", action="store_true")
    p.add_argument("--comparar", action="store_true", help="compara a amostra das normas que o acervo já tem")
    a = p.parse_args(argv)
    hoje = dt.date.today()
    datas = {pasta: do_acervo(pasta) for pasta in TIPOS}
    achados = {pasta: saltos(d) + [depois_da_ultima(d, hoje)] for pasta, d in datas.items()}
    por_pasta = {pasta: {n for x, y, _, _ in lista for n in range(x, y + 1)} for pasta, lista in achados.items()}
    faltam = set().union(*por_pasta.values())
    dias = dias_dos([s for lista in achados.values() for s in lista], hoje)
    print(f"[BA] faltam { {k: sum(y - x + 1 for x, y, _, _ in v) for k, v in achados.items()} }, {len(dias)} dias a ver", flush=True)
    if not a.coletar:
        return ler_e_gravar(a, por_pasta, dias)
    conta = collections.Counter()
    for i, (dia, do_dia) in enumerate(edicoes(a.pasta, dias, a.coletar), 1):
        for item, materias in do_dia:
            conta["edições"] += 1
            for pastas, id_, titulo in materias:
                if not de_atos(pastas, titulo):
                    continue
                numeros = {int(n.replace(".", "")) for n in re.findall(r"\d{1,3}\.\d{3}|\d{4,}", titulo)}
                if numeros and not numeros & faltam and all(n % AMOSTRA for n in numeros):
                    continue
                conta["matérias"] += 1
                veio = guardado(os.path.join(a.pasta, "materias", str(dia.year), f"{id_}.html.gz"), f"{B}/apifront/portal/edicoes/publicacoes_ver_conteudo/{id_}",
                                lambda d: len(d) > 200, a.coletar)
                conta["guardadas"] += veio is not None
        if i % 50 == 0:
            print(f"{i}/{len(dias)} {dia} {dict(conta)}", flush=True)
    print("[BA] FIM", dict(conta), flush=True)


if __name__ == "__main__":
    main()
