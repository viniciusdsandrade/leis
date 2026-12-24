"""Acre: o LEGIS, portal de legislação da Casa Civil (https://legis.ac.gov.br): leis ordinárias e complementares desde 1963 e decretos.

Cada ato tem uma página, `/detalhar/<id>`, com ids seguidos; o id que não existe responde com a página em branco ("LEI COMPLEMENTAR Nº ,
DE DE DE"). A busca do portal usa endereços que o robots.txt veda (com "?" e "="); as páginas dos atos, não. O modo Padrão traz a
redação anterior tachada ao lado da nova. O campo `body-law` é o texto do ato, e a janela "Informações sobre a legislação" dá o tipo,
o número, a data, a publicação, a ementa e as alterações ("Modificada pela Lei...", "Revogada pela Lei..."). Os anexos em arquivo ficam numa
tabela no fim da página.

Só entra o ato que o acervo ainda não tem: metade das leis veio antes do SAPL da Assembleia. O ato cujo texto não passa pelas travas de
`spl_agape.converter`, ou cuja epígrafe é de outro ato, fica em `estaduais/AC/_falhas-legis.jsonl` com o motivo.

    python3 -I scripts/estados/ac.py --paginas PASTA [--ids 1-7000]            # confere e conta
    python3 -I scripts/estados/ac.py --paginas PASTA [--ids 1-7000] --gravar   # PASTA/<id>.html.gz; a página que falta é pedida à fonte
    python3 -I scripts/estados/ac.py --paginas PASTA --anexos PDFS [--gravar]  # põe no fim da norma o texto dos PDFs anexos
    python3 -I scripts/estados/ac.py --paginas PASTA --anexos PDFS --no-lugar-do-ocr [--gravar]   # antes de --anexos
    python3 -I scripts/estados/ac.py --paginas PASTA --situacao [--gravar]     # leva as alterações da ficha às leis já publicadas

Com `--no-lugar-do-ocr`, a lei que o SAPL só tem escaneada passa ao texto do LEGIS, no mesmo arquivo. Se ele, com os anexos, tiver palavras de
menos em relação ao OCR, a lei fica como está e vai para `estaduais/AC/_ocr-mantido.jsonl`.

Os PDFs ficam em PDFS/<id>_<nome no portal>. O texto vem da camada textual, com nome e SHA-256 do arquivo: em parágrafos, e as tabelas em bloco
(`bloco_do_pdf`). O PDF escaneado, o que tem imagem além do brasão e o que o portal não entrega vão para o registro de pendências de integralidade.
A última etapa põe em `situacao` e `revogada` o que a ficha diz. A lei cujo texto veio do SAPL ganha também `situacao_url`, o endereço da
ficha, e só quando o tipo, o número e a data das duas são iguais.
"""
import argparse
import collections
import concurrent.futures
import datetime as dt
import gzip
import hashlib
import html as htmllib
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bloco_do_pdf  # noqa: E402
import pendencias_integralidade  # noqa: E402
import uso_privado  # noqa: E402
from comum import AVISO_OCR, RAIZ_ESTADUAIS, caminhos, gravar  # noqa: E402
from datas import data_do_texto  # noqa: E402
from pdf_texto_fiel import estado_das_imagens, extrair_camada_textual, imagens_alem_de  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402
from spl_agape import Retida, converter  # noqa: E402
from tabela_enxuta import tabelas_enxutas  # noqa: E402

