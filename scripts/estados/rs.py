"""Rio Grande do Sul — Sistema LEGIS da Assembleia Legislativa (al.rs.gov.br/legis).

Índice: pesquisa por tipo (POST em M0100008.asp, sessão ASP) e resultados paginados em M0100017.asp; cada página fica em
        `_indice/listagem/`, para retomar sem refazer. A fonte se declara iso-8859-1, mas usa as aspas e os travessões do
        windows-1252 (como iso-8859-1 eles viravam caracteres de controle na ementa).
Texto: M0100099.asp traz um iframe com o PDF da norma (filerepository/repLegis), que tem camada de texto; o endereço vem
       sem escape (espaço, acento, º) e o servidor o quer em UTF-8 com %.

    python3 -I scripts/estados/rs.py [N] [--refazer] [--novas | --retidas] [--tipos 20,2]

--novas deixa de fora o que `_falhas.jsonl` já registra como sem texto; --retidas, só o que a fonte traz em branco; --refazer
refaz a listagem. Imagem no corpo não retém o ato: ele entra com o texto, e a imagem vai para `_anexos_pendentes.jsonl` e para
o registro de pendências de integralidade.
"""
import collections
import datetime as dt
import glob
import hashlib
import html as htmllib
import http.cookiejar
from html.parser import HTMLParser
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (  # noqa: E402
    RAIZ_ESTADUAIS, Rede, caminhos, decodificar, documento_para_md, executar, gravar, html_para_md,
)

import releitura  # noqa: E402
from avisos_fonte import avisos_de_omissao  # noqa: E402
from pdf_texto_fiel import estado_das_imagens, extrair_camada_textual, imagens_alem_de  # noqa: E402

UF = "RS"
B = "https://www.al.rs.gov.br/legis/M010/"
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
POR_PAGINA = 50
PENDENTES = os.path.join(RAIZ_ESTADUAIS, UF, "_anexos_pendentes.jsonl")
MOTIVOS = {"conteudo_visual_sem_transcricao":
           "A fonte traz, no corpo do ato, imagem (figura, fórmula, mapa ou marca) que não é transcrita: exige conferência no original.",
           "pagina_em_imagem_sem_transcricao":
           "O PDF da fonte traz página só em imagem, sem texto: o arquivo tem as demais páginas e falta a transcrição dessa."}
CONTROLE = re.compile("[\x00-\x08\x0b\x0e-\x1f\x80-\x9f\ufffd]")  # PDF com fonte sem mapa de caracteres, sobretudo
# cboTipoNorma do LEGIS -> (pasta, tipo canônico, prefixo). O seletor oferece dez tipos e o
# raspador pedia quatro. Ficam de fora "DIV - DIVERSOS", que é caixa de miscelânea sem espécie
# definida, e "OSG - ORDEM DE SERVIÇO DO GOVERNADOR", que é ato de administração interna.
# Os quatro primeiros prefixos já estão gravados e não mudam.
TIPOS = {
    "23": ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    "2": ("leis-complementares", "Lei Complementar", "lc"),
    "20": ("leis-ordinarias", "Lei Ordinária", "lei"),
    "26": ("decretos-lei", "Decreto-Lei", "dl"),
    "3": ("decretos", "Decreto", "dec"),
    "4": ("decretos-legislativos", "Decreto Legislativo", "dlg"),
    "22": ("resolucoes", "Resolução", "res"),
    "5": ("resolucoes", "Resolução", "res-mesa"),
}
CABECALHO = {"Assembleia Legislativa do Estado do Rio Grande do Sul", "Sistema LEGIS - Texto da Norma",
             "Carregando a página. Aguarde...", "Carregando a página. Aguarde ..."}
