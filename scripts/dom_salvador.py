"""Salvador: as leis e os decretos que faltam no acervo, tirados do arquivo do Diário Oficial na prefeitura (dom.salvador.ba.gov.br).

A coleta antiga (`baixar_dioly.py`) achava as edições pela busca do Dioly, que saiu do ar, e perdia o que a busca não trazia. Aqui a lista
vem do índice do arquivo (`enderecos_dom_salvador.py --indice`), que tem todas as edições. A leitura segue as colunas da página, larga o texto
que o PDF esconde atrás do recorte das planilhas e só aceita o quadro de crédito cujas somas batem. As edições escaneadas, de antes de 18 de
maio de 2012, ficam para o `salvador_ocr.py`.

    python3 -I scripts/dom_salvador.py --pasta PASTA --baixar --de 2011-01-01 --ate 2012-12-31    # todas as do período
    python3 -I scripts/dom_salvador.py --pasta PASTA --baixar --lacunas                          # só as que podem trazer número que falta
    python3 -I scripts/dom_salvador.py --pasta PASTA            # confere e conta
    python3 -I scripts/dom_salvador.py --pasta PASTA --gravar   # e grava
    python3 -I scripts/dom_salvador.py --pasta PASTA --refazer --gravar   # e troca o texto corrido dos já publicados por este

`--pasta` guarda os PDFs e o `manifesto.jsonl`, com o endereço e o SHA-256 de cada um."""
import argparse
import bisect
import collections
import concurrent.futures
import datetime as dt
import functools
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.join(AQUI, "estados"))
import leiaute_ocr  # noqa: E402
import pendencias_integralidade  # noqa: E402
import pdf_glifos  # noqa: E402
import salvador_ocr  # noqa: E402
import votacao_ocr  # noqa: E402
from enderecos_dom_salvador import INDICE  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACERVO = os.path.join("municipais", "BA", "salvador")
CONTORNOS = os.path.join(AQUI, "dados", "contornos-de-fontes.json")  # {SHA-1 do contorno, 16 dígitos: letra}, de Times New Roman, Arial, Tahoma e Verdana
CABECALHO = 0.1  # a fração da página que o cabeçalho ocupa
PRIMEIRO = {"decretos": 21500, "leis-ordinarias": 7950, "leis-complementares": 50}  # abaixo destes, a lacuna é da coleta que não chegou lá
FOLGA = 45  # dias: a lacuna entre dois atos publicados com mais que isso de distância não diz em que edição procurar


def edicoes_do_indice(indice=INDICE):
    """As edições do índice, em ordem de data."""
    with open(indice, encoding="utf-8") as f:
        todas = {d["codigo_publico"]: d for linha in f for d in json.loads(linha)["documentos"]}
    return sorted(todas.values(), key=lambda d: (d["data_edicao"], d["titulo"]))


def do_acervo(raiz=RAIZ):
    """{pasta: {número: data da publicação mais antiga}} das leis e dos decretos já publicados."""
    return {pasta: {n: data for n, (data, _) in deles.items()} for pasta, deles in arquivos_do_acervo(raiz).items()}


def arquivos_do_acervo(raiz=RAIZ):
    """{pasta: {número: (data da publicação mais antiga, caminho dela)}}"""
    achados = {}
    for pasta, primeiro in PRIMEIRO.items():
        achados[pasta] = {}
        for onde, _, nomes in os.walk(os.path.join(raiz, ACERVO, pasta)):
            for nome in nomes:
                with open(os.path.join(onde, nome), encoding="utf-8") as f:
                    cabecalho = f.read(4000).partition("\n---\n")[0]
                numero = re.search(r'(?m)^numero: "?(\d+)"?$', cabecalho)
                data = re.search(r"(?m)^data_publicacao: (\d{4}-\d\d-\d\d)$", cabecalho)
                if numero and data and int(numero[1]) >= primeiro:
                    n = int(numero[1])
                    este = (data[1], os.path.join(onde, nome))
                    achados[pasta][n] = min(este, achados[pasta].get(n, este))
    return achados


def palavras_do_corpo(corpo):
    return list(w for x in re.split(r"[\s|*#./,;:()“”\"-]+", re.sub("[\ue000-\uf8ff]", "", corpo)) for w in [votacao_ocr.chave(x)] if w)


# o timbre da página e o título em branco do modelo do anexo, que não se vê, e que a leitura antiga punha no texto
SOBRA_DA_PAGINA = set("municipio no ano xxiv xxv decreto n anexo ao pms prefeitura municipal do de salvador programacao".split())
# o ato seguinte, no começo de um parágrafo do texto antigo e depois da assinatura; "DECRETO Nº" e "ANEXO" podem ser do próprio ato
OUTRO_ATO_NO_ANTIGO = re.compile(r"(?m)^\W{0,4}(?:DECRETOS? (?:SIMPLES|NUMERADOS|FINANCEIROS|de \d)|DESPACHOS?\b|PORTARIAS?\b|EXTRATOS?\b|LEIS\b|"
                                 r"(?:SECRETARIA|CASA CIVIL|GABINETE|PROCURADORIA|CONTROLADORIA|FUNDAÇÃO|SUPERINTENDÊNCIA)\b(?! DO PREFEITO MUNICIPAL DO SALVADOR, ))")


def perdidas(antigo, novo, edicao, numero):
    """As palavras da leitura antiga que a nova não tem, fora as sobras da página e as do ato seguinte, que a antiga às vezes traz no fim."""
    velhas, novas = palavras_do_corpo(antigo), palavras_do_corpo(novo)
    toleradas = SOBRA_DA_PAGINA | {edicao["data"][:4], *re.findall(r"\d+", f"{int(numero):,} {edicao['numero']:,} {edicao['numero']}")}

    def falta(texto):
        f = collections.Counter(palavras_do_corpo(texto)) - collections.Counter(novas)
        return {w: k for w, k in f.items() if w not in toleradas or k > 4}
    tudo = falta(antigo)
    if sum(tudo.values()) > 2:
        assinado = re.search(r"\b[A-ZÀ-Ü]{3,} Prefeit[oa]\b", antigo)
        for m in OUTRO_ATO_NO_ANTIGO.finditer(antigo, assinado.end() if assinado else len(antigo)):
            return falta(antigo[:m.start()])
    return tudo


CAMPOS_DO_ANTIGO = ("extrator", "sha256_classificador", "sha256_extrator_geometria", "sha256_texto", "sha256_pdf")


