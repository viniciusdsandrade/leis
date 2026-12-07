"""Catraca do robots.txt: script novo não faz pedidos sem seguir o robots.txt.

`SEM_ROBOTS` lista os scripts que, em 7/12/2026, faziam pedidos sem passar pelo `robots_txt`. A lista só diminui: o
script adaptado sai dela, e o script novo que pede sem o robots.txt reprova o teste. Para adaptar um coletor, peça pelo
`RedeConformeRobots`, e quem monta o próprio pedido chama `rede.conferir(url)` antes dele, como o `cmbh_sil.py`.

`EXCECOES` lista as coletas que pedem apesar do robots.txt, com a autorização do mantenedor registrada no próprio
script e a flag `--apesar-do-robots` obrigatória.

A catraca lê a árvore sintática de cada script, sem pedido nenhum:
- pede quem cria uma `Rede` ou um `RedeConformeRobots`, chama `urlopen`, `urlretrieve`, `build_opener` ou uma conexão
  do `http.client`, usa `requests`, `httpx`, `urllib3` ou `aiohttp`, ou roda o `curl` ou o `wget`;
- segue quem importa o `robots_txt`, o `RedeConformeRobots`, o `vedados_pelo_robots` ou o `robotparser`, ou chama
  `rede.conferir(url)`.
Ela pega o script que nem consulta o robots.txt; o que o consulta para um pedido e não para outro passa. Ficam de fora
os testes, as cópias congeladas em `snapshots/` e a base: o `comum.py`, que define a `Rede`, e o `robots_txt.py`. No
CI, o checkout traz só `scripts/*.py` e `scripts/estados/`; em 7/12/2026, nenhum script de outra pasta fazia pedidos.
"""
import ast
import re
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
BASE = {"comum.py", "robots_txt.py"}

PEDIDOS = {"Rede", "RedeConformeRobots", "urlopen", "urlretrieve", "build_opener", "HTTPConnection",
           "HTTPSConnection"}
MODULOS_HTTP = {"requests", "httpx", "urllib3", "aiohttp"}
MODULOS_ROBOTS = {"robots_txt", "robotparser"}
NOMES_ROBOTS = {"RedeConformeRobots", "vedados_pelo_robots", "robotparser"}
CURL = re.compile(r"(?:\S*/)?(?:curl|wget)(?:\s|$)")

# O robots.txt de conama.mma.gov.br veda tudo; exceção autorizada em 20/11/2026, descrita no próprio script.
EXCECOES = {"baixar_conama.py"}

SEM_ROBOTS = {
    # Gravam em municipais/.
    "baixar_bibjuri_campinas.py",
    "baixar_capitais_documentos.py",
    "baixar_cittatec.py",
    "baixar_dioly.py",
    "baixar_municipal.py",
    "baixar_textos_articulados_indice_coerente_20261027.py",
    "baixar_tributaria_sp.py",
    "baixar_uberlandia.py",
    "cmrj.py",
    "congelar_indice_ta_coerente.py",
    # Coletores estaduais.
    "estados/ap.py",
    "estados/ba.py",
    "estados/ce.py",
    "estados/ce_legislativo.py",
    "estados/coletar_pe_infralegal.py",
    "estados/df.py",
    "estados/go.py",
    "estados/ma.py",
    "estados/ma_cbm.py",
    "estados/mg.py",
    "estados/ms.py",
    "estados/pa.py",
    "estados/pe.py",
    "estados/pr.py",
    "estados/rj.py",
    "estados/rj_constituicao.py",
    "estados/rn.py",
    "estados/rs.py",
    "estados/sc.py",
    "estados/sp.py",
    "estados/spl_agape.py",
    "estados/to_historico.py",
    # Federais e de outras fontes.
    "baixar_bcb.py",
    "baixar_camara.py",
    "baixar_confaz.py",
    "baixar_dou.py",
    "baixar_dpl_planalto.py",
    "baixar_federal.py",
    "baixar_jurisprudencia.py",
    "baixar_planalto.py",
    "baixar_regimentos.py",
    "baixar_rfb.py",
    "baixar_rsf_administrativo.py",
    "baixar_rsf_anais.py",
    "baixar_rsf_coletaneas.py",
    "baixar_rsf_conselhos.py",
    "baixar_rsf_diarios.py",
    "baixar_sumulas_trf4.py",
    "baixar_tratados.py",
    "confaz_capturar_piloto_privado_20261027.py",
    "confaz_capturar_piloto_privado_v2_20261027.py",
    "confaz_coletar_indice2026_privado_20261027.py",
    "indice_camara_anos.py",
    "indice_federal.py",
}


