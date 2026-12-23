"""Rio de Janeiro — wrapper público oficial da ALERJ, com cache e lotes por página.

Segue os links reais de paginação Lotus Notes. Cada página é coletada antes da próxima;
assim, uma interrupção não exige reconstruir o índice inteiro para salvar os textos.
"""
import base64
import datetime as dt
import fcntl
import gzip
import hashlib
import html as htmllib
import http.client
import json
import os
import re
import socket
import sys
import threading
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ_ESTADUAIS, Rede, caminhos, decodificar, executar, gravar, html_para_md
from datas import data_do_texto
from tachado import tachado_que_aparece

UF = "RJ"
BASE = "https://www3.alerj.rj.gov.br/lotus_notes/default.asp"
FORMS = {
    "LeiOrdInt": (53, "leis-ordinarias", "Lei Ordinária", "lei"),
    "LeiCompInt": (52, "leis-complementares", "Lei Complementar", "lc"),
    "EmendaInt": (51, "emendas-constitucionais", "Emenda Constitucional", "ec"),
    # Os decretos do governador, de 1975 a 2009, ficam noutra base do mesmo servidor, sem item no menu do site. O wrapper
    # só mostra o documento com o código de um item do menu; vai o das leis ordinárias, que só muda o título da página.
    "decretoestadual": (53, "decretos", "Decreto", "dec"),
}
# O índice das leis e emendas é um formulário da contlei.nsf; o dos decretos, uma visão da decest.nsf.
INDICES = {"decretoestadual": "/decest.nsf/decretoestadual?OpenView"}
CACHE = Path(RAIZ_ESTADUAIS) / UF / "_indice" / "paginas-wrapper"
# O índice vem em páginas de 200 linhas, e não nas 15 do formulário: 13 vezes menos pedidos.
POR_PAGINA = 200
# Registros de teste que a base lista entre as normas, como (número, ano, ementa), vistos em 6/12/2026: um nas leis
# ordinárias, sem número nem ano; outro nas emendas, ao lado da Emenda nº 1, que é de 1991. A coleta os pula. Outra linha
# fora do formato a interrompe.
REGISTROS_DE_TESTE = {("0", "0", "lll"), ("1", "95", "teste")}
# Linhas do índice com o ano errado, como (forma, número, ano), vistas em 6/12/2026: o Decreto nº 41.677, de 2009, aparece
# com o ano 5. A coleta as pula, para não pôr no acervo um ano que a base não dá; o decreto fica de fora.
ANO_ERRADO_NO_INDICE = {("decretoestadual", "41677", "5")}
# Colunas do índice: nas leis e emendas, número, ano, autor, situação e ementa; nos decretos, número, ano, órgão e ementa.
# A situação do decreto fica na página dele.
COLUNAS_DAS_LEIS = {"ano": 1, "situacao": 3, "ementa": 4}
COLUNAS = {"decretoestadual": {"ano": 1, "orgao": 2, "ementa": 3}}
rede = Rede(rps=3)
bloqueado = threading.Event()

# A ALERJ responde por dois endereços, e um deles pode passar dias sem aceitar conexão: em
# dezembro de 2026, cada pedido esperava de 60 a 75 s por ele antes de tentar o outro. A conexão
# tenta cada endereço com espera curta e começa pelo último que respondeu.
ESPERA_CONEXAO = 10
_endereco_bom = {}


def conectar(endereco, timeout=None, source_address=None, *_, **__):
    host, porta = endereco[:2]
    if not isinstance(timeout, (int, float)):
        timeout = socket.getdefaulttimeout()
    opcoes = socket.getaddrinfo(host, porta, 0, socket.SOCK_STREAM)
    bom = _endereco_bom.get((host, porta))
    opcoes.sort(key=lambda opcao: opcao[4] != bom)
    erro = None
    for familia, tipo, proto, _, alvo in opcoes:
        sock = socket.socket(familia, tipo, proto)
        try:
            sock.settimeout(ESPERA_CONEXAO)
            if source_address:
                sock.bind(source_address)
            sock.connect(alvo)
            sock.settimeout(timeout)
            _endereco_bom[(host, porta)] = alvo
            return sock
        except OSError as e:
            erro = e
            sock.close()
    raise erro or OSError(f"nenhum endereço para {host}")


class _ConexaoHTTP(http.client.HTTPConnection):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._create_connection = conectar


class _ConexaoHTTPS(http.client.HTTPSConnection):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._create_connection = conectar


class _HTTP(urllib.request.HTTPHandler):
    def http_open(self, req):
        return self.do_open(_ConexaoHTTP, req)


class _HTTPS(urllib.request.HTTPSHandler):
    def https_open(self, req):
        return self.do_open(_ConexaoHTTPS, req, context=self._context)


