"""ordinais_do_ocr.py: o "Art. 28" que é o art. 2º, provado pela sequência."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ordinais_do_ocr as o  # noqa: E402

AVISO = "> Texto obtido por OCR; pode conter erros.\n\n"


def norma(corpo, aviso=AVISO, arquivo="https://x.gov.br/a.pdf"):
    miolo = aviso + corpo
    return f'---\ntitulo: "T"\narquivo: "{arquivo}"\nsha256_texto: "{hashlib.sha256(miolo.encode()).hexdigest()}"\n---\n# T\n\n{miolo}\n'


class Sequencia(unittest.TestCase):
    def test_numeros(self):
        for numeros, certos in (([18, 28, 38], {0: 1, 1: 2, 2: 3}), ([1, 28, 3, 4], {1: 2}), ([8, 98, 10], {1: 9}), ([10, 2, 3], {0: 1}), ([10, 20, 10, 20], {0: 1, 1: 2, 2: 1, 3: 2}), ([19, 29, 30, 49], {0: 1, 1: 2, 2: 3, 3: 4}), ([5, 68, 72, 8], {1: 6, 2: 7}),
                                ([10, 11, 12], {}), ([9, 10, 11], {}), ([1, 2, 29, 30, 3], {}), ([1, 29, 49], {}), ([10], {}), ([19, 19], {})):
            self.assertEqual(o.certos(numeros), certos, numeros)
        self.assertEqual(o.certos([1, 2, 3, 45], fecha=False), {})

    def test_so_o_rotulo_do_comeco_da_linha(self):
        corpo = "**Art. 18** Fica, nos termos do art. 28 da Lei.\n\n“Art. 38 Citado.”\n\n**Art. 28** - Esta Lei entra em vigor.\n"
        self.assertEqual(o.corrigir(corpo)[0], "**Art. 1º** Fica, nos termos do art. 28 da Lei.\n\n“Art. 38 Citado.”\n\n**Art. 2º** - Esta Lei entra em vigor.\n")

    def test_o_ordinal_lido_como_letra(self):
        self.assertEqual(o.corrigir("Art. 1Q - Fica.\n\nArt. 28 - Fica.\n\nArt. 3? - Esta Lei.\n"), ("Art. 1º - Fica.\n\nArt. 2º - Fica.\n\nArt. 3? - Esta Lei.\n", 2))

    def test_paragrafos_de_cada_artigo(self):
        corpo = "Art. 1º Fica.\n\n**§ 19** Um, do § 29.\n\n§ 29 - Dois.\n\nArt. 2º Fica.\n\n§ 10 Um.\n\n§ 2º Dois.\n\nArt. 3º O § 12 da Lei:\n\n§ 12 Doze.\n"
        certo = "Art. 1º Fica.\n\n**§ 1º** Um, do § 29.\n\n§ 2º - Dois.\n\nArt. 2º Fica.\n\n§ 1º Um.\n\n§ 2º Dois.\n\nArt. 3º O § 12 da Lei:\n\n§ 12 Doze.\n"
        self.assertEqual(o.corrigir(corpo), (certo, 3))

    def test_o_ultimo_artigo_precisa_ter_cara_de_fecho(self):
        citado = "Art. 1º A lei muda.\n\nArt. 2º O art. 35 fica assim:\n\nArt. 35 O servidor terá férias.\n"
        self.assertEqual(o.corrigir(citado), (citado, 0))


class Arquivo(unittest.TestCase):
    def test_o_sha_do_texto_acompanha(self):
        novo, quantos = o.refazer(norma("Art. 18 Fica.\n\nArt. 28 Esta Lei entra em vigor."))
        self.assertEqual(quantos, 2)
        cabecalho, corpo = novo.split("\n---\n# T\n\n")
        self.assertIn(hashlib.sha256(corpo[:-1].encode()).hexdigest(), cabecalho)

    def test_sem_aviso_so_o_pdf_com_o_defeito_repetido(self):
        corpo = "Art. 18 Fica.\n\nArt. 28 Esta Lei entra em vigor."
        self.assertIn(o.AVISO_CAMADA_DE_OCR + "Art. 1º Fica.", o.refazer(norma(corpo, aviso=""))[0])
        for igual in (norma(corpo, aviso="", arquivo="https://x.gov.br/a.html"), norma("Art. 18 Fica.\n\nArt. 2º Esta Lei.", aviso="")):
            self.assertEqual(o.refazer(igual), (igual, 0))


if __name__ == "__main__":
    unittest.main()
