"""Filtros do coletor do Paraná e parada limpa quando a fonte recusa o acesso; não usam a rede."""
import gzip
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import comum  # noqa: E402
import pr  # noqa: E402

LISTA = [
    {"codAto": "1", "tipo": "1", "ano": "2024"},
    {"codAto": "2", "tipo": "1", "ano": "2019"},
    {"codAto": "3", "tipo": "11", "ano": "2024"},
    {"codAto": "4", "tipo": "10"},  # Constituição: sem ano
]


class Filtros(unittest.TestCase):
    def test_faixa_de_anos(self):
        self.assertEqual(pr.faixa_de_anos("2024"), {2024})
        self.assertEqual(pr.faixa_de_anos("2020-2022"), {2020, 2021, 2022})

    def test_tipo_por_pasta_ou_codigo(self):
        self.assertEqual(pr.codigos_de_tipo("leis-ordinarias"), {"1"})
        self.assertEqual(pr.codigos_de_tipo("1, decretos"), {"1", "11"})
        with self.assertRaises(ValueError):
            pr.codigos_de_tipo("leis-ordinarias,inexistente")

    def test_filtrar(self):
        self.assertEqual([i["codAto"] for i in pr.filtrar(LISTA, {"1"}, None)], ["1", "2"])
        self.assertEqual([i["codAto"] for i in pr.filtrar(LISTA, None, {2024})], ["1", "3"])
        self.assertEqual([i["codAto"] for i in pr.filtrar(LISTA, {"1"}, {2024})], ["1"])
        self.assertEqual(len(pr.filtrar(LISTA)), 4)


class Cobertura(unittest.TestCase):
    def test_fecha_quando_md_ou_falha_cobrem_o_indice(self):
        r = pr.cobertura(["10", "20", "30"], ["10"], ["30"])
        self.assertEqual(r["indice"], 3)
        self.assertEqual(r["md"], 1)
        self.assertEqual(r["falhas"], 1)
        self.assertEqual(r["faltando"], ["20"])

    def test_normaliza_int_e_str_e_ignora_falha_fora_do_indice(self):
        r = pr.cobertura([1, 2], ["1", "2"], ["99"])
        self.assertEqual(r["faltando"], [])
        self.assertEqual(r["falhas"], 0)
        self.assertEqual(r["md"], 2)


