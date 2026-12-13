import unittest

from comum import sem_html, sem_ligaduras


class SemHtmlTest(unittest.TestCase):
    def igual(self, casos):
        for valor, esperado in casos.items():
            with self.subTest(valor=valor):
                self.assertEqual(sem_html(valor), esperado)

    def test_ligacao_interna(self):
        self.igual({"Altera o <a target='_blank' class='anotacao-link' href='/norma/144641'>Decreto nº 3.110</a>, que dispõe":
                    "Altera o Decreto nº 3.110, que dispõe"})

    def test_ligacao_externa_guarda_o_endereco(self):
        self.igual({'<a href="https://x.leg.br/a.pdf" target="_blank" > Clique aqui</a> para ver': "Clique aqui (https://x.leg.br/a.pdf) para ver",
                    '<a href="http://x/a.pdf"> http://x/a.pdf</a>\r\nRepublicado': "http://x/a.pdf Republicado"})

    def test_entidades(self):
        self.igual({"&#8220;CIDADÃO&#8221; &#8211; D&Aacute; &amp;quot;X&amp;quot;": "“CIDADÃO” – DÁ \"X\"", "MUNIC&IACUTE;PIOS": "MUNICÍPIOS",
                    "Reti&#64257;ca o Decreto": "Retifica o Decreto", "F. Passos &amp;   Companhia": "F. Passos & Companhia"})

    def test_marcas(self):
        self.igual({"ao Ex.<sup>mo</sup> Sr.<br>Fulano": "ao Ex.mo Sr. Fulano", "<vlibraswidget>INSTITUI</vlibraswidget>": "INSTITUI"})

    def test_o_que_nao_e_marca_fica(self):
        self.igual({t: t for t in ("à verba <<SOCORROS PÚBLICOS>>", "pista da <Via Anchieta>, sentido", "Grupo I (n<100 dias)", "P&D; C&A", "R$ 1")})

    def test_pagina_inteira_no_meio(self):
        self.igual({'Altera<!DOCTYPE html><html><body><p>Art. 1º</p></body></html> o Decreto nº 4.852': "Altera o Decreto nº 4.852"})


class SemLigadurasTest(unittest.TestCase):
    def test_letra_unica(self):
        self.assertEqual(sem_ligaduras("su\ufb01ciente, \ufb02uxo, a\ufb03xar, o \ufb01 m"), "suficiente, fluxo, affixar, o fim")

    def test_espaco_depois_da_ligadura(self):
        for lido, certo in {"Diário Ofi cial": "Diário Oficial", "fi cam classifi cados": "ficam classificados", "para fi ns de": "para fins de",
                            "Defi ne a Defi ciência": "Define a Deficiência", "o fl uxo": "o fluxo", "insufi ciente": "insuficiente"}.items():
            with self.subTest(lido=lido):
                self.assertEqual(sem_ligaduras(lido), certo)

    def test_siglas_e_nomes_ficam(self):
        for t in ("a CPFL poderá", "no SIAFI e", "Tufi Farah", "profi Anual", "Off Road", "sci-fi no cinema", "wi-fi para todos"):
            with self.subTest(t=t):
                self.assertEqual(sem_ligaduras(t), t)


if __name__ == "__main__":
    unittest.main()