UF, B = "AC", "https://legis.ac.gov.br/detalhar"
# tipo na ficha -> (pasta, tipo, sigla do arquivo, epígrafe)
TIPOS = {
    "lei ordinaria": ("leis-ordinarias", "Lei Ordinária", "l", "LEI"),
    "lei complementar": ("leis-complementares", "Lei Complementar", "lc", "LEI COMPLEMENTAR"),
    "decretos": ("decretos", "Decreto", "dec", "DECRETO"),
}
FICHA = re.compile(r"(?s)<tr[^>]*>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>")
TITULO = re.compile(r"^(.*?) nº ([\d.]+)(?:\s*-\s*([A-Z]))?, de (\d{2})/(\d{2})/(\d{4})$")
EPIGRAFE = re.compile(r"\W*(LEI COMPLEMENTAR|LEI|DECRETO)(?: ESTADUAL)?\s+N[º°.oO]*\s*([\d.]+)(?:\s*-\s*([A-Z])\b)?", re.I)
# o brasão do Estado no alto das páginas, visto um a um (SHA-256 do PNG que o pdfimages extrai), e as máscaras dele
BRASOES = {
    "390f85ca734c642ebb4a7cca57fd43e6a1ab747fe46acf8cef33ec31b8d12106",
    "5821e44a399d3d4f0189efc3ebf8b8efef7c2bd4df8b819a99e13ae7eef762bd",
    "b914c67abff38849d678af61ff5f52d6b39465520f5d67e0ddee95c569f44087",
    "af14d8b2e0092a5cd21ddddf2b9f1940268b39ae9e2aaa20ecb92f5a7122cbdf",
    "c522af30eae30680096baff1c5928b43b236757654f6aae14ec9e6177a773049",
    "622c82989f636f7504fdd04d1bbf2115ad8630caa0366a31521766803b01ce0e",
    "ac46e9ab088bac21884918f657fba1ea03d94a2b4532e27ff7c2ad33a988bd72",
    "7f15d2b616000d14399fd093982da53c7c0e0d6213907168ae70ff6ae50f4e15",
    "1ac26a9f01b62db2c2684bf37f33983d64b13b289b4e148be5616b106e8886ec",
    "eea39e31053fb045018b30aa38379a72fbab11007d5ddf3d792c9c7af9ee3b87",
    "1e3d9944d037742955d215771ba2c7581ba26e84b794be7e80066eef869146ea",
    "32ef6ac39d4a1e399397c6196dbe670239ded3eb0698b78e089f180fcc6d1c6b",
    "fde21a2ca8f38a25bee005cf8aa61204734e5803354fd2e4ec8c86b3571491a2",
    "6055cc92df1a551fc9cd7f6347bf343361b1d8332f5bf7a8326c543325c04df0",
    "10dd62b55591107e16e5ad8a5576ad32d1555f2828ac3c64c98e5661daefb0ac",
    "5160cc7d069403f025136529c3a11f828340be15ea59b27d86f73cc6c45df247",
    "0fd7d94df9a08e8450b79a316be503b2db27a0a5ad0fe9e814b4f3664329c9b1",
    "8c16122185f67f28567613025d6f39d4e10f3fb9a9d2022ed93b03ece503b281",
    "33294ab26d4441f8fced3455017c28a7c2dfc571f6b5d1957f0c44eac5f98c66",
    "5737efab3184b9f905bfff0e7e4daf7cab770b6cddf548cae0cf236c95a6d5c9",
    "8d814b113136e14d004b88ac5c2bcf16b93455704ffc09fa82d129adf577d11b",
    "40c30fd6a46c69d16e0bc87fdebeff417c653766a311dfb179073172c7ceb3ec",
    "2258a114f080ab56e3f1e2341ec4bc6d32834ad4290b9eb2fb5fed8e2158b372",
    "ff71fd1a83b5642a29a6664636a468335d9b180f6dfbeb6ceb69d4fd8f491dab",
}
SOBRA_DO_AUTOGRAFO = 45  # palavras do carimbo e do cabeçalho da Assembleia, que o LEGIS não traz
NOTA_DE_IMAGEM = "A página do LEGIS traz no ato"
ANEXO_JA_NO_TEXTO = 0.9  # parte das sequências de quatro palavras do PDF que já está no corpo do ato
rede = RedeConformeRobots(rps=1, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})


def limpo(trecho):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", trecho)).replace("\xa0", " ").split())


def sem_acento(s):
    return s.lower().translate(str.maketrans("áâãàéêíóôõúç", "aaaaeeiooouc"))


