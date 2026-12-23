"""comum.caminhos e comum.gravar com a tabela de datas conferidas (scripts/dados/datas-conferidas-estaduais.json)."""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum  # noqa: E402


class DatasConferidas(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        tabela = os.path.join(self.tmp.name, "datas.json")
        with open(tabela, "w", encoding="utf-8") as f:
            json.dump({"atos": [{
                "caminho": "MT/decretos-legislativos/1992/dlg-2744-1992-06-02.md",
                "caminho_pela_fonte": "MT/decretos-legislativos/1992/dlg-2744-1992-06-12.md",
                "data_anterior": "1992-06-12", "data": "1992-06-02", "titulo": "Decreto Legislativo nº 2744, de 02/06/1992",
                "campos": {"observacao_fonte": "A fonte dá a data 1992-06-12; a epígrafe do texto dá 1992-06-02."}}]}, f)
        raiz = os.path.join(self.tmp.name, "estaduais")
        for alvo, valor in (("DATAS_CONFERIDAS", tabela), ("RAIZ_ESTADUAIS", raiz)):
            p = mock.patch.object(comum, alvo, valor)
            p.start()
            self.addCleanup(p.stop)
        comum.datas_conferidas.cache_clear()
        self.addCleanup(comum.datas_conferidas.cache_clear)
        self.raiz = raiz

    def gravar(self, data, titulo):
        md, fonte = comum.caminhos("MT", "decretos-legislativos", 1992, f"dlg-2744-1992-{data[5:]}")
        meta = [("titulo", titulo), ("uf", "MT"), ("data", data), ("fonte", "https://exemplo")]
        comum.gravar(md, fonte, "<p>x</p>", meta, f"# {titulo}\n\ntexto\n")
        with open(md, encoding="utf-8") as f:
            return os.path.relpath(md, self.raiz), f.read()

    def test_a_fonte_com_a_data_errada_grava_a_conferida(self):
        caminho, texto = self.gravar("1992-06-12", "Decreto Legislativo nº 2744, de 12/06/1992")
        self.assertEqual(caminho, "MT/decretos-legislativos/1992/dlg-2744-1992-06-02.md")
        self.assertIn("\ndata: 1992-06-02\n", texto)
        self.assertIn("# Decreto Legislativo nº 2744, de 02/06/1992\n", texto)
        self.assertIn('observacao_fonte: "A fonte dá a data 1992-06-12; a epígrafe do texto dá 1992-06-02."', texto)

    def test_a_fonte_que_corrigiu_a_data_vale_como_esta(self):
        caminho, texto = self.gravar("1992-06-02", "Decreto Legislativo nº 2744, de 02/06/1992 (fonte)")
        self.assertEqual(caminho, "MT/decretos-legislativos/1992/dlg-2744-1992-06-02.md")
        self.assertIn("# Decreto Legislativo nº 2744, de 02/06/1992 (fonte)\n", texto)
        self.assertNotIn("observacao_fonte", texto)


class NumeroETipoConferidos(unittest.TestCase):
    CORRECAO = {"data_anterior": "1984-11-21", "data": "1984-11-21", "titulo": "Resolução nº 1.970, de 21/11/1984",
                "campos": {"numero": "1970", "tipo": "Resolução", "observacao_fonte": "A fonte dá o número 5002; a epígrafe do texto dá 1.970."},
                "anterior": {"numero": "5002", "tipo": "Decreto Legislativo"}}

    def conferido(self, numero, tipo, titulo):
        meta = [("titulo", titulo), ("tipo", tipo), ("numero", numero), ("data", "1984-11-21")]
        meta, corpo = comum.com_data_conferida(meta, f"# {titulo}\n\ntexto\n", self.CORRECAO)
        return dict(meta), corpo

    def test_o_numero_e_o_tipo_errados_saem_corrigidos(self):
        campos, corpo = self.conferido("5002", "Decreto Legislativo", "Decreto Legislativo nº 5.002, de 21/11/1984")
        self.assertEqual((campos["numero"], campos["tipo"], campos["data"]), ("1970", "Resolução", "1984-11-21"))
        self.assertEqual(corpo, "# Resolução nº 1.970, de 21/11/1984\n\ntexto\n")
        self.assertIn("a epígrafe do texto dá 1.970", campos["observacao_fonte"])

    def test_a_fonte_que_corrigiu_o_numero_vale_como_esta(self):
        campos, corpo = self.conferido("1970", "Resolução", "Resolução nº 1.970, de 21/11/1984 (fonte)")
        self.assertNotIn("observacao_fonte", campos)
        self.assertTrue(corpo.startswith("# Resolução nº 1.970, de 21/11/1984 (fonte)"))


class TextosTrocados(unittest.TestCase):
    def test_o_texto_de_outra_norma_nao_entra_e_o_corrigido_entra(self):
        with tempfile.TemporaryDirectory() as tmp:
            tabela, raiz = os.path.join(tmp, "trocados.json"), os.path.join(tmp, "estaduais")
            with open(tabela, "w", encoding="utf-8") as f:
                json.dump({"atos": [{"caminho": "TO/leis-ordinarias/2023/lei-4363.md", "titulo_do_texto": "Lei nº 4.147, de 12/04/2023",
                                     "epigrafe": "LEI Nº 4.147, DE 12 DE ABRIL DE 2023. Publicado no Diário"}]}, f)
            self.addCleanup(comum.textos_trocados.cache_clear)
            with mock.patch.object(comum, "TEXTOS_TROCADOS", tabela), mock.patch.object(comum, "RAIZ_ESTADUAIS", raiz):
                comum.textos_trocados.cache_clear()
                md, fonte = comum.caminhos("TO", "leis-ordinarias", 2023, "lei-4363")
                meta = [("titulo", "Lei nº 4.363, de 09/05/2023"), ("fonte", "https://exemplo")]
                with self.assertRaisesRegex(ValueError, "é o de outra norma: Lei nº 4.147"):
                    comum.gravar(md, fonte, "<p>x</p>", meta, "# Lei nº 4.363\n\n**LEI Nº 4.147, DE 12 DE ABRIL DE 2023.**\n\nPublicado no Diário Oficial\n")
                self.assertFalse(os.path.exists(md))
                comum.gravar(md, fonte, "<p>x</p>", meta, "# Lei nº 4.363\n\n**LEI Nº 4.363, DE 9 DE MAIO DE 2023.**\n")
                self.assertTrue(os.path.exists(md))


if __name__ == "__main__":
    unittest.main()
