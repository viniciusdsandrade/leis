"""html_para_markdown.py: o corpo em HTML da fonte vira Markdown sem que uma palavra mude."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import html_para_markdown as h  # noqa: E402

CORPO = ('<div class="texto-dou"><p class="identifica">RESOLUÇÃO Nº 1</p><p class="dou-paragraph" >Art. 1º Fica aprovado o '
         '<a class="x" href="https://exemplo.gov.br/a(1)">anexo</a>.</p></div>')


def arquivo(corpo, campos=""):
    return f'---\ntitulo: "T"\n{campos}representacao_corpo: "html-nativo-texto-dou-v1"\n---\n# T\n\n> Aviso.\n\n{corpo}\n'


class Conversao(unittest.TestCase):
    def test_paragrafos_links_avisos_e_cabecalho(self):
        sha = hashlib.sha256(CORPO.encode()).hexdigest()
        novo, motivo = h.refazer(arquivo(CORPO, f'sha256_texto: "{sha}"\n'))
        self.assertIsNone(motivo)
        cabecalho, resto = novo.split("\n---\n", 1)
        self.assertEqual(resto, "# T\n\n> Aviso.\n\nRESOLUÇÃO Nº 1\n\n**Art. 1º** Fica aprovado o [anexo](https://exemplo.gov.br/a%281%29).\n")
        self.assertNotIn("representacao_corpo", cabecalho)
        self.assertIn(hashlib.sha256(resto.split("Aviso.\n\n")[1].strip().encode()).hexdigest(), cabecalho)

    def test_sha_que_nao_confere_deixa_a_norma_como_esta(self):
        self.assertEqual(h.refazer(arquivo(CORPO, f'sha256_texto: "{"0" * 64}"\n'))[0], None)

    def test_palavra_perdida_nao_passa(self):
        original = h.comum.html_para_md
        h.comum.html_para_md = lambda t: original(t).replace("aprovado", "")
        try:
            self.assertEqual(h.converter(CORPO), (None, "as palavras mudam"))
        finally:
            h.comum.html_para_md = original

    def test_tabela_de_leiaute_vira_paragrafo_e_a_de_dados_continua(self):
        self.assertEqual(h.converter('<table style="x"><tr><td>&nbsp;</td><td><p>Dispõe sobre algo.</p></td></tr></table>')[0], "Dispõe sobre algo.")
        self.assertIn("<td>", h.converter('<table class="x"><tr><td><p>1</p></td><td><p>Mesa</p></td></tr></table>')[0])

    def test_entidade_escapada_duas_vezes(self):
        self.assertIsNone(h.converter('<p class="x">EDITORIAL LTDA &amp;#x2013; ME</p>')[1])


if __name__ == "__main__":
    unittest.main()