BRASOES_LEGIS_SHA256 = {
    "3623056bc283f74acf9baff539fd64a3ea4525d0c4698b601099984ff0da5c1c",
    "3f43a31003be03369ace78d9d98c08cfc1ef716928681365559f39dfac24fc85",
    "8b4827fcf5ec584241668661f5e3b5e326659243f93dc2a41d4fb99a47e512dd",
    "a0f97b976f0ff8a59e8bb2983a1ae64a95a263d0d516f339c9e6b786ff2061f5",
    "d02ad5068bea8d90d536a4acb877100d4251286c0a1ba2cf48e6a0304ac84cac",
}
# Brasões, logotipos e sombras de quadro dos formulários, examinados um a um em 03/12/2026.
LOGOTIPOS_SHA256 = {
    "036ebd572452acd62b6973fc30380f65bc569469327ef458f303a42c8d1895cb",
    "05d0b82ed52376bb1ff17fa30668bea78bc1319ce08ffba0802b243b6632b35f",
    "0d1a77d45b59f581e98d003cdcf81a3a91454fab3d8e1bc874d63796ead6f2da",
    "1991b830862ea9320b190ef06cb71fa16b87c332a19cec9d4a07a00bf6538501",
    "2254a19f04ae9edf018b95b461dcc9e488b7a34bbcf2a1759fedeadd34cfddb5",
    "335bd9c8901b295e8046a3f62120ebe1f8789612de2e0b220b53f801e54fdbad",
    "357426224fc9e9289fbc5c080f520d136ab75cdf8eb0a6053f27c9081914fe2d",
    "35865229e05f8e17e87b04749f98c51f59105ca9a1097dd5629b78b24d923bec",
    "43f9a8293020e028f9a80539f627290912eab884096fbe5b07a1d57b37e7a062",
    "4eecca5096dd0f777aa27236f8de63226a990c39cb62a2c79d42e883f691f24f",
    "6774da20833ba85ba0b059ca4efee76349758ab0161cc565d58a2b5140b11581",
    "685cbc057103fa5690a1dff02ba26d05adecc338f2c08a2d1aa7f695226d19d4",
    "68fe22cf98183bcb6a304f469c808d7c2125b1bec290e28d59dd49efbf27d4da",
    "6b99a36c9d67a13325ae1187d374ae5128cadb5b2d66bdec43aa3e01c90ca8cb",
    "6eee9781ab6b1f74c4a4661e76dbc083c2473629ce402c39d0ef34637f38b933",
    "7e30b9491c800695f76b702a0bf2282e38ac642280ae6bf90596aa8a437c38f3",
    "82b9abbc42660da1ebddebf371ce6088d9080a396d4b890123ffadc6224753c7",
    "8bc20bc1b81216d6f35f9bfcdc871ce9e234f08b79b3d9346420d31768da1464",
    "8f2184d1fba55e5830196ba496f6fc62be8149e31e320c26ae1f8c6679c1e2e4",
    "abb9ab77ca7d75791d32b15237d7936cf82fdf87e8db377276fae79389d348d9",
    "b8e7b6b327a1945a876b9b5d38e0f8c092be4ede7df5296ebe8c86cc516b24d4",
    "bc25ce05ac63f7d9396321df56c01fdcb1e32e7be77e155f29be8f389a06f1d3",
    "c124ff8b9dca49f8861700c95813f747497ec1d682e569bdc581884420070b33",
    "cc560a68975d947ba997c09c9545efcd965233c6caf62339914fb41c7f659279",
    "d0d26786c46ebb9f3077df69f4084251a4903f5331a136aae1dcc235a72b3ac9",
    "ec9f8b651cd9130844b40304c24f2c47680962122e2701958375b07928cec2ca",
    "eeb51c830b94f2c7bc73a5b22829f8606dd93484109ee623d8bb13cc05785f50",
    "faefeceb5a3edce8b0506ff9b5abc07bd9dd5a0290e9dc0b383b346d14607329",
}

# Espécie, sem acento e em minúsculas, que a epígrafe de cada tipo traz.
ESPECIES = {"23": "emenda constitucional", "2": "lei complementar", "20": "lei", "26": "decreto lei", "3": "decreto",
            "4": "decreto legislativo", "22": "resolucao", "5": "resolucao de mesa"}
