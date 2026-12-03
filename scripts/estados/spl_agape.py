"""Sistema de legislação usado pela ALES (ES) e pela ALESE (SE): as mesmas páginas ASP.NET.

Índice: `consulta-tipo.aspx` diz quantas normas há de cada espécie e em que anos; `consulta-legislacao.aspx?tipo=T&ano=A`
as lista em cartões, cem por página (postback), com código, título, data, situação e ementa. Cada ano fica em
`estaduais/<UF>/_indice/listagem/`. A exportação em CSV, que este coletor usava, não escapa as aspas da ementa ('Altera o
"caput" do art. 62, da Lei...'): as colunas se deslocavam, o código saía errado e a página que perdia uma linha encerrava
a listagem do ano. Ano sem cartão, página incompleta no meio da lista e código repetido são listagem incompleta, que se
pede de novo.

Texto: o arquivo `/Arquivo/Documents/legislacao/html/...` que a página da norma (`norma.aspx?id=N`) liga; sem ligação
nenhuma, o nome pelo padrão `<prefixo><número><ano>.html`. É HTML do Word, com a redação anterior tachada.

Travas, todas com o motivo em `estaduais/<UF>/_falhas.jsonl`: norma sem texto em HTML, caractere que a decodificação não
reconhece, imagem que não é o brasão, recurso que o Markdown não representa (lista numerada, objeto), trecho oculto,
epígrafe de outra norma, diferença entre o texto visível da fonte e o do Markdown (letras, números, sinais e pontuação)
e diferença no alcance do tachado.

    python3 -I scripts/estados/spl_agape.py ES|SE --listar [--relistar]          # só o índice
    python3 -I scripts/estados/spl_agape.py ES|SE [--tipos 2,3,4] [--anos 1983-1990] [--max N] [--rps 1] [--so-cache]
"""
import argparse
import base64
import collections
import concurrent.futures
import datetime as dt
import glob
import gzip
import hashlib
import html as htmllib
import http.cookiejar
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, gravar, html_para_md  # noqa: E402
from datas import data_do_texto  # noqa: E402
from pe_fidelidade_visivel import comparar_fidelidade, texto_visivel_html  # noqa: E402

AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
LEI = r"LEI(?! COMPLEMENTAR| DELEGADA)"
EMENDA = r"EMENDA(?: À)? CONSTITU(?:CIONAL|IÇÃO)"
CONFIG = {  # tipo na fonte -> (pasta, nome, prefixos do nome do arquivo na fonte, começo da epígrafe)
    "ES": {
        "base": "https://www3.al.es.gov.br",
        "tipos": {
            "1": ("constituicao", "Constituição Estadual", ["CON", "CE"], ""),
            "2": ("emendas-constitucionais", "Emenda à Constituição Estadual", ["EMC", "EC"], EMENDA),
            "4": ("leis-complementares", "Lei Complementar", ["LEC", "LC"], "LEI COMPLEMENTAR"),
            "3": ("leis-ordinarias", "Lei Ordinária", ["LEI"], LEI),
            "8": ("leis-delegadas", "Lei Delegada", ["LED", "LD"], "LEI DELEGADA"),
            "5": ("decretos-legislativos", "Decreto Legislativo", ["DEL", "DL"], "DECRETO[ -]LEGISLATIVO"),
            "7": ("resolucoes", "Resolução", ["RES", "R"], "RESOLUÇÃO"),
            # ficam de fora, de propósito: 10 (Ato Administrativo, interno da Casa), 18 (acórdão da Procuradoria) e os
            # decretos do Executivo (6, 9, 11 e 12), que a Casa só indexa: 28 de 28 conferidos não têm texto
        },
    },
    "SE": {
        "base": "https://aleselegis.al.se.leg.br",
        "tipos": {
            "1": ("constituicao", "Constituição Estadual", ["CE"], ""),
            "2": ("emendas-constitucionais", "Emenda Constitucional", ["EC", "E"], EMENDA),
            "3": ("leis-complementares", "Lei Complementar", ["C", "LC"], "LEI COMPLEMENTAR"),
            "4": ("leis-ordinarias", "Lei Ordinária", ["L", "LEI"], LEI),
            "7": ("decretos-lei", "Decreto-Lei", ["DL"], "DECRETO[ –-]LEI"),
            "8": ("leis-delegadas", "Lei Delegada", ["LD"], "LEI DELEGADA"),
            "6": ("resolucoes", "Resolução", ["RES", "R"], "RESOLUÇÃO"),
        },
    },
}
DDL = "ctl00$ContentPlaceHolder1$ddl_ItensExibidos"
POR_PAGINA = 100
DIAS_ATE_PUBLICAR = 60
CARTAO = re.compile(r'<div class="kt-widget5__section[^"]*">(.*?)<div class="no-print btns-action-consulta">', re.S)
TITULO = re.compile(r'<a href="norma\.aspx\?id=(\d+)[^"]*" class="kt-widget5__title">(.*?)</a>', re.S)
DESCRICAO = re.compile(r'class="kt-widget5__desc">(.*?)</a>', re.S)
FALADA = re.compile(r"onclick=\"EscutarTexto\('(.*?)'\)\">", re.S)
CAMPO = re.compile(r"<span>\s*(Data|Situação):\s*</span>\s*<span[^>]*>(.*?)</span>", re.S)
NUMERO_E_ANO = re.compile(r"\bn[°º]\s*(\S*?)/(\d{4})$")
PROXIMA = re.compile(r'<a id="ContentPlaceHolder1_lbNext"[^>]*\bhref=')
LIGACAO = re.compile(r"""href=\s*['"](/Arquivo/Documents/legislacao/(html|image)/[^'"?]+)""", re.I)
# o brasão que abre o texto: imagens examinadas uma a uma, as de SE em 27/10/2026 (snapshots/se_html_recente)
BRASOES = {
    "480164abb70d2106aa105e34957d8e42d19c3eee97db55a91fae86ab1f0b3c97",  # ES (brasao.png e suas cópias)
    "239e864816d489f4616737e4c33273d56a2d4575618f8e2c99c37e73ca19c4e9",
    "a1f1d83ef457a34986455b9890cf214ec1c05ba5df2b522edef78eac1b50c10f",
    "09b932ca0257e736ea1c33701b7408c8c8ac944ee3af6fae35bcf718fd1eafcc",
    "04cd36b7f1bdead0a75bce14f9906fe56820353fc2e9dbb1c4c13e15fc11143b",
    "5587b423b3fb0901a95d0cfe8d1bba73e7e32fb9be904aa1fbaccacb600097ec",
    "391738753ec6d8f31e7a8ad21480d1a000c3b6045ef1a3275ecfc8ce20c00b77",
    "53f93e721314612fcd634e437a42f95cc194566e8b929f78ca9ba89b4ab76ebb",
    "b0d66a9e52b9fd3800bae06c1676749058af2767ce1af2461f1ebd584f607df5",
    "ff67c803d2e1aff156176127a2509f41c438b352f86b4a0cd6921f97ad7755dd",
    "6f4ed54204860add6112b7a3168294ebd43547cd2b22633c2d91692fc5d06efe",
    "f80fb1e879d822c6a50e7673b476cef097538456e18a9d8f2718925a0be18beb",
    # SE
    "0d527a9c62cf403eac6c8bf41d3375e5ed4885914b230705b094c39da7878272",
    "1fc50b2d464855b8e203432dbc746dc99a4ae7fb94c88f662e6d9612a435ab79",
    "21c18948a2cb9c626eed7064125f63cf6193935dd3967af69e13e8e3a7d5a337",
    "248763c6729f1f98e184972bbea3aa56eb348cdc323e8658310fc00b7c60ff6e",
    "31331045fb310ed78bcf3fabf5ae4b4ae0154b54ecc56cf26667a2d134c331e2",
    "3a4a0ab2a455c12192b77c806e788f3b16bc1387adb63121068d9d81561e1edf",
    "3b29a77760fddae215aa61466bbe637699e1f87eec3c4f406836c196a5e3e4b4",
    "4582394917ab173c66f07d9e3aca37ec4f128b708ddc343500da44e3bfbf7b0b",
    "471f37195a40015442424d1b38468bbf6302005765f4d56e97aae9fb6ce2ded6",
    "4b02f0dff709b8b5c1633a0968cb6cd7e249f87b8a785a5f9c7e2e963010c78d",
    "4bddc7e77b20294219ae7ac184c572ca7eedf45a80dd791b6528c7187376e1f2",
    "5342131bdbf967fb406cc109d1cc39ae6aed292b3fd9f5c5846a48ee1303d600",
    "6503c3fde229020563b454bb9bc1cf44483d4358b3ca802afbac677fdefdcb47",
    "6c714d4176d2571c868bade7b9483f7ff9d45df347d177a12eb5de7bdf756e67",
    "7c5d8f0bd8451cc9f130db9230fc75a7d7619312e1fe95ef2937b6f0ece94a69",
    "9a08f370b5f630eef5b324eb89b080cc212a769f05e7ce84083e44fd2a3a8508",
    "9cca16065d32c08180f491a16c013dd9b0039e2d892a24e90f9f6f39ad7517e8",
    "a47ecfbb705dafef42871b162db4c4623d53589d74379176896afb0c00507896",
    "b5861e6f0d85ba96ae4c45992d2a484fdc6b286ad0e6c006dfa6ea8587a081e0",
    "b7f59e45fb2c5b7b2d69df9412183595f531006317b264df15bf23578abfd3d6",
    "bbbca2319fb929bd525aa3c1cba7b5e2122b1a46ce03acb641a92504965019a5",
    "c43b9bfa3cd3485126c18ad91e69c210dabbcd716e3a76405d0f91f5aa7a0309",
    "ccc6d8d71dbde965ca0fd0934772d95e0e62b91362353286f0e3f88a55ead1a4",
    "d481a4ef41b4b44a8c02c3988571d8c709e8bbcea4f321d452dc8661c45bf7b2",
    "db3ac06a122099e834bb2be6cdc54fe611706db83e97b683e4c6fd1e24322407",
    "e28829cca5ca685d2f9462e54c508b5a2800f26803bab460ed7eb9e7f9eb826f",
    "e4b5674d0a2d53980a9cf99e4daafd3706c127a8c0ebc1ab6b64455405f8795b",
    "f0cf4525ed375c2d9f297f36f743a728445eb8a8c2924e768ed5d60cf20164ac",
    "f439cd73ac5864486b805e52ef0db632b8e3a9d80579d499d84b5ee9eb6acd26",
    "f6dd75fe77c5ded4dfa9cebd5eea16121e17a6a6280205f0289349b25d9dc4a8",
    "4524313f9999080f9307196b160c7030d670233e8def2a48dd10828796e48ba0",
    "8f171de3008caedcff5e09ef9cf06aa64c9e0f3d6e7dd53b22a6e66c679fd94a",
    "5c687a550d88af63272428b0d09145de904e221249416da05fcbef5825b745e1",
    "e1b2e09da9916eff8f5d8acedba4cd8f859a624a0c5c7109f0f35d38b4172833",  # retângulo em branco, de 4 por 19 pontos
    "242f99ed4ce5b09856455f31b42439bfbb32a1e36ab59c4563622dcf9a8905e5",
    "4aeeaa5652d28d3981630f8116ca919d9d9758ddd6d7222a12a4984bd14ca6b9",
    "4c18a265e40655d1fbcb0b2e1a98e97623e60ef504ac14fc97873e6cb4e9a9cd",
    "f8453433edc6ac5fecbd613a7cbe05be925c7f4989b058ae34fe122e5e5812e5",
    "fb267c3517dcc887206a9837040a1b1c8fdf8304eb10684fcc702165899c470e",
    "fd6f685e0a9109c45499fa9c3056ed61051f729e9dd939af7659cb58869f5a4b",
}
FECHO = re.compile(r"(?:Pal[áa]cio|Plen[áa]rio|Sala das Sess[õo]es|Vit[óo]ria|Aracaju)\b.{0,80}?\b(\d{1,2})[º°o]? de ([a-zç]+) de (\d{4})", re.I)
NAO_REPRESENTADO = re.compile(r"<(ol|object|embed|iframe|svg|canvas|input|select|textarea|math|pre)\b", re.I)
CONTROLE = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x80-\x9f\ufffd]")
COMENTARIO = re.compile(r"<!--.*?-->", re.S)
IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
ITALICO = re.compile(r"</?(?:i|em)\b[^>]*>", re.I)
TABELA_INTERNA = re.compile(r"<table\b(?:(?!<table\b).)*?</table>", re.S | re.I)


MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


class Retida(Exception):
    """A norma não entra no acervo: o motivo vai para _falhas.jsonl."""


class ForaDoCache(Exception):
    """Com --so-cache, o que ainda não foi baixado."""


class ListagemIncompleta(RuntimeError):
    """A página da fonte veio sem o que devia trazer: pede-se de novo."""


# ------------------------------------------------------------------------------------------------------------- índice
def limpar(trecho):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", trecho)).split())


def grupo(regex, trecho):
    m = regex.search(trecho)
    return m[1] if m else ""


def cartoes(pagina, tipo):
    """As normas de uma página de listagem."""
    itens = []
    for corpo in CARTAO.findall(pagina):
        m = TITULO.search(corpo)
        if not m:
            raise ListagemIncompleta("cartão sem título")
        titulo = limpar(m[2])
        campos = {k: limpar(v) for k, v in CAMPO.findall(corpo)}
        descricao = limpar(grupo(DESCRICAO, corpo))
        falada = " ".join(htmllib.unescape(grupo(FALADA, corpo)).split())
        num = NUMERO_E_ANO.search(titulo)
        itens.append({
            "cod": m[1], "tipo": tipo, "titulo": titulo,
            "numero": num[1].replace(".", "").lstrip("0") if num else "", "ano": num[2] if num else "",
            "data": campos.get("Data", ""), "situacao": campos.get("Situação", ""),
            # a descrição do ES sai toda em maiúsculas; o texto do botão de leitura é o mesmo, com as caixas certas
            "ementa": falada if falada.casefold() == descricao.casefold() else descricao,
        })
    if {i["cod"] for i in itens} != set(re.findall(r"norma\.aspx\?id=(\d+)", pagina)):
        raise ListagemIncompleta("há norma na página fora dos cartões lidos")
    return itens