# A LC 57 altera uma lei de julho de 1997 e saiu no Diário em maio de 1998; a Lei 251 saiu em setembro de 1969.
DATA_ERRADA = {("lei complementar", "57", "1997-05-28"): "1998-05-28", ("lei ordinaria", "251", "1968-04-14"): "1969-04-14"}


def ler(pagina):
    """{tipo, numero, letra, data, publicacao, ementa, alteracoes, anexos, corpo} da página; None se o id não tem ato."""
    inicio, janela = pagina.find('<div id="body-law">'), pagina.find('id="modal_informacao"')
    if inicio < 0 or janela < inicio:
        raise ValueError("página sem o corpo ou sem a ficha")
    ficha = pagina[janela:pagina.index("</table>", janela)]
    titulo = limpo(re.search(r'(?s)<th colspan="2">(.*?)</th>', ficha)[1])
    m = TITULO.match(titulo)
    if not m:
        if re.search(r"\d", titulo):
            raise ValueError(f"título que não se lê: {titulo}")
        return None
    campos = {limpo(k): limpo(v) for k, v in FICHA.findall(ficha)}
    corpo = pagina[inicio + len('<div id="body-law">'):janela]
    texto, _, resto = corpo.partition('id="texto_publicado_doe">')
    nota = limpo(resto[:resto.index("</span>")])
    anexos = [(limpo(nome), endereco) for nome, endereco in
              re.findall(r'(?s)<tr[^>]*>\s*<td[^>]*>(.*?)</td>.*?href="(https://legis\.ac\.gov\.br/anexos/[^"]+)"', resto)]
    tipo, numero, data = sem_acento(m[1]), m[2].replace(".", ""), f"{m[6]}-{m[5]}-{m[4]}"
    return {"tipo": tipo, "numero": numero, "letra": m[3] or "", "data": DATA_ERRADA.get((tipo, numero, data), data),
            "publicacao": campos.get("Publicação", ""), "ementa": campos.get("Ementa", ""), "alteracoes": campos.get("Alterações", ""),
            "anexos": anexos, "nota": nota, "corpo": texto[:texto.rindex("<span")]}


def revogada(alteracoes):
    """True se a ficha diz que o ato inteiro foi revogado; None nos demais casos, que o portal não afirma vigentes."""
    return True if re.search(r"(?:^|\. ?)Revogad[ao] pel", alteracoes) else None


def situacao(alteracoes):
    return re.sub(r"\s+,", ",", re.sub(r"(\d) - ([A-Z])\b", r"\1-\2", alteracoes))


def confere_epigrafe(md, ato):
    """O motivo de o texto não ser o do ato da ficha, ou None."""
    plano = re.sub(r"[*\\#>~]|</?\w+[^>]*>", "", md)
    m = EPIGRAFE.match(plano)
    if not m:
        return "o texto não começa pela epígrafe"
    if re.sub(r"\s+", " ", m[1].upper()) != TIPOS[ato["tipo"]][3] or m[2].replace(".", "").lstrip("0") != ato["numero"].lstrip("0"):
        return f"epígrafe de outro ato: {' '.join(plano[:80].split())}"
    data = data_do_texto(" ".join(plano[:200].split()), numero=int(ato["numero"]), mes_aproximado=True)
    return f"a epígrafe dá outra data ({data}), e a ficha, {ato['data']}" if data and data != ato["data"] else None


def com_as_letras(corpo):
    """O corpo com a letra das alíneas que a página só mostra pelo estilo da lista: <ol style="list-style-type: lower-alpha">."""
    def lista(m):
        letra = iter(range(int(m[1] or 1), 27))
        return re.sub(r"(?i)</li>", "</div>", re.sub(r"(?i)<li\b[^>]*>", lambda _: f"<div>{chr(96 + next(letra))}) ", m[2]))

    return re.sub(r'(?is)<ol(?=[^>]*lower-alpha)(?:[^>]*?\bstart="(\d+)")?[^>]*>((?:(?!<ol\b).)*?)</ol>', lista, corpo)