def pede_e_segue(fonte, nome="<fonte>"):
    """(pede, segue) do código de um script: se faz pedidos e se consulta o robots.txt."""
    pede = segue = False
    for no in ast.walk(ast.parse(fonte, filename=nome)):
        if isinstance(no, ast.Call):
            f = no.func
            chamada = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
            dono = f.value.id if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) else ""
            if chamada in PEDIDOS or dono in MODULOS_HTTP:
                pede = True
            if chamada == "conferir" and "rede" in dono.lower():
                segue = True
        elif isinstance(no, ast.Constant) and isinstance(no.value, str):
            # o curl de um subprocess: o executável sozinho na lista de argumentos, ou a linha de comando com o endereço
            if CURL.match(no.value) and (" " not in no.value.strip() or "://" in no.value):
                pede = True
        elif isinstance(no, ast.Import):
            segue = segue or any(a.name.split(".")[-1] in MODULOS_ROBOTS for a in no.names)
        elif isinstance(no, ast.ImportFrom):
            segue = (segue or (no.module or "").split(".")[-1] in MODULOS_ROBOTS
                     or bool(NOMES_ROBOTS & {a.name for a in no.names}))
    return pede, segue


def sem_robots():
    """Os scripts, relativos a scripts/, que fazem pedidos sem consultar o robots.txt."""
    achados = set()
    for caminho in SCRIPTS.rglob("*.py"):
        rel = caminho.relative_to(SCRIPTS).as_posix()
        partes = Path(rel).parts
        if caminho.name.startswith("test_") or "snapshots" in partes or "__pycache__" in partes or rel in BASE:
            continue
        pede, segue = pede_e_segue(caminho.read_text(encoding="utf-8"), rel)
        if pede and not segue:
            achados.add(rel)
    return achados


class CatracaDoRobots(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.achados = sem_robots()

    def test_script_novo_nao_pede_sem_o_robots(self):
        novos = sorted(self.achados - SEM_ROBOTS - EXCECOES)
        self.assertEqual(novos, [], "fazem pedidos sem consultar o robots.txt: peçam pelo RedeConformeRobots "
                                    "(scripts/robots_txt.py)")

    def test_a_lista_so_diminui(self):
        sairam = sorted((SEM_ROBOTS | EXCECOES) - self.achados)
        self.assertEqual(sairam, [], "já consultam o robots.txt, não fazem pedidos ou não existem mais: "
                                     "tirem-nos de SEM_ROBOTS ou de EXCECOES")

    def test_excecao_exige_a_flag(self):
        for rel in sorted(EXCECOES):
            with self.subTest(rel):
                self.assertIn("--apesar-do-robots", (SCRIPTS / rel).read_text(encoding="utf-8"))

    def test_o_que_conta_como_pedido_e_como_seguir(self):
        casos = {
            "from comum import Rede\nrede = Rede(rps=1)\n": (True, False),
            "import comum\nrede = comum.Rede(rps=1)\n": (True, False),
            "import urllib.request\nurllib.request.urlopen('https://x')\n": (True, False),
            "import requests\nrequests.Session()\n": (True, False),
            "import subprocess\nsubprocess.run(['/usr/bin/curl', '-s', url])\n": (True, False),
            "import os\nos.system('curl -s https://x > y')\n": (True, False),
            "TRANSPORTE = 'curl 8.7.1 do sistema'\n": (False, False),
            "# urlopen(url) num comentário não é pedido\n": (False, False),
            "from robots_txt import RedeConformeRobots\nrede = RedeConformeRobots(rps=1)\n": (True, True),
            "def baixar(rede, url):\n    rede.conferir(url)\n    return urlopen(url)\n": (True, True),
            "from portal_diario_oficial import vedados_pelo_robots\nRede(rps=1)\n": (True, True),
            "from urllib import robotparser\n": (False, True),
            "def f(auditor, url):\n    auditor.conferir(url)\n    return urlopen(url)\n": (True, False),
        }
        for fonte, esperado in casos.items():
            with self.subTest(fonte):
                self.assertEqual(pede_e_segue(fonte), esperado)


if __name__ == "__main__":
    unittest.main()