class Recusa(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        pr.RECUSADO.clear()
        self.addCleanup(pr.RECUSADO.clear)
        p = patch.object(pr, "RAIZ_ESTADUAIS", self.tmp.name)
        p.start()
        self.addCleanup(p.stop)
        p = patch.object(pr, "caminhos", lambda uf, pasta, ano, slug: (
            os.path.join(self.tmp.name, uf, pasta, str(ano), slug + ".md"),
            os.path.join(self.tmp.name, uf, "_fonte", pasta, str(ano), slug + ".html.gz")))
        p.start()
        self.addCleanup(p.stop)
        self.it = {"codAto": "77", "tipo": "1", "ano": "2024", "epigrafe": "Lei 21.926 - 11 de Abril de 2024", "ementa": "x"}

    def test_primeira_recusa_liga_o_sinal_e_os_demais_nao_vao_a_rede(self):
        chamadas = []

        def get(url, **kw):
            chamadas.append(url)
            return 403, b"", ""

        with patch.object(pr.rede, "get", get):
            self.assertEqual(pr.processar(self.it), ("bloqueado", None))
            self.assertTrue(pr.RECUSADO.is_set())
            self.assertEqual(pr.processar({**self.it, "codAto": "78"}), ("bloqueado", None))
        self.assertEqual(len(chamadas), 1)

    def test_429_tambem_interrompe(self):
        def get(url, **kw):
            raise RuntimeError(f"falhou após 1 tentativas: {url}: HTTP Error 429: Too Many Requests")

        with patch.object(pr.rede, "get", get):
            self.assertEqual(pr.processar(self.it), ("bloqueado", None))
        self.assertTrue(pr.RECUSADO.is_set())

    def test_documento_em_cache_nao_depende_da_rede(self):
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Lei 21.926 - 11 de Abril de 2024</h3><p>Art. 1º Esta Lei entra em vigor na data de sua "
                "publicação, revogadas as disposições em contrário.</p></form></body></html>")
        with open(os.path.join(pasta, "77.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        pr.RECUSADO.set()
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            status, extra = pr.processar(self.it)
        self.assertEqual((status, extra), ("ok", None))
        gravado = os.path.join(self.tmp.name, "PR", "leis-ordinarias", "2024", "lei-21926-2024-id77.md")
        self.assertTrue(os.path.exists(gravado))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("data: 2024-04-11", texto)
        self.assertIn("Esta Lei entra em vigor na data de sua publicação", texto)

    def test_mes_com_acento_historico_preenche_data(self):
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Lei 4057 - 28 de Agôsto de 1959</h3><p>Art. 1º Esta Lei entra em vigor na data de sua "
                "publicação, revogadas as disposições em contrário.</p></form></body></html>")
        with open(os.path.join(pasta, "12388.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "12388", "tipo": "1", "ano": "1959", "epigrafe": "Lei 4057 - 28 de Agôsto de 1959", "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            self.assertEqual(pr.processar(it), ("ok", None))
        gravado = os.path.join(self.tmp.name, "PR", "leis-ordinarias", "1959", "lei-4057-1959-id12388.md")
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("data: 1959-08-28", texto)

    def test_dia_primeiro_com_ordinal_mantem_numero_e_data(self):
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Lei 23.440 - 1º de setembro de 2026</h3><p>Art. 1º Esta Lei entra em vigor na data de sua "
                "publicação, revogadas as disposições em contrário.</p></form></body></html>")
        with open(os.path.join(pasta, "88.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "88", "tipo": "1", "ano": "2026", "epigrafe": "Lei 23.440 - 1º de setembro de 2026", "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            self.assertEqual(pr.processar(it), ("ok", None))
        gravado = os.path.join(self.tmp.name, "PR", "leis-ordinarias", "2026", "lei-23440-2026-id88.md")
        self.assertTrue(os.path.exists(gravado), os.listdir(os.path.join(self.tmp.name, "PR", "leis-ordinarias", "2026")))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("data: 2026-09-01", texto)
        self.assertIn('numero: "23.440"', texto)

    def test_ano_truncado_no_titulo_vem_da_linha_de_publicacao(self):
        # Recorte do codAto 246891 (20/11/2026): a fonte imprime "201" no título de um decreto de 2021.
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Decreto 7381 - 19 de Abril de 201</h3><p>Publicado no Diário Oficial nº. 10917 de 19 de "
                "Abril de 2021</p><p>DECRETA:</p><p>Art. 1º Fica exonerada, a pedido, a partir de 25 de fevereiro de 2021, a "
                "servidora.</p></form></body></html>")
        with open(os.path.join(pasta, "246891.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "246891", "tipo": "11", "ano": "2021", "epigrafe": "Decreto 7381 - 19 de Abril de 201", "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            self.assertEqual(pr.processar(it), ("ok", None))
        gravado = os.path.join(self.tmp.name, "PR", "decretos", "2021", "dec-7381-2021-id246891.md")
        self.assertTrue(os.path.exists(gravado), os.listdir(os.path.join(self.tmp.name, "PR", "decretos", "2021")))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("data: 2021-04-19", texto)
        self.assertIn('numero: "7381"', texto)
        self.assertIn('titulo: "Decreto 7381 - 19 de Abril de 201"', texto)  # o título fica como a fonte o imprime

    def test_ano_truncado_sem_publicacao_coerente_fica_sem_data(self):
        titulo = "Decreto 7381 - 19 de Abril de 201"
        self.assertEqual(pr.data_da_epigrafe(titulo, "<p>Publicado no Diário Oficial nº. 10917 de 19 de Abril de 2021</p>"),
                         "2021-04-19")
        self.assertEqual(pr.data_da_epigrafe("Decreto 6270 - 25 de Novembro de 200",
                                             "<p>Publicado no Diário Oficial nº. 10818 de 25 de Novembro de 2020</p>"),
                         "2020-11-25")
        self.assertEqual(pr.data_da_epigrafe("Decreto 10655 - 1 de Abril de 202",
                                             "<p>Publicado no Diário Oficial nº. 11149 de 1 de Abril de 2022</p>"),
                         "2022-04-01")
        # codAto 208602 (21/11/2026): o ato é de um dia, a publicação, do seguinte
        self.assertEqual(pr.data_da_epigrafe("Decreto 11318 - 10 de Outubro de 208",
                                             "<p>Publicado no Diário Oficial nº. 10293 de 11 de Outubro de 2018</p>"),
                         "2018-10-10")
        # ato de dezembro publicado em janeiro: o ano truncado é o do ano anterior à publicação
        self.assertEqual(pr.data_da_epigrafe("Decreto 1 - 30 de Dezembro de 201",
                                             "<p>Publicado no Diário Oficial nº. 1 de 4 de Janeiro de 2020</p>"),
                         "2019-12-30")
        sem_data = {
            "sem linha de publicação": "<p>Art. 1º Fica exonerada a partir de 19 de abril de 2021.</p>",
            "publicação antes do ato": "<p>Publicado no Diário Oficial nº. 10917 de 18 de Abril de 2021</p>",
            "publicação mais de 60 dias depois": "<p>Publicado no Diário Oficial nº. 10917 de 19 de Julho de 2021</p>",
            "ano que não é o truncado": "<p>Publicado no Diário Oficial nº. 10917 de 19 de Abril de 2023</p>",
            "data longe da linha": "<p>Publicado no Diário Oficial nº. 10917.</p><p>" + "x " * 40 + "de 19 de Abril de 2021</p>",
        }
        for caso, trecho in sem_data.items():
            with self.subTest(caso):
                self.assertEqual(pr.data_da_epigrafe(titulo, trecho), "")

    def test_ano_truncado_com_o_mes_errado_vem_do_fecho(self):
        # codAto 33034 (02/12/2026): "21 de Janeiro de 994" no título de um decreto de 21 de setembro de 1994
        titulo = "Decreto 4042 - 21 de Janeiro de 994"
        publicado = "<p>Publicado no Diário Oficial nº. 4359 de 4 de Outubro de 1994</p>"
        fecho = "<p>Curitiba, em 21 de setembro de 1994, 173º da Independência e 106º da República</p>"
        self.assertEqual(pr.data_da_epigrafe(titulo, publicado + fecho), "1994-09-21")
        sem_data = {
            "sem fecho": publicado,
            "fecho de outro dia": publicado + fecho.replace("21 de setembro", "22 de setembro"),
            "fecho de ano que não é o truncado": (publicado + fecho).replace("1994", "1995"),
            "publicação mais de 60 dias depois": publicado.replace("Outubro", "Dezembro") + fecho,
        }
        for caso, trecho in sem_data.items():
            with self.subTest(caso):
                self.assertEqual(pr.data_da_epigrafe(titulo, trecho), "")

    def test_epigrafe_de_quatro_digitos_nao_depende_da_publicacao(self):
        self.assertEqual(pr.data_da_epigrafe("Lei 4057 - 28 de Agôsto de 1959"), "1959-08-28")
        self.assertEqual(pr.data_da_epigrafe("Decreto 12323 - 18 de Dezembro de 2025 - REPUBLICADO",
                                             "<p>Publicado no Diário Oficial nº. 1 de 2 de Janeiro de 2026</p>"), "2025-12-18")
        self.assertEqual(pr.data_da_epigrafe("Decreto 1 - 31 de Fevereiro de 2021"), "")
        self.assertEqual(pr.data_da_epigrafe("Decreto 1 - 1 de Janeiro de 2999"), "")

    def test_epigrafe_sem_hifen_grava_numero_e_data(self):
        # Recorte do codAto 218355 (21/11/2026): "de" no lugar do hífen entre o número e a data
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Decreto 972 de 02 de abril de 2019</h3><p>Publicado no Diário Oficial nº. 10407 de 2 de "
                "Abril de 2019</p><p>Art. 1º Fica nomeado o servidor para o cargo em comissão.</p></form></body></html>")
        with open(os.path.join(pasta, "218355.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "218355", "tipo": "11", "ano": "2019", "epigrafe": "Decreto 972 de 02 de abril de 2019", "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            self.assertEqual(pr.processar(it), ("ok", None))
        gravado = os.path.join(self.tmp.name, "PR", "decretos", "2019", "dec-972-2019-id218355.md")
        self.assertTrue(os.path.exists(gravado), os.listdir(os.path.join(self.tmp.name, "PR", "decretos", "2019")))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn('numero: "972"', texto)
        self.assertIn("data: 2019-04-02", texto)

    def test_dia_colado_ao_de_mantem_numero_e_data(self):
        # codAto 57230 (24/11/2026): "29de Novembro", sem o espaço depois do dia
        epigrafe = "Decreto 8884 - 29de Novembro de 2010"
        self.assertEqual(pr.NUMERO_EPIGRAFE.search(epigrafe).group(1), "8884")
        self.assertEqual(pr.data_da_epigrafe(epigrafe), "2010-11-29")
        self.assertEqual(pr.data_da_epigrafe("Decreto 7381 - 19de Abril de 201",
                                             "<p>Publicado no Diário Oficial nº. 1 de 19 de Abril de 2021</p>"), "2021-04-19")
        # o "de" continua sendo palavra inteira: "29dezembro" não vira dia 29 de "zembro"
        self.assertIsNone(pr.NUMERO_EPIGRAFE.search("Decreto 8884 - 29dezembro de 2010"))

    def test_numero_de_epigrafe_fora_do_padrao(self):
        # Formas reais da Casa Civil (21/11/2026), lidas só quando "Número - dia de mês de ano" não casa
        casos = {
            "Decreto 972 de 02 de abril de 2019": "972",
            "Portaria 22 - CCG - 09 de Julho de 2019": "22",
            "Resolução Conjunta 01 CC/CM - 21 de Fevereiro de 2020": "01",
            "Resolução CC 1235 - REPUBLICADA - 06 de Junho de 2025": "1235",
            "Resolução Conjunta 05/2025 CC/PGE/SEFA/SEPL/SEIA - 21 de Maio de 2025": "5",
            "RESOLUÇÃO CONUNTA CC/SGI Nº 02": "2",
            "Resolução Conjunta CC / DETRAN N.º 01/2023": "1",
            "Resolução Conjunta nº 09/2013 - PGE/PARANAPREVIDENCIA - 18 de Fevereiro de 2013": "9",
            "Resolução Conjunta 001/2018 SEMA/IAP/SEAB/ADAPAR/CC - 12 de Dezembro de 2018": "1",
            "Resolução Conjunta SOT/SEAB/SEDEST/SETI/SEIC/IDR/IAT/ADAPAR - 001 16/07/2025": "1",
            "Constituição do Estado do Paraná": "",
        }
        for epigrafe, numero in casos.items():
            with self.subTest(epigrafe):
                self.assertIsNone(pr.NUMERO_EPIGRAFE.search(epigrafe))
                self.assertEqual(pr.numero_de_reserva(epigrafe), numero)

    def test_mes_com_codificacao_perdida(self):
        # codAto 233268: o "ç" de março chega como "ï¿½"
        self.assertEqual(pr.data_da_epigrafe("Portaria 38 - 26 de Marï¿½o de 2020"), "2020-03-26")
        self.assertEqual(pr.NUMERO_EPIGRAFE.search(pr.consertar_mes("Portaria 38 - 26 de Marï¿½o de 2020")).group(1), "38")

    def test_data_numerica_ou_do_fecho_quando_a_epigrafe_nao_traz_por_extenso(self):
        self.assertEqual(pr.data_da_epigrafe("Resolução Conjunta SOT/SEAB/ADAPAR - 001 16/07/2025"), "2025-07-16")
        publicado = "<p>Publicado no Diário Oficial nº. 11081 de 20 de Dezembro de 2021</p>"
        # codAto 257959: o fecho tachado também dá a data do ato
        fecho = "<p><strike>Curitiba, 20 de dezembro de 2021.</strike></p>"
        self.assertEqual(pr.data_da_epigrafe("RESOLUÇÃO CONUNTA CC/SGI Nº 02", publicado + fecho), "2021-12-20")
        sem_data = {
            "sem fecho": publicado,
            "sem linha de publicação": fecho,
            "publicação mais de 60 dias depois": publicado + "<p>Curitiba, 1 de setembro de 2021.</p>",
            "publicação antes do fecho": publicado + "<p>Curitiba, 21 de dezembro de 2021.</p>",
        }
        for caso, trecho in sem_data.items():
            with self.subTest(caso):
                self.assertEqual(pr.data_da_epigrafe("RESOLUÇÃO CONUNTA CC/SGI Nº 02", trecho), "")

    def test_ano_impossivel_na_epigrafe_vem_do_fecho(self):
        # codAto 177146 (21/11/2026): "5017" no título de um decreto de 2017
        titulo = "Decreto 7400 - 18 de Julho de 5017"
        publicado = "<p>Publicado no Diário Oficial nº. 9989 de 19 de Julho de 2017</p>"
        fecho = "<p>Curitiba, em 18 de julho de 2017, 196º da Independência e 129º da República.</p>"
        self.assertEqual(pr.data_da_epigrafe(titulo, publicado + fecho), "2017-07-18")
        sem_data = {
            "sem fecho": publicado,
            "fecho de outro dia": publicado + fecho.replace("18 de julho", "17 de julho"),
            "publicação mais de 60 dias depois": publicado.replace("Julho", "Outubro") + fecho,
        }
        for caso, trecho in sem_data.items():
            with self.subTest(caso):
                self.assertEqual(pr.data_da_epigrafe(titulo, trecho), "")

    def test_epigrafe_desmentida_pela_publicacao_e_pelo_fecho_fica_retida(self):
        # codAto 384836 (24/11/2026): decreto de 2025 que a fonte intitula com 2026 e lista nos dois anos
        titulo = "Decreto 10935 - 14 de Agosto de 2026"
        publicado = "<p>Publicado no Diário Oficial nº. 12083 de 9 de Fevereiro de 2026</p>"
        fecho = "<p>Curitiba, 14 de Agosto de 2025, 204º da Independência e 137º da República.</p>"
        self.assertEqual(
            pr.epigrafe_desmentida(titulo, publicado + fecho),
            {"motivo": pr.EPIGRAFE_DESMENTIDA, "epigrafe": "2026-08-14", "publicacao": "2026-02-09",
             "fecho": "14 de Agosto de 2025"})
        segue = {
            "fecho no ano da epígrafe (o erro é da linha da publicação)": publicado + fecho.replace("2025", "2026"),
            "sem fecho": publicado,
            "publicação depois da epígrafe": publicado.replace("Fevereiro", "Setembro") + fecho,
            "publicação no dia da epígrafe": publicado.replace("9 de Fevereiro", "14 de Agosto") + fecho,
        }
        for caso, trecho in segue.items():
            with self.subTest(caso):
                self.assertIsNone(pr.epigrafe_desmentida(titulo, trecho))

        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta, exist_ok=True)
        html = (f"<html><body><h3>{titulo}</h3>{publicado}<p>DECRETA:</p><p>Art. 1º Fica aberto um crédito suplementar "
                f"ao Orçamento Geral do Estado.</p>{fecho}</form></body></html>")
        with open(os.path.join(pasta, "384836.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "384836", "tipo": "11", "ano": "2026", "epigrafe": titulo, "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "listado_em", return_value=False):
            status, extra = pr.processar(it)
        self.assertEqual(status, "sem_texto")
        self.assertEqual(extra["codAto"], "384836")
        self.assertEqual(extra["motivo"], pr.EPIGRAFE_DESMENTIDA)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "PR", "decretos", "2026")))

    def test_epigrafe_de_ano_anterior_ao_fecho_com_as_eras_e_datada_pelo_fecho_ou_fica_retida(self):
        # codAto 221895 (28/11/2026): Decreto 1.798 de 2019 que a fonte data de 2016 no título e na publicação
        titulo = "Decreto 1798 - 25 de Junho de 2016"
        publicado = "<p>Publicado no Diário Oficial nº. 10465 de 27 de Junho de 2016</p>"
        fecho = "<p>Curitiba, em 25 de junho de 2019, 198&ordm; da Independ&ecirc;ncia e 131&ordm; da Rep&uacute;blica.</p>"
        self.assertIsNone(pr.epigrafe_desmentida(titulo, publicado + fecho))
        self.assertEqual(
            pr.epigrafe_de_ano_anterior_ao_fecho(titulo, publicado + fecho),
            {"motivo": pr.EPIGRAFE_DE_ANO_ANTERIOR, "epigrafe": "2016-06-25", "fecho": "25 de junho de 2019"})
        # codAto 50652: o ordinal das eras vem com o sinal de grau
        self.assertEqual(
            pr.epigrafe_de_ano_anterior_ao_fecho(
                "Decreto 5078 - 07 de Julho de 2008",
                "<p>Curitiba, em 7 de julho de 2009, 188° da Independência e 121° da República.</p>")["fecho"],
            "7 de julho de 2009")
        segue = {
            "fecho no ano da epígrafe": publicado + fecho.replace("2019", "2016").replace("198", "195").replace("131", "128"),
            "sem fecho": publicado,
            "fecho de ano posterior sem as eras": publicado + "<p>Curitiba, em 25 de junho de 2019.</p>",
            # codAto 131075: "2104" no fecho de um decreto de 2014, com as eras de 2014
            "eras no ano da epígrafe (o erro é do fecho)":
                publicado + fecho.replace("2019", "2106").replace("198", "195").replace("131", "128"),
            "eras que não dão o ano do fecho": publicado + fecho.replace("198", "197"),
            "fecho de ano anterior (a página não diz qual vale)":
                publicado + fecho.replace("2019", "2015").replace("198", "194").replace("131", "127"),
            "outro fecho da página traz o ano da epígrafe": publicado + fecho + "<p>Curitiba, 25 de junho de 2016.</p>",
        }
        for caso, trecho in segue.items():
            with self.subTest(caso):
                self.assertIsNone(pr.epigrafe_de_ano_anterior_ao_fecho(titulo, trecho))

        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta, exist_ok=True)
        html = (f"<html><body><h3>{titulo}</h3>{publicado}<p>DECRETA:</p><p>Art. 1º Fica efetuado um remanejamento "
                f"no Orçamento Fiscal do Estado.</p>{fecho}</form></body></html>")
        with open(os.path.join(pasta, "221895.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        # o fecho tem o dia e o mês da epígrafe: só o ano saiu errado, e o fecho data o ato
        self.assertEqual(pr.data_pelo_fecho(titulo, publicado + fecho, "2016"), ("2019-06-25", "2019"))
        self.assertEqual(pr.data_pelo_fecho(titulo, publicado + fecho, None), ("2019-06-25", "2019"))
        sem_data = {
            "fecho de outro dia": (publicado + fecho.replace("25 de junho", "24 de junho"), "2016"),
            "fecho de outro mês": (publicado + fecho.replace("junho", "julho"), "2016"),
            "listagem num terceiro ano": (publicado + fecho, "2017"),
            "sem fecho": (publicado, "2016"),
        }
        for caso, (trecho, ano) in sem_data.items():
            with self.subTest(caso):
                self.assertIsNone(pr.data_pelo_fecho(titulo, trecho, ano))
        it = {"codAto": "221895", "tipo": "11", "ano": "2016", "epigrafe": titulo, "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            self.assertEqual(pr.processar(it), ("ok", None))
            # o lote do ano em que a fonte lista o ato reconhece o arquivo gravado no ano do fecho
            self.assertEqual(pr.processar(it), ("pulado", None))
        with open(os.path.join(self.tmp.name, "PR", "decretos", "2019", "dec-1798-2019-id221895.md"), encoding="utf-8") as f:
            texto = f.read()
        for linha in ('titulo: "Decreto 1798 - 25 de Junho de 2016"\n', "data: 2019-06-25\n",
                      'data_na_epigrafe_da_fonte: "2016-06-25"\n'):
            self.assertIn(linha, texto)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "PR", "decretos", "2016")))
        # o fecho de outro dia não data o ato: segue retido, sem arquivo
        with open(os.path.join(pasta, "221896.html.gz"), "wb") as f:
            f.write(gzip.compress(html.replace("25 de junho de 2019", "24 de junho de 2019").encode("utf-8")))
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")):
            status, extra = pr.processar({**it, "codAto": "221896"})
        self.assertEqual(status, "sem_texto")
        self.assertEqual(extra, {"codAto": "221896", "motivo": pr.EPIGRAFE_DE_ANO_ANTERIOR, "epigrafe": "2016-06-25",
                                 "fecho": "24 de junho de 2019"})
        self.assertEqual(os.listdir(os.path.join(self.tmp.name, "PR", "decretos", "2019")), ["dec-1798-2019-id221895.md"])

    def test_epigrafe_de_ano_diferente_da_listagem_e_do_fecho_e_datada_pelo_fecho_ou_fica_retida(self):
        # codAto 58749 (28/11/2026): decreto de 29/12/2010, listado só em 2010, que a fonte intitula com a data da publicação
        titulo = "Decreto 9153 - 07 de Janeiro de 2011"
        publicado = "<p>Publicado no Diário Oficial nº. 8379 de 7 de Janeiro de 2011</p>"
        fecho = "<p>Curitiba, em 29 de dezembro de 2010, 189º da Independência e 122º da República.</p>"
        self.assertIsNone(pr.epigrafe_desmentida(titulo, publicado + fecho))
        self.assertIsNone(pr.epigrafe_de_ano_anterior_ao_fecho(titulo, publicado + fecho))
        self.assertEqual(
            pr.epigrafe_de_ano_diferente_da_listagem(titulo, publicado + fecho, "2010"),
            {"motivo": pr.EPIGRAFE_FORA_DA_LISTAGEM, "epigrafe": "2011-01-07", "listagem": "2010",
             "fecho": "29 de dezembro de 2010"})
        segue = {
            "listagem no ano da epígrafe": (publicado + fecho, "2011"),
            "sem ano de listagem (ato avulso)": (publicado + fecho, None),
            "sem fecho": (publicado, "2010"),
            "fecho no ano da epígrafe (é a listagem que destoa)": (publicado + fecho.replace("dezembro de 2010", "janeiro de 2011"), "2010"),
            "fecho de um terceiro ano": (publicado + fecho.replace("2010", "2009"), "2010"),
            "outro fecho da página traz o ano da epígrafe": ("<p>Curitiba, 5 de janeiro de 2011.</p>" + publicado + fecho, "2010"),
        }
        for caso, (trecho, ano) in segue.items():
            with self.subTest(caso):
                self.assertIsNone(pr.epigrafe_de_ano_diferente_da_listagem(titulo, trecho, ano))

        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta, exist_ok=True)
        html = (f"<html><body><h3>{titulo}</h3>{publicado}<p>DECRETA:</p><p>Art. 1º Fica aberto um crédito suplementar "
                f"ao Orçamento Geral do Estado.</p>{fecho}</form></body></html>")
        with open(os.path.join(pasta, "58749.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        # a publicação vem 9 dias depois do fecho: o fecho data o ato, que fica na pasta do ano da listagem
        self.assertEqual(pr.data_pelo_fecho(titulo, publicado + fecho, "2010"), ("2010-12-29", "2010"))
        sem_data = {
            "sem a linha da publicação": (fecho, "2010"),
            "publicação mais de 60 dias depois do fecho": (publicado.replace("Janeiro", "Abril") + fecho, "2010"),
            "listagem no ano da epígrafe": (publicado + fecho, "2011"),
        }
        for caso, (trecho, ano) in sem_data.items():
            with self.subTest(caso):
                self.assertIsNone(pr.data_pelo_fecho(titulo, trecho, ano))
        it = {"codAto": "58749", "tipo": "11", "ano": "2010", "epigrafe": titulo, "ementa": "x"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "listado_em", return_value=False):
            self.assertEqual(pr.processar(it), ("ok", None))
        with open(os.path.join(self.tmp.name, "PR", "decretos", "2010", "dec-9153-2010-id58749.md"), encoding="utf-8") as f:
            texto = f.read()
        for linha in ('titulo: "Decreto 9153 - 07 de Janeiro de 2011"\n', "data: 2010-12-29\n",
                      'data_na_epigrafe_da_fonte: "2011-01-07"\n'):
            self.assertIn(linha, texto)
        # sem a linha da publicação o fecho não basta: o ato segue retido, sem arquivo
        with open(os.path.join(pasta, "58750.html.gz"), "wb") as f:
            f.write(gzip.compress(html.replace(publicado, "").encode("utf-8")))
        outro = {**it, "codAto": "58750"}
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "listado_em", return_value=False):
            status, extra = pr.processar(outro)
        self.assertEqual(status, "sem_texto")
        self.assertEqual(extra, {"codAto": "58750", "motivo": pr.EPIGRAFE_FORA_DA_LISTAGEM, "epigrafe": "2011-01-07",
                                 "listagem": "2010", "fecho": "29 de dezembro de 2010"})
        self.assertEqual(os.listdir(os.path.join(self.tmp.name, "PR", "decretos", "2010")), ["dec-9153-2010-id58749.md"])
        # a listagem do ano da epígrafe traz o ato: ele é de lá, e o lote deste ano o pula, como antes
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "listado_em", return_value=True):
            self.assertEqual(pr.processar(outro), ("pulado", None))

    def test_lei_com_anexos_em_pdf_fica_fora_com_motivo(self):
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        html = ("<html><body><h3>Lei 23.390 - 7 de agosto de 2026</h3><p>Art. 1º Os vencimentos são os do Anexo I desta Lei.</p>"
                "ANEXOS: <table><tr><td><a href=\"javascript:exibirAnexo(82480);\"><img src=\"/legislacao/images/icon_exibir.png\"/></a>"
                "</td><td>Anexo I</td></tr></table></form></body></html>")
        with open(os.path.join(pasta, "99.html.gz"), "wb") as f:
            f.write(gzip.compress(html.encode("utf-8")))
        it = {"codAto": "99", "tipo": "1", "ano": "2026", "epigrafe": "Lei 23.390 - 7 de agosto de 2026", "ementa": "x"}
        status, extra = pr.processar(it)
        self.assertEqual(status, "sem_texto")
        self.assertIn("anexos em PDF", extra["motivo"])
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "PR", "leis-ordinarias", "2026", "lei-23390-2026-id99.md")))
        with patch.object(pr, "COM_ANEXOS", True):  # a tabela do teste não é a da fonte: o ato não entra pela metade
            self.assertEqual(pr.processar(it)[1]["motivo"], "tabela de anexos da página não reconhecida")

    # Tabela "ANEXOS:" como a fonte a serve (codAto 333138, 24/11/2026), aqui com dois arquivos
    PAGINA_COM_ANEXOS = (
        "<html><body><h3>Decreto 6823 - 24 de Julho de 2024</h3><p>Publicado no Diário Oficial nº. 11708 de 24 de Julho de "
        "2024</p><p><b>Art. 1º</b> Fica efetuado um Remanejamento no Orçamento Fiscal do Estado, na forma dos Anexos I e II."
        "</p><hr/><p>Este texto não substitui o publicado no Diário Oficial do Estado</p>\n ANEXOS:\n <table id=\"list_tabela\" "
        "cellspacing=\"0\" width=\"100%\"class=\"list_tabela\" ><tr><th>Exibir</th><th>Label do Arquivo</th><th>Observa&ccedil;"
        "&otilde;es</th><th>Nome do Arquivo</th></tr>"
        "<tr><td><a href=\"javascript:exibirAnexo(72083);\"><img border=\"0\" src=\"/legislacao/images/icon_exibir.png\" /> </a>"
        "</td><td><div id=\"72083_labelArquivoAnexadoHtml\"><a id='72083'>Anexo I e II.</a></div></td><td ><div id=\"72083_"
        "observacao\">&nbsp;</div></td><td><div id=\"72083_nomeArquivoAnexado\">anexo333138_72083.pdf</div></td></tr>"
        "<tr><td><a href=\"javascript:exibirAnexo(72084);\"><img border=\"0\" src=\"/legislacao/images/icon_exibir.png\" /> </a>"
        "</td><td><div id=\"72084_labelArquivoAnexadoHtml\"><a id='72084'>anexo333138_72084.pdf</a></div></td><td ><div id=\""
        "72084_observacao\">Quadro de metas</div></td><td><div id=\"72084_nomeArquivoAnexado\">anexo333138_72084.pdf</div></td>"
        "</tr></table></form><script>function exibirAnexo(codAnexo) { form.submit(); }</script></body></html>")
    ATO_COM_ANEXOS = {"codAto": "333138", "tipo": "11", "ano": "2024", "epigrafe": "Decreto 6823 - 24 de Julho de 2024", "ementa": "x"}

    def pagina_com_anexos(self, anexos=()):
        pasta = os.path.join(self.tmp.name, "PR", "_indice", "documentos")
        os.makedirs(pasta)
        with open(os.path.join(pasta, "333138.html.gz"), "wb") as f:
            f.write(gzip.compress(self.PAGINA_COM_ANEXOS.encode("utf-8")))
        os.makedirs(os.path.join(self.tmp.name, "PR", "_indice", "anexos"))
        for cod, bruto in anexos:
            with open(os.path.join(self.tmp.name, "PR", "_indice", "anexos", cod + ".gz"), "wb") as f:
                f.write(gzip.compress(bruto))
        p = patch.object(pr, "COM_ANEXOS", True)
        p.start()
        self.addCleanup(p.stop)
        return os.path.join(self.tmp.name, "PR", "decretos", "2024", "dec-6823-2024-id333138.md")

    def test_com_anexos_o_pdf_entra_pela_camada_textual(self):
        import hashlib
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um"), ("72084", b"%PDF-1.4 dois")])
        transcricao = lambda bruto: ("> Transcrição da camada textual.\n\n```text\nANEXO " + bruto.decode().split()[-1] + "\n```\n", "")
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "conferir_visuais_pdf", return_value="") as visuais, \
                patch.object(pr, "extrair_camada_textual", side_effect=transcricao):
            self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
        self.assertEqual(visuais.call_count, 2)
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        sha = [hashlib.sha256(b).hexdigest() for b in (b"%PDF-1.4 um", b"%PDF-1.4 dois")]
        self.assertIn(f'anexos_transcritos: "2 arquivos em PDF, pela camada textual: anexo333138_72083.pdf (sha256 {sha[0]}); '
                      f'anexo333138_72084.pdf (sha256 {sha[1]})"', texto)
        self.assertIn(f"## Anexo da fonte: Anexo I e II.\n\nArquivo `anexo333138_72083.pdf` do sistema da Casa Civil "
                      f"(codArquivoAnexado 72083, SHA-256 `{sha[0]}`).\n\n> Transcrição da camada textual.\n\n```text\nANEXO um\n```\n\n"
                      "## Anexo da fonte: arquivo anexo\n\nQuadro de metas\n\nArquivo `anexo333138_72084.pdf`", texto)
        self.assertTrue(texto.endswith("```text\nANEXO dois\n```\n"))
        # (o rótulo que só repete o nome do arquivo não vira título; a observação da fonte fica)
        self.assertLess(texto.index("Este texto não substitui"), texto.index("## Anexo da fonte"))
        for da_interface in ("ANEXOS:", "Label do Arquivo", "Exibir", "icon_exibir"):
            self.assertNotIn(da_interface, texto)

    def test_anexo_com_as_letras_lidas_pelo_contorno_dos_glifos_diz_isso(self):
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um"), ("72084", b"%PDF-1.4 dois")])
        completos = {b"%PDF-1.4 um": (b"%PDF-1.4 legivel", ["CumberlandAMT", "CumberlandAMT-Bold"]), b"%PDF-1.4 dois": (b"%PDF-1.4 dois", [])}
        transcricao = lambda bruto: ("```text\nANEXO " + bruto.decode().split()[-1] + "\n```\n", "")  # noqa: E731
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "conferir_visuais_pdf", return_value=""), \
                patch.object(pr, "completar_mapa", side_effect=completos.get), \
                patch.object(pr, "extrair_camada_textual", side_effect=transcricao):
            self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("`). O PDF não traz o mapa de caracteres das fontes CumberlandAMT e CumberlandAMT-Bold: as letras vêm do contorno dos "
                      "glifos, igual ao de outros anexos do mesmo sistema que trazem o mapa.\n\n```text\nANEXO legivel\n```\n", texto)
        self.assertEqual(texto.count("mapa de caracteres"), 1)

    def test_anexo_sem_transcricao_fiel_mantem_o_ato_retido_com_o_motivo(self):
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um"), ("72084", b"%PDF-1.4 dois")])
        casos = {
            "imagem": (ValueError("PDF contém imagem que exige conferência visual: 1 0 image"), None),
            "camada textual insuficiente": (None, ValueError("camada textual insuficiente; exige avaliação visual/OCR")),
            "fonte não é PDF": (None, ValueError("fonte não é PDF")),
        }
        for caso, (visual, textual) in casos.items():
            with self.subTest(caso), patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                    patch.object(pr, "conferir_visuais_pdf", side_effect=visual, return_value=""), \
                    patch.object(pr, "extrair_camada_textual", side_effect=textual, return_value=("```text\nx\n```\n", "")):
                status, extra = pr.processar(self.ATO_COM_ANEXOS)
                self.assertEqual((status, extra["codAto"], extra["codArquivoAnexado"]), ("sem_texto", "333138", "72083"))
                self.assertTrue(extra["motivo"].startswith("anexo em PDF sem transcrição fiel: "), extra)
                self.assertIn(caso, extra["motivo"])
                self.assertFalse(os.path.exists(gravado))

    def test_com_anexo_pendente_o_ato_entra_sem_o_arquivo_e_fica_anotado(self):
        import hashlib
        import json
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um"), ("72084", b"%PDF-1.4 dois")])
        sha = [hashlib.sha256(b).hexdigest() for b in (b"%PDF-1.4 um", b"%PDF-1.4 dois")]
        manifesto = os.path.join(self.tmp.name, "PR", "_anexos_pendentes.jsonl")

        def visuais(bruto, *interface):  # o segundo arquivo é página escaneada
            if bruto.endswith(b"dois"):
                raise ValueError("PDF contém imagem que exige conferência visual: 1 0 image 2432 3403 gray")
            return ""

        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "conferir_visuais_pdf", side_effect=visuais), \
                patch.object(pr, "extrair_camada_textual", return_value=("```text\nANEXO um\n```\n", "")):
            # sem a opção o ato segue retido pelo segundo arquivo, sem arquivo nem anotação
            status, extra = pr.processar(self.ATO_COM_ANEXOS)
            self.assertEqual((status, extra["codArquivoAnexado"]), ("sem_texto", "72084"))
            self.assertFalse(os.path.exists(gravado) or os.path.exists(manifesto))
            with patch.object(pr, "ANEXO_PENDENTE", True):
                self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn(f'anexos_transcritos: "1 arquivo em PDF, pela camada textual: anexo333138_72083.pdf (sha256 {sha[0]})"\n', texto)
        self.assertIn(f'anexos_nao_transcritos: "1 arquivo anexo sem transcrição neste arquivo: anexo333138_72084.pdf (sha256 {sha[1]}; '
                      'PDF contém imagem que exige conferência visual)"\n', texto)
        self.assertIn("```text\nANEXO um\n```\n\n## Anexo da fonte: arquivo anexo\n\nQuadro de metas\n\nArquivo `anexo333138_72084.pdf` "
                      f"do sistema da Casa Civil (codArquivoAnexado 72084, SHA-256 `{sha[1]}`), sem transcrição neste arquivo: PDF "
                      "contém imagem que exige conferência visual.\n", texto)
        self.assertTrue(texto.endswith("exige conferência visual.\n"))
        with open(manifesto, encoding="utf-8") as f:
            (linha,) = [json.loads(l) for l in f.read().splitlines()]
        with open(os.path.join(self.tmp.name, "PR", "_indice", "documentos", "333138.html.gz"), "rb") as f:
            pagina = gzip.decompress(f.read())
        self.assertEqual(linha, {
            "path": "estaduais/PR/decretos/2024/dec-6823-2024-id333138.md", "codAto": "333138",
            "fonte": "https://www.legislacao.pr.gov.br/legislacao/exibirAto.do?action=iniciarProcesso&codAto=333138",
            "sha256_html": hashlib.sha256(pagina).hexdigest(),
            "anexos": [{"codArquivoAnexado": "72084", "nome": "anexo333138_72084.pdf", "sha256": sha[1],
                        "motivo": "anexo em PDF sem transcrição fiel: PDF contém imagem que exige conferência visual",
                        "detalhe": "PDF contém imagem que exige conferência visual: 1 0 image 2432 3403 gray"}]})

    def test_anuncio_do_pdf_complete_so_passa_com_as_dimensoes_e_o_hash(self):
        import hashlib
        import json
        import re
        from pathlib import Path
        from types import SimpleNamespace
        self.assertTrue(pr.HASHES_DE_INTERFACE and all(re.fullmatch("[0-9a-f]{64}", h) for h in pr.HASHES_DE_INTERFACE))
        # O teste não tem o PNG do anúncio: registra, no lugar do SHA-256 dele, o dos bytes que o pdfimages simulado extrai.
        # As dimensões são as do coletor.
        anuncio = b"PNG do anuncio do PDF Complete"
        imagens = []  # (largura, altura, PNG) que o pdfimages simulado acha no segundo arquivo; o primeiro não tem imagem

        def pdfimages(argumentos, **kwargs):
            achadas = imagens if Path(argumentos[2]).read_bytes().endswith(b"dois") else []
            if argumentos[1] == "-png":
                for n, (_, _, png) in enumerate(achadas):
                    Path(f"{argumentos[3]}-{n:03}.png").write_bytes(png)
                return SimpleNamespace(returncode=0, stdout=b"", stderr=b"")
            linhas = "".join(f"{n + 1} {n} image {largura} {altura} rgb 3 8 jpeg no {n + 4} 0 300 300 117K 11%\n"
                             for n, (largura, altura, _) in enumerate(achadas))
            return SimpleNamespace(returncode=0, stdout=("page num type width height\n---\n" + linhas).encode(), stderr=b"")

        def transcricao(bruto):
            return "```text\nANEXO " + bruto.decode().split()[-1] + "\n```\n", ""

        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um"), ("72084", b"%PDF-1.4 dois")])
        manifesto = os.path.join(self.tmp.name, "PR", "_anexos_pendentes.jsonl")
        sha = [hashlib.sha256(b).hexdigest() for b in (b"%PDF-1.4 um", b"%PDF-1.4 dois")]
        casos = {  # imagens do segundo arquivo -> o que o deixa de fora, ou None quando ele entra transcrito
            "o anúncio, um em cada página": ([(1000, 350, anuncio), (1000, 350, anuncio)], None),
            "outra imagem com as dimensões do anúncio": ([(1000, 350, b"PNG de um quadro")],
                                                         "PDF contém imagem sem hash visual comprovado"),
            "o PNG do anúncio com outras dimensões": ([(1000, 351, anuncio)], "PDF contém imagem que exige conferência visual"),
            "o anúncio e um brasão": ([(1000, 350, anuncio), (86, 101, b"PNG do brasao")],
                                      "PDF contém imagem que exige conferência visual"),
        }
        for caso, (achadas, de_fora) in casos.items():
            imagens[:] = achadas
            for arquivo in (gravado, manifesto):
                if os.path.exists(arquivo):
                    os.remove(arquivo)
            with self.subTest(caso), patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                    patch.object(pr, "HASHES_DE_INTERFACE", {hashlib.sha256(anuncio).hexdigest()}), \
                    patch.object(pr, "ANEXO_PENDENTE", True), \
                    patch("pdf_texto_fiel.subprocess.run", side_effect=pdfimages), \
                    patch.object(pr, "completar_mapa", side_effect=lambda bruto: (bruto, [])), \
                    patch.object(pr, "extrair_camada_textual", side_effect=transcricao):
                self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
                with open(gravado, encoding="utf-8") as f:
                    texto = f.read()
                if de_fora is None:
                    self.assertIn(f'anexos_transcritos: "2 arquivos em PDF, pela camada textual: anexo333138_72083.pdf (sha256 '
                                  f'{sha[0]}); anexo333138_72084.pdf (sha256 {sha[1]})"\n', texto)
                    self.assertNotIn("anexos_nao_transcritos", texto)
                    self.assertTrue(texto.endswith("```text\nANEXO dois\n```\n"))
                    self.assertFalse(os.path.exists(manifesto))
                else:
                    self.assertIn(f'anexos_nao_transcritos: "1 arquivo anexo sem transcrição neste arquivo: anexo333138_72084.pdf '
                                  f'(sha256 {sha[1]}; {de_fora})"\n', texto)
                    self.assertNotIn("ANEXO dois", texto)
                    with open(manifesto, encoding="utf-8") as f:
                        (linha,) = [json.loads(l) for l in f.read().splitlines()]
                    self.assertEqual([a["motivo"] for a in linha["anexos"]], [pr.SEM_TRANSCRICAO_FIEL + de_fora])

    def test_com_anexo_pendente_o_arquivo_que_a_fonte_nao_entrega_segue_retendo(self):
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um")])  # o 72084 não está em cache: vai à fonte
        with patch.object(pr.rede, "get", return_value=(404, b"", "text/html")), \
                patch.object(pr, "conferir_visuais_pdf", side_effect=ValueError("PDF contém imagem que exige conferência visual: x")), \
                patch.object(pr, "ANEXO_PENDENTE", True):
            status, extra = pr.processar(self.ATO_COM_ANEXOS)
        self.assertEqual((status, extra["motivo"], extra["codArquivoAnexado"]),
                         ("sem_texto", "anexo em PDF não entregue pela fonte", "72084"))
        self.assertFalse(os.path.exists(gravado))
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "PR", "_anexos_pendentes.jsonl")))

    def test_anexo_que_nao_e_pdf_diz_o_formato_e_o_vazio_retem_nos_dois_modos(self):
        import hashlib
        # a fonte chama de anexo em PDF também o ODT, o DOC, o RTF (codAto 52773: "anexo52773_17935.doc" é RTF) e a imagem
        formatos = {
            b"PK\x03\x04\x14\x00\x00\x08conteudo": "documento em ZIP do Office ou do LibreOffice",
            b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1conteudo": "documento do Office 97-2003",
            b"{\\rtf1\\ansi conteudo": "documento RTF",
            b"\xff\xd8\xff\xe0conteudo": "imagem JPEG",
            b"II*\x00conteudo": "imagem TIFF",
            b"conteudo qualquer": "de formato não reconhecido",
        }
        for bruto, formato in formatos.items():
            self.assertEqual(pr.formato_do_arquivo(bruto), formato)
        self.assertEqual(pr.formato_do_arquivo(b"\n%PDF-1.4 x"), "PDF")
        odt = b"PK\x03\x04\x14\x00\x00\x08conteudo"
        gravado = self.pagina_com_anexos([("72083", odt), ("72084", b"")])
        manifesto = os.path.join(self.tmp.name, "PR", "_anexos_pendentes.jsonl")
        with patch.object(pr.rede, "get", side_effect=AssertionError("não deveria ir à rede")), \
                patch.object(pr, "conferir_visuais_pdf", side_effect=AssertionError("o inventário só lê PDF")), \
                patch.object(pr, "extrair_camada_textual", side_effect=AssertionError("a camada textual só lê PDF")):
            status, extra = pr.processar(self.ATO_COM_ANEXOS)
            self.assertEqual((status, extra), ("sem_texto", {
                "codAto": "333138", "motivo": "anexo em PDF sem transcrição fiel: o arquivo não é PDF",
                "detalhe": "documento em ZIP do Office ou do LibreOffice: arquivo ZIP que não é documento do Word",
                "codArquivoAnexado": "72083"}))
            with patch.object(pr, "ANEXO_PENDENTE", True):
                # o segundo arquivo veio vazio: sem os bytes não há o que identificar, e o ato segue retido
                status, extra = pr.processar(self.ATO_COM_ANEXOS)
                self.assertEqual((status, extra), ("sem_texto", {
                    "codAto": "333138", "motivo": "anexo vazio: a fonte respondeu sem conteúdo", "codArquivoAnexado": "72084"}))
                self.assertFalse(os.path.exists(gravado) or os.path.exists(manifesto))
                with open(os.path.join(self.tmp.name, "PR", "_indice", "anexos", "72084.gz"), "wb") as f:
                    f.write(gzip.compress(b"\xff\xd8\xff\xe0imagem"))
                self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        sha = [hashlib.sha256(b).hexdigest() for b in (odt, b"\xff\xd8\xff\xe0imagem")]
        self.assertIn(f'anexos_nao_transcritos: "2 arquivos anexos sem transcrição neste arquivo: anexo333138_72083.pdf (sha256 {sha[0]}; '
                      f'o arquivo é documento em ZIP do Office ou do LibreOffice, não PDF); anexo333138_72084.pdf (sha256 {sha[1]}; '
                      'o arquivo é imagem JPEG, não PDF)"\n', texto)
        self.assertNotIn("anexos_transcritos:", texto)
        self.assertIn(f"(codArquivoAnexado 72083, SHA-256 `{sha[0]}`), sem transcrição neste arquivo: o arquivo é documento em ZIP "
                      "do Office ou do LibreOffice, não PDF.\n", texto)
        self.assertTrue(texto.endswith("sem transcrição neste arquivo: o arquivo é imagem JPEG, não PDF.\n"))
        with open(manifesto, encoding="utf-8") as f:
            import json
            (linha,) = [json.loads(l) for l in f.read().splitlines()]
        self.assertEqual(linha["anexos"], [
            {"codArquivoAnexado": "72083", "nome": "anexo333138_72083.pdf", "sha256": sha[0],
             "motivo": "anexo em PDF sem transcrição fiel: o arquivo não é PDF",
             "detalhe": "documento em ZIP do Office ou do LibreOffice: arquivo ZIP que não é documento do Word"},
            {"codArquivoAnexado": "72084", "nome": "anexo333138_72084.pdf", "sha256": sha[1],
             "motivo": "anexo em PDF sem transcrição fiel: o arquivo não é PDF", "detalhe": "imagem JPEG"}])

    def test_anexo_vem_da_fonte_uma_vez_e_a_recusa_interrompe_sem_gravar(self):
        gravado = self.pagina_com_anexos([("72083", b"%PDF-1.4 um")])
        pedidos = []

        def get(url, **kw):
            pedidos.append(url)
            return 200, b"%PDF-1.4 dois", "application/octet-stream; charset=UTF-8"
        with patch.object(pr, "conferir_visuais_pdf", return_value=""), \
                patch.object(pr, "extrair_camada_textual", return_value=("```text\nx\n```\n", "")):
            with patch.object(pr.rede, "get", return_value=(403, b"", "text/html")):
                self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("bloqueado", None))
            self.assertTrue(pr.RECUSADO.is_set())
            self.assertFalse(os.path.exists(gravado))
            pr.RECUSADO.clear()
            with patch.object(pr.rede, "get", return_value=(404, b"", "text/html")):
                status, extra = pr.processar(self.ATO_COM_ANEXOS)
            self.assertEqual((status, extra["motivo"], extra["codArquivoAnexado"], extra["http"]),
                             ("sem_texto", "anexo em PDF não entregue pela fonte", "72084", 404))
            with patch.object(pr.rede, "get", side_effect=get):
                self.assertEqual(pr.processar(self.ATO_COM_ANEXOS), ("ok", None))
        self.assertEqual(pedidos, [pr.B + "/exibirAto.do?action=abrirAnexo&codArquivoAnexado=72084"])
        with open(os.path.join(self.tmp.name, "PR", "_indice", "anexos", "72084.gz"), "rb") as f:
            self.assertEqual(gzip.decompress(f.read()), b"%PDF-1.4 dois")