def texto(ato, url):
    """(Markdown do ato, imagens que ficam de fora)."""
    imagens = []
    md = converter(com_as_letras(ato["corpo"]), url, lambda _: "", imagens=imagens, do_word=True)  # o brasão fica fora do campo do texto
    return tabelas_enxutas(legivel(md)).strip() + (f"\n\n{ato['nota']}" if re.search(r"\d", ato["nota"]) else ""), imagens


def nota_das_imagens(imagens):
    return f"\n\n> {NOTA_DE_IMAGEM} {len(imagens)} {'imagem' if len(imagens) == 1 else 'imagens'}, que esta transcrição não tem: " + ", ".join(imagens)


def meta_do(ato, url, id_):
    d, tipo = ato["data"], TIPOS[ato["tipo"]][1]
    numero = ato["numero"] + (f"-{ato['letra']}" if ato["letra"] else "")
    milhar = f"{int(ato['numero']):,}".replace(",", ".") + (f"-{ato['letra']}" if ato["letra"] else "")
    return [("titulo", f"{'Lei' if tipo == 'Lei Ordinária' else tipo} nº {milhar}, de {d[8:]}/{d[5:7]}/{d[:4]}"), ("uf", UF), ("tipo", tipo),
            ("numero", numero), ("data", d), ("ementa", ato["ementa"]), *([("situacao", situacao(ato["alteracoes"]))] if ato["alteracoes"] else []),
            ("revogada", revogada(ato["alteracoes"])), ("publicacao", f"DOE de {ato['publicacao']}" if ato["publicacao"] else ""),
            ("versao_texto", "LEGIS/AC, modo Padrão"), ("fonte", url), ("id_fonte", f"LEGIS-AC:{id_}")]


def com_situacao(texto_, ato, url):
    """O arquivo da lei com a situação da ficha do LEGIS no cabeçalho."""
    if not ato["alteracoes"]:
        return texto_
    cabecalho, sep, resto = texto_.partition("\n---\n")
    linhas = cabecalho.split("\n")
    fonte = next(x for x in linhas if x.startswith("fonte:"))
    novas = [f"situacao: {json.dumps(situacao(ato['alteracoes']), ensure_ascii=False)}",
             "revogada: true" if revogada(ato["alteracoes"]) else "revogada: null"]
    if "legis.ac.gov.br" not in fonte:
        novas.append(f"situacao_url: {json.dumps(url)}")
    linhas = [x for x in linhas if not re.match(r"(?:situacao|revogada|situacao_url):", x)]
    i = next(i for i, x in enumerate(linhas) if x.startswith("ementa:")) + 1
    return "\n".join(linhas[:i] + novas + linhas[i:]) + sep + resto


def levar_situacao(pasta, aplicar):
    """Contagem das leis publicadas a que a ficha acrescenta a situação."""
    fichas = {}
    for a in os.listdir(pasta):
        if a.endswith(".html.gz"):
            with gzip.open(os.path.join(pasta, a)) as f:
                ato = ler(f.read().decode("utf-8"))
            if ato:
                url = f"{B}/{a[:-len('.html.gz')]}"
                fichas[url] = ato
                fichas.setdefault((ato["tipo"], ato["numero"].lstrip("0") + ato["letra"], ato["data"]), (url, ato))
    conta = collections.Counter()
    for tipo, (dir_, _, _, _) in TIPOS.items():
        for raiz, _, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF, dir_)):
            for a in arquivos:
                caminho = os.path.join(raiz, a)
                with open(caminho, encoding="utf-8") as f:
                    velho = f.read()
                cab = velho.split("\n---\n")[0]
                campo = {k: v for k, v in re.findall(r'(?m)^(fonte|numero|data): "?([^"\n]*)', cab)}
                url = campo["fonte"].replace("//www.", "//")
                if url in fichas:
                    ato = fichas[url]
                else:
                    url, ato = fichas.get((tipo, re.sub(r"[^\dA-Z]", "", campo["numero"].upper()).lstrip("0"), campo["data"]), (None, None))
                if not ato:
                    conta["sem ficha"] += 1
                    continue
                novo = com_situacao(velho, ato, url)
                if novo == velho:
                    conta["sem mudança"] += 1
                    continue
                conta["revogada" if "\nrevogada: true" in novo.split("\n---\n")[0] else "modificada"] += 1
                if aplicar:
                    with open(caminho, "w", encoding="utf-8") as f:
                        f.write(novo)
    return conta


