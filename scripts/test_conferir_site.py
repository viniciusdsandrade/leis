"""Testes da conferência que barra a publicação de um site com defeito (conferir_site.py)."""
import contextlib
import gzip
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conferir_site  # noqa: E402
from test_catalogo_site import com_o_site, ler_json  # noqa: E402
from test_paginas_site import CDC, gerar_site  # noqa: E402


class Queda(unittest.TestCase):
    def test_so_a_queda_grande_reprova(self):
        no_ar = {"total": 1000, "paginas": 100}
        for novo, quantas in (({"total": 1000, "paginas": 100}, 0), ({"total": 1200, "paginas": 97}, 0), ({"total": 1000, "paginas": 96}, 1), ({"total": 900}, 2)):
            with self.subTest(novo):
                self.assertEqual(len(conferir_site.queda(novo, no_ar)), quantas)


class Espaco(unittest.TestCase):
    def test_avisa_antes_de_faltar(self):
        for espaco, aviso in ((None, None), ({"usado": 90, "limite": 100, "sem_pagina": 0}, None), ({"usado": 98e6, "limite": 100e6, "sem_pagina": 0}, "no fim: 98 de 100 MB"),
                              ({"usado": 100, "limite": 100, "sem_pagina": 7}, "7 normas ficaram sem página")):
            with self.subTest(espaco):
                dito = conferir_site.aviso_de_espaco({"espaco": espaco})
                self.assertIn(aviso, dito) if aviso else self.assertIsNone(dito)


@com_o_site
class SiteInteiro(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.addClassCleanup(shutil.rmtree, cls.tmp)
        cls.bom = gerar_site(cls.tmp)[1]

    def problemas(self, mexer=None, **opcoes):
        """Os problemas do site bom depois de `mexer(pasta)`."""
        pasta = tempfile.mkdtemp(dir=self.tmp)
        shutil.copytree(self.bom, pasta, dirs_exist_ok=True)
        if mexer:
            mexer(pasta)
        return dict(conferir_site.conferir(pasta, **opcoes)[0])

    @staticmethod
    def trocar(caminho, antes, depois):
        def mexer(pasta):
            with open(os.path.join(pasta, caminho), encoding="utf-8") as f:
                texto = f.read()
            assert antes in texto
            with open(os.path.join(pasta, caminho), "w", encoding="utf-8") as f:
                f.write(texto.replace(antes, depois, 1))
        return mexer

    def test_o_site_gerado_passa(self):
        self.assertEqual(self.problemas(), {})

    def test_cada_defeito_reprova(self):
        pagina = CDC + ".html"
        for mexer, problema in ((self.trocar(pagina, "</main>", '<a href="../nao-existe">x</a></main>'), "link quebrado"),
                                (self.trocar(pagina, "</main>", '<a href="/outro-site/">x</a></main>'), "link quebrado"),
                                (self.trocar(pagina, "</main>", "<p>CPF 111.444.777-35</p></main>"), "CPF inteiro"),
                                (self.trocar(pagina, "</main>", "<p>x\U000e0069</p></main>"), "letra invisível, que só um agente lê"),
                                (self.trocar(pagina, "Content-Security-Policy", "x"), "página sem a CSP"),
                                (self.trocar(pagina, "</main>", '<p style="color:red">x</p></main>'), "estilo ou evento embutido, que a CSP recusa"),
                                (self.trocar(pagina, "</main>", "<script>alert(1)</script></main>"), "código embutido fora da CSP"),
                                (self.trocar("index.html", "var tema = null;", "var tema = 1;"), "código embutido fora da CSP"),
                                (lambda pasta: os.remove(os.path.join(pasta, "app.js")), "arquivo essencial que falta"),
                                (lambda pasta: os.remove(os.path.join(pasta, "index.html")), "arquivo essencial que falta")):
            with self.subTest(problema):
                self.assertIn(problema, self.problemas(mexer))
                self.assertEqual(problema in self.problemas(mexer, pedaco=True), problema != "link quebrado")

    def test_o_cpf_na_lista_da_pasta(self):
        def mexer(pasta):
            versao = ler_json(pasta, "dados", "atual.json")["versao"]
            with gzip.open(os.path.join(pasta, "dados", versao, "p", "constituicao-x.json.gz"), "wt", encoding="utf-8") as f:
                json.dump({"docs": [["x", "Pensão a Fulana, 111.444.777-35"]]}, f)
        self.assertEqual(list(self.problemas(mexer)), ["CPF inteiro"])

    def test_site_grande_demais(self):
        with patch.object(conferir_site, "LIMITE_DO_SITE", 1000):
            self.assertEqual(list(self.problemas()), ["site grande demais"])

    def test_comparacao_com_o_que_esta_no_ar(self):
        no_ar = os.path.join(self.tmp, "no-ar.json")
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(conferir_site.main([self.bom, "--no-ar", no_ar]), 0)   # o arquivo ainda não existe
            self.assertIn("::warning::sem as contas", saida.getvalue())
            with open(no_ar, "w", encoding="utf-8") as f:
                json.dump({"total": 10 ** 6, "paginas": 10 ** 5}, f)
            self.assertEqual(conferir_site.main([self.bom, "--no-ar", no_ar]), 1)
            self.assertIn("::error::queda em relação ao que está no ar (2)", saida.getvalue())
            self.assertEqual(conferir_site.main([self.bom, "--no-ar", no_ar, "--aceitar-queda"]), 0)

    def test_o_programa_diz_se_pode_publicar(self):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(conferir_site.main([self.bom]), 0)
        self.assertIn("pode publicar", saida.getvalue())
        with patch.object(conferir_site, "LIMITE_DO_SITE", 1000), contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(conferir_site.main([self.bom]), 1)
        self.assertIn("::error::site grande demais (1)", saida.getvalue())


if __name__ == "__main__":
    unittest.main()
