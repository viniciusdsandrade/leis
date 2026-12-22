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


class SituacaoDaNota(unittest.TestCase):
    def situacao(self, nota, hoje="2026-12-01"):
        return cmbh_sil.situacao_da_nota("**LEI Nº 7.166, DE 27 DE AGOSTO DE 1996**\n\n" + nota + "\n\n**Art. 1º** Fica.", hoje)

    def test_revogada(self):
        self.assertEqual(self.situacao("***REVOGADA PELA LEI Nº 11.181, DE 8/8/2019 (ART. 408, IV)***"),
                         "Revogada pela Lei nº 11.181, de 8/8/2019 (art. 408, IV)")
        self.assertEqual(self.situacao("***DECRETO REVOGADO PELO DECRETO Nº 18.370, DE 7/7/2023 (ART. 71, X)***"),
                         "Revogado pelo Decreto nº 18.370, de 7/7/2023 (art. 71, X)")
        self.assertEqual(self.situacao("***TORNADO SEM EFEITO PELO DECRETO Nº 16.217, DE 26/1/2016 (ART. 3º)***"),
                         "Tornado sem efeito pelo Decreto nº 16.217, de 26/1/2016 (art. 3º)")

    def test_nota_junto_da_epigrafe_e_da_ementa(self):
        corpo = ("LEI Nº 9.083, DE 25 DE ABRIL DE 2005 Republicada em 17/05/2005 REVOGADA PELA LEI Nº 11.397, DE 30/8/2022, A PARTIR DE 29/11/2022 "
                 "(Art.106, CXXXI) Declara Belo Horizonte a Capital da Peteca.")
        self.assertEqual(cmbh_sil.situacao_da_nota(corpo, "2026-12-01"),
                         "Revogada pela Lei nº 11.397, de 30/8/2022, a partir de 29/11/2022 (art.106, CXXXI)")

    def test_com_ressalva_e_parcial(self):
        nota = "***LEI REVOGADA PELA LEI Nº 11.065, DE 1º/8/2017, EXCETO O ART. 109; E OS ANEXOS III E IV (ART. 179, IX)***"
        self.assertEqual(self.situacao(nota), "Parcialmente revogada pela Lei nº 11.065, de 1º/8/2017, exceto o art. 109; e os anexos III e IV (art. 179, IX)")
        self.assertEqual(cmbh_sil.cabecalho_de_vigencia(nota, "2026-12-01")[-1], "revogada: null")

    def test_data_que_ainda_nao_chegou(self):
        nota = "***REVOGADA PELA LEI Nº 12.016, DE 21/5/2026, A PARTIR DE 19/8/2026 (Art. 3º)***"
        self.assertIsNone(self.situacao(nota, "2026-08-18"))
        self.assertIsNotNone(self.situacao(nota, "2026-08-19"))

    def test_repristinada_voltou_a_valer(self):
        nota = "***Revogado pelo Decreto nº 18.096, de 20/9/2022 (Art. 69)***\n\n***Repristinado pelo Decreto nº 18.238, de 18/01/2023 (Art. 2º)***"
        self.assertEqual(self.situacao(nota), "Repristinado pelo Decreto nº 18.238, de 18/01/2023 (art. 2º)")

    def test_revogacao_por_lei_declarada_inconstitucional(self):
        nota = ("***REVOGADA PELA LEI Nº 6.725, DE 29/08/1994 (INCISO XLIV DO ART. 66)***\n\n"
                "*Lei nº 6.725/1994 declarada inconstitucional pelo Tribunal de Justiça de Minas Gerais (ADI nº 1.0000.00.041895-4)*")
        self.assertEqual(self.situacao(nota), "Revogação pela Lei nº 6.725, de 29/08/1994 (inciso XLIV do art. 66), ato declarado inconstitucional pelo "
                         "Tribunal de Justiça de Minas Gerais (ADI nº 1.0000.00.041895-4)")
        self.assertEqual(cmbh_sil.cabecalho_de_vigencia(nota, "2026-12-01")[-1], "revogada: null")
        self.assertEqual(self.situacao(nota + "\n\n***REVOGADA PELA LEI Nº 7.000, DE 1/2/1995 (ART. 2º)***"),
                         "Revogada pela Lei nº 7.000, de 1/2/1995 (art. 2º)")

    def test_o_que_nao_e_a_nota(self):
        for texto in ("*Lei nº 6.725/1994 declarada inconstitucional pelo Tribunal de Justiça*", "**Revoga a Lei nº 5, de 1948.**",
                      "Considerando que foi revogado pelo Decreto nº 4.649,", "**Art. 1º** (Revogado pela Lei nº 9.000)"):
            self.assertIsNone(self.situacao(texto), texto)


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
        self.assertFalse(binario_oficial(b"<html>", anexo=True))
        # a imagem só serve de anexo: como texto da norma, ela iria para o OCR sem aviso no cabeçalho
        self.assertTrue(binario_oficial(b"\xff\xd8\xff\xe0" + b"x" * 20, anexo=True))
        self.assertFalse(binario_oficial(b"\xff\xd8\xff\xe0" + b"x" * 20))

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


