"""A nota de revogação do alto do texto, levada para o cabeçalho."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogo_site  # noqa: E402
import situacao_da_nota as s  # noqa: E402


def arquivo(corpo, *campos):
    return "\n".join(["---", 'titulo: "Lei 1"', "baixado_em: 2026-11-12", *campos, "---", "# Lei 1", "", corpo, ""])


class SituacaoDaNota(unittest.TestCase):
    def situacao(self, nota, hoje="2026-11-12"):
        return s.situacao_da_nota("Publicado no Diário Oficial no. 119\n\n" + nota + "\n\n**Art. 1º** Fica criada.\n", hoje)

    def test_as_formas_das_fontes(self):
        casos = {"(Revogado pelo Decreto 3438 de 15/09/2023)": "Revogado pelo Decreto 3438 de 15/09/2023",
                 "Revogada pela LC nº 206, D.O. de 22/03/2005, com efeitos a partir de 01/01/2005":
                     "Revogada pela LC nº 206, D.O. de 22/03/2005, com efeitos a partir de 01/01/2005",
                 "Revogada pelo art. 125 da Lei nº 2.902, de 12 de fevereiro de 1971.": "Revogada pelo art. 125 da Lei nº 2.902, de 12 de fevereiro de 1971",
                 "**(Revogada pela Lei nº 0192, de 23.12.94)**": "Revogada pela Lei nº 0192, de 23.12.94",
                 "REVOGADA PELA LEI 6328/90": "Revogada pela Lei 6328/90",
                 "REVOGADA PELA LEI Nº 2.677, DE 19 DE NOVEMBRO DE 1979.": "Revogada pela Lei nº 2.677, de 19 de novembro de 1979",
                 "REVOGADA PELA LEI 3.667/17-5-68 VER DEC. 2.365/61": "Revogada pela Lei 3.667/17-5-68",
                 "Revogado a partir de 01.03.76 pelo Conv. ICM 05/76": "Revogado a partir de 01.03.76 pelo Conv. ICM 05/76"}
        for nota, frase in casos.items():
            self.assertEqual(self.situacao(nota), frase)

    def test_a_nota_no_fim_da_ementa(self):
        casos = {"ALTERA A LEI COMPLEMENTAR Nº 2, DE 17 DE DEZEMBRO DE 1991 - (LEI REVOGADA ATRAVÉS DA LEI COMPLEMENTAR Nº 053/2008)":
                     "Revogada através da Lei Complementar nº 053/2008",
                 "DENOMINA A RUA. (REVOGADA)": "Revogada", "(REVOGADA PELA LEI Nº 2783/2003)": "Revogada pela Lei nº 2783/2003",
                 "MULTA. (DECLARADA INCONSTITUCIONAL PELA ADIN Nº 999, DE 03/06/2016)": "Declarada inconstitucional pela ADIN nº 999, de 03/06/2016",
                 "ÁGUA NO MUNICÍPIO. - DECLARADA INCONSTITUCIONAL - ADIN 0802007": "Declarada inconstitucional - ADIN 0802007"}
        for ementa, frase in casos.items():
            self.assertEqual(s.situacao_da_ementa(ementa), frase)
        for ementa in ("Altera a Lei nº 5/1990 (revogada pela Lei nº 6/1991)", "REVOGA A LEI Nº 5", "TRANSPORTE. (SUSPENSA - ADINS Nº 1)",
                       "BOLSAS. (AÇÃO DIRETA DE INCONSTITUCIONALIDADE - ADIN Nº 9)"):
            self.assertIsNone(s.situacao_da_ementa(ementa), ementa)

    def test_ressalva_e_parcial(self):
        self.assertEqual(self.situacao("Revogada pelo art. 270 da Lei 6.677 de 23 de setembro de 1994, exceto o artigo 182."),
                         "Parcialmente revogada pelo art. 270 da Lei 6.677 de 23 de setembro de 1994, exceto o artigo 182")

    def test_o_que_nao_e_a_revogacao_da_norma(self):
        for nota in ("REVOGADA, EM SEU INTEIRO TEOR, A LEI Nº 1.988, DE 1958", "Revoga a Lei nº 5", "REVOGADA PELA LEI Nº 2126 POR MAIS SESSENTA DIAS.",
                     "#### CAPÍTULO I\n\nRevogado pela Lei nº 996, de 1958", "~~**TÍTULO I**~~\n\n(Revogado pela Lei 19848 de 03/05/2019)",
                     "**Art. 1º** Dispõe.\n\n(Revogado pela Lei 19848 de 03/05/2019)"):
            self.assertIsNone(self.situacao(nota), nota)

    def test_a_ultima_nota_que_nao_esta_riscada_e_a_que_vale(self):
        self.assertIsNone(self.situacao("~~(Revogado pelo Decreto 4168 de 04/03/2020)~~\n\n(Revigorado pelo Decreto 11020 de 10/05/2022)"))
        self.assertEqual(self.situacao("~~(Revogado pela Lei 4946 de 31/10/1964)~~\n\n~~(Revigorado pela Lei 5005 de 08/02/1965)~~\n\n"
                                       "(Revogado pela Lei 5362 de 23/07/1966)"), "Revogado pela Lei 5362 de 23/07/1966")

    def test_data_que_ainda_nao_chegou(self):
        nota = "Revogada pela Lei nº 4547, D.O. de 28/12/2026, em vigor a partir de 01/01/2027"
        self.assertIsNone(self.situacao(nota))
        self.assertIsNotNone(self.situacao(nota, "2027-01-02"))

    def test_cabecalho(self):
        novo = s.com_a_situacao(arquivo("(Revogado pela Lei 519 de 28/12/1950)", "situacao: null", "revogada: null"))
        self.assertTrue(novo.startswith('---\ntitulo: "Lei 1"\nbaixado_em: 2026-11-12\nsituacao: "Revogado pela Lei 519 de 28/12/1950"\nrevogada: true\n---\n# Lei 1\n'))
        self.assertIsNone(s.com_a_situacao(novo))
        self.assertTrue(catalogo_site.sem_vigor(catalogo_site.ler_cabecalho(novo)[0]))

    def test_a_situacao_do_campo_da_fonte_vale_mais_do_que_a_nota(self):
        self.assertIsNone(s.com_a_situacao(arquivo("(Revogado pela Lei 519 de 28/12/1950)", 'situacao: "Em Vigor"', "revogada: false")))

    def test_situacoes_da_fonte_sem_a_marca(self):
        for situacao, marca in (("Revogação por Consolidação", "revogada: true"), ("Inconstitucional", "vigente_fonte: false"),
                                ("Tornado(a) sem efeito", "vigente_fonte: false"), ("Efeitos cessados", "vigente_fonte: false"),
                                ("Reeditada com alteração", "vigente_fonte: false"), ("Convertida em Lei", "vigente_fonte: false")):
            novo = s.com_a_situacao(arquivo("Texto.", f'situacao: "{situacao}"', "revogada: null"))
            self.assertIn("\n" + marca + "\n---\n", novo)
            self.assertTrue(catalogo_site.sem_vigor(catalogo_site.ler_cabecalho(novo)[0]))
        for situacao in ("Declarado Inconstitucional Parcial", "Suspenso", "Sem Revogação Expressa", "Alterado"):
            self.assertIsNone(s.com_a_situacao(arquivo("Texto.", f'situacao: "{situacao}"', "revogada: null")), situacao)


if __name__ == "__main__":
    unittest.main()
