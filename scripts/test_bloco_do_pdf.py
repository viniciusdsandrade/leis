import hashlib
import unittest

import bloco_do_pdf as b

AVISO = ("> Transcrição da camada textual do PDF oficial com a disposição de linhas preservada. Números, repetições e paginação não foram "
         "removidos; elementos exclusivamente gráficos exigem consulta ao PDF oficial.\n\n")
P1 = """                                ESTADO DO RIO GRANDE DO SUL
                                   ASSEMBLEIA LEGISLATIVA
                                 Gabinete de Consultoria Legislativa

                    DECRETO Nº 48.321, DE 31 DE AGOSTO DE 2011.
                     (publicado no DOE nº 170 de 1º de setembro de 2011)

                                               Declara Hóspedes Oficiais do Estado.

         O GOVERNADOR DO ESTADO DO RIO GRANDE DO SUL, no uso da atribuição
que lhe confere o art. 82, inciso V, da Constituição do Estado,

        D E C R E T A:

         Art. 1º São declarados hóspedes oficiais do Estado, no período de 3 a 7 de setembro de
2011, os palestrantes da Oficina, que será realizada na cida-
de de Porto Alegre, com transporte aéreo por conta da Secretaria da Saúde e
http://www.al.rs.gov.br/legis                                                                  1
"""
P2 = """hospedagem por conta do Gabinete.
        Art. 2º Este Decreto entra em vigor na data de sua publicação.
                              ERICK MUSSO
                               Presidente
                                   FIM DO DOCUMENTO
"""
TABELA = """        Art. 1º Ficam homologados os Decretos:
 Expediente nº      Município  Decreto Municipal
3104-08.01/11-0     Ajuricaba  3215, de 31 de março
                               de 2011.
3240-08.01/11-4     Cruzaltense 548/2011
        Art. 2º Este Decreto entra em vigor:
        a)   na data de sua publicação;
        b)   no Município.
"""


def corpo(*paginas):
    return AVISO + "\n\n".join(f"Página {n} da camada textual do PDF:\n\n```text\n{p}```" for n, p in enumerate(paginas, 1)) + "\n"


class TestBlocoDoPdf(unittest.TestCase):
    def test_volta_a_ser_paragrafo(self):
        paragrafos = b.refeito(corpo(P1, P2)).strip().split("\n\n")
        self.assertEqual(paragrafos[:3], ["DECRETO Nº 48.321, DE 31 DE AGOSTO DE 2011.", "(publicado no DOE nº 170 de 1º de setembro de 2011)",
                                          "Declara Hóspedes Oficiais do Estado."])
        self.assertEqual(paragrafos[3], "O GOVERNADOR DO ESTADO DO RIO GRANDE DO SUL, no uso da atribuição que lhe confere o art. 82, "
                                        "inciso V, da Constituição do Estado,")
        self.assertIn("**Art. 1º** São declarados", paragrafos[5])
        self.assertTrue(paragrafos[5].endswith("realizada na cidade de Porto Alegre, com transporte aéreo por conta da Secretaria da Saúde e "
                                               "hospedagem por conta do Gabinete."))  # a palavra e a frase partidas
        self.assertEqual(paragrafos[6:], ["**Art. 2º** Este Decreto entra em vigor na data de sua publicação.", "ERICK MUSSO", "Presidente"])

    def test_tabela_continua_em_bloco_e_inteira(self):
        novo = b.refeito(corpo(TABELA))
        self.assertEqual(novo.count("```"), 2)
        bloco = novo.split("```")[1]
        self.assertIn("de 2011.\n3240-08.01/11-4", bloco)
        self.assertNotIn("Art. 2º", bloco)
        self.assertIn("a) na data de sua publicação;", novo)  # o espaço depois da alínea não é coluna

    def test_numero_solto_junto_da_tabela(self):
        # é célula da tabela, e não número de página: sem ele o texto não batia, e o documento inteiro era recusado
        novo = b.refeito(corpo(TABELA.replace("Decretos:\n", "Decretos:\n\n12\n\n")))
        self.assertIn("Decretos:\n\n12\n\n```text", novo)
        novo = b.refeito(corpo(TABELA.replace("Cruzaltense 548/2011\n", "Cruzaltense 548/2011\n\n34\n")))
        self.assertIn("```\n\n34\n\n**Art. 2º**", novo)

    def test_corpo_com_outra_coisa_nao_muda(self):
        self.assertIsNone(b.refeito(corpo(P1) + "\n## Anexo\n\nTranscrito à parte.\n"))
        self.assertIsNone(b.refeito("Art. 1º Texto comum.\n"))

    def test_texto_diferente_nao_muda(self):
        original = b.texto_pdf_para_md
        try:
            b.texto_pdf_para_md = lambda *a, **k: original(*a, **k).replace("2011", "2012")
            self.assertIsNone(b.refeito(corpo(P1)))
        finally:
            b.texto_pdf_para_md = original

    def test_cabecalho(self):
        arquivo = ('---\ntitulo: "x"\nsha256_texto: "' + "0" * 64 + '"\nrepresentacao_corpo: "camada-textual-preformatada-pdf-aleto-v1"\nedicao: "PDF. Camada textual inteira preservada '
                   'com linhas, números e paginação; nenhum OCR."\n---\n# x\n\n' + corpo(P1))
        novo = b.arquivo_refeito(arquivo)
        self.assertIn('representacao_corpo: "camada-textual-em-paragrafos-pdf-aleto-v2"', novo)
        self.assertIn("Camada textual inteira, em parágrafos; nenhum OCR.", novo)
        self.assertIn("\n---\n# x\n\nDECRETO Nº 48.321", novo)
        self.assertIn(f'\nsha256_texto: "{hashlib.sha256(novo.split("# x", 1)[1].lstrip().encode("utf-8")).hexdigest()}"\n', novo)
        self.assertIsNone(b.arquivo_refeito(novo))


if __name__ == "__main__":
    unittest.main()
