"""O Diário Oficial da Bahia: sumário em pastas, saltos da numeração e leitura das matérias."""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ba_diario as b  # noqa: E402

SUMARIO = """<ul id="tree" class="filetree"> <li><span class="folder">EXECUTIVO</span> <ul>
<li><span class="folder">LEIS</span> <ul> <li><span class="file"><a class="linkMateria" identificador="7" pagina=""data-id="8" data-protocolo="9"data-materia-id="7"> #9 - LEI 15246</a></span></li></ul></li>
<li><span class="folder">DECRETOS NUMERADOS</span> <ul> <li><span class="file"><a class="linkMateria" data-id="91252" data-protocolo="81553" data-materia-id="90314"> #81553 - Dec16991</a></span> </li></ul></li>
<li><span class="folder">DECRETOS SIMPLES</span> <ul> <li><span class="file"><a class="linkMateria" data-id="1" data-materia-id="90333"> #81572 - 3008DECRETOS SIMPLES</a></span></li></ul></li>
</ul></li> <li><span class="folder">LICITAÇÕES</span> <ul><li><span class="folder">Leilão</span> <ul><li><a class="linkMateria" data-materia-id="5"> #1 - LEILÃO 3</a></li></ul></li></ul></li></ul>"""

DECRETO = """<p><b>DECRETO NUMERADO</b></p><p><b>DECRETO Nº 25.0<i></i>20 DE 18 DE DEZEMBRO DE 2026</b></p><p><b>Altera o Decreto nº 24.367, na forma que indica.</b></p>
<p><b>O GOVERNADOR DO ESTADO DA BAHIA</b>, no uso de suas atribuições,</p><p><b>D E C R E T A</b></p><p><b>Art. 1º</b> - O vértice fica em <b>E:</b> <b>561.041</b>,<b>220m</b>.</p>
<p>PALÁCIO DO GOVERNO DO ESTADO DA BAHIA, em 18 de dezembro de 2026.</p><p><b><i>FULANO DE TAL</i></b></p><p><b><i>Governador</i></b></p>"""


class Sumario(unittest.TestCase):
    def test_pastas_id_e_titulo(self):
        materias = b.ler_sumario(SUMARIO)
        self.assertEqual(materias[0], (("EXECUTIVO", "LEIS"), 7, "LEI 15246"))
        self.assertEqual(materias[1], (("EXECUTIVO", "DECRETOS NUMERADOS"), 90314, "Dec16991"))
        self.assertEqual(materias[3][0], ("LICITAÇÕES", "Leilão"))

    def test_so_leis_e_decretos_numerados(self):
        self.assertEqual([i for p, i, t in b.ler_sumario(SUMARIO) if b.de_atos(p, t)], [7, 90314])


class Saltos(unittest.TestCase):
    def test_salto_da_numeracao_com_as_datas_vizinhas(self):
        d = dt.date
        datas = {10: d(2016, 1, 5), 11: d(2016, 1, 6), 14: d(2016, 1, 9), 20000: d(2016, 2, 1), 5: d(2001, 1, 1)}
        self.assertEqual(b.saltos(datas), [(12, 13, d(2016, 1, 6), d(2016, 1, 9))])
        self.assertEqual(b.dias_dos([(12, 13, d(2016, 1, 6), d(2016, 1, 7))], d(2016, 1, 9)), [d(2016, 1, 9), d(2016, 1, 8), d(2016, 1, 7), d(2016, 1, 6)])

    def test_depois_da_ultima_ignora_o_numero_errado(self):
        d = dt.date
        datas = {15201: d(2026, 7, 1), 15202: d(2026, 7, 3), 15203: d(2026, 8, 14), 19528: d(2026, 8, 1), 13000: d(2014, 1, 1)}
        self.assertEqual(b.depois_da_ultima(datas, d(2026, 12, 24)), (15204, 15603, d(2026, 8, 14), d(2026, 12, 24)))


class Materia(unittest.TestCase):
    def ato(self, pagina=DECRETO):
        return b.atos_da(b.em_markdown(pagina))

    def test_decreto_inteiro(self):
        (tipo, numero, data, texto), = self.ato()
        self.assertEqual((tipo, numero, data), ("decretos", 25020, dt.date(2026, 12, 18)))
        self.assertIsNone(b.motivo_da_retencao(data, texto))
        self.assertIn("E: 561.041,220m.", texto)
        self.assertIn("\n\nFULANO DE TAL\n\nGovernador", texto)
        slug, meta, corpo = b.converter((tipo, numero, data, texto), {"data": "19/12/2026", "numero": "24541"}, 9, b"x")
        meta = dict(meta)
        self.assertEqual(slug, "decreto-no-25020-de-18-de-dezembro-de-2026")
        self.assertEqual((meta["titulo"], meta["data"]), ("Decreto nº 25020, de 18/12/2026", "2026-12-18"))
        self.assertEqual(meta["ementa"], "Altera o Decreto nº 24.367, na forma que indica.")
        self.assertEqual(meta["publicacao"], "DOE 19/12/2026, edição nº 24541")
        self.assertNotIn("DECRETO NUMERADO", corpo)

    def test_dois_atos_na_mesma_materia(self):
        self.assertEqual([a[1] for a in self.ato(DECRETO + DECRETO.replace("25.0<i></i>20", "25.021"))], [25020, 25021])

    def test_epigrafe_com_erro_na_data_vale_a_do_fecho(self):
        (_, numero, data, texto), = self.ato(DECRETO.replace("20 DE 18 DE DEZEMBRO", "20 DE0 18 DE DEZEMBRO"))
        self.assertEqual((numero, data), (25020, dt.date(2026, 12, 18)))
        self.assertTrue(texto.startswith("DECRETO Nº 25.020 DE0 18"))

    def test_retem_o_incompleto(self):
        def motivo(pagina):
            (_, _, data, texto), = self.ato(pagina)
            return b.motivo_da_retencao(data, texto, "<img" in pagina)
        self.assertEqual(motivo(DECRETO.replace("PALÁCIO DO GOVERNO", "SALA")), "sem o fecho")
        self.assertEqual(motivo(DECRETO.replace("Governador<", "<")), "sem a assinatura")
        self.assertEqual(motivo(DECRETO.replace("Art. 1º", "Art. 2º")), "sem o art. 1º")
        self.assertIn("não é a do fecho", motivo(DECRETO.replace("em 18 de", "em 17 de")))
        self.assertIn("imagem", motivo(DECRETO + '<img src="mapa.png">'))


if __name__ == "__main__":
    unittest.main()
