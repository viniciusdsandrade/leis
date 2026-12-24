#!/usr/bin/env python3
"""Abre o site num navegador de verdade e confere se ele funciona: antes de publicar, na pasta gerada, e depois, no endereço público.

    python3 -I scripts/abrir_no_navegador.py PASTA
    python3 -I scripts/abrir_no_navegador.py --no-ar https://.../ [--versao COMMIT] [--espaco]

Em cada tela, num celular de 390 px: o título aparece, o estilo entrou, nada estoura a largura, nenhum erro no console e nenhum pedido
que falhou. E um script plantado na página não roda: é a prova de que a CSP vale. Com --no-ar, abre também uma norma no leitor, cujo
texto vem do GitHub, e espera a versão pedida entrar no ar. Com --espaco, reprova se o espaço das páginas estiver no fim.

Sai com 0 se está tudo certo, com 1 se o site tem defeito e com 2 se não deu para conferir (o navegador não abriu, o site não respondeu ou a
versão não entrou): só o 1 justifica voltar à versão anterior.

Só a biblioteca padrão: fala com o Chrome pelo protocolo dele (CDP), por dois canos. Nas máquinas do GitHub o Chrome já vem instalado.
"""
import argparse
import fcntl
import functools
import http.server
import json
import os
import re
import select
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from urllib.parse import unquote, urlsplit

sys.path.append(os.path.dirname(os.path.abspath(__file__)))  # python3 -I não procura módulos na pasta do script
from catalogo_site import endereco_do_site  # noqa: E402
from conferir_site import aviso_de_espaco  # noqa: E402

NAVEGADORES = ("google-chrome", "chromium", "chromium-browser", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
ESPERA = 20                  # segundos até uma tela ficar pronta
VISIVEL = "[...document.querySelectorAll('h1')].find(e => e.getClientRects().length)"
LEITOR = "constituicao.md"
NAO_EXISTE = "document.getElementById('erro-404')"
TELAS = (                    # (endereço, o que precisa ser verdade na tela)
    ("", "document.querySelector('input[type=search]')"),
    ("direitos", "document.querySelectorAll('main a[href*=\"#art-\"]').length"),
    ("curiosidades", "document.querySelectorAll('a[href]').length > 10"),
    ("nasci", "document.getElementById('nasci-dia')"),
    ("constituicao", "document.getElementById('art-5') && document.querySelector('.acoes button')"),   # os botões vêm de pagina.js
    ("#/p/federal", "document.querySelectorAll('main a[href*=\"federal/\"]').length"),
    ("#/busca?q=microempresa", "document.querySelectorAll('.norma').length"),
    ("nao-existe-" + "x" * 8, NAO_EXISTE),
)
PLANTAR = """(() => { window.__plantado = 0; const s = document.createElement('script'); s.textContent = 'window.__plantado = 1'; document.body.append(s);
const d = document.createElement('div'); d.innerHTML = '<p onclick="window.__plantado = 2">x</p>'; document.body.append(d); d.firstChild.click(); const r = window.__plantado; d.remove(); s.remove(); return r; })()"""


class SemConferencia(Exception):
    """Não deu para conferir: não quer dizer que o site tenha defeito."""


class ComoNoPages(http.server.SimpleHTTPRequestHandler):
    """Serve a pasta como o GitHub Pages: dentro de /<repositório>/, "lei" é lei.html, e o que não existe devolve o 404.html."""
    protocol_version = "HTTP/1.1"

    def __init__(self, *args, raiz="/", **kwargs):
        self.raiz = raiz
        super().__init__(*args, **kwargs)

    def translate_path(self, path):
        caminho = unquote(urlsplit(path).path)
        if not caminho.startswith(self.raiz) or ".." in caminho.split("/"):
            return os.path.join(self.directory, "nao-existe")
        alvo = os.path.join(self.directory, *caminho[len(self.raiz):].split("/"))
        return alvo + ".html" if not os.path.exists(alvo) and os.path.exists(alvo + ".html") else alvo

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        with open(os.path.join(self.directory, "404.html"), "rb") as f:
            corpo = f.read()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *args):
        pass