def refazer(caminho, edicao, numero, corpo):
    """(o Markdown já publicado com o texto desta leitura, ou None; o motivo de deixar o antigo). Só troca quando é a mesma edição e a leitura nova
    tem todas as palavras da antiga, a menos de 0,5%."""
    with open(caminho, encoding="utf-8") as f:
        cabecalho, _, antigo = f.read().partition("\n---\n")
    titulo, _, antigo = antigo.lstrip("\n").partition("\n")
    if f'DOM nº {edicao["numero"]} de' not in cabecalho or 'extrator: "dioly-raw' not in cabecalho:
        return None, "de outra edição ou de outro extrator"
    velhas, falta = palavras_do_corpo(antigo), perdidas(antigo, corpo, edicao, numero)
    if sum(falta.values()) > 0.005 * len(velhas) + 2:
        return None, f"faltam {sum(falta.values())} de {len(velhas)} palavras: {' '.join(list(falta)[:12])}"
    corpo += "\n"
    linhas = [ln for ln in cabecalho.split("\n") if ln.partition(":")[0] not in CAMPOS_DO_ANTIGO]
    i = next(i for i, ln in enumerate(linhas) if ln.startswith("versao_texto:")) + 1
    linhas[i:i] = ['extrator: "dom-salvador-v1"', f'sha256_pdf: "{edicao["sha256"]}"', f'sha256_texto: "{hashlib.sha256(corpo.encode()).hexdigest()}"']
    return "\n".join(linhas) + f"\n---\n\n{titulo}\n\n{corpo}", None


def nas_lacunas(edicoes, publicados):
    """As edições entre a do número anterior ao que falta e a que vem depois da do seguinte."""
    datas, quer = [e["data_edicao"] for e in edicoes], set()
    for numeros in publicados.values():
        for a, b in zip(sorted(numeros), sorted(numeros)[1:]):
            if b - a < 2:
                continue
            de, ate = sorted((numeros[a], numeros[b]))
            ate = min(ate, (dt.date.fromisoformat(de) + dt.timedelta(days=FOLGA)).isoformat())
            quer.update(range(bisect.bisect_left(datas, de), min(bisect.bisect_right(datas, ate) + 1, len(edicoes))))
    return [edicoes[i] for i in sorted(quer)]


def baixar(edicoes, pasta):
    """Baixa os PDFs que faltam, um a cada 3 segundos, e anota cada um no manifesto."""
    rede, novas, erros = RedeConformeRobots(1 / 3), 0, 0
    os.makedirs(pasta, exist_ok=True)
    for i, e in enumerate(edicoes, 1):
        destino = os.path.join(pasta, e["titulo"].replace("/", "-") + ".pdf")
        if os.path.exists(destino):
            continue
        try:
            status, bruto = rede.get(e["pdf_url"], timeout=300)[:2]
            if status != 200 or bruto[:4] != b"%PDF":
                raise OSError(f"HTTP {status}, {len(bruto)} bytes")
        except OSError as erro:
            erros += 1
            print(e["titulo"], repr(erro)[:140], flush=True)
            if erros > 10:
                raise SystemExit("parei: erros demais")
            time.sleep(60)
            continue
        with open(destino + ".parte", "wb") as f:
            f.write(bruto)
        os.replace(destino + ".parte", destino)
        with open(os.path.join(pasta, "manifesto.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"titulo": e["titulo"].replace("/", "-"), "numero": e["numero_edicao"], "data": e["data_edicao"], "url": e["pdf_url"],
                                "sha256": hashlib.sha256(bruto).hexdigest(), "bytes": len(bruto)}, ensure_ascii=False) + "\n")
        novas += 1
        if novas % 50 == 0:
            print(dt.datetime.now().strftime("%H:%M:%S"), i, "de", len(edicoes), "erros", erros, flush=True)
    print("FIM", dt.datetime.now().strftime("%F %T"), novas, "baixadas; erros", erros, flush=True)


# --- o PDF digital ---

SINAL_DE_MAPA = "\u2690"  # seta ou ponto do desenho de um mapa (fontes MapInfoArrows e MapSymbols)
SIMBOLOS = {"\uf020": " ", "\uf0b7": "•", "\uf0a7": "▪", "\uf0d8": "➢", "\uf0fc": "✓"}  # códigos próprios da Symbol e da Wingdings


def com_letras(bruto):
    """(PDF com o mapa de letras certo, contornos desconhecidos). O anexo de crédito traz a Times New Roman com um mapa falso, de
    caracteres de uso privado; o contorno de cada glifo diz que letra ele é (`pdf_glifos.py`)."""
    import io
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, StreamObject
    with open(CONTORNOS, encoding="utf-8") as f:
        conhecidos = json.load(f)
    escritor, trocadas, estranhos = PdfWriter(clone_from=PdfReader(io.BytesIO(bruto), strict=False)), 0, 0
    for nome, fonte, embutida in pdf_glifos.fontes_compostas(escritor):
        if not embutida or "/ToUnicode" not in fonte:
            continue
        falso = pdf_glifos.ler_tounicode(fonte["/ToUnicode"].get_object().get_data())
        if not any("\ue000" <= c <= "\uf8ff" for c in falso.values()):
            continue
        desenhos, mapa = pdf_glifos.contornos(embutida), dict(falso)
        for codigo, dito in falso.items():
            if not "\ue000" <= dito <= "\uf8ff":
                continue
            desenho = desenhos[codigo].rstrip(b"\0") if codigo < len(desenhos) else b""
            letra = conhecidos.get(hashlib.sha1(desenho).hexdigest()[:16]) if desenho else " "
            if letra is None:
                letra = SINAL_DE_MAPA if str(nome).startswith("Map") else SIMBOLOS.get(dito)
            estranhos += letra is None
            mapa[codigo] = letra or "\ufffd"
        fluxo = StreamObject()
        fluxo.set_data(pdf_glifos.escrever_tounicode(mapa))
        fonte[NameObject("/ToUnicode")] = escritor._add_object(fluxo)
        trocadas += 1
    if not trocadas:
        return bruto, 0
    saida = io.BytesIO()
    escritor.write(saida)
    return saida.getvalue(), estranhos