ANOS_HTML ="<a href=\"javascript:listarAtos('1955', '1955')\">1955</a><a href=\"javascript:listarAtos('1955', '1954')\">1954</a>"
# Recortes das respostas reais da fonte (13/11/2026). A página de erro também diz "Nenhum registro encontrado";
# o que a separa do mês sem atos é a mensagem atribuída a globalAjaxMsgError.
ERRO_HTML = """<script type="text/javascript">
		globalAjaxMsgError = '<table align="center"><tr>';
		globalAjaxMsgError += '<td><img src="/legislacao/images/icon_msg_aviso.png"></td>';
		globalAjaxMsgError += '<td class="msg_aviso">gov.pr.celepar.framework.exception.ApplicationException: Sistema temporariamente indisponível. Aguarde alguns instantes e tente novamente.</td>';
		globalAjaxMsgError += '</tr></table>';
</script>
		<div width="100%" align="center"><i>Nenhum registro encontrado.</i></div>
<script type="text/javascript">
	if( (typeof globalAjaxMsgError) != "undefined" && globalAjaxMsgError != null && trimStr(globalAjaxMsgError) != "" ) { sysmsg.innerHTML = globalAjaxMsgError; }
</script>"""
VAZIO_HTML = """<br>
		<div width="100%" align="center"><i>Nenhum registro encontrado.</i></div>
<script type="text/javascript">
	if( (typeof globalAjaxMsgError) != "undefined" && globalAjaxMsgError != null && trimStr(globalAjaxMsgError) != "" ) { sysmsg.innerHTML = globalAjaxMsgError; }
</script>"""