class Navegador:
    """O Chrome sem janela, com uma aba por tela."""

    def __init__(self, programa):
        self.perfil = tempfile.mkdtemp(prefix="abrir-no-navegador-")
        ler_ele, escrevo = (fcntl.fcntl(fd, fcntl.F_DUPFD_CLOEXEC, 10) for fd in os.pipe())
        leio, escreve_ele = (fcntl.fcntl(fd, fcntl.F_DUPFD_CLOEXEC, 10) for fd in os.pipe())

        def ligar_canos():       # o Chrome lê os pedidos no descritor 3 e responde no 4
            os.dup2(ler_ele, 3)
            os.dup2(escreve_ele, 4)
        self.processo = subprocess.Popen(
            [programa, "--headless=new", "--remote-debugging-pipe", "--no-first-run", "--no-default-browser-check", "--disable-gpu", "--disable-extensions",
             "--disable-background-networking", "--user-data-dir=" + self.perfil, "about:blank"],
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=False, preexec_fn=ligar_canos)
        os.close(ler_ele)
        os.close(escreve_ele)
        self.leio, self.escrevo, self.resto, self.ultimo, self.eventos = leio, escrevo, b"", 0, []

    def fechar(self):
        self.processo.kill()
        self.processo.wait()
        os.close(self.leio)
        os.close(self.escrevo)
        shutil.rmtree(self.perfil, ignore_errors=True)

    def _mensagem(self, ate):
        while b"\0" not in self.resto:
            if not select.select([self.leio], [], [], max(0, ate - time.monotonic()))[0]:
                return None
            pedaco = os.read(self.leio, 1 << 20)
            if not pedaco:
                raise SemConferencia("o navegador fechou")
            self.resto += pedaco
        bruta, _, self.resto = self.resto.partition(b"\0")
        return json.loads(bruta)

    def pedir(self, metodo, sessao=None, **parametros):
        self.ultimo += 1
        pedido = {"id": self.ultimo, "method": metodo, "params": parametros, **({"sessionId": sessao} if sessao else {})}
        try:
            os.write(self.escrevo, json.dumps(pedido).encode() + b"\0")
        except BrokenPipeError:
            raise SemConferencia("o navegador não abriu") from None
        ate = time.monotonic() + 30
        while True:
            m = self._mensagem(ate)
            if m is None:
                raise SemConferencia(f"o navegador não respondeu a {metodo}")
            if m.get("id") == self.ultimo:
                if "error" in m:
                    raise SemConferencia(f"{metodo}: {m['error'].get('message')}")
                return m["result"]
            self.eventos.append(m)

    def aba(self):
        alvo = self.pedir("Target.createTarget", url="about:blank")["targetId"]
        sessao = self.pedir("Target.attachToTarget", targetId=alvo, flatten=True)["sessionId"]
        for dominio in ("Page", "Runtime", "Log", "Network"):
            self.pedir(dominio + ".enable", sessao)
        self.pedir("Emulation.setDeviceMetricsOverride", sessao, width=390, height=844, deviceScaleFactor=1, mobile=True)
        return alvo, sessao

    def valor(self, sessao, expressao):
        r = self.pedir("Runtime.evaluate", sessao, expression=expressao, returnByValue=True, awaitPromise=True)
        return None if "exceptionDetails" in r else r["result"].get("value")

    def esperar(self, sessao, condicao):
        ate = time.monotonic() + ESPERA
        while time.monotonic() < ate:
            if self.valor(sessao, f"!!({condicao})"):
                return True
            time.sleep(0.1)
        return False


