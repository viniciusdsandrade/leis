"""Recorte do carimbo da assinatura digital e do rodapé da autenticação; não usa o pdftotext."""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdf_com_carimbo as p  # noqa: E402

ATO = [(90, 100, 160, 110, "DECRETO"), (165, 100, 250, 110, "LEGISLATIVO"), (255, 100, 270, 110, "Nº"), (275, 100, 310, 110, "64/2024"),
       (90, 130, 110, 140, "Art."), (115, 130, 125, 140, "1º"), (130, 130, 500, 140, "Concede")]
CARIMBO = [(572, 757, 578, 782, "Assinado"), (572, 723, 578, 755, "digitalmente"), (572, 700, 578, 720, "por"),
           (579, 700, 585, 780, "FULANA:12345678901"), (579, 660, 585, 690, "Data:"), (586, 700, 592, 780, "04/09/2024")]
CODIGO = "3300350038003000340033003A00540052004100"


def rodape(texto):
    return [(100 + 4 * k, 739, 103 + 4 * k, 745, w) for k, w in enumerate(texto.split())]


AUTENTICAR = (f"Autenticar documento em https://www3.al.es.gov.br/autenticidade com o identificador {CODIGO}, Documento assinado "
              "digitalmente conforme ")
RODAPE = rodape(AUTENTICAR + p.FUNDAMENTOS[0])
NUMERACAO = [(80, 729, 135, 743, "DECRETO"), (138, 729, 209, 743, "LEGISLATIVO"), (483, 729, 517, 743, "Página"), (520, 729, 526, 743, "1")]


class Recorte(unittest.TestCase):
    def test_pagina_sem_carimbo_fica_inteira(self):
        self.assertEqual(p.recorte(612.0, 792.0, ATO), ((613.0, 793.0), [w for *_, w in ATO]))

    def test_tira_a_margem_a_autenticacao_e_o_rodape_da_pagina(self):
        (x, y), ficam = p.recorte(612.0, 792.0, ATO + CARIMBO + RODAPE + NUMERACAO)
        self.assertEqual((x, y), (571, 728))
        self.assertEqual(ficam, [w for *_, w in ATO])

    def test_variacoes_do_rodape(self):
        for texto in [AUTENTICAR + f for f in p.FUNDAMENTOS] + [AUTENTICAR.replace("Documento", CODIGO + ", Documento") + p.FUNDAMENTOS[1]]:
            (_, y), ficam = p.recorte(612.0, 792.0, ATO + rodape(texto) + NUMERACAO + [(220, 729, 260, 743, "PDL70/2024")])
            self.assertEqual((y, ficam), (728, [w for *_, w in ATO]))
        with self.assertRaisesRegex(ValueError, "rodapé"):
            p.recorte(612.0, 792.0, ATO + rodape(AUTENTICAR))  # sem o fundamento legal
        with self.assertRaisesRegex(ValueError, "rodapé"):
            p.recorte(612.0, 792.0, ATO + rodape(AUTENTICAR + p.FUNDAMENTOS[0] + " CEP. 29050-950 – Vitória ES"))

    def test_palavra_do_ato_na_faixa_do_carimbo(self):
        with self.assertRaisesRegex(ValueError, "na faixa do carimbo"):
            p.recorte(612.0, 792.0, ATO + CARIMBO + [(540, 300, 580, 310, "fim")])

    def test_margem_que_nao_e_carimbo(self):
        with self.assertRaisesRegex(ValueError, "não é carimbo"):
            p.recorte(612.0, 792.0, ATO + [(572, 700, 578, 780, "revogado")])

    def test_rodape_com_texto_do_ato(self):
        with self.assertRaisesRegex(ValueError, "rodapé"):
            p.recorte(612.0, 792.0, ATO + RODAPE + [(90, 730, 160, 742, "Parágrafo")])


class Transcricao(unittest.TestCase):
    def ler(self, palavras, texto):
        bbox = '<page width="612.0" height="792.0">' + "".join(
            f'<word xMin="{a}" yMin="{b}" xMax="{c}" yMax="{d}">{w}</word>' for a, b, c, d, w in palavras) + "</page>"
        with mock.patch.object(p, "pdftotext", side_effect=lambda *a: bbox if a[0] == "-bbox" else texto):
            return p.texto_sem_carimbo(b"%PDF-1.5")

    def test_avisa_que_o_carimbo_ficou_de_fora(self):
        ato = [(90, 100 + 12 * k, 300, 110 + 12 * k, f"palavra{k}") for k in range(20)]
        texto = "\n".join(w for *_, w in ato) + "\n\f"
        md, puro = self.ler(ato + CARIMBO, texto)
        self.assertIn("carimbo da assinatura digital", md)
        self.assertNotIn("FULANA", md)
        self.assertIn("palavra19", puro)
        self.assertNotIn("carimbo", self.ler(ato, texto)[0])

    def test_nada_se_le_quando_o_recorte_perde_texto(self):
        with self.assertRaisesRegex(ValueError, "perde texto"):
            self.ler(ATO + CARIMBO, "DECRETO LEGISLATIVO\f")


if __name__ == "__main__":
    unittest.main()
