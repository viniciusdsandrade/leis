"""comum.comando_textutil: no macOS o textutil roda num sandbox que só nega a conexão com o WindowServer. Cada processo
que conecta deixa uma porta Mach presa no WindowServer até o logout, e com 305.834 portas o macOS derruba a sessão."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from comum import comando_textutil

MACOS = os.path.exists("/usr/bin/sandbox-exec") and os.path.exists("/usr/bin/textutil")
RTF = rb"{\rtf1\ansi{\fonttbl\f0 Helvetica;}\f0 Art. 1\u186  Fica institu\u237 do o programa.\par}"


class ComandoTextutilTest(unittest.TestCase):
    def test_no_macos_nega_so_a_conexao_com_o_windowserver(self):
        with mock.patch("comum.os.path.exists", return_value=True):
            comando = comando_textutil("-convert", "html", "-stdout", "a.doc")
        self.assertEqual(comando[:2], ["/usr/bin/sandbox-exec", "-p"])
        self.assertEqual(comando[2], '(version 1)(allow default)'
                                     '(deny mach-lookup (global-name "com.apple.windowserver.active"))')
        self.assertEqual(comando[3:], ["/usr/bin/textutil", "-convert", "html", "-stdout", "a.doc"])

    def test_sem_sandbox_exec_chama_o_textutil_do_path(self):
        with mock.patch("comum.os.path.exists", return_value=False):
            self.assertEqual(comando_textutil("-convert", "txt", "-stdout", "a.doc"),
                             ["textutil", "-convert", "txt", "-stdout", "a.doc"])

    @unittest.skipUnless(MACOS, "só no macOS")
    def test_a_saida_e_a_do_textutil_sem_sandbox(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "a.rtf"
            src.write_bytes(RTF)
            for formato in ("html", "txt"):
                direto = subprocess.run(["/usr/bin/textutil", "-convert", formato, "-stdout", str(src)],
                                        capture_output=True, timeout=60)
                no_sandbox = subprocess.run(comando_textutil("-convert", formato, "-stdout", str(src)),
                                            capture_output=True, timeout=60)
                self.assertEqual(no_sandbox.returncode, 0)
                self.assertEqual(no_sandbox.stdout, direto.stdout)
                self.assertEqual(no_sandbox.stderr, b"")


if __name__ == "__main__":
    unittest.main()
