"""Parse da ficha SIL (proxy Drupal), catálogo explícito de BH e a rede conforme ao robots.txt — sem rede."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gzip
import cmbh_sil
from robots_txt import RedeConformeRobots
from cmbh_sil import (ANEXOS_PLANO_DIRETOR, EMENDAS, anos_candidatos, binario_oficial,
                      cache_anexo, data_iso_br, data_por_extenso, decodificar_resposta,
                      doc_principal, docx_para_md, identidade_lei, numero_br, parse_pesquisa,
                      url_download, url_ficha)


FICHA = """<div id="resultadoPesquisa_normasInterno"><h2>Lei - 11181/2019</h2><span id='novaUrl' style='display:none'>https://www.cmbh.mg.gov.br/atividade-legislativa/pesquisar-legislacao/lei/11181/2019</span><div class="col-xs-12"><p><strong>Documentos da norma: </strong><ol id='documentos-norma'><li><span>lei11181-atual.doc</span><a href="https://cmbhsildownload.cmbh.mg.gov.br/silinternet/servico/download/documentoDaNorma?idDocDaNorma=2c907f7693d91e4901941d35b6360152" class="btn btn-success btn-fila btn-anexo"></a></li><li><span>lei11181 - Anexo I - Mapa.pdf</span><a href="https://cmbhsildownload.cmbh.mg.gov.br/silinternet/servico/download/documentoDaNorma?idDocDaNorma=abc123" class="btn"></a></li></ol></p><li style='list-style:none'><strong>Responsável pela Promulgação/Publicação: </strong>Prefeito</li><ul><li><strong>Data da promulgação: </strong>08/08/2019</li><li><strong>Data da publicação: </strong>09/08/2019</li></ul><p><strong>Ementa:</strong> Aprova o Plano Diretor do Município de Belo Horizonte e dá outras providências.</p></div>"""


