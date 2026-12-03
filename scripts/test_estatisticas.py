"""Regressões da página de estatísticas."""
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estatisticas  # noqa: E402


class Esfera(unittest.TestCase):
    def test_o_municipal_nao_conta_como_uniao(self):
        self.assertEqual(estatisticas.esfera_de("municipais/SP/sao-paulo/decretos/2023/decreto-62203-2023.md"), "MUN")

    def test_estados_pela_uf_e_o_resto_na_uniao(self):
        self.assertEqual(estatisticas.esfera_de("estaduais/PR/decretos/1988/dec-1-1988.md"), "PR")
        for caminho in ("federal/leis-ordinarias/1990/lei-8078-1990.md", "reguladores/bcb/resolucoes/1965/res-1.md",
                        "jurisprudencia/stf/x.md", "tratados/oit/x.md", "constituicao.md"):
            self.assertEqual(estatisticas.esfera_de(caminho), "FED")

    def test_toda_esfera_tem_nome(self):
        self.assertEqual((estatisticas.ESFERA_NOME["FED"], estatisticas.ESFERA_NOME["MUN"]), ("União", "Municípios"))
        self.assertEqual(len(estatisticas.ESFERA_NOME), 29)


class Contagem(unittest.TestCase):
    def test_conta_por_esfera_e_os_municipios_distintos(self):
        arquivos = ("federal/leis/lei-1.md", "municipais/SP/campinas/leis/lei-1.md", "municipais/SP/campinas/leis/lei-2.md",
                    "municipais/PR/campinas/leis/lei-1.md", "estaduais/SP/leis/lei-1.md", "municipais/_fonte/x/y.md", "README.md")
        with tempfile.TemporaryDirectory() as raiz, patch.object(estatisticas, "RAIZ", raiz):
            for nome in arquivos:
                os.makedirs(os.path.dirname(os.path.join(raiz, nome)), exist_ok=True)
                with open(os.path.join(raiz, nome), "w", encoding="utf-8") as f:
                    f.write('---\ntipo: "Lei"\ndata: 1990-01-02\nementa: "Denomina a praça"\n---\n# Lei\n')
            d = estatisticas.coletar()
        self.assertEqual(d["por_uf"], {"MUN": 3, "FED": 1, "SP": 1})
        self.assertEqual((d["total"], d["municipios"], d["com_ementa"]), (5, 2, 5))  # homônimos de UFs diferentes são dois


if __name__ == "__main__":
    unittest.main()
