"""Testes da conferência do site num navegador (abrir_no_navegador.py). Os que abrem o Chrome são pulados onde ele não existe."""
import contextlib
import functools
import http.client
import http.server
import io
import os
import shutil
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import abrir_no_navegador as abrir  # noqa: E402
from test_catalogo_site import com_o_site  # noqa: E402
from test_paginas_site import gerar_site  # noqa: E402

try:
    CHROME = abrir.achar_navegador(os.environ.get("CHROME"))
except abrir.SemConferencia:
    CHROME = None
CONDICOES = dict(abrir.TELAS)


class ErrosDaAba(unittest.TestCase):
    def test_so_conta_o_que_e_defeito_desta_aba(self):
        def evento(metodo, sessao="a", **p):
            return {"method": metodo, "sessionId": sessao, "params": p}
        pagina = "https://exemplo.invalid/leis/nao-existe"
        eventos = [evento("Network.responseReceived", response={"status": 404, "url": pagina}), evento("Network.responseReceived", response={"status": 200, "url": pagina}),
                   evento("Network.responseReceived", response={"status": 404, "url": "https://exemplo.invalid/leis/app.js"}),
                   evento("Runtime.exceptionThrown", exceptionDetails={"text": "Uncaught", "exception": {"description": "TypeError: x\n  em y"}}),
                   evento("Runtime.exceptionThrown", sessao="b", exceptionDetails={"text": "de outra aba"}),
                   evento("Log.entryAdded", entry={"level": "error", "source": "security", "text": "Refused to load"}), evento("Log.entryAdded", entry={"level": "warning", "text": "nada"}),
                   evento("Network.loadingFailed", requestId="1", errorText="net::ERR_ABORTED", canceled=True)]
        self.assertEqual(abrir.erros_da_aba(eventos, "a", pagina), ["404 em https://exemplo.invalid/leis/app.js", "erro no script: TypeError: x", "console: Refused to load"])

    def test_o_servidor_de_fora_que_nao_responde_nao_e_defeito(self):
        def evento(metodo, **p):
            return {"method": metodo, "sessionId": "a", "params": p}
        pagina = "https://exemplo.invalid/leis/#/d/constituicao.md"
        de_fora, da_casa = ({"requestId": r, "request": {"url": u}} for r, u in (("1", "https://outro.invalid/x.md"), ("2", "https://exemplo.invalid/leis/app.js")))
        pedidos = [evento("Network.requestWillBeSent", **de_fora), evento("Network.requestWillBeSent", **da_casa)]
        for caiu in (evento("Network.responseReceived", response={"status": 503, "url": "https://outro.invalid/x.md"}), evento("Network.loadingFailed", requestId="1", errorText="net::ERR_TIMED_OUT")):
            with self.subTest(caiu), self.assertRaises(abrir.SemConferencia):
                abrir.erros_da_aba(pedidos + [caiu], "a", pagina)
        self.assertEqual(abrir.erros_da_aba(pedidos + [evento("Network.loadingFailed", requestId="1", errorText="", blockedReason="csp")], "a", pagina), ["pedido que falhou: csp em https://outro.invalid/x.md"])
        self.assertEqual(abrir.erros_da_aba(pedidos + [evento("Network.loadingFailed", requestId="2", errorText="net::ERR_FAILED")], "a", pagina), ["pedido que falhou: net::ERR_FAILED em https://exemplo.invalid/leis/app.js"])
        with patch.object(abrir, "abrir_tela", side_effect=[["x"]] + [abrir.SemConferencia("rede")] * 20), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(abrir.conferir(None, "https://exemplo.invalid/leis/"), {"": ["x"]})   # o defeito visto não some


class SemNavegador(unittest.TestCase):
    def test_nao_conferir_nao_e_defeito(self):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(abrir.main(["--no-ar", "https://exemplo.invalid/", "--navegador", "/nao/existe"]), 2)
            self.assertEqual(abrir.main(["--no-ar", "file:///etc/passwd"]), 2)
        self.assertIn("não achei o Chrome", saida.getvalue())

    def test_so_vale_o_que_se_repete(self):
        """A falha que passa na tentativa seguinte não é defeito; a que fica, é; e quem termina sem conferir sai com 2."""
        fora = abrir.SemConferencia("rede")
        for vezes, codigo in (([{}], 0), ([{"": ["x"]}, {}], 0), ([fora, {}], 0), ([{"": ["x"]}] * 3, 1), ([fora] * 3, 2), ([{"": ["x"]}, {"": ["x"]}, fora], 2), ([fora, fora, {"": ["x"]}], 1)):
            with self.subTest(vezes), patch.object(abrir, "uma_vez", side_effect=vezes) as vez, contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(abrir.main(["--no-ar", "https://exemplo.invalid", "--tentativas", "3", "--pausa", "0"]), codigo)
                self.assertEqual(vez.call_count, len(vezes))