class CmbhSil(unittest.TestCase):
    def test_parse_ficha_e_anexos(self):
        d = parse_pesquisa(FICHA)
        self.assertEqual(d["titulo"], "Lei - 11181/2019")
        self.assertEqual(d["ementa"][:20], "Aprova o Plano Diret")
        self.assertEqual(d["datas"], [("promulgação", "08/08/2019"), ("publicação", "09/08/2019")])
        self.assertEqual(d["promulgacao"], "2019-08-08")
        self.assertEqual(d["publicacao"], "2019-08-09")
        self.assertEqual(len(d["docs"]), 2)
        self.assertEqual(d["docs"][0]["id"], "2c907f7693d91e4901941d35b6360152")
        self.assertTrue(d["fonte"].endswith("/lei/11181/2019"))
        self.assertTrue(identidade_lei(d, 11181, 2019))
        self.assertFalse(identidade_lei(d, 11181, 2020))
        principal = doc_principal(d["docs"], 11181)
        self.assertEqual(principal["id"], "2c907f7693d91e4901941d35b6360152")
        self.assertNotIn("anexo", principal["nome"].lower())

    def test_parse_vazio(self):
        self.assertIsNone(parse_pesquisa("<h1>Resultados da pesquisa:</h1>Nenhum resultado encontrado."))

    def test_catalogo_emendas_1_a_45(self):
        nums = [e[0] for e in EMENDAS]
        self.assertEqual(nums, list(range(1, 46)))
        self.assertEqual(len({e[4] for e in EMENDAS}), 45)
        self.assertEqual(EMENDAS[0][2], "1992-06-30")
        self.assertEqual(EMENDAS[44][2], "2026-09-23")
        self.assertEqual(EMENDAS[15][2], "2000-06-15")  # nº 16, ausente das notas da LO
        self.assertEqual(EMENDAS[28][2], "2016-02-29")  # nº 29
        self.assertEqual(EMENDAS[41][2], "2024-03-06")  # nº 42

    def test_anexos_plano_diretor(self):
        self.assertEqual(len(ANEXOS_PLANO_DIRETOR), 32)
        nomes = [n for n, _ in ANEXOS_PLANO_DIRETOR]
        self.assertTrue(nomes[0].startswith("lei11181 - Anexo I"))
        self.assertTrue(nomes[-1].startswith("lei11181 - Anexo XIX"))
        self.assertEqual(len({i for _, i in ANEXOS_PLANO_DIRETOR}), 32)

    def test_urls_e_cache(self):
        self.assertIn("idDocDaNorma=abc", url_download("abc"))
        self.assertTrue(url_ficha("lei", 11181, 2019).endswith("/lei/11181/2019"))
        self.assertEqual(data_por_extenso("2019-08-08"), "8 de agosto de 2019")
        self.assertTrue(cache_anexo("lei11181 - Anexo I - Mapa.pdf").endswith(".pdf"))
        self.assertNotIn(" ", cache_anexo("lei11181 - Anexo I - Mapa.pdf"))

    def test_anexo_sem_o_numero_da_norma_leva_o_slug_dela(self):
        """O 15.117/2013 e o 15.444/2014 têm, cada um, o seu "Anexo Único.pdf": com o mesmo nome no cache, um ficava com o do outro."""
        um = cache_anexo("Anexo único.pdf", "decretos-15117-2013", 15117)
        outro = cache_anexo("Anexo Único.pdf", "decretos-15444-2014", 15444)
        self.assertEqual((um, outro), ("decretos-15117-2013-anexo-unico.pdf", "decretos-15444-2014-anexo-unico.pdf"))
        self.assertEqual(cache_anexo("dec13680 - Anexo Único.pdf", "decretos-13680-2009", 13680),
                         cache_anexo("dec13680 - Anexo Único.pdf"))
        self.assertTrue(cache_anexo("dec113680 - Mapa.pdf", "decretos-13680-2009", 13680).startswith("decretos-13680-2009-"))
        self.assertEqual(data_iso_br("28/04/2026"), "2026-04-28")
        self.assertIsNone(data_iso_br("promulgada"))
        self.assertEqual(numero_br(12000), "12.000")
        self.assertEqual(numero_br(8), "8")
        self.assertEqual(anos_candidatos(2026, 2024, 2026), [2026, 2025, 2027, 2024])
        html = "<h2>Lei - 12000/2026</h2>"
        self.assertEqual(decodificar_resposta(html.encode(), ""), html)
        self.assertEqual(decodificar_resposta(gzip.compress(html.encode()), "gzip"), html)
        self.assertTrue(binario_oficial(b"PK\x03\x04" + b"x" * 20))
        self.assertFalse(binario_oficial(b"<html>"))

    def test_docx_oficial(self):
        import io
        import zipfile
        w = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        xml = (f'<?xml version="1.0"?><w:document xmlns:w="{w}"><w:body>'
               f'<w:p><w:r><w:t>LEI Nº 11.886, DE 12 DE AGOSTO DE 2025</w:t></w:r></w:p>'
               f'<w:p><w:r><w:t>O povo do Município de Belo Horizonte, por seus representantes, decreta e eu sanciono a seguinte lei:</w:t></w:r></w:p>'
               f'<w:p><w:r><w:t>Art. 1º Dispõe sobre o teste da conversão do texto integral oficial.</w:t></w:r></w:p>'
               f'</w:body></w:document>')
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("word/document.xml", xml)
            z.writestr("[Content_Types].xml", "<Types></Types>")
        corpo, motivo = docx_para_md(buf.getvalue())
        self.assertIsNone(motivo)
        self.assertIn("Art. 1º", corpo)
        self.assertIn("11.886", corpo)


