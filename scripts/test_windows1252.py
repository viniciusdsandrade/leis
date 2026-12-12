import tempfile
import unittest
from pathlib import Path

import comum
import html2md
import windows1252


class Windows1252Test(unittest.TestCase):
    def igual(self, casos):
        for texto, esperado in casos.items():
            with self.subTest(texto=texto):
                self.assertEqual(windows1252.ler(texto), esperado)

    def test_pontuacao(self):
        self.igual({"Teixeira \x96 AGEPEL": "Teixeira – AGEPEL", "o \x93papel térmico\x94 d\x92água": "o “papel térmico” d’água",
                    "\x95 Adutora": "• Adutora", "OPTIS\x99": "OPTIS™", "Vand\x9cuvre": "Vandœuvre"})

    def test_shift_jis(self):
        self.igual({"\x81\x982º Para fins": "§2º Para fins", "Decreto-Lei n\x81\x8b 200/67": "Decreto-Lei n° 200/67"})

    def test_codigo_indefinido_fica(self):
        self.igual({t: t for t in ("PROFEMUR\x8f\x8f®", "SMART BAG\x9d\x9d\x8f®", "OverTube\x9d\x8f\x99 Sistema")})

    def test_fonte_sem_mapa_fica(self):
        texto = "/HL\x03Q\x9e\x03\x17\x11\x16\x15\x13\x12\x19\x93"
        self.assertEqual(windows1252.ler(texto), texto)

    def test_acentos(self):
        self.igual({"Â§ 9º e Â§9º": "§ 9º e §9º", "Lei nÂº 10.460": "Lei nº 10.460", "PALÃ\x81CIO": "PALÁCIO",
                    "SentoSÃ©": "SentoSé", "EDIÃ\x87Ã\x83O": "EDIÇÃO", "EDIÃÂ\x87ÃÂ\x83O": "EDIÇÃO",
                    "COMUNICAÃÂ\x83Â\x87ÃÂ\x83Â\x83O": "COMUNICAÇÃO", "PRODUÃ§Ãμes": "PRODUções"})

    def test_texto_todo_trocado(self):
        self.assertEqual(windows1252.ler('aquisiÃ§Ã£o do Ã“rgÃ£o no EspÃrito, Â"MEMÃ"RIA SINFÃ"NICAÂ" âÂ€Â\x99'),
                         'aquisição do Órgão no Espírito, "MEMÓRIA SINFÔNICA" ’')

    def test_letra_de_verdade_fica(self):
        self.igual({t: t for t in ("JARDIM MARACANÃ”.", "GRAU: “GRÃ– CRUZ”", "“CURIMATÔ", "CIDADÃ’ AO ROTARY", "ADMINISTRAÇÃº",
                                   "NÃo se aplica", "o Ã«w e â€ •", "ÂNGELO “”", "DE KÍO Â° 5")})

    def test_decodificar_como_o_navegador(self):
        pagina = '<meta charset="iso-8859-1">Goiânia – “lei”'.encode("cp1252") + b"\x81"
        self.assertTrue(comum.decodificar(pagina).endswith("Goiânia – “lei”\x81"))
        self.assertEqual(comum.decodificar("ação – 1".encode("cp1252"), "text/html; charset=ISO-8859-1"), "ação – 1")

    def test_html_e_cabecalho(self):
        self.assertEqual(html2md.convert("<p>Teixeira \x96 AGEPEL, Â§ 9º</p>"), "Teixeira – AGEPEL, § 9º\n")
        with tempfile.TemporaryDirectory() as d:
            md = Path(d, "a.md")
            comum.gravar(str(md), str(Path(d, "f", "a.gz")), "<p>", [("ementa", "Cria o \x93Selo\x94"), ("fonte", "https://x/Â§"),
                                                                        ("revogada", None)], "# T\n\na \x96 b\n")
            texto = md.read_text(encoding="utf-8")
        self.assertIn('ementa: "Cria o “Selo”"\nfonte: "https://x/Â§"\nrevogada: null\n', texto)
        self.assertTrue(texto.endswith("# T\n\na – b\n"))


if __name__ == "__main__":
    unittest.main()