MESES = {m: i for i, m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
EPIGRAFE = re.compile(
    r"\W*(d\wcret[o0](?:[ -]lei|[ -]legislativo)?|lei(?: complementar)?|resolucao(?: de mesa)?|emenda constitucional)\s*(?:n[ºo°ª.\s]*)?\s*"
    r"(\d(?:[ ]?\.[ ]?\d|[ ](?=\d{3}\b)|\d)*)(?:/(\d{4}))?(?:\D{0,6}?\bde\s+(\d{1,2})[º°o]?\s+de\s+([a-z]+)\s+de\s+(\d{4}))?")
# Atos com a epígrafe de outro por engano da fonte, mas com o próprio texto (conferidos um a um).
EPIGRAFE_ERRADA = {"55171"}
# Lei sem texto sob o próprio código, mas com ele sob o de outro ato: a 7.782/1983 está na página do Decreto 31.130.
TEXTO_EM = {"71204": "24005"}

rede = Rede(rps=3, headers={"User-Agent": AGENTE})
LINHA = re.compile(
    r'name="Hid_NumeroNorma\d+" value="([^"]*)".*?name="Hid_IdNorma\d+" value="(\d+)".*?'
    r'<td[^>]*class="TextoMenor2"[^>]*>\s*([\d/]+)\s*</td>\s*<td[^>]*class="TextoMenor2"[^>]*>(.*?)</td>',
    re.S,
)


class _CelulasTextoNorma(HTMLParser):
    """O LEGIS antigo põe o cabeçalho e depois a norma em duas células próprias, às vezes com tabelas sem </td> nem </tr>."""
    def __init__(self, texto):
        super().__init__(convert_charrefs=False)
        self.texto = texto
        self.linhas = [0] + [m.end() for m in re.finditer("\n", texto)]
        self.tabelas = 0  # tabelas abertas
        self.inicio = None
        self.nivel = None
        self.celulas = []

    def posicao(self):
        linha, coluna = self.getpos()
        return self.linhas[linha - 1] + coluna

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tabelas += 1
        attrs = dict(attrs)
        if (self.inicio is None and tag == "td"
                and (attrs.get("valign") or "").lower() == "top"
                and attrs.get("colspan") == "2"):
            self.inicio = self.posicao() + len(self.get_starttag_text())
            self.nivel = self.tabelas

    def handle_endtag(self, tag):
        if tag == "td" and self.inicio is not None and self.tabelas == self.nivel:
            self.celulas.append(self.texto[self.inicio:self.posicao()])
            self.inicio = self.nivel = None
        elif tag == "table":
            self.tabelas -= 1
            if self.inicio is not None and self.tabelas < self.nivel:  # fechou a tabela de fora: a célula não tem fim
                self.nivel = -1


def corpo_html_legis(texto):
    """Extrai a última célula de texto da estrutura conhecida, preservando anexos.

    O logo, a impressora e os botões estão fora dessa célula. Imagens e tabelas
    normativas dentro dela permanecem, inclusive os seus rowspan/colspan.
    """
    if not re.search(r'class=["\'][^"\']*\bform-mais-info\b', texto, re.I):
        return None
    parser = _CelulasTextoNorma(texto)
    parser.feed(texto)
    if parser.inicio is not None or len(parser.celulas) < 2:
        return None
    return parser.celulas[-1]


class SemRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def sessao():
    cj = http.cookiejar.CookieJar()
    return (
        urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)),
        urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj), SemRedirect),
    )


def abrir(op, caminho, dados=None, ref=None, tentativas=5):
    h = {"User-Agent": AGENTE, **({"Referer": ref} if ref else {})}
    req = urllib.request.Request(B + caminho, data=urllib.parse.urlencode(dados).encode() if dados else None, headers=h)
    for n in range(tentativas):
        rede.limite.esperar()
        try:
            return op.open(req, timeout=300).read().decode("cp1252", "replace")
        except urllib.error.HTTPError as e:
            if e.code < 500 or n == tentativas - 1:
                raise  # o 302 da pesquisa é tratado por quem chama
        except Exception:
            if n == tentativas - 1:
                raise
        time.sleep(5 * (n + 1) ** 2)