def ocultos(pagina):
    return {n: htmllib.unescape(v)
            for n, v in re.findall(r'<input type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"', pagina)}


def ler_especies(pagina):
    """{tipo: (total que a fonte informa, anos)} de consulta-tipo.aspx."""
    saida = {}
    for cabeca, anos in re.findall(r"<div class='card'>(.*?)<div class='card-body'>(.*?)</div>", pagina, re.S):
        m = re.search(r"tipo=(\d+)&(?:amp;)?ano=", anos)
        total = re.search(r"\(([\d.]+)\)\s*$", limpar(cabeca))
        if m:
            saida[m[1]] = (int(total[1].replace(".", "")) if total else None, sorted(set(re.findall(r"ano=(\d{4})", anos)), reverse=True))
    if not saida:
        raise ListagemIncompleta("consulta-tipo.aspx sem as espécies: o leiaute mudou")
    return saida


class Fonte:
    """Acesso ao site de uma UF, com as listagens, páginas, textos e imagens guardados em `_indice/`."""

    def __init__(self, uf, rps=1.0, so_cache=False):
        self.uf, self.cfg, self.so_cache = uf, CONFIG[uf], so_cache
        self.base = self.cfg["base"]
        self.pasta = os.path.join(RAIZ_ESTADUAIS, uf, "_indice")
        self.rede = Rede(rps=rps, headers={"User-Agent": AGENTE})

    # --- listagem
    def abrir(self, navegador, url, campos=None):
        self.rede.limite.esperar()
        dados = urllib.parse.urlencode(campos).encode() if campos is not None else None
        cab = {"User-Agent": AGENTE, **({"Content-Type": "application/x-www-form-urlencoded"} if dados else {})}
        with navegador.open(urllib.request.Request(url, data=dados, headers=cab), timeout=180) as r:
            return r.read().decode("utf-8", "replace")

    def listar_ano(self, tipo, ano):
        navegador = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        url = f"{self.base}/legislacao/consulta-legislacao.aspx?tipo={tipo}&ano={ano}"
        pagina = self.abrir(navegador, url)
        if not cartoes(pagina, tipo):  # a fonte às vezes responde a página sem a lista, quando a consulta demora
            raise ListagemIncompleta("ano sem nenhuma norma")
        pagina = self.abrir(navegador, url, {**ocultos(pagina), "__EVENTTARGET": DDL, "__EVENTARGUMENT": "", DDL: str(POR_PAGINA)})
        itens = []
        for _ in range(300):
            lote = cartoes(pagina, tipo)
            itens += lote
            if not PROXIMA.search(pagina):
                break
            if len(lote) != POR_PAGINA:
                raise ListagemIncompleta(f"página com {len(lote)} normas no meio da lista")
            pagina = self.abrir(navegador, url, {**ocultos(pagina), DDL: str(POR_PAGINA), "__EVENTARGUMENT": "",
                                                 "__EVENTTARGET": "ctl00$ContentPlaceHolder1$lbNext"})
        if not itens or len({i["cod"] for i in itens}) != len(itens):
            raise ListagemIncompleta("lista vazia ou com código repetido")
        return itens

    def listar_com_insistencia(self, tipo, ano, tentativas=5):
        erro = None
        for n in range(tentativas):
            try:
                return self.listar_ano(tipo, ano), None
            except Exception as e:  # rede, tempo esgotado, página incompleta
                erro = e
                print(f"[{self.uf}] listagem tipo {tipo} ano {ano}: {str(e)[:120]} (tentativa {n + 1})", flush=True)
                time.sleep(10 * (n + 1))
        return None, str(erro)[:200]

    def especies(self, relistar=False):
        arq = os.path.join(self.pasta, "consulta-tipo.html")
        if relistar or not os.path.exists(arq):
            st, dados, _ = self.rede.get(f"{self.base}/legislacao/consulta-tipo.aspx", timeout=180)
            if st != 200:
                raise ListagemIncompleta(f"consulta-tipo.aspx: HTTP {st}")
            ler_especies(dados.decode("utf-8", "replace"))
            os.makedirs(self.pasta, exist_ok=True)
            with open(arq, "wb") as f:
                f.write(dados)
        with open(arq, encoding="utf-8", errors="replace") as f:
            return ler_especies(f.read())

    def indice(self, tipos, anos=None, relistar=False):
        """(normas, anos que não puderam ser listados)."""
        pasta = os.path.join(self.pasta, "listagem")
        os.makedirs(pasta, exist_ok=True)
        especies, itens, faltou = self.especies(relistar), {}, []
        for tipo in tipos:
            total, todos = especies.get(tipo, (None, []))
            do_tipo = {}
            for ano in (a for a in todos if not anos or a in anos):
                cache = os.path.join(pasta, f"{tipo}-{ano}.json")
                if os.path.exists(cache) and not relistar:
                    with open(cache, encoding="utf-8") as f:
                        linhas = json.load(f)
                else:
                    linhas, erro = (None, "fora do cache") if self.so_cache else self.listar_com_insistencia(tipo, ano)
                    if linhas is None:
                        faltou.append({"status": "indice", "tipo": tipo, "ano": ano, "erro": erro})
                        continue
                    with open(cache + ".tmp", "w", encoding="utf-8") as f:
                        json.dump(linhas, f, ensure_ascii=False, indent=0)
                    os.replace(cache + ".tmp", cache)
                do_tipo.update({i["cod"]: {**i, "ano_na_lista": ano} for i in linhas})
            itens.update(do_tipo)
            difere = "" if anos or total is None or total == len(do_tipo) else f"  <<< a fonte informa {total}"
            print(f"[{self.uf}] índice tipo {tipo}: {len(do_tipo)} normas{difere}", flush=True)
        return list(itens.values()), faltou

    # --- documentos
    def baixar(self, url, arquivo):
        """(status, bytes, content-type), com cache; a ausência (404) também fica guardada."""
        if os.path.exists(arquivo):
            with gzip.open(arquivo, "rb") as f:
                cab, _, dados = f.read().partition(b"\n")
            cab = json.loads(cab)
            return cab["http"], dados, cab["content_type"]
        if self.so_cache:
            raise ForaDoCache(url)
        st, dados, ctype = self.rede.get(url, timeout=180)
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        tmp = f"{arquivo}.{threading.get_ident()}.tmp"
        with gzip.open(tmp, "wb") as f:
            f.write(json.dumps({"url": url, "http": st, "content_type": ctype, "bytes": len(dados)}).encode() + b"\n" + dados)
        os.replace(tmp, arquivo)
        return st, dados, ctype

    def texto(self, it, prefixos):
        """(url, bytes, content-type) do texto em HTML da norma."""
        st, dados, ctype = self.baixar(f"{self.base}/legislacao/norma.aspx?id={it['cod']}",
                                       os.path.join(self.pasta, "paginas", it["cod"] + ".gz"))
        if st != 200:
            raise Retida(f"página da norma: HTTP {st}")
        ligacoes = [(htmllib.unescape(c), p.lower()) for c, p in LIGACAO.findall(decodificar(dados, ctype))]
        htmls = list(dict.fromkeys(c for c, p in ligacoes if p == "html"))
        if len(htmls) > 1:
            raise Retida("a página liga mais de um texto: " + ", ".join(os.path.basename(c) for c in htmls))
        if htmls and not htmls[0].lower().endswith((".htm", ".html")):
            raise Retida("texto em formato que não é HTML: " + os.path.basename(htmls[0]))
        if htmls:
            url = self.base + urllib.parse.quote(htmls[0], safe="/%")
            st, bruto, ctype = self.baixar(url, os.path.join(self.pasta, "textos", it["cod"] + ".gz"))
            if st == 200 and bruto:
                return url, bruto, ctype
        elif ligacoes:
            raise Retida("a fonte só tem a imagem, em arquivo: " + self.base + urllib.parse.quote(ligacoes[0][0], safe="/%"))
        numero = re.sub(r"\D", "", it["numero"])
        for k, pre in enumerate(prefixos if numero else []):
            url = f"{self.base}/Arquivo/Documents/legislacao/html/{pre}{numero}{it['ano']}.html"
            st, bruto, ctype = self.baixar(url, os.path.join(self.pasta, "textos", f"{it['cod']}-{k}.gz"))
            if st == 200 and bruto:
                return url, bruto, ctype
        raise Retida("texto não encontrado")

    def sha_da_imagem(self, url):
        st, dados, _ = self.baixar(url, os.path.join(self.pasta, "imagens", hashlib.sha256(url.encode()).hexdigest() + ".gz"))
        return hashlib.sha256(dados).hexdigest() if st == 200 and dados else None