@com_o_site
class NoNavegador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.addClassCleanup(shutil.rmtree, cls.tmp)
        cls.bom = gerar_site(cls.tmp)[1]

    def test_serve_como_o_github_pages(self):
        servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(abrir.ComoNoPages, directory=self.bom, raiz="/leis/"))
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
        self.addCleanup(servidor.server_close)
        self.addCleanup(servidor.shutdown)
        for caminho, codigo in (("/leis/", 200), ("/leis/constituicao", 200), ("/leis/federal/", 200), ("/leis/app.js?v=1", 200), ("/leis/nada", 404), ("/", 404), ("/leis/../leis/app.js", 404)):
            with self.subTest(caminho):
                conexao = http.client.HTTPConnection("127.0.0.1", servidor.server_address[1], timeout=10)
                conexao.request("GET", caminho)
                resposta = conexao.getresponse()
                self.assertEqual(resposta.status, codigo)
                self.assertEqual(b'id="erro-404"' in resposta.read(), codigo == 404)
                conexao.close()

    def resultado(self, telas, mexer=None):
        """(código de saída, o que foi impresso) de conferir as telas do site bom depois de `mexer(pasta)`."""
        pasta = tempfile.mkdtemp(dir=self.tmp)
        shutil.copytree(self.bom, pasta, dirs_exist_ok=True)
        if mexer:
            mexer(pasta)
        with patch.object(abrir, "TELAS", tuple((t, CONDICOES[t]) for t in telas)), patch.object(abrir, "ESPERA", 3), contextlib.redirect_stdout(io.StringIO()) as saida:
            return abrir.main([pasta, "--navegador", CHROME]), saida.getvalue()

    @staticmethod
    def trocar(caminho, antes, depois):
        def mexer(pasta):
            with open(os.path.join(pasta, caminho), encoding="utf-8") as f:
                texto = f.read()
            assert antes in texto
            with open(os.path.join(pasta, caminho), "w", encoding="utf-8") as f:
                f.write(texto.replace(antes, depois, 1))
        return mexer

    def test_o_pedaco_so_perdoa_a_pagina_que_nao_foi_gerada(self):
        with tempfile.TemporaryDirectory() as pasta, contextlib.redirect_stdout(io.StringIO()) as saida:
            open(os.path.join(pasta, "nasci.html"), "w").close()
            self.assertEqual([t for t, _c in abrir.telas_do_pedaco(pasta)], [t for t in CONDICOES if t[:1] in ("", "#") or t == "nasci" or t.startswith("nao-existe")])
        self.assertIn("direitos: não existe neste pedaço", saida.getvalue())

    @unittest.skipUnless(CHROME, "sem o Chrome")
    def test_o_site_gerado_abre(self):
        codigo, saida = self.resultado(["", "direitos", "curiosidades", "nasci", "constituicao", "#/p/federal", "nao-existe-xxxxxxxx"])
        self.assertEqual(codigo, 0, saida)

    @unittest.skipUnless(CHROME, "sem o Chrome")
    def test_cada_defeito_reprova(self):
        def vazio(caminho):
            return lambda pasta: open(os.path.join(pasta, caminho), "w").close()

        def quebrar_script(pasta):
            with open(os.path.join(pasta, "pagina.js"), "a", encoding="utf-8") as f:
                f.write("\nnaoExiste();")
        for tela, mexer, defeito in (("#/p/federal", vazio("app.js"), "não ficou pronta"),
                                     ("constituicao", vazio("estilo.css"), "o estilo não entrou"),
                                     ("constituicao", self.trocar("constituicao.html", 'http-equiv="Content-Security-Policy"', 'name="x"'), "a CSP não está valendo"),
                                     ("constituicao", quebrar_script, "erro no script: ReferenceError"),
                                     ("constituicao", self.trocar("constituicao.html", "</h1>", "x" * 400 + "</h1><img src=\"nada.png\" width=\"900\" alt=\"\">"), "404 em"),
                                     ("constituicao", lambda pasta: os.remove(os.path.join(pasta, "constituicao.html")), "não ficou pronta")):
            with self.subTest(defeito):
                codigo, saida = self.resultado([tela], mexer)
                self.assertEqual(codigo, 1, saida)
                self.assertIn(defeito, saida)


if __name__ == "__main__":
    unittest.main()