def ler_pagina(html, tipo):
    """(normas, total informado) de uma página de resultados."""
    total = re.search(r"de\s*(\d+)\s*</", html) or re.search(r"Documentos:.*?de\s*(\d+)", re.sub(r"<[^>]+>", " ", html))
    return [{"id": id_, "tipo": tipo, "numero": numero, "data": data,
             "ementa": " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", ementa)).split())}
            for numero, id_, data, ementa in LINHA.findall(html)], int(total.group(1)) if total else None


def listar(tipo, refazer=False):
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "listagem")
    os.makedirs(pasta, exist_ok=True)
    op, itens, pag = None, [], 1
    while True:
        arq = os.path.join(pasta, f"{tipo}-p{pag:04d}.json")
        if os.path.exists(arq) and not refazer:
            with open(arq, encoding="utf-8") as f:
                lote, total = json.load(f)
        else:
            op = op or pesquisar(tipo)
            lote, total = ler_pagina(abrir(op, f"M0100017.asp?txtPage={pag}&txtNumDocs={POR_PAGINA}"), tipo)
            if total is None or len(lote) != min(POR_PAGINA, total - (pag - 1) * POR_PAGINA):
                raise RuntimeError(f"página {pag} do tipo {tipo} veio incompleta: {len(lote)} normas, total {total}")
            with open(arq + ".tmp", "w", encoding="utf-8") as f:
                json.dump([lote, total], f, ensure_ascii=False)
            os.replace(arq + ".tmp", arq)
        itens += lote
        if pag * POR_PAGINA >= total:
            return itens
        pag += 1


def pesquisar(tipo):
    """Sessão com a pesquisa do tipo feita, de que saem as páginas de resultados."""
    op, op_sr = sessao()
    abrir(op, "M0100008.ASP")
    form = dict(
        Hid_IdNorma="", txthNRO_PROPOSICAO="", txthAdin="", txthQualquerPalavra="", txtTipoPesq="dirigida",
        cboTipoNorma=tipo, TxtNumero_Norma="", TxtAno="", txtData="", txtDataInicial="", txtDataFinal="",
        txtPalavraChave="", TxtQualquerPalavra="", CmbPROPOSICAO="", txtProcAdin="", cmbNumero_Docs=str(POR_PAGINA),
        txtOrdenacao="data", txtOperacaoFormulario="Pesquisar",
    )
    try:
        abrir(op_sr, "M0100008.asp", form, B + "M0100008.ASP")
    except urllib.error.HTTPError as e:
        if e.code != 302:
            raise
    return op


def indice(tipos=tuple(TIPOS), refazer=False):
    itens = []
    for tipo in tipos:
        do_tipo = listar(tipo, refazer)
        print(f"[{UF}] índice tipo {tipo}: {len(do_tipo)}", flush=True)
        itens += do_tipo
    return itens


def endereco(src):
    """Endereço do PDF, como vem no iframe da página, pronto para o pedido."""
    return urllib.parse.quote(htmllib.unescape(src.decode("cp1252", "replace")).strip(), safe=":/?&=%#+,;@!~*'()")


def falhas(arquivo):
    """O registro de falhas."""
    if not os.path.exists(arquivo):
        return []
    with open(arquivo, encoding="utf-8") as f:
        return [json.loads(linha) for linha in f]


def ja_sem_texto(arquivo, so_vazios=False):
    """Códigos que o registro de falhas já dá como sem texto na fonte; com `so_vazios`, só os que a página traz em branco."""
    return {str(d["id"]) for d in falhas(arquivo) if d.get("status") == "sem_texto" and d.get("id")
            and (not so_vazios or d.get("motivo") == "documento vazio")} - set(TEXTO_EM)


