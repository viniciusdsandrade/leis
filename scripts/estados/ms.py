"""Mato Grosso do Sul — Legislação da Governadoria (Lotus Notes, aacpdappls.net.ms.gov.br/.../govato.nsf).

Índice: views do Lotus via ?ReadViewEntries&ExpandView (XML), uma por tipo de norma.
Texto: documento ?OpenDocument, guardado em `estaduais/MS/_fonte/respostas/`. O ato fica entre a primeira linha horizontal,
depois dos botões, e os campos ocultos do formulário, que dizem se ele está revogado. As tabelas são quase todas de
diagramação e viram parágrafos; a redação anterior sai tachada; o ordinal sublinhado no Notes, que a página também traz
tachado ("1<s>º</s>"), volta a ser só ordinal. O texto visível do Markdown tem de ser o da página, e o tachado também.
Anexos: o arquivo ligado no meio do texto é anexo do ato e é transcrito (DOC, DOCX ou PDF com texto), ou registrado em
`_anexos_pendentes.jsonl` quando não há transcrição fiel; o do rodapé é cópia do próprio ato. Imagem no corpo que não é de
leiaute também vai para esse registro.

    python3 -I scripts/estados/ms.py [N] [--refazer]        normas novas (--refazer refaz o índice)
    python3 -I scripts/estados/ms.py --reler [--aplica]     relê as páginas em cache dos atos já publicados
"""
import collections
import datetime as dt
import gzip
import hashlib
import html as htmllib
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, caminhos, executar, gravar  # noqa: E402
from pdf_texto_fiel import conferir_visuais_pdf, extrair_camada_textual  # noqa: E402
from releitura import Retida, cabecalho_e_corpo, comparar, novo_cabecalho  # noqa: E402
from word_fiel import NaoTranscrito, formato, markdown_fiel  # noqa: E402

