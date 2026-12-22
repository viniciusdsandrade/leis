"""Parser da base Domino da CMRJ, sem rede."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cmrj

XML = """<?xml version="1.0" encoding="UTF-8"?>
<viewentries timestamp="20261028T000000,00Z" toplevelentries="2">
<viewentry position="1" unid="AAA111" noteid="1" siblings="2">
<entrydata columnnumber="0" name="$8"><text>43</text></entrydata>
<entrydata columnnumber="3" name="ComplL"><number>2025</number></entrydata>
<entrydata columnnumber="4" name="Status"><text>Em Vigor</text></entrydata>
<entrydata columnnumber="5" name="$9"><text>Altera dispositivos.</text></entrydata>
</viewentry>
<viewentry position="2" unid="BBB222" noteid="2" siblings="2">
<entrydata columnnumber="0" name="$8"><text>1</text></entrydata>
<entrydata columnnumber="3" name="ComplL"><number>1993</number></entrydata>
<entrydata columnnumber="4" name="Status"><text>Declarado Inconstitucional Total</text></entrydata>
<entrydata columnnumber="5" name="$9"><text>Primeira emenda.</text></entrydata>
</viewentry>
</viewentries>
"""

HTML_LEI = """<!DOCTYPE HTML><html><body>
<div id="xSec2"><a href="#"><img src="/icons/collapse.gif"></a>
<b>Texto da Lei</b><br>
<b>LEI Nº 9.682, DE 27 DE OUTUBRO DE 2026.</b>
<br>Art. 1º O Poder Executivo dará o nome de Rua Kactos.
<br>Art. 2º Esta Lei entra em vigor na data de sua publicação.
</div>
<script>_dSectionExpand('2');</script>
</body></html>
"""

HTML = """<!DOCTYPE HTML><html><body>
<table><tr><td>Emenda  nº</td><td>43</td><td>/</td><td>2025</td>
<td>Data da promulgação</td><td>09/10/2025</td></tr></table>
<div id="cSec2">chrome</div>
<div id="xSec2"><a href="#"><img src="/icons/collapse.gif"></a>
<b><font>Texto da Emenda</font></b><br>
<b>EMENDA À LEI ORGÂNICA Nº 43, DE 10 DE SETEMBRO DE 2025.</b>
<br>Art. 1º Fica alterado o art. 41.<br>
Art. 2º Esta Emenda entra em vigor na data de sua publicação.
<table border="1"><tr><td>Status da Lei</td><td>Em Vigor</td></tr></table>
</div>
<script>_dSectionExpand('2');</script>
<b>Atalho para outros documentos</b>
</body></html>
"""


class CmrjTest(unittest.TestCase):
    def test_entradas_xml_conta_toplevel_e_campos(self):
        total, itens = cmrj.entradas_xml(XML)
        self.assertEqual(total, 2)
        self.assertEqual([i["numero"] for i in itens], ["43", "1"])
        self.assertEqual(itens[0]["ano"], "2025")
        self.assertEqual(itens[1]["situacao"], "Declarado Inconstitucional Total")
        self.assertEqual(itens[0]["unid"], "AAA111")

    def test_categoria_view_rejeita_count_acima_de_1000(self):
        with self.assertRaises(ValueError):
            cmrj.ler_view(None, "emenda", count=1001)

    def test_data_prefere_epigrafe_e_header_e_mm_dd(self):
        corpo, html = cmrj.corpo_documento(HTML.encode(), "text/html; charset=UTF-8")
        self.assertIn("EMENDA À LEI ORGÂNICA Nº 43", corpo)
        self.assertIn("Art. 1º", corpo)
        self.assertNotIn("Texto da Emenda", corpo)
        self.assertNotIn("<img", corpo)
        self.assertEqual(cmrj.data_do_documento(html, corpo), "2025-09-10")
        corpo_lei, _ = cmrj.corpo_documento(HTML_LEI.encode(), "text/html; charset=UTF-8")
        self.assertIn("LEI Nº 9.682", corpo_lei)
        self.assertNotIn("Texto da Lei", corpo_lei)
        self.assertEqual(cmrj.data_do_documento("", corpo_lei, "9682"), "2026-10-27")
        self.assertEqual(cmrj.data_do_documento(
            "Data da Lei 01/16/2024", "sem epígrafe"), "2024-01-16")
        self.assertEqual(cmrj.data_do_documento(
            "Data da Lei 12/28/2018",
            "LEI COMPLEMENTAR Nº 197, DE 27 DE DEZEMBRO DE 2018."), "2018-12-27")
        self.assertEqual(cmrj.data_do_documento(
            "Data da Lei 01/16/2024",
            "Lei Complementar nº 201 de 29 de maio de 2019. LEI COMPLEMENTAR Nº 270\\*, DE 16 DE JANEIRO DE 2024."),
            "2024-01-16")
        citado = ("LEI COMPLEMENTAR Nº 291, DE 1º DE DEZEMBRO DE 2025. "
                  "altera a Lei Complementar n° 101, de 23 de novembro de 2009")
        self.assertEqual(cmrj.data_do_documento(
            "Data da Lei 11/23/2009", citado, "291"), "2025-12-01")
        self.assertEqual(cmrj.data_do_documento(
            "Data da Lei 11/23/2009", citado), "2025-12-01")

    def test_grafias_da_epigrafe(self):
        for numero, data, corpo in (
                ("2658", "1998-06-29", "**LEI N. º 2.658 DE 29 DE JUNHO DE 1998 *Considera*** a Lei nº 120, de 20 de setembro de 1979"),
                ("5650", "2013-12-18", "**LEI N.º 5.650 DE 18 DE dezembro DE 2013.** a Lei nº 2.008, de 2 de julho de 1993"),
                ("2656", "1998-06-23", "LEI N.º 2.656 DE 23 JUNHO DE 1998"),
                ("3239", "2001-06-12", "Lei Nº 3.239 de 12 de Junhode 2001"),
                ("4214", "2005-10-19", "LEI N.º 4.214 DE 19 DEOUTUBRODE 2005"),
                ("4452", "2006-12-27", "LEI N.º 4.452 DE 27 DE DEZMBRO DE 2006"),
                ("5833", "2014-12-22", "LEI Nº 5.833 DE 22 DEZEMBRO DE DE 2014."),
                ("5302", "2011-10-18", "LEI Nº 5.302 DE 18 DE OUTUBRO 2011."),
                ("6212", "2017-06-28", "LEI Nº 6.212, 28 DE JUNHO DE 2017."), ("6005", "2015-10-22", "LEI 6005 DE 22 DE OUTUBRO DE 2015."),
                ("286", "2025-09-08", "LEI COMPLEMENTAR Nº 286. DE 8 DE SETEMBRO DE 2025."),
                ("118", "2012-06-11", "LEI COMPLENTAR Nº 118, de 11 de junho de 2012")):
            self.assertEqual(cmrj.data_do_documento("", corpo, numero), data, corpo)
        # sem a epígrafe, a data da lei citada não serve
        self.assertEqual(cmrj.data_do_documento("", "Altera o art. 10 da Lei nº 3.282, de 10 de outubro de 2001.", "5622"), "")
        self.assertEqual(cmrj.data_do_documento("Data da Lei 10/31/2013", "Altera a Lei nº 3.282, de 10 de outubro de 2001.", "5622"), "2013-10-31")

    def test_anexos_so_do_mesmo_unid(self):
        html = (
            '<a href="/APL/Legislativos/contlei.nsf/0/abc123/$FILE/Anexo%201.pdf">a</a>'
            '<a href="/APL/Legislativos/scpro.nsf/0/xyz/$FILE/Dec.pdf">b</a>'
            '<a href="/APL/Legislativos/contlei.nsf/0/abc123/$FILE/Anexo%201.pdf">dup</a>'
        )
        anexos = cmrj.anexos_pdf(html, "ABC123")
        self.assertEqual(len(anexos), 1)
        self.assertTrue(anexos[0][1].startswith("Anexo"))

    def test_forma_vigencia_e_promulgada(self):
        html = (
            '<td>Forma de Vigência</td><td>Sancionada</td>'
            '<td>Revogação</td><td></td>'
        )
        self.assertEqual(cmrj.forma_vigencia(html), "Sancionada")
        vazio = (
            '<td>Forma de Vigência</td><td></td>'
            '<td>Revogação</td><td></td>'
        )
        self.assertEqual(cmrj.forma_vigencia(vazio), "")
        self.assertTrue(cmrj.e_promulgada("Sancionada"))
        self.assertTrue(cmrj.e_promulgada("Promulgada"))
        self.assertTrue(cmrj.e_promulgada("Sancionada/Promulgada"))
        self.assertFalse(cmrj.e_promulgada(""))
        self.assertFalse(cmrj.e_promulgada("Projeto"))
        self.assertEqual(
            cmrj.titulo_ato("Lei Complementar", "302", "2026-09-02"),
            "Lei Complementar nº 302, de 2 de setembro de 2026")
        self.assertEqual(cmrj.SERIES["leicomp"]["skip_numeros"], frozenset({"197", "198", "270"}))
        self.assertEqual(cmrj.SERIES["leiord"]["pasta"], "leis-ordinarias")
        self.assertTrue(cmrj.SERIES["leiord"]["so_promulgadas"])
        self.assertEqual(
            cmrj.data_do_documento(
                "Data da Lei 10/27/2026",
                "LEI Nº 9.682, DE 27 DE OUTUBRO DE 2026. Dá o nome de Rua Kactos.",
                "9682"),
            "2026-10-27")
        self.assertEqual(
            cmrj.data_do_documento(
                "Data da Lei 01/07/2010",
                "LEI Nº 9.440 DE 26 DE MAIO DE 2026. Inclui a Festa. Lei n° 5.146, de 7 de janeiro de 2010.",
                "9440"),
            "2026-05-26")
        self.assertTrue(cmrj.e_promulgada("", "O Presidente da Câmara promulga a Lei nº 9.605, de 10 de setembro de 2026."))
        self.assertEqual(cmrj.filtrar_anos(
            [{"ano": "2026"}, {"ano": "2025"}, {"ano": "2024"}],
            ano_min=2026, ano_max=2026),
            [{"ano": "2026"}])

    def test_selecionar_itens_pula_reservados_e_fonte(self):
        itens = [
            {"unid": "AAA111", "numero": "302", "ano": "2026"},
            {"unid": "BBB222", "numero": "270", "ano": "2024"},
            {"unid": "CCC333", "numero": "1", "ano": "1990"},
        ]
        fontes = {cmrj.url_documento("CCC333"), "CCC333"}
        escolhidos, pulados, resto = cmrj.selecionar_itens(
            itens, cmrj.SERIES["leicomp"], "leicomp", fontes, limite=500)
        self.assertEqual([i["numero"] for i in escolhidos], ["302"])
        motivos = {p[0] for p in pulados}
        self.assertEqual(motivos, {"reservado", "fonte-existente"})
        self.assertEqual(resto, 0)

    def test_separa_artigo_colado_ao_anterior(self):
        md = ("Ementa. Art. 1º não é parágrafo de artigo.\n\n"
              "**Art. 4º** O Poder Executivo regulamentará esta Lei. Art. 5º Esta Lei entra em vigor.\n\n"
              "**Art. 6º** Conforme o art. 2º desta Lei, fica mantido.")
        self.assertEqual(cmrj.separar_artigos_colados(md),
                         "Ementa. Art. 1º não é parágrafo de artigo.\n\n"
                         "**Art. 4º** O Poder Executivo regulamentará esta Lei.\n\n"
                         "**Art. 5º** Esta Lei entra em vigor.\n\n"
                         "**Art. 6º** Conforme o art. 2º desta Lei, fica mantido.")


if __name__ == "__main__":
    unittest.main()
