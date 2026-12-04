"""comum.executar: a falha que já está no _falhas.jsonl, de uma coleta anterior, não se repete nele."""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum  # noqa: E402


class Falhas(unittest.TestCase):
    def test_coleta_repetida_nao_repete_a_falha(self):
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(comum, "RAIZ_ESTADUAIS", raiz), mock.patch("builtins.print"):
            def processar(it):
                return ("sem_texto", {"id": it, "motivo": "sem texto"}) if it % 2 else ("ok", None)
            comum.executar("XX", [1, 2, 3], processar, workers=1)
            comum.executar("XX", [1, 2, 3, 5], processar, workers=1)
            with open(os.path.join(raiz, "XX", "_falhas.jsonl"), encoding="utf-8") as f:
                linhas = f.read().splitlines()
        self.assertEqual(sorted(linhas), sorted(['{"id": 1, "motivo": "sem texto", "status": "sem_texto"}',
                                                 '{"id": 3, "motivo": "sem texto", "status": "sem_texto"}',
                                                 '{"id": 5, "motivo": "sem texto", "status": "sem_texto"}']))


if __name__ == "__main__":
    unittest.main()
