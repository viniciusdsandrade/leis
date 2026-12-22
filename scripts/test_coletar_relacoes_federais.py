"""Relações entre as normas federais (coletar_relacoes_federais.py)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coletar_relacoes_federais as rel  # noqa: E402

BASE = "https://normas.leg.br/?urn=urn:lex:br:federal:"
URN = "urn:lex:br:federal:lei:1999-11-26;9876"
RESPOSTA = {
    "legislationIdentifier": URN, "legislationLegalForce": "NotInForce", "keywords": ["PREVIDENCIA SOCIAL", "CONTRIBUIÇÃO"],
    "about": [{"@type": "DefinedTerm", "name": "Previdência Social", "@id": "x"}],
    "legislationPassedBy": {"@type": "GovernmentOrganization", "@id": "https://www.congressonacional.leg.br/"},
    "legislationSourceProcess": [{"@type": "Legislation", "name": "Projeto de Lei nº 1", "@id": "https://www.congressonacional.leg.br/materias/pl-1"}],
    "legislationAmends": [
        {"@type": "Legislation", "name": "Art. 11, caput, Inciso 1  de Lei nº 8.213 de 24/07/1991", "@id": BASE + "lei:1991-07-24;8213!dispositivo_1"},
        {"@type": "Legislation", "name": "Art. 59-A, caput de Decreto-Lei nº 5.452 de 01/05/1943", "@id": BASE + "decreto.lei:1943-05-01;5452!dispositivo_2"}],
    "legislationRepeals": {"@type": "Legislation", "@id": BASE + "decreto:1991-02-15;seq-sf-1"},
    "encoding": {"name": "Diário Oficial da União de 29/11/1999", "version": "Original", "datePublished": "1999-11-29"},
    "@reverse": {"legislationApplies": [{"@type": "Legislation", "@id": BASE + "decreto:1999-11-29;3265"}]},
}


class Relacoes(unittest.TestCase):
    def test_a_linha_traz_as_relacoes_nos_dois_sentidos_e_o_dispositivo(self):
        linha = rel.resumir("LEI-9876-1999-11-26", URN, json.dumps(RESPOSTA).encode())
        self.assertEqual(linha["urn"], "federal:lei:1999-11-26;9876")
        self.assertEqual(linha["forca"], ["NotInForce"])
        self.assertEqual(linha["de"], {"altera": [["federal:lei:1991-07-24;8213", "Art. 11, caput, Inciso 1"],
                                                  ["federal:decreto.lei:1943-05-01;5452", "Art. 59-A, caput"]],
                                       "revoga": [["federal:decreto:1991-02-15;seq-sf-1", None]]})
        self.assertEqual(linha["para"], {"regulamenta": [["federal:decreto:1999-11-29;3265", None]]})
        self.assertEqual(linha["textos"], [["Diário Oficial da União de 29/11/1999", "Original", "1999-11-29"]])
        self.assertEqual((linha["termos"], linha["assuntos"]), (["PREVIDENCIA SOCIAL", "CONTRIBUIÇÃO"], ["Previdência Social"]))
        self.assertNotIn("legislationSourceProcess", linha["de"])  # projeto de lei não é norma

    def test_recusa_a_resposta_de_outra_norma_ou_vazia(self):
        for bruto in (b"", b"{}", json.dumps({**RESPOSTA, "legislationIdentifier": URN + "0"}).encode()):
            with self.subTest(bruto[:20]), self.assertRaisesRegex(ValueError, "não respondeu com a norma pedida"):
                rel.resumir("LEI-9876-1999-11-26", URN, bruto)

    def test_retoma_do_que_ja_esta_gravado(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "LEI-n.jsonl"), "w", encoding="utf-8") as f:
                f.write('{"norma": "LEI-1-1990-01-01", "urn": "x"}\n{"norma": "LEI-2-1990-01-02", "urn": "y"}\n')
            with open(os.path.join(tmp, "_falhas.jsonl"), "w", encoding="utf-8") as f:
                f.write('{"norma": "LEI-3-1990-01-03", "erro": "HTTP 500"}\n')
            self.assertEqual(rel.lidas(tmp), {"LEI-1-1990-01-01", "LEI-2-1990-01-02"})  # a falha é pedida de novo


if __name__ == "__main__":
    unittest.main()