PALAVRA = re.compile(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>')


def caixas_das_palavras(pdf):
    saida = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    for parte in saida.split("<page ")[1:]:
        largura, altura = map(float, re.match(r'width="([\d.]+)" height="([\d.]+)"', parte).groups())
        yield largura, altura, [(*map(float, m.groups()[:4]), html.unescape(m[5])) for m in PALAVRA.finditer(parte)]


def deslocamento(palavras, vistas):
    """Quanto somar ao x e ao y do PDF refeito, que perde a margem de corte da página: a mediana nas palavras que só aparecem uma vez."""
    unicas = [{p[4]: p for p in lista if conta[p[4]] == 1} for lista in (palavras, vistas) for conta in [collections.Counter(p[4] for p in lista)]]
    pares = [(p, unicas[1][w]) for w, p in unicas[0].items() if w in unicas[1]]
    if not pares:
        return 0, 0
    return (sorted(p[0] - v[0] for p, v in pares)[len(pares) // 2], sorted((p[1] + p[3] - v[1] - v[3]) / 2 for p, v in pares)[len(pares) // 2])


def palavras_das_paginas(bruto):
    """[(largura, altura, [(x0, y0, x1, y1, palavra)])] de cada página, pelo pdftotext. O Diário cola planilhas recortadas, e o PDF guarda a
    parte que não se vê por cima do texto vizinho; o pdftocairo refaz o arquivo sem ela. As letras vêm do original, porque o refeito perde
    o mapa de algumas fontes: do refeito se usa só onde há palavra."""
    with tempfile.TemporaryDirectory() as pasta:
        entrada, visivel = os.path.join(pasta, "entrada.pdf"), os.path.join(pasta, "visivel.pdf")
        with open(entrada, "wb") as f:
            f.write(bruto)
        subprocess.run(["pdftocairo", "-pdf", entrada, visivel], capture_output=True, check=True)
        paginas = []
        for (largura, altura, palavras), (_, _, vistas) in zip(caixas_das_palavras(entrada), caixas_das_palavras(visivel)):
            dx, dy = deslocamento(palavras, vistas)
            lugares = collections.defaultdict(list)
            for v in vistas:
                v = (v[0] + dx, v[1] + dy, v[2] + dx, v[3] + dy, v[4])
                lugares[round((v[1] + v[3]) / 16)].append(v)

            def se_ve(p):  # a altura da caixa muda com a fonte do refeito; o x, não
                meio = (p[1] + p[3]) / 2
                return any(abs((v[1] + v[3]) / 2 - meio) < 5 and v[0] < p[2] and v[2] > p[0]
                           and ("\ufffd" in v[4] or v[4] in p[4] or p[4] in v[4])
                           and (abs(v[0] - p[0]) < 2 or abs(v[2] - p[2]) < 2 or v[0] < p[0] and p[2] < v[2])
                           for k in (-1, 0, 1) for v in lugares[round(meio / 8) + k])
            paginas.append((largura, altura, [p for p in palavras if se_ve(p)]))
    return paginas


ROTULO_SO = re.compile(r"Art(?:igo|\.)?|§§?|Par[áa]grafo")


def fileiras(palavras):
    """As palavras em linhas, cada uma da esquerda para a direita. Letras de tamanhos diferentes na mesma altura não são da mesma linha: o
    rodapé do quadro encosta na epígrafe do decreto seguinte."""
    linhas = []
    for p in sorted(palavras, key=lambda p: ((p[1] + p[3]) / 2, p[0])):
        meio, alto = (p[1] + p[3]) / 2, p[3] - p[1]
        for f in reversed(linhas[-6:]):
            if abs(f[0] - meio) < 0.35 * min(alto, f[1]) and max(alto, f[1]) < 1.25 * min(alto, f[1]):
                f[2].append(p)
                break
        else:
            linhas.append((meio, alto, [p]))
    saida = []
    for _, _, f in linhas:
        f.sort()
        grupos = collections.defaultdict(list)
        for p in f:
            grupos[next((g for g in grupos if abs(g - (p[3] - p[1])) < 0.5), p[3] - p[1])].append(p)
        epigrafe = next((g for g in grupos.values() if salvador_ocr.EPIGRAFE.match(" ".join(p[4] for p in g))), None) if len(grupos) > 1 else None
        resto = [p for p in f if p not in epigrafe] if epigrafe else []
        if epigrafe and re.fullmatch(r"(?:de )?(?:de \S+ )?(?:de )?\d{4}", " ".join(p[4] for p in resto)):  # o ano em corpo maior
            epigrafe, resto = f, []
        saida += [resto, epigrafe] if epigrafe else [f]
    return [f for f in saida if f]


def pedacos(fileira, da_pagina=False):
    """[(x0, y0, x1, y1, texto)]: as palavras seguidas da linha, até um vão maior que o de entre palavras. Na linha da página inteira, que
    pode ter as duas colunas, o vão entre elas não se confunde com o da prosa justificada."""
    vaos = sorted(b[0] - a[2] for a, b in zip(fileira, fileira[1:]))
    # na linha justificada de prosa, o branco entre as palavras é grande, mas é o mesmo na linha toda
    prosa = not da_pagina and len(fileira) >= 6 and sum(p[4].islower() for p in fileira) >= 0.4 * len(fileira)
    folga, juntos = 2.2 * vaos[len(vaos) // 2] if prosa else 0, []
    for p in fileira:
        antes = juntos[-1][-1] if juntos else None
        if antes and (p[0] - antes[2] <= max(folga, 0.9 * min(p[3] - p[1], antes[3] - antes[1])) or ROTULO_SO.fullmatch(antes[4])):
            juntos[-1].append(p)
        else:
            juntos.append([p])
    return [(j[0][0], min(p[1] for p in j), max(p[2] for p in j), max(p[3] for p in j), " ".join(p[4] for p in j)) for j in juntos]


ORGAO = re.compile(r"[OÓ]RG[ÃA]O ?: ?\d\d")
PE_DO_QUADRO = re.compile(r"(?:SUB-?)?TOTAL\b")
CABECA_DO_QUADRO = re.compile(r"\(R\$ ?1[.,]00\)$|Valores em R\$|PAG ?: ?\d|(?:APROVADO|ALTERADO|PROGRAMAÇÃO|PREFEITURA MUN)\b")


def pecas_da_pagina(largura, altura, palavras, aberto=False):
    """([(largura da peça, altura da página, fileiras)], se um quadro largo passa para a página seguinte) na ordem da leitura: a coluna esquerda e a direita entre duas faixas que atravessam
    a página. O x de cada palavra passa a contar da margem da peça, para o quadro que continua na coluna seguinte."""
    palavras = [p for p in palavras if p[1] > CABECALHO * altura]
    todos = [q for f in fileiras(palavras) for q in pedacos(f, True)]
    if not todos:
        return [], aberto

    def cruzam(x):
        return [p for p in todos if p[0] < x - 0.004 * largura and p[2] > x + 0.004 * largura]
    def em_faixas(alturas):
        faixas = []
        for y0, y1 in sorted(alturas):
            if faixas and y0 - faixas[-1][1] < 0.07 * altura:
                faixas[-1][1] = max(y1, faixas[-1][1])
            else:
                faixas.append([y0, y1])
        return faixas
    posicoes = [largura * k / 500 for k in range(215, 286)]
    # o custo de cada posição é a altura da página em que as colunas não valem; fora do meio, ela só ganha com menos da metade, porque ali o
    # recuo dos parágrafos e as colunas de uma tabela deixam menos linhas cruzarem
    custos = [sum(b - a for a, b in em_faixas((p[1], p[3]) for p in cruzam(x))) for x in posicoes]
    custos = [c if 0.485 <= x / largura <= 0.52 else 2 * c + 0.05 * altura for x, c in zip(posicoes, custos)]
    melhores = [x for x, c in zip(posicoes, custos) if c < min(custos) + 1]
    calha = melhores[len(melhores) // 2]

    def duas_colunas(p):
        """As linhas das duas colunas quase encostadas: nenhuma palavra passa pela calha, e o branco nela é maior que o dos outros vãos."""
        dela = sorted(q for q in palavras if p[0] - 1 <= q[0] and q[2] <= p[2] + 1 and p[1] - 1 <= q[1] and q[3] <= p[3] + 1)
        vaos = [(b[0] - a[2], a[2] <= calha + 3 and b[0] >= calha - 3) for a, b in zip(dela, dela[1:])]
        outros = sorted(v for v, na_calha in vaos if not na_calha)
        return any(na_calha and outros and v > 1.5 * outros[len(outros) // 2] and v > outros[-1] for v, na_calha in vaos)
    faixas = em_faixas((p[1], p[3]) for p in cruzam(calha) if not duas_colunas(p))
    # o quadro do plano de aplicação vai de "ORGÃO:", na margem esquerda, ao total, na metade direita, mesmo que nenhuma linha atravesse
    for orgao in (p for p in todos if ORGAO.match(p[4]) and p[0] < 0.2 * largura):
        abaixo = sorted((p for p in todos if p[1] > orgao[1]), key=lambda p: p[1])
        total = next((p for p in abaixo if PE_DO_QUADRO.match(p[4]) or salvador_ocr.EPIGRAFE.match(p[4])), None)
        if total and total[0] > calha and PE_DO_QUADRO.match(total[4]):
            faixas.append([orgao[1], total[3]])
        elif not total and any(p[4].startswith("APROVADO") and p[0] > calha and p[1] < orgao[1] + 60 for p in abaixo):
            faixas.append([orgao[1], altura])
    for p in todos:  # só o cabeçalho do quadro largo coube no pé da página
        if (p[4].startswith("APROVADO") and p[0] > calha and any(q[0] < calha and abs(q[1] - p[1]) < 25 and q[4].startswith(("U.O", "CÓDIGO", "PROGRAMAÇÃO")) for q in todos)
                and not any(q[1] > p[1] and (PE_DO_QUADRO.match(q[4]) or salvador_ocr.EPIGRAFE.match(q[4])) for q in todos)):
            faixas.append([p[1] - 20, altura])
    if aberto:  # o quadro largo que vem da página anterior vai do alto até o total
        total = next((p for p in sorted(todos, key=lambda p: p[1]) if PE_DO_QUADRO.match(p[4]) or salvador_ocr.EPIGRAFE.match(p[4])), None)
        if total and total[0] > calha and PE_DO_QUADRO.match(total[4]):
            faixas.append([0, total[3]])
    for faixa in faixas:  # a linha do total e a da moeda são do quadro largo, embora não atravessem a página
        for p in sorted(todos, key=lambda p: p[1]):
            if PE_DO_QUADRO.match(p[4]) and -2 < p[1] - faixa[1] < 0.03 * altura:
                faixa[1] = p[3]
        for p in sorted(todos, key=lambda p: -p[1]):
            if CABECA_DO_QUADRO.match(p[4]) and -2 < faixa[0] - p[3] < 0.03 * altura:
                faixa[0] = p[1]
    faixas.sort()
    for i in reversed(range(len(faixas) - 1)):
        if faixas[i + 1][0] <= faixas[i][1] + 1:
            faixas[i][1] = max(faixas[i][1], faixas.pop(i + 1)[1])
    pecas, antes = [], 0
    for y0, y1 in faixas + [[altura, altura]]:
        entre = [p for p in palavras if antes <= (p[1] + p[3]) / 2 < y0]
        pecas += [([p for p in entre if p[0] < calha], 0, calha), ([p for p in entre if p[0] >= calha], calha, largura)]
        pecas.append(([p for p in palavras if y0 <= (p[1] + p[3]) / 2 < y1], 0, largura))
        antes = y1
    return [(b - a, altura, fileiras([(p[0] - a, p[1], p[2] - a, *p[3:]) for p in peca])) for peca, a, b in pecas if peca], any(f[1] >= altura for f in faixas)


def linhas_das_pecas(paginas, quadros):
    """Por página, [linhas (leiaute_ocr.Linha) de cada peça]. O quadro reconhecido vai para `quadros`, e fica no lugar dele a marca."""
    pecas, aberto = [], False
    for n, pagina in enumerate(paginas):
        desta, aberto = pecas_da_pagina(*pagina, aberto)
        pecas += [[n, *p] for p in desta]
    saida = [[] for _ in paginas]
    for k, (n, largura, altura, linhas) in enumerate(pecas):
        i = 0
        while i < len(linhas):
            achado = quadro_em(linhas[i:], [p[3] for p in pecas[k + 1:k + 9]])
            if achado:
                x0, y0, x1, y1 = linhas[i][0][0], linhas[i][0][1], linhas[i][-1][2], linhas[i][0][3]
                quadros.append(achado[0])
                gastas, aqui = achado[1], len(linhas) - i
                linhas[i:i + gastas] = [[(x0, y0, x1, y1, MARCA_DO_QUADRO.format(len(quadros) - 1))]]
                for seguinte in pecas[k + 1:]:  # o resto do quadro sai das peças seguintes
                    gastas -= aqui
                    if gastas <= 0:
                        break
                    aqui = len(seguinte[3])
                    del seguinte[3][:gastas]
            i += 1
        prontas = [leiaute_ocr.Linha([
            leiaute_ocr.Caixa(x0 / largura, y0 / altura, (x1 - x0) / largura, (y1 - y0) / altura, 1.0, 0.0, (y1 - y0) / altura, texto)
            for x0, y0, x1, y1, texto in pedacos(f)]) for f in linhas]
        for i in range(len(prontas) - 1):  # o total do quadro que encosta na epígrafe seguinte vem antes dela
            if salvador_ocr.EPIGRAFE.match(prontas[i].texto) and prontas[i + 1].texto.startswith("TOTAL GERAL"):
                prontas[i], prontas[i + 1] = prontas[i + 1], prontas[i]
        if prontas:
            saida[n].append(prontas)
    return saida


# --- o quadro dos decretos de crédito ---

DOTACAO = re.compile(r"(\d\d)\. ?(\d{3})\. ?(\d{3,4})\. ?(\d\d ?\d\d(?:\d\d)?)")
VALOR = re.compile(r"\d{1,3}(?:\.\d{3})*(?:,\d\d)?")
LINHA_DO_QUADRO = re.compile(rf"(.*?) ?({DOTACAO.pattern}) (\d\.\d\.\d\d\.\d\d(?:\.\d\d)?) ([\d.]{{3,8}})")
MARCA_DO_QUADRO = "QUADRO\u27e6{}\u27e7"
MODELOS = (("SUPLEMENTAÇÃO", "ANULAÇÃO", "Suplementação", "Anulação"), ("ALOCAÇÃO", "REDUÇÃO", "Alocação", "Redução"))


def inteiro(valor):
    return int(re.sub(r"\D", "", valor.partition(",")[0]) or 0) * 100 + int(valor.partition(",")[2] or 0)


CABECALHO_DO_QUADRO = re.compile(r"(?:UNIDADE|ATIVIDADE|DE|DA|DESPESA|ÓRGÃO|PROJETO|ELEMENTO|FONTE|ALOCAÇÃO|REDUÇÃO|SUPLEMENTAÇÃO|ANULAÇÃO|/|Valores|em|R\$|1,00|PAG ?: ?\d+| )+")
ELEMENTO = re.compile(r"\d\.\d\.\d\d\.\d\d(?:\.\d\d)?")


def sem_partidas(fileira):
    """A linha do quadro com os números partidos ("9.60 0", "00 0") de novo inteiros: entre os pedaços quase não há branco."""
    saida = []
    for p in fileira:
        antes = saida[-1] if saida else None
        if antes and p[0] - antes[2] < 0.12 * (p[3] - p[1]) and re.fullmatch(r"[\d.]+", antes[4]) and re.fullmatch(r"[\d.]+", p[4]):
            saida[-1] = (*antes[:2], p[2], antes[3], antes[4] + p[4])
        else:
            saida.append(p)
    return saida


def divisa_dos_valores(fileira):
    """(modelo, x onde começam os valores, x entre as duas colunas deles) da linha do cabeçalho do quadro de crédito."""
    for modelo in MODELOS:
        mais, menos = (next((p for p in fileira if p[4] == nome), None) for nome in modelo[:2])
        if mais and menos:
            return modelo, mais[0] - (mais[2] - mais[0]) * 0.3, (mais[2] + menos[0]) / 2
    return None


def quadro(linhas):
    """(o anexo do decreto de crédito em Markdown, com uma coluna para cada campo, e quantas linhas ele ocupa), ou None quando não é desse
    modelo ou as somas não batem: a de cada SUB-TOTAL com as linhas do órgão, e a do TOTAL GERAL com os subtotais."""
    if not linhas[0][0][4].startswith("PREFEITURA") or not any(p[4].startswith("MUN.") for p in linhas[0]):
        return None
    cabeca = next((i for i, f in enumerate(linhas[:8]) if divisa_dos_valores(f)), None)
    if cabeca is None:
        return None
    modelo, comeco, divisa = divisa_dos_valores(linhas[cabeca])
    prontas, soma, total, orgao, elemento, i, certas, somas, tudo = [], [0, 0], [0, 0], None, "", cabeca, 0, 0, [0, 0]
    while not prontas or prontas[-1][0] != "TOTAL GERAL":
        i += 1
        if i >= len(linhas):
            return None
        fileira, valores = sem_partidas(linhas[i]), ["", ""]
        if divisa_dos_valores(fileira):
            _, comeco, divisa = divisa_dos_valores(fileira)
            continue
        while fileira and VALOR.fullmatch(fileira[-1][4]) and (fileira[-1][0] + fileira[-1][2]) / 2 > comeco:
            p = fileira.pop()
            coluna = (p[0] + p[2]) / 2 > divisa
            valores[coluna] = p[4] + valores[coluna]
        antes = " ".join(p[4] for p in fileira)
        if not any(valores):
            if antes.startswith("PREFEITURA MUN.") and re.search(r"PAG ?: ?1\b", antes):  # já é outro quadro
                return None
            if CABECALHO_DO_QUADRO.fullmatch(antes) or re.match(r"PREFEITURA MUN\.|ANEXO AO DECRETO|(?:ALTERA O )?QUADRO DE DETALHAMENTO", antes):
                continue
            if ELEMENTO.fullmatch(antes):  # a célula que ficou uma linha acima
                elemento = antes
                continue
            if orgao and re.fullmatch(r"[A-ZÀ-Ü0-9 ./-]{2,40}", antes) and not re.search(r"TOTAL|DECRETO", antes):  # o resto do nome do órgão
                orgao[0] = f"{orgao[0]} {antes}".strip()
                continue
            return None
        if not all(VALOR.fullmatch(v) for v in valores if v):
            return None
        numeros, rotulo = [inteiro(v) for v in valores], re.sub(r"[\s:-]", "", antes)
        if rotulo in ("SUBTOTAL", "TOTALGERAL", "TOTAL"):
            certas += numeros in ([soma] if rotulo == "SUBTOTAL" else [total, tudo])
            somas += 1
            prontas.append(["SUB-TOTAL" if rotulo == "SUBTOTAL" else "TOTAL GERAL", "", "", "", *valores])
            if rotulo == "SUBTOTAL":
                soma, total = [0, 0], [a + b for a, b in zip(total, numeros)]
            continue
        if elemento and not ELEMENTO.search(antes):
            antes, elemento = DOTACAO.sub(lambda m: f"{m[0]} {elemento}", antes), ""
        m = LINHA_DO_QUADRO.fullmatch(antes)
        if not m and i + 1 < len(linhas):  # as células da mesma linha em alturas um pouco diferentes
            junta = " ".join(p[4] for p in sem_partidas(sorted(fileira + linhas[i + 1])))
            m = LINHA_DO_QUADRO.fullmatch(junta)
            i += bool(m)
        if not m:
            return None
        soma, tudo = ([a + b for a, b in zip(conta, numeros)] for conta in (soma, tudo))
        prontas.append([m[1], ".".join(DOTACAO.fullmatch(m[2]).groups()).replace(" ", ""), m[7], m[8], *valores])
        orgao = prontas[-1]
    if certas < somas - max(1, somas // 5):  # uma soma errada é da própria publicação; várias, da leitura
        return None
    titulo = re.sub(r"\s*PREFEITURA MUN\. D[OE] SALVADOR\s*|\s*PAG ?: ?\d+\s*|\s*Valores em R\$ *1,00\s*|ÓRGÃO.*", " ",
                    " ".join(p[4] for f in linhas[:cabeca] for p in f))
    return (f"PREFEITURA MUN. DO SALVADOR - {' '.join(titulo.split())}\n\nValores em R$ 1,00\n\n"
            f"| Órgão/Unidade | Projeto/Atividade | Elemento de despesa | Fonte | {modelo[2]} | {modelo[3]} |\n| --- | --- | --- | --- | ---: | ---: |\n"
            + "\n".join("| " + " | ".join(ln) + " |" for ln in prontas)), i + 1


CODIGO_DO_PLANO = re.compile(r"\d\d\.\d{3}\.\d{3}\.\d{4}")


def plano(linhas):
    """(o quadro do plano de aplicação bimestral em Markdown, e quantas linhas ele ocupa), ou None quando não é desse modelo ou os valores
    não somam o total do órgão. As células têm várias linhas; cada palavra vai para a coluna em que está e para o item que começa acima."""
    fim = next((i for i, f in enumerate(linhas[1:150], 1) if any(p[4] == "TOTAL" for p in f)), None)
    if fim is None or any(salvador_ocr.EPIGRAFE.match(" ".join(p[4] for p in f)) for f in linhas[:fim]):
        return None
    if fim + 1 < len(linhas) and linhas[fim + 1] and all(VALOR.fullmatch(p[4]) for p in linhas[fim + 1]) and linhas[fim + 1][0][1] - linhas[fim][0][1] < 9:
        fim += 1
    palavras = [p for f in linhas[1:fim + 1] for p in f if not any("Data/Hora" in q[4] for q in f)]
    aprovado, alterado = (next((p for p in palavras if p[4] == nome), None) for nome in ("APROVADO", "ALTERADO"))
    codigos = sorted((p for p in palavras if CODIGO_DO_PLANO.fullmatch(p[4])), key=lambda p: p[1])
    fontes = [p for p in palavras if re.match(r"\d{3} ?-", p[4]) and codigos and p[0] > codigos[0][2]]
    if not aprovado or not codigos or not fontes:
        return None
    x_fonte, x_valor = min(p[0] for p in fontes) - 2, aprovado[0] - 25
    divisa = (aprovado[2] + alterado[0]) / 2 if alterado else 1e9
    y_total = next(p[1] for p in palavras if p[4] == "TOTAL")
    itens, total = [[c[1], "", c[4], [], [], ["", ""]] for c in codigos], ["", ""]
    rotulos = {"APROVADO", "ALTERADO", "PROGRAMAÇÃO", "U.O", "U.O.", "CÓDIGO", "DENOMINAÇÃO", "FONTE", "(R$", "1.00)", "1,00)"}
    nome = [p[4] for p in linhas[0]]
    for p in sorted(palavras, key=lambda p: (round(p[1]), p[0])):
        if p[4] in rotulos or p in codigos:
            continue
        if p[1] < codigos[0][1] - 4:
            nome.append(p[4])
            continue
        e_valor = (p[0] + p[2]) / 2 > x_valor and VALOR.fullmatch(p[4])
        if abs(p[1] - y_total) < min(7, abs(p[1] - itens[-1][0])) and (e_valor or re.fullmatch(r"TOTAL|D[OE]|[OÓ]RG[ÃA]O|GERAL", p[4])):
            if e_valor:
                total[(p[0] + p[2]) / 2 > divisa] += p[4]
            continue
        item = next(i for i in reversed(itens) if i[0] - 4 <= p[1])
        if e_valor:
            item[5][(p[0] + p[2]) / 2 > divisa] += p[4]
        elif re.fullmatch(r"\d{6}", p[4]) and abs(p[1] - item[0]) < 3 and not item[1]:
            item[1] = p[4]
        else:
            na_linha = next((f[0] for f in fontes if abs(f[1] - p[1]) < 3), x_fonte)  # "Administrativos -" pode encostar na fonte
            item[4 if p[0] >= na_linha - 1 else 3].append(p[4])
    colunas = 2 if alterado else 1
    if any(":" in w for i in itens for w in i[3]):  # outra peça por cima
        return None
    if any(sum(inteiro(i[5][k]) for i in itens) != inteiro(total[k]) for k in range(colunas)) or not any(total):
        return None
    nome = " ".join(w for w in nome if w not in rotulos)
    return (f"{nome}\n\n(R$ 1,00)\n\n| U.O. | Código | Denominação | Fonte | Aprovado |{' Alterado |' if alterado else ''}\n"
            f"| --- | --- | --- | --- | ---: |{' ---: |' if alterado else ''}\n"
            + "\n".join(f"| {i[1]} | {i[2]} | {' '.join(i[3])} | {' '.join(i[4])} | " + " | ".join(i[5][:colunas]) + " |" for i in itens)
            + "\n| TOTAL DO ÓRGÃO |  |  |  | " + " | ".join(total[:colunas]) + " |"), fim + 1


def quadro_em(linhas, seguintes):
    """O quadro que começa na primeira linha, com as peças seguintes quando ele não acaba nesta."""
    leitor = quadro if linhas[0][0][4].startswith("PREFEITURA") else plano if ORGAO.match(" ".join(p[4] for p in linhas[0])) else None
    if not leitor:
        return None
    todas, gastas = list(linhas), list(range(1, len(linhas) + 1))  # gastas[i]: quantas linhas das peças vão até a linha i de `todas`
    for n in range(len(seguintes) + 1):
        achado = leitor(todas)
        if achado:
            return achado[0], gastas[achado[1] - 1]
        if n == len(seguintes) or seguintes[n] and salvador_ocr.EPIGRAFE.match(" ".join(p[4] for p in seguintes[n][0])):
            return None
        novas, inicio = sem_repeticao(todas, seguintes[n])
        base = len(linhas) + sum(map(len, seguintes[:n])) + inicio
        todas, gastas = todas + novas, gastas + [base + k + 1 for k in range(len(novas))]
    return None


def sem_repeticao(linhas, seguinte):
    """(as linhas da peça seguinte que ainda não vieram, com o x das colunas do quadro, e quantas ficaram de fora). O Diário corta a mesma
    planilha em dois pedaços, e o PDF guarda em cada um as linhas que não se veem."""
    textos = [" ".join(p[4] for p in f) for f in linhas]
    novos, inicio = [" ".join(p[4] for p in f) for f in seguinte], 0
    if len(textos) > 1 and len(novos) > 1:
        for a in range(len(novos) - 1):  # a última linha que já veio, com a de antes dela
            if textos[-2:] == novos[a:a + 2]:
                inicio = a + 2

    def x_do_elemento(peca):
        xs = sorted(p[0] for f in peca for p in f if ELEMENTO.fullmatch(p[4]) or CODIGO_DO_PLANO.fullmatch(p[4]))
        return xs[len(xs) // 2] if xs else None
    antes, agora = x_do_elemento(linhas[-60:]), x_do_elemento(seguinte[:60])
    dx = antes - agora if antes is not None and agora is not None else 0
    return [[(p[0] + dx, p[1], p[2] + dx, *p[3:]) for p in f] for f in seguinte[inicio:]], inicio


# o que vem depois das assinaturas e não é anexo do ato
OUTRO_ATO = re.compile(r"^\W{0,3}(?:DECRETOS?\b|LEIS?\b(?! DE DIRETRIZES| ORÇAMENT)|PORTARIAS?\b|RESOLU[ÇC]|INSTRU[ÇC]|EXTRATOS?\b|AVISOS?\b|EDITA(?:L|IS)\b|ERRATA\b|RETIFICA|COMUNICADO\b|ATOS?\b|"
                       r"DESPACHOS?\b|SECRETARIA\b|CASA CIVIL|GABINETE\b|PROCURADORIA|CONTROLADORIA|FUNDA[ÇC][ÃA]O|SUPERINTEND|LEGISLATIVO|EXECUTIVO)")
ANEXO = re.compile(r"^\W{0,3}(?:ANEXOS?|TABELAS?|QUADROS?|REGULAMENTO|REGIMENTO|ESTATUTO|PLANO)\b", re.I)


# "ANEXO AO DECRETO Nº 23.376/2012", e o título do ato repetido antes do anexo, que recebe a marca para não passar por outro ato
MARCA_DO_TITULO = "\x1d"
TITULO_REPETIDO = re.compile(r"(?mi)^(DECRETO N[º°o.]* ?[\d.]+ ?(?:/ ?\d{4}|de [^\n]{8,30}\d{4})\s*\n\s*ANEXO\b)")
ANEXO_NUMERADO = re.compile(rf"(?:ANEXC?O\s*(?:[ÚU]NICO\s*)?(?:AO|DO)\s*|{MARCA_DO_TITULO})DECRETO\s*N[º°o.]*\s*([\d.]+)?", re.I)
VALOR_DO_DECRETO = re.compile(r"(?i)no valor (?:total )?de R\$ ?([\d. ]+(?:, ?\d\d)?)")
TOTAL_DO_QUADRO = re.compile(r"\| TOTAL GERAL \|(?:[^|\n]*\|){3} *([\d.]+(?:,\d\d)?)? *\|")


def partes(bloco):
    """(o ato até as assinaturas, os anexos [(número ou "", texto)] que vêm depois delas, e o que vem antes do primeiro anexo numerado)."""
    ato, _, resto = bloco.partition(salvador_ocr.FIM)
    corte = ANEXO_NUMERADO.search(ato)
    if corte and salvador_ocr.PREFEITO.search(ato[:corte.start()]):
        ato, resto = ato[:corte.start()], ato[corte.start():] + resto
    soltos, anexos, atual, antes = [], [], None, ""
    for p in filter(None, map(str.strip, re.split(r"\n\s*\n", resto.replace(salvador_ocr.FIM, "")))):
        numerado = ANEXO_NUMERADO.match(p)
        if numerado:
            atual = [p]
            anexos.append((re.sub(r"\D", "", numerado[1] or ""), atual))
        elif OUTRO_ATO.match(p) or GENTE.search(f"{antes}\n{p}"):
            atual = None
            if not anexos:
                break
        elif atual is not None:
            atual.append(p)
        elif not anexos:
            soltos.append(p)
        antes = p.rpartition("\n")[2]
    return ato.strip(), [(n, "\n\n".join(a)) for n, a in anexos], soltos


# o nome em maiúsculas e, na linha de baixo, só o cargo: a assinatura de outro ato
GENTE = re.compile(r"(?m)^[A-ZÀ-Ü][A-ZÀ-Ü .]{7,50}\n(?:Prefeit[oa](?:,? em exerc[íi]cio)?|Secret[áa]ri[oa] [^.;\n]{3,90}|Chefe da Casa Civil)\W*$")


def com_anexos(blocos):
    """[(ato, [anexos])] de [(número, bloco)]. O anexo vai para o decreto do número que traz, esteja onde estiver na edição: a diagramação às
    vezes o põe longe. O que vem logo depois das assinaturas de um decreto sem anexo e traz o número de quem já tem o seu, ou de ninguém,
    é dele: o número errado é da própria publicação."""
    lidos = [(numero, *partes(bloco)) for numero, bloco in blocos]
    donos = {numero: i for i, (numero, _, _, _) in enumerate(lidos) if numero}
    seus = [[a for n, a in anexos if n == numero] for numero, _, anexos, _ in lidos]
    for i, (numero, ato, anexos, soltos) in enumerate(lidos):
        for k, (n, a) in enumerate(anexos):
            if n == numero:
                continue
            dono = donos.get(n)
            if dono is not None and not seus[dono]:
                seus[dono].append(a)
            elif not seus[i] and k == 0:
                seus[i].append(a)
        if not seus[i] and soltos and (ANEXO.match(soltos[0]) or salvador_ocr.TEM_ANEXO.search(ato)):
            seus[i].append("\n\n".join(soltos))
    return [(ato, list(dict.fromkeys(a))) for (_, ato, _, _), a in zip(lidos, seus)]


def frase_cortada(corpo):
    """O começo do parágrafo que continua uma frase interrompida por outra peça da página, ou None."""
    prosa, depois_da_tabela = "", False
    for este in re.split(r"\n\n+", corpo):
        if este.startswith("|"):
            depois_da_tabela = True
            continue
        if (prosa and re.match(r"(?!considerando|cdf|crf|secret[áa]ri[oa] )[a-zà-ú]{2,}[ ,]", este) and not re.search(r"[;:–-]$", prosa)
                and (not depois_da_tabela or len(prosa) > 80 and not re.search(r"[.)]$", prosa))):  # senão, é o resto de uma célula
            return este[:60]
        prosa, depois_da_tabela = este, False
    return None


def sem_quadro_lido(corpo):
    """O anexo traz um quadro de crédito ou do plano de aplicação que a leitura não fechou, ou o desenho de um mapa."""
    return (corpo.count("PREFEITURA MUN.") != corpo.count("| Órgão/Unidade |") or SINAL_DE_MAPA in corpo or "\ufffd" in corpo
            or len(re.findall(r"(?m)^[^|\n]*[OÓ]RG[ÃA]O: ?\d", corpo)) != corpo.count("| U.O. | Código |") or "TOTAL DO ÓRGÃO\n\n" in corpo + "\n\n")


def falta_no_anexo(corpo):
    """O motivo de reter o decreto de crédito cujo quadro soma outro valor, que é o de outro decreto; ou None."""
    dito, somado = VALOR_DO_DECRETO.search(corpo), TOTAL_DO_QUADRO.findall(corpo)
    if dito and somado and "Suplementação" in corpo:
        a, b = inteiro(dito[1].replace(" ", "")), max(inteiro(v) for v in somado)
        if a != b and sorted(str(a).rstrip("0")) != sorted(str(b).rstrip("0")):  # algarismo trocado ou ponto a mais é erro da publicação
            return f"o decreto diz {a / 100:.2f}, e o quadro soma {b / 100:.2f}"
    return None


def falta_o_quadro(corpo):
    """O decreto de crédito ou do plano de aplicação sem o quadro, que às vezes é um desenho na página, ou o texto que acaba no título do anexo."""
    ementa, fim = " ".join(corpo.split("\n\n")[:3]), corpo.rstrip().rpartition("\n\n")[2]
    return bool(re.search(r"(?i)\b(?:aprova|altera)\w* o plano de aplica", ementa) and "| U.O. | Código" not in corpo
                or re.search(r"(?i)cr[ée]dito adicional|quadro de detalhamento", ementa) and "| Órgão/Unidade |" not in corpo
                or re.match(r"\W{0,4}ANEXO\b[^\n;]{0,60}\W*$", fim, re.I) or re.search(r"(?mi)^\W{0,3}escala:? *1 ?[:/] ?\d", corpo))


CARGO = r"(?:Secret[áa]ri[oa]|Chefe da|Procurador|Controlador|Superintendente|Presidente)"


def em_markdown(ato, tabelas, quadros):
    linhas = ato.rstrip().split("\n")
    while linhas and (not linhas[-1].strip() or re.fullmatch(r"\W{0,3}(?:DECRETOS|LEIS)(?: (?:NUMERADOS|SIMPLES|FINANCEIROS))?\s*", linhas[-1])):
        linhas.pop()  # o título da seção seguinte
    ato = "\n".join(linhas)
    ato = re.sub(r"(?m)^(Art\.? ?\d{1,3})(?=[AO] [a-zà-ú])", r"\1 ", ato.replace(MARCA_DO_TITULO, ""))  # "Art.16A apresentação"
    ato = re.sub(r"(?m)^Art (?=\d)", "Art. ", re.sub(r"\s*\bD ?E ?C ?R ?E ?T ?A ?:\s*", "\n\nDECRETA:\n\n", ato, count=1))
    ato = re.sub(r"(?m)^(ANEXO AO DECRETO N\S+ [\d.]+ ?/ ?\d{4}) (?=PLANO DE APLICAÇÃO)", r"\1\n\n", ato)
    corpo = salvador_ocr.para_md(ato, tabelas, digital=True)
    corpo = re.sub(r"(?m)^(Art?i?[.,;]? ?\.?\d{1,3} ?[ºª°]?) ?(?=[-–A-ZÀ-Ú])", r"**\1** ", corpo)  # "Ar. 1º Fica", "Art, 1º Fica" e "Art. 1ºFica"
    corpo = re.sub(r"\n\no\n\n\*\*Art\. ?(\d)\*\*|(?<=\n)\*\*Art\. ?(\d)\*\* o(?= [A-Z])", lambda m: ("\n\n" if m[1] else "") + f"**Art. {m[1] or m[2]}º**", corpo)  # o "º" escrito como letra
    corpo = re.sub(rf"(?m)^({CARGO}[^\n]*[a-zà-ú]) (Decreto n[º°] ?[\d.]+ ?/ ?\d{{4}}|A ?N ?E ?X ?O|PMS - Prefeitura[^\n]*)$", r"\1\n\n\2", corpo)
    while True:  # "Chefe da Casa Civil OSCIMAR ALVES TORRES Secretário Municipal"
        novo = re.sub(rf"(?m)^({CARGO}[^\n]*?[a-zà-ú]) ([A-ZÀ-Ü]{{2,}}(?: [A-ZÀ-Ü]{{1,}})+)(, em exercício)? ({CARGO}[^\n]*)",
                      lambda m: f"{m[1]}\n\n{m[2]}\n\n{m[4]}{m[3] or ''}", corpo)
        if novo == corpo:
            break
        corpo = novo
    for i, q in enumerate(quadros):
        corpo = corpo.replace(MARCA_DO_QUADRO.format(i), q)
    return corpo


def da_edicao(edicao, pasta):
    """[(espécie, número, data, corpo, motivo de reter)] da edição digital; None se ela é escaneada."""
    pdf = os.path.join(pasta, edicao["titulo"] + ".pdf")
    if edicao["data"] < "2012-07" and salvador_ocr.escaneada(pdf):
        return None
    with open(pdf, "rb") as f:
        bruto = f.read()
    certo, _ = com_letras(bruto)
    quadros = []
    texto, tabelas = salvador_ocr.montar_texto(linhas_das_pecas(palavras_das_paginas(certo), quadros))
    texto = re.sub(r"(?m)^I(?=DECRETO N)", "", texto)  # "IDECRETO Nº 23.193"
    achados, saida = salvador_ocr.atos(TITULO_REPETIDO.sub(MARCA_DO_TITULO + r"\1", texto)), []
    juntos = com_anexos([(numero if especie == "DECRETO" else "", bloco) for especie, numero, _, bloco in achados])
    for (especie, numero, na_epigrafe, _), (ato, anexos) in zip(achados, juntos):
        ato, so_o_ato = "\n\n".join([ato, *anexos]), ato
        corpo = em_markdown(ato, tabelas, quadros)
        if (anexos and sem_quadro_lido(corpo)) or falta_o_quadro(corpo) or not anexos and salvador_ocr.TEM_ANEXO.search(corpo):
            corpo = em_markdown(so_o_ato, tabelas, quadros) + "\n\n" + salvador_ocr.SEM_ANEXO.strip()
        data, motivo = salvador_ocr.conferir(especie, numero, na_epigrafe, corpo, edicao, None)
        cortada = frase_cortada(corpo)
        if not motivo and (len(re.findall(r"(?m)^[OA] PREFEIT[OA] MUNICIPAL D", corpo)) > 1 or re.search(r"\|[^\n]*PREFEITO MUNICIPAL D", corpo)):
            motivo = "dois atos no mesmo texto"
        motivo = (motivo or ("quadro ou sinal que não se lê" if sem_quadro_lido(corpo) else falta_no_anexo(corpo))
                  or (f"frase cortada antes de “{cortada}”" if cortada else None) or ("falta o cargo de uma assinatura" if salvador_ocr.falta_cargo(corpo) else None))
        saida.append((especie, numero, data, corpo, motivo))
    return saida


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pasta", required=True)
    p.add_argument("--indice", default=INDICE)
    p.add_argument("--acervo", default=RAIZ, help="a raiz do repositório em que olhar o que já está publicado")
    p.add_argument("--baixar", action="store_true")
    p.add_argument("--lacunas", action="store_true")
    p.add_argument("--de", default="2011-01-01")
    p.add_argument("--ate", default="2099-12-31")
    p.add_argument("--refazer", action="store_true", help="troca o texto dos já publicados pelo desta leitura, quando ela tem tudo o que ele tem")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    if a.baixar:
        edicoes = edicoes_do_indice(a.indice)
        if a.lacunas:
            edicoes = nas_lacunas(edicoes, do_acervo(a.acervo))
        baixar([e for e in edicoes if a.de <= e["data_edicao"] <= a.ate], a.pasta)
        return
    publicados = arquivos_do_acervo(a.acervo)
    conta, motivos, versoes, retidos = collections.Counter(), collections.Counter(), collections.defaultdict(list), {}
    edicoes = [e for e in salvador_ocr.manifesto(a.pasta) if a.de <= e["data"] <= a.ate]
    with concurrent.futures.ProcessPoolExecutor(8) as ex:
        for e, achados in zip(edicoes, ex.map(functools.partial(da_edicao, pasta=a.pasta), edicoes)):
            conta["edições escaneadas" if achados is None else "edições digitais"] += 1
            for especie, numero, data, corpo, motivo in achados or ():
                if motivo:
                    retidos[especie, numero, e["titulo"]] = motivo
                else:
                    versoes[especie, numero].append((e, data, corpo))
    for (especie, numero, titulo), motivo in retidos.items():
        if (especie, numero) not in versoes and int(numero or 0) not in publicados[salvador_ocr.ESPECIES[especie][0]]:
            motivos[re.sub(r"\d+", "#", motivo)] += 1
            print("retido", titulo, especie, numero, motivo)
    prontos, pendentes = [], {e["path"] for e in pendencias_integralidade.ler(a.acervo)} if a.refazer else ()
    for (especie, numero), v in sorted(versoes.items()):
        edicao, data, corpo = salvador_ocr.escolher_versao(v)
        if int(numero) in publicados[salvador_ocr.ESPECIES[especie][0]]:
            conta["já no acervo"] += 1
            if a.refazer:
                caminho = publicados[salvador_ocr.ESPECIES[especie][0]][int(numero)][1]
                if os.path.relpath(caminho, a.acervo) in pendentes:
                    print("fica o antigo", edicao["titulo"], especie, numero, "está no registro de pendências")
                    continue
                for edicao, data, corpo in v:
                    texto, motivo = refazer(caminho, edicao, numero, corpo)
                    if texto:
                        conta["refeito"] += 1
                        prontos.append((edicao, os.path.relpath(caminho, a.acervo), texto))
                        break
                else:
                    print("fica o antigo", edicao["titulo"], especie, numero, motivo)
            continue
        conta[especie] += 1
        conta["sem o anexo"] += salvador_ocr.SEM_ANEXO.strip() in corpo
        prontos.append((edicao, *salvador_ocr.documento(edicao, especie, numero, data, corpo, digital=True)))
    if a.gravar:
        salvador_ocr.gravar(prontos, f"scripts/dom_salvador.py, {dt.date.today().isoformat()}")
    print(dict(conta), dict(motivos))


if __name__ == "__main__":
    main()