class RedeDoSil(unittest.TestCase):
    """A rede segue o robots.txt da Câmara, e a consulta confere o pesquisar.php antes de pedir."""

    # Trecho do robots.txt de www.cmbh.mg.gov.br conferido em 6/12/2026.
    ROBOTS = "User-agent: *\nCrawl-delay: 10\nDisallow: /includes/\nDisallow: /modules/\nDisallow: /search/\n"
    VAZIO = b"<h1>Resultados da pesquisa:</h1>Nenhum resultado encontrado."

    def test_rede_padrao_segue_o_robots_com_o_referer(self):
        rede = cmbh_sil.rede_padrao()
        self.assertIsInstance(rede, RedeConformeRobots)
        self.assertEqual(rede.host, "www.cmbh.mg.gov.br")
        self.assertEqual(rede.headers["Referer"], cmbh_sil.CATALOGO_PAGINA)

    def test_crawl_delay_da_camara_vira_o_ritmo_da_consulta(self):
        with patch("robots_txt.ler_robots", return_value=self.ROBOTS), patch("builtins.print"):
            rede = cmbh_sil.rede_padrao()
            rede.conferir(cmbh_sil.PESQUISAR)  # /modules/ só é vedado na raiz
            self.assertAlmostEqual(rede.limite.intervalo, 10)
            with self.assertRaisesRegex(RuntimeError, "veda /modules/"):
                rede.conferir("https://www.cmbh.mg.gov.br/modules/x")

    def test_consulta_confere_o_robots_e_espera_o_ritmo_antes_do_pedido(self):
        eventos = []

        class Rede:
            headers = {"User-Agent": "teste", "Referer": cmbh_sil.CATALOGO_PAGINA}
            limite = property(lambda self: self)

            def conferir(self, url):
                eventos.append(("conferir", url))

            def esperar(self):
                eventos.append(("esperar",))

        class Resposta:
            headers = {}

            def read(self):
                return RedeDoSil.VAZIO

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        def abrir(req, timeout):
            eventos.append(("pedido", req.full_url, req.get_header("Referer")))
            return Resposta()

        with patch.object(cmbh_sil, "urlopen", abrir):
            self.assertIsNone(cmbh_sil.pesquisar(Rede(), cmbh_sil.TIPO_LEI, 12195, 2026))
        self.assertEqual(eventos, [("conferir", cmbh_sil.PESQUISAR), ("esperar",),
                                   ("pedido", cmbh_sil.PESQUISAR, cmbh_sil.CATALOGO_PAGINA)])

    def test_consulta_vedada_nao_e_pedida_nem_repetida(self):
        class Vedada:
            headers = {}

            def conferir(self, url):
                raise RuntimeError("o robots.txt de www.cmbh.mg.gov.br veda " + url)

        pedidos = []
        with patch.object(cmbh_sil, "urlopen", lambda *a, **k: pedidos.append(a)), \
                patch.object(cmbh_sil.time, "sleep") as dormir, self.assertRaisesRegex(RuntimeError, "veda"):
            cmbh_sil.pesquisar(Vedada(), cmbh_sil.TIPO_LEI, 12185, 2026)
        self.assertEqual(pedidos, [])
        dormir.assert_not_called()