def sequencias(texto_):
    palavras = re.findall(r"\w+", re.sub(r"<[^>]+>", " ", texto_).lower())
    return {tuple(palavras[i:i + 4]) for i in range(len(palavras) - 3)}


def legivel(texto_):
    """O texto sem os códigos próprios da fonte: marcadores de lista e letras ligadas ("Ɵ" é "ti")."""
    simbolos = {0xF0B2: "◈"}  # o sinal da Wingdings 2 antes do número da página, no plano plurianual
    if re.search(r"(?<=[^\W_])Ɵ(?=[^\W_])", texto_):
        simbolos.update({0xF0DE: "fi", 0xF0DF: "fl"})
        texto_ = texto_.replace("Ɵ", "ti").replace("ơ", "tí")
    return uso_privado.ler(texto_, simbolos)


def secao_do_anexo(nome, bruto, corpo):
    """(seção em Markdown ou None, estado da pendência ou None, motivo) de um PDF anexo."""
    cabeca = f"## Anexo da fonte: {nome}\n\nArquivo `{nome}` do LEGIS (SHA-256 `{hashlib.sha256(bruto).hexdigest()}`)"
    try:
        blocos, plano = extrair_camada_textual(bruto)
    except ValueError as e:
        motivo = str(e).split(":")[0].split(";")[0]
        return f"{cabeca}, sem transcrição neste arquivo: {motivo}.", "anexo_em_arquivo_sem_transcricao", motivo
    do_anexo = sequencias(plano)
    if do_anexo and len(do_anexo & sequencias(corpo)) / len(do_anexo) >= ANEXO_JA_NO_TEXTO:
        return None, None, "já no texto do ato"
    imagens = imagens_alem_de(bruto, BRASOES)
    aviso = f" O arquivo tem {len(imagens)} {'imagem' if len(imagens) == 1 else 'imagens'} que a transcrição não traz." if imagens else ""
    secao = f"{cabeca}, pela camada textual.{aviso}\n\n{legivel(bloco_do_pdf.refeito(blocos) or blocos).strip()}"
    if not imagens:
        return secao, None, ""
    paginas = sorted({p for p, _ in imagens})
    return secao, estado_das_imagens(plano, imagens), f"imagens nas páginas {', '.join(map(str, paginas[:20]))}{' e outras' if len(paginas) > 20 else ''}"


def com_anexos(texto_, anexos, abrir):
    """(arquivo com as seções dos anexos, [(estado, nome, motivo)]); `abrir(url)` devolve os bytes ou None. As seções de antes saem."""
    cabecalho, sep, corpo = texto_.partition("\n---\n")
    if "\n## Anexo da fonte: " in corpo:
        corpo = corpo[:corpo.index("\n## Anexo da fonte: ")].rstrip("\n") + "\n"
        cabecalho = re.sub(r"\nanexos_(?:nao_)?transcritos: [^\n]*", "", cabecalho)
    secoes, feitos, pendentes = [], [], []
    for nome, url in anexos:
        bruto = abrir(url)
        if not bruto:
            secoes.append(f"## Anexo da fonte: {nome}\n\nArquivo `{nome}` do LEGIS, que o portal não entrega.")
            pendentes.append(("anexo_em_arquivo_sem_transcricao", nome, url, "", "o portal não entrega o arquivo"))
            continue
        sha = hashlib.sha256(bruto).hexdigest()
        secao, estado, motivo = secao_do_anexo(nome, bruto, corpo)
        if secao:
            secoes.append(secao)
        if estado:
            pendentes.append((estado, nome, url, sha, motivo))
        if secao and estado != "anexo_em_arquivo_sem_transcricao":
            feitos.append(f"{nome} (sha256 {sha})")
    if not secoes:
        return texto_, pendentes
    if feitos:
        cabecalho += "\nanexos_transcritos: " + json.dumps(f"{len(feitos)}, pela camada textual do PDF: " + "; ".join(feitos), ensure_ascii=False)
    fora = [f"{nome} ({motivo})" for estado, nome, _, _, motivo in pendentes if estado == "anexo_em_arquivo_sem_transcricao"]
    if fora:
        cabecalho += "\nanexos_nao_transcritos: " + json.dumps(f"{len(fora)}: " + "; ".join(fora), ensure_ascii=False)
    corpo = corpo.rstrip("\n") + "\n\n" + "\n\n".join(secoes) + "\n"
    return bloco_do_pdf.com_o_hash_do_texto(cabecalho, corpo.lstrip("\n").partition("\n\n")[2]) + sep + corpo, pendentes