def erros_da_aba(eventos, sessao, endereco):
    """O que o navegador reclamou enquanto a tela abria. O 404 da própria página que não existe é o esperado. O servidor de fora que não
    responde (o texto do leitor vem do GitHub) não é defeito do site: levanta SemConferencia."""
    saida, pedidos, casa = [], {}, "{0.scheme}://{0.netloc}/".format(urlsplit(endereco))
    for e in eventos:
        if e.get("sessionId") != sessao:
            continue
        p = e["params"]
        if e["method"] == "Runtime.exceptionThrown":
            d = p["exceptionDetails"]
            saida.append("erro no script: " + ((d.get("exception") or {}).get("description") or d.get("text") or "").split("\n")[0])
        elif e["method"] == "Log.entryAdded" and p["entry"]["level"] == "error" and not (p["entry"].get("source") == "network"):
            saida.append("console: " + p["entry"]["text"][:200])
        elif e["method"] == "Network.requestWillBeSent":
            pedidos[p["requestId"]] = p["request"]["url"]
        elif e["method"] == "Network.responseReceived" and p["response"]["status"] >= 400 and p["response"]["url"].split("#")[0] != endereco.split("#")[0]:
            if not p["response"]["url"].startswith(casa):
                raise SemConferencia(f"{p['response']['status']} em {p['response']['url'][:160]}")
            saida.append(f"{p['response']['status']} em {p['response']['url'][:160]}")
        elif e["method"] == "Network.loadingFailed" and not p.get("canceled"):
            falha = f"{p.get('blockedReason') or p.get('errorText', '')} em {pedidos.get(p['requestId'], '?')[:160]}"
            if not p.get("blockedReason") and not pedidos.get(p["requestId"], casa).startswith(casa):
                raise SemConferencia(falha)
            saida.append("pedido que falhou: " + falha)
    return list(dict.fromkeys(saida))


def abrir_tela(nav, base, tela, condicao):
    """[defeito] de uma tela."""
    alvo, sessao = nav.aba()
    endereco, defeitos = base + tela, []
    try:
        nav.eventos.clear()
        r = nav.pedir("Page.navigate", sessao, url=endereco)
        if r.get("errorText"):
            raise SemConferencia(f"{endereco}: {r['errorText']}")
        if not nav.esperar(sessao, f"document.readyState === 'complete' && {VISIVEL} && ({condicao})"):
            defeitos.append(f"não ficou pronta em {ESPERA} s; título: {nav.valor(sessao, f'({VISIVEL} || {{}}).textContent')!r}")
        time.sleep(0.3)
        nav.pedir("Runtime.evaluate", sessao, expression="1")   # recolhe os eventos que faltam
        defeitos += erros_da_aba(nav.eventos, sessao, endereco)
        if nav.valor(sessao, "getComputedStyle(document.querySelector('header')).backgroundColor") in (None, "rgba(0, 0, 0, 0)"):
            defeitos.append("o estilo não entrou")
        if nav.valor(sessao, "document.documentElement.scrollWidth > innerWidth"):
            defeitos.append("o conteúdo estoura a largura do celular")
        if nav.valor(sessao, PLANTAR) != 0:
            defeitos.append("um script plantado na página rodou: a CSP não está valendo")
    finally:
        nav.pedir("Target.closeTarget", targetId=alvo)
    return defeitos


def telas_do_pedaco(pasta):
    """As telas que existem num site gerado só com parte do acervo: a dos direitos, por exemplo, depende das leis que cita."""
    ha = [t for t in TELAS if t[0][:1] in ("", "#") or t[1] == NAO_EXISTE or os.path.exists(os.path.join(pasta, t[0] + ".html"))]
    for tela, _condicao in TELAS:
        if tela not in dict(ha):
            print(f"-     {tela}: não existe neste pedaço", flush=True)
    return tuple(ha)


def conferir(nav, base, no_ar=False, telas=None):
    """{tela: [defeito]} das telas com defeito."""
    telas = (telas or TELAS) + ((("#/d/" + LEITOR, "document.querySelectorAll('.texto p').length > 100"),) if no_ar else ())
    achados, sem = {}, None
    for tela, condicao in telas:
        try:
            defeitos = abrir_tela(nav, base, tela, condicao)
        except SemConferencia as e:
            sem = e
            print(f"?     {tela or '(capa)'}: {e}", flush=True)
            continue
        print(("FALHA " if defeitos else "ok    ") + (tela or "(capa)") + "".join("\n      " + d for d in defeitos), flush=True)
        if defeitos:
            achados[tela] = defeitos
    if sem and not achados:
        raise sem
    return achados