class ConversaoERetomada(unittest.TestCase):
    """O conversor de cada formato do SIL e a retomada da descida em outra janela de anos."""

    def test_doc_ole_vai_para_o_conversor_de_doc_das_capitais(self):
        import baixar_capitais_documentos
        with patch.object(baixar_capitais_documentos, "ole_doc_para_md", return_value=("corpo", None)) as conv:
            self.assertEqual(cmbh_sil.converter_oficial(cmbh_sil.OLE + b"resto", "u"), ("corpo", None))
        conv.assert_called_once_with(cmbh_sil.OLE + b"resto")

    def test_pdf_vai_para_o_conversor_do_acervo(self):
        with patch.object(cmbh_sil, "documento_para_md", return_value=("corpo", None)) as conv:
            self.assertEqual(cmbh_sil.converter_oficial(b"%PDF-1.4 resto", "u"), ("corpo", None))
        conv.assert_called_once_with(b"%PDF-1.4 resto", "u")

    def test_retomada_procura_o_numero_no_ano_pedido_e_grava_o_ritmo_da_janela(self):
        import tempfile
        from types import SimpleNamespace
        chamadas = []

        def pesquisar_numerada(rede, especie, numero, anos):
            chamadas.append((numero, list(anos)))
            if numero == 11646 and 2023 in anos:
                return 2023, {"titulo": "Lei - 11646/2023", "promulgacao": "2023-12-29", "docs": []}
            return None, None

        rede = SimpleNamespace(limite=SimpleNamespace(intervalo=10))
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            with patch.object(cmbh_sil, "RAIZ", raiz), patch.object(cmbh_sil, "pesquisar_numerada", pesquisar_numerada), \
                    patch.object(cmbh_sil, "ibge_bh", return_value=(raiz / "ibge.json", "Belo Horizonte", "MG",
                                                                    "belo-horizonte")), \
                    patch("builtins.print"):
                ritmo = cmbh_sil.materializar_leis_ordinarias(
                    ano_min=1948, ano_max=2023, teto=1, teto_duro=1, so_mapear=True, rede=rede,
                    inicio=11646, ano_inicio=2023)
            pasta = raiz / "municipais/_fonte/capitais/belo-horizonte/leis-ordinarias"
            self.assertTrue((pasta / "_ritmo-1948-2023.json").exists())
            self.assertFalse((pasta / "_ritmo.json").exists())
        self.assertEqual(chamadas[0], (11646, [2023, 2022, 2024, 2021]))
        self.assertEqual(ritmo["ultimo_ano"], 2023)
        # o vizinho de baixo é procurado a partir do ano da lei achada, e não de 1948
        self.assertEqual(next(c for c in chamadas if c[0] == 11645)[1][0], 2023)

    def test_ano_inicio_pede_inicio_e_um_ano_da_janela(self):
        for args in (["leis-ordinarias", "--anos", "1948-2023", "--ano-inicio", "2023"],
                     ["leis-ordinarias", "--anos", "1948-2023", "--inicio", "11646", "--ano-inicio", "2024"]):
            with self.assertRaises(SystemExit), patch("sys.stderr"):
                cmbh_sil.main(args)

    def test_lei_publicada_em_outra_categoria_e_pulada(self):
        import tempfile
        from types import SimpleNamespace
        fonte = cmbh_sil.url_ficha("lei", 11181, 2019)

        def pesquisar_numerada(rede, especie, numero, anos):
            if numero == 11181:
                return 2019, {"titulo": "Lei - 11181/2019", "promulgacao": "2019-08-08", "fonte": fonte,
                              "docs": [{"nome": "lei11181-atual.doc", "url": "u", "id": "x"}]}
            return None, None

        rede = SimpleNamespace(limite=SimpleNamespace(intervalo=10))
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            plano = raiz / "municipais/MG/belo-horizonte/plano-diretor/2019/plano-diretor-11181-2019.md"
            plano.parent.mkdir(parents=True)
            plano.write_text(f'---\ntitulo: "Lei nº 11.181, de 8 de agosto de 2019"\nfonte: "{fonte}"\n---\n')
            with patch.object(cmbh_sil, "RAIZ", raiz), patch.object(cmbh_sil, "pesquisar_numerada", pesquisar_numerada), \
                    patch.object(cmbh_sil, "ibge_bh", return_value=(raiz / "ibge.json", "Belo Horizonte", "MG",
                                                                    "belo-horizonte")), \
                    patch.object(cmbh_sil, "baixar", side_effect=AssertionError("não baixa a lei já publicada")), \
                    patch("builtins.print"):
                ritmo = cmbh_sil.materializar_leis_ordinarias(
                    ano_min=2019, ano_max=2019, teto=1, teto_duro=1, rede=rede, inicio=11181, ano_inicio=2019)
            self.assertFalse((raiz / "municipais/MG/belo-horizonte/leis-ordinarias").exists())
        self.assertEqual((ritmo["gravados"], ritmo["pulados"]), (0, 1))


