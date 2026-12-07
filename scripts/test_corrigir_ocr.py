"""corrigir_ocr.corrigir_titulos: o "º" que o OCR lê como 0, 2 ou 9 nos títulos de artigo, conferido no documento
inteiro. Os casos vêm da camada de OCR dos decretos escaneados de Sergipe no LegisOn."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corrigir_ocr import corrigir_titulos  # noqa: E402


def decreto(*titulos, preambulo="O GOVERNADOR DO ESTADO DE SERGIPE, no uso das atribuições,\n          D E C R E T A :\n"):
    """Um decreto com um título de artigo por linha, recuado como no texto do pdftotext -layout."""
    return preambulo + "".join(f"          {t} - Texto do artigo, com o art. 5º da Lei nº 1.234 no meio.\n" for t in titulos)


def titulos_de(texto):
    return [linha.split(" - ")[0].strip() for linha in texto.splitlines() if linha.strip().lower().startswith("art")]


class TitulosTests(unittest.TestCase):
    def test_documento_legitimo_de_1_a_30_nao_muda(self):
        legitimo = decreto(*[f"Art. {k}º" for k in range(1, 10)], *[f"Art. {k}" for k in range(10, 31)])
        self.assertEqual(corrigir_titulos(legitimo), (legitimo, 0))

    def test_1985_o_ordinal_lido_como_2(self):
        texto, n = corrigir_titulos(decreto("Art. 12", "Art. 22", "Art. 32", "Art. 42"))
        self.assertEqual((titulos_de(texto), n), (["Art. 1º", "Art. 2º", "Art. 3º", "Art. 4º"], 4))

    def test_1989_o_ordinal_lido_como_2_e_como_0(self):
        texto, n = corrigir_titulos(decreto("Art. 12", "Art. 20", "Art. 30"))
        self.assertEqual((titulos_de(texto), n), (["Art. 1º", "Art. 2º", "Art. 3º"], 3))

    def test_2011_sem_espaco_e_com_o_ordinal_lido_de_jeitos_diferentes(self):
        texto, n = corrigir_titulos(decreto("Art.10", "Art.2°", "Art.3o"))
        self.assertEqual((titulos_de(texto), n), (["Art.1º", "Art.2°", "Art.3o"], 1))  # só o 10 era o 1º

    def test_1991_o_primeiro_ilegivel_e_o_ordinal_lido_como_9(self):
        texto, n = corrigir_titulos(decreto("Art. lé", "Art. 29", "Art. 39", "Art. 49"))
        self.assertEqual((titulos_de(texto), n), (["Art. 1º", "Art. 2º", "Art. 3º", "Art. 4º"], 4))

    def test_do_10_em_diante_o_numero_fica(self):
        lidos = [f"Art. {k}2" for k in range(1, 10)] + ["Art. 10", "Art. 11", "Art. 12"]
        texto, n = corrigir_titulos(decreto(*lidos))
        self.assertEqual(n, 9)
        self.assertEqual(titulos_de(texto), [f"Art. {k}º" for k in range(1, 10)] + ["Art. 10", "Art. 11", "Art. 12"])

    def test_titulo_fora_da_sequencia_deixa_o_texto_como_esta(self):
        for titulos in (["Art. 12", "Art. 22", "Art. 33"],          # 33 não é o 3º
                        ["Art. 12", "Art. 32"],                      # pula o 2º
                        ["Art. 12", "Art. 1º", "Art. 2º"],           # a citação no começo da linha antes do 1º
                        ["Art. 19", "Art. 29", "Art. 1º", "Art. 2º"],  # o regulamento anexo recomeça no 1º
                        ["Art. 12", "Art. lé", "Art. 32"],           # só o primeiro pode estar ilegível
                        ["Art. das", "Art. 22"],                     # e o ilegível tem de parecer um 1
                        ["Art. 12"],                                 # um título só não confirma nada
                        ["Art. 9º", "Art. 10"],                      # não começa no 1º
                        [f"Art. {k}2" for k in range(1, 11)]):       # do 10 em diante não há º: 102 não é o 10
            with self.subTest(titulos=titulos):
                original = decreto(*titulos)
                self.assertEqual(corrigir_titulos(original), (original, 0))

    def test_citacao_no_meio_da_linha_nao_e_titulo(self):
        texto, n = corrigir_titulos(decreto("Art. 12", "Art. 22", preambulo="nos termos do Art. 84 da Constituição,\n"))
        self.assertEqual(n, 2)
        self.assertIn("nos termos do Art. 84 da Constituição", texto)

    def test_titulo_depois_da_quebra_de_pagina(self):
        texto, n = corrigir_titulos("          Art. 12 - Fica aberto.\n\f          Art. 22 - Revogam-se.\n")
        self.assertEqual((texto, n), ("          Art. 1º - Fica aberto.\n\f          Art. 2º - Revogam-se.\n", 2))


if __name__ == "__main__":
    unittest.main()