def listagem(cod, epigrafe):
    return (f"<a href=\"JavaScript:exibir('/legislacao/listarAtosAno.do?action=exibir&codAto={cod}&indice=1&totalRegistros=1');\"></a>"
            f"<div id=\"{cod}_epigrafeAto\">{epigrafe}</div><div id=\"{cod}_descricaoItemAto\">Ementa.<br/></div>"
            f"<div id=\"{cod}_dataPublicacao\">04/01/1955</div>")


class IndiceComErroDaFonte(unittest.TestCase):
    """A Casa Civil responde HTTP 200 com página de erro na listagem de 1954 das leis ordinárias; por mês,
    só junho falha e outubro vem vazio. As respostas abaixo reproduzem esse quadro."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        p = patch.object(pr, "RAIZ_ESTADUAIS", self.tmp.name)
        p.start()
        self.addCleanup(p.stop)
        pr.SEM_INDICE.clear()
        self.addCleanup(pr.SEM_INDICE.clear)
        self.pasta = os.path.join(self.tmp.name, "PR", "_indice")
        os.makedirs(self.pasta)
        with open(os.path.join(self.pasta, "tipo-1-anos.html"), "w", encoding="utf-8") as f:
            f.write(ANOS_HTML)
        self.respostas = {("1955", None): listagem("15000", "Lei 2500 - 3 de Janeiro de 1955"), ("1954", None): ERRO_HTML,
                          ("1954", "6"): ERRO_HTML, ("1954", "10"): VAZIO_HTML}
        for mes in (1, 2, 3, 4, 5, 7, 8, 9, 11, 12):
            self.respostas[("1954", str(mes))] = listagem(str(14000 + mes), f"Lei {1600 + mes} - 5 do mês {mes} de 1954")
        self.pedidos = []

    def post(self, caminho, dados, tentativas=4):
        query = dict(par.split("=") for par in caminho.split("?")[1].split("&"))
        self.pedidos.append((query["anoAto"], query.get("mesAto")))
        return self.respostas[self.pedidos[-1]]

    def cache(self, recorte):
        return os.path.join(self.pasta, f"tipo-1-{recorte}.html")

    def test_ano_com_erro_sai_mes_a_mes_e_so_o_mes_com_erro_fica_de_fora(self):
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"1"}, anos={1954, 1955})
        self.assertEqual(sorted(i["codAto"] for i in itens),
                         ["14001", "14002", "14003", "14004", "14005", "14007", "14008", "14009", "14011", "14012", "15000"])
        self.assertEqual({i["ano"] for i in itens if i["codAto"] != "15000"}, {"1954"})
        self.assertEqual(pr.SEM_INDICE, [("1", "1954", 6)])
        self.assertEqual(pr.recortes_sem_indice(), "leis-ordinarias 1954 (mês 06)")
        self.assertTrue(os.path.exists(self.cache("1955")))
        self.assertTrue(os.path.exists(self.cache("1954-01")))
        self.assertTrue(os.path.exists(self.cache("1954-10")), "mês sem atos é resposta válida e fica no cache")
        self.assertFalse(os.path.exists(self.cache("1954")), "página de erro do ano não vira cache")
        self.assertFalse(os.path.exists(self.cache("1954-06")), "página de erro do mês não vira cache")

    def test_retomada_so_pede_de_novo_o_que_falhou(self):
        with patch.object(pr, "post", self.post):
            pr.indice(tipos={"1"}, anos={1954})
            self.pedidos.clear()
            pr.SEM_INDICE.clear()
            itens = pr.indice(tipos={"1"}, anos={1954})
        self.assertEqual(self.pedidos, [("1954", None), ("1954", "6")])
        self.assertEqual(len(itens), 10)
        self.assertEqual(pr.SEM_INDICE, [("1", "1954", 6)])

    def test_erro_ja_guardado_por_coleta_antiga_e_pedido_de_novo_e_removido(self):
        with open(self.cache("1954"), "w", encoding="utf-8") as f:
            f.write(ERRO_HTML)
        with patch.object(pr, "post", self.post):
            pr.indice(tipos={"1"}, anos={1954})
        self.assertEqual(self.pedidos[0], ("1954", None))
        self.assertFalse(os.path.exists(self.cache("1954")))

    def test_erro_ja_guardado_e_substituido_quando_a_fonte_volta(self):
        with open(self.cache("1954"), "w", encoding="utf-8") as f:
            f.write(ERRO_HTML)
        self.respostas[("1954", None)] = listagem("15500", "Lei 2000 - 5 de Março de 1954")
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"1"}, anos={1954})
        self.assertEqual([i["codAto"] for i in itens], ["15500"])
        self.assertEqual(self.pedidos, [("1954", None)])
        self.assertEqual(pr.SEM_INDICE, [])
        with open(self.cache("1954"), encoding="utf-8") as f:
            self.assertIn("15500_epigrafeAto", f.read())

    def test_ano_sem_nenhum_mes_listado_aparece_uma_vez_no_aviso(self):
        for mes in range(1, 13):
            self.respostas[("1954", str(mes))] = ERRO_HTML
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"1"}, anos={1954})
        self.assertEqual(itens, [])
        self.assertEqual(len(pr.SEM_INDICE), 12)
        self.assertEqual(pr.recortes_sem_indice(), "leis-ordinarias 1954")

    def test_listagem_valida_em_cache_nao_vai_a_rede(self):
        with open(self.cache("1955"), "w", encoding="utf-8") as f:
            f.write(self.respostas[("1955", None)])
        with patch.object(pr, "post", side_effect=AssertionError("não deveria ir à rede")):
            itens = pr.indice(tipos={"1"}, anos={1955})
        self.assertEqual(len(itens), 1)

    def test_indice_completo_nao_grava_atos_json_com_recorte_faltando(self):
        with patch.object(pr, "post", self.post), patch.object(pr, "TIPOS", {"1": pr.TIPOS["1"]}):
            pr.indice()
        self.assertFalse(os.path.exists(os.path.join(self.pasta, "atos.json")))

    def test_fonte_fora_do_ar_no_indice_termina_com_mensagem_e_sem_cache(self):
        def fora_do_ar(caminho, dados, tentativas=4):
            raise pr.urllib.error.HTTPError(caminho, 503, "Service Unavailable", None, None)

        with patch.object(pr, "post", fora_do_ar), self.assertRaises(SystemExit) as saida:
            pr.main(["--tipo", "leis-ordinarias", "--anos", "1954", "--so-indice"])
        self.assertIn("503", str(saida.exception.code))
        self.assertIn("rode de novo mais tarde", str(saida.exception.code))
        self.assertFalse(os.path.exists(self.cache("1954")))

    def decretos(self):
        """Recorte da página real dos decretos (tipo 11): só listarAtosAnoMes, com a opção 13 para o ano inteiro."""
        with open(os.path.join(self.pasta, "tipo-11-anos.html"), "w", encoding="utf-8") as f:
            f.write("".join(f"<a href=\"javascript:listarAtosAnoMes('2026', '{a}', '{m}')\">x</a>"
                            for a, m in (("2026", 1), ("2026", 2), ("2026", 13), ("1894", 11), ("1894", 13))))
        jan = listagem("90001", "Decreto 12001 - 5 de Janeiro de 2026")
        fev = listagem("90002", "Decreto 12050 - 3 de Fevereiro de 2026")
        de1894 = listagem("90003", "Decreto 1 - 20 de Novembro de 1894")
        self.respostas.update({("2026", "1"): jan, ("2026", "2"): fev, ("2026", "13"): jan + fev,
                               ("1894", "11"): de1894, ("1894", "13"): de1894})

    def test_tipo_listado_por_mes_pede_o_ano_inteiro_pela_opcao_13(self):
        self.decretos()
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"11"})
        self.assertEqual(self.pedidos, [("2026", "13"), ("1894", "13")])
        self.assertEqual([(i["codAto"], i["tipo"], i["ano"]) for i in itens],
                         [("90001", "11", "2026"), ("90002", "11", "2026"), ("90003", "11", "1894")])
        self.assertEqual(pr.SEM_INDICE, [])
        self.assertTrue(os.path.exists(os.path.join(self.pasta, "tipo-11-2026-13.html")))

    def test_ano_inteiro_com_erro_cai_nos_meses_anunciados(self):
        self.decretos()
        self.respostas[("2026", "13")] = ERRO_HTML
        self.respostas[("2026", "2")] = ERRO_HTML
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"11"}, anos={2026})
        self.assertEqual(self.pedidos, [("2026", "13"), ("2026", "1"), ("2026", "2")])
        self.assertEqual([i["codAto"] for i in itens], ["90001"])
        self.assertEqual(pr.SEM_INDICE, [("11", "2026", 2)])
        self.assertEqual(pr.recortes_sem_indice(), "decretos 2026 (mês 02)")
        self.assertFalse(os.path.exists(os.path.join(self.pasta, "tipo-11-2026-13.html")))

    def test_ano_inteiro_vazio_nao_vale_como_resposta(self):
        self.decretos()
        self.respostas[("1894", "13")] = VAZIO_HTML
        with patch.object(pr, "post", self.post):
            itens = pr.indice(tipos={"11"}, anos={1894})
        self.assertEqual(self.pedidos, [("1894", "13"), ("1894", "11")])
        self.assertEqual(len(itens), 1)

    def test_execucao_termina_com_erro_e_nomeia_o_recorte(self):
        with patch.object(pr, "post", self.post), self.assertRaises(SystemExit) as saida:
            pr.main(["--tipo", "leis-ordinarias", "--anos", "1954-1955", "--so-indice"])
        self.assertIn("leis-ordinarias 1954 (mês 06)", str(saida.exception.code))
        self.assertNotIn("1955", str(saida.exception.code))


def pagina_de_ato(titulo):
    return (f"<html><body><form><h3>{titulo}</h3><p>Art. 1º Fica aberto um crédito suplementar ao orçamento do Estado, "
            "na forma deste Decreto, que entra em vigor na data de sua publicação.</p></form></body></html>")


class AtoListadoEmDoisAnos(unittest.TestCase):
    """Quadro real dos decretos de 2025 republicados em 9/2/2026: a fonte lista o mesmo codAto em 2025, com a
    data do decreto, e em 2026, com a da republicação; a página do ato é que diz de quando ele é. O mesmo vale
    para a Lei 20941, de 2021, que a listagem de 2010 traz com o ano errado."""

    LISTAGENS = {
        "2026": listagem("384881", "Decreto 12323 - 9 de Fevereiro de 2026")
        + listagem("400001", "Decreto 12500 - 9 de Janeiro de 2026")
        + listagem("258039", "Decreto 941 - 20 de Dezembro de 2026"),
        "2025": listagem("384881", "Decreto 12323 - 18 de Dezembro de 2025")
        + listagem("400002", "Decreto 12501 - 9 de Janeiro de 2026")
        + listagem("258039", "Decreto 941 - 20 de Dezembro de 2025"),
    }
    PAGINAS = {
        "384881": "Decreto 12323 - 18 de Dezembro de 2025",  # das duas listagens, vale a de 2025
        "400001": "Decreto 12500 - 9 de Janeiro de 2026",
        "400002": "Decreto 12501 - 9 de Janeiro de 2026",  # só a listagem de 2025 o traz: fica em 2025
        "258039": "Decreto 941 - 20 de Dezembro de 2010",  # a página dá um ano que a fonte nem lista
    }

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for limpar in (pr.RECUSADO.clear, pr.SEM_INDICE.clear, pr._LISTADOS.clear):
            limpar()
            self.addCleanup(limpar)
        for alvo in (pr, comum):  # a coleta anota as falhas pela raiz de comum.py
            p = patch.object(alvo, "RAIZ_ESTADUAIS", self.tmp.name)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(pr, "caminhos", lambda uf, pasta, ano, slug: (
            os.path.join(self.tmp.name, uf, pasta, str(ano), slug + ".md"),
            os.path.join(self.tmp.name, uf, "_fonte", pasta, str(ano), slug + ".html.gz")))
        p.start()
        self.addCleanup(p.stop)
        indice = os.path.join(self.tmp.name, "PR", "_indice")
        os.makedirs(indice)
        with open(os.path.join(indice, "tipo-11-anos.html"), "w", encoding="utf-8") as f:
            f.write("".join(f"<a href=\"javascript:listarAtosAnoMes('2026', '{a}', '13')\">x</a>" for a in self.LISTAGENS))
        self.pedidos = []
        p = patch.object(pr, "post", self.post)
        p.start()
        self.addCleanup(p.stop)
        p = patch.object(pr.rede, "get", lambda url, **kw: (
            200, pagina_de_ato(self.PAGINAS[url.split("codAto=")[1]]).encode("utf-8"), "text/html;charset=UTF-8"))
        p.start()
        self.addCleanup(p.stop)

    def post(self, caminho, dados, tentativas=4):
        ano = caminho.split("anoAto=")[1].split("&")[0]
        self.pedidos.append(ano)
        return self.LISTAGENS[ano]

    def gravados(self):
        raiz = os.path.join(self.tmp.name, "PR", "decretos")
        if not os.path.isdir(raiz):
            return []
        return sorted(os.path.join(ano, f) for ano in os.listdir(raiz) for f in os.listdir(os.path.join(raiz, ano)))

    ESPERADO = ["2025/dec-12323-2025-id384881.md", "2025/dec-12501-2025-id400002.md",
                "2026/dec-12500-2026-id400001.md", "2026/dec-941-2026-id258039.md"]

    def test_indice_guarda_uma_entrada_por_ano_em_que_a_fonte_lista_o_ato(self):
        itens = pr.indice(tipos={"11"})
        self.assertEqual(sorted(i["ano"] for i in itens if i["codAto"] == "384881"), ["2025", "2026"])
        self.assertEqual(len(itens), 6)

    def test_coleta_completa_grava_cada_ato_num_ano_so(self):
        pr.main(["--tipo", "decretos", "--workers", "1"])
        self.assertEqual(self.gravados(), self.ESPERADO)
        with open(os.path.join(self.tmp.name, "PR", "decretos", "2025", "dec-12323-2025-id384881.md"), encoding="utf-8") as f:
            self.assertIn("data: 2025-12-18", f.read())

    def test_lotes_anuais_dao_o_mesmo_resultado_em_qualquer_ordem(self):
        for ordem in (("2026", "2025"), ("2025", "2026")):
            with self.subTest(ordem=ordem):
                for arquivo in self.gravados():
                    os.remove(os.path.join(self.tmp.name, "PR", "decretos", arquivo))
                pr._LISTADOS.clear()
                for ano in ordem:
                    pr.main(["--tipo", "decretos", "--anos", ano, "--workers", "1"])
                # o ato cuja página dá um ano que a fonte não lista fica no primeiro lote que o grava
                esperado = [e for e in self.ESPERADO if "id258039" not in e] + [f"{ordem[0]}/dec-941-{ordem[0]}-id258039.md"]
                self.assertEqual(self.gravados(), sorted(esperado))

    def test_lote_de_um_ano_consulta_a_listagem_do_outro_sem_trazer_os_atos_dele(self):
        pr.main(["--tipo", "decretos", "--anos", "2026", "--workers", "1"])
        self.assertEqual(self.gravados(), ["2026/dec-12500-2026-id400001.md", "2026/dec-941-2026-id258039.md"])
        self.assertEqual(self.pedidos, ["2026", "2025"])
        self.assertEqual(pr.SEM_INDICE, [])

    def test_conferencia_fecha_o_lote_contando_o_ato_de_outro_ano(self):
        pr.main(["--tipo", "decretos", "--anos", "2026", "--workers", "1"])
        rel = pr.conferir(pr.indice(tipos={"11"}, anos={2026}))
        self.assertEqual((rel["indice"], rel["md"], rel["retidos"]), (3, 2, 0))
        self.assertEqual(rel["de_outro_ano"], ["384881"])
        self.assertEqual(rel["faltando"], [])
        self.assertFalse(rel["pendencias"])
        pr.main(["--tipo", "decretos", "--anos", "2026", "--conferir"])  # lote fechado: termina sem erro

    def test_conferencia_aponta_ato_sem_arquivo_retencao_e_erro_de_rede(self):
        pr.main(["--tipo", "decretos", "--anos", "2026", "--workers", "1"])
        os.remove(os.path.join(self.tmp.name, "PR", "decretos", "2026", "dec-12500-2026-id400001.md"))
        itens = pr.indice(tipos={"11"}, anos={2026})
        self.assertEqual(pr.conferir(itens)["faltando"], ["400001"])
        with self.assertRaises(SystemExit):
            pr.main(["--tipo", "decretos", "--anos", "2026", "--conferir"])
        falhas = os.path.join(self.tmp.name, "PR", "_falhas.jsonl")
        with open(falhas, "a", encoding="utf-8") as f:
            f.write('{"codAto": "400001", "motivo": "anexos em PDF não coletados", "status": "sem_texto"}\n')
        rel = pr.conferir(itens)
        self.assertEqual((rel["retidos"], rel["faltando"], rel["pendencias"]), (1, [], False))
        with open(falhas, "a", encoding="utf-8") as f:
            f.write('{"item": "{\'codAto\': \'258039\', \'tipo\': \'11\'}", "erro": "The read operation timed out", "status": "erro"}\n')
            f.write('{"item": "{\'codAto\': \'999999\', \'tipo\': \'11\'}", "erro": "de outro lote", "status": "erro"}\n')
        rel = pr.conferir(itens)
        self.assertEqual(rel["erros_de_rede"], ["258039"])
        self.assertTrue(rel["pendencias"])

    def test_listagem_do_outro_ano_fora_do_ar_nao_interrompe_e_o_ato_fica_onde_foi_visto(self):
        with patch.dict(self.LISTAGENS, {"2025": ERRO_HTML}):
            pr.main(["--tipo", "decretos", "--anos", "2026", "--workers", "1"])
        self.assertIn("2026/dec-12323-2026-id384881.md", self.gravados())
        self.assertEqual(pr.SEM_INDICE, [])


# Recortes das páginas reais de exibirAto.do: a Lei 1918 (codAto 14467, junho de 1954) e o codAto 14469, sem ato.
ATO_HTML = """<form name="exibirAtoForm" method="post" action="/legislacao/exibirAto.do">
		<input type="hidden" name="codAto" value="14467">
		<input type="hidden" name="codTipoAto" value="1">
		<input type="hidden" name="dataAto" value="04/06/1954">
		<input type="hidden" name="nroAto" value="1918">
		<h3>Lei 1918 - 04 de Junho de 1954</h3>
		<br>
		Publicado no Di&aacute;rio Oficial n<sup>o</sup>. 76 de 7 de Junho de 1954
		<br><br>
					<p>
						<b class="labelAto">Súmula:</b>
						<a id='150308'>Abre à Secretaria de Educação e Cultura um crédito especial de Cr$ 200.000,00, como auxílio à Prefeitura de Morretes.<br/></a>
					</p>
					<p>
						<b class="labelAto"></b>
						<a id='150312'>Art. 1º. Fica aberto à Secretaria de Educação e Cultura, um crédito especial de Cr$ 200.000,00 (duzentos mil cruzeiros).<br/></a>
					</p>
