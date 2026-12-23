"""Regressões do aprendizado da grafia das ementas (aprender_grafia.py)."""
import gzip
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aprender_grafia  # noqa: E402
import catalogo_site  # noqa: E402


def registro(ementa, marcas=0):
    return ["Lei", ementa, "", "", "", marcas, ""]


class Aprender(unittest.TestCase):
    def tabela(self, registros):
        with tempfile.TemporaryDirectory() as pasta:
            cache, saida = os.path.join(pasta, "cache.jsonl.gz"), os.path.join(pasta, "grafia.tsv")
            with gzip.open(cache, "wt", encoding="utf-8") as f:
                f.write("versão\n" + "".join(f"{i}\t{json.dumps(r)}\n" for i, r in enumerate(registros)))
            with open(os.devnull, "w") as nulo, patch("sys.stderr", new=nulo):
                aprender_grafia.main(["--cache", cache, "--saida", saida])
            with patch.object(catalogo_site, "GRAFIA", saida):
                catalogo_site.grafia.cache_clear()
                self.addCleanup(catalogo_site.grafia.cache_clear)
                return catalogo_site.grafia()

    def test_a_grafia_mais_comum_e_a_de_cada_lugar(self):
        rio, corre = "Abre crédito %d ao Estado do Rio de Janeiro.", "Dispõe sobre a pesca %d no rio da cidade."
        letras, caixa = self.tabela([registro(m % i) for i in range(60) for m in (rio, corre)])
        self.assertEqual(letras["credito"][0], "crédito")
        self.assertEqual(caixa["crédito"][0], "crédito")
        self.assertEqual(caixa["janeiro"][0], "Janeiro")
        # "rio" se escreve dos dois jeitos: quem decide é a vizinha
        self.assertEqual((caixa["do rio"][0], caixa["no rio"][0]), ("Rio", "rio"))
        self.assertNotIn("do janeiro", caixa)

    def test_so_ensina_a_ementa_em_letras_normais(self):
        certa = [registro("Institui a festa %d da uva na cidade." % i) for i in range(10)]
        erradas = [registro("INSTITUI A FESTA %d DA MAÇÃ NA CIDADE." % i) for i in range(10)]
        erradas += [registro("Institui a Festa %d Da Pêra Na Cidade." % i) for i in range(10)]
        for marca in (catalogo_site.OCR, catalogo_site.INICIO_DO_TEXTO, catalogo_site.EM_MAIUSCULAS):
            erradas += [registro("Institui a festa %d do figo na cidade." % (100 * marca + i), marca) for i in range(10)]
        letras, caixa = self.tabela(certa + erradas)
        self.assertIn("uva", caixa)
        self.assertFalse({"maca", "pera"} & set(letras))
        self.assertFalse({"maçã", "pêra", "figo"} & set(caixa))


if __name__ == "__main__":
    unittest.main()
