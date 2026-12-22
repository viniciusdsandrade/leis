"""Testes da linha de PDF com as letras separadas por espaço (letras_espacadas.py)."""
import unittest
from unittest import mock

import comum
import letras_espacadas as le

LAYOUT = """PREFEITURA MUNICIPAL DO NATAL
   Dis p õe s obr e a Se ma na Mu ni ci pa l d e In c e nti vo a Le itu r a e d á o utr as pr ov id ê nc ias .
Art. 2º - Esta Lei entra em vigor na data de sua publicação."""
CRU = """PREFEITURA MUNICIPAL DO NATAL
Dispõe sobre a Semana Municipal de Incentivo a Leitura e dá outras providências.
Art. 2º - Esta Lei entra em vigor na data de sua publicação."""


class LetrasEspacadas(unittest.TestCase):
    def test_troca_so_a_linha_espacada_e_mantem_o_recuo(self):
        self.assertEqual(le.corrigir(LAYOUT, CRU), LAYOUT.replace(
            LAYOUT.split("\n")[1], "   Dispõe sobre a Semana Municipal de Incentivo a Leitura e dá outras providências."))

    def test_le_o_trecho_que_a_leitura_crua_parte_em_duas_linhas(self):
        self.assertEqual(le.corrigir("Faç o s ab er q u e a C âm ar a Mu n ic ip a l a pr ov o u", "Faço saber que a\nCâmara Municipal aprovou"),
                         "Faço saber que a Câmara Municipal aprovou")

    def test_texto_comum_nao_e_espacado(self):
        for linha in ("LEI Nº 6758, DE 05 DE JANEIRO DE 2018", "Art. 1º - O Art. 4º da Lei nº 5.040, de 1998, e o § 2º do art. 9º",
                      "a ser de uso e gozo de um ou de outro", "I - a de que trata o inciso II do art. 3º"):
            self.assertFalse(le.espacada(linha), linha)

    def test_fica_a_linha_que_a_leitura_crua_nao_melhora(self):
        # siglas e medidas têm pedaços curtos de verdade, e a leitura crua às vezes cola o que o -layout separa
        for linha, cru in (("B - DESPESA POR ÓRGÃOS Em R$ 1,00", "B - DESPESA POR ÓRGÃOSEm R$ 1,00"),
                           ("Dis p õe s obr e a Se ma na", "outro texto"), ("NORTE - D i v e r s o s", "NORTE - D i v e r s o s")):
            self.assertEqual(le.corrigir(linha, cru), linha)

    def test_a_linha_com_poucos_pedacos_tambem_muda(self):
        for linha, certa in (("na data da sua publicação, revogadas as disposições em co n trár io .", "na data da sua publicação, revogadas as disposições em contrário."),
                             ("S al a d as S es s ões , e m N at a l, 0 3 d e n ov e m br o d e 20 0 5.", "Sala das Sessões, em Natal, 03 de novembro de 2005."),
                             ("Municipal e sua respect iva incorpor ação mediante o instituto", "Municipal e sua respectiva incorporação mediante o instituto"),
                             ("I I I - Tem p o d e ser v iço m ín im o d e 0 3 ( trê s) an o s n o n ív el 1", "III - Tempo de serviço mínimo de 03 (três) anos no nível 1")):
            self.assertEqual(le.corrigir(linha, certa + "\np) o Município tem 3 anos"), certa)

    def test_fica_a_linha_em_que_a_leitura_crua_cola_palavras(self):
        lote = "84 LOTE 13 QUADRA 16 LOTEAMENTO ALIANÇA - N R$ 49,21"
        for linha, cru in ((lote, "84 LOTE 13 QUADRA16 LOTEAMENTOALIANÇA - N R$ 49,21\nQUADRA 16\nLOTEAMENTO DA ALIANÇA"),
                           ("preferencialmente com pós-graduação em Gestão", "preferencialmentecompós-graduaçãoemGestão"),
                           ("Art. 2º - Esta Lei entra", "Art. 2º -Esta Leientra\nA Lei que entra em vigor")):
            self.assertEqual(le.corrigir(linha, cru), linha)

    def test_o_documento_fragmentado_sem_linha_espacada(self):
        ruim = ("Cria a Secretaria Especial dos Direit os\natribuições que me confere a Lei Or gâ nica d o Município\n"
                "Fica cr iada a Secretar ia E special do s D ireitos no âmbito d a administração cent ralizada\né o órgão c entra l d e formulação")
        certo = ("Cria a Secretaria Especial dos Direitos\natribuições que me confere a Lei Orgânica do Município\n"
                 "Fica criada a Secretaria Especial dos Direitos no âmbito da administração centralizada\né o órgão central de formulação")
        self.assertTrue(le.fragmentado(ruim))
        self.assertEqual(le.corrigir(ruim, certo), certo)
        self.assertFalse(le.fragmentado(certo))
        self.assertFalse(le.fragmentado("\n".join(f"{c}) multa de 10 kg ou 5 km por m, conforme a alínea {c} do art. 2º" for c in "bcdfghjk")))

    def test_a_segunda_linha_igual_e_procurada_adiante(self):
        linha = "A l ter a a L ei O r d in ár ia"
        self.assertEqual(le.corrigir(f"{linha}\n{linha}", "Altera a Lei Ordinária\nAltera a Lei Ordinária"), "Altera a Lei Ordinária\nAltera a Lei Ordinária")

    def test_o_conversor_so_pede_a_leitura_crua_quando_ha_linha_espacada(self):
        with mock.patch.object(comum.subprocess, "run", return_value=mock.Mock(stdout=CRU.encode())) as r:
            self.assertEqual(comum.com_os_espacos_certos(CRU, "a.pdf"), CRU)
            r.assert_not_called()
            self.assertIn("Dispõe sobre a Semana", comum.com_os_espacos_certos(LAYOUT, "a.pdf"))
            self.assertIn("-raw", r.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