</form>"""
SEM_ATO_HTML = """<form name="exibirAtoForm" method="post" action="/legislacao/exibirAto.do">
		<input type="hidden" name="codAto" value="">
		<input type="hidden" name="codTipoAto" value="">
		<h3></h3>
</form>"""


class AtosAvulsos(unittest.TestCase):
    """Junho de 1954 não sai em listagem alguma, mas cada lei abre pelo codAto."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        pr.RECUSADO.clear()
        self.addCleanup(pr.RECUSADO.clear)
        for modulo in (pr, comum):  # o _falhas.jsonl sai de comum.executar
            p = patch.object(modulo, "RAIZ_ESTADUAIS", self.tmp.name)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(pr, "caminhos", lambda uf, pasta, ano, slug: (
            os.path.join(self.tmp.name, uf, pasta, str(ano), slug + ".md"),
            os.path.join(self.tmp.name, uf, "_fonte", pasta, str(ano), slug + ".html.gz")))
        p.start()
        self.addCleanup(p.stop)
        self.pedidos = []

    def get(self, url, **kw):
        cod = url.split("codAto=")[1]
        self.pedidos.append(cod)
        return 200, (ATO_HTML if cod == "14467" else SEM_ATO_HTML).encode("utf-8"), "text/html;charset=UTF-8"

    def test_item_sai_da_pagina_do_ato_e_codato_vazio_e_apontado(self):
        with patch.object(pr.rede, "get", self.get):
            itens, sem_ato = pr.itens_avulsos(["14467", "14469"])
        self.assertEqual(sem_ato, ["14469"])
        self.assertEqual(len(itens), 1)
        self.assertEqual(itens[0]["codAto"], "14467")
        self.assertEqual(itens[0]["tipo"], "1")
        self.assertEqual(itens[0]["ano"], "1954")
        self.assertEqual(itens[0]["epigrafe"], "Lei 1918 - 04 de Junho de 1954")
        self.assertTrue(itens[0]["ementa"].startswith("Abre à Secretaria de Educação e Cultura"))
        self.assertTrue(itens[0]["ementa"].endswith("Prefeitura de Morretes."))

    def test_recusa_da_fonte_interrompe_sem_inventar_item(self):
        with patch.object(pr.rede, "get", lambda url, **kw: (403, b"", "")), self.assertRaises(RuntimeError):
            pr.itens_avulsos(["14467"])
        self.assertTrue(pr.RECUSADO.is_set())

    def test_execucao_grava_o_ato_pede_cada_pagina_uma_vez_e_termina_com_erro_pelo_codato_vazio(self):
        with patch.object(pr.rede, "get", self.get), self.assertRaises(SystemExit) as saida:
            pr.main(["--atos", "14467,14469", "--workers", "1"])
        self.assertIn("14469", str(saida.exception.code))
        self.assertNotIn("14467", str(saida.exception.code))
        self.assertEqual(sorted(self.pedidos), ["14467", "14469"])
        gravado = os.path.join(self.tmp.name, "PR", "leis-ordinarias", "1954", "lei-1918-1954-id14467.md")
        with open(gravado, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("data: 1954-06-04", texto)
        self.assertIn('ementa: "Abre à Secretaria de Educação e Cultura', texto)
        self.assertIn("exibirAto.do?action=iniciarProcesso&codAto=14467", texto)
        self.assertIn("Fica aberto à Secretaria de Educação e Cultura, um crédito especial de Cr$ 200.000,00", texto)

    def test_filtro_de_ano_vale_para_os_avulsos(self):
        with patch.object(pr.rede, "get", self.get), patch.object(pr, "executar") as executar:
            pr.main(["--atos", "14467", "--anos", "1955"])
        self.assertEqual(executar.call_args.args[1], [])


if __name__ == "__main__":
    unittest.main()