class DataDaLei(unittest.TestCase):
    """A ficha da lei traz a data, mas a da lei vetada em parte é a da promulgação posterior das partes vetadas."""

    LEI = cmbh_sil.ESPECIES["lei"]

    def corpo(self, epigrafe, fecho, nota=""):
        return (f"**LEI Nº 11.327, DE {epigrafe}**\n\nO Povo do Município decreta:\n\n**Art. 1º** – Fica criado.\n\n"
                f"{nota}\n\nBelo Horizonte, {fecho}\n\nO Prefeito\n")

    def data(self, corpo, cadastro, publicacao, ano=2021):
        return cmbh_sil.data_da_norma(corpo, self.LEI, 11327, ano, cadastro, publicacao)

    def test_epigrafe_igual_a_ficha(self):
        corpo = self.corpo("23 DE NOVEMBRO DE 2021", "23 de novembro de 2021")
        self.assertEqual(self.data(corpo, "2021-11-23", "2021-11-24"), ("2021-11-23", "da epígrafe", {}))

    def test_ficha_com_a_data_das_partes_vetadas(self):
        nota = "***§ 2º promulgado em 8/2/2022 e publicado em 9/2/2022***"
        corpo = self.corpo("23 DE NOVEMBRO DE 2021", "23 de novembro de 2021", nota)
        data, origem, campos = self.data(corpo, "2022-02-08", "2022-02-09")
        self.assertEqual((data, origem, campos["data_no_cadastro"]), ("2021-11-23", "da epígrafe", "2022-02-08"))
        self.assertIn("promulgação posterior de partes vetadas", campos["observacao_data"])
        # sem a nota, a publicação logo depois da epígrafe diz que o erro é da ficha
        sem_nota = self.corpo("23 DE NOVEMBRO DE 2021", "23 de novembro de 2021")
        data, _, campos = self.data(sem_nota, "2021-12-23", "2021-11-24")
        self.assertEqual((data, campos["data_no_cadastro"]), ("2021-11-23", "2021-12-23"))
        self.assertNotIn("vetadas", campos["observacao_data"])
        # e sem uma coisa nem outra, a dúvida retém: o erro pode estar no texto, como na Lei 11.158/2019
        with self.assertRaisesRegex(ValueError, "não concordam"):
            self.data(sem_nota, "2021-12-23", "2021-12-24")

    def test_fecho_e_ficha_contra_a_epigrafe(self):
        corpo = self.corpo("23 DE OUTUBRO DE 2021", "23 de novembro de 2021")
        data, origem, campos = self.data(corpo, "2021-11-23", "2021-11-24")
        self.assertEqual((data, origem), ("2021-11-23", "do fecho"))
        self.assertEqual(campos, {"data_na_epigrafe_da_fonte": "2021-10-23", "observacao_data":
                                  "Data do fecho do texto e da ficha do SIL; a epígrafe traz 23 de outubro de 2021."})
        # dois dados diferentes: o texto só traz os artigos que a Câmara promulgou depois (Lei 7.639/1999)
        with self.assertRaisesRegex(ValueError, "não concordam"):
            self.data(self.corpo("27 DE JANEIRO DE 2021", "29 de março de 2021"), "2021-03-29", "2021-04-01")

    def test_texto_de_outra_lei(self):
        corpo = self.corpo("23 DE NOVEMBRO DE 2021", "23 de novembro de 2021").replace("11.327", "11.372")
        with self.assertRaisesRegex(ValueError, "Lei 11372.*não confere com a ficha 11327/2021"):
            self.data(corpo, "2021-11-23", "2021-11-24")

    def test_publicacao_das_partes_vetadas_nao_e_a_da_lei(self):
        corpo = self.corpo("17 DE DEZEMBRO DE 2024", "17 de dezembro de 2024")
        nota = corpo + "***Art. 3º promulgado em 30/12/2024 e publicado em 31/12/2024***\n"
        casos = ((corpo, "2024-12-17", "2024-12-17", "2024-12-31", "2024-12-31"),  # a data é a da ficha
                 (corpo, "2024-12-17", "2024-11-17", "2024-12-18", "2024-12-18"),  # a ficha erra só a data
                 (corpo, "2024-12-17", "2025-02-10", "2025-02-11", None),
                 (nota, "2024-12-17", "2024-12-30", "2024-12-31", None))  # 14 dias depois, mas a nota diz de que é
        for texto, data, cadastro, publicacao, certa in casos:
            with self.subTest(cadastro=cadastro):
                self.assertEqual(cmbh_sil.publicacao_da_norma(texto, data, cadastro, publicacao), certa)

    def test_publicada_logo(self):
        for publicacao, logo in (("2021-11-23", True), ("2021-12-08", True), ("2021-12-09", False),
                                 ("2021-11-22", False), (None, False)):
            with self.subTest(publicacao):
                self.assertEqual(cmbh_sil.publicada_logo("2021-11-23", publicacao), logo)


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

    def test_epigrafe_com_erro_de_digitacao(self):
        # como estão no SIL: falta o "Nº", um "de" ou um espaço, o número tem espaço, o ano tem ponto ou o mês, acento
        casos = {
            "DECRETO 4.492, DE 22 DE JULHO DE 1983": (4492, 1983, "1983-07-22"),
            "DECRETO 7318 DE 10 DE AGOSTO DE 1992": (7318, 1992, "1992-08-10"),
            "DECRETO Nº 11. 840, DE 26 DE OUTUBRO DE 2004": (11840, 2004, "2004-10-26"),
            "DECRETO Nº 4.838, 26 DE OUTUBRO DE 1984": (4838, 1984, "1984-10-26"),
            "DECRETO Nº 13.969,DE 7 DE MAIO DE 2010": (13969, 2010, "2010-05-07"),
            "DECRETO Nº 5.550, DE24 DE DEZEMBRO DE 1986": (5550, 1986, "1986-12-24"),
            "DECRETO Nº 18.514, DE 16DE NOVEMBRO DE 2023": (18514, 2023, "2023-11-16"),
            "DECRETO Nº 13.789, DE 1º DEZEMBRO DE 2009": (13789, 2009, "2009-12-01"),
            "DECRETO Nº 12.204, DE 24 OUTUBRO DE 2005": (12204, 2005, "2005-10-24"),
            "DECRETO Nº 15.686, DE 18 DESETEMBRO DE 2014": (15686, 2014, "2014-09-18"),
            "DECRETO Nº 15.622, DE 21 DE JULHO DE2014": (15622, 2014, "2014-07-21"),
            "DECRETO Nº 19.118, DE 23 DE MAIO 2025": (19118, 2025, "2025-05-23"),
            "DECRETO Nº 7.366, DE 29 DE SETEMBRO DE 1.992": (7366, 1992, "1992-09-29"),
            "DECRETO Nº 1.500, DE 2 DE AGÔSTO DE 1967": (1500, 1967, "1967-08-02"),
            "DECREDO Nº 6352, DE 5 DE OUTUBRO DE 1989": (6352, 1989, "1989-10-05"),
        }
        for epigrafe, (numero, ano, data) in casos.items():
            with self.subTest(epigrafe):
                corpo = f"**{epigrafe}**\n\n**Altera o Decreto nº 1.234, de 5 de março de 1981.**\n"
                self.assertEqual(cmbh_sil.data_da_norma(corpo, self.DECRETO, numero, ano), (data, "da epígrafe", {}))
        # o sumário vem antes da epígrafe do 5.616/1987, que abre uma linha muito depois do começo do texto
        sumario = "**SUMÁRIO**\n\n" + "PARTE I – Das disposições preliminares – art. 1º\n\n" * 30
        epigrafe = "**DECRETO Nº 5.616, DE 15 DE MAIO DE 1987**\n\nO Prefeito decreta:\n"
        self.assertEqual(cmbh_sil.data_da_epigrafe(sumario + epigrafe, self.DECRETO, 5616, 1987), "1987-05-15")
        with self.assertRaisesRegex(ValueError, "não encontrada"):
            cmbh_sil.data_da_epigrafe(sumario + "Aprovado pelo " + epigrafe, self.DECRETO, 5616, 1987)

    def test_fecho_corrige_um_dado_errado_da_epigrafe(self):
        def norma(epigrafe, fecho):
            return f"**DECRETO Nº 11.200, DE {epigrafe}**\n\nO Prefeito decreta:\n\nBelo Horizonte, {fecho}\n\nO Prefeito\n"

        data, origem, campos = cmbh_sil.data_da_norma(norma("4 DE DEZEMBRO DE 2000", "4 de dezembro de 2002"),
                                                      self.DECRETO, 11200, 2002)
        self.assertEqual((data, origem, campos["data_na_epigrafe_da_fonte"]), ("2002-12-04", "do fecho", "2000-12-04"))
        self.assertEqual(campos["observacao_data"], "Data do fecho do texto; a epígrafe traz 4 de dezembro de 2000.")
        # o mês com letra errada não é data: o cabeçalho só diz que a epígrafe tem o erro
        data, origem, campos = cmbh_sil.data_da_norma(norma("28 DE NOVEMBO DE 2002", "28 de novembro de 2002"),
                                                      self.DECRETO, 11200, 2002)
        self.assertEqual((data, origem), ("2002-11-28", "do fecho"))
        self.assertEqual(campos, {"observacao_data": "Data do fecho do texto; a epígrafe tem erro de digitação."})
        # o fecho não serve quando difere em dois dados, quando o ano dele não é o da ficha ou quando falta
        for epigrafe, fecho in (("4 DE DEZEMBRO DE 2000", "5 de dezembro de 2002"), ("4 DE DEZEMBRO DE 2000", ""),
                                ("29 DE NOVEMBRO DE 1998", "29 de novembro de 1998")):
            with self.subTest(epigrafe=epigrafe, fecho=fecho), self.assertRaisesRegex(ValueError, "ficha 11200/2002"):
                cmbh_sil.data_da_norma(norma(epigrafe, fecho), self.DECRETO, 11200, 2002)

    def test_ficha_com_o_ano_anterior(self):
        corpo = ("**DECRETO Nº 18.601, DE 8 DE JANEIRO DE 2024**\n\nO prefeito decreta:\n\n"
                 "Belo Horizonte, 8 de janeiro de 2024.\n")
        data, origem, campos = cmbh_sil.data_da_norma(corpo, self.DECRETO, 18601, 2023)
        self.assertEqual((data, origem, campos["ano_na_fonte"]), ("2024-01-08", "da epígrafe", "2023"))
        # sem o fecho que confirme, ou com a ficha de anos antes, o texto pode ser de outra norma
        for texto, ano in ((corpo.split("Belo Horizonte")[0], 2023), (corpo, 2014)):
            with self.subTest(ano=ano), self.assertRaisesRegex(ValueError, "não confere com a ficha"):
                cmbh_sil.data_da_norma(texto, self.DECRETO, 18601, ano)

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

    def test_segunda_passada_so_nas_falhas(self):
        import json
        import tempfile
        from types import SimpleNamespace
        pedidos = []

        def pesquisar_numerada(rede, especie, numero, anos):
            pedidos.append((numero, anos[0]))
            return (2024, {"titulo": f"Decreto - {numero}/2023", "ementa": "Abre créditos.", "promulgacao": None,
                           "fonte": f"f/{numero}", "docs": [{"nome": f"dec{numero}.doc", "url": f"u/{numero}",
                                                             "id": f"id{numero}"}]}) if numero != 18521 else (None, None)

        def converter(bruto, url):
            numero = url.split("/")[1]
            corpo = self.CORPO.replace("19.679, DE 31 DE JULHO DE 2026", "18.601, DE 8 DE JANEIRO DE 2024")
            return corpo + "\nBelo Horizonte, 8 de janeiro de 2024.\n" if numero == "18601" else self.CORPO, None

        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            pasta = raiz / "municipais/_fonte/capitais/belo-horizonte/decretos"
            pasta.mkdir(parents=True)
            (raiz / "ibge.json").write_text("[]")
            falhas = [{"numero": 18521, "anos_tentados": [2023, 2022], "status": "ausente"},
                      {"numero": 18601, "ano": 2023, "status": "materializacao"},
                      {"numero": 18600, "ano": 2023, "status": "materializacao"},
                      {"numero": 18060, "ano": 2022, "status": "materializacao"}]
            (pasta / "_falhas.jsonl").write_text("".join(json.dumps(f) + "\n" for f in falhas))
            (pasta / "decretos-18060-2022.manifesto.json").write_text("{}")  # já resolvida
            with patch.object(cmbh_sil, "RAIZ", raiz), \
                    patch.object(cmbh_sil, "pesquisar_numerada", pesquisar_numerada), \
                    patch.object(cmbh_sil, "ibge_bh", return_value=(raiz / "ibge.json", "Belo Horizonte", "MG",
                                                                    "belo-horizonte")), \
                    patch.object(cmbh_sil, "baixar", return_value=cmbh_sil.OLE + b"doc"), \
                    patch.object(cmbh_sil, "converter_oficial", converter), patch("builtins.print"):
                ritmo = cmbh_sil.materializar_numeradas(
                    self.DECRETO, ano_min=1900, ano_max=2026, so_falhas=True,
                    rede=SimpleNamespace(limite=SimpleNamespace(intervalo=10)))
            # a ficha é de 2023, e o decreto, de 2024: vai para a pasta do ano certo
            md = (raiz / "municipais/MG/belo-horizonte/decretos/2024/decretos-18601-2024.md").read_text()
            self.assertTrue((pasta / "decretos-18601-2024.manifesto.json").exists())
            penultima, ultima = map(json.loads, (pasta / "_falhas.jsonl").read_text().splitlines()[-2:])
            self.assertTrue((pasta / "_ritmo-1900-2026-falhas.json").exists())
        self.assertEqual(pedidos[1:], [(18601, 2023), (18600, 2023), (18521, 2023)])  # a primeira é a do ponto de partida
        self.assertEqual(ritmo["gravados"], 1)
        self.assertIn('data: "2024-01-08"', md)
        self.assertIn('ano_na_fonte: "2023"', md)
        self.assertEqual((ultima["numero"], ultima["status"]), (18521, "ausente"))
        self.assertEqual((penultima["numero"], penultima["ementa_sil"]), (18600, "Abre créditos."))

    def test_segunda_passada_traz_os_anexos_que_faltaram(self):
        import json
        import tempfile
        from types import SimpleNamespace
        url = cmbh_sil.url_download

        def falha(numero, nome, id_doc, status="anexo"):
            return {"numero": numero, "ano": 1991, "status": status, "arquivo_sil": nome, "motivo": f"HTTP 200 {url(id_doc)}"}

        with tempfile.TemporaryDirectory() as tmp, patch.object(cmbh_sil, "RAIZ", Path(tmp)), patch("builtins.print"):
            pasta, falhas = Path(tmp) / "decretos", Path(tmp) / "decretos/_falhas.jsonl"
            pasta.mkdir()
            falhas.write_text("".join(json.dumps(f) + "\n" for f in [
                falha(6942, "dec6942-anexo.jpg", "a1"), falha(15201, "dec15201 - anexo.doc", "a2"), falha(7000, "Mapa.jpg", "a3"),
                falha(7001, "Mapa.jpg", "a4"), falha(7002, "dec7002.doc", "a5", "materializacao")]))
            for n, anexos in (6942, []), (15201, []), (7000, [{"nome": "Mapa.jpg"}]), (7002, []):  # a 7001 não foi gravada
                (pasta / f"decretos-{n}-1991.manifesto.json").write_text(json.dumps({"slug": f"decretos-{n}-1991", "anexos": anexos}))
            pedidos = []

            def get(endereco, **_):
                pedidos.append(endereco)
                return 200, b"\xff\xd8\xffmapa" if endereco == url("a1") else b"<html>erro</html>", None

            self.assertEqual(cmbh_sil.repassar_anexos(SimpleNamespace(get=get), self.DECRETO, pasta, falhas), 1)
            self.assertEqual(pedidos, [url("a1"), url("a2")])
            anexo, = json.loads((pasta / "decretos-6942-1991.manifesto.json").read_text())["anexos"]
            self.assertEqual((anexo["nome"], anexo["sil_id_doc_da_norma"], anexo["bytes"], anexo["arquivo_fonte"]),
                             ("dec6942-anexo.jpg", "a1", 7, "decretos/dec6942-anexo.jpg"))
            self.assertEqual((Path(tmp) / anexo["arquivo_fonte"]).read_bytes(), b"\xff\xd8\xffmapa")
            self.assertIn("17 bytes que começam por b'<html>erro</'", json.loads(falhas.read_text().splitlines()[-1])["motivo"])
            # outra passada pede só o que continua faltando
            self.assertEqual(cmbh_sil.repassar_anexos(SimpleNamespace(get=get), self.DECRETO, pasta, falhas), 0)
            self.assertEqual(pedidos[2:], [url("a2")])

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