def usar_conexao_com_espera_curta():
    """Só a coleta troca o abridor do urllib; importar o módulo não muda nada."""
    urllib.request.install_opener(urllib.request.build_opener(_HTTP, _HTTPS))


def limpar(s):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def url_publica(form, route):
    codigo = FORMS[form][0]
    return f"{BASE}?id={codigo}&url=" + urllib.parse.quote(base64.b64encode(route.encode()).decode(), safe="")


def rota_indice(form):
    return f"{INDICES.get(form, f'/contlei.nsf/{form}?OpenForm')}&Start=1&Count={POR_PAGINA}"


def obter(form, route):
    cache = CACHE / form / (hashlib.sha256(route.encode()).hexdigest() + ".html.gz")
    if cache.exists():
        return gzip.decompress(cache.read_bytes())
    if bloqueado.is_set():
        raise RuntimeError("ALERJ bloqueou o acesso; retomar somente após verificar disponibilidade")
    st, raw, ct = rede.get(url_publica(form, route), tentativas=2, timeout=180)
    if st in (401, 403, 429):
        bloqueado.set()
    if st != 200 or not raw:
        raise RuntimeError(f"ALERJ HTTP {st}: {route}")
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_bytes(gzip.compress(raw))
    return raw


ICONES_NOTES = "http://alerjln1.alerj.rj.gov.br/icons/"
# Larguras do espaçador transparente (ecblank.gif, 1 px de altura) nas tabelas de leiaute das páginas, vistas nas leis
# ordinárias e complementares e nas emendas em 6/12/2026.
LARGURAS_DO_ESPACADOR = {"1", "76", "113", "150", "151", "170", "178"}
# O alt da seta que abre a seção do texto repete o título da seção, com a situação da norma. Fica de fora a situação
# "Trabalhando o texto", de texto ainda em edição na base.
SECAO_DO_TEXTO = re.compile(r"Hide details for Texto (?:da (?:Lei|Lei Complementar|Emenda Constitucional)|do Decreto Estadual)   \[ "
                            r"(?:Em Vigor|Em Vigor com alterações|Revogado|Declarado Inconstitucional"
                            r"|Declarado Parcialmente Inconstitucional|Suspenso|) \]")


def imagem_de_interface(attrs):
    """Os ícones do Lotus Notes comprovados no fragmento oficial, que não são texto: o espaçador das tabelas de leiaute,
    a seta da seção do texto e o ícone de link para outro documento da base. Este fica sempre sozinho dentro do seu
    <a>, e o texto da remissão vem depois dele (1.101 dos 1.102 vistos em 6/12/2026). Outras imagens são do texto."""
    src = attrs.get("src")
    if src == ICONES_NOTES + "ecblank.gif":
        return (attrs == {"width": attrs.get("width"), "height": "1", "src": src, "border": "0", "alt": ""}
                and attrs["width"] in LARGURAS_DO_ESPACADOR)
    if src == ICONES_NOTES + "collapse.gif":
        return (attrs == {"width": "16", "height": "16", "border": "0", "src": src, "alt": attrs.get("alt")}
                and SECAO_DO_TEXTO.fullmatch(attrs["alt"] or "") is not None)
    if src == ICONES_NOTES + "doclink.gif":
        return attrs == {"src": src, "border": "0", "alt": attrs.get("alt")}
    return False


# Na página, o hífen ou o número que abre uma linha depois de um <br> ("CONSIDERANDO<br>- o Decreto nº 30.347") é texto; no
# Markdown, abriria uma lista, ou faria da linha anterior um título, e sumiria do texto lido. Escapado, continua visível.
# Um bloco que começa por uma tag é HTML, e lá o Markdown não é lido: fica como está.
LISTA_ACIDENTAL = re.compile(r"(?m)^( {0,3})(?:([-+])(?=[ \t]|$|-*[ \t]*$)|(\d{1,9})([.)])(?=[ \t]|$))")


def sem_lista_acidental(md):
    escapar = lambda m: m[1] + ("\\" + m[2] if m[2] else m[3] + "\\" + m[4])  # noqa: E731
    return "\n\n".join(b if b.lstrip().startswith("<") else LISTA_ACIDENTAL.sub(escapar, b) for b in md.split("\n\n"))