UF = "MS"
SITIO = "https://aacpdappls.net.ms.gov.br"
B = SITIO + "/appls/legislacao/secoge/govato.nsf"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
VERSAO = "texto da base de legislação da Governadoria (pode conter alterações incorporadas)"
VIEWS = {
    "Web\\Constituição Estadual": ("constituicao", "Constituição Estadual", "ce"),
    "Emenda": ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    "Lei Complementar": ("leis-complementares", "Lei Complementar", "lc"),
    "Lei Estadual": ("leis-ordinarias", "Lei Ordinária", "lei"),
    "Decreto-Lei": ("decretos-lei", "Decreto-Lei", "dl"),
    # a base do Lotus tem uma view "Decreto" com os decretos do governador, que ficava de fora
    "Decreto": ("decretos", "Decreto", "dec"),
}
MESES = {m: i for i, m in enumerate(
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
PENDENTES = os.path.join(RAIZ_ESTADUAIS, UF, "_anexos_pendentes.jsonl")
MOTIVOS = {
    "anexo_em_arquivo_sem_transcricao":
        "Anexo do ato em arquivo sem transcrição fiel (PDF com imagem ou sem camada textual, documento com recurso que o leitor "
        "não representa ou arquivo que a fonte não entrega): o arquivo traz o texto do ato e identifica o anexo, sem o conteúdo dele.",
    "conteudo_visual_sem_transcricao":
        "Página ou anexo da fonte com imagem (tabela, figura ou mapa): o arquivo traz o texto sem ela.",
}
rede = Rede(rps=2, headers={"User-Agent": AGENTE})

FIM_DO_ATO = '<input name="ClientTypeOS"'
PIXEL = re.compile(r'<img\b[^>]*\bsrc="/icons/(?:ecblank|fileatt)\.gif"[^>]*>', re.I)
ARQUIVO = re.compile(r'<a href="([^"]*\$FILE/[^"]+)"[^>]*>(.*?)</a>', re.S | re.I)
OCULTO = re.compile(r'<input name="(\w+)" type="hidden" value="([^"]*)">')


# ------------------------------------------------------------------------------------------------------------- índice
def indice(refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "views.json")
    if os.path.exists(arq) and not refazer:
        with open(arq, encoding="utf-8") as f:
            return json.load(f)
    itens = []
    for view in VIEWS:
        # Start aceita a posição hierárquica ("12.40"); recomeça da última vista e descarta repetidas
        inicio, vistas = "1", set()
        while True:
            url = f"{B}/{urllib.parse.quote(view)}?ReadViewEntries&ExpandView&Start={inicio}&Count=500"
            st, dados, _ = rede.get(url, "text/xml", timeout=300)
            if st != 200:
                raise RuntimeError(f"view {view}: HTTP {st}")
            entradas = ET.fromstring(dados).findall("viewentry")
            novas = [e for e in entradas if e.get("position") not in vistas]
            for e in novas:
                vistas.add(e.get("position"))
                if not e.get("unid"):
                    continue  # linha de categoria (ano)
                campos = {d.get("name"): "".join(d.itertext()).strip() for d in e.findall("entrydata")}
                itens.append({"view": view, "unid": e.get("unid"), "titulo": campos.get("wnumero", ""), "ementa": campos.get("wementa", "")})
            if not novas or len(entradas) < 500:
                break
            inicio = entradas[-1].get("position")
        print(f"[{UF}] índice {view}: {sum(1 for i in itens if i['view'] == view)}", flush=True)
    os.makedirs(pasta, exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False)
    return itens


# ------------------------------------------------------------------------------------------------------------- página
def guardado(pasta, nome, url):
    """(status, bytes) com cache em estaduais/MS/_fonte/<pasta>; o que falha não fica guardado."""
    destino = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", pasta, nome)
    if os.path.exists(destino):
        with gzip.open(destino, "rb") as f:
            return 200, f.read()
    st, dados, _ = rede.get(url, timeout=300)
    if st == 200 and dados:
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with gzip.open(destino + ".tmp", "wb") as f:
            f.write(dados)
        os.replace(destino + ".tmp", destino)
    return st, dados


def endereco(unid):
    return f"{B}/0/{unid}?OpenDocument"


def ler(bruto):
    """A página declara iso-8859-1 e usa o windows-1252; o que está fora dele vem como entidade."""
    texto = bruto.decode("cp1252", "replace").replace("\r", "")
    if "<hr>" not in texto or FIM_DO_ATO not in texto:
        raise Retida("página fora do leiaute conhecido")
    return texto


def ocultos(pagina):
    return {n: htmllib.unescape(v) for n, v in OCULTO.findall(pagina)}


def recorte(pagina):
    return pagina[pagina.index("<hr>") + 4 : pagina.index(FIM_DO_ATO)]


def anexos_da_pagina(trecho):
    """[(endereço, nome)] dos arquivos ligados no texto; os do rodapé, com o ícone de arquivo, são cópias do ato."""
    rodape, saida = trecho.rfind("<hr>"), {}
    for m in ARQUIVO.finditer(trecho):
        if rodape >= 0 and m.start() > rodape and "/icons/fileatt.gif" in m[2]:
            continue
        href = htmllib.unescape(m[1])
        saida.setdefault(href, urllib.parse.unquote(href).rsplit("/", 1)[-1])
    return list(saida.items())


def imagens_da_pagina(trecho):
    """Endereços das imagens do corpo, fora as de leiaute e os ícones dos arquivos ligados."""
    solto = PIXEL.sub("", ARQUIVO.sub("", trecho))
    return [htmllib.unescape(src) for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', solto, re.I)]


def converter(trecho):
    return releitura.converter(trecho, diagramacao=True)


# ------------------------------------------------------------------------------------------------------------- anexos
def transcrever(bruto):
    """(Markdown do anexo, aviso) ou NaoTranscrito."""
    if b"%PDF-" in bruto[:1024]:
        try:
            conferir_visuais_pdf(bruto)
            transcricao, _ = extrair_camada_textual(bruto)
        except (ValueError, OSError) as e:
            raise NaoTranscrito(str(e).split(":")[0][:120]) from e
        if "\x00" in transcricao:
            raise NaoTranscrito("camada textual com NUL")
        return transcricao.rstrip("\n"), False
    if formato(bruto) not in ("doc", "docx", "odt"):
        raise NaoTranscrito("o arquivo não é PDF, DOC, DOCX nem ODT")
    return markdown_fiel(bruto)


def secoes_de_anexos(anexos, baixar):
    """(seções em Markdown, transcritos, pendentes, com imagem) dos anexos; `baixar(href)` devolve (status, bytes)."""
    secoes, transcritos, pendentes, com_imagem = [], [], [], []
    for href, nome in anexos:
        st, bruto = baixar(href)
        cabeca = f"## Anexo da fonte: {nome}\n\nArquivo `{nome}` da base de legislação da Governadoria"
        if st != 200 or not bruto:
            secoes.append(f"{cabeca}, que a fonte não entrega (HTTP {st}).")
            pendentes.append({"nome": nome, "url": SITIO + href, "motivo": f"a fonte não entrega o arquivo (HTTP {st})"})
            continue
        sha = hashlib.sha256(bruto).hexdigest()
        try:
            texto, imagem = transcrever(bruto)
        except NaoTranscrito as e:
            secoes.append(f"{cabeca} (SHA-256 `{sha}`), sem transcrição neste arquivo: {e}.")
            pendentes.append({"nome": nome, "url": SITIO + href, "sha256": sha, "bytes": len(bruto), "motivo": str(e)})
            continue
        aviso = " O arquivo tem imagem ou objeto que a transcrição não traz." if imagem else ""
        secoes.append(f"{cabeca} (SHA-256 `{sha}`).{aviso}\n\n{texto}")
        transcritos.append(f"{nome} (sha256 {sha})")
        if imagem:
            com_imagem.append({"nome": nome, "url": SITIO + href, "sha256": sha})
    return secoes, transcritos, pendentes, com_imagem


def baixar_anexo(href):
    nome = hashlib.sha256(href.encode()).hexdigest() + ".gz"
    st, dados = guardado("anexos", nome, SITIO + href)
    # a primeira linha das cópias guardadas traz o endereço
    return (st, dados.split(b"\n", 1)[1]) if dados[:8] == b'{"unid":' else (st, dados)


def baixar_imagem(src):
    return guardado("imagens", hashlib.sha256(src.encode()).hexdigest() + ".gz", urllib.parse.urljoin(SITIO, src))


# ---------------------------------------------------------------------------------------------------------- montagem
def metadados(it):
    """(pasta, ano, slug, metadados do índice) da norma."""
    pasta, nome, prefixo = VIEWS[it["view"]]
    titulo = " ".join(it["titulo"].split()).rstrip(".") or nome
    m = re.search(r"n[º°o]\.?\s*([\d.]+)(?:,\s*de\s*(\d{1,2})[º°]?\s+de\s+(\w+)\s+de\s+(\d{4}))?", titulo, re.I)
    numero = m.group(1).replace(".", "") if m else ""
    solto = re.search(r"(1[89]\d\d|20\d\d)", titulo)
    ano = m.group(4) if m and m.group(4) else solto.group(1) if solto else "sem-ano"
    data = ""
    if m and m.group(4) and m.group(3).lower() in MESES:
        data = f"{m.group(4)}-{MESES[m.group(3).lower()]:02d}-{int(m.group(2)):02d}"
    slug = f"{prefixo}-{numero or 'sn'}-{ano}-{it['unid'][:12].lower()}"
    return pasta, ano, slug, [
        ("titulo", titulo), ("uf", UF), ("tipo", nome), ("numero", m.group(1) if m else ""), ("data", data),
        ("ementa", " ".join(it["ementa"].split()))]


def montar(bruto):
    """(corpo em Markdown, metadados da página, pendências) de uma página do Lotus."""
    pagina = ler(bruto)
    trecho = recorte(pagina)
    corpo = converter(trecho)
    secoes, transcritos, pendentes, com_imagem = secoes_de_anexos(anexos_da_pagina(trecho), baixar_anexo)
    imagens = [src for src in imagens_da_pagina(trecho) if not so_enfeite(src)]
    meta = []
    if ocultos(pagina).get("Ato_SituacaoLei") == "Revogada":
        meta.append(("revogada", True))
    if transcritos:
        meta.append(("anexos_transcritos", f"{len(transcritos)}, pelo texto do arquivo: " + "; ".join(transcritos)))
    if pendentes:
        meta.append(("anexos_nao_transcritos", f"{len(pendentes)}: " + "; ".join(f"{p['nome']} ({p['motivo']})" for p in pendentes)))
    pendencias = {k: v for k, v in (("anexos", pendentes), ("anexos_com_imagem", com_imagem), ("imagens", imagens)) if v}
    return "\n\n".join([corpo, *secoes]), meta, pendencias


# SHA-256 das imagens examinadas que não têm conteúdo do ato
IMAGENS_DE_LEIAUTE = {
    # em branco, um ponto ou um risco de até 14 pontos (resíduo do editor)
    "427fc29146d7b25588394bd2618313ff16e52551da18af56783ace2f9161b5c9",
    "3bc08f7212d9f57d73774c919e70a1541d2573d591a583ec62968aefb59a8a92",
    "34c3199df49d384ae4810c5afc9ad725e32bef469fccbe365ffd274af446299c",
    "81a1de0b64275c2bd6cfbd9d2a7b87dd7a43fda08ad3af7762c26b39075d1471",
    "6915383fcd8b33abea73f34447df24c716d05c1d55bfacd88fbc57dffab6a481",
    "ff33de606331c84e186d5ff6acacc82010a779a74e02575fab16d2dea5d86694",
    "e0fc880a2b761b58afdb19dec2f67e8bd76c244e4cb2ab534dbce62651a21cbf",
    "81a8ce89fde5866fdd26702b2dbb5b73cb5b57c61da98aaa092b8da7d8e8340e",
    "3e930a1847c52dce61adf135916f974825c2bd0498dc5965219ee59b3e10a54b",
    "0b51f3b8adc5f39d7f754010f62beff64ee4f8d79aac04c6a9a0ce3c4c4fd0fe",
    "ddf34fd4bd9739b69a6c8f601de26a4c940a6764b228908e658f4fc3a8a10a7b",
    "caffdfe66daa73f9102a88e14a5761bd862c8fe0eeee43835297dc3b7d04226e",
    "c0d1515d62aaa763400f8926a1601446d3906c0db1d35cfa8216a595b18cb6f9",
    "4ca4fc39e6557e95ae3257df67bbd0e00eaaffed5963e2eb2f59577c50295e98",
    "2712c15140515ef5154a36cd94fa445be5760b4573235bbfccebd8fea2ad43f1",
    "246329f5d4c5a8b87da16d777bacc3ca864e5273c169d086259d056902c665c6",
    "1197d50f2595418baeacbc35e8a02a894a770db3eb547c4f17c13a87fa21fbd8",
    "bf7d1d18e1f07b2f22f941093feadde304f88ff1fde9cbb3cc60cbe27af3f073",
    "e4b127c2056dfdf12c639742503c7423a204d0aa1e2dabd536af93ff507fb09f",
    "6fe35bf4e42765867333d9572c2266ea3611c8ae991ab277eab5eaae90c88ed7",
    "44c00551851158f3ae36e20c00cee60329416c2cda5edfcb85eaeca076fd750f",
    "93841d0aa30887db6b996baf53b1a169991735c1985afa0bbf880f9d7d6995c7",
    # o brasão do Estado no alto de um formulário
    "55ddb24e9ef00b2004912ada8883c5e23f3237055da2608a278f7befa448ab73",
    "60e315e42081eb344ddf9514b041f0f31037054c56ae36ebdce90b84ebed7b3d",
    "9ea74b06d0f760ec6e3c97766a9ea4f97f825689529ca217a5471b89fe502c40",
    "62b37436f60dbb43c4464863cd46b5c2f2e6e463d19a92de05b9f870525dae9a",
    "1487415845489bfbaec13a74305cb611dfbf263f8265e4648805d72f79e05dea",
    "31b178c7ecce3f9b20b391c608734ea1fe51b622b8f936e49877309734929c29",
    "e54b7214efee2048cf67bc86c0154a2692e9fede2e0152d5a6e744e665293197",
    "dd5f342d0e620570e44cbc883e10439998fd4eb86fc3956af6b452f82a1194de",
    "68e0290abc3900c25480ce24f51b5fc9ca1ca70b2d709ed4eb16fafe96ee2633",
    "415a49dda0f8146aadc751d43b2d05654c620b534ba2a2c4876512a83bdb7200",
}


def so_enfeite(src):
    st, dados = baixar_imagem(src)
    return st == 200 and hashlib.sha256(dados).hexdigest() in IMAGENS_DE_LEIAUTE


def processar(it):
    pasta, ano, slug, meta = metadados(it)
    md, fonte = caminhos(UF, pasta, ano, slug)
    if os.path.exists(md):
        return "pulado", None
    url = endereco(it["unid"])
    st, bruto = guardado("respostas", it["unid"].upper() + ".html.gz", url)
    if st != 200:
        return "sem_texto", {"unid": it["unid"], "http": st}
    try:
        corpo, da_pagina, pendencias = montar(bruto)
    except Retida as e:
        return "sem_texto", {"unid": it["unid"], "motivo": str(e)}
    gravar(md, fonte, bruto, meta + [p for p in da_pagina if p[0] == "revogada"] + [("versao_texto", VERSAO), ("fonte", url)]
           + [p for p in da_pagina if p[0] != "revogada"], f"# {meta[0][1]}\n\n{corpo}\n")
    if pendencias:  # o registro da pendência é feito por --reler --aplica, que percorre o acervo
        print(f"[{UF}] {os.path.relpath(md, os.path.dirname(RAIZ_ESTADUAIS))}: anexo ou imagem sem transcrição", flush=True)
    return "ok", None


# ---------------------------------------------------------------------------------------------------------- releitura
def atos_publicados():
    """(caminho, UNID) de cada ato do acervo."""
    for base, pastas, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF)):
        pastas[:] = sorted(x for x in pastas if not x.startswith("_"))
        for nome in sorted(arquivos):
            if nome.endswith(".md"):
                caminho = os.path.join(base, nome)
                with open(caminho, encoding="utf-8") as f:
                    m = re.search(r'^fonte: *"[^"]*/([0-9A-F]{32})\?', f.read(8000), re.M | re.I)
                if m:
                    yield caminho, m[1].upper()


def pendentes_da_retida(bruto, motivo):
    """Anexos e imagens da página que não se releu: o arquivo continua com a leitura anterior, sem eles."""
    try:
        trecho = recorte(ler(bruto))
    except Retida:
        return {}
    anexos = [{"nome": nome, "url": SITIO + href, "motivo": f"o ato não foi relido ({motivo})"} for href, nome in anexos_da_pagina(trecho)]
    imagens = [src for src in imagens_da_pagina(trecho) if not so_enfeite(src)]
    return {k: v for k, v in (("anexos", anexos), ("imagens", imagens)) if v}


def reler_ato(caminho, unid, hoje):
    """(situação, texto novo do arquivo ou None, pendências) da releitura da página em cache de um ato publicado."""
    pagina = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "respostas", unid + ".html.gz")
    if not os.path.exists(pagina):
        return "sem página", None, {}
    with gzip.open(pagina, "rb") as f:
        bruto = f.read()
    with open(caminho, encoding="utf-8") as f:
        antigo = f.read()
    cabecalho, titulo, corpo = cabecalho_e_corpo(antigo)
    sha = hashlib.sha256(bruto).hexdigest()
    try:
        novo, da_pagina, pendencias = montar(bruto)
    except Retida as e:
        pendentes = pendentes_da_retida(bruto, str(e))
        return f"retida: {e}", None, {"sha256_html": sha, **pendentes} if pendentes else {}
    pendencias = {"sha256_html": sha, **pendencias} if pendencias else {}
    situacao = comparar(corpo, novo)
    if situacao.startswith("a página"):
        return situacao, None, pendencias
    igual = situacao in ("igual", "mesmo texto")  # o corpo gravado fica
    novo, data = (corpo, re.search(r"^baixado_em: (.*)$", cabecalho, re.M)[1]) if igual else (novo, hoje)
    texto = f"---\n{novo_cabecalho(cabecalho, da_pagina, data, ('anexos_transcritos', 'anexos_nao_transcritos'))}\n---\n{titulo}\n\n{novo}\n"
    if igual:
        return (situacao, None, pendencias) if texto.rstrip("\n") == antigo.rstrip("\n") else ("só o cabeçalho", texto, pendencias)
    return situacao, texto, pendencias


