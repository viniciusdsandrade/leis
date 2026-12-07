"""O robots.txt nos coletores: grupos, curingas, regra mais longa, Crawl-delay e a rede que os segue."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import robots_txt  # noqa: E402

SAPL = """User-agent: semrushbot
Disallow: /

# Outros crawlers
User-agent: *
# Crawl Delay 60 seg.
Crawl-delay: 60
Disallow: /materia/docacessorio/pdf/*
Disallow: /materia/docacessorio/zip/*
"""


class Regras(unittest.TestCase):
    def test_robots_dos_sapl(self):
        regras, atraso = robots_txt.regras_e_atraso(SAPL)
        self.assertEqual(atraso, 60)
        self.assertTrue(robots_txt.vedado(regras, "/materia/docacessorio/pdf/12/arquivo.pdf"))
        self.assertFalse(robots_txt.vedado(regras, "/api/norma/normajuridica/?page=2"))
        self.assertFalse(robots_txt.vedado(regras, "/media/sapl/public/normajuridica/2020/1/lei.pdf"))
        self.assertEqual(robots_txt.regras_e_atraso(SAPL, "semrushbot")[1], None)

    def test_grupo_do_produto_vale_no_lugar_do_asterisco(self):
        robots = "User-agent: *\nDisallow: /\n\nUser-agent: Constituicao-MD\nCrawl-delay: 5\nAllow: /\n"
        regras, atraso = robots_txt.regras_e_atraso(robots)
        self.assertEqual(atraso, 5)
        self.assertFalse(robots_txt.vedado(regras, "/api/"))

    def test_grupos_do_mesmo_agente_somam_as_regras(self):
        robots = "User-agent: *\nDisallow: /a/\n\nUser-agent: outro\nDisallow: /b/\n\nUser-agent: *\nDisallow: /c/\n"
        self.assertEqual(robots_txt.vedados_pelo_robots(robots, ["/a/1", "/b/1", "/c/1"]), ["/a/1", "/c/1"])

    def test_crawl_delay_nao_encerra_a_sequencia_de_user_agent(self):
        robots = "User-agent: outro\nCrawl-delay: 9\nUser-agent: *\nDisallow: /x/\n"
        regras, atraso = robots_txt.regras_e_atraso(robots)
        self.assertEqual(atraso, 9)
        self.assertTrue(robots_txt.vedado(regras, "/x/1"))

    def test_curingas_e_regra_mais_longa(self):
        regras, _ = robots_txt.regras_e_atraso(
            "User-agent: *\nDisallow: /*.pdf$\nDisallow: /norma/\nAllow: /norma/publica/\nAllow: /a\nDisallow: /a\n")
        self.assertTrue(robots_txt.vedado(regras, "/media/lei.pdf"))
        self.assertFalse(robots_txt.vedado(regras, "/media/lei.pdf?download=1"))
        self.assertTrue(robots_txt.vedado(regras, "/norma/10"))
        self.assertFalse(robots_txt.vedado(regras, "/norma/publica/10"))
        self.assertFalse(robots_txt.vedado(regras, "/a"))  # Allow vence Disallow no empate

    def test_sem_robots_nada_e_vedado(self):
        self.assertEqual(robots_txt.regras_e_atraso(""), ([], None))


class RedeFalsa:
    """Responde de {url: (status, corpo)}; levanta RuntimeError para o que estiver em `falham`."""
    criadas, pedidos, respostas, falham = [], [], {}, set()

    def __init__(self, rps=3, headers=None):
        self.rps = rps
        self.headers = {"User-Agent": "teste", **(headers or {})}
        self.limite = self
        self.esperas = 0
        RedeFalsa.criadas.append(self)

    def esperar(self):
        self.esperas += 1

    def get(self, url, *args, **kwargs):
        RedeFalsa.pedidos.append(url)
        if url in RedeFalsa.falham:
            raise RuntimeError("falhou após 2 tentativas")
        return RedeFalsa.respostas.get(url, (404, b"", ""))


class RedeConformeRobots(unittest.TestCase):
    def setUp(self):
        RedeFalsa.criadas, RedeFalsa.pedidos, RedeFalsa.falham = [], [], set()
        RedeFalsa.respostas = {"https://sapl.al.am.leg.br/robots.txt": (200, SAPL.encode(), "text/plain"),
                               "https://sapl.al.am.leg.br/api/x": (200, b"{}", "application/json")}
        self.patch = patch.object(robots_txt, "Rede", RedeFalsa)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()

    def test_crawl_delay_vira_o_ritmo_e_conta_o_pedido_do_robots(self):
        rede = robots_txt.RedeConformeRobots(rps=3)
        with patch("builtins.print"):
            self.assertEqual(rede.get("https://sapl.al.am.leg.br/api/x")[0], 200)
        do_host = RedeFalsa.criadas[-1]
        self.assertAlmostEqual(do_host.rps, 1 / 60)
        self.assertEqual(do_host.esperas, 1)
        rede.get("https://sapl.al.am.leg.br/api/x")
        self.assertEqual(RedeFalsa.pedidos.count("https://sapl.al.am.leg.br/robots.txt"), 1)

    def test_caminho_vedado_nao_e_pedido(self):
        rede = robots_txt.RedeConformeRobots(rps=1)
        url = "https://sapl.al.am.leg.br/materia/docacessorio/pdf/1/a.pdf"
        with patch("builtins.print"), self.assertRaisesRegex(RuntimeError, "veda /materia/docacessorio/pdf/1/a.pdf"):
            rede.get(url)
        self.assertNotIn(url, RedeFalsa.pedidos)

    def test_sem_robots_vale_o_ritmo_pedido_e_outro_host_le_o_seu(self):
        rede = robots_txt.RedeConformeRobots(rps=1)
        rede.get("https://sapl.camara.exemplo.leg.br/api/y")
        self.assertEqual(RedeFalsa.criadas[-1].rps, 1)
        self.assertIn("https://sapl.camara.exemplo.leg.br/robots.txt", RedeFalsa.pedidos)

    def test_robots_ilegivel_bloqueia_o_host_sem_insistir(self):
        RedeFalsa.falham = {"https://sapl.fora.leg.br/robots.txt"}
        rede = robots_txt.RedeConformeRobots(rps=1)
        for _ in range(2):
            with self.assertRaisesRegex(RuntimeError, "robots.txt de sapl.fora.leg.br ilegível"):
                rede.get("https://sapl.fora.leg.br/api/z")
        self.assertEqual(RedeFalsa.pedidos, ["https://sapl.fora.leg.br/robots.txt"])

    def test_limite_e_conferir_para_quem_monta_o_proprio_pedido(self):
        rede = robots_txt.RedeConformeRobots(rps=1, host="sapl.al.am.leg.br")
        with patch("builtins.print"):
            self.assertAlmostEqual(1 / rede.limite.rps, 60)  # RedeFalsa é o próprio limitador
        rede.conferir("https://sapl.al.am.leg.br/api/x")
        with self.assertRaises(RuntimeError):
            rede.conferir("https://sapl.al.am.leg.br/materia/docacessorio/zip/9")
        self.assertEqual(rede.headers, {"User-Agent": "teste"})

    def test_headers_vao_nos_pedidos_ao_host(self):
        rede = robots_txt.RedeConformeRobots(rps=1, host="sapl.al.am.leg.br", headers={"Referer": "https://exemplo/"})
        self.assertEqual(rede.headers, {"User-Agent": "teste", "Referer": "https://exemplo/"})
        with patch("builtins.print"):
            do_host = rede.conferir("https://sapl.al.am.leg.br/api/x")
        self.assertEqual(do_host.headers["Referer"], "https://exemplo/")
        self.assertAlmostEqual(do_host.rps, 1 / 60)
        self.assertEqual(rede.get("https://sapl.al.am.leg.br/api/x"), (200, b"{}", "application/json"))


if __name__ == "__main__":
    unittest.main()