def corpo_normativo(pagina):
    # O HTML legado contém divs desbalanceadas; os marcadores Notes delimitam o texto.
    inicio = re.search(r'<a\s+name\s*=\s*["\']TOPO["\']', pagina, re.I)
    if not inicio:
        return ""
    trecho = pagina[inicio.start():]
    fim = re.search(r'<a\s+name=["\']_Section2["\']|<a[^>]+id="A2"', trecho, re.I)
    if fim:
        trecho = trecho[:fim.start()]
    def remover_interface(m):
        class Imagem(HTMLParser):
            def handle_starttag(self, tag, attrs):
                self.attrs = dict(attrs)
        parser = Imagem()
        parser.feed(m[0])
        if imagem_de_interface(parser.attrs):
            return ""
        lados = [int(v) for v in (parser.attrs.get("width"), parser.attrs.get("height")) if re.fullmatch(r"\d+", v or "")]
        # Colada do Word, a tabela traz imagens de 1 a 3 pontos que só guardam o lugar da célula, e o marcador de lista vira
        # um quadradinho de 9 por 9. Nenhuma das duas comporta letra ou número.
        if len(lados) == 2 and min(lados) <= 3:
            return ""
        return "• " if len(lados) == 2 and max(lados) <= 9 else m[0]
    trecho = re.sub(r"<img\b[^>]*>", remover_interface, trecho, flags=re.I)
    # O que a base mostra tachado, a redação revogada, fica tachado (~~). O par de ~~ que o leitor de Markdown não
    # reconheceria ("d~~) Auditoria~~") vira <del>.
    return sem_lista_acidental(tachado_que_aparece(html_para_md(trecho)))


def pagina_indice(form, route):
    raw = obter(form, route)
    pagina = decodificar(raw, "text/html; charset=utf-8")
    itens, ignorados = {}, 0
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", pagina, re.S | re.I):
        m = re.search(r'data-role="(/(?:contlei|decest)\.nsf/[0-9a-f]+/[0-9a-f]+\?OpenDocument)"[^>]*>(.*?)</a>', tr, re.S | re.I)
        if not m:
            continue
        cols = [limpar(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S | re.I)]
        colunas = COLUNAS.get(form, COLUNAS_DAS_LEIS)
        if len(cols) >= 5 and (cols[0], cols[1], cols[4]) in REGISTROS_DE_TESTE:
            print(f"[RJ] {form}: registro de teste da base ignorado: {cols[0]}/{cols[1]} \"{cols[4]}\"", flush=True)
            ignorados += 1
            continue
        if len(cols) >= 2 and (form, cols[0], cols[1]) in ANO_ERRADO_NO_INDICE:
            print(f"[RJ] {form}: linha com o ano errado no índice ignorada: {cols[0]}/{cols[1]}", flush=True)
            ignorados += 1
            continue
        if len(cols) <= max(colunas.values()) or not re.fullmatch(r"\d{4}", cols[1]):
            raise RuntimeError(f"linha de índice desconhecida: {form} {route}")
        href = htmllib.unescape(m[1])
        itens[href] = {"form": form, "href": href, "numero": limpar(m[2]), **{k: cols[i] for k, i in colunas.items()}}
    links = [htmllib.unescape(x) for x in re.findall(r'data-role="([^"]+)"[^>]*shape=', pagina)]
    atuais = re.search(r"[?&]Start=(\d+)", route)
    inicio = int(atuais[1]) if atuais else 1
    proximos = [(int(m[1]), x) for x in links
                if (m := re.search(r"[?&]Start=(\d+)", x)) and int(m[1]) > inicio]
    proximo = min(proximos)[1] if proximos else None
    registro = {"rota": route, "itens": list(itens.values()), "ignorados": ignorados, "proximo": proximo}
    destino = CACHE / form / (hashlib.sha256(route.encode()).hexdigest() + ".json")
    destino.write_text(json.dumps(registro, ensure_ascii=False))
    return registro