def reconciliar(arquivo, no_acervo):
    """Uma linha por norma no registro de falhas, a última, e só da norma que não está no acervo."""
    ultimas = {}
    for d in falhas(arquivo):
        achado = re.search(r"'id': '(\d+)'", d.get("item", ""))
        id_ = str(d.get("id") or (achado[1] if achado else ""))
        if not id_ or id_ in no_acervo:
            continue
        if d["status"] == "erro":
            if ultimas.get(id_, {}).get("status") == "sem_texto":  # a falha de rede não desfaz o que já se sabe
                continue
            d = {"id": id_, "erro": d.get("erro"), "status": "erro"}
        ultimas[id_] = d
    with open(arquivo + ".tmp", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(ultimas[i], ensure_ascii=False) + "\n" for i in sorted(ultimas, key=int))
    os.replace(arquivo + ".tmp", arquivo)


def texto_do_pdf(doc):
    """(Markdown, quantas imagens ele não transcreve, onde elas estão, estado da pendência) do PDF."""
    corpo, texto = extrair_camada_textual(doc)
    imagens = imagens_alem_de(doc, BRASOES_LEGIS_SHA256 | LOGOTIPOS_SHA256)
    onde = [f"página {n}, {dimensoes}" for n, dimensoes in imagens]
    if len(imagens) > 20:
        onde = [f"página {n}, {q} imagens" if q > 1 else f"página {n}, 1 imagem" for n, q in sorted(collections.Counter(n for n, _ in imagens).items())]
    return corpo, len(imagens), onde, estado_das_imagens(texto, imagens)


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c)).lower()


def epigrafe(corpo):
    """(espécie, número, data ou ano, linha) da epígrafe nas primeiras linhas do texto; None se não há."""
    linhas = [" ".join(ln.split()) for ln in re.sub(r"[*\\\\#~`>]", "", corpo).splitlines() if ln.strip()]
    for linha in linhas[:14]:
        m = EPIGRAFE.match(sem_acento(linha))
        if m:
            data = f"{m[6]}-{MESES[m[5]]:02d}-{int(m[4]):02d}" if m[5] in MESES else m[3] or ""
            especie = re.sub(r"^d\wcret[o0]", "decreto", m[1]).replace("-", " ")
            return especie, re.sub(r"\D", "", m[2]).lstrip("0"), data, linha
    return None


def presentes(ementa, corpo):
    """Parte das palavras e números da ementa que está no começo do texto."""
    inicio = set(re.findall(r"[a-z]{4,}|\d+", sem_acento(corpo)[:1500].replace(".", "")))
    palavras = re.findall(r"[a-z]{4,}|\d+", sem_acento(ementa).replace(".", ""))
    return sum(p in inicio for p in palavras) / len(palavras) if palavras else 0


def atos_do_indice():
    """{(espécie, número): [atos]} de toda a listagem em cache."""
    atos, pasta = {}, os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "listagem")
    for nome in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else ():
        with open(os.path.join(pasta, nome), encoding="utf-8") as f:
            for it in json.load(f)[0]:
                atos.setdefault((ESPECIES[it["tipo"]], re.sub(r"\D", "", it["numero"]).lstrip("0")), []).append(it)
    return atos


def de_outro_ato(it, corpo, atos):
    """Epígrafe de outro ato do índice, quando o código leva ao texto dele; None se o texto é do ato pedido."""
    achada = epigrafe(corpo)
    if achada is None or it["id"] in EPIGRAFE_ERRADA:
        return None
    especie, numero, data, linha = achada
    if (especie, numero) == (ESPECIES[it["tipo"]], re.sub(r"\D", "", it["numero"]).lstrip("0")):
        return None
    iso = "-".join(reversed(it["data"].split("/")))
    for outro in atos.get((especie, numero), ()):
        if outro["id"] != it["id"] and "-".join(reversed(outro["data"].split("/"))).startswith(data or "?"):
            if presentes(outro["ementa"], corpo) >= presentes(it["ementa"], corpo):
                return linha
    if data and data[:4] != iso[:4] and presentes(it["ementa"], corpo) < 0.5:
        return linha
    return None


