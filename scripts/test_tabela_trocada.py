"""As letras do português lidas com a tabela de outra região voltam a ser do português, e os nomes estrangeiros ficam."""
import unittest

from tabela_trocada import ler


class TabelaTrocadaTest(unittest.TestCase):
    def test_europa_central(self):
        # Paraná, anexos de crédito suplementar; Natal, Lei 6.220/2011
        self.assertEqual(ler("Especificaçăo: Deduçăo ŕ Uniăo, Convęnios e Operaçőes (Lei nş 8.666, 1ş e 2Ş)"),
                         "Especificação: Dedução à União, Convênios e Operações (Lei nº 8.666, 1º e 2ª)")
        self.assertEqual(ler("SUPERINTENDĘNCIA DE GESTĂO DA EDUCAÇĂO EM TELĘMACO BORBA, GUATUPĘ E IBIPORĂ"),
                         "SUPERINTENDÊNCIA DE GESTÃO DA EDUCAÇÃO EM TELÊMACO BORBA, GUATUPÊ E IBIPORÃ")
        self.assertEqual(ler("construçăo e ampliaçăo de 120 m˛ e 3 mł na regiăo"), "construção e ampliação de 120 m² e 3 m³ na região")

    def test_baltica_cirilica_e_dos(self):
        self.assertEqual(ler("Especificaēćo e Deduēćo: SAŚDE, ĮGUA, POLĶCIA e CIŹNCIA NO PARANĮ"),
                         "Especificação e Dedução: SAÚDE, ÁGUA, POLÍCIA e CIÊNCIA NO PARANÁ")
        self.assertEqual(ler("SUPLEMENTAЗГO E GESTГO DA EDUCAЗГO NO PARANБ"), "SUPLEMENTAÇÃO E GESTÃO DA EDUCAÇÃO NO PARANÁ")
        self.assertEqual(ler("Conservaτπo e Especificaτπo"), "Conservação e Especificação")
        self.assertEqual(ler("Especifica?ćo e Deduēćo; por quê?"), "Especificação e Dedução; por quê?")

    def test_com_pouca_prova_so_muda_a_palavra_que_a_traz(self):
        # Barra Mansa: uma letra estranha aqui e ali, de leitura ruim, e não de tabela trocada
        self.assertEqual(ler("Título de Cidadă; sęrão pagos"), "Título de Cidadã; sęrão pagos")
        # Ceará e Buritis: a terminação já era do português, e o ponto médio e o "ć" são outra coisa
        for s in ("atividade·político-partidária", "nećessário", "ordem·processual e situação"):
            self.assertEqual(ler(s), s)

    def test_nome_estrangeiro_fica(self):
        for s in ("Başakşehir, Ferhatpaşa, TİC.A.Ş.", "Goran Savić e Ana Dunjić", "Lech Wałęsa", "Ryżowa, Tešín", "Nicolae Ceaușescu de Bacău",
                  "α = 0,05 e π ≈ 3,14", "a ≤ b", "│ quadro │"):
            self.assertEqual(ler(s), s)
        self.assertEqual(ler("desapropriaçăo do imóvel de Slobodan Milošević e Goran Savić"),
                         "desapropriação do imóvel de Slobodan Milošević e Goran Savić")

    def test_ruido_de_ocr_sem_prova_da_tabela_fica(self):
        for s in ("1.500.000ł", "142.221.16zę", "00ął", "CEP 76801-189Ś"):
            self.assertEqual(ler(s), s)

    def test_texto_certo_nao_muda(self):
        s = "Lei nº 8.666: licitação à União, § 1º, 120 m², Conceição do Araguaia, São Tomé; créditos ≤ R$ 1.000,00"
        self.assertEqual(ler(s), s)


if __name__ == "__main__":
    unittest.main()
