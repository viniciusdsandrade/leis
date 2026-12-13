import unittest

import colunas_pdf as C


def coluna(x, y0, n, palavras=("de", "acordo", "com", "esta", "Lei", "fica"), largura=34, passo=12):
    """n linhas com as palavras lado a lado, a partir de x."""
    return [(x + i * (largura + 3), y0 + k * passo, x + i * (largura + 3) + largura, y0 + k * passo + 10, p)
            for k in range(n) for i, p in enumerate(palavras)]


TITULO = [(60 + i * 60, 40, 115 + i * 60, 52, p) for i, p in enumerate(["DIÁRIO", "OFICIAL", "DO", "ESTADO", "DO", "PIAUÍ", "ANO", "X"])]
DUAS = coluna(60, 80, 50) + coluna(305, 80, 50)  # 60 a 279 e 305 a 524: a calha é de 279 a 305


class ColunasPdfTest(unittest.TestCase):
    def test_ler_caixas(self):
        saida = ('<page width="595.0" height="842.0">\n<word xMin="1.5" yMin="2" xMax="3" yMax="4">D&amp;O</word>\n</page>\n'
                 '<page width="842" height="595">\n</page>')
        self.assertEqual(C.ler_caixas(saida), [(595.0, 842.0, [(1.5, 2.0, 3.0, 4.0, "D&O")]), (842.0, 595.0, [])])

    def test_duas_colunas_abaixo_do_cabecalho(self):
        for leitura in (C.zonas, C.zonas_de_diario):
            (x, z), = leitura([(595, 842, TITULO + DUAS)])
            self.assertTrue(279 <= x <= 305, x)
            self.assertEqual((len(z), z[0][1]), (1, 842))
            self.assertTrue(52 <= z[0][0] <= 53)

    def test_linha_que_atravessa_separa_as_zonas(self):
        meio = [(60 + i * 60, 440, 115 + i * 60, 452, "Anexo") for i in range(8)]
        (x, z), = C.zonas([(595, 842, coluna(60, 80, 29) + coluna(305, 80, 29) + meio + coluna(60, 470, 25) + coluna(305, 470, 25))])
        self.assertEqual([(round(a), round(b)) for a, b in z], [(0, 440), (452, 842)])
        self.assertEqual(C.recortes(595, 842, x, z)[0][:2], (0, 0))
        self.assertEqual(C.recortes(595, 842, x, z)[2], (0, 440, 596, 12))

    def test_marca_dagua_nao_corta_a_zona(self):
        marca = [(260, 400, 330, 470, "R"), (200, 480, 300, 560, "VA"), (320, 330, 400, 400, "LO")]
        for leitura in (C.zonas, C.zonas_de_diario):
            (_, z), = leitura([(595, 842, TITULO + DUAS + marca)])
            self.assertEqual([(round(a), round(b)) for a, b in z], [(52, 842)])

    def test_tabela_com_texto_nas_celulas(self):
        """Quadro de cargos: um vão dentro de cada linha da esquerda, sem outra página de prosa em colunas no documento."""
        cargo = [(60, 80 + k * 12, 80, 90 + k * 12, "01") for k in range(50)] + coluna(150, 80, 50, ("de", "curso", "superior"))
        self.assertEqual(C.zonas([(595, 842, cargo + coluna(305, 80, 50))]), [(None, [])])

    def test_uma_coluna(self):
        larga = coluna(60, 80, 50, tuple("de acordo com esta Lei fica o Poder Executivo autorizado a".split()))
        self.assertEqual(C.zonas([(595, 842, larga)]), [(None, [])])
        self.assertEqual(C.recortes(595, 842, None, []), [(0, 0, 596, 843)])

    def test_tabela_de_numeros_nao_e_prosa(self):
        valores = ("1.250,00", "3,5", "17", "402", "9.871,33", "0,0")
        self.assertEqual(C.zonas([(595, 842, coluna(60, 80, 50, valores) + coluna(305, 80, 50, valores))]), [(None, [])])

    def test_assinaturas_lado_a_lado(self):
        corpo = coluna(60, 80, 30, tuple("de acordo com esta Lei fica o Poder Executivo autorizado a".split()))
        nomes = coluna(90, 500, 8, ("Fulano", "de", "Tal")) + coluna(340, 500, 8, ("Beltrano", "de", "Tal"))
        self.assertEqual(C.zonas([(595, 842, corpo + nomes)]), [(None, [])])

    def test_calha_e_do_documento(self):
        """A página com outra calha, longe da do documento, não é partida."""
        outra = [(x0 - 22, a, x1 - 22, b, p) for x0, a, x1, b, p in DUAS]
        r = C.zonas([(595, 842, DUAS), (595, 842, DUAS), (595, 842, outra)])
        self.assertEqual(r[0][0], r[1][0])
        self.assertTrue(r[2][0] is None or abs(r[2][0] - r[0][0]) <= C.DESVIO)

    def test_recortes_na_ordem_de_leitura(self):
        self.assertEqual(C.recortes(600, 800, 300, [(100, 800)]), [(0, 0, 601, 100), (0, 100, 300, 700), (300, 100, 301, 700)])


if __name__ == "__main__":
    unittest.main()
