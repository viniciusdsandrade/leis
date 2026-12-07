"""O .doc do Word que html_do_doc_word retém antes do textutil (comum.motivo_retencao_word): com comentários de
revisão, que o textutil põe no texto, ou com notas de rodapé ou de fim no Word 6 ou 95, que ele não traz."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (DocWordRetido, documento_para_md, extrair_texto, html_do_doc_word,  # noqa: E402
                   motivo_retencao_word)
from test_comum_campos_word import cfb, doc_word, textutil  # noqa: E402

# posições, no FIB, do tamanho das notas de rodapé, dos comentários e das notas de fim
NOTAS_97, COMENTARIOS_97, NOTAS_DE_FIM_97 = 0x50, 0x5C, 0x60
NOTAS_6, COMENTARIOS_6, NOTAS_DE_FIM_6 = 0x38, 0x44, 0x48
WORD_6 = 0x0068  # o nFib do Word 95, o do .doc do Código Tributário de Porto Alegre
ASSINATURA_6 = {0: WORD_6 << 16 | 0xA5DC}  # wIdent e nFib do FIB desse .doc
TEXTO = ("Art. 1º Esta Lei entra em vigor.\r", True)
HTML, TXT = "<p>Art. 1º Esta Lei entra em vigor.</p>", "Art. 1º Esta Lei entra em vigor.\n"


class MotivoRetencaoWordTest(unittest.TestCase):
    def test_comentarios_retem_o_word_97_e_o_word_6(self):
        for nfib, contagens in ((0x00C1, {COMENTARIOS_97: 1949}), (WORD_6, {**ASSINATURA_6, COMENTARIOS_6: 1949}),
                                (WORD_6, {COMENTARIOS_6: 1949})):
            with self.subTest(contagens=contagens):
                motivo = motivo_retencao_word(doc_word(TEXTO, nfib=nfib, contagens=contagens))
                self.assertEqual(motivo, "comentários de revisão do Word, que o textutil põe no texto; conferir o "
                                         "documento")

    def test_notas_retem_so_o_word_6(self):
        for posicao in (NOTAS_6, NOTAS_DE_FIM_6):
            with self.subTest(posicao=hex(posicao)):
                motivo = motivo_retencao_word(doc_word(TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, posicao: 5568}))
                self.assertEqual(motivo, "notas de rodapé ou de fim do Word 6 ou 95, que o textutil não traz; "
                                         "conferir o documento")
        # do Word 97 em diante, o textutil traz as notas
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={NOTAS_97: 5568, NOTAS_DE_FIM_97: 30})))

    def test_cada_versao_le_o_tamanho_no_seu_lugar(self):
        # no Word 97, 0x44 e 0x48 são lProductCreated e lProductRevised
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={COMENTARIOS_6: 7, NOTAS_DE_FIM_6: 7})))
        # no Word 6, 0x5C e 0x60 vêm depois do ccpHdrTxbx e já não são tamanhos de parte do documento
        self.assertIsNone(motivo_retencao_word(doc_word(
            TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, COMENTARIOS_97: 7, NOTAS_DE_FIM_97: 7})))
        # o nFib 0xC1 já é do Word 97
        self.assertIsNotNone(motivo_retencao_word(doc_word(TEXTO, nfib=0x00C1, contagens={COMENTARIOS_97: 1})))
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, nfib=0x00C1, contagens={NOTAS_97: 1})))

    def test_documento_sem_comentarios_nem_notas_passa(self):
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO)))
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, nfib=WORD_6, contagens=ASSINATURA_6)))

    def test_o_que_nao_e_word_passa(self):
        self.assertIsNone(motivo_retencao_word(cfb({"Workbook": b"\x09\x08" * 3000})))
        self.assertIsNone(motivo_retencao_word(b"%PDF-1.4"))
        # assinatura que não é a do Word 6 em diante (0xA59B é a do Word 2)
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={0: 0x00C1A59B, COMENTARIOS_97: 1949})))
        # FIB curto demais para ter as contagens
        self.assertIsNone(motivo_retencao_word(cfb({"WordDocument": b"\xec\xa5\xc1\x00".ljust(0x63, b"\0")})))


class HtmlDoDocWordTest(unittest.TestCase):
    def converter(self, bruto):
        """((html, motivo), vezes que o textutil rodou)"""
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "a.doc")
            with open(src, "wb") as f:
                f.write(bruto)
            with mock.patch("comum.subprocess.run", side_effect=textutil(HTML, TXT)) as run:
                return html_do_doc_word(src), run.call_count

    def test_comentarios_retem_antes_do_textutil(self):
        bruto = doc_word(TEXTO, contagens={COMENTARIOS_97: 1949})
        (html, motivo), vezes = self.converter(bruto)
        self.assertEqual((html, vezes), (None, 0))
        self.assertIn("comentários de revisão do Word", motivo)
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(HTML, TXT)):
            with self.assertRaises(DocWordRetido):
                extrair_texto(bruto, "https://exemplo.leg.br/a.doc")
            corpo, motivo = documento_para_md(bruto, "https://exemplo.leg.br/a.doc")
        self.assertIsNone(corpo)
        self.assertIn("comentários de revisão do Word", motivo)

    def test_notas_do_word_6_retem_antes_do_textutil(self):
        (html, motivo), vezes = self.converter(doc_word(TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, NOTAS_6: 5568}))
        self.assertEqual((html, vezes), (None, 0))
        self.assertIn("Word 6 ou 95", motivo)

    def test_notas_do_word_97_e_word_6_sem_notas_passam(self):
        for bruto in (doc_word(TEXTO, contagens={NOTAS_97: 120}), doc_word(TEXTO, nfib=WORD_6, contagens=ASSINATURA_6)):
            with self.subTest():
                (html, motivo), vezes = self.converter(bruto)
                self.assertEqual((html, motivo, vezes), (HTML, None, 2))


if __name__ == "__main__":
    unittest.main()
