"""A auditoria barra o texto ilegível que não esteja registrado como pendência de integralidade."""
import contextlib
import datetime as dt
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

import auditar

CABECALHO = ('---\ntitulo: "Lei 1"\nuf: "PI"\ntipo: "Lei"\nnumero: "1"\ndata: 2020-01-02\nversao_texto: "original"\n'
             'fonte: "https://exemplo.gov.br/1"\nbaixado_em: 2026-12-03\n---\n# Lei 1\n\n')
HOJE = dt.date(2026, 12, 3)


class TextoIlegivelTest(unittest.TestCase):
    def erros(self, corpo):
        return auditar.validar(CABECALHO + corpo, "estaduais/PI/leis/lei-1.md", HOJE)

    def test_texto_legivel_passa(self):
        self.assertEqual(self.erros("Art. 1º Fica\taberto.\n\n\x0cArt. 2º Vigência.\n" * 30), ([], []))

    def test_poucos_caracteres_so_avisam(self):
        erros, avisos = self.erros("Art. 1º jus\x02tificado " * 19)
        self.assertEqual((erros, avisos), ([], ["caractere de controle ou U+FFFD"]))

    def test_glifo_sem_letra_e_acento_perdido_sao_erro(self):
        self.assertEqual(self.erros("\x03&$03,1$6 " * 20)[0], [auditar.ILEGIVEL])
        self.assertEqual(self.erros("Constitui��o " * 10)[0], [auditar.ILEGIVEL])

    def test_so_o_documento_registrado_passa(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "estaduais/PI").mkdir(parents=True)
            (raiz / "estaduais/PI/lei-1.md").write_text(CABECALHO + "\x03\x04 " * 20 + "\n", encoding="utf-8")
            (raiz / "scripts/dados").mkdir(parents=True)
            registro = raiz / "scripts/dados/pendencias-integralidade-publicadas.json"
            for registrado, saida in ((False, 1), (True, 0)):
                item = {"path": "estaduais/PI/lei-1.md", "sha256_md": "0" * 64, "motivo": "ilegível", "evidencia": {"fonte": "x"}}
                registro.write_text(json.dumps({"pendentes": [item] if registrado else []}), encoding="utf-8")
                tela = io.StringIO()
                with mock.patch.object(auditar, "RAIZ", raiz), mock.patch.object(sys, "argv", ["auditar.py", "estaduais"]), \
                        contextlib.redirect_stdout(tela):
                    self.assertEqual(auditar.main(), saida)
                self.assertIn("ilegível", tela.getvalue())


if __name__ == "__main__":
    unittest.main()
