"""Conversão das páginas do Lotus de Mato Grosso do Sul e releitura dos atos já publicados."""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ms  # noqa: E402

PAGINA = """<html><body><form action="">
<table border="1"><tr><td><a href=""><img border="0" src="/icons/actn112.gif" alt=""> Sair</a></td><td><a href=""> Editar</a></td></tr></table>
<hr>
<ul><ul><b><i><font face="Tahoma">(*) ESTE TEXTO NÃO SUBSTITUI O ORIGINAL.</font></i></b><br>
<table border="0"><tr valign="top"><td width="559"><b><font face="Tahoma">LEI  Nº 4.651, DE 18 DE MARÇO DE 2015.</font></b>
<table border="0"><tr><td width="276"><img src="/icons/ecblank.gif" border="0" alt=""></td><td><i><font>Ementa da lei.</font></i></td></tr></table>
</td></tr></table></ul></ul>
%s
<input name="ClientTypeOS" type="hidden" value="W">
<input name="Ato_SituacaoLei" type="hidden" value="%s">
</form></body></html>"""


def pagina(corpo, situacao=""):
    return (PAGINA % (corpo, situacao)).replace("\n", "\r\n").encode("cp1252")


def converter(corpo):
    return ms.converter(ms.recorte(ms.ler(pagina(corpo))))


class Conversao(unittest.TestCase):
    def test_tira_os_botoes_e_desmonta_a_diagramacao(self):
        md = converter('<table border="0"><tr><td><font>Art. 1º Texto do artigo primeiro da lei.</font></td></tr></table>')
        self.assertNotIn("Sair", md)
        self.assertNotIn("<table", md)
        self.assertIn("*Ementa da lei.*", md)
        self.assertIn("**Art. 1º** Texto do artigo primeiro da lei.", md)

    def test_tabela_de_dados_dentro_da_diagramacao_fica(self):
        md = converter('<table border="0"><tr><td>Art. 1º Segue a tabela:<table border="1"><tr><td>Cargo</td><td>Valor</td></tr>'
                       "<tr><td>Agente</td><td>10,00</td></tr></table><br>Fim da tabela.</td></tr></table>")
        self.assertIn("<td>Agente</td><td>10,00</td>", md)
        self.assertEqual(md.count("<table"), 1)
        self.assertIn("Fim da tabela.", md)

    def test_ordinal_sublinhado_perde_o_tachado_e_a_redacao_anterior_fica_tachada(self):
        md = converter("<font>Lei n</font><s><font>º</font></s><font> 10, de 1</font><s>o</s><font> de maio.</font><br>"
                       "<s><font>Art. 2º Redação anterior do artigo.</font></s><br><font>Art. 2º Redação nova.</font>")
        self.assertIn("Lei nº 10, de 1o de maio.", md)
        self.assertIn("~~Art. 2º Redação anterior do artigo.~~", md)

    def test_ordinal_no_meio_do_trecho_tachado_continua_tachado(self):
        md = converter("<s><font>Art. 3</font></s><s><font>º</font></s><s><font> Revogado por outra lei estadual.</font></s><br>Segue o texto da lei.")
        self.assertIn("~~Art. 3º Revogado por outra lei estadual.~~", md)

    def test_retem_o_que_nao_se_representa(self):
        with self.assertRaises(ms.Retida):
            converter("<ol><li>primeiro item da lista numerada da lei</li></ol>")
        with self.assertRaises(ms.Retida):
            ms.ler(b"<html>sem o leiaute do Lotus</html>")