def esperar_versao(nav, base, versao, espera):
    """Espera a versão entrar no ar e devolve o estado.json dela; sem versão pedida, o da que está lá."""
    alvo, sessao = nav.aba()
    try:
        r = nav.pedir("Page.navigate", sessao, url=base)
        if r.get("errorText"):
            raise SemConferencia(f"{base}: {r['errorText']}")
        nav.esperar(sessao, "document.readyState === 'complete'")
        ate = time.monotonic() + espera
        while True:
            la = nav.valor(sessao, "fetch('dados/atual.json?' + Date.now()).then(r => r.json()).then(d => d.versao, () => '')")
            if la and (not versao or versao.startswith(la) or la.startswith(versao)):
                print("versão no ar:", la, flush=True)
                return nav.valor(sessao, f"fetch('dados/{la}/estado.json').then(r => r.json(), () => null)") or {}
            if time.monotonic() > ate:
                raise SemConferencia(f"no ar está a versão {la or '?'}, e não a {versao}" if versao else "o site não diz que versão está no ar")
            time.sleep(5)
    finally:
        nav.pedir("Target.closeTarget", targetId=alvo)


def achar_navegador(pedido=None):
    for nome in ((pedido,) if pedido else NAVEGADORES):
        achado = shutil.which(nome)
        if achado:
            return achado
    raise SemConferencia("não achei o Chrome")


def uma_vez(args, base):
    nav = Navegador(achar_navegador(args.navegador))
    try:
        estado = esperar_versao(nav, base, args.versao, args.espera) if args.no_ar else {}
        achados = conferir(nav, base, bool(args.no_ar), telas_do_pedaco(args.pasta) if args.pedaco else None)
    finally:
        nav.fechar()
    if args.espaco and aviso_de_espaco(estado):
        achados["espaço"] = [aviso_de_espaco(estado)]
    return achados


def rodar(args):
    if args.no_ar:
        base, servidor = args.no_ar.rstrip("/") + "/", None
        if not re.match(r"https?://", base):
            raise SemConferencia("--no-ar pede o endereço do site")
    else:
        caminho = urlsplit(endereco_do_site(os.path.join(args.pasta, "index.html"))).path
        servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(ComoNoPages, directory=os.path.abspath(args.pasta), raiz=caminho))
        servidor.daemon_threads = True
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{servidor.server_address[1]}{caminho}"
    try:
        for falta in range(args.tentativas - 1, -1, -1):   # no ar, uma falha de rede não é defeito: só vale o que se repete
            try:
                achados = uma_vez(args, base)
                if not achados:
                    break
            except SemConferencia as e:
                if not falta:
                    raise
                print(f"não deu para conferir: {e}")
            if falta:
                print(f"de novo em {args.pausa} s", flush=True)
                time.sleep(args.pausa)
    finally:
        if servidor:
            servidor.shutdown()
            servidor.server_close()
    for tela, defeitos in achados.items():
        print(f"::error::{tela or '(capa)'}: " + " | ".join(defeitos))
    print("com defeito" if achados else "o site abre e funciona")
    return 1 if achados else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    onde = ap.add_mutually_exclusive_group(required=True)
    onde.add_argument("pasta", nargs="?", help="a pasta que catalogo_site.py gerou")
    onde.add_argument("--no-ar", metavar="ENDEREÇO", help="conferir o site publicado")
    ap.add_argument("--pedaco", action="store_true", help="a pasta tem só parte do acervo: pular as telas que ela não tem")
    ap.add_argument("--versao", help="o commit que tem de estar no ar")
    ap.add_argument("--espera", type=int, default=300, help="segundos até a versão entrar no ar")
    ap.add_argument("--tentativas", type=int, default=1, help="quantas vezes conferir antes de dizer que há defeito")
    ap.add_argument("--pausa", type=int, default=30, help="segundos entre as tentativas")
    ap.add_argument("--espaco", action="store_true", help="reprovar também se o espaço das páginas estiver no fim")
    ap.add_argument("--navegador", help="o programa do Chrome")
    args = ap.parse_args(argv)
    if args.pedaco and args.no_ar:
        ap.error("--pedaco é para a pasta gerada")
    try:
        return rodar(args)
    except SemConferencia as e:
        print(f"::error::não deu para conferir: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
