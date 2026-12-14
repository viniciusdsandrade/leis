"""Células de tabela do .doc do Word que o HTML do textutil cola (comum.separar_celulas_word)."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
from comum import DocWordRetido, documento_para_md, extrair_texto, html_para_md, separar_celulas_word  # noqa: E402

OLE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\0" * 64
ARTIGO_HTML = "<p><b>Art. 1º</b> Fica aprovada a tabela de vencimentos dos cargos do quadro.</p>"
ARTIGO_TXT = "Art. 1º Fica aprovada a tabela de vencimentos dos cargos do quadro.\n"


def textutil(html, txt):
    """Simula o textutil: a saída de -convert html ou de -convert txt."""
    def run(args, **_):
        formato = args[args.index("-convert") + 1]
        return mock.Mock(returncode=0, stdout=(html if formato == "html" else txt).encode("utf-8"))
    return run


class SepararCelulasWordTest(unittest.TestCase):
    def test_linha_colada_recebe_separadores(self):
        # Lei 11.679/2024 de Belo Horizonte: a primeira célula vazia, e a marca dupla depois do 10 (fim da linha)
        html = '<p class="p8">8910PROFESSOR</p>'
        novo, motivo = separar_celulas_word(html, "NÍVEL\n\x078\x079\x0710\x07\x07PROFESSOR\x07")
        self.assertIsNone(motivo)
        self.assertEqual(novo, '<p class="p8">8 | 9 | 10 |  | PROFESSOR</p>')
        self.assertEqual(html_para_md(novo), "8 | 9 | 10 | | PROFESSOR\n")

    def test_negrito_fica_em_cada_celula(self):
        novo, _ = separar_celulas_word("<p><b>CARGO</b><b>NÍVEL</b></p>", "CARGO\x07NÍVEL\x07\x07")
        self.assertEqual(novo, "<p><b>CARGO</b> | <b>NÍVEL</b></p>")
        self.assertEqual(html_para_md(novo), "**CARGO** | **NÍVEL**\n")

    def test_separador_depois_do_espaco_e_antes_da_tag_que_abre(self):
        novo, _ = separar_celulas_word("<p><i>A </i><span>B&amp;C</span></p>", "A \x07B&\x07C")
        self.assertEqual(novo, "<p><i>A </i> | <span>B&amp; | C</span></p>")

    def test_celula_da_tabela_com_a_linha_colada(self):
        # Lei 11.677/2024: a linha irregular dentro da célula de uma tabela
        html = "<table><tr><td><p>Nível</p></td></tr></table><table><tr><td><p>12C1.330,27</p></td></tr></table>"
        novo, motivo = separar_celulas_word(html, "Nível\n\x071\x072\x07\x07C\x071.330,27\x07\x07")
        self.assertIsNone(motivo)
        self.assertIn("<td><p>Nível</p></td>", novo)
        self.assertIn("<td><p>1 | 2 |  | C | 1.330,27</p></td>", novo)

    def test_paragrafo_inteiro_com_as_letras_de_celulas_coladas(self):
        # na tabela que o textutil reconhece, cada parágrafo da célula sai numa linha do texto, sem marca
        html = "<table><tr><td><p>1</p><p>2</p></td></tr></table><p>12</p>"
        novo, motivo = separar_celulas_word(html, "1\n2\n1\x072\x07")
        self.assertIsNone(motivo)
        self.assertEqual(novo, "<table><tr><td><p>1</p><p>2</p></td></tr></table><p>1 | 2</p>")

    def test_ordem_do_documento_desfaz_a_ambiguidade(self):
        # as mesmas letras coladas com células vazias diferentes em duas tabelas (Lei 10.671/2013)
        novo, _ = separar_celulas_word("<p>AB</p><p>XY</p><p>AB</p>", "A\x07B\x07\nXY\nA\x07\x07B\x07")
        self.assertEqual(novo, "<p>A | B</p><p>XY</p><p>A |  | B</p>")

    def test_marca_numa_quebra_de_paragrafo_nao_retem(self):
        # Código Tributário de Porto Alegre: a marca entre parágrafos inteiros não cola nada
        html = "<p>A.1</p><p>Trabalho</p>"
        self.assertEqual(separar_celulas_word(html, "A.1\n\x07Trabalho\x07"), (html, None))

    def test_retem_marca_no_meio_de_paragrafo_sem_correspondencia(self):
        novo, motivo = separar_celulas_word("<p>12x</p>", "1\x072\x07y")
        self.assertIsNone(novo)
        self.assertIn("células de tabela", motivo)

    def test_sem_marca_ou_saida_que_nao_e_texto_devolve_o_html(self):
        html = "<p>8910</p>"
        self.assertIs(separar_celulas_word(html, "8910\n")[0], html)
        # planilha do Excel ou apresentação do PowerPoint em OLE: o textutil devolve os bytes, com NUL
        self.assertEqual(separar_celulas_word(html, "\x00\x07\x00\x07"), (html, None))

    def test_paragrafos_e_celulas_sem_sobreposicao(self):
        # a tag que fecha o que não está aberto (</p> e </td> avulsos) não desfaz a tabela aberta
        html = ("<p>a</p></td><table><tr><td><p>b</p></p><p>c</p></td><td><table><tr><td><p>d</p></td></tr></table>"
                "</td></tr></table><td><p>e</p></td><p>f<p>g</p></p>")
        trechos = [html[inicio:fim] for inicio, fim in comum._paragrafos_e_celulas(html)]
        self.assertEqual(trechos, ["a", "<p>b</p></p><p>c</p>", "<p>d</p>", "<p>e</p>"])


class TextutilDoWordTest(unittest.TestCase):
    def converter(self, html, txt, bruto=OLE):
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(html, txt)):
            return documento_para_md(bruto, "https://exemplo.leg.br/a.doc")

    def test_documento_para_md_separa_as_celulas_do_doc(self):
        corpo, motivo = self.converter(ARTIGO_HTML + "<p>8910PROFESSOR</p>",
                                       ARTIGO_TXT + "\x078\x079\x0710\x07\x07PROFESSOR\x07\x07\n")
        self.assertIsNone(motivo)
        self.assertIn("\n\n8 | 9 | 10 | | PROFESSOR\n", corpo)

    def test_documento_para_md_retem_as_celulas_que_nao_separa(self):
        corpo, motivo = self.converter(ARTIGO_HTML + "<p>8910PROFESSOR</p>",
                                       ARTIGO_TXT + "\x078\x079\x0711\x07\x07PROFESSOR\x07\x07\n")
        self.assertIsNone(corpo)
        self.assertIn("células de tabela", motivo)

    def test_extrair_texto_levanta_quando_nao_separa(self):
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil("<p>12x</p>", "1\x072\x07y")):
            with self.assertRaises(DocWordRetido):
                extrair_texto(OLE, "https://exemplo.leg.br/a.doc")


if __name__ == "__main__":
    unittest.main()
