"""Coletor do CONFAZ: recorte do mapa do site, identidade pela epígrafe, data do ato e retenções."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_confaz as c

B = c.BASE + "legislacao/"


def pagina(*paragrafos):
    return ('<html><body><div id="content"><div id="parent-fieldname-text">'
            + "\n".join(p if p.startswith("<p") else f"<p>{p}</p>" for p in paragrafos) + "\n</div><div>rodapé</div></div></body></html>")


def item(secao, ano, numero, nome, icm=False):
    return {"secao": secao, "ano": ano, "numero": numero, "icm": icm, "url": f"{B}{secao}/{ano}/{nome}"}


# Como o portal publica: o antigo com a data só no fecho, o recente com a data na epígrafe.
CV_2004 = pagina(
    "<strong>CONVÊNIO ICMS 106/04</strong>", "<strong>Publicado no DOU de 30.09.04.</strong>",
    "<strong>Ratificação Nacional DOU de 19.10.04, pelo Ato Declaratório</strong>", "<strong>06/04.</strong>",
    "<strong>Autoriza o Estado do Piauí a conceder crédito fiscal presumido do ICMS na aquisição de equipamento Emissor "
    "de Cupom Fiscal (ECF).</strong>",
    "O Conselho Nacional de Política Fazendária - CONFAZ, na sua 115ª reunião ordinária, realizada em Aracaju, SE, no dia "
    "24 de setembro de 2004, tendo em vista o disposto na Lei Complementar n° 24, de 7 de janeiro de 1975, resolve "
    "celebrar o seguinte", "CONVÊNIO", "<strong>Cláusula primeira</strong>",
    "Fica o Estado do Piauí autorizado a conceder crédito fiscal presumido do ICMS.", "Cláusula segunda",
    "Este convênio entra em vigor na data da publicação de sua ratificação nacional.", "Aracaju, SE, 24 de setembro de 2004.")
PT_2012 = pagina(
    "PROTOCOLO ICMS 146, DE 28 DE SETEMBRO DE 2012", "· Publicado no DOU de 23.10.12, pelo Despacho 209/12 .",
    "Altera o Protocolo ICMS 11/91, que dispõe sobre a substituição tributária nas operações com cerveja.",
    "<strong>Os Estados do Acre, Alagoas e o Distrito Federal</strong>, neste ato representados pelos seus respectivos "
    "Secretários de Fazenda, resolvem celebrar o seguinte:", "P R O T O C O L O",
    "<strong>Cláusula primeira</strong> Fica acrescentado o § 3º à cláusula quarta do Protocolo ICMS 11/91.",
    "<strong>Cláusula segunda</strong> Este protocolo entra em vigor na data de sua publicação no Diário Oficial da União.")
AJ_2025 = pagina(
    "REVOGADO", "AJUSTE SINIEF Nº 11, DE 29 DE ABRIL DE 2025", "Publicado no DOU de 30.04.25, pelo Despacho 12/25.",
    "Alterado pelos Ajustes SINIEF 30/25, 43/25.", "Revogado, pelo Ajuste SINIEF 12/26, efeitos a partir de 09.04.26.",
    "Altera o Ajuste SINIEF nº 19, de 9 de dezembro de 2016, que institui a Nota Fiscal de Consumidor Eletrônica.",
    "<strong>O Conselho Nacional de Política Fazendária – CONFAZ e a Secretaria Especial da Receita Federal do Brasil"
    "</strong>, na 408ª Reunião Extraordinária do Conselho, realizada em Brasília, DF, no dia 29 de abril de 2025, resolvem "
    "celebrar o seguinte", "AJUSTE", "<strong>Cláusula primeira</strong> O Ajuste SINIEF nº 19 passa a vigorar com alterações.")
CV_1976 = pagina(
    "<strong>CONVÊNIO ICM 16/76</strong>", "<strong>Publicado no DOU de 30.06.76.</strong>",
    "<strong>Revogado pelo Conv. ICMS</strong>", "<strong>60/90, efeitos a partir de 05.10.90.</strong>",
    "<strong>Concede crédito presumido nas entradas de bens de capital de origem estrangeira.</strong>",
    "O Ministro da Fazenda e os Secretários de Fazenda ou Finanças dos Estados e do Distrito Federal, na 5ª Reunião "
    "Ordinária do Conselho de Política Fazendária, realizada em Brasília, DF, no dia 15 de junho de 1976, resolvem celebrar "
    "o seguinte", "CONVÊNIO", "Cláusula primeira", "Fica concedido crédito presumido.", "Brasília, DF, 15 de junho de 1976.")


class Recorte(unittest.TestCase):
    def test_enderecos_regulares_e_fora_do_recorte(self):
        xml = "".join(f"<url><loc>{B}{u}</loc></url>" for u in (
            "convenios/1975/CV013_75", "convenios/1989/CVM021_89", "convenios/1989/CV021_89", "convenios/2026/convenio-icms-122-26",
            "protocolos/2012/pt146_12", "protocolos/2018/protocolo-icms-ndeg-45-18", "ajustes/2014/AJ_014_14",
            "ajustes/2021/ajuste-sinief-48-21", "protocolos/2017-1/pt001_17", "protocolos/2017/pt001_17",
            "convenios/2018/convenio-icms-52-retificacao", "convenios/1975", "convenios/1967/CV_natal1",
            "convenios/1984/conveniosicms_1984", "ajustes/sinief/modelos/sn_70/guia", "convenios/1995/CV049_95an0.pdf/view",
            "ajustes/2005/AJ007_05_anterior", "convenios/1975/CV013_76", "despacho/2020/dp090_20",
            # despachos e atos COTEPE (28/11/2026)
            "despacho/2026/despacho-48-26", "despacho/2022/dp042_22_retif", "despacho/1999/despacho_1999",
            "despacho/2010/despachosecf_2010", "despacho/2009/ato-cotepe-icms-40-09", "atos/2021-1/ac065_21", "atos/2017/ac05_17",
            "atos/2021-1/ac_49_21", "atos/2021-1/ac-79-21", "atos/2021-1/aco53_21", "atos/2022/ato-cotepe-icms-84-22",
            "atos/2022/ato-cotepe-54-22", "atos/2020/ato-cotepe-icms-no-16-20", "atos/2018/atos-cotepe-icms-7-18",
            "atos/1977/atocotepe_1977", "atos/2014/ato-cotepe-icms-54-14-retificacao", "atos/2017/ato-cotepe-icms-1717"))
        itens, fora = c.itens_do_sitemap(xml)
        self.assertEqual([(i["secao"], i["ano"], i["numero"], i["icm"]) for i in itens], [
            ("ajustes", 2014, 14, False), ("ajustes", 2021, 48, False), ("atos", 2017, 5, False), ("atos", 2018, 7, False),
            ("atos", 2020, 16, False), ("atos", 2021, 49, False), ("atos", 2021, 53, False), ("atos", 2021, 65, False),
            ("atos", 2021, 79, False), ("atos", 2022, 54, False), ("atos", 2022, 84, False), ("convenios", 1975, 13, False),
            ("convenios", 1989, 21, False), ("convenios", 1989, 21, True), ("convenios", 2026, 122, False),
            ("despacho", 2020, 90, False), ("despacho", 2026, 48, False),
            ("protocolos", 2012, 146, False), ("protocolos", 2017, 1, False), ("protocolos", 2018, 45, False)])
        self.assertEqual({k: len(v) for k, v in fora.items()}, {
            "número repetido no mapa do site": 1, "retificação avulsa": 3, "fora das pastas de ano (modelos, índices, anexos)": 2,
            "convênio sem número (1966 a 1970)": 1, "índice do ano": 4, "arquivo anexo (PDF)": 1,
            "redação anterior ou republicação": 1, "ano do endereço diferente do da pasta": 1, "endereço fora do padrão": 2})


class Montagem(unittest.TestCase):
    def meta(self, it, html):
        estado, r = c.montar(it, html)
        self.assertEqual(estado, "ok", r)
        return dict(r["meta"]), r

    def test_convenio_antigo_com_a_data_no_fecho(self):
        meta, r = self.meta(item("convenios", 2004, 106, "CV106_04"), CV_2004)
        self.assertEqual((meta["titulo"], meta["tipo"], meta["numero"], meta["data"]),
                         ("Convênio ICMS nº 106, de 24 de setembro de 2004", "Convênio ICMS", "106", "2004-09-24"))
        self.assertEqual((meta["publicacao"], meta["data_publicacao"]), ("Publicado no DOU de 30.09.04.", "2004-09-30"))
        self.assertTrue(meta["ementa"].startswith("Autoriza o Estado do Piauí"))
        self.assertIsNone(meta["revogada"])
        self.assertNotIn("situacao_fonte", meta)
        self.assertEqual(r["slug"], "convenio-icms-106-2004")
        self.assertTrue(r["corpo"].startswith("# Convênio ICMS nº 106, de 24 de setembro de 2004\n\n**CONVÊNIO ICMS 106/04**"))
        self.assertNotIn("rodapé", r["corpo"])

    def test_convenio_sem_o_imposto_na_epigrafe_e_icms_de_1990_em_diante(self):
        html = CV_2004.replace("CONVÊNIO ICMS 106/04", "CONVÊNIO Nº 106, DE 24 DE SETEMBRO DE 2004")
        meta, r = self.meta(item("convenios", 2004, 106, "CV106_04"), html)
        self.assertEqual((meta["tipo"], r["slug"]), ("Convênio ICMS", "convenio-icms-106-2004"))
        self.assertIn("CONVÊNIO Nº 106, DE 24 DE SETEMBRO DE 2004", r["corpo"])
        # antes de 1990 a série tem ICM e AE: sem o imposto na epígrafe, o tipo fica como a fonte o traz
        antigo = html.replace("DE 2004", "DE 1984").replace("de 2004", "de 1984")
        meta, r = self.meta(item("convenios", 1984, 106, "CV106_84"), antigo)
        self.assertEqual((meta["tipo"], r["slug"]), ("Convênio", "convenio-106-1984"))
        protocolo = PT_2012.replace("PROTOCOLO ICMS 146, DE 28", "PROTOCOLO 146, DE 28")
        meta, r = self.meta(item("protocolos", 2012, 146, "pt146_12"), protocolo)
        self.assertEqual((meta["tipo"], r["slug"]), ("Protocolo ICMS", "protocolo-icms-146-2012"))

    def test_ato_que_ja_esta_no_acervo_pelo_diario_oficial_nao_ganha_segundo_arquivo(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            pasta, c.PASTA = c.PASTA, Path(tmp)
            try:
                it = item("convenios", 2021, 84, "CV084_21")
                self.assertFalse(c.ja_no_acervo_pelo_diario(it))
                (Path(tmp) / "convenios" / "2021").mkdir(parents=True)
                (Path(tmp) / "convenios" / "2021" / "convenio-icms-n-84-de-31-de-maio-de-2021-323170484.md").write_text("x")
                self.assertTrue(c.ja_no_acervo_pelo_diario(it))
                self.assertEqual(c.processar(None, it), ("pulado", None))
                self.assertFalse(c.ja_no_acervo_pelo_diario(item("convenios", 2021, 8, "CV008_21")))
            finally:
                c.PASTA = pasta

    def test_protocolo_com_a_data_na_epigrafe(self):
        meta, r = self.meta(item("protocolos", 2012, 146, "pt146_12"), PT_2012)
        self.assertEqual((meta["titulo"], meta["data"], meta["data_publicacao"]),
                         ("Protocolo ICMS nº 146, de 28 de setembro de 2012", "2012-09-28", "2012-10-23"))
        self.assertTrue(meta["ementa"].startswith("Altera o Protocolo ICMS 11/91"))
        self.assertEqual(r["slug"], "protocolo-icms-146-2012")

    def test_marca_de_revogado_antes_da_epigrafe_e_nota_de_revogacao(self):
        meta, r = self.meta(item("ajustes", 2025, 11, "AJ011_25"), AJ_2025)
        self.assertEqual((meta["titulo"], meta["revogada"]), ("Ajuste SINIEF nº 11, de 29 de abril de 2025", True))
        self.assertEqual(meta["situacao_fonte"], "Revogado, pelo Ajuste SINIEF 12/26, efeitos a partir de 09.04.26.")
        self.assertTrue(meta["ementa"].startswith("Altera o Ajuste SINIEF nº 19"))

    def test_nota_quebrada_em_dois_blocos_e_convenio_icm(self):
        meta, r = self.meta(item("convenios", 1976, 16, "CV016_76"), CV_1976)
        self.assertEqual((meta["tipo"], meta["data"], meta["revogada"]), ("Convênio ICM", "1976-06-15", True))
        self.assertEqual(meta["situacao_fonte"], "Revogado pelo Conv. ICMS 60/90, efeitos a partir de 05.10.90.")
        self.assertEqual(r["slug"], "convenio-icm-16-1976")

    def test_convenio_ae_da_serie_anterior_ao_confaz(self):
        for epigrafe in ("CONVÊNIO AE 16/76", "CONVÊNIO AE-16/76", "C ONVÊNIO AE 16/76"):
            with self.subTest(epigrafe):
                meta, r = self.meta(item("convenios", 1976, 16, "CV016_76"), CV_1976.replace("CONVÊNIO ICM 16/76", epigrafe))
                self.assertEqual((meta["tipo"], meta["titulo"], r["slug"]),
                                 ("Convênio AE", "Convênio AE nº 16, de 15 de junho de 1976", "convenio-ae-16-1976"))

    def test_revogado_a_partir_de_uma_data_e_do_ato_inteiro(self):
        html = CV_1976.replace("Revogado pelo Conv. ICMS", "Revogado a partir de 02.01.78 pelo Conv. ICM")
        self.assertIs(self.meta(item("convenios", 1976, 16, "CV016_76"), html)[0]["revogada"], True)

    def test_dispositivo_unico_sem_clausula_vale_com_o_verbo_e_o_fecho(self):
        unico = CV_1976.replace("<p>Cláusula primeira</p>", "").replace("Fica concedido crédito presumido.", "Os Estados signatários acordam em conceder crédito presumido.")
        self.assertEqual(self.meta(item("convenios", 1976, 16, "CV016_76"), unico)[0]["data"], "1976-06-15")
        sem_fecho = unico.replace("<p>Brasília, DF, 15 de junho de 1976.</p>", "")
        self.assertEqual(c.montar(item("convenios", 1976, 16, "CV016_76"), sem_fecho)[1]["motivo"], "texto sem cláusula nem artigo")

    def test_revogacao_parcial_e_sem_eficacia_nao_marcam_revogada(self):
        parcial = CV_1976.replace("Revogado pelo Conv. ICMS", "Revogada a cláusula segunda pelo Conv. ICMS")
        self.assertIsNone(self.meta(item("convenios", 1976, 16, "CV016_76"), parcial)[0]["revogada"])
        sem_eficacia = CV_1976.replace("Revogado pelo Conv. ICMS</strong>", "Sem eficácia em virtude de legislação posterior.</strong>") \
            .replace("<p><strong>60/90, efeitos a partir de 05.10.90.</strong></p>", "")
        meta = self.meta(item("convenios", 1976, 16, "CV016_76"), sem_eficacia)[0]
        self.assertEqual((meta["revogada"], meta["situacao_fonte"]), (None, "Sem eficácia em virtude de legislação posterior."))

    def test_epigrafe_em_dois_blocos_e_com_defeito_de_grafia_da_fonte(self):
        for epigrafe, numero, ano, nome, esperado in [
                ("<p><strong>PROTOCOLO ICMS</strong></p><p><strong>21/97</strong></p>", 21, 1997, "pt021_97", "1997-07-16"),
                ("<p>PROTOCOLO ICMS 99, DE 30 DE SETEMBRO DE 200 8</p>", 99, 2008, "pt099_08", "2008-09-30"),
                ("<p>PROTOCOLO ICMS 07, DE27 DE MARÇO DE 1997</p>", 7, 1997, "pt007_97", "1997-03-27"),
                ("<p>PROTOCOLO ICMS 23/19, DE 10 DE OUTUBRO DE 2019</p>", 23, 2019, "pt023_19", "2019-10-10"),
                ("<p>PROTOCOLO ICMS Nº 48, 09 DE DEZEMBRO DE 2021</p>", 48, 2021, "protocolo-icms-48-21", "2021-12-09"),
                ("<p>PROTOCOLO ICMS 3, DE 3 ABRIL DE 2009</p>", 3, 2009, "pt003_09", "2009-04-03"),
                ("<p>PROTOCOLO ICMS 23/17, DE 15 DE DEZEMBRO DE2017</p>", 23, 2017, "pt023_17", "2017-12-15"),
                ("<p>PROTOCOLO ICMS 14 , DE 1º DEABRIL DE 2011</p>", 14, 2011, "pt014_11", "2011-04-01"),
                ("<p>PROTOCOLO ICMS 77/18, DE 05DE JULHO DE 2018</p>", 77, 2018, "pt077_18", "2018-07-05"),
                ("<p>PROTOCOLO ICMS 80/18, DE05DE JULHO DE 2018</p>", 80, 2018, "pt080_18", "2018-07-05"),
                ("<p>PROTOCOLO ICMS 74, DE 04 D E AGOSTO DE 1992</p>", 74, 1992, "pt074_92", "1992-08-04"),
                ("<p>PROTOCOLO ICMS 90, DE 28 DE SETEMBRO D E 2010</p>", 90, 2010, "pt090_10", "2010-09-28"),
                ("<p>PROTOCOLO ICMS 29, DE 3 DE ABRIL 2009</p>", 29, 2009, "pt029_09", "2009-04-03"),
                ("<p>PROTOCOLO ICMS 89, DE 12 DE SETEMBRO DE DE 2016</p>", 89, 2016, "pt089_16", "2016-09-12"),
                ("<p>PROTOCOLOICMS 117, DE 26 DE DEZEMBRO DE 2011</p>", 117, 2011, "pt117_11", "2011-12-26"),
                ("<p>PROTOCOLO ICMS 91, DE 16 DE DEZEMBRODE 2011</p>", 91, 2011, "pt091_11", "2011-12-16"),
                ("<p>PROTOCOLO ICMS 100, DE 5 DE AGOSTO DE 2009 ()</p>", 100, 2009, "pt100_09", "2009-08-05")]:
            with self.subTest(nome):
                html = PT_2012.replace("<p>PROTOCOLO ICMS 146, DE 28 DE SETEMBRO DE 2012</p>", epigrafe)
                if "/97</strong>" in epigrafe:
                    html = html.replace("</div><div>rodapé", "<p>Salvador, BA, 16 de julho de 1997</p></div><div>rodapé")
                self.assertEqual(self.meta(item("protocolos", ano, numero, nome), html)[0]["data"], esperado)

    def test_epigrafe_de_convenio_com_a_palavra_partida_ou_com_barra(self):
        for bloco, numero in [("CON VÊNIO ICMS 51, DE 26 DE MARÇO DE 2010", 51), ("C ONVÊNIO ICMS 51, DE 26 DE MARÇO DE 2010", 51),
                              ("CONVÊNIO/ICMS Nº 2, DE 26 DE MARÇO DE 2010", 2)]:
            with self.subTest(bloco):
                lida = c.ler_epigrafe([bloco])
                self.assertEqual((lida["especie"], lida["imposto"], lida["numero"], lida["data"]),
                                 ("convenio", "icms", numero, "2010-03-26"))
        # o mês truncado, o ano truncado e a epígrafe sem a espécie continuam sem leitura
        for bloco in ("CONVÊNIO ICMS 183/19, DE 10 DE OUTUBR DE 2019", "ICMS 50/18, DE 05 DE JULHO DE 2018",
                      "CONVÊNIO ICMS 50/20, DE 30 DE JULHO DE 202"):
            with self.subTest(bloco):
                self.assertIsNone(c.ler_epigrafe([bloco]))

    def test_retencoes(self):
        casos = {
            "epígrafe com espécie, número ou ano diferentes": (item("convenios", 2004, 107, "CV107_04"), CV_2004),
            "epígrafe com espécie, número ou ano diferentes dos": (item("convenios", 2005, 106, "CV106_05"), CV_2004),
            "epígrafe com espécie": (item("protocolos", 2004, 106, "pt106_04"), CV_2004),
            "epígrafe com espécie, número": (item("convenios", 1976, 16, "CVM016_76", icm=True), CV_1976.replace("ICM 16/76", "ICMS 16/76")),
            "epígrafe do ato não reconhecida": (item("convenios", 2004, 106, "CV106_04"), CV_2004.replace("CONVÊNIO ICMS 106/04", "RETIFICAÇÃO")),
            "imagem no corpo": (item("convenios", 2004, 106, "CV106_04"), CV_2004.replace("<p>CONVÊNIO</p>", '<p><img src="data:image/png;base64,AAAA"></p>')),
            "fecho e preâmbulo com datas diferentes": (item("convenios", 2004, 106, "CV106_04"), CV_2004.replace("Aracaju, SE, 24 de setembro", "Aracaju, SE, 25 de setembro")),
            "epígrafe e preâmbulo com datas diferentes": (item("ajustes", 2025, 11, "AJ011_25"), AJ_2025.replace("DE 29 DE ABRIL DE 2025", "DE 1º DE MAIO DE 2025")),
            "publicação no DOU anterior à data do ato": (item("protocolos", 2012, 146, "pt146_12"), PT_2012.replace("23.10.12", "23.09.12")),
            "data do ato não encontrada": (item("convenios", 2004, 106, "CV106_04"),
                                           CV_2004.replace("no dia 24 de setembro de 2004", "nesta data").replace("<p>Aracaju, SE, 24 de setembro de 2004.</p>", "")),
            "texto sem cláusula nem artigo": (item("convenios", 2004, 106, "CV106_04"),
                                              CV_2004.replace("Cláusula", "Item").replace("resolve celebrar", "aprova")),
            "página sem o bloco de texto": (item("convenios", 2004, 106, "CV106_04"), "<html><body>Página não encontrada</body></html>"),
        }
        for motivo, (it, html) in casos.items():
            with self.subTest(motivo):
                estado, r = c.montar(it, html)
                self.assertEqual(estado, "retido")
                self.assertIn(motivo, r["motivo"])

    def test_imagem_pendente_monta_o_ato_sem_a_imagem_e_diz_quantas_ficaram_de_fora(self):
        it = item("convenios", 2004, 106, "CV106_04")
        com_imagem = CV_2004.replace("<p>Aracaju, SE", '<p>ANEXO</p><p><img alt="" src="data:image/png;base64,AAAABBBB" />'
                                     '</p><p><IMG src="https://exemplo/modelo.gif"></p><p>Aracaju, SE')
        self.assertEqual(c.montar(it, com_imagem)[1]["motivo"], c.IMAGEM_NO_CORPO)
        estado, r = c.montar(it, com_imagem, imagem_pendente=True)
        self.assertEqual(estado, "ok", r)
        meta = dict(r["meta"])
        self.assertTrue(meta["imagens_nao_transcritas"].startswith("2 imagens no corpo do ato"))
        self.assertEqual(r["imagens"], {"imagens": 2, "maior_imagem_bytes": 6})
        self.assertNotIn("base64", r["corpo"])
        self.assertNotIn("modelo.gif", r["corpo"])
        self.assertIn("ANEXO", r["corpo"])
        # o ato sem imagem sai igual com ou sem a opção, e sem o campo
        sem = c.montar(it, CV_2004, imagem_pendente=True)[1]
        self.assertEqual(sem, c.montar(it, CV_2004)[1])
        self.assertNotIn("imagens", sem)
        self.assertNotIn("imagens_nao_transcritas", dict(sem["meta"]))
        # as outras condições continuam valendo
        outra_data = com_imagem.replace("Aracaju, SE, 24 de setembro", "Aracaju, SE, 25 de setembro")
        self.assertEqual(c.montar(it, outra_data, imagem_pendente=True)[1]["motivo"], "fecho e preâmbulo com datas diferentes")

    def test_imagem_pendente_grava_o_arquivo_e_anota_a_pendencia(self):
        import gzip
        import hashlib
        import json
        import tempfile
        html = CV_2004.replace("<p>Aracaju, SE", '<p><img src="data:image/png;base64,AAAA"></p><p>Aracaju, SE')
        it = item("convenios", 2004, 106, "CV106_04")
        with tempfile.TemporaryDirectory() as tmp:
            antes = c.RAIZ, c.PASTA, c.FONTE, c.IMAGENS_PENDENTES
            c.RAIZ = Path(tmp)
            c.PASTA, c.FONTE = c.RAIZ / "reguladores" / "confaz", c.RAIZ / "reguladores" / "_fonte" / "confaz"
            c.IMAGENS_PENDENTES = c.PASTA / "_imagens_pendentes.jsonl"
            try:
                cache = c.FONTE / "convenios" / "2004" / "cv106_04.html.gz"
                cache.parent.mkdir(parents=True)
                with gzip.open(cache, "wb") as f:
                    f.write(html.encode("utf-8"))
                estado, falha = c.processar(None, it)  # sem a opção, continua retido
                self.assertEqual((estado, falha["motivo"]), ("retido", c.IMAGEM_NO_CORPO))
                self.assertFalse(c.IMAGENS_PENDENTES.exists())
                self.assertEqual(c.processar(None, it, imagem_pendente=True), ("ok", None))
                md = c.PASTA / "convenios" / "2004" / "convenio-icms-106-2004.md"
                self.assertIn('imagens_nao_transcritas: "1 imagem no corpo do ato', md.read_text(encoding="utf-8"))
                self.assertEqual([json.loads(l) for l in c.IMAGENS_PENDENTES.read_text(encoding="utf-8").splitlines()], [{
                    "path": "reguladores/confaz/convenios/2004/convenio-icms-106-2004.md", "url": it["url"],
                    "sha256_html": hashlib.sha256(html.encode("utf-8")).hexdigest(), "imagens": 1, "maior_imagem_bytes": 3}])
            finally:
                c.RAIZ, c.PASTA, c.FONTE, c.IMAGENS_PENDENTES = antes

    def test_fecho_desempata_a_epigrafe_e_o_preambulo_de_datas_diferentes(self):
        it = item("ajustes", 2025, 11, "AJ011_25")
        fecho = lambda html, *datas: html.replace("</div><div>rodapé", "".join(f"<p>Brasília, DF, {d}.</p>" for d in datas) + "</div><div>rodapé")
        # a epígrafe traz outra data (no portal, quase sempre a da publicação); o preâmbulo e o fecho, a do ato
        na_epigrafe = AJ_2025.replace("DE 29 DE ABRIL DE 2025", "DE 30 DE ABRIL DE 2025")
        meta, r = self.meta(it, fecho(na_epigrafe, "29 de abril de 2025"))
        self.assertEqual((meta["data"], meta["data_na_epigrafe_da_fonte"]), ("2025-04-29", "2025-04-30"))
        self.assertEqual(meta["titulo"], "Ajuste SINIEF nº 11, de 29 de abril de 2025")
        self.assertIn("AJUSTE SINIEF Nº 11, DE 30 DE ABRIL DE 2025", r["corpo"])  # a redação da fonte fica no corpo
        self.assertNotIn("data_no_preambulo_da_fonte", meta)
        # o erro é do preâmbulo: a epígrafe e o fecho concordam
        no_preambulo = AJ_2025.replace("no dia 29 de abril de 2025", "no dia 29 de março de 2025")
        meta = self.meta(it, fecho(no_preambulo, "29 de abril de 2025"))[0]
        self.assertEqual((meta["data"], meta["data_no_preambulo_da_fonte"]), ("2025-04-29", "2025-03-29"))
        self.assertNotIn("data_na_epigrafe_da_fonte", meta)
        # sem fecho, com um fecho para cada data ou com o fecho numa terceira data, continua retido
        for caso in (na_epigrafe, fecho(na_epigrafe, "29 de abril de 2025", "30 de abril de 2025"),
                     fecho(na_epigrafe, "30 de abril de 2025", "29 de abril de 2025"), fecho(na_epigrafe, "28 de abril de 2025"),
                     no_preambulo, fecho(no_preambulo, "29 de março de 2025", "29 de abril de 2025")):
            estado, r = c.montar(it, caso)
            self.assertEqual((estado, r.get("motivo")), ("retido", "epígrafe e preâmbulo com datas diferentes"), caso[-200:])
        # a data que o fecho confirma ainda tem de passar pelas outras condições: publicação anterior ao ato retém
        publicado_antes = fecho(na_epigrafe, "29 de abril de 2025").replace("30.04.25", "28.04.25")
        self.assertEqual(c.montar(it, publicado_antes)[1]["motivo"], "publicação no DOU anterior à data do ato")
        # quando as datas concordam o cabeçalho não ganha campo
        igual = self.meta(it, fecho(AJ_2025, "29 de abril de 2025"))[0]
        self.assertFalse({"data_na_epigrafe_da_fonte", "data_no_preambulo_da_fonte"} & set(igual))

    def test_data_de_outro_ano_no_fecho_de_um_anexo_nao_e_a_do_ato(self):
        html = CV_1976.replace("</div><div>rodapé", "<p>Rio de Janeiro, 8 de abril de 1974.</p></div><div>rodapé")
        self.assertEqual(self.meta(item("convenios", 1976, 16, "CV016_76"), html)[0]["data"], "1976-06-15")

    def test_fecho_com_a_uf_entre_parenteses_ou_sem_o_de_antes_do_ano(self):
        sem_preambulo = CV_1976.replace("no dia 15 de junho de 1976", "nesta data")
        for fecho, esperado in [("Rio de Janeiro (GB), 23 de junho de 1976.", "1976-06-23"), ("Teresina, PI, 15 de junho 1976.", "1976-06-15"),
                                ("Brasília, 1º de junho de 1976", "1976-06-01"), ("Brasília, (DF) em 14 de junho de 1976.", "1976-06-14"),
                                ("Cidade do Salvador, Estado da Bahia, em 4 de junho de 1976.", "1976-06-04"),
                                ("Rio de janeiro aos 5 de junho de 1976.", "1976-06-05"), ("Em 30 de junho de 1976.", "1976-06-30"),
                                ("Em, 21 de junho de 1976.", "1976-06-21"), ("Brasília, DF 12 de junho de 1976.", "1976-06-12"), ("Brasília, DF, no dia 26 junho de 1976.", "1976-06-26"),
                                ("Brasília, DF, de 21 de junho de 1976.", "1976-06-21"),
                                ("Goiânia (GO)/Miracema do Norte (TO), 2 de junho de 1976.", "1976-06-02"),
                                ("Curitiba, Pr/Goiânia, GO, 12 de junho de 1976.", "1976-06-12"),
                                ("Brasília ( DF)/Cuiabá(MT), 25 de junho de 1976.", "1976-06-25"),
                                ("Cuiabá, Florianópolis, 30 de junho de 1976.", "1976-06-30")]:
            with self.subTest(fecho):
                html = sem_preambulo.replace("Brasília, DF, 15 de junho de 1976.", fecho)
                self.assertEqual(self.meta(item("convenios", 1976, 16, "CV016_76"), html)[0]["data"], esperado)
        # frase que só termina numa data não é fecho
        for frase in ("Produz efeitos a partir de 1º de junho de 1976.", "Vigora até 30 de junho de 1976.", "Brasília, DF, em de junho. de 1976.",
                      "Alterado pelo Prot. ICM 61/76, de 30 de junho de 1976.", "Prorrogado, até 30 de junho de 1976.", "Assinado em 14 de junho de 1976.",
                      "Este protocolo entra em vigor na data de sua publicação, em 30 de junho de 1976.",
                      "Este protocolo entra em vigor na data de sua publicação, produzindo efeitos desde 17 de junho de 1976."):
            with self.subTest(frase):
                html = sem_preambulo.replace("Brasília, DF, 15 de junho de 1976.", frase)
                self.assertEqual(c.montar(item("convenios", 1976, 16, "CV016_76"), html)[1]["motivo"],
                                 "data do ato não encontrada na epígrafe, no fecho nem no preâmbulo")

    def test_aspa_solta_antes_da_epigrafe_e_o_verbo_decidem_no_ato_de_dispositivo_unico(self):
        self.assertEqual(c.ler_epigrafe(["‘PROTOCOLO ICM 48/76"])["numero"], 48)
        unico = CV_1976.replace("<p>Cláusula primeira</p>", "").replace("Fica concedido crédito presumido.", "DECIDEM prorrogar a vigência do referido Convênio.")
        self.assertEqual(self.meta(item("convenios", 1976, 16, "CV016_76"), unico)[0]["data"], "1976-06-15")

    def test_citacao_de_outro_ato_no_alto_nao_e_epigrafe(self):
        html = CV_2004.replace("<p><strong>CONVÊNIO ICMS 106/04</strong></p>", "<p>Convênio ICMS 106/04, que autoriza o Piauí</p>")
        self.assertEqual(c.montar(item("convenios", 2004, 106, "CV106_04"), html)[1]["motivo"], "epígrafe do ato não reconhecida")

    def test_data_de_publicacao_implausivel_fica_so_no_texto(self):
        for errada in ("30.09.94", "30.09.05"):  # fora do intervalo de anos; mais de 180 dias depois do ato
            with self.subTest(errada):
                meta = self.meta(item("convenios", 2004, 106, "CV106_04"), CV_2004.replace("30.09.04", errada))[0]
                self.assertEqual(meta["publicacao"], f"Publicado no DOU de {errada}.")
                self.assertNotIn("data_publicacao", meta)


# Despachos e atos COTEPE como o portal os publica (páginas de 28/11/2026, encurtadas)
DP_2019 = pagina(
    "<strong>DESPACHO 48, DE 10 DE JULHO DE 2019</strong>", "Publicado no DOU de 11.07.19.",
    "Publica o 4º Termo Aditivo ao Acordo de Cooperação 01/18 - SVBA, de 15 de agosto de 2018.",
    "O Diretor do Conselho Nacional de Política Fazendária - CONFAZ, no uso das atribuições que lhe são conferidas pelo "
    "inciso IX, do art. 5º do Regimento do CONFAZ, torna público o 4º Termo Aditivo ao Acordo de Cooperação 01/18.",
    "ACORDO DE COOPERAÇÃO 01/2018 – SVBA - 4º TERMO ADITIVO", "BRUNO PESSANHA NEGRIS")
DP_2007 = pagina(
    "<strong>DESPACHO DO SECRETÁRIO-EXECUTIVO</strong>", "Em 12 de setembro de 2007", "· Publicado no DOU de 18.09.07.",
    "PERCEPTION - Termo Descritivo Funcional nº 019/2007.",
    "Nº 75 - O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ, no uso das atribuições que lhe "
    "são conferidas pelo inciso IX, do art. 5º do Regimento do CONFAZ, torna público o termo descritivo funcional abaixo.",
    "TERMO DESCRITIVO FUNCIONAL", "MANUEL DOS ANJOS MARQUES TEIXEIRA")
DP_2000 = pagina(
    "MINISTÉRIO DA FAZENDA", "CONSELHO NACIONAL DE POLÍTICA FAZENDÁRIA - CONFAZ", "SECRETARIA-EXECUTIVA",
    "Despacho nº 04/00, de29.03.00, do Secretário-Executivo da COTEPE/ICMS.",
    "Dispõe sobre alteração de dados da conta corrente da Secretaria de Estado da Fazenda do Amapá.",
    "Em vista da alteração da relação anexa ao Convênio celebrado em 22 de agosto de 1989, entre as Secretarias de Fazenda "
    "e os Bancos, passam a ser os seguintes os dados da conta corrente:", "Código da agência: 0658",
    "Brasília, DF, 29 de março de 2000", "Manuel dos Anjos Marques Teixeira - Secretário-Executivo")
AC_1977 = pagina(
    "<strong>ATO COTEPE/ICM Nº 05/77, DE 06 DE OUTUBRO DE 1977.</strong>", "(DOU 11.10.77)",
    "Ratifica os Convênios ICM de números 20 a 34/77.",
    "O Presidente da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, no uso da atribuição que lhe confere o artigo 36, "
    "§ 1º, do Regimento do Conselho Nacional de Política Fazendária,", "DECLARA",
    "Ratificados os seguintes Convênios ICM, celebrados na reunião do Conselho de Política Fazendária de 15 de setembro de "
    "1977:", "Convênio ICM 20/77 - Prorroga para 31 dezembro de 1982 o prazo limite.", "Brasília, DF, 06 de outubro de 1977.",
    "Marcos Amorim Netto")
AC_2022 = pagina(
    "<strong>ATO COTEPE/ICMS Nº 84, DE 20 DE SETEMBRO DE 2022</strong>", "Publicado no DOU de 21.09.22",
    "Revogado pelo Ato COTEPE/ICMS 12/24.",
    "Altera o Anexo II do Ato COTEPE/ICMS nº 26/16, que divulga a relação dos contribuintes credenciados.",
    "O Diretor da Secretaria-Executiva do Conselho Nacional de Política Fazendária - CONFAZ, no uso das atribuições, "
    "CONSIDERANDO a solicitação recebida da Secretaria de Fazenda do Estado do Espírito Santo, torna público:",
    "Art. 1º O Anexo II do Ato COTEPE/ICMS nº 26/16 passa a vigorar com a seguinte redação.",
    "Diretor da Secretaria-Executiva do CONFAZ")


class DespachosEAtosCotepe(unittest.TestCase):
    def meta(self, it, html):
        estado, r = c.montar_dc(it, html)
        self.assertEqual(estado, "ok", r)
        return dict(r["meta"]), r

    def test_despacho_com_a_data_na_epigrafe(self):
        meta, r = self.meta(item("despacho", 2019, 48, "dp048_19"), DP_2019)
        self.assertEqual((meta["titulo"], meta["tipo"], meta["numero"], meta["data"]),
                         ("Despacho nº 48, de 10 de julho de 2019", "Despacho", "48", "2019-07-10"))
        self.assertEqual((meta["publicacao"], meta["data_publicacao"]), ("Publicado no DOU de 11.07.19.", "2019-07-11"))
        self.assertEqual(meta["ementa"], "Publica o 4º Termo Aditivo ao Acordo de Cooperação 01/18 - SVBA, de 15 de agosto de 2018.")
        self.assertEqual(r["slug"], "despacho-48-2019")
        self.assertEqual(c.caminho_md(item("despacho", 2019, 48, "dp048_19"), r["slug"]),
                         c.PASTA / "despachos" / "2019" / "despacho-48-2019.md")

    def test_despacho_de_2007_a_2017_com_o_numero_no_paragrafo_da_autoridade(self):
        meta, r = self.meta(item("despacho", 2007, 75, "dp075_07"), DP_2007)
        self.assertEqual((meta["titulo"], meta["data"], meta["ementa"]),
                         ("Despacho nº 75, de 12 de setembro de 2007", "2007-09-12", "PERCEPTION - Termo Descritivo Funcional nº 019/2007."))
        self.assertEqual(meta["data_publicacao"], "2007-09-18")
        # outro número no parágrafo da autoridade: não é o ato do endereço
        estado, r = c.montar_dc(item("despacho", 2007, 76, "dp076_07"), DP_2007)
        self.assertEqual((estado, r["motivo"]), ("retido", "epígrafe com espécie, número ou ano diferentes dos do endereço"))
        # sem a linha "Em <data>" não há data nem número afirmados
        estado, r = c.montar_dc(item("despacho", 2007, 75, "dp075_07"), DP_2007.replace("Em 12 de setembro de 2007", "Brasília"))
        self.assertEqual((estado, r["motivo"]), ("retido", "epígrafe do ato não reconhecida"))

    def test_despacho_que_publica_normas_fica_sem_ementa(self):
        # o bloco antes da autoridade é a nota do portal que aponta para as normas publicadas, não uma ementa; ela
        # continua no texto
        nota = "· Texto completo, em separado, das normas que integram este Despacho."
        html = DP_2007.replace("PERCEPTION - Termo Descritivo Funcional nº 019/2007.", nota)
        meta, r = self.meta(item("despacho", 2007, 75, "dp075_07"), html)
        self.assertNotIn("ementa", meta)
        self.assertIn("Texto completo, em separado, das normas que integram este Despacho.", r["corpo"])
        # com as palavras coladas, como em boa parte das páginas de 2006 a 2016
        for colada in ("Textocompleto, em separado", "Texto completo, emseparado"):
            meta, _ = self.meta(item("despacho", 2007, 75, "dp075_07"), html.replace("Texto completo, em separado", colada))
            self.assertNotIn("ementa", meta)
        # a ementa verdadeira antes da nota continua sendo a ementa
        meta, _ = self.meta(item("despacho", 2007, 75, "dp075_07"), DP_2007.replace(
            "PERCEPTION - Termo Descritivo Funcional nº 019/2007.", "PERCEPTION - Termo Descritivo Funcional nº 019/2007.</p><p>" + nota))
        self.assertEqual(meta["ementa"], "PERCEPTION - Termo Descritivo Funcional nº 019/2007.")

    def test_despacho_antigo_com_a_data_numerica_e_a_autoridade_na_epigrafe(self):
        meta, r = self.meta(item("despacho", 2000, 4, "dp004_00"), DP_2000)
        self.assertEqual((meta["titulo"], meta["data"]), ("Despacho nº 4, de 29 de março de 2000", "2000-03-29"))
        self.assertTrue(meta["ementa"].startswith("Dispõe sobre alteração de dados da conta corrente"))
        self.assertIn("Código da agência: 0658", r["corpo"])
        # o fecho com outro dia desmente a epígrafe
        estado, r = c.montar_dc(item("despacho", 2000, 4, "dp004_00"), DP_2000.replace("29 de março de 2000", "30 de março de 2000"))
        self.assertEqual((estado, r["motivo"]), ("retido", "epígrafe e fecho com datas diferentes"))

    def test_ato_cotepe_antigo_com_a_publicacao_entre_parenteses(self):
        meta, r = self.meta(item("atos", 1977, 5, "ac005_77"), AC_1977)
        self.assertEqual((meta["titulo"], meta["tipo"], meta["data"]),
                         ("Ato COTEPE/ICM nº 5, de 6 de outubro de 1977", "Ato COTEPE/ICM", "1977-10-06"))
        self.assertEqual((meta["publicacao"], meta["data_publicacao"]), ("DOU 11.10.77", "1977-10-11"))
        self.assertEqual(meta["ementa"], "Ratifica os Convênios ICM de números 20 a 34/77.")
        self.assertEqual(r["slug"], "ato-cotepe-icm-5-1977")
        self.assertEqual(c.caminho_md(item("atos", 1977, 5, "ac005_77"), r["slug"]),
                         c.PASTA / "atos-cotepe" / "1977" / "ato-cotepe-icm-5-1977.md")

    def test_ato_cotepe_com_hifen_ou_barra_na_epigrafe_e_sem_o_dia(self):
        for epigrafe in ("ATO COTEPE-ICM Nº 05/77, DE 06 DE OUTUBRO DE 1977.", "ATO/COTEPE/ICM Nº 05/77, DE 06 DE OUTUBRO DE 1977."):
            with self.subTest(epigrafe):
                meta, r = self.meta(item("atos", 1977, 5, "ac005_77"), AC_1977.replace("ATO COTEPE/ICM Nº 05/77, DE 06 DE OUTUBRO DE 1977.", epigrafe))
                self.assertEqual((meta["titulo"], meta["data"]), ("Ato COTEPE/ICM nº 5, de 6 de outubro de 1977", "1977-10-06"))
        # sem o dia na epígrafe ("DE DE OUTUBRO DE 1977"): a data é a do fecho, que tem de ser do mesmo mês
        sem_dia = AC_1977.replace("DE 06 DE OUTUBRO DE 1977.", "DE DE OUTUBRO DE 1977.")
        meta, r = self.meta(item("atos", 1977, 5, "ac005_77"), sem_dia)
        self.assertEqual(meta["data"], "1977-10-06")
        estado, r = c.montar_dc(item("atos", 1977, 5, "ac005_77"), sem_dia.replace("06 de outubro de 1977.", "06 de novembro de 1977."))
        self.assertEqual((estado, r["motivo"]), ("retido", "epígrafe e fecho com datas diferentes"))

    def test_ato_cotepe_recente_revogado(self):
        meta, r = self.meta(item("atos", 2022, 84, "ato-cotepe-icms-84-22"), AC_2022)
        self.assertEqual((meta["titulo"], meta["data"], meta["revogada"], meta["situacao_fonte"]),
                         ("Ato COTEPE/ICMS nº 84, de 20 de setembro de 2022", "2022-09-20", True, "Revogado pelo Ato COTEPE/ICMS 12/24."))
        self.assertTrue(meta["ementa"].startswith("Altera o Anexo II do Ato COTEPE/ICMS nº 26/16"))

    def test_retencoes_dos_despachos_e_atos(self):
        casos = {
            "epígrafe do ato não reconhecida": (item("atos", 1999, 64, "ac064_99"), pagina(
                "Publicação no DOU de 04.06.99", "ANEXO AO ATO COTEPE/ICMS Nº 64/99", "PARECER Nº 59, DE 21 DE MAIO DE 1999",
                "O Grupo de Trabalho 46 - Equipamento Emissor de Cupom Fiscal, da COTEPE/ICMS, na reunião realizada.")),
            "epígrafe com espécie, número ou ano diferentes dos do endereço": (item("atos", 1978, 5, "ac005_78"), AC_1977),
            "texto sem a autoridade que assina ou decide": (item("despacho", 2019, 48, "dp048_19"), pagina(
                "DESPACHO 48, DE 10 DE JULHO DE 2019", "Publicado no DOU de 11.07.19.", "ACORDO DE COOPERAÇÃO 01/2018 – SVBA")),
            "publicação no DOU anterior à data do ato": (item("despacho", 2019, 48, "dp048_19"),
                                                         DP_2019.replace("11.07.19", "09.07.19")),
            c.IMAGEM_NO_CORPO: (item("despacho", 2019, 48, "dp048_19"),
                                DP_2019.replace("BRUNO PESSANHA NEGRIS", '<img src="data:image/png;base64,AAAA"/>')),
        }
        for motivo, (it, html) in casos.items():
            with self.subTest(motivo):
                estado, r = c.montar_dc(it, html)
                self.assertEqual((estado, r["motivo"]), ("retido", motivo))
        # o ato COTEPE/PMPF é de outra seção do portal
        estado, r = c.montar_dc(item("atos", 2022, 84, "ac084_22"), AC_2022.replace("COTEPE/ICMS Nº 84", "COTEPE/PMPF Nº 84"))
        self.assertEqual((estado, r["motivo"]), ("retido", "epígrafe do ato não reconhecida"))

    def test_ato_ou_despacho_que_ja_esta_no_acervo_pelo_diario_oficial(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            pasta, c.PASTA = c.PASTA, Path(tmp)
            try:
                ato, despacho = item("atos", 2018, 13, "ato-cotepe-icms-13-18"), item("despacho", 2025, 1, "despacho-1-25")
                self.assertFalse(c.ja_no_acervo_pelo_diario(ato) or c.ja_no_acervo_pelo_diario(despacho))
                (Path(tmp) / "atos-normativos" / "2018").mkdir(parents=True)
                (Path(tmp) / "atos-normativos" / "2025").mkdir(parents=True)
                (Path(tmp) / "atos-normativos" / "2018" / "ato-cotepe-icms-n-13-de-7-de-marco-de-2018-5758291.md").write_text("x")
                (Path(tmp) / "atos-normativos" / "2025" / "despacho-n-1-de-9-de-janeiro-de-2025-606521059.md").write_text("x")
                self.assertTrue(c.ja_no_acervo_pelo_diario(ato) and c.ja_no_acervo_pelo_diario(despacho))
                # o mesmo número de outro ano não é o mesmo ato
                self.assertFalse(c.ja_no_acervo_pelo_diario(item("atos", 2019, 13, "ato-cotepe-icms-13-19")))
                self.assertFalse(c.ja_no_acervo_pelo_diario(item("atos", 2018, 1, "ato-cotepe-icms-1-18")))
                self.assertEqual(c.processar(None, ato), ("pulado", None))
            finally:
                c.PASTA = pasta


if __name__ == "__main__":
    unittest.main()
