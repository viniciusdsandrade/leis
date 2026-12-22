"""Emendas sem artigo inicial devem conservar promulgação e vigência explícitas."""
from pathlib import Path
import unittest
import hashlib
import json
import tempfile

from baixar_organicas_sapl import (FICHAS_CONFERIDAS, categoria_norma, com_a_ficha_conferida, corpo_integral_reconhecivel, data_da_epigrafe,
                                   data_da_sancao, data_diverge_do_ano, ementa_confirmada, motivo_retencao, recortar_entre, sem_ponto_de_milhar,
                                   titulo_com_data)
from comum import documento_para_md


class IntegralidadeSAPLTest(unittest.TestCase):
    def test_alias_loman_e_delegada_nao_vira_ordinaria(self):
        self.assertEqual(categoria_norma('Loman')[0], 'lei-organica')
        self.assertEqual(categoria_norma('Emenda à Loman')[0], 'emendas-lei-organica')
        self.assertIsNone(categoria_norma('Lei Delegada'))
        self.assertIsNone(categoria_norma('Projeto de Lei Ordinária'))
        self.assertEqual(categoria_norma('Leis Até 1948'), ('leis-ordinarias', 'Lei ordinária'))
        self.assertIsNone(categoria_norma('Leis Delegadas'))
        self.assertEqual(categoria_norma('Resoluções Até 1948'), ('resolucoes', 'Resolução'))
        self.assertEqual(categoria_norma('Decreto-lei'), ('decretos', 'Decreto-Lei'))
        self.assertEqual(categoria_norma('Decretos Até 1948'), ('decretos', 'Decreto'))

    def test_retencao_so_se_aplica_aos_bytes_revisados(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp)
            bruto = b'diario com colunas misturadas'
            (cache / 'retidos-integralidade.json').write_text(json.dumps({'1': {
                'sha256_fonte': hashlib.sha256(bruto).hexdigest(), 'motivo': 'rever separação'}}))
            self.assertEqual(motivo_retencao(cache, 1, bruto), 'rever separação')
            self.assertIsNone(motivo_retencao(cache, 1, b'novos bytes oficiais'))
            self.assertIsNone(motivo_retencao(cache, 2, bruto))

    def test_antigo_1_do_ocr_vale_como_rotulo_so_no_comeco_da_linha(self):
        base = "LEI Nº 6283 DE 28 DE SETEMBRO DE 1990\nA Câmara Municipal aprovou e eu, Prefeito, sanciono a seguinte lei:\n"
        self.assertTrue(corpo_integral_reconhecivel(base + "Antigo 1º \u00ad Fica denominada a Rua 96."))
        self.assertTrue(corpo_integral_reconhecivel(base + "Antigo 1º - Fica instituído o Conselho."))
        self.assertFalse(corpo_integral_reconhecivel(base + "Fica criado no antigo 1º - Distrito o posto."))
        self.assertFalse(corpo_integral_reconhecivel(base + "Antigo 1º Distrito de Campinas passa a bairro."))

    def test_texto_de_outra_norma_le_o_registro_por_host_e_id(self):
        import baixar_organicas_sapl as b
        with tempfile.TemporaryDirectory() as tmp:
            reg = Path(tmp) / "reg.json"
            reg.write_text(json.dumps({"sapl.x.leg.br": {"10": {"id_fonte": 11, "texto_integral": "https://sapl.x.leg.br/a.pdf",
                                                                 "sha256_fonte": "ab", "nota": "n"}}}))
            original, b.TEXTO_DE_OUTRA_NORMA = b.TEXTO_DE_OUTRA_NORMA, reg
            try:
                self.assertEqual(b.texto_de_outra_norma("sapl.x.leg.br", 10)["id_fonte"], 11)
                self.assertIsNone(b.texto_de_outra_norma("sapl.x.leg.br", 11))
                self.assertIsNone(b.texto_de_outra_norma("sapl.y.leg.br", 10))
            finally:
                b.TEXTO_DE_OUTRA_NORMA = original

    def test_rotulo_do_primeiro_artigo_com_defeito_vale_depois_da_formula_e_antes_do_art_2(self):
        # Natal: Leis 4.367/1993, 3.450/1986, 6.433/2014 e 4.807/1996
        base = "Faço saber que a Câmara Municipal aprovou e eu sanciono a seguinte Lei:\n\n"
        fim = "\n\nArt. 2º- Esta Lei entra em vigor na data de sua publicação."
        for rotulo in ("Art º- Fica o Executivo autorizado.", "1º- Fica reconhecido o Centro Social.", "At. 1o - Esta Lei institui o Plano.",
                       "Art.. 1º - Fica o Executivo autorizado.", "#### CAPÍTULO I DO PLANO\n\nAt. 1o - Esta Lei institui o Plano."):
            self.assertTrue(corpo_integral_reconhecivel(base + rotulo + fim), rotulo)
        self.assertFalse(corpo_integral_reconhecivel(base + "1º- Fica reconhecido o Centro Social."))  # sem o Art. 2º
        self.assertFalse(corpo_integral_reconhecivel("Do parecer:\n\n1º- Fica reconhecido o Centro." + fim))  # sem a fórmula
        self.assertFalse(corpo_integral_reconhecivel(base + "Fica reconhecido o Centro." + fim))

    def test_ficha_conferida_troca_numero_data_e_titulo_sem_mudar_a_original(self):
        # Natal: a ficha da Lei 4.490/1993 está com o número 4.489; a da 2.877/1981, com a data de 1977
        ficha = {"id": 6412, "numero": "4489", "ano": 1993, "data": "1993-10-14", "ementa": "e",
                 "__str__": "LEI ORDINÁRIA nº 4.489, de 14 de outubro de 1993"}
        nova = com_a_ficha_conferida(ficha, {"numero": "4490", "observacao_numero": "x"})
        self.assertEqual(nova["numero"], "4490")
        self.assertEqual(nova["__str__"], "LEI ORDINÁRIA nº 4.490, de 14 de outubro de 1993")
        self.assertEqual(ficha["numero"], "4489")
        nova = com_a_ficha_conferida(ficha, {"data": "1993-10-04", "ementa": "Aprova o Código Tributário do Município."})
        self.assertEqual(nova["__str__"], "LEI ORDINÁRIA nº 4.489, de 04 de outubro de 1993")
        self.assertEqual(categoria_norma("Lei", nova)[0], "codigo-tributario")

    def test_numero_da_ficha_perde_so_o_ponto_do_milhar(self):
        for numero, certo in (("7.318", "7318"), ("7318", "7318"), (7318, "7318"), ("1.234-A", "1234-A"), ("12.5", "12.5"), ("S/N", "S/N")):
            self.assertEqual(sem_ponto_de_milhar(numero), certo)

    def test_ementa_da_ficha_so_entra_quando_o_texto_a_confirma(self):
        corpo = "LEI N.: 03175/84\n\nDispõe sôbre o Plano Direto r de Organização Físico - Territorial do Municipio e dá outras providencias."
        ementa = "Dispõe sobre o Plano Diretor de Organização Físico\n- Territorial do Município e dá outras providências."
        self.assertEqual(ementa_confirmada(ementa, corpo), " ".join(ementa.split()))
        self.assertEqual(ementa_confirmada("Denomina Praça Manoel Matias um logradouro público do bairro de Petrópolis.", corpo), "")
        self.assertEqual(ementa_confirmada("", corpo), "")
        self.assertEqual(ementa_confirmada(None, corpo), "")

    def test_recorte_da_ficha_conferida_exige_marcas_unicas_e_em_ordem(self):
        corpo = "SUMÁRIO\n\nLEI Nº 1.517/65\n\nArt. 1º Esta lei.\n\nLEIS MODIFICADORAS\n\nLEI Nº 1.615/67"
        self.assertEqual(recortar_entre(corpo, "LEI Nº 1.517/65", "LEIS MODIFICADORAS"), "LEI Nº 1.517/65\n\nArt. 1º Esta lei.")
        self.assertEqual(recortar_entre(corpo, ate="LEI Nº 1.517/65"), "SUMÁRIO")
        for de, ate in (("LEI Nº 9", None), ("LEI Nº", None), ("LEIS MODIFICADORAS", "SUMÁRIO")):
            with self.assertRaises(RuntimeError):
                recortar_entre(corpo, de, ate)

    @unittest.skipUnless(FICHAS_CONFERIDAS.exists(), "o checkout esparso do CI não traz scripts/dados")
    def test_tabela_de_fichas_conferidas_diz_o_que_muda_e_por_que(self):
        tabela = json.loads(FICHAS_CONFERIDAS.read_text(encoding="utf-8"))
        self.assertTrue(tabela.pop("_sobre"))
        campos = {"sha256_fonte", "retida", "numero", "data", "ementa", "observacao_numero", "observacao_data", "recorte", "nota_do_texto",
                  "epigrafes_conferidas"}
        for host, fichas in tabela.items():
            for i, f in fichas.items():
                onde = f"{host} {i}"
                self.assertTrue(i.isdigit(), onde)
                self.assertRegex(f["sha256_fonte"], r"^[0-9a-f]{64}$", onde)
                self.assertGreater(len(f), 1, onde)
                self.assertLessEqual(set(f), campos, onde)
                if "retida" in f:
                    self.assertEqual(len(f), 2, onde)
                if "numero" in f:
                    self.assertTrue(f["numero"].isdigit() and f["observacao_numero"], onde)
                if "data" in f:
                    self.assertRegex(f["data"], r"^\d{4}-\d\d-\d\d$", onde)
                    self.assertTrue(f["observacao_data"], onde)
                if "recorte" in f:
                    self.assertLessEqual(set(f["recorte"]), {"de", "ate"}, onde)
                    self.assertTrue(f["nota_do_texto"], onde)

    def test_data_do_cadastro_de_outro_ano_e_retida(self):
        # Campinas, Lei 11.551: data "2000-03-05" no cadastro, ano 2003, publicada em 2003-05-13
        self.assertTrue(data_diverge_do_ano({'data': '2000-03-05', 'ano': 2003, 'data_publicacao': '2003-05-13'}))
        self.assertFalse(data_diverge_do_ano({'data': '2003-05-12', 'ano': 2003, 'data_publicacao': '2003-05-13'}))
        # lei de fim de ano publicada no ano seguinte não é erro
        self.assertFalse(data_diverge_do_ano({'data': '2002-12-30', 'ano': 2002, 'data_publicacao': '2003-01-02'}))
        # sem publicação para confirmar, não há como saber qual campo está errado
        self.assertFalse(data_diverge_do_ano({'data': '2002-03-14', 'ano': 2003, 'data_publicacao': None}))
        self.assertFalse(data_diverge_do_ano({'data': '', 'ano': 1990}))

    def test_rotulo_do_primeiro_artigo_com_erro_de_digitacao(self):
        self.assertTrue(corpo_integral_reconhecivel("DECRETA:\n\nArti. 1º Fica aberto um crédito."))
        self.assertTrue(corpo_integral_reconhecivel("DECRETA:\n\nArt . 1° Ficam revalidadas."))
        self.assertFalse(corpo_integral_reconhecivel("DECRETA:\n\n**Artigo 2º** - O Crédito aberto pelo artigo anterior."))

    def test_ocr_le_artigo_1_como_19_so_depois_da_formula_de_promulgacao(self):
        ocr = "> Texto obtido por OCR a partir de PDF escaneado; pode conter erros de reconhecimento.\n\n"
        base = (ocr + "DECRETO LEGISLATIVO N° 304 DE 11 DE NOVEMBRO DE 1991 CONCEDE A MEDALHA\n\n"
                "A Câmara Municipal aprovou e eu, seu Presidente, promulgo o seguinte Decreto Legislativo:\n\n")
        self.assertTrue(corpo_integral_reconhecivel(base + "Artigo 19 - Fica concedida a Medalha."))
        self.assertTrue(corpo_integral_reconhecivel(base + "Artigo 10- Fica concedida a Medalha."))
        self.assertTrue(corpo_integral_reconhecivel(ocr + "A CAMARA MUNICIPAL RESOLVE: Atigo 1.o - O Artigo 4.o passa a ter nova redação."))
        # sem a fórmula de promulgação antes, ou sem o aviso de OCR, "Artigo 19" é o décimo nono artigo
        self.assertFalse(corpo_integral_reconhecivel(ocr + "CONCEDE A MEDALHA\n\nArtigo 19 - Fica concedida a Medalha."))
        self.assertFalse(corpo_integral_reconhecivel(base.replace(ocr, "") + "Artigo 19 - Fica concedida a Medalha."))
        # texto que começa no meio: o primeiro rótulo é de outro artigo
        self.assertFalse(corpo_integral_reconhecivel(base + "Artigo 12 - Texto.\n\nArtigo 19 - Fica."))

    def test_data_da_epigrafe_corrige_ano_errado_do_cadastro(self):
        corpo = "Publicada no Diário Oficial do Município de Campinas em 15/03/2003\n\nLEI Nº. 11.481 DE 14 DE MARÇO DE 2003 DISPÕE SOBRE"
        norma = {'data': '2002-03-14', 'ano': 2003, 'data_publicacao': '2003-03-15'}
        self.assertEqual(data_da_epigrafe(corpo, norma), '2003-03-14')
        # ano da epígrafe diferente do ano da norma, ou publicação longe da data: não corrige
        self.assertIsNone(data_da_epigrafe(corpo.replace('DE 2003', 'DE 2002'), norma))
        self.assertIsNone(data_da_epigrafe(corpo, {**norma, 'data_publicacao': '2003-09-15'}))
        self.assertIsNone(data_da_epigrafe(corpo, {**norma, 'data_publicacao': None}))
        self.assertIsNone(data_da_epigrafe("Publicada em 15/03/2003\n\nLEI Nº 11.481 DISPÕE SOBRE", norma))
        self.assertEqual(titulo_com_data("Lei nº 11.481, de 14 de março de 2002", "2003-03-14"), "Lei nº 11.481, de 14 de março de 2003")
        self.assertEqual(titulo_com_data("Decreto Legislativo nº 3.591, de 16 de maio de 13", "2013-05-16"),
                         "Decreto Legislativo nº 3.591, de 16 de maio de 2013")

    def test_data_da_sancao_no_lugar_da_publicacao_so_no_sapl_que_troca_as_duas(self):
        natal, ficha = "sapl.natal.rn.leg.br", {"data": "1962-07-26", "data_publicacao": None}
        lei = ("PREFEITURA MUNICIPAL DO NATAL\n\n**Art. 2º** - Esta lei entrará em vigor na data de sua Públicaação.\n\n"
               "Prefeitura Municipal de Natal, 20 de julho de 1962.\n\nDjalma Maranhão PREFEITO\n\nPúblicado no D.O de 26/07/62.\n")
        self.assertEqual(data_da_sancao(natal, lei, ficha), "1962-07-20")
        self.assertEqual(data_da_sancao(natal, lei.replace("26/07/62", "26 de Julho de 1962"), ficha), "1962-07-20")
        self.assertEqual(data_da_sancao(natal, lei.replace("\n\nPúblicado no D.O de 26/07/62.", ""), {**ficha, "data_publicacao": "1962-07-26"}), "1962-07-20")
        self.assertEqual(data_da_sancao(natal, lei.replace(" de 26/07/62", ""), ficha), "1962-07-20")
        self.assertEqual(data_da_sancao(natal, lei.replace("Prefeitura Municipal de Natal", "Palacio Feliep Camrao, em Natal"), ficha), "1962-07-20")
        self.assertIsNone(data_da_sancao(natal, lei, {**ficha, "data_publicacao": "1962-07-28"}))
        self.assertIsNone(data_da_sancao("sapl.campinas.sp.leg.br", lei, ficha))
        for outro in (lei.replace("26/07/62", "27/07/62"),                     # a data da ficha não é a da publicação
                      lei.replace("20 de julho de 1962", "20 de julho de 1961"),  # fecho com o ano errado
                      lei.replace("20 de julho", "26 de julho"),
                      lei.replace("Prefeitura Municipal de Natal, 20", "Sala das Sessões, em Natal, 20")):  # sessão da Câmara
            self.assertIsNone(data_da_sancao(natal, outro, ficha))

    def test_promulgacao_em_terceira_pessoa_sem_adivinhar_artigo_um(self):
        base = 'EMENDA À LEI ORGÂNICA\nA Mesa PROMULGA a seguinte emenda.\nArt. 29. ' + 'Disposição material. ' * 40 + '\nArt. 2º Esta Emenda entra em vigor na data de publicação.'
        self.assertTrue(corpo_integral_reconhecivel(base, emenda=True))
        self.assertTrue(corpo_integral_reconhecivel(base.replace('PROMULGA', 'PROMULGAM'), emenda=True))
        self.assertFalse(corpo_integral_reconhecivel(base, emenda=False))
        self.assertFalse(corpo_integral_reconhecivel(base.replace('PROMULGA', 'propõe'), emenda=True))
        self.assertFalse(corpo_integral_reconhecivel(base.replace('vigor', 'observação'), emenda=True))

    def test_emenda_63_portovelho_cache_real_quando_disponivel(self):
        p = Path(__file__).resolve().parent.parent / 'municipais/_fonte/organicas-sapl/sapl.portovelho.ro.leg.br/13492.bin'
        if not p.exists():
            self.skipTest('captura oficial local não distribuída no Git')
        corpo, motivo = documento_para_md(p.read_bytes(), 'https://sapl.portovelho.ro.leg.br/media/emenda.pdf')
        self.assertIsNone(motivo)
        self.assertIn('PROMULGA', corpo)
        self.assertTrue(corpo_integral_reconhecivel(corpo, emenda=True))


if __name__ == '__main__':
    unittest.main()
