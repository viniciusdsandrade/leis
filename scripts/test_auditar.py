"""A auditoria barra o texto ilegível que não esteja registrado como pendência de integralidade, e o registro que não
acompanha o documento."""
import contextlib
import datetime as dt
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import auditar
from pendencias_integralidade import fatia

CABECALHO = ('---\ntitulo: "Lei 1"\nuf: "PI"\ntipo: "Lei"\nnumero: "1"\ndata: 2020-01-02\nversao_texto: "original"\n'
             'fonte: "https://exemplo.gov.br/1"\nbaixado_em: 2026-12-03\n---\n# Lei 1\n\n')
HOJE = dt.date(2026, 12, 3)


class TextoIlegivelTest(unittest.TestCase):
    def erros(self, corpo):
        return auditar.validar(CABECALHO + corpo, "estaduais/PI/leis/lei-1.md", HOJE)

    def test_texto_legivel_passa(self):
        self.assertEqual(self.erros("Art. 1º Fica\taberto.\n\n\x0cArt. 2º Vigência.\n" * 30), ([], []))

    def test_hash_do_texto_acompanha_o_corpo(self):
        corpo = "Art. 1º Fica aberto o crédito.\n"
        certo = CABECALHO.replace("\n---\n# ", f'\nsha256_texto: "{hashlib.sha256(corpo.encode()).hexdigest()}"\n---\n# ')
        self.assertEqual(auditar.validar(certo + corpo, "estaduais/PI/leis/lei-1.md", HOJE)[0], [])
        self.assertEqual(auditar.validar(certo + corpo + "Art. 2º\n", "estaduais/PI/leis/lei-1.md", HOJE)[0], [auditar.HASH_DE_OUTRO_TEXTO])

    def test_poucos_caracteres_so_avisam(self):
        erros, avisos = self.erros("Art. 1º jus\x02tificado " * 19)
        self.assertEqual((erros, avisos), ([], ["caractere de controle, de uso privado ou U+FFFD"]))

    def test_glifo_sem_letra_e_acento_perdido_sao_erro(self):
        self.assertEqual(self.erros("\x03&$03,1$6 " * 20)[0], [auditar.ILEGIVEL])
        self.assertEqual(self.erros("Constitui��o " * 10)[0], [auditar.ILEGIVEL])

    def test_letra_na_area_de_uso_privado_e_erro(self):
        self.assertEqual(self.erros("\uf041\uf06e\uf06f " * 10)[0], [auditar.ILEGIVEL])

    def test_so_o_documento_registrado_passa(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "estaduais/PI").mkdir(parents=True)
            (raiz / "estaduais/PI/lei-1.md").write_text(CABECALHO + "\x03\x04 " * 20 + "\n", encoding="utf-8")
            registro = raiz / fatia("estaduais/PI/lei-1.md")
            registro.parent.mkdir(parents=True)
            sha = hashlib.sha256((raiz / "estaduais/PI/lei-1.md").read_bytes()).hexdigest()
            for registrado, saida in ((False, 1), (True, 0)):
                item = {"path": "estaduais/PI/lei-1.md", "sha256_md": sha, "motivo": "ilegível", "evidencia": {"fonte": "x"}}
                registro.write_text(json.dumps({"pendentes": [item] if registrado else []}), encoding="utf-8")
                tela = io.StringIO()
                with mock.patch.object(auditar, "RAIZ", raiz), mock.patch.object(sys, "argv", ["auditar.py", "estaduais"]), \
                        contextlib.redirect_stdout(tela):
                    self.assertEqual(auditar.main(), saida)
                self.assertIn("ilegível", tela.getvalue())



class RegistroAcompanhaTest(unittest.TestCase):
    """O documento do registro de pendências que o lote muda, renomeia ou remove leva o registro junto."""

    def auditar(self, raiz, *args):
        tela = io.StringIO()
        with mock.patch.object(auditar, "RAIZ", raiz), mock.patch.object(sys, "argv", ["auditar.py", *args]), \
                contextlib.redirect_stdout(tela):
            return auditar.main(), json.loads(tela.getvalue())["erros"]

    def registrar(self, raiz, caminho, sha):
        item = {"path": caminho, "sha256_md": sha, "motivo": "anexo sem transcrição", "evidencia": {"fonte": "x"}}
        registro = raiz / fatia(caminho)
        registro.parent.mkdir(parents=True, exist_ok=True)
        registro.write_text(json.dumps({"pendentes": [item]}), encoding="utf-8")

    def test_hash_de_outra_versao(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "estaduais/PI").mkdir(parents=True)
            (raiz / "scripts/dados").mkdir(parents=True)
            doc = raiz / "estaduais/PI/lei-1.md"
            doc.write_text(CABECALHO + "Art. 1º Fica criado.\n", encoding="utf-8")
            self.registrar(raiz, "estaduais/PI/lei-1.md", "0" * 64)
            self.assertEqual(self.auditar(raiz, "estaduais"), (1, {auditar.OUTRA_VERSAO: 1}))
            self.registrar(raiz, "estaduais/PI/lei-1.md", hashlib.sha256(doc.read_bytes()).hexdigest())
            self.assertEqual(self.auditar(raiz, "estaduais"), (0, {}))
            doc.unlink()
            (raiz / "estaduais/PI/lei-2.md").write_text(CABECALHO + "Art. 1º Fica criado.\n", encoding="utf-8")
            self.assertEqual(self.auditar(raiz, "estaduais"), (1, {auditar.FORA_DO_LUGAR: 1}))

    def test_lote_que_renomeia_documento_do_registro(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=raiz, check=True,
                                            stdout=subprocess.DEVNULL)
            git("init", "-q")
            (raiz / "estaduais/PI/2019").mkdir(parents=True)
            (raiz / "scripts/dados").mkdir(parents=True)
            velho = raiz / "estaduais/PI/2019/lei-1.md"
            velho.write_text(CABECALHO + "Art. 1º Fica criado.\n", encoding="utf-8")
            self.registrar(raiz, "estaduais/PI/2019/lei-1.md", hashlib.sha256(velho.read_bytes()).hexdigest())
            git("add", ".")
            git("commit", "-q", "-m", "base")
            (raiz / "estaduais/PI/2020").mkdir()
            git("mv", "estaduais/PI/2019/lei-1.md", "estaduais/PI/2020/lei-1.md")  # a data conferida muda o ano
            self.assertEqual(self.auditar(raiz, "--staged"), (1, {auditar.FORA_DO_LUGAR: 1}))
            novo = raiz / "estaduais/PI/2020/lei-1.md"
            self.registrar(raiz, "estaduais/PI/2020/lei-1.md", hashlib.sha256(novo.read_bytes()).hexdigest())
            git("add", fatia("estaduais/PI/2020/lei-1.md"))
            self.assertEqual(self.auditar(raiz, "--staged"), (0, {}))


if __name__ == "__main__":
    unittest.main()