def reler(aplicar):
    hoje, conta, linhas = dt.date.today().isoformat(), collections.Counter(), []
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    for caminho, unid in atos_publicados():
        situacao, texto, pendencias = reler_ato(caminho, unid, hoje)
        conta[situacao if not situacao.startswith("a página não traz") else "a página não traz o que o arquivo tem"] += 1
        if situacao.startswith(("a página", "retida")):
            print(f"[{UF}] {os.path.relpath(caminho, raiz)}: {situacao}", flush=True)
        if texto and aplicar:
            with open(caminho + ".tmp", "w", encoding="utf-8") as f:
                f.write(texto)
            os.replace(caminho + ".tmp", caminho)
        if pendencias:
            estado = "anexo_em_arquivo_sem_transcricao" if pendencias.get("anexos") else "conteudo_visual_sem_transcricao"
            linhas.append({"path": os.path.relpath(caminho, raiz), "estado": estado, "fonte": endereco(unid), **pendencias})
    print(f"[{UF}]", dict(conta), len(linhas), "com anexo ou imagem sem transcrição", flush=True)
    if aplicar:
        releitura.registrar(linhas, PENDENTES, MOTIVOS, "scripts/estados/ms.py", hoje)


if __name__ == "__main__":
    if "--reler" in sys.argv:
        reler(aplicar="--aplica" in sys.argv)
        sys.exit()
    itens = indice(refazer="--refazer" in sys.argv)
    print(f"[{UF}] {len(itens)} normas no índice", flush=True)
    limite = [a for a in sys.argv[1:] if a.isdigit()]
    if limite:
        itens = itens[: int(limite[0])]
    executar(UF, itens, processar, workers=3)
