"""O coletor do RJ: o índice pula os registros de teste da base e para diante de outra linha fora do formato; o texto
perde só os ícones de interface do Lotus Notes."""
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


if __name__ == "__main__":
    unittest.main()