class Anexos(unittest.TestCase):
    CORPO = ('<a href="/x/$FILE/LEI%201%20ANEXO.doc"><img src="/x/Ato_Texto/0.B16?OpenElement" alt=""></a>Segue o texto da lei.'
             '<img src="/x/Ato_Texto/1.AA?OpenElement&amp;FieldElemFormat=gif"><img src="/icons/ecblank.gif">'
             '<hr><table><tr><td><a href="/x/$FILE/LEI%201.doc"><img src="/icons/fileatt.gif"><br>LEI 1.doc</a></td></tr></table>')

    def test_o_do_texto_e_anexo_e_o_do_rodape_e_copia_do_ato(self):
        self.assertEqual(ms.anexos_da_pagina(self.CORPO), [("/x/$FILE/LEI%201%20ANEXO.doc", "LEI 1 ANEXO.doc")])

    def test_imagem_solta_nao_se_confunde_com_icone(self):
        self.assertEqual(ms.imagens_da_pagina(self.CORPO), ["/x/Ato_Texto/1.AA?OpenElement&FieldElemFormat=gif"])

    def test_anexo_sem_transcricao_e_identificado(self):
        secoes, transcritos, pendentes, _ = ms.secoes_de_anexos([("/x/$FILE/A.zip", "A.zip"), ("/x/$FILE/B.doc", "B.doc")],
                                                                lambda h: (200, b"nada") if "A.zip" in h else (404, b""))
        self.assertEqual(transcritos, [])
        self.assertEqual([p["nome"] for p in pendentes], ["A.zip", "B.doc"])
        self.assertIn("sem transcrição neste arquivo", secoes[0])
        self.assertIn("a fonte não entrega (HTTP 404)", secoes[1])


class Releitura(unittest.TestCase):
    CABECALHO = ('---\ntitulo: "LEI nº 4.651, de 18 de Março de 2015"\nuf: "MS"\nversao_texto: "texto"\n'
                 'fonte: "https://x/0/5AB61CFF19B3938C04257E0D0062E200?OpenDocument"\nbaixado_em: 2026-10-13\n---\n# LEI nº 4.651\n\n')
    UNID = "5AB61CFF19B3938C04257E0D0062E200"

    def reler(self, corpo_md, corpo_html, situacao=""):
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(ms, "RAIZ_ESTADUAIS", raiz):
            import gzip
            pasta = os.path.join(raiz, "MS", "_fonte", "respostas")
            os.makedirs(pasta)
            with gzip.open(os.path.join(pasta, self.UNID + ".html.gz"), "wb") as f:
                f.write(pagina(corpo_html, situacao))
            caminho = os.path.join(raiz, "ato.md")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(self.CABECALHO + corpo_md + "\n")
            return ms.reler_ato(caminho, self.UNID, "2026-12-03")

    ANTES = ("***(\\*) ESTE TEXTO NÃO SUBSTITUI O ORIGINAL.***\n\n**LEI Nº 4.651, DE 18 DE MARÇO DE 2015.**\n\n*Ementa da lei.*\n\n")

    def test_acrescenta_o_tachado_e_a_revogacao(self):
        situacao, texto, _ = self.reler(self.ANTES + "Art. 2 Redação nova.", "<s>Art. 2º Redação anterior.</s><br>Art. 2º Redação nova.", "Revogada")
        self.assertEqual(situacao, "com texto novo")
        self.assertIn("~~Art. 2º Redação anterior.~~", texto)
        self.assertIn("revogada: true\nversao_texto:", texto)
        self.assertIn("baixado_em: 2026-12-03\n---\n# LEI nº 4.651\n", texto)

    def test_nao_grava_quando_a_pagina_perdeu_texto(self):
        situacao, texto, _ = self.reler(self.ANTES + "Art. 2º Redação nova. Parágrafo que a página já não tem.", "Art. 2º Redação nova.")
        self.assertTrue(situacao.startswith("a página não traz"))
        self.assertIsNone(texto)

    def test_ordinal_recuperado(self):
        situacao, texto, _ = self.reler(self.ANTES + "Lei n 10, de 1 de maio de 2010.", "Lei n<s>º</s> 10, de 1<s>º</s> de maio de 2010.")
        self.assertEqual(situacao, "ordinais ou marcação")
        self.assertIn("Lei nº 10, de 1º de maio de 2010.", texto)


if __name__ == "__main__":
    unittest.main()
