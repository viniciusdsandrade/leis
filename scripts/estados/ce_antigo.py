"""Ceará: as leis que o BELT (`ce.py`) não lista, no sítio antigo da Assembleia (www2.al.ce.gov.br/legislativo).

O BELT começa na Lei 9.265, de 1968. O sítio não tem mais índice, mas as páginas, exportadas do Word, continuam lá:
`legislacao5/leis74/9826.htm` (o ano com dois algarismos, ou com quatro) e `ementario/lc58.htm`. O número que falta no acervo é
pedido nas pastas dos anos das leis vizinhas, da mais nova para a mais antiga. A página guardada fica em
`estaduais/CE/_fonte/sitio-antigo/<lc|lei>-<número>.html.gz`; o número que nenhuma pasta tem, em `<...>.404`.

O texto, com a redação revogada tachada, passa pela conversão e pelas travas de `ce.py`, e o título é a epígrafe da página. A data que a
epígrafe e o fecho dão diferente sai das leis vizinhas, pela regra de `ce.decidir`. As imagens do corpo, quase todas quadros de crédito
de leis de 1967 e 1968, ficam em `sitio-antigo/imagens`, e `_imagens.json` lista as leis que as têm.

    python3 -I scripts/estados/ce_antigo.py --baixar   # só procura e guarda as páginas
    python3 -I scripts/estados/ce_antigo.py            # e confere
    python3 -I scripts/estados/ce_antigo.py --gravar   # e grava as leis

As leis ordinárias do sítio começam na 4.479, de 1959: de 82 números de 1947 a 1957, pedidos nas pastas dos anos certos, ele não tem nenhum.
Com `--desde N`, a leitura para no número N, e o que está abaixo dele fica para outra vez.
"""
import bisect
import collections
import gzip
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ce  # noqa: E402
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, caminhos, decodificar, gravar  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

B = "https://www2.al.ce.gov.br/legislativo/"
PAGINAS = os.path.join(RAIZ_ESTADUAIS, ce.UF, "_fonte", "sitio-antigo")
PRIMEIRA = 4479  # a lei ordinária mais antiga que o sítio tem
ESPECIES = {"lc": ("leis-complementares", "Lei Complementar"), "lei": ("leis-ordinarias", "Lei Ordinária")}
# o que a página põe antes da epígrafe: a ligação "VOLTAR" e o aviso da Casa, às vezes dentro do tachado
ALTO = re.compile(r"\A(?:~~)?\**(?:VOLTAR|O texto desta Lei não substitui o publicado no Diário Oficial\.?)\**(?:~~)?\s*")
EPIGRAFE = re.compile(r"(?m)^(?:~~)?\**(LEI\b[^\n]*?|Lei N\.?[°º][^\n]*?)\**(?:~~)?$")
NAO_EXISTE = re.compile(r"N[ÃÄA]O EXISTE LEI COM ESTE N[ÚU]MERO", re.I)
# a epígrafe da página erra o número; o endereço, a data e as leis vizinhas dão o certo
NUMERO_CONFERIDO = {"lei-11422": "12422", "lei-16826": "18826", "lei-8693": "8093", "lei-8470": "8476", "lei-8233": "8133", "lei-7807": "7805",
                    "lei-7742": "7737", "lei-7712": "7663",
                    "lei-6731": "6404", "lei-6730": "6719", "lei-6718": "6721", "lei-6635": "6636", "lei-5735": "5738", "lei-5591": "5691",
                    "lei-5590": "5690", "lei-5502": "5002", "lei-5501": "5001"}
# "Art. 2 °": o espaço que o Word deixou antes do sinal, dentro ou fora da marcação
ORDINAL_SOLTO = re.compile(r"(?<=\d)((?:<[^>]*>)*)(?:\s|&nbsp;|&#160;)+((?:<[^>]*>)*)(?=[°º](?!\s?[CF]\b))")
rede = RedeConformeRobots(rps=1, headers={"User-Agent": ce.AGENTE})