REGRA_DOS_ANEXOS = "scripts/estados/ac.py: com_anexos"
MOTIVOS = {
    "anexo_em_arquivo_sem_transcricao": "O texto do ato está completo, e o anexo está num arquivo sem transcrição fiel: ",
    "conteudo_visual_sem_transcricao": "O ato ou o PDF do anexo tem imagens que a transcrição não traz: ",
    "pagina_em_imagem_sem_transcricao": "O PDF do anexo tem página só em imagem, que a transcrição não traz: ",
}


def aberto(pdfs, url):
    """Os bytes do PDF guardado, ou None."""
    arquivo = os.path.join(pdfs, url.split("/anexos/")[1].replace("/", "_"))
    if not os.path.exists(arquivo):
        return None
    with open(arquivo, "rb") as f:
        return f.read()


def levar_anexos(pasta, pdfs, aplicar):
    """Contagem dos atos cujo texto veio do LEGIS e que ganham os anexos em PDF; anota as pendências no registro."""
    conta, novas = collections.Counter(), {}
    for dir_, _, _, _ in TIPOS.values():
        for raiz, _, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF, dir_)):
            for a in sorted(arquivos):
                caminho = os.path.join(raiz, a)
                with open(caminho, encoding="utf-8") as f:
                    velho = f.read()
                m = re.search(r'(?m)^fonte: "?https://(?:www\.)?legis\.ac\.gov\.br/detalhar/(\d+)', velho.split("\n---\n")[0])
                pagina = m and os.path.join(pasta, f"{m[1]}.html.gz")
                if not m or not os.path.exists(pagina):
                    continue
                with gzip.open(pagina) as f:
                    ato = ler(f.read().decode("utf-8"))
                nota = re.search(rf"(?m)^> {NOTA_DE_IMAGEM} (.*?), que .*?: (.*)$", velho)
                if not ato or not (ato["anexos"] or nota):
                    continue
                novo, pendentes = com_anexos(velho, ato["anexos"], lambda u: aberto(pdfs, u))
                if nota:
                    pendentes.append(("conteudo_visual_sem_transcricao", "corpo do ato", nota[2], "", nota[1]))
                conta["sem mudança" if novo == velho else "com anexo"] += 1
                conta.update(estado for estado, *_ in pendentes)
                if aplicar and novo != velho:
                    with open(caminho, "w", encoding="utf-8") as f:
                        f.write(novo)
                if pendentes:
                    # uma entrada por arquivo: vale o caso mais grave, na ordem de MOTIVOS
                    estado = next(e for e in MOTIVOS if any(p[0] == e for p in pendentes))
                    path = os.path.relpath(caminho, os.path.dirname(RAIZ_ESTADUAIS))
                    novas[path] = {
                        "path": path, "sha256_md": hashlib.sha256(novo.encode()).hexdigest(), "estado": estado,
                        "motivo": MOTIVOS[estado] + "; ".join(f"{nome} ({motivo})" for _, nome, _, _, motivo in pendentes) + ".",
                        "evidencia": {"fonte": f"{B}/{m[1]}", "regra": REGRA_DOS_ANEXOS,
                                      "anexos": [{"nome": nome, "url": url, "sha256": sha} for _, nome, url, sha, _ in pendentes]}}
    if aplicar and novas:
        raiz = os.path.dirname(RAIZ_ESTADUAIS)
        registro = [x for x in pendencias_integralidade.ler(raiz) if x["path"] not in novas and x["evidencia"].get("regra") != REGRA_DOS_ANEXOS]
        pendencias_integralidade.gravar(raiz, registro + list(novas.values()), dt.date.today().isoformat())
    return conta


