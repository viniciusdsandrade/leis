"""A ementa confirma o decreto com erro de digitação na epígrafe ou no fecho, e só ele."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identidade_decreto_ementa as ie  # noqa: E402

EMENTA = "AUTORIZA O CIDADÃO BRASILEIRO JOSE MARTINS MACHADO A PESQUISAR MANGANES E ASSOCIADOS NOS MUNICIPIOS DE SIMONESIA E MANHUAÇU."


def decreto(epigrafe="DECRETO Nº 25.037, DE 2 DE JUNHO DE 1948.", fecho="Rio de Janeiro, 2 de junho de 1948; 127º da Independência e 60º da República.",
            ementa="Autoriza o cidadão brasileiro José Martins Machado a pesquisar manganês e associados nos municípios de Simonésia e Manhuaçú.", fim="EURICO G. DUTRA"):
    return "\n\n".join(filter(None, [epigrafe, ementa, "O PRESIDENTE DA REPÚBLICA, usando da atribuição que lhe confere o art. 87, decreta:",
                                     "**Art. 1º** Fica autorizado o cidadão brasileiro.", fecho, fim])) + "\n"


class PelaEmenta(unittest.TestCase):
    def confirmar(self, corpo, numero="25037", data="1948-06-02", ementa=EMENTA, outras=()):
        return ie.confirmar(corpo, numero, data, ementa, outras)

    def test_a_grafia_antiga_do_texto_e_a_atual_do_indice(self):
        self.assertGreater(ie.semelhanca("Approva a creação de uma collectoria no districto de Matto Grosso", "APROVA A CRIAÇÃO DE UMA COLETORIA NO DISTRITO DE MATO GROSSO."), 0.9)
        self.assertLess(ie.semelhanca("Aprova o regulamento da Escola Naval", "SUPRIME CARGO EXTINTO DO QUADRO PERMANENTE."), 0.5)
        self.assertEqual(ie.semelhanca("Exonera.", "EXONERA."), 0.0)  # curta demais para identificar um decreto

    def test_numero_trocado_na_epigrafe(self):
        r = self.confirmar(decreto("DECRETO Nº 25.307, DE 02 DE JUNHO DE 1948."), outras=["SUPRIME CARGO EXTINTO."])
        self.assertEqual(r["observacao"], "A epígrafe da transcrição traz o nº 25.307, mas a data e a ementa são as do nº 25.037 na base do Senado.")
        self.assertIsNone(self.confirmar(decreto())["observacao"])

    def test_numero_trocado_com_ementa_repetida_no_mesmo_dia_fica_retido(self):
        texto = decreto("DECRETO Nº 13.223, DE 2 DE JUNHO DE 1948.", ementa="Suprime cargo extinto do Ministério da Fazenda.")
        ementa = "SUPRIME CARGO EXTINTO DO MINISTERIO DA FAZENDA."
        self.assertIsNotNone(self.confirmar(texto, ementa=ementa))
        self.assertIsNone(self.confirmar(texto, ementa=ementa, outras=["SUPRIME CARGOS EXTINTOS DO MINISTERIO DA FAZENDA."]))

    def test_numero_trocado_exige_os_mesmos_valores_e_a_mesma_data(self):
        def credito(valor, **k):
            return decreto("DECRETO N. 5.097 A – DE 2 DE JUNHO DE 1948", ementa=f"Abre ao Ministério da Fazenda o crédito especial de {valor} para ocorrer ao abono de vencimentos", **k)
        ementa = "ABRE AO MINISTÉRIO DA FAZENDA O CRÉDITO ESPECIAL DE 196:621$396 PARA OCORRER AO ABONO DE VENCIMENTOS"
        self.assertIsNotNone(self.confirmar(credito("196:621$396"), numero="5097", ementa=ementa))
        self.assertIsNone(self.confirmar(credito("7:459$469"), numero="5097", ementa=ementa))
        self.assertIsNone(self.confirmar(credito("196:621$396", fecho="Rio de Janeiro, 9 de agosto de 1950; 129º da Independência."), numero="5097", ementa=ementa))

    def test_data_errada_so_na_epigrafe_ou_na_transcricao_inteira(self):
        r = self.confirmar(decreto("DECRETO Nº 25.037, DE 12 DE JUNHO DE 1948."))
        self.assertEqual(r["observacao"], "A epígrafe da transcrição traz a data de 12/06/1948; o fecho e a base do Senado trazem a de 02/06/1948.")
        r = self.confirmar(decreto("DECRETO Nº 25.037, DE 3 DE JUNHO DE 1948.", fecho="Rio de Janeiro, 3 de junho de 1948; 127º da Independência."))
        self.assertEqual(r["observacao"], "A transcrição data o decreto de 03/06/1948; a base do Senado, de 02/06/1948.")
        self.assertIsNone(self.confirmar(decreto("DECRETO Nº 25.037, DE 3 DE JUNHO DE 1951.", fecho="Rio de Janeiro, 3 de junho de 1951.")))

    def test_epigrafe_com_defeito_de_grafia(self):
        for epigrafe in ("DECRETO. N. 25.037 – DE 2 DE JUNHO DE 1948", "EDECRETO nº 25 037, ded 2 de junho de 1948.", "DECRETO Nº 25.037, DE 2 DE JUNHO DF 1948",
                         "**DECRETO N. DE 25.037 - DE 2 DE JUNHO DE 1948**", "Copia – Decreto n. 25.037 – de 2 de junho de 1948", "**N. 25.037 – DE 2 DE JUNHO DE 1948**"):
            with self.subTest(epigrafe):
                self.assertEqual(self.confirmar(decreto(epigrafe))["sinais"], {"numero": True, "epigrafe": True, "fecho": True, "ementa": 1.0})

    def test_letra_do_numero(self):
        self.assertEqual([ie.com_ponto(n) for n in ("1", "999", "1234-A", "25037", "100000")], ["1", "999", "1.234-A", "25.037", "100.000"])
        self.assertEqual(ie.epigrafe('DECRETO Nº 41.352 “A”, DE 22 DE ABRIL DE 1957.')[0], "41352-A")
        self.assertIsNone(self.confirmar(decreto('DECRETO Nº 25.037 “A”, DE 2 DE JUNHO DE 1948.'), outras=[EMENTA]))

    def test_sem_fecho_ou_sem_assinatura_o_texto_pode_estar_cortado(self):
        self.assertIsNone(self.confirmar(decreto(fim="")))
        self.assertIsNotNone(self.confirmar(decreto(fecho="")))  # a assinatura do Presidente mostra que o texto chegou ao fim
        self.assertIsNone(self.confirmar(decreto(fecho="", fim="Pedro Paulo")))
        for fecho in ("Rio de Janceiro, 2 de junho de 1948, 127º da Independencia.", "Assim o tenha entendido. Palacio do Rio de Janeiro em 2 de Junho de 1948, 68º do Imperio.",
                      "Rio do Janeiro, 2 de junho de 1948, 127º da Independencia.", "Rio e Janeiro, 2 de junho de 1948.", "Rio de Janeiro, de junho de 1948, 127º da Independencia.",
                      "Palacio do Governo Provisorio da Republica dos Estados Unidos do Brazil, 2 de junho de 1948, 3º da Republica."):
            with self.subTest(fecho):
                self.assertIsNotNone(self.confirmar(decreto(fecho=fecho)))

    def test_decreto_que_nao_chegou_a_ser_publicado(self):
        texto = "DECRETO Nº 25.037, DE 2 DE JUNHO DE 1948.\n\n" + EMENTA.capitalize() + "\n\nAinda não foi publicado no *D. O*., por falta de pagamento.\n"
        self.assertEqual(self.confirmar(texto)["observacao"], ie.SEM_PUBLICACAO)
        self.assertIsNone(self.confirmar(texto.replace("25.037", "25.307")))

    def test_outro_decreto_e_decreto_lei_ficam_retidos(self):
        self.assertIsNone(self.confirmar(decreto(ementa="Aprova os projetos e os orçamentos para a construção de esplanadas, estações e casas de empregados.")))
        self.assertIsNone(self.confirmar(decreto("DECRETO-LEI N. 25.037 – DE 2 DE JUNHO DE 1948")))
        self.assertIsNone(self.confirmar(decreto(ementa="")))


if __name__ == "__main__":
    unittest.main()
