"""Bahia: as leis e os decretos numerados que faltam no acervo, pelo Diário Oficial do Estado (dool.egba.ba.gov.br).

O Diário não tem robots.txt e abre sem cadastro a versão em HTML, "apenas para consulta", das edições de 28/7/2015 em diante; as anteriores
só existem em PDF, que pede login, e ficam de fora. O sumário de cada edição traz as matérias em pastas, e a dos decretos dá o número no
título ("Dec16991"). O que falta sai dos saltos da numeração do acervo, e só se pedem os dias em torno deles.

    python3 -I scripts/estados/ba_diario.py --pasta PASTA --coletar            # sumários em PASTA/sumarios e matérias em PASTA/materias; retoma
    python3 -I scripts/estados/ba_diario.py --pasta PASTA                      # confere e conta o que está em PASTA
    python3 -I scripts/estados/ba_diario.py --pasta PASTA --gravar             # e grava as normas

O número e a data impressos passam por três provas. Primeiro, as retificações do próprio Diário ("ONDE SE LÊ: ...DECRETO Nº 20.037... LEIA-SE:
...DECRETO Nº 21.037..."). Depois, se a epígrafe e o fecho divergem, vale a data que cabe na edição e, se as duas cabem, a das normas vizinhas. Por fim, a
data tem de ser de poucos dias antes da edição. O que mudou em relação ao impresso fica em `observacao_fonte`. O anexo que sai em outra matéria da mesma
edição ("ANEXO_Dec18226") vai no fim do texto do ato.

A norma com um trecho que só existe em imagem (a tabela de coordenadas, o modelo da medalha) entra com a ressalva e com a pendência no registro de
integralidade. Na matéria em HTML, "[imagem não transcrita]" marca o lugar. A imagem fica com os originais, quando o Diário ainda a entrega: as de 2021
em diante dão 404.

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
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bloco_do_pdf  # noqa: E402
import comum  # noqa: E402
import pendencias_integralidade  # noqa: E402
import uso_privado  # noqa: E402
from pdf_texto_fiel import estado_das_imagens, extrair_camada_textual, imagens_alem_de  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402
from tabela_enxuta import tabelas_enxutas  # noqa: E402

UF, B = "BA", "https://dool.egba.ba.gov.br"
COMECO = dt.date(2015, 7, 28)  # a edição mais antiga com a versão em HTML
TIPOS = {"leis-ordinarias": "Lei Ordinária", "leis-complementares": "Lei Complementar", "decretos": "Decreto"}
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
EPIGRAFE = re.compile(r"(?im)^(DECRETO|LEI COMPLEMENTAR|LEI)\s+(?:ESTADUAL\s+)?N[º°o.\s]*\s*(\d{1,3}\.\s\d{3}|\d[\d.]*)\s*,?\s*(?:DE|EM)\s+(\d{1,2})\s*[º°o]?\s*(?:DE\s+)?([A-ZÇa-zç]+)\s+(?:DE\s+)?(\d{4})\s*\.?\s*$")
EPIGRAFE_FALHA = re.compile(r"(?i)\A(?:[^\n]{0,40}\n\n)?[a-z]{0,10}?(DECR ?ETO|LEI COMPLEMENTAR|LEI)\s+(?:N[º°o.\s]*)?\s*(\d{1,3}\.\s?\d{3}|\d{1,5})\b[^\n]{0,60}\n")
FECHO = re.compile(r"(?im)^PAL[ÁA]CIO D[OA] GOVERN(?:O|ADOR)\b[^\n]*?(\d{1,2})\s*[º°o]?\s*de\s+([a-zç]+)\s+(?:de\s+)?(\d{4})")
ASSINATURA = re.compile(r"(?im)^\W*(?:VICE-)?GOVERNADORA?\b|^\W*Presidente|[^\W\d]\s+GOVERNADORA?(?: em exerc[íi]cio)?\W*$")
PASTAS = {"LEI": "leis-ordinarias", "LEI COMPLEMENTAR": "leis-complementares", "DECRETO": "decretos"}
LEIA_SE = re.compile(r"(?is)\bONDE\s+SE\s+L[ÊE]\b(.*?)\bLEIA-SE\b(.*?)(?=\bONDE\s+SE\s+L[ÊE]\b|\Z)")
PUBLICADO_EM = re.compile(r"(?i)(?:D\.\s?O\.\s?E\.?|Di[áa]rio Oficial do Estado)\s+de\s+(?:(\d\d?)[./](\d\d?)[./](\d{4}|\d\d)\b|(\d\d?)[º°]? de ([a-zç]+) de (\d{4}))")
IMAGEM = re.compile(r"(?i)<img\b[^>]*?\bsrc\s*=\s*[\"']?([^\"' >]+)[^>]*>")
SEM_IMAGEM = "[imagem não transcrita]"  # a mesma marca das normas de Pernambuco
MENOR_IMAGEM = 10  # pontos; daí para baixo é um traço ou um ponto que o Word deixou
ASSINATURAS_DE_IMAGEM = {b"\x89PNG\r\n": "png", b"\xff\xd8\xff": "jpg", b"GIF8": "gif"}
REPUBLICACAO = re.compile(r"(?i)rep(?:\b|ublica)")  # no título: "Dec16957rep", "Dec22624_republicação"
RETIFICACAO = re.compile(r"(?i)(?<![a-z])(?:re[a-z]{1,3}i(?:fi)?ca|errata|ret(?![a-z]))")  # no título; "RET. DEC. NUMERADO", "Refticação_Dec18428", "Dec23193_retificação"
ATE_A_EDICAO = 6  # dias, no máximo, entre a assinatura e a edição, quando é a edição que decide entre duas datas
ATRASO_MAXIMO = 15  # dias; acima disso, ou a data está errada ou é uma republicação
DA_SERIE = re.compile(r"(?:decreto|lei|lei-complementar)-(?:no|n-o|ndeg|n)-?([\d-]+?)-de-")  # o nome do arquivo: "lei-no13668-de-", "lei-ndeg-14858-de-"; "decreto-financeiro-no-" é outra série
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


def da_serie(pasta):
    """(número, data, caminho) das normas da pasta com número inteiro e data, em ordem de ano. Se o campo `numero` está vazio, vale o da epígrafe."""
    for raiz, _, arquivos in sorted(os.walk(os.path.join(comum.RAIZ_ESTADUAIS, UF, pasta))):
        for a in sorted(arquivos):
            if not DA_SERIE.match(a):
                continue
            with open(os.path.join(raiz, a), encoding="utf-8") as f:
                cab, _, corpo = f.read(6000).partition("\n---\n")
            numero, data = re.search(r'(?m)^numero: "?([^"\n]*)"?\s*$', cab), re.search(r'(?m)^data: "?(\d{4}-\d\d-\d\d)', cab)
            numero = numero[1].strip() if numero else ""
            if not numero and (epigrafe := EPIGRAFE.search(corpo)) and PASTAS[" ".join(epigrafe[1].upper().split())] == pasta:
                numero = epigrafe[2]
            if data and re.fullmatch(r"\d[\d. ]*", numero):
                yield inteiro(numero), dt.date.fromisoformat(data[1]), os.path.join(raiz, a)


def datas_do_acervo(pasta):
    """{número: {datas}} das normas da pasta, só da série em curso: o número de um decreto de hoje pode ser também o de um decreto dos anos 1970 ou o de
    um decreto financeiro, que tem numeração própria."""
    datas = collections.defaultdict(set)
    for numero, dia, _ in da_serie(pasta):
        if dia >= COMECO - dt.timedelta(370):
            datas[numero].add(dia)
    return datas


def mais_novas(datas):
    return {n: max(dias) for n, dias in datas.items()}


def saltos(datas, comeco=COMECO - dt.timedelta(ATE_A_EDICAO)):
    """[(primeiro que falta, último, data do anterior, data do seguinte)] da numeração, do `comeco` em diante: a primeira edição traz atos da véspera."""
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


def tipo_da_imagem(dados):
    return next((ext for inicio, ext in ASSINATURAS_DE_IMAGEM.items() if dados.startswith(inicio)), None)


def arquivo_da_imagem(pasta, url):
    return os.path.join(pasta, "imagens", url.rpartition("/")[2])


def guardar_imagem(pasta, url):
    """Guarda a imagem da matéria em PASTA/imagens, se ainda não está lá; True se ela está. A que o Diário não tem mais (404) fica anotada num arquivo vazio."""
    arquivo = arquivo_da_imagem(pasta, url)
    if os.path.exists(arquivo + ".404"):
        return False
    if not os.path.exists(arquivo):
        st, dados, _ = rede.get(url, timeout=90)
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        if st == 404:
            open(arquivo + ".404", "w").close()
        if st != 200 or not tipo_da_imagem(dados):
            return False
        with open(arquivo + ".parte", "wb") as f:
            f.write(dados)
        os.replace(arquivo + ".parte", arquivo)
    return True


def sem_as_imagens(pagina):
    """(a página com a marca no lugar de cada imagem, os endereços delas). O traço e o ponto que o Word deixou somem."""
    enderecos = []

    def marca(m):
        lados = [int(x) for x in re.findall(r"(?i)\b(?:width|height)\s*=\s*[\"']?(\d+)", m[0])]
        if min(lados, default=MENOR_IMAGEM + 1) <= MENOR_IMAGEM:
            return ""
        enderecos.append(B + m[1] if m[1].startswith("/") else m[1])
        return SEM_IMAGEM
    return IMAGEM.sub(marca, pagina), enderecos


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
    """A data, mesmo com o mês mal digitado ("SETEMRBO", "ABRILDE"); None se ela não existe."""
    perto = difflib.get_close_matches(mes.lower(), MESES, 1, 0.8)
    try:
        return dt.date(int(ano), MESES.index(perto[0]) + 1, int(dia)) if perto else None
    except ValueError:
        return None


def dia_da(edicao):
    return dt.datetime.strptime(edicao, "%d/%m/%Y").date()


def em_markdown(pagina):
    """O texto da matéria. O negrito sai, porque no Diário ele cai até no meio dos números das coordenadas; o dos artigos volta pelo conversor."""
    corpo = comum.html_para_md(re.sub(r"(?i)</?(?:b|strong)\b[^>]*>", "", pagina))
    corpo = re.sub(r"(?m)^\*([^*\n]+)\*$", r"\1", tabelas_enxutas(corpo))  # a assinatura e o anexo inteiros em itálico
    return uso_privado.ler(corpo).strip()


def so_o_pdf(bruto):
    """O PDF sem a página de erro que o site às vezes gruda no fim."""
    return bruto[:bruto.rindex(b"%%EOF") + 6] if b"%%EOF" in bruto else bruto


def ler_materia(bruto):
    """(texto em Markdown, imagens que ele não traz, motivo da retenção) da matéria, que vem em HTML do Word ou, às vezes, em PDF. A imagem é o endereço
    dela, no HTML, e (página, "LxA"), no PDF."""
    if not bruto.startswith(b"%PDF"):
        pagina, imagens = sem_as_imagens(comum.decodificar(bruto))
        try:
            return em_markdown(pagina), imagens, None
        except ValueError as e:  # outro elemento visual dentro de uma tabela, que o conversor recusa
            return "", imagens, str(e)
    pdf = so_o_pdf(bruto)
    imagens = [(pagina, lados) for pagina, lados in imagens_alem_de(pdf, ()) if min(map(int, lados.split("x"))) > MENOR_IMAGEM]
    try:
        blocos, _ = extrair_camada_textual(pdf)
    except ValueError as e:
        return "", imagens, str(e)
    corpo = bloco_do_pdf.refeito(blocos)
    return uso_privado.ler(corpo or "").strip(), imagens, None if corpo else "o texto em parágrafos não bate com o do PDF"


def inteiro(numero):
    return int(re.sub(r"\D", "", numero))


def data_do_fecho(texto):
    fecho = FECHO.search(re.sub(r"[*\\]", "", texto))
    return data_de(*fecho.groups()) if fecho else None


def atos_da(corpo):
    """[(tipo, número, data, texto)] dos atos de uma matéria, cada um da sua epígrafe até a do seguinte."""
    marcas, atos = list(EPIGRAFE.finditer(corpo)), []
    if not marcas and (falha := EPIGRAFE_FALHA.match(corpo)) and (fecho := data_do_fecho(corpo)):  # "DE0 09 DE DEZEMBRO": vale a data do fecho
        return [(PASTAS[falha[1].upper().replace("DECR ETO", "DECRETO")], inteiro(falha[2]), fecho, corpo[falha.start(1):].strip())]
    for m, seguinte in zip(marcas, marcas[1:] + [None]):
        atos.append((PASTAS[" ".join(m[1].upper().split())], inteiro(m[2]), data_de(m[3], m[4], m[5]), corpo[m.start():seguinte.start() if seguinte else len(corpo)].strip()))
    return atos


def epigrafes_retificadas(corpo):
    """[(ato impresso, ato certo, dia da edição que o imprimiu)] das epígrafes que a retificação manda ler de outro jeito; o ato é (tipo, número, data)."""
    m = PUBLICADO_EM.search(corpo)
    dia = m and (data_de(m[4], m[5], m[6]) if m[4] else dt.date(int(m[3]) + (2000 if len(m[3]) == 2 else 0), int(m[2]), int(m[1])))
    trocas = []
    for partes in LEIA_SE.findall(corpo):
        impresso, certo = ([ato[:3] for ato in atos_da("\n".join(linha.strip(" .…\"“”:") for linha in parte.splitlines()))] for parte in partes)
        trocas += [(x, y, dia) for x, y in zip(impresso, certo) if x != y] if len(impresso) == len(certo) else []
    return trocas


def partes_da_retificacao(corpo):
    """A matéria separada por ato retificado, cada parte de "No art. 1º do Decreto nº ...:" até a seguinte."""
    partes = re.split(r"(?is)(?:\A|\n\n)(?=N[oa]s?\s(?:(?!\bONDE\s+SE\b|\bLEIA-SE\b).)*?:\s*ONDE\s+SE\s+L[ÊE])", corpo)
    return [parte.strip() for parte in partes if LEIA_SE.search(parte)]


def numeros_do(titulo):
    sem_datas = re.sub(r"(?i)(?<!\d)\d\d?[./]\d\d?[./]\d{4}(?!\d)|\bde \d{4}\b|/\d{4}\b", " ", titulo)
    return {inteiro(n) for n in re.findall(r"\d{1,3}\.\d{3}|\d{4,}", sem_datas)}


def fora_de_epoca(titulo, datas, dia):
    """Nenhum número do título é de um ato que o acervo tem, assinado poucos dias antes da edição? O título pode estar errado: "Dec21195" no dia do 22.195,
    "Dec119628" no do 19.628. Não vale para a republicação e o anexo de um ato que o acervo já tem."""
    do_acervo = [d for n in numeros_do(titulo) for d in datas.get(n, ()) if d <= dia]
    return not do_acervo or (dia - max(do_acervo)).days > ATRASO_MAXIMO and not re.search(r"(?i)rep|anexo", titulo)


def retificar(lidos, retificacoes):
    """Troca o número e a data dos atos que uma retificação do Diário corrige. Cada lido é um dicionário com `ato`, `titulo` e `edicao`; quando dois
    atos da mesma edição saíram com a mesma epígrafe, o título no sumário diz qual é o da retificação."""
    for r in retificacoes:
        for impresso, certo, dia in r["trocas"]:
            alvos = [x for x in lidos if x["ato"][:3] == impresso and x["edicao"] == (dia or x["edicao"]) and x["edicao"] <= r["edicao"]]
            if len(alvos) > 1:
                alvos = [x for x in alvos if certo[1] in numeros_do(x["titulo"])]
            if len(alvos) == 1:
                x, mudou = alvos[0], [(nome, velho, novo) for nome, velho, novo in zip(("o número", "a data"), impresso[1:], certo[1:]) if velho != novo]
                x["ato"] = (*certo, x["ato"][3])
                x["observacao"] = " ".join(f"A fonte dá {nome} {velho or 'inválida'}; a retificação do DOE de {r['edicao']:%d/%m/%Y} manda ler {novo}." for nome, velho, novo in mudou)
                x["data_provada"] = True
                x["retificacoes"] = [r]


def acertar_data(x, vizinhas):
    """Se a epígrafe e o fecho não dão a mesma data, ou só um dos dois dá, põe no ato a que cabe na edição; se as duas cabem, a de uma norma vizinha."""
    tipo, numero, epigrafe, texto = x["ato"]
    fecho = data_do_fecho(texto)
    if epigrafe == fecho or x.get("observacao"):
        return
    cabem, prova = [d for d in (epigrafe, fecho) if d and 0 <= (x["edicao"] - d).days <= ATE_A_EDICAO], "com a edição do Diário"
    if len(cabem) == 2:
        cabem, prova = [d for d in cabem if d in vizinhas], "com as normas vizinhas"
    if len(cabem) == 1:
        x["ato"] = (tipo, numero, cabem[0], texto)
        x["data_provada"] = True
        if not fecho:
            x["observacao"] = f"O fecho do texto não traz uma data válida; vale a da epígrafe, {epigrafe}."
        elif not epigrafe:
            x["observacao"] = f"A epígrafe do texto não traz uma data válida; vale a do fecho, {fecho}."
        elif cabem[0] == epigrafe:
            x["observacao"] = f"O fecho do texto traz a data {fecho}; vale a da epígrafe, {epigrafe}, que bate {prova}."
        else:
            x["observacao"] = f"A fonte dá a data {epigrafe}; o fecho do texto dá {fecho}, que bate {prova}."


def ementa_de(texto):
    """O parágrafo entre a epígrafe e quem assina ("O GOVERNADOR DO ESTADO DA BAHIA", "A PRESIDENTE DO TRIBUNAL DE JUSTIÇA, NO EXERCÍCIO DO CARGO")."""
    paragrafos = [p.strip() for p in texto.split("\n\n")[1:6]]
    fim = next((i for i, p in enumerate(paragrafos) if re.match(r"(?i)O (?:VICE-)?GOVERNADOR|A (?:VICE-)?GOVERNADORA|[OA] PRESIDENTE", p)), None)
    antes = [p for p in paragrafos[:fim] if not re.match(r"[(*]", p)] if fim else []
    return " ".join(" ".join(antes).split()) if len(antes) in (1, 2) else ""


def motivo_da_retencao(data, texto, provada=False):
    """Por que o ato não entra, ou None. Com a data `provada` por outro meio, o fecho pode trazer outra."""
    if not data:
        return "a epígrafe não traz uma data válida"
    if not re.search(r"(?im)^\W*Art(?:igo|\.)?\s*(?:1|único)", texto):
        return "sem o art. 1º"
    palacio = re.search(r"(?im)^\W*PAL[ÁA]CIO D[OA] GOVERN(?:O|ADOR)\b", texto)
    if not palacio or not (provada or data_do_fecho(texto)):
        return "sem o fecho"
    if not provada and data_do_fecho(texto) != data:
        return f"a data da epígrafe ({data}) não é a do fecho ({data_do_fecho(texto)})"
    if not ASSINATURA.search(texto[palacio.end():]):
        return "sem a assinatura"
    return None


def slug_de(ato):
    pasta, numero, data = ato[:3]
    por_extenso = f"{data.day:02d}-de-{MESES[data.month - 1].replace('ç', 'c')}-de-{data.year}"
    return {"decretos": "decreto", "leis-ordinarias": "lei", "leis-complementares": "lei-complementar"}[pasta] + f"-no-{numero}-de-{por_extenso}"


def destino(x):
    """(caminho do Markdown, caminho do original) do ato lido."""
    return comum.caminhos(UF, x["ato"][0], str(x["ato"][2].year), slug_de(x["ato"]))


def converter(ato, item, id_, bruto, observacao=None):
    """(slug, meta, texto) do ato."""
    pasta, numero, data, texto = ato
    slug = slug_de(ato)
    titulo = f"{TIPOS[pasta]} nº {numero}, de {data:%d/%m/%Y}"
    meta = [("titulo", titulo), ("uf", UF), ("tipo", TIPOS[pasta]), ("numero", str(numero)), ("data", data.isoformat()), ("ementa", ementa_de(texto)),
            ("publicacao", f"DOE {item['data']}, edição nº {item['numero']}"), ("versao_texto", "texto original do Diário Oficial do Estado da Bahia, versão em HTML"),
            ("fonte", f"{B}/apifront/portal/edicoes/publicacoes_ver_conteudo/{id_}"), ("id_fonte", f"DOE-BA:{id_}"), ("sha256_fonte", hashlib.sha256(bruto).hexdigest())]
    meta += [("observacao_fonte", observacao)] if observacao else []
    return slug, meta, f"# {titulo}\n\n{texto}\n"


def letras(texto):
    return re.sub(r"[\W_]", "", re.sub(r"<[^>]+>", " ", texto)).lower().replace("º", "").replace("ª", "")


def igual_ao_acervo(ato, caminho):
    """Que parte das letras do ato do Diário bate, na ordem, com a do acervo."""
    with open(caminho, encoding="utf-8") as f:
        nosso = re.sub(r"(?m)^# .*$", "", f.read().split("\n---\n", 1)[1], count=1)
    return difflib.SequenceMatcher(None, letras(nosso), letras(ato[3]), autojunk=False).ratio()


def ler_guardadas(pasta, dias, conta, falhas):
    """Os atos das matérias guardadas, cada um com os anexos que saíram em outra matéria, e as retificações, cada uma com as epígrafes que ela corrige."""
    lidos, anexos, retificacoes = [], [], []
    for _, do_dia in edicoes(pasta, dias):
        for item, materias in do_dia:
            edicao = dia_da(item["data"])
            for pastas, id_, titulo in materias:
                arquivo = os.path.join(pasta, "materias", item["data"][-4:], f"{id_}.html.gz")
                if not de_atos(pastas, titulo) or not os.path.exists(arquivo):
                    continue
                with gzip.open(arquivo) as f:
                    bruto = f.read()
                corpo, imagens, motivo = ler_materia(bruto)
                if LEIA_SE.search(corpo) and not FECHO.search(corpo):
                    conta["retificação"] += 1
                    retificacoes += [{"id": id_, "edicao": edicao, "item": item, "corpo": parte, "bruto": bruto, "trocas": epigrafes_retificadas(parte)} for parte in partes_da_retificacao(corpo)]
                    continue
                atos = atos_da(corpo)
                if not atos and re.search(r"(?i)anexo", titulo) and numeros_do(titulo):
                    conta["anexo em outra matéria"] += 1
                    anexos.append({"id": id_, "titulo": titulo, "edicao": edicao, "corpo": corpo, "imagens": imagens, "bruto": bruto})
                elif not atos:
                    conta["sem epígrafe"] += 1
                    falhas.append({"id": id_, "titulo": titulo, "edicao": item["numero"], "motivo": motivo or "sem epígrafe que se leia"})
                lidos += [{"ato": ato, "id": id_, "titulo": titulo, "item": item, "edicao": edicao, "imagens": imagens, "bruto": bruto} for ato in atos]
    for x in lidos:
        x["anexos"] = sorted((y for y in anexos if x["ato"][1] in numeros_do(y["titulo"]) and y["edicao"] == x["edicao"]), key=lambda y: y["titulo"])
    return lidos, retificacoes


def motivo_de(x):
    """Por que o ato lido não entra, ou None."""
    _, _, data, texto = x["ato"]
    if motivo := motivo_da_retencao(data, texto, x.get("data_provada")):
        return motivo
    if any(not y["corpo"] and not y["imagens"] for y in x.get("anexos", ())):
        return "não se lê o anexo, que saiu em outra matéria"
    atraso = (x["edicao"] - data).days
    if atraso < 0 or atraso > ATRASO_MAXIMO and not REPUBLICACAO.search(x["titulo"]):
        return f"a data do ato ({data}) não bate com a da edição ({x['edicao']})"
    return None


def escolher(versoes):
    """Das publicações boas do mesmo número, a que vale: a republicação corrige a primeira, mas não muda a data do ato. None se são atos diferentes."""
    versoes = sorted(versoes, key=lambda x: x["id"])
    primeira, ultima = versoes[0], versoes[-1]
    if len(versoes) > 1 and not all(REPUBLICACAO.search(x["titulo"]) or x["ato"][2:] == primeira["ato"][2:] for x in versoes[1:]):
        return None
    if ultima["ato"][2] != primeira["ato"][2]:
        tipo, numero, data, texto = ultima["ato"]
        ultima["observacao"] = f"A fonte dá a data {data}, a da republicação; vale a da primeira publicação, {primeira['ato'][2]}."
        ultima["ato"] = (tipo, numero, primeira["ato"][2], texto)
    return ultima


def retificacoes_do_texto(x, retificacoes):
    """As retificações que o Diário publicou do texto do ato, fora as da epígrafe, que já estão no número e na data."""
    tipo, numero = x["ato"][:2]
    nome = {"decretos": r"Decretos?", "leis-ordinarias": r"Leis?", "leis-complementares": r"Leis? Complementar(?:es)?"}[tipo]
    milhar = f"{numero:,}".replace(",", r"\.?")
    return [r for r in sorted(retificacoes, key=lambda r: r["edicao"]) if not r["trocas"] and r["edicao"] >= x["edicao"]
            and re.search(rf"(?i)\b{nome}\s+n[º°o.s]*\s[^:]*?\b{milhar}\b[^:]*:\s*ONDE\s+SE\s+L[ÊE]", r["corpo"])]


def texto_inteiro(x, do_texto=()):
    """O texto do ato seguido dos anexos que saíram à parte e das retificações."""
    return "\n\n".join([x["ato"][3], *(y["corpo"] or f"{y['titulo']}: {SEM_IMAGEM}" for y in x.get("anexos", ())),
                        *(f"## Retificação (Diário Oficial do Estado de {r['edicao']:%d/%m/%Y}, edição nº {r['item']['numero']})\n\n{r['corpo']}" for r in do_texto)])


def enderecos(materias):
    return ", ".join(dict.fromkeys(f"{B}/apifront/portal/edicoes/publicacoes_ver_conteudo/{y['id']}" for y in materias))


def imagens_de(x, pasta):
    """[{url ou página, arquivo, sha256}] das imagens do ato e dos anexos que o texto não traz; a que o Diário não entrega mais leva {"http": 404}."""
    saida = []
    for y in [x, *x["anexos"]]:
        materia = enderecos([y])
        for imagem in y["imagens"]:
            if isinstance(imagem, tuple):  # está dentro do PDF da matéria, que fica com os originais
                saida.append({"url": materia, "pagina": imagem[0], "dimensoes": imagem[1]})
                continue
            arquivo = arquivo_da_imagem(pasta, imagem)
            if os.path.exists(arquivo):
                with open(arquivo, "rb") as f:
                    dados = f.read()
                saida.append({"url": imagem, "arquivo": f"imagem-{os.path.basename(arquivo)}.{tipo_da_imagem(dados)}", "sha256": hashlib.sha256(dados).hexdigest()})
            else:
                saida.append({"url": imagem, "http": 404} if os.path.exists(arquivo + ".404") else {"url": imagem})
    return saida


def ressalva_das_imagens(imagens):
    """A frase do cabeçalho sobre os trechos em imagem."""
    perdidas = sum("http" in y for y in imagens)
    if len(imagens) == 1:
        return f"A matéria do Diário traz um trecho em imagem, que falta neste texto{' e que o site não entrega mais' if perdidas else ''}."
    return f"A matéria do Diário traz {len(imagens)} trechos em imagem, que faltam neste texto" + (
        " e que o site não entrega mais." if perdidas == len(imagens) else f"; o site não entrega mais {perdidas} deles." if perdidas else ".")


def registrar_pendencias(com_imagem):
    """Põe no registro de integralidade as normas de [(caminho do Markdown, meta, ato lido, imagens)], como to_portal.py e ce_antigo.py."""
    raiz = os.path.dirname(comum.RAIZ_ESTADUAIS)
    registro = {e["path"]: e for e in pendencias_integralidade.ler(raiz)}
    for md, meta, x, imagens in com_imagem:
        so_imagem = any(not y["corpo"] for y in x["anexos"])
        if x["bruto"].startswith(b"%PDF"):
            so_imagem = so_imagem or estado_das_imagens(extrair_camada_textual(so_o_pdf(x["bruto"]))[1], x["imagens"]).startswith("pagina")
        perdidas, path = sum("http" in y for y in imagens), os.path.relpath(md, raiz).replace(os.sep, "/")
        with open(md, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        registro[path] = {
            "path": path, "sha256_md": sha, "estado": "pagina_em_imagem_sem_transcricao" if so_imagem else "conteudo_visual_sem_transcricao",
            "motivo": f"A matéria do Diário traz {len(imagens)} {'trecho' if len(imagens) == 1 else 'trechos'} em imagem, quase sempre a tabela ou o modelo do anexo, que a transcrição não tem."
                      + (f" O site não entrega mais {perdidas} dessas imagens (HTTP 404)." if perdidas else ""),
            "evidencia": {"fonte": dict(meta)["fonte"], "sha256_fonte": dict(meta)["sha256_fonte"], "regra": "scripts/estados/ba_diario.py: ler_materia",
                          "detectado_por": f"scripts/estados/ba_diario.py, {dt.date.today().isoformat()}", "imagens": imagens}}
    pendencias_integralidade.gravar(raiz, list(registro.values()), dt.date.today().isoformat())


def ler_e_gravar(a, faltam, acervo, dias):
    conta, falhas, normas, com_imagem = collections.Counter(), [], {}, []
    no_acervo = {(pasta, numero): caminho for pasta in TIPOS for numero, _, caminho in da_serie(pasta)}  # do número repetido fica o mais novo
    lidos, retificacoes = ler_guardadas(a.pasta, dias, conta, falhas)
    retificar(lidos, retificacoes)
    certas = {(pasta, n): max(ds) for pasta, do_tipo in acervo.items() for n, ds in do_tipo.items()}
    certas.update({x["ato"][:2]: x["ato"][2] for x in lidos if x["ato"][2] and data_do_fecho(x["ato"][3]) == x["ato"][2]})
    for x in lidos:
        tipo, numero, data = x["ato"][:3]
        if numero not in faltam[tipo] and not any(data is None or abs((d - data).days) <= 370 for d in acervo[tipo].get(numero, ())):
            if any(data in acervo[tipo].get(n, ()) for n in numeros_do(x["titulo"])):  # a epígrafe errou o número, e o acervo tem o do sumário
                conta["já no acervo com outro número"] += 1
                continue
            conta["número que o acervo não tem"] += 1
            falhas.append({"id": x["id"], "titulo": f"{TIPOS[tipo]} nº {numero}", "edicao": x["item"]["numero"], "motivo": f"o acervo não tem o nº {numero} com data perto de {data}, e ele não está nos saltos da numeração"})
            continue
        if numero not in faltam[tipo]:
            conta["já no acervo"] += 1
            caminho = no_acervo.get((tipo, numero))
            if caminho and a.comparar and len(x["ato"][3]) < 30000:
                print(f"{igual_ao_acervo(x['ato'], caminho):.4f} {os.path.basename(caminho)} {x['id']} {motivo_de(x)}", flush=True)
            continue
        acertar_data(x, {certas.get((tipo, numero + k)) for k in (-2, -1, 1, 2)})
        if x["ato"][2] and os.path.exists(destino(x)[0]):  # o portal dá a este ato o número com uma letra: "18116A"
            conta["já no acervo com outro número"] += 1
            continue
        x["motivo"] = motivo_de(x)
        normas.setdefault((tipo, numero), []).append(x)
    for (pasta, numero), versoes in sorted(normas.items()):
        boas = [x for x in versoes if not x["motivo"]]
        x = escolher(boas) if boas else None
        if not x:
            conta["retida"] += 1
            ruim = versoes[-1]
            falhas.append({"id": ruim["id"], "titulo": f"{TIPOS[pasta]} nº {numero}", "edicao": ruim["item"]["numero"], "motivo": ruim["motivo"] or "dois atos diferentes com o mesmo número"})
            continue
        do_texto, do_titulo = retificacoes_do_texto(x, retificacoes), numeros_do(x["titulo"])
        observacoes = [x["observacao"]] if "observacao" in x else []
        if do_titulo and numero not in do_titulo and not observacoes:
            observacoes.append(f"O sumário do Diário dá o número {min(do_titulo)}; a epígrafe do texto dá {numero}.")
        if x["anexos"]:
            observacoes.append(f"O anexo saiu em outra matéria da mesma edição: {enderecos(x['anexos'])}.")
        if do_texto:
            observacoes.append(f"A retificação que está no fim do texto saiu em outra matéria: {enderecos(do_texto)}.")
        if imagens := imagens_de(x, a.pasta):
            observacoes.append(ressalva_das_imagens(imagens))
        conta[pasta] += 1
        conta["com mais de uma publicação"] += len(boas) > 1
        conta["com observação"] += bool(observacoes)
        conta["com retificação do texto"] += bool(do_texto)
        conta["com trecho em imagem"] += bool(imagens)
        slug, meta, corpo = converter((*x["ato"][:3], texto_inteiro(x, do_texto)), x["item"], x["id"], x["bruto"], " ".join(observacoes))
        meta += [("imagens_nao_transcritas", str(len(imagens)))] if imagens else []
        conta["sem ementa"] += not dict(meta)["ementa"]
        if observacoes:
            print(f"{slug}: {' '.join(observacoes)}", flush=True)
        if a.gravar:
            md, fonte = destino(x)
            comum.gravar(md, fonte, x["bruto"], meta, corpo)
            for nome, y in [("anexo", y) for y in x["anexos"]] + [("retificacao", r) for r in x.get("retificacoes", []) + do_texto]:
                with gzip.open(fonte.replace(".html.gz", f"-{nome}-{y['id']}.html.gz"), "wb") as f:  # os originais das outras matérias, ao lado do do ato
                    f.write(y["bruto"])
            for y in imagens:
                if "arquivo" in y:
                    shutil.copyfile(arquivo_da_imagem(a.pasta, y["url"]), fonte.replace(".html.gz", "-" + y["arquivo"]))
            if imagens:
                com_imagem.append((md, meta, x, imagens))
    if com_imagem:
        registrar_pendencias(com_imagem)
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
    acervo = {pasta: datas_do_acervo(pasta) for pasta in TIPOS}
    datas = {pasta: mais_novas(d) for pasta, d in acervo.items()}
    achados = {pasta: saltos(d) + [depois_da_ultima(d, hoje)] for pasta, d in datas.items()}
    por_pasta = {pasta: {n for x, y, _, _ in lista for n in range(x, y + 1)} for pasta, lista in achados.items()}
    faltam = set().union(*por_pasta.values())
    dias = dias_dos([s for lista in achados.values() for s in lista], hoje)
    print(f"[BA] faltam { {k: sum(y - x + 1 for x, y, _, _ in v) for k, v in achados.items()} }, {len(dias)} dias a ver", flush=True)
    if not a.coletar:
        return ler_e_gravar(a, por_pasta, acervo, dias)
    todas = {n: set().union(*(d.get(n, set()) for d in acervo.values())) for n in set().union(*acervo.values())}
    conta, impressos = collections.Counter(), set()  # os números com que o Diário imprimiu, por engano, um ato que falta
    for i, (dia, do_dia) in enumerate(edicoes(a.pasta, dias, a.coletar), 1):
        for item, materias in do_dia:
            conta["edições"] += 1
            for pastas, id_, titulo in materias:
                if not de_atos(pastas, titulo):
                    continue
                numeros = numeros_do(titulo)
                if numeros and not numeros & (faltam | impressos) and all(n % AMOSTRA for n in numeros) and not RETIFICACAO.search(titulo) and not fora_de_epoca(titulo, todas, dia):
                    continue
                conta["matérias"] += 1
                arquivo = os.path.join(a.pasta, "materias", str(dia.year), f"{id_}.html.gz")
                veio = guardado(arquivo, f"{B}/apifront/portal/edicoes/publicacoes_ver_conteudo/{id_}", lambda d: len(d) > 200, a.coletar)
                conta["guardadas"] += veio is not None
                if veio and not veio.startswith("%PDF") and (not numeros or numeros & (faltam | impressos)):
                    for imagem in sem_as_imagens(veio)[1]:
                        conta["imagens" if guardar_imagem(a.pasta, imagem) else "imagens que não vieram"] += 1
                if veio and RETIFICACAO.search(titulo):  # as edições vão da mais nova à mais velha: a retificação chega antes do ato
                    with gzip.open(arquivo) as f:
                        corpo = ler_materia(f.read())[0]
                    impressos |= {x[1] for x, certo, _ in epigrafes_retificadas(corpo) if certo[1] in faltam}
        if i % 50 == 0:
            print(f"{i}/{len(dias)} {dia} {dict(conta)}", flush=True)
    print("[BA] FIM", dict(conta), flush=True)


if __name__ == "__main__":
    main()
