"""O hífen condicional e os caracteres de largura zero saem sem colar nem partir palavra."""
import unittest

from caracteres_invisiveis import do_pdf, limpar

V = {"publicação": 900, "artigo": 900, "próprias": 300, "tornou": 50, "combinado": 90, "revogam": 40, "projetos": 400, "classe": 500}
H = {"decreto-lei": 900, "secretário-chefe": 50, "extra-classe": 9}


class NoHtml(unittest.TestCase):
    def test_junta_a_palavra(self):
        self.assertEqual(limpar("a publi\u00adca\u00adção do ar\u00adtigo"), "a publicação do artigo")
        self.assertEqual(limpar("as pró\u00adprias ex\u00adtensões", vocabulario=V, compostos=H), "as próprias extensões")

    def test_composta_ganha_o_hifen(self):
        for lido, certo in {"Decreto\u00adlei": "Decreto-lei", "Vice\u00adPresidente": "Vice-Presidente", "dar\u00adse": "dar-se"}.items():
            with self.subTest(lido=lido):
                self.assertEqual(limpar(lido), certo)

    def test_traco_isolado_e_hifen_repetido(self):
        self.assertEqual(limpar("Entidade \u00ad SIGLA; nº \u00ad2.791; SES\u00ad-DF; **Art. 1** \u00ad- O"), "Entidade - SIGLA; nº 2.791; SES-DF; **Art. 1** - O")
        self.assertEqual(limpar("O Secretário\u00ad\u00ad\u00ad da"), "O Secretário da")

    def test_largura_zero(self):
        self.assertEqual(limpar("assegu\u200brados, Anexo\u200bI\ufeff"), "assegurados, Anexo I")
        self.assertEqual(limpar("até uma \u2028afloração\u2028\n"), "até uma afloração\n")

    def test_hifen_opcional_do_word(self):
        self.assertEqual(limpar("suas atri\x02buições, COVID\x0219, CC\x0208, 1\x02 2"), "suas atribuições, COVID-19, CC-08, 1\x02 2")
        self.assertEqual(limpar("\x01\x02A\x02KA)\x05"), "\x01\x02A\x02KA)\x05")  # fonte sem mapa de caracteres

    def test_sem_invisivel_fica_igual(self):
        t = "Decreto\u2011lei  e\u00a0o resto - aqui"
        self.assertIs(limpar(t), t)


class NoPdf(unittest.TestCase):
    def ler(self, t):
        return limpar(t, traco_visivel=True, vocabulario=V, compostos=H)

    def test_traco_do_artigo(self):
        self.assertEqual(self.ler("**Artigo 1º** \u00ad Fica; 03\u00ad07\u00ad021; 1º\u00ad O"), "**Artigo 1º** - Fica; 03-07-021; 1º- O")

    def test_palavra_partida_e_composta(self):
        for lido, certo in {"publi\u00adcação": "publicação", "combina\u00ad do": "combinado", "Secretário\u00ad Chefe": "Secretário-Chefe",
                            "SANASA\u00adCAMPINAS": "SANASA-CAMPINAS", "tornou\u00ado": "tornou-o", "I\u00ad Conselho": "I- Conselho",
                            "extra\u00adclasse": "extra-classe", "Sub\u00adProjetos": "Sub-Projetos"}.items():
            with self.subTest(lido=lido):
                self.assertEqual(self.ler(lido), certo)

    def test_fio_nao_vira_titulo(self):
        self.assertEqual(self.ler("Total\n\u00ad\u00ad\u00ad\u00ad\nfim"), "Total\n\\----\nfim")

    def test_texto_do_pdftotext(self):
        self.assertEqual(do_pdf("Artigo 1º \u00ad publi\u00ad\ncação\u200b"), "Artigo 1º - publi-\ncação")


if __name__ == "__main__":
    unittest.main()