# -------------------------------------------------------------------------------------------------------------- texto
def classes_tachadas(html):
    """Classes de CSS do cabeçalho cuja regra tacha o texto."""
    classes = set()
    for seletores, regra in re.findall(r"([^{}]+)\{([^{}]*)\}", " ".join(re.findall(r"<style\b.*?</style>", html, re.S | re.I))):
        if "line-through" in regra.lower():
            classes |= set(re.findall(r"\.([\w-]+)", seletores))
    return classes


def desmontar_leiaute(html):
    """A tabela em que nenhuma linha tem mais de uma célula com texto é leiaute (timbre, recuo da ementa): vira parágrafos."""
    def trocar(m):
        partes = []
        for linha in re.findall(r"<tr\b.*?</tr>", m.group(0), re.S | re.I):
            celulas = [c for c in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", linha, re.S | re.I) if texto_visivel_html(c)]
            if len(celulas) > 1:
                return m.group(0)
            partes += celulas
        return "<div>" + "</div><div>".join(partes) + "</div>"
    return TABELA_INTERNA.sub(trocar, html)


class Marcado(HTMLParser):
    """Junta o texto que a página mostra tachado e o que ela esconde (elemento próprio ou estilo na linha)."""
    VAZIOS = {"br", "hr", "img", "meta", "link", "input", "wbr", "col"}
    OCULTO = re.compile("display:none|visibility:hidden")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.tachado, self.oculto = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VAZIOS:
            estilo = re.sub(r"\s+", "", (dict(attrs).get("style") or "").lower())
            self.pilha.append((tag, tag in ("s", "strike", "del") or "line-through" in estilo, bool(self.OCULTO.search(estilo))))

    def handle_endtag(self, tag):
        for k in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[k][0] == tag:
                del self.pilha[k:]
                break

    def handle_data(self, data):
        if any(t in ("head", "style", "script", "title", "xml") for t, _, _ in self.pilha):
            return
        if any(s for _, s, _ in self.pilha):
            self.tachado.append(data)
        if any(o for _, _, o in self.pilha):
            self.oculto.append(data)


def so_letras(texto):
    return re.sub(r"[\W_]+", "", texto)


def marcado_na_fonte(html):
    """(letras tachadas, letras ocultas)."""
    p = Marcado()
    p.feed(html)
    p.close()
    return so_letras("".join(p.tachado)), so_letras("".join(p.oculto))


def tachado_do_markdown(md):
    trechos = re.findall(r"~~(.*?)~~|<del>(.*?)</del>", md, re.S)
    return so_letras(htmllib.unescape(re.sub(r"<[^>]+>", "", "".join(a or b for a, b in trechos))))


def sha_dos_bytes(em_base64):
    try:
        return hashlib.sha256(base64.b64decode(em_base64, validate=False)).hexdigest()
    except ValueError:
        return ""


def converter(html, url, sha_da_imagem):
    """HTML da fonte -> Markdown, com as travas do cabeçalho deste módulo."""
    if CONTROLE.search(html):
        raise Retida("a decodificação não reconheceu todos os caracteres")
    html = COMENTARIO.sub("", html)
    corpo = re.sub(r"<head\b.*?</head>", "", html, flags=re.S | re.I)
    for img in IMAGEM.findall(corpo):
        src = re.search(r"""\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", img, re.I)
        endereco = urllib.parse.urljoin(url, htmllib.unescape(next((g for g in src.groups() if g), "")).strip()) if src else ""
        if embutida := re.match(r"data:image/[\w.+-]+;base64,", endereco):
            sha = sha_dos_bytes(endereco[embutida.end():])
        elif endereco.startswith("http"):
            sha = sha_da_imagem(urllib.parse.quote(endereco, safe=":/%?&=#"))
        else:
            raise Retida("imagem sem endereço público no corpo: " + endereco[:80])
        if sha is None and endereco.endswith("/brasao.png"):
            continue  # a página aponta para um brasão que o site não tem: ninguém o vê
        if sha not in BRASOES:
            raise Retida("imagem no corpo que não é o brasão: " + endereco[:200])
    if m := NAO_REPRESENTADO.search(corpo):
        raise Retida(f"marcação que o Markdown não representa: {m[1].lower()}")
    tachado, oculto = marcado_na_fonte(html)
    if oculto:
        raise Retida("trecho oculto na página: " + oculto[:60])
    usadas = {c for m in re.findall(r"""\bclass\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", corpo, re.I) for c in " ".join(m).split()}
    if usadas & classes_tachadas(html):
        raise Retida("tachado por classe de CSS")
    html = IMAGEM.sub("", html)
    for fragmento in (html, ITALICO.sub("", html)):  # o itálico aninhado no negrito nem sempre tem forma em Markdown
        try:
            md = html_para_md(desmontar_leiaute(fragmento))
        except ValueError as e:
            raise Retida(f"conversão do corpo: {e}") from e
        conta = comparar_fidelidade(html, md, md)
        if (conta["texto_visivel_md_igual_fonte_apos_formato_heading_comprovado"]
                and conta["numeros_sinais_moedas_percentuais_iguais_fonte"]):
            break
    else:
        raise Retida("conversão do corpo: o texto do Markdown difere do texto da página")
    if len(so_letras(md)) < 40:
        raise Retida("texto vazio")
    if tachado_do_markdown(md) != tachado:
        raise Retida("conversão do corpo: o alcance do tachado difere do da página")
    return md


def epigrafe_de(md, it, comeco):
    """A linha da epígrafe da norma; retém a que traz o texto de outra."""
    if not comeco:
        return ""
    numero = "[. -]?".join(re.findall(r"[^\W_]", it["numero"]))  # "8.258", "8 258" e, com letra, "8.435-A" ou "8.435A"
    regex = re.compile(rf"{comeco}[ ,]*(?:ESTADUAL )?(?:N[º°ªo.\s]*)?0*{numero}(?![\d.]*\d)(?!-?[A-Z]\b)", re.I)
    for ln in [ln for ln in md.splitlines() if ln.strip()][:16]:
        ln = " ".join(re.sub(r"[*\\#~]", "", ln).split())
        if regex.match(ln):
            return ln
    raise Retida("epígrafe da norma não encontrada no texto")


def data_iso(valor):
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", valor or "")
    try:
        return dt.date(int(m[3]), int(m[2]), int(m[1])).isoformat() if m else ""
    except ValueError:
        return ""


def perto(a, b, dias=DIAS_ATE_PUBLICAR):
    return bool(a and b) and abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days) <= dias


def por_extenso(data):
    ano, mes, dia = data.split("-")
    return re.compile(rf"\b0?{int(dia)}[º°o]? de {MESES[int(mes) - 1]} de {ano}", re.I)


def data_do_fecho(corpo, perto_de):
    """Data do fecho ("Palácio Domingos Martins, em 29 de novembro de 1971"), para a epígrafe que só traz número e ano: a
    data da listagem costuma ser a da publicação."""
    achado = ""
    for linha in corpo.splitlines():
        m = FECHO.search(re.sub(r"[*\\~]", "", linha))
        if m and m[2].lower() in MESES:
            achado = f"{m[3]}-{MESES.index(m[2].lower()) + 1:02d}-{int(m[1]):02d}"
    try:
        return achado if perto(achado, perto_de) else ""
    except ValueError:
        return ""


def processar(fonte, it):
    """Grava a norma; Retida quando ela não entra."""
    pasta, nome, prefixos, comeco = fonte.cfg["tipos"][it["tipo"]]
    if it["situacao"].lower().startswith("não emitida"):
        raise Retida("não emitida, segundo a fonte (" + it["situacao"] + ")")
    if not it["numero"]:
        raise Retida("título sem número na listagem: " + it["titulo"])
    url, bruto, ctype = fonte.texto(it, prefixos)
    corpo = converter(decodificar(bruto, ctype), url, fonte.sha_da_imagem)
    data_na_lista = data_iso(it["data"])
    data = data_do_texto(epigrafe_de(corpo, it, comeco)) or data_do_fecho(corpo, data_na_lista) or data_na_lista
    ano = it["ano"]
    if data[:4] != ano and not perto(data, data_na_lista):  # perto: assinada em dezembro, publicada em janeiro
        if not (data and por_extenso(data).search(corpo.split("\n\n", 1)[-1])):
            raise Retida(f"data da epígrafe ({data or 'ausente'}) fora do ano da norma ({ano})")
        ano = data[:4]  # o fecho do texto confirma a epígrafe: é a listagem que erra o ano
    numero = re.sub(r"\D", "", it["numero"])
    titulo = f"{nome} nº {it['numero']}/{ano}"
    meta = [
        ("titulo", titulo),
        ("uf", fonte.uf),
        ("tipo", nome),
        ("numero", it["numero"]),
        ("data", data),
        ("ementa", it["ementa"]),
        ("situacao", it["situacao"]),
        ("revogada", it["situacao"].lower().startswith("revogad")),
        ("versao_texto", "HTML do sistema de legislação da Assembleia (compilado quando disponível)"),
        ("fonte", f"{fonte.base}/legislacao/norma.aspx?id={it['cod']}"),
        ("arquivo", url),
    ]
    if data_na_lista and data != data_na_lista:
        meta.append(("data_na_fonte", data_na_lista))
    md, destino_da_fonte = caminhos(fonte.uf, pasta, ano, f"{prefixos[0].lower()}-{numero}-{ano}-id{it['cod']}")
    gravar(md, destino_da_fonte, bruto, meta, f"# {titulo}\n\n{corpo}")


# ------------------------------------------------------------------------------------------------------------- coleta
def faixa_de_anos(valor):
    anos = set()
    for parte in (valor or "").split(","):
        if m := re.fullmatch(r"(\d{4})-(\d{4})", parte):
            anos |= {str(a) for a in range(int(m[1]), int(m[2]) + 1)}
        elif parte:
            anos.add(parte)
    return anos


def codigos_no_acervo(uf):
    return {m[1] for p in glob.glob(os.path.join(RAIZ_ESTADUAIS, uf, "*", "*", "*.md")) if (m := re.search(r"-id(\d+)\.md$", p))}


def reconciliar(arquivo, vistos, registros):
    """Refaz o registro de falhas: o desta rodada e o das normas que ela não viu; a norma que entrou no acervo sai."""
    mantidos = {}
    if os.path.exists(arquivo):
        with open(arquivo, encoding="utf-8") as f:
            for linha in f:
                d = json.loads(linha)
                if re.fullmatch(r"\d+", str(d.get("cod") or "")) and d["cod"] not in vistos:
                    mantidos[d["cod"]] = d
    por_norma = {**mantidos, **{d["cod"]: d for d in registros if d.get("cod")}}
    linhas = [por_norma[c] for c in sorted(por_norma, key=int)] + [d for d in registros if not d.get("cod")]
    with open(arquivo + ".tmp", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in linhas)
    os.replace(arquivo + ".tmp", arquivo)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("uf", choices=sorted(CONFIG))
    p.add_argument("--tipos", help="códigos da fonte, separados por vírgula (padrão: todos os da configuração)")
    p.add_argument("--anos", help="2026, 2024-2026 ou 1975,1980")
    p.add_argument("--listar", action="store_true", help="só o índice")
    p.add_argument("--relistar", action="store_true", help="refaz a listagem que já está em cache")
    p.add_argument("--so-cache", action="store_true", help="não baixa nada: só o que já está em cache")
    p.add_argument("--max", type=int, help="só as N primeiras que faltam")
    p.add_argument("--rps", type=float, default=1.0, help="requisições por segundo")
    p.add_argument("--linhas", type=int, default=3, help="normas processadas ao mesmo tempo")
    a = p.parse_args()
    fonte = Fonte(a.uf, a.rps, a.so_cache)
    tipos = a.tipos.split(",") if a.tipos else list(fonte.cfg["tipos"])
    itens, registros = fonte.indice(tipos, faixa_de_anos(a.anos), a.relistar)
    if a.listar:
        return
    itens.sort(key=lambda i: (tipos.index(i["tipo"]), i["ano"], i["numero"].zfill(8), int(i["cod"])))
    no_acervo = codigos_no_acervo(a.uf)
    faltam = [i for i in itens if i["cod"] not in no_acervo][:a.max]
    print(f"[{a.uf}] {len(itens)} normas no índice, {len(faltam)} a coletar", flush=True)
    vistos, conta, inicio = {i["cod"] for i in itens if i["cod"] in no_acervo}, collections.Counter(), time.time()

    def tarefa(it):
        try:
            processar(fonte, it)
            return it, "novo", ""
        except Retida as e:
            return it, "sem_texto", str(e)
        except ForaDoCache:
            return it, "fora do cache", ""
        except Exception as e:  # rede: fica para a próxima rodada
            return it, "erro", f"erro: {str(e)[:160]}"

    with concurrent.futures.ThreadPoolExecutor(a.linhas) as ex:
        for n, (it, estado, motivo) in enumerate(ex.map(tarefa, faltam), 1):
            conta[estado] += 1
            if estado != "fora do cache":
                vistos.add(it["cod"])
            if motivo:
                registros.append({"cod": it["cod"], "norma": it["titulo"], "motivo": motivo, "status": estado})
            if n % 100 == 0:
                resta = (time.time() - inicio) / n * (len(faltam) - n) / 60
                print(f"[{a.uf}] {n}/{len(faltam)} {dict(conta)} ~{resta:.0f} min restantes", flush=True)
    reconciliar(os.path.join(RAIZ_ESTADUAIS, a.uf, "_falhas.jsonl"), vistos, registros)
    print(f"[{a.uf}] FIM {dict(conta)}", flush=True)


if __name__ == "__main__":
    main()