def datas(pasta):
    """{número: data} das leis do acervo."""
    achadas = {}
    for raiz, _, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, ce.UF, pasta)):
        for a in arquivos:
            if a.endswith(".md") and (m := re.match(r"[a-z]+-(\d+)-\d{4}", a)):
                with open(os.path.join(raiz, a), encoding="utf-8") as f:
                    if d := re.search(r'(?m)^data: "?(\d{4}-\d\d-\d\d)', f.read(4000)):
                        achadas[int(m[1])] = d[1]
    return achadas


def anos_provaveis(n, conhecidas):
    """Os anos das leis vizinhas ({número: ano}), e depois o anterior e o seguinte."""
    ordem = sorted(conhecidas)
    i = bisect.bisect(ordem, n)
    perto = sorted({conhecidas[ordem[max(0, i - 1)]], conhecidas[ordem[min(len(ordem) - 1, i)]]})
    return [*perto, perto[0] - 1, perto[-1] + 1]


def enderecos(especie, n, anos):
    """Os endereços possíveis da lei, do mais para o menos provável."""
    pastas = [p for a in anos for p in ([f"leis{a % 100:02d}"] if a < 2000 else []) + [f"leis{a}"]]
    if especie == "lei":
        return [f"legislacao5/{p}/{n}.htm" for p in pastas]
    formas = list(dict.fromkeys([str(n), f"{n:02d}", f"{n:03d}"]))
    return [f"ementario/lc{f}.htm" for f in formas] + [f"legislacao5/{p}/{s}{f}.htm" for p in pastas for s in ("lc", "LC") for f in formas[:2]]


def pagina(especie, n, anos):
    """(endereço, bytes) da lei, do disco ou do sítio; (None, None) se nenhuma pasta a tem."""
    base = os.path.join(PAGINAS, f"{especie}-{n}")
    if os.path.exists(base + ".404"):
        return None, None
    if os.path.exists(base + ".html.gz"):
        with open(base + ".url", encoding="utf-8") as f, gzip.open(base + ".html.gz") as g:
            return f.read().strip(), g.read()
    for caminho in enderecos(especie, n, anos):
        st, dados, _ = rede.get(B + caminho, timeout=90, tentativas=3)
        if st == 200 and dados:
            os.makedirs(PAGINAS, exist_ok=True)
            with gzip.open(base + ".html.gz", "wb") as g:
                g.write(dados)
            with open(base + ".url", "w", encoding="utf-8") as f:
                f.write(B + caminho + "\n")
            return B + caminho, dados
        if st != 404:
            raise OSError(f"{caminho}: HTTP {st}")
    os.makedirs(PAGINAS, exist_ok=True)
    with open(base + ".404", "w"):
        return None, None


def sem_alto(md):
    """O texto a partir da epígrafe ou da nota de revogação."""
    while m := ALTO.match(md):
        aberto = m[0].count("~~") % 2 or m[0].count("**") % 2
        if aberto:
            raise releitura.Retida("o aviso da Casa está no meio de uma marcação que segue")
        md = md[m.end():]
    return md


def para_ler(texto):
    """O texto sem a grafia antiga e os erros de digitação que escondem a data e o número: "AGÔSTO", "DFE", "N.e 9.128"."""
    texto = re.sub(r"(?i)\bag[ôó]sto\b", "agosto", texto)
    return re.sub(r"\bN\.e (?=\d)", "N.º ", re.sub(r"\bDFE\b", "DE", texto))


def ementa_de(md, epigrafe):
    """O parágrafo que segue a epígrafe e a nota de revogação."""
    for paragrafo in md[epigrafe.end():].split("\n\n"):
        texto = " ".join(re.sub(r"~~|\*\*?|\\", "", paragrafo).split())
        if texto and not re.match(r"\(?(?:revogad|vide|ver\b|republicad|D\.? ?O)", texto, re.I):
            return "" if re.match(r"(?:[OA] (?:GOVERNADORA?|PRESIDENTE|ASSEMBL)|Fa[çc]o saber|Art\b)", texto, re.I) else texto[:1200]
    return ""