class Decretos(unittest.TestCase):
    """A ficha de decreto do SIL não traz data: a do decreto sai da epígrafe, conferida com a ficha."""

    DECRETO = cmbh_sil.ESPECIES["decreto"]
    CORPO = ("**DECRETO Nº 19.679, DE 31 DE JULHO DE 2026**\n\n**Altera o Decreto nº 19.371, de 17 de novembro de "
             "2025, que “Dispõe sobre a organização da Secretaria Municipal de Fazenda.”.**\n\nO prefeito de Belo "
             "Horizonte, no exercício da atribuição que lhe confere o inciso VII do art. 108 da Lei Orgânica, "
             "decreta:\n\n**Art. 1º** – O inciso IV do art. 5º do Decreto nº 19.371, de 17 de novembro de 2025, "
             "passa a vigorar acrescido da alínea “d”.\n\n**Art. 2º** – Este decreto entra em vigor na data de sua "
             "publicação.\n")

    def test_data_da_epigrafe(self):
        self.assertEqual(cmbh_sil.data_da_epigrafe(self.CORPO, self.DECRETO, 19679, 2026), "2026-07-31")
        primeiro = self.CORPO.replace("31 DE JULHO", "1º DE MARÇO")
        self.assertEqual(cmbh_sil.data_da_epigrafe(primeiro, self.DECRETO, 19679, 2026), "2026-03-01")
        # a nota de revogação antes da epígrafe cita outro decreto, com data
        nota = "***REVOGADO PELO DECRETO Nº 19.700, DE 2 DE AGOSTO DE 2026***\n\n" + self.CORPO
        self.assertEqual(cmbh_sil.data_da_epigrafe(nota, self.DECRETO, 19679, 2026), "2026-07-31")

    def test_epigrafe_que_nao_confere_com_a_ficha_retem(self):
        with self.assertRaisesRegex(ValueError, "não confere com a ficha 19680/2026"):
            cmbh_sil.data_da_epigrafe(self.CORPO, self.DECRETO, 19680, 2026)
        # sem a epígrafe, o decreto citado na ementa não serve de data
        sem_epigrafe = self.CORPO.split("\n\n", 1)[1]
        with self.assertRaisesRegex(ValueError, "não confere com a ficha 19679/2026"):
            cmbh_sil.data_da_epigrafe(sem_epigrafe, self.DECRETO, 19679, 2026)
        with self.assertRaisesRegex(ValueError, "não encontrada"):
            cmbh_sil.data_da_epigrafe("**Art. 1º** – Fica revogado.", self.DECRETO, 19679, 2026)

    def test_identidade_nao_confunde_decreto_lei_nem_lei(self):
        decreto = {"titulo": "Decreto - 19679/2026"}
        self.assertTrue(cmbh_sil.identidade(decreto, self.DECRETO, 19679, 2026))
        self.assertFalse(cmbh_sil.identidade({"titulo": "Decreto-Lei - 19679/2026"}, self.DECRETO, 19679, 2026))
        self.assertFalse(cmbh_sil.identidade_lei(decreto, 19679, 2026))

    def test_decreto_sem_data_na_ficha_vira_md_com_a_data_da_epigrafe(self):
        import json
        import tempfile
        from types import SimpleNamespace
        ficha = {"titulo": "Decreto - 19679/2026", "ementa": "Altera o Decreto nº 19.371.", "datas": [],
                 "promulgacao": None, "publicacao": None, "fonte": cmbh_sil.url_ficha("decreto", 19679, 2026),
                 "docs": [{"nome": "dec19679.doc", "url": cmbh_sil.url_download("abc"), "id": "abc"}]}

        def pesquisar_numerada(rede, especie, numero, anos):
            self.assertIs(especie, self.DECRETO)
            return (2026, ficha) if numero == 19679 and 2026 in anos else (None, None)

        def baixar(rede, url, destino, timeout=180):
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(cmbh_sil.OLE + b"doc")
            return cmbh_sil.OLE + b"doc"

        rede = SimpleNamespace(limite=SimpleNamespace(intervalo=10))
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            ibge = raiz / "ibge.json"
            ibge.write_text("[]")
            with patch.object(cmbh_sil, "RAIZ", raiz), \
                    patch.object(cmbh_sil, "pesquisar_numerada", pesquisar_numerada), \
                    patch.object(cmbh_sil, "ibge_bh", return_value=(ibge, "Belo Horizonte", "MG", "belo-horizonte")), \
                    patch.object(cmbh_sil, "baixar", baixar), \
                    patch.object(cmbh_sil, "converter_oficial", return_value=(self.CORPO, None)), \
                    patch("builtins.print"):
                ritmo = cmbh_sil.materializar_numeradas(self.DECRETO, ano_min=2026, ano_max=2026, teto=1,
                                                        teto_duro=1, rede=rede, inicio=19679, ano_inicio=2026)
            md = (raiz / "municipais/MG/belo-horizonte/decretos/2026/decretos-19679-2026.md").read_text()
            manifesto = json.loads((raiz / "municipais/_fonte/capitais/belo-horizonte/decretos/"
                                           "decretos-19679-2026.manifesto.json").read_text())
        self.assertEqual(ritmo["gravados"], 1)
        self.assertIn('titulo: "Decreto nº 19.679, de 31 de julho de 2026"', md)
        self.assertIn('tipo: "Decreto"', md)
        self.assertIn('data: "2026-07-31"', md)
        self.assertNotIn("data_publicacao", md)
        self.assertIn("data 2026-07-31, da epígrafe do texto (a ficha do SIL não traz data)", md)
        self.assertEqual(manifesto["sil_tipo_id"], cmbh_sil.TIPO_DECRETO)
        self.assertEqual(manifesto["categoria"], "decretos")

    def test_decreto_curto_de_artigo_unico_e_reconhecivel(self):
        curto = ("**DECRETO Nº 10.001, DE 2 DE JANEIRO DE 2000**\n\nTorna sem efeito o Decreto nº 9.999, de 30 de "
                 "dezembro de 1999.\n\nO prefeito de Belo Horizonte decreta:\n\n**Artigo único** – Fica sem efeito o "
                 "Decreto nº 9.999, de 30 de dezembro de 1999.\n")
        # o coletor chama o reconhecedor da espécie
        self.assertTrue(self.DECRETO["reconhecivel"](curto))
        self.assertFalse(cmbh_sil.ESPECIES["lei"]["reconhecivel"](curto))
        self.assertFalse(self.DECRETO["reconhecivel"]("Documento indisponível."))

    def test_modo_decretos_na_linha_de_comando(self):
        chamadas = []

        def materializar_numeradas(especie, **kw):
            chamadas.append((especie, kw["ancora"], kw["ano_ancora"]))
            return {}

        with patch.object(cmbh_sil, "materializar_numeradas", materializar_numeradas), patch("builtins.print"):
            cmbh_sil.main(["decretos", "--anos", "1900-2026", "--teto", "10", "--teto-duro", "10"])
            cmbh_sil.main(["leis-ordinarias", "--teto", "10", "--teto-duro", "10"])
            cmbh_sil.main(["decretos", "--ancora", "19000/2025", "--teto", "10", "--teto-duro", "10"])
        self.assertEqual(chamadas, [(self.DECRETO, 19679, 2026), (cmbh_sil.ESPECIES["lei"], 12000, 2026),
                                    (self.DECRETO, 19000, 2025)])


if __name__ == "__main__":
    unittest.main()
