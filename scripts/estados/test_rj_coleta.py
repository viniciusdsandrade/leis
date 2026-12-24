"""O coletor do RJ: o índice pula os registros de teste da base e para diante de outra linha fora do formato; o texto
perde só os ícones de interface do Lotus Notes. Os decretos vêm de outra base, com outras colunas no índice e a situação
na página."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rj  # noqa: E402

ROTA = "/contlei.nsf/LeiOrdInt?OpenForm&Start=11344&Count=200"
ICONES = "http://alerjln1.alerj.rj.gov.br/icons/"


def linha(numero, ano, ementa, uid="a62779a82f6a5ffb03258d2c0049a37d"):
    return (f'<tr><td><a href="#" data-role="/contlei.nsf/c8aa0900025feef6032564ec0060dfff/{uid}?OpenDocument">'
            f'{numero}</a></td><td>{ano}</td><td></td><td>Em Vigor</td><td>{ementa}</td><td></td></tr>')


class IndiceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        (Path(self.tmp.name) / "LeiOrdInt").mkdir()
        self.cache = mock.patch.object(rj, "CACHE", Path(self.tmp.name))
        self.cache.start()

    def tearDown(self):
        self.cache.stop()
        self.tmp.cleanup()

    def indice(self, *linhas):
        html = ("<table>" + "".join(linhas) + "</table>").encode("utf-8")
        with mock.patch.object(rj, "obter", return_value=html), mock.patch("builtins.print"):
            return rj.pagina_indice("LeiOrdInt", ROTA)

    def test_registros_de_teste_ficam_fora(self):
        pagina = self.indice(linha("11003", "2025", "DISPÕE SOBRE"), linha("0", "0", "lll", uid="b" * 32),
                             linha("1", "95", "teste", uid="c" * 32))
        self.assertEqual([(it["numero"], it["ano"]) for it in pagina["itens"]], [("11003", "2025")])
        self.assertEqual(pagina["ignorados"], 2)

    def test_pagina_so_com_registro_de_teste_nao_e_indice_vazio(self):
        pagina = self.indice(linha("0", "0", "lll"))
        self.assertEqual((pagina["itens"], pagina["ignorados"]), ([], 1))

    def test_outra_linha_fora_do_formato_para_a_coleta(self):
        with self.assertRaisesRegex(RuntimeError, "linha de índice desconhecida"):
            self.indice(linha("12", "s/d", "SEM ANO"))
        # a assinatura do registro de teste é exata: com outra ementa, a linha para a coleta
        with self.assertRaisesRegex(RuntimeError, "linha de índice desconhecida"):
            self.indice(linha("1", "95", "DISPÕE SOBRE"))


class FichaTests(unittest.TestCase):
    """A ficha que o portal põe em volta do texto sai dele e vai para o cabeçalho."""

    def test_decreto_lei(self):
        corpo = ('<table> <tr><td><br> <div><strong>Decreto-Lei nº:</strong></div></td><td><br>  2/1975</td><td><br> <strong>Data do Decreto:</strong></td><td><br>  15/03/1975</td></tr> </table>\n\n'
                 '**Texto do Decreto-Lei [ Em Vigor ] DECRETO-LEI Nº 2 DE 15 DE MARÇO DE 1975.**\n\n**Art. 1º** Texto da lei.\n\nFLORIANO FARIA LIMA\n\n'
                 '<table> <tr><td><strong> Área:</strong></td><td>Secretaria de Fazenda</td></tr>  <tr><td><strong> Data de publicação:</strong></td><td>15/03/1975</td></tr> </table>\n\n'
                 '**Texto da Revogação :** revogado pelo Decreto-Lei nº 9/1975\n\n<table> <tr><td> <strong>Tipo de Revogação:</strong></td><td>Expressa</td></tr> </table>')
        texto, ficha = rj.separa_ficha(corpo)
        self.assertEqual(texto, "**DECRETO-LEI Nº 2 DE 15 DE MARÇO DE 1975.**\n\n**Art. 1º** Texto da lei.\n\nFLORIANO FARIA LIMA")
        self.assertEqual(ficha, {"area": "Secretaria de Fazenda", "publicacao": "15/03/1975", "revogacao": "revogado pelo Decreto-Lei nº 9/1975", "tipo_de_revogacao": "Expressa"})
        self.assertEqual(rj.campos_da_ficha(ficha), [("orgao", "Secretaria de Fazenda"), ("revogada_por", "revogado pelo Decreto-Lei nº 9/1975")])

    def test_lei_complementar_com_observacao(self):
        corpo = ('<table> <tr><td><br> <strong> Lei Complementar nº</strong></td><td><br>  7/1977</td><td><br> <strong> Data da promulgação</strong></td><td><br>  01/02/1977</td></tr> </table>\n\n'
                 '**Texto da Lei Complementar [ Em Vigor ]**<br>\nLEI COMPLEMENTAR Nº 7\n\n**Art. 1º** Cargo:\n\n<table> <tr><td><strong>Cargo</strong></td><td>Autoria</td></tr> </table>\n\n'
                 '<table> <tr><td><br> <strong>Projeto de Lei </strong><br> <strong>Complementar nº</strong></td><td><br>  3/1976</td><td><br> <strong> Autoria</strong></td><td><br> MESA</td></tr> </table>\n\n'
                 '**OBS:** \\* Republicada no D.O.<br>\nEm 03.02.77\n\n<table> <tr><td><strong> Tipo de Revogação:</strong></td><td> Em Vigor</td></tr>  <tr><td><strong> Revogação:</strong></td><td> </td></tr> </table>')
        texto, ficha = rj.separa_ficha(corpo)
        self.assertTrue(texto.startswith("LEI COMPLEMENTAR Nº 7\n\n") and texto.endswith("<td>Autoria</td></tr> </table>"), texto)  # a tabela da lei fica
        self.assertEqual(ficha, {"projeto": "3/1976", "autoria": "MESA", "obs": "Republicada no D.O. Em 03.02.77", "tipo_de_revogacao": "Em Vigor"})

    def test_lista_de_atalhos(self):
        cima = "<table> <tr><td><strong>Resolução nº</strong></td><td>362/1989</td><td><strong>Data da promulgação</strong></td><td>15/08/1989</td></tr> </table>\n\n"
        ficha = "<table> <tr><td><strong>Autoria</strong></td><td>MESA DIRETORA</td></tr> </table>\n\n<table> <tr><td><strong>Revogação:</strong></td><td>Resolução 443/89</td></tr> </table>\n\n**Regulamentação**\n\n"
        corpo = cima + "**Texto da Resolução [ Revogado ] RESOLUÇÃO Nº 362 DE 1989**\n\n**Art. 1º** Texto.\n\n" + ficha + "**Atalho para outros documentos**<br>\n<br>\nResolução 338/89<br>\nResolução 443/89"
        self.assertEqual(rj.separa_ficha(corpo), ("**RESOLUÇÃO Nº 362 DE 1989**\n\n**Art. 1º** Texto.", {"autoria": "MESA DIRETORA", "revogacao": "Resolução 443/89"}))

    def test_decisao_depois_da_ultima_linha(self):
        corpo = ('<table> <tr><td><strong>Decreto Legislativo nº</strong></td><td>11/2002</td><td><strong> Data da promulgação</strong></td><td>02/05/2002</td></tr> </table>\n\n'
                 '**Texto do Decreto Legislativo**<br>\n**DECRETO LEGISLATIVO Nº 11, DE 2002**\n\n**Art. 1º** Texto.\n\n'
                 '<table> <tr><td><strong>Autoria</strong></td><td>FULANO</td></tr> </table>\n\n**OBS:**<br>\n\\* REPRESENTAÇÃO Nº 52/2002\n\nDecisão: procedente.\n\n'
                 '<table> <tr><td><strong> Revogação</strong></td><td> </td></tr> </table>\n\n\\* REPRESENTAÇÃO Nº 52/2002\n\n**Decisão:** procedente.')
        texto, ficha = rj.separa_ficha(corpo)
        self.assertEqual(texto, "**DECRETO LEGISLATIVO Nº 11, DE 2002**\n\n**Art. 1º** Texto.")
        self.assertEqual(ficha, {"autoria": "FULANO", "obs": "REPRESENTAÇÃO Nº 52/2002 Decisão: procedente."})

    def test_ficha_em_paragrafos_e_texto_sem_ficha(self):
        corpo = "**Lei nº**\n\n10.877/2025\n\n**Data da Lei**\n\n14/07/2025\n\n**Texto da Lei [ Em Vigor ] LEI Nº 10.877 DE 14 DE JULHO DE 2025.**\n\n**Art. 1º** Texto."
        self.assertEqual(rj.separa_ficha(corpo), ("**LEI Nº 10.877 DE 14 DE JULHO DE 2025.**\n\n**Art. 1º** Texto.", {}))
        self.assertEqual(rj.separa_ficha("**LEI Nº 1**\n\nArt. 1º Data da Lei."), ("**LEI Nº 1**\n\nArt. 1º Data da Lei.", {}))


def pagina_com(*imagens, texto="LEI COMPLEMENTAR Nº 200, DE 1º DE JULHO DE 2022. Art. 1º Fica criado o fundo."):
    celulas = "".join(f"<td>{img}</td>" for img in imagens)
    return f'<a name="TOPO"></a><table><tr>{celulas}<td>{texto}</td></tr></table><a name="_Section2"></a>'


class InterfaceTests(unittest.TestCase):
    ESPACADOR = f'<img width="170" height="1" src="{ICONES}ecblank.gif" border="0" alt="">'
    SECAO = (f'<img height="16" width="16" src="{ICONES}collapse.gif" border="0" '
             'alt="Hide details for Texto da Lei Complementar   [ Revogado ]">')
    LINK = (f'<a href="#" data-role="/contlei.nsf/a99e317a9cfec383032568620071f5d2/4b2972bdc563e76603256652006b849b'
            f'?OpenDocument"><img src="{ICONES}doclink.gif" border="0" alt="Controle de Leis"></a>')

    def test_icones_do_notes_saem_do_texto(self):
        corpo = rj.corpo_normativo(pagina_com(self.ESPACADOR, self.SECAO, self.LINK))
        self.assertIn("Fica criado o fundo", corpo)

    def test_imagem_do_texto_continua_barrando(self):
        figura = ('<img src="http://alerjln1.alerj.rj.gov.br/contlei.nsf/a99e317a9cfec383032568620071f5d2/'
                  '050acf0540ddc54203258c0d005778fb/TextoL/0.80B4?OpenElement&amp;FieldElemFormat=gif" width="262" '
                  'height="104">')
        with self.assertRaisesRegex(ValueError, "elemento visual"):
            rj.corpo_normativo(pagina_com(self.ESPACADOR, figura))

    def test_imagem_sem_tamanho_para_ter_texto_nao_barra(self):
        figura = '<img src="/contlei.nsf/x/TextoL/0.4396?OpenElement&amp;FieldElemFormat=gif" width="%s" height="%s">'
        corpo = rj.corpo_normativo(pagina_com(figura % (1, 1), figura % (16, 1), figura % (2, 3)))
        self.assertIn("Fica criado o fundo", corpo)
        self.assertNotIn("•", corpo)
        self.assertIn("•", rj.corpo_normativo(pagina_com(figura % (9, 9))))
        for medida in ((10, 10), (32, 24), ("", 1)):
            with self.assertRaisesRegex(ValueError, "elemento visual"):
                rj.corpo_normativo(pagina_com(figura % medida))

    def test_identidade_exata(self):
        base = {"width": "170", "height": "1", "src": ICONES + "ecblank.gif", "border": "0", "alt": ""}
        self.assertTrue(rj.imagem_de_interface(base))
        self.assertFalse(rj.imagem_de_interface(dict(base, width="800")))
        self.assertFalse(rj.imagem_de_interface(dict(base, height="20")))
        secao = {"width": "16", "height": "16", "border": "0", "src": ICONES + "collapse.gif",
                 "alt": "Hide details for Texto da Lei   [  ]"}
        self.assertTrue(rj.imagem_de_interface(secao))
        self.assertFalse(rj.imagem_de_interface(dict(secao, alt="Hide details for Texto da Lei   [ Trabalhando o texto ]")))
        self.assertFalse(rj.imagem_de_interface(dict(secao, alt="Hide details for Anexo   [ Em Vigor ]")))
        link = {"src": ICONES + "doclink.gif", "border": "0", "alt": "Constituição Estadual"}
        self.assertTrue(rj.imagem_de_interface(link))
        self.assertFalse(rj.imagem_de_interface(dict(link, width="300")))


class TachadoTests(unittest.TestCase):
    def test_redacao_revogada_fica_tachada_e_aparece_no_leitor(self):
        pagina = ('<a name="TOPO"></a><p>LEI Nº 1, DE 1º DE JULHO DE 2022.</p><p>Art. 1º <s>O prazo é de 10 dias.</s> '
                  'O prazo é de 30 dias.</p><p>Inciso d<s>) Auditoria</s> interna.</p><a name="_Section2"></a>')
        corpo = rj.corpo_normativo(pagina)
        self.assertIn("~~O prazo é de 10 dias.~~", corpo)
        self.assertIn("d<del>) Auditoria</del> interna", corpo)


class ListaAcidentalTests(unittest.TestCase):
    def test_hifen_ou_numero_no_comeco_da_linha_continua_texto(self):
        self.assertEqual(rj.sem_lista_acidental("CONSIDERANDO  \n- o Decreto nº 30.347;  \n- o processo"),
                         "CONSIDERANDO  \n\\- o Decreto nº 30.347;  \n\\- o processo")
        self.assertEqual(rj.sem_lista_acidental("1. Fica criado\n2) outro\n+ mais"), "1\\. Fica criado\n2\\) outro\n\\+ mais")
        self.assertEqual(rj.sem_lista_acidental("Título\n---"), "Título\n\\---")

    def test_o_resto_fica_como_esta(self):
        for md in ("Art. 1º - Fica criado", "-- duplo", "1.000 reais", "<table> <tr><td>- a</td></tr> </table>",
                   "<table>\n- b</table>"):
            self.assertEqual(rj.sem_lista_acidental(md), md)


def linha_decreto(numero, ano, ementa, uid="64c7c623bbfe99d8832576a4005f0ee1"):
    return (f'<tr><td><a href="#" data-role="/decest.nsf/a912a1deb5407d36832569d0006f99d9/{uid}?OpenDocument">'
            f'{numero}</a></td><td>{ano}</td><td>SEFAZ</td><td>{ementa}</td></tr>')


class IndiceDosDecretosTests(unittest.TestCase):
    ROTA = rj.rota_indice("decretoestadual")

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        (Path(self.tmp.name) / "decretoestadual").mkdir()
        self.cache = mock.patch.object(rj, "CACHE", Path(self.tmp.name))
        self.cache.start()

    def tearDown(self):
        self.cache.stop()
        self.tmp.cleanup()

    def indice(self, *linhas):
        html = ("<table>" + "".join(linhas) + "</table>").encode("utf-8")
        with mock.patch.object(rj, "obter", return_value=html), mock.patch("builtins.print"):
            return rj.pagina_indice("decretoestadual", self.ROTA)

    def test_rotas_do_indice(self):
        self.assertEqual(self.ROTA, "/decest.nsf/decretoestadual?OpenView&Start=1&Count=200")
        self.assertEqual(rj.rota_indice("LeiOrdInt"), "/contlei.nsf/LeiOrdInt?OpenForm&Start=1&Count=200")

    def test_colunas_do_decreto(self):
        pagina = self.indice(linha_decreto("42206", "2009", "ABRE CRÉDITO"))
        self.assertEqual(pagina["itens"], [{"form": "decretoestadual", "numero": "42206", "ano": "2009", "orgao": "SEFAZ",
                                            "ementa": "ABRE CRÉDITO",
                                            "href": "/decest.nsf/a912a1deb5407d36832569d0006f99d9/"
                                                    "64c7c623bbfe99d8832576a4005f0ee1?OpenDocument"}])

    def test_ano_errado_conhecido_fica_fora_e_outro_para_a_coleta(self):
        pagina = self.indice(linha_decreto("41677", "5", "HOMOLOGA", uid="f" * 32), linha_decreto("42206", "2009", "ABRE"))
        self.assertEqual(([it["numero"] for it in pagina["itens"]], pagina["ignorados"]), (["42206"], 1))
        with self.assertRaisesRegex(RuntimeError, "linha de índice desconhecida"):
            self.indice(linha_decreto("41678", "5", "HOMOLOGA"))


def pagina_de_decreto(texto, situacao="Em Vigor", publicacao="11/05/2004"):
    return ('<a name="TOPO"></a><p><b>Decretos Estaduais</b></p><table><tr><td><b>Decreto nº:</b></td>'
            '<td>35398/2004</td><td><b>Data do Decreto:</b></td><td>10/05/2004</td></tr></table>'
            '<a href="#" data-role="/decest.nsf/a/b?OpenDocument&amp;ExpandSection=-1#_Section1"><img height="16" width="16" '
            f'src="{ICONES}collapse.gif" border="0" alt="Hide details for Texto do Decreto Estadual   [ {situacao} ]"></a>'
            f'<b>Texto do Decreto Estadual [ {situacao} ]</b><br><br>{texto}<table><tr><td><b>Área:</b></td><td>'
            f'<img width="1" height="1" src="{ICONES}ecblank.gif" border="0" alt=""></td></tr><tr><td><b>Data de '
            f'publicação:</b></td><td>{publicacao}</td></tr></table><b>Texto da Revogação : </b><table><tr><td><b>Tipo de '
            f'Revogação:</b></td><td>{situacao}</td></tr></table><a name="_Section2"></a>')


class DecretoTests(unittest.TestCase):
    IT = {"form": "decretoestadual", "numero": "35398", "ano": "2004", "orgao": "SEFAZ", "ementa": "ABRE CRÉDITO",
          "href": "/decest.nsf/a912a1deb5407d36832569d0006f99d9/8b01109781d6acd983256f230071d7d4?OpenDocument"}

    def processar(self, pagina, it=None):
        gravado, self.nomes = {}, []
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(rj, "obter", return_value=pagina.encode("utf-8")), \
                mock.patch.object(rj, "caminhos", side_effect=lambda *a: self.nomes.append(a[-1]) or (
                    f"{tmp}/d.md", f"{tmp}/d.html.gz")), \
                mock.patch.object(rj, "gravar", side_effect=lambda md, fonte, raw, meta, corpo: gravado.update(
                    meta=dict(meta), corpo=corpo)):
            return rj.processar(it or self.IT), gravado

    def test_decreto_com_texto(self):
        texto = ("DECRETO Nº 35398, DE 10 DE MAIO DE 2004.<br>CONSIDERANDO<br>- o Decreto nº 30.347;<br>DECRETA:<br>"
                 "Art. 1º - Fica aberto o crédito.<br>")
        (status, _), gravado = self.processar(pagina_de_decreto(texto, situacao="Revogado"))
        meta = gravado["meta"]
        self.assertEqual(status, "ok")
        self.assertEqual((meta["tipo"], meta["data"], meta["data_publicacao"], meta["situacao"], meta["revogada"]),
                         ("Decreto", "2004-05-10", "2004-05-11", "Revogado", True))
        self.assertTrue(meta["fonte_original"].startswith("http://alerjln1.alerj.rj.gov.br/decest.nsf/"))
        self.assertIn("\\- o Decreto nº 30.347", gravado["corpo"])
        self.assertNotIn("collapse.gif", gravado["corpo"])

    def test_decreto_so_com_a_ficha_fica_pendente(self):
        (status, extra), gravado = self.processar(pagina_de_decreto(""))
        self.assertEqual((status, extra["motivo"]), ("sem_texto", "a base traz só a ficha do decreto, sem o texto"))
        self.assertEqual(gravado, {})

    def test_numero_com_sufixo_confere_pelo_comeco(self):
        it = dict(self.IT, numero="23996-X1", ano="1997")
        texto = ("DECRETO Nº 23996-X1, DE 31 DE DEZEMBRO DE 1997.<br>REVOGA O DECRETO QUE MENCIONA.<br>DECRETA:<br>"
                 "Art. 1° - Fica revogado o Decreto nº 23.996-U1.<br>")
        (status, _), gravado = self.processar(pagina_de_decreto(texto), it)
        self.assertEqual((status, gravado["meta"]["numero"]), ("ok", "23996-X1"))
        self.assertTrue(self.nomes[0].startswith("dec-23996-1997-"), self.nomes)

    def test_artigo_unico_e_texto_normativo(self):
        texto = ("DECRETO Nº 35398, DE 10 DE MAIO DE 2004.<br>DECRETA LUTO OFICIAL.<br>DECRETA:<br>"
                 "Artigo Único - Fica decretado luto oficial por três dias.<br>")
        (status, _), _ = self.processar(pagina_de_decreto(texto))
        self.assertEqual(status, "ok")
        (status, extra), _ = self.processar(pagina_de_decreto(texto.replace("Artigo Único - ", "")))
        self.assertEqual((status, extra["motivo"]), ("sem_texto", "texto normativo não reconhecido"))

    def test_seta_da_secao_do_decreto_e_interface(self):
        secao = {"width": "16", "height": "16", "border": "0", "src": ICONES + "collapse.gif",
                 "alt": "Hide details for Texto do Decreto Estadual   [ Em Vigor ]"}
        self.assertTrue(rj.imagem_de_interface(secao))
        self.assertFalse(rj.imagem_de_interface(dict(secao, alt="Hide details for Texto do Decreto   [ Em Vigor ]")))


if __name__ == "__main__":
    unittest.main()