def paginas_por_ato(pasta):
    """{(pasta do acervo, número com a letra, ano): (id, ato)} das páginas guardadas."""
    atos = {}
    for a in os.listdir(pasta):
        if a.endswith(".html.gz"):
            with gzip.open(os.path.join(pasta, a)) as f:
                ato = ler(f.read().decode("utf-8"))
            if ato:
                atos[(TIPOS[ato["tipo"]][0], ato["numero"].lstrip("0") + ato["letra"], ato["data"][:4])] = (int(a.split(".")[0]), ato)
    return atos


def palavras(texto_):
    return len(re.findall(r"[^\W\d_]{4,}", re.sub(r"<[^>]+>", " ", texto_)))


def no_lugar_do_ocr(pasta, pdfs, aplicar):
    """Contagem das leis de texto escaneado do SAPL que passam ao do LEGIS."""
    atos, conta, mantidas = paginas_por_ato(pasta), collections.Counter(), []
    for dir_ in ("leis-ordinarias", "leis-complementares"):
        for raiz, _, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF, dir_)):
            for a in sorted(arquivos):
                caminho = os.path.join(raiz, a)
                with open(caminho, encoding="utf-8") as f:
                    cab, _, velho = f.read().partition("\n---\n")
                if AVISO_OCR.strip() not in velho[:1500] or "sapl.al.ac.leg.br" not in cab:
                    continue
                numero, data, sapl = (re.search(rf'(?m)^{k}: "?([^"\n]*)', cab)[1] for k in ("numero", "data", "fonte"))
                chave = (dir_, re.sub(r"[^\dA-Z]", "", numero.upper()).lstrip("0"), data[:4] or os.path.basename(raiz))
                if chave not in atos:
                    conta["sem página no LEGIS"] += 1
                    continue
                id_, ato = atos[chave]
                url = f"{B}/{id_}"
                try:
                    md, imagens = texto(ato, url)
                    motivo = confere_epigrafe(md, ato)
                except Retida as e:
                    motivo = str(e)
                if not motivo:
                    completo = com_anexos(f"---\n---\n{md}\n", ato["anexos"], lambda u: aberto(pdfs, u))[0]
                    nova, antiga = palavras(completo), palavras(velho)
                    if nova < 0.9 * antiga and antiga - nova > SOBRA_DO_AUTOGRAFO:
                        motivo = f"o texto do LEGIS tem {nova} palavras, e o do SAPL, {antiga}"
                if motivo:
                    conta["mantida"] += 1
                    mantidas.append({"path": os.path.relpath(caminho, os.path.dirname(RAIZ_ESTADUAIS)), "legis": url, "motivo": motivo})
                    continue
                conta["trocada"] += 1
                if aplicar:
                    meta = [*meta_do(ato, url, id_), ("observacao_fonte", f"A Assembleia tem o ato escaneado: {sapl}")]
                    if imagens:
                        md += nota_das_imagens(imagens)
                    with gzip.open(os.path.join(pasta, f"{id_}.html.gz")) as f:
                        gravar(caminho, os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", dir_, os.path.basename(raiz), a[:-3] + ".legis.html.gz"), f.read(),
                               meta, f"# {meta[0][1]}\n\n{md}\n")
    if aplicar:
        with open(os.path.join(RAIZ_ESTADUAIS, UF, "_ocr-mantido.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in mantidas)
    for x in mantidas:
        print(x["path"], x["legis"], x["motivo"])
    return conta


def do_acervo():
    """{(pasta, número com a letra, ano)} dos atos do Acre que já estão no acervo, menos os deste coletor."""
    chaves = set()
    for pasta, _, _, _ in TIPOS.values():
        for raiz, _, arquivos in os.walk(os.path.join(RAIZ_ESTADUAIS, UF, pasta)):
            for a in arquivos:
                with open(os.path.join(raiz, a), encoding="utf-8") as f:
                    cab = f.read(6000).split("\n---\n")[0]
                numero = re.search(r'(?m)^numero: "?([^"\n]*)', cab)[1]
                data = re.search(r'(?m)^data: "?(\d{4})', cab)  # a norma sem data está na pasta do ano
                chaves.add((pasta, re.sub(r"[^\dA-Z]", "", numero.upper()).lstrip("0"), data[1] if data else os.path.basename(raiz)))
    return chaves


def processar(id_, pasta, ja, aplicar):
    """(resultado, detalhe) de um id."""
    url, arquivo = f"{B}/{id_}", os.path.join(pasta, f"{id_}.html.gz")
    if os.path.exists(arquivo):
        with gzip.open(arquivo) as f:
            dados = f.read()
    else:
        st, dados, _ = rede.get(url)
        if st != 200:
            return "http", {"id": id_, "motivo": f"HTTP {st}"}
        with gzip.open(arquivo + ".tmp", "wb") as f:
            f.write(dados)
        os.replace(arquivo + ".tmp", arquivo)
    ato = ler(dados.decode("utf-8"))
    if ato is None:
        return "sem ato", None
    dir_, _, sigla, _ = TIPOS[ato["tipo"]]
    ano = ato["data"][:4]
    if (dir_, ato["numero"].lstrip("0") + ato["letra"], ano) in ja:
        return "já no acervo", None
    base = {"id": id_, "url": url, "ato": f"{ato['tipo']} {ato['numero']}{ato['letra']}/{ano}"}
    try:
        md, imagens = texto(ato, url)
    except Retida as e:
        return "retida", base | {"motivo": str(e)}
    if motivo := confere_epigrafe(md, ato):
        return "retida", base | {"motivo": motivo}
    if imagens:
        md += nota_das_imagens(imagens)
    destino, fonte = caminhos(UF, dir_, ano, f"{sigla}-{ato['numero']}{'-' + ato['letra'].lower() if ato['letra'] else ''}-{ano}-legis{id_}")
    meta = meta_do(ato, url, id_)
    if aplicar:
        gravar(destino, fonte, dados, meta, f"# {meta[0][1]}\n\n{md}\n")
    return "nova", None


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--paginas", required=True)
    p.add_argument("--ids", default="1-7000")
    p.add_argument("--anexos", metavar="PDFS")
    p.add_argument("--no-lugar-do-ocr", action="store_true")
    p.add_argument("--situacao", action="store_true")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    if a.situacao:
        print(dict(levar_situacao(a.paginas, a.gravar)))
        return
    if a.no_lugar_do_ocr:
        print(dict(no_lugar_do_ocr(a.paginas, a.anexos, a.gravar)))
        return
    if a.anexos:
        print(dict(levar_anexos(a.paginas, a.anexos, a.gravar)))
        return
    primeiro, ultimo = map(int, a.ids.split("-"))
    ja, conta, falhas = do_acervo(), collections.Counter(), []
    with concurrent.futures.ThreadPoolExecutor(1) as ex:
        for resultado, detalhe in ex.map(lambda i: processar(i, a.paginas, ja, a.gravar), range(primeiro, ultimo + 1)):
            conta[resultado] += 1
            if detalhe:
                falhas.append(detalhe)
    print(dict(conta))
    base = os.path.join(RAIZ_ESTADUAIS, UF)
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "_falhas-legis.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in falhas)


if __name__ == "__main__":
    main()