def imagens(html, endereco):
    """Os endereços das imagens do corpo que não são um traço."""
    saida = []
    for marca in releitura.IMAGEM.findall(html):
        lados = [int(x) for x in re.findall(r"(?:width|height)\s*=\s*\"?(\d+)", marca)]
        if min(lados, default=99) > 3:
            saida.append(endereco.rpartition("/")[0] + "/" + ce.endereco(marca))
    return list(dict.fromkeys(saida))


def ler(especie, n, endereco, dados):
    """{ato, ementa, corpo, imagens} da página; None se ela diz que a lei não existe. Retida quando não sai fiel ou é de outra lei."""
    html = decodificar(dados, "text/html")
    dentro = re.search(r"(?is)<body[^>]*>(.*)</body>", html)
    html = re.sub("\xad|&shy;|&#173;", "", dentro[1] if dentro else html)  # o hífen que o Word só mostra na quebra da linha
    corpo = sem_alto(ce.converter(ORDINAL_SOLTO.sub(r"\1\2", html)))
    if NAO_EXISTE.search(corpo):
        return None
    epigrafe = EPIGRAFE.search(corpo[:3000])
    if not epigrafe:
        raise releitura.Retida("sem epígrafe")
    titulo = " ".join(re.sub(r"~~|\*\*?|\\", "", epigrafe[1]).split())
    numero, letra, do_ato, diario = ce.ler_titulo(para_ler(titulo))
    chave = f"{especie}-{n}"
    pasta = ESPECIES[especie][0]
    if numero != NUMERO_CONFERIDO.get(chave, str(n)) or (ce.tipo_de(titulo) or ("",))[0] != pasta:
        raise releitura.Retida(f"a epígrafe é de outra lei: {titulo[:90]}")
    ato = {"id": chave, "pasta": pasta, "numero": str(n), "titulo": titulo, "ato": do_ato, "diario": diario,
           "fecho": ce.data_do_fecho(para_ler(corpo))}
    return {"ato": ato, "letra": letra, "ementa": ementa_de(corpo, epigrafe), "corpo": corpo, "endereco": endereco,
            "imagens": imagens(html, endereco)}


def cabecalho(lei, data):
    """Os campos do cabeçalho da lei, com o que a página diz de diferente."""
    ato = lei["ato"]
    chave, numero = ato["id"], ce.por_extenso(ato["numero"], lei["letra"])
    notas = [ce.observacao(ato, data, numero)]
    if chave in NUMERO_CONFERIDO:
        errado = ce.por_extenso(NUMERO_CONFERIDO[chave])
        notas.insert(0, f"A epígrafe da página traz o nº {errado}; o endereço dela, a data e as leis vizinhas dão {numero}.")
    if quantas := len(lei["imagens"]):
        notas.append("A página traz um trecho em imagem, que falta neste texto." if quantas == 1 else
                     f"A página traz {quantas} trechos em imagem, que faltam neste texto.")
    meta = [("titulo", ato["titulo"]), ("uf", ce.UF), ("tipo", ESPECIES[chave.partition("-")[0]][1]), ("numero", numero), ("data", data),
            ("ementa", lei["ementa"]), ("versao_texto", "texto do sítio antigo da Assembleia Legislativa"), ("fonte", lei["endereco"])]
    if nota := " ".join(filter(None, notas)):
        meta.append(("observacao_fonte", nota))
    return meta