ATOS = {}
PENDENCIAS = []


def processar(it):
    pasta, nome, prefixo = TIPOS[it["tipo"]]
    d, m, a = it["data"].split("/") if it["data"].count("/") == 2 else ("", "", "")
    ano = a or "sem-ano"
    it = {**it, "numero": re.sub(r"\s", "", it["numero"])}  # " 43547", "16540 A"
    slug = f"{prefixo}-{it['numero'] or 'sn'}-{ano}-id{it['id']}"
    md, fonte = caminhos(UF, pasta, ano, slug)
    if os.path.exists(md):
        return "pulado", None
    codigo = TEXTO_EM.get(it["id"], it["id"])
    pagina = f"{B}M0100099.asp?Hid_Tipo=TEXTO&Hid_TodasNormas={codigo}&hTexto=&Hid_IDNorma={codigo}"
    st, bruto, ctype = rede.get(pagina, timeout=300)  # a do RICMS leva quase três minutos
    if st != 200 or not bruto:
        return "sem_texto", {"id": it["id"], "http": st}
    src = re.search(rb"<iframe[^>]*src='([^']+)'", bruto, re.I) or re.search(rb'<iframe[^>]*src="([^"]+)"', bruto, re.I)
    if src:  # normas recentes: PDF num iframe
        url = endereco(src.group(1))
        st, doc, ctype = rede.get(url, timeout=300)
        if st != 200 or not doc:
            return "sem_texto", {"id": it["id"], "url": url, "http": st}
    else:  # normas antigas: o texto vem na própria página, em HTML
        url, doc = pagina, bruto
    quantas, imagens, estado, html_legis = 0, [], "conteudo_visual_sem_transcricao", False
    try:
        if doc.startswith(b"%PDF"):
            corpo, quantas, imagens, estado = texto_do_pdf(doc)
        elif "form-mais-info" in (html := decodificar(doc, ctype)):
            fragmento = corpo_html_legis(html)
            if fragmento is None:
                raise ValueError("campo normativo LEGIS sem fechamento comprovado")
            if len(re.sub(r"<[^>]*>|\W", "", fragmento)) < 40:
                raise ValueError("documento vazio")
            imagens, html_legis = [m[:120] for m in releitura.IMAGEM.findall(fragmento)], True
            quantas = len(imagens)
            corpo = releitura.converter(fragmento)
        else:
            corpo, motivo = documento_para_md(doc, url, ctype, CABECALHO)
            if corpo is None:
                raise ValueError(motivo)
    except (ValueError, OSError, subprocess.SubprocessError, releitura.Retida) as exc:
        return "sem_texto", {"id": it["id"], "url": url, "motivo": str(exc)}
    if CONTROLE.search(corpo):
        return "sem_texto", {"id": it["id"], "url": url, "motivo": "texto com caractere de controle: a fonte não dá as letras"}
    if avisos_de_omissao(corpo):
        return "sem_texto", {"id": it["id"], "url": url,
                             "motivo": "fonte declara material normativo não reproduzido"}
    outra = de_outro_ato(it, corpo, ATOS)
    if outra:
        return "sem_texto", {"id": it["id"], "url": url, "motivo": f"a página traz o texto de outro ato: {outra}"}
    anexo = re.fullmatch(r"(\d+)Anex(\w)", it["numero"])  # o LEGIS lista à parte os anexos de alguns decretos
    numero_fmt = anexo[1] if anexo else it["numero"]
    if numero_fmt.isdigit():
        numero_fmt = f"{int(numero_fmt):,}".replace(",", ".")
    titulo = f"{nome} nº {numero_fmt}{f' (Anexo {anexo[2]})' if anexo else ''}, de {it['data']}"
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", nome),
        ("numero", it["numero"]),
        ("data", f"{a}-{m}-{d}" if a else ""),
        ("ementa", it["ementa"]),
        ("revogada", None),
        ("versao_texto", "HTML do Sistema LEGIS (edição e compilação não verificadas)"
         if html_legis else "PDF da Assembleia Legislativa (pode conter texto compilado)"),
        ("fonte", f"{B}M0100018.asp?Hid_IdNorma={it['id']}&Texto=&Origem=1"),
        ("arquivo", url),
    ]
    if imagens:
        meta.append(("imagens_nao_transcritas", f"{quantas}: " + "; ".join(imagens)))
        PENDENCIAS.append({"path": os.path.relpath(md, os.path.dirname(RAIZ_ESTADUAIS)), "estado": estado, "fonte": url,
                           "sha256_html": hashlib.sha256(doc).hexdigest(), "imagens": imagens})
    gravar(md, fonte, doc, meta, f"# {titulo}\n\n{corpo}")
    return "ok", None