def processar(it):
    _, pasta, nome, prefixo = FORMS[it["form"]]
    # O número do arquivo e da conferência é o do começo, sem o sufixo: o Decreto nº 23996-X1 é o 23996, e não o 239961.
    base = re.match(r"[\d.]+", it["numero"])
    numero = base[0].replace(".", "") if base else re.sub(r"\D", "", it["numero"])
    uid = it["href"].split("/")[-1].split("?")[0]
    md, fonte = caminhos(UF, pasta, it["ano"], f"{prefixo}-{numero}-{it['ano']}-{uid[:10]}")
    if os.path.exists(md):
        return "pulado", None
    if bloqueado.is_set():
        return "fonte_bloqueada", None
    raw = obter(it["form"], it["href"])
    pagina = decodificar(raw, "text/html; charset=utf-8")
    corpo = corpo_normativo(pagina)
    plano = re.sub(r"[*\\#]", "", limpar(corpo))
    # Os decretos mais novos da base, quase todos desde 2005, só têm a ficha: entre o título da seção do texto e a tabela
    # do fim do campo, nada.
    if it["form"] == "decretoestadual" and re.search(r"Texto do Decreto Estadual \[[^\]]*\] Área:", plano):
        return "sem_texto", {"url": url_publica(it["form"], it["href"]), "motivo": "a base traz só a ficha do decreto, sem o texto"}
    num_rx = r"\b" + r"\.?".join(numero) + r"\b"
    if (len(re.sub(r"\W", "", corpo)) < 80
            or not re.search(num_rx, plano[:1000])
            or not re.search(r"\bArt(?:\.|igo)\s*(?:\d|[úu]nico)", plano, re.I)):
        return "sem_texto", {"url": url_publica(it["form"], it["href"]), "motivo": "texto normativo não reconhecido"}
    m = re.search(r"Data d(?:a (?:Lei|Emenda(?: Constitucional)?)|o Decreto:)\s*(\d{2})/(\d{2})/(\d{4})", plano)
    data = ""
    raw_data = ""
    if not m:
        data = data_do_texto(corpo, numero) or ""
        # A epígrafe das emendas só traz o ano; a data fica no cabeçalho do campo, como data da promulgação.
        if not data:
            m = re.search(r"Data da promulgação\s*(\d{2})/(\d{2})/(\d{4})", plano[:600])
    if m:
        raw_data = "/".join(m.groups())
        try:
            d = dt.date(int(m[3]), int(m[2]), int(m[1]))
            data = d.isoformat() if d <= dt.date.today() else ""
        except ValueError:
            pass
    situacao, publicacao = it.get("situacao"), None
    if it["form"] == "decretoestadual":
        # O índice dos decretos não traz a situação: ela vem no título da seção do texto, como nas leis ("Texto do Decreto
        # Estadual [ Em Vigor ]"). A data de publicação vem na tabela do fim do campo.
        s = re.search(r"Texto do Decreto Estadual \[ ([^\]]*?) ?\]", plano)
        situacao = s[1] if s else ""
        p = re.search(r"Data de publicação:\s*(\d{2})/(\d{2})/(\d{4})", plano)
        try:
            publicacao = dt.date(int(p[3]), int(p[2]), int(p[1])) if p else None
        except ValueError:
            publicacao = None
    titulo = f"{nome} nº {it['numero']}/{it['ano']}"
    meta = [("titulo", titulo), ("uf", UF), ("tipo", nome), ("numero", it["numero"]), ("data", data)]
    if publicacao and publicacao <= dt.date.today():
        meta.append(("data_publicacao", publicacao.isoformat()))
    meta += [("ementa", it["ementa"]), ("situacao", situacao),
             ("revogada", {"revogada": True, "revogado": True, "vigente": False, "em vigor": False}.get(situacao.strip().lower())),
             ("versao_texto", "texto da base de legislação da ALERJ"),
             ("fonte", url_publica(it["form"], it["href"])),
             ("fonte_original", "http://alerjln1.alerj.rj.gov.br" + it["href"])]
    if raw_data and not data:
        meta.append(("data_na_fonte", raw_data))
    gravar(md, fonte, raw, meta, f"# {titulo}\n\n{corpo}")
    return "ok", None


def main():
    # Uso: rj.py [limite] [forma ...]. Sem forma, coleta todas, na ordem de FORMS.
    args = sys.argv[1:]
    desconhecidos = [a for a in args if not a.isdigit() and a not in FORMS]
    if desconhecidos:
        raise SystemExit(f"argumento desconhecido: {' '.join(desconhecidos)}; uso: rj.py [limite] [{'|'.join(FORMS)} ...]")
    limite = next((int(a) for a in args if a.isdigit()), None)
    for form in [a for a in args if a in FORMS] or list(FORMS):
        route = rota_indice(form)
        vistos, documentos = set(), set()
        while route and route not in vistos:
            vistos.add(route)
            pagina = pagina_indice(form, route)
            itens = [it for it in pagina["itens"] if it["href"] not in documentos]
            documentos.update(it["href"] for it in itens)
            # A última página das leis ordinárias só traz o registro de teste.
            if not pagina["itens"] and not pagina["ignorados"]:
                raise RuntimeError(f"índice sem normas: {form} {route}")
            if limite is not None:
                itens = itens[:limite]
                limite -= len(itens)
            print(f"[RJ] {form}: página {len(vistos)}, {len(documentos)} atos indexados", flush=True)
            executar(UF, itens, processar, workers=3)
            if bloqueado.is_set() or limite == 0:
                return
            route = pagina["proximo"]


if __name__ == "__main__":
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    trava = (CACHE.parent / "rj-coleta.lock").open("w")
    fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    usar_conexao_com_espera_curta()
    main()