def guardar_imagens(chave, enderecos_):
    """[{url, arquivo, sha256}] das imagens da página, guardadas em `imagens/`; sem arquivo quando o sítio não a tem mais."""
    saida = []
    for url in enderecos_:
        nome = f"{chave}-{url.rpartition('/')[2]}"
        destino = os.path.join(PAGINAS, "imagens", nome)
        if not os.path.exists(destino):
            st, dados, _ = rede.get(url, timeout=90, tentativas=3)
            if st == 404:
                saida.append({"url": url, "http": 404})
                continue
            if st != 200 or not dados:
                raise OSError(f"{url}: HTTP {st}")
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino, "wb") as f:
                f.write(dados)
        with open(destino, "rb") as f:
            saida.append({"url": url, "arquivo": nome, "sha256": hashlib.sha256(f.read()).hexdigest()})
    return saida


def ano_da_pasta(endereco):
    """O ano de "legislacao5/leis74/9826.htm"; None nas páginas do ementário."""
    m = re.search(r"/leis(\d{4}|\d{2})/", endereco)
    return int(m[1]) + (1900 if len(m[1]) == 2 else 0) if m else None


def publicadas_de(pasta):
    """Os atos do acervo com a data deles, que servem de vizinhos para escolher a data das leis novas."""
    return [{"id": f"acervo-{n}", "pasta": pasta, "numero": str(n), "titulo": "", "ato": data, "diario": "", "fecho": data}
            for n, data in datas(pasta).items()]


def main():
    conta, lidas = collections.Counter(), []
    desde = int(sys.argv[sys.argv.index("--desde") + 1]) if "--desde" in sys.argv else PRIMEIRA
    for especie, (pasta, _) in ESPECIES.items():
        publicadas = {n: int(data[:4]) for n, data in datas(pasta).items()}
        conhecidas = dict(publicadas)
        for n in range(max(publicadas) - 1, desde - 1 if especie == "lei" else 0, -1):
            if n in publicadas:
                continue
            endereco, dados = pagina(especie, n, anos_provaveis(n, conhecidas))
            if not endereco:
                conta["o sítio não tem"] += 1
                continue
            conhecidas[n] = ano_da_pasta(endereco) or anos_provaveis(n, conhecidas)[0]
            if "--baixar" in sys.argv:
                conta["guardada"] += 1
                if conta["guardada"] % 200 == 0:
                    print(f"[CE] {especie}-{n}", dict(conta), flush=True)
                continue
            try:
                lei = ler(especie, n, endereco, dados)
            except releitura.Retida as e:
                conta["retida"] += 1
                print(f"[CE] {especie}-{n}: retida: {e} ({endereco})")
                continue
            if lei is None:
                conta["número que não existe"] += 1
                continue
            lidas.append((lei, dados))
    decididas = ce.decidir([lei["ato"] for lei, _ in lidas] + [a for pasta, _ in ESPECIES.values() for a in publicadas_de(pasta)])
    visuais = []
    for lei, dados in lidas:
        chave, pasta = lei["ato"]["id"], lei["ato"]["pasta"]
        data = decididas[chave]
        if not data:
            conta["retida"] += 1
            print(f"[CE] {chave}: retida: sem data ({lei['endereco']})")
            continue
        conta["lida"] += 1
        md, fonte = caminhos(ce.UF, pasta, data[:4], f"{chave}-{data[:4]}")
        if "--gravar" not in sys.argv:
            continue
        gravar(md, fonte, dados, cabecalho(lei, data), f"# {lei['ato']['titulo']}\n\n{lei['corpo']}\n")
        if lei["imagens"]:
            visuais.append({"path": os.path.relpath(md, os.path.dirname(RAIZ_ESTADUAIS)), "fonte": lei["endereco"],
                            "sha256_html": hashlib.sha256(dados).hexdigest(), "imagens": guardar_imagens(chave, lei["imagens"])})
    if visuais:
        with open(os.path.join(PAGINAS, "_imagens.json"), "w", encoding="utf-8") as f:
            json.dump(visuais, f, ensure_ascii=False, indent=1)
    print("[CE]", dict(conta), f"{len(visuais)} com imagem")


if __name__ == "__main__":
    main()