def registrar_pendencias():
    """Soma ao manifesto das imagens não transcritas as desta rodada e refaz as entradas dele no registro de pendências."""
    linhas = {d["path"]: d for d in falhas(PENDENTES)}
    linhas.update({d["path"]: d for d in PENDENCIAS})
    releitura.registrar(list(linhas.values()), PENDENTES, MOTIVOS, "scripts/estados/rs.py", dt.date.today().isoformat())


# A Constituição Estadual não está no LEGIS; o texto compilado fica no portal do DAL.
CONST_URL = "https://www2.al.rs.gov.br/dal/LinkClick.aspx?fileticket=WQdIfqNoXO4%3d&tabid=3683&mid=5359"
CONST_PAGINA = ("https://www2.al.rs.gov.br/dal/Legisla%C3%A7%C3%A3o/Constitui%C3%A7%C3%A3o"
                "Estadual/tabid/3683/Default.aspx")


def constituicao():
    md, fonte = caminhos(UF, "constituicao", "1989", "constituicao-rs")
    if os.path.exists(md):
        return
    st, bruto, _ = rede.get(CONST_URL)
    if st != 200 or not bruto:
        print(f"[{UF}] constituição: HTTP {st}", flush=True)
        return
    corpo = html_para_md(decodificar(bruto), {"Constituição Estadual", "Constituição Estadual Compilada"})
    titulo = "Constituição do Estado do Rio Grande do Sul de 1989"
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", "Constituição Estadual"),
        ("data", "1989-10-03"),
        ("revogada", None),
        ("versao_texto", "compilada (texto vigente)"),
        ("fonte", CONST_PAGINA),
        ("arquivo", CONST_URL),
    ]
    gravar(md, fonte, bruto, meta, f"# {titulo}\n\n{corpo}")
    print(f"[{UF}] constituição salva", flush=True)


if __name__ == "__main__":
    constituicao()
    tipos = sys.argv[sys.argv.index("--tipos") + 1].split(",") if "--tipos" in sys.argv else list(TIPOS)
    itens = indice(tipos, refazer="--refazer" in sys.argv)
    arquivo_falhas = os.path.join(RAIZ_ESTADUAIS, UF, "_falhas.jsonl")
    if "--novas" in sys.argv or "--retidas" in sys.argv:
        fora = ja_sem_texto(arquivo_falhas, so_vazios="--retidas" in sys.argv)
        itens = [i for i in itens if i["id"] not in fora]
    itens.sort(key=lambda i: "".join(reversed(i["data"].split("/"))), reverse=True)
    ATOS.update(atos_do_indice())
    print(f"[{UF}] {len(itens)} normas no índice", flush=True)
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        itens = itens[: int(sys.argv[1])]
    executar(UF, itens, processar, workers=3)
    reconciliar(arquivo_falhas, {m[1] for p in glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, "*", "*", "*.md")) if (m := re.search(r"-id(\d+)\.md$", p))})
    if PENDENCIAS:
        registrar_pendencias()
