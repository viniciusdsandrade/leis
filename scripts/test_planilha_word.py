"""A planilha do Excel embutida no documento do Word (planilha_word) e o lugar dela no texto (comum.planilhas_do_doc,
comum.sem_planilhas_rtf e comum.por_planilhas)."""
import struct
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
from comum import DocWordRetido, extrair_texto, motivo_retencao_rtf, motivo_retencao_word, por_planilhas  # noqa: E402
from planilha_word import (PlanilhaIlegivel, escrever_valor, fluxos_ole, tabela_da_planilha, tabela_do_objeto,  # noqa: E402
                           tabela_em_html, textos_da_figura)
from test_comum_campos_word import cfb, doc_word, textutil  # noqa: E402
from test_comum_retencao_word import EPIGRAFE_RTF, rtf  # noqa: E402
from test_numeracao_word import sprm  # noqa: E402


def registro(tipo, dados=b""):
    return struct.pack("<HH", tipo, len(dados)) + dados


def cadeia(texto):
    """O texto do BIFF8, com o tamanho em dois bytes: um byte por letra quando cabe em latin-1."""
    largo = any(ord(c) > 0xFF for c in texto)
    return struct.pack("<HB", len(texto), largo) + texto.encode("utf-16-le" if largo else "latin-1")


def workbook(linhas, formatos=(), faixa=None, mescladas=(), na_folha=b"", sst=None):
    """O fluxo Workbook com uma folha. Nas `linhas`, o texto vira célula de texto partilhado; (número, k), célula com o
    formato k de `formatos`; None, célula vazia. `faixa`, (linha 1, linha n, coluna 1, coluna n), é a parte visível."""
    textos = [v for valores in linhas for v in valores if isinstance(v, str)]
    celulas, i = b"", 0
    for lin, valores in enumerate(linhas):
        for col, v in enumerate(valores):
            if isinstance(v, str):
                celulas, i = celulas + registro(0xFD, struct.pack("<3HI", lin, col, 0, i)), i + 1
            elif v:
                celulas += registro(0x203, struct.pack("<3Hd", lin, col, v[1] + 1, v[0]))
    if mescladas:
        celulas += registro(0xE5, struct.pack("<H", len(mescladas)) + b"".join(struct.pack("<4H", *m) for m in mescladas))
    inicio = registro(0x809, b"\0" * 16) + registro(0x3D, b"\0" * 18)
    if faixa:
        inicio += registro(0xDE, struct.pack("<H2H2B", 0, *faixa))
    for k, formato in enumerate(formatos):
        inicio += registro(0x41E, struct.pack("<H", 164 + k) + cadeia(formato))
    for codigo in (0, *(164 + k for k in range(len(formatos)))):
        inicio += registro(0xE0, struct.pack("<2H", 0, codigo) + b"\0" * 16)
    inicio += sst or registro(0xFC, struct.pack("<2I", len(textos), len(textos)) + b"".join(map(cadeia, textos)))
    folha = registro(0x809, b"\0" * 16) + na_folha + celulas + registro(0x0A)
    nome = registro(0x85, struct.pack("<I2B", 0, 0, 0) + b"\x01\0P")
    posicao = len(inicio) + len(nome) + 4
    return inicio + registro(0x85, struct.pack("<I2B", posicao, 0, 0) + b"\x01\0P") + registro(0x0A) + folha


def wmf(*textos):
    """A figura em WMF que escreve os `textos`: o primeiro com TextOut e os outros com ExtTextOut."""
    saida = struct.pack("<3H", 1, 9, 0x300) + b"\0" * 12
    for k, texto in enumerate(textos):
        letras = texto.encode("cp1252")
        par = letras + b"\0" * (len(letras) % 2)
        funcao, dados = ((0x0521, struct.pack("<H", len(letras)) + par + b"\0" * 4) if not k else
                         (0x0A32, struct.pack("<2h2H", 0, 0, len(letras), 0) + par))
        saida += struct.pack("<IH", 3 + len(dados) // 2, funcao) + dados
    return saida + struct.pack("<IH", 3, 0)


def emf(*textos):
    """A figura em EMF que escreve os `textos` com ExtTextOutW."""
    saida = struct.pack("<2I", 1, 88) + b"\0" * 32 + b" EMF" + b"\0" * 44
    for texto in textos:
        letras = texto.encode("utf-16-le").ljust(-(-len(texto) // 2) * 4, b"\0")
        saida += struct.pack("<2I", 84, 76 + len(letras)) + b"\0" * 36 + struct.pack("<2I", len(texto), 76) + b"\0" * 24 + letras
    return saida + struct.pack("<2I", 14, 8)


ORCAMENTO = [["DESPESA POR FUNÇÃO", None, "Em R$ 1,00"], [None, None, None], [None, "Legislativa", (33147424.0, 0)],
             [None, "TOTAL", (808996413.0, 0)]]
FIGURA = wmf("DESPESA POR FUNÇÃO", "Em R$ 1,00", "Legislativa", "33.147.424", "TOTAL", "808.996.413")
OBJETO = {"Workbook": workbook(ORCAMENTO, ["#,##0"]), "\x03PRINT": FIGURA}


class PlanilhaTest(unittest.TestCase):
    def test_celulas_conferidas_com_a_figura(self):
        esperada = [[("DESPESA POR FUNÇÃO", 1, 1), ("", 1, 1), ("Em R$ 1,00", 1, 1)],
                    [("", 1, 1), ("Legislativa", 1, 1), ("33.147.424", 1, 1)], [("", 1, 1), ("TOTAL", 1, 1), ("808.996.413", 1, 1)]]
        self.assertEqual(tabela_da_planilha(OBJETO["Workbook"], FIGURA), esperada)  # a linha vazia não vem
        palavras = emf("DESPESA", "POR", "FUNÇÃO", "Em R$ 1,00", "Legislativa", "33.147.424", "TOTAL", "808.996.413")
        self.assertEqual(tabela_da_planilha(OBJETO["Workbook"], palavras), esperada)

    def test_figura_diferente_recusa(self):
        for figura in (wmf("TOTAL", "1"), wmf(), b"outro formato"):
            with self.subTest(figura=figura[:8]), self.assertRaises(PlanilhaIlegivel):
                tabela_da_planilha(OBJETO["Workbook"], figura)
        trocado = wmf("DESPESA POR FUNÇÃO", "Em R$ 1,00", "Legislativa", "33.147.424", "TOTAL", "808.996.431")
        with self.assertRaises(PlanilhaIlegivel):  # as mesmas letras em outra ordem
            tabela_da_planilha(OBJETO["Workbook"], trocado)

    def test_faixa_visivel_e_texto_que_transborda_para_ela(self):
        # Lei 1.470/2002 do Acre: o título começa na coluna escondida à esquerda da parte visível
        livro = workbook([["1 - DESPESA", None], ["apoio", "Saúde"], ["apoio", "Fora"]], faixa=(0, 1, 1, 1))
        self.assertEqual(tabela_da_planilha(livro, wmf("1 - DESPESA", "Saúde")),
                         [[("1 - DESPESA", 1, 1), ("", 1, 1)], [("", 1, 1), ("Saúde", 1, 1)]])

    def test_linha_e_coluna_escondidas_nao_vem(self):
        escondidas = (registro(0x7D, struct.pack("<6H", 1, 1, 0, 0, 1, 0))
                      + registro(0x208, struct.pack("<8H", 1, 0, 3, 0, 0, 0, 0x20, 0)))
        livro = workbook([["a", "oculta", "c"], ["linha oculta", None, None], ["d", None, "f"]], na_folha=escondidas)
        self.assertEqual(tabela_da_planilha(livro, wmf("a", "c", "d", "f")),
                         [[("a", 1, 1), ("c", 1, 1)], [("d", 1, 1), ("f", 1, 1)]])

    def test_celulas_mescladas(self):
        livro = workbook([["Título", None], ["C", "I"], [None, "II"]], mescladas=[(0, 0, 0, 1), (1, 2, 0, 0)])
        tabela = tabela_da_planilha(livro, wmf("Título", "C", "I", "II"))
        self.assertEqual(tabela, [[("Título", 2, 1)], [("C", 1, 2), ("I", 1, 1)], [("II", 1, 1)]])
        self.assertIn('<td colspan="2">\n  <p>Título</p>', tabela_em_html(tabela))
        self.assertIn('<td rowspan="2">\n  <p>C</p>', tabela_em_html(tabela))

    def test_texto_partido_entre_registros(self):
        # o resto vem em dois bytes por letra, com o byte das opções repetido
        sst = (registro(0xFC, struct.pack("<2I", 1, 1) + struct.pack("<HB", 6, 0) + b"Sa")
               + registro(0x3C, b"\x01" + "úde–".encode("utf-16-le")))
        livro = workbook([["Saúde–"]], sst=sst)
        self.assertEqual(tabela_da_planilha(livro, wmf("Saúde–")), [[("Saúde–", 1, 1)]])

    def test_valores_como_o_excel_em_portugues(self):
        for valor, formato, escrito in (
                (1234567.0, "#,##0", "1.234.567"), (1234.5, "#,##0.00", "1.234,50"), (-5.0, "#,##0_);(#,##0)", "(5)"),
                (-5.0, "0.0", "-5,0"), (0.125, "0.0%", "12,5%"), (3.0, "General", "3"), (2.5, "GENERAL", "2,5"),
                (4492.0, r"[$R$-416]\ #,##0.00;[RED]\-[$R$-416]\ #,##0.00", "R$ 4.492,00"),
                (0.0, '_(* #,##0_);_(* (#,##0);_(* "-"??_);_(@_)', "-"), ("texto", "0", "texto")):
            with self.subTest(formato=formato):
                self.assertEqual(escrever_valor(valor, formato), escrito)
        with self.assertRaises(PlanilhaIlegivel):  # data
            escrever_valor(37000.0, "dd/mm/yyyy")

    def test_objeto_truncado_ou_sem_figura_recusa(self):
        for fluxos in ({}, {"Workbook": OBJETO["Workbook"]}, {"Workbook": OBJETO["Workbook"][:300], "\x03PRINT": FIGURA}):
            with self.assertRaises(PlanilhaIlegivel):
                tabela_do_objeto(fluxos)
        for bruto in (b"", b"PK\x03\x04", cfb(OBJETO)[:700]):
            with self.assertRaises(PlanilhaIlegivel):
                tabela_do_objeto({nome[-1]: dados for nome, dados in fluxos_ole(bruto).items()})

    def test_fluxos_do_arquivo_composto(self):
        grande = {**OBJETO, "Grande": bytes(range(256)) * 20}
        self.assertEqual(fluxos_ole(cfb(grande)), {(nome,): dados for nome, dados in grande.items()})

    def test_textos_da_figura(self):
        self.assertEqual(textos_da_figura(wmf("a", "bcd")), ["a", "bcd"])
        self.assertEqual(textos_da_figura(emf("ação", "b")), ["ação", "b"])


EPIGRAFE = "LEI N. 1.470, DE 27 DE DEZEMBRO DE 2002"
CAMPO = "\x13 EMBED Excel.Sheet.8 \x14\x01\r\x15"
TEXTO = f"{EPIGRAFE}\rArt. 3º A receita:\r{CAMPO}\rArt. 4º A despesa:\r{CAMPO}\rArt. 5º Fim.\r"
HTML = (f"<p>{EPIGRAFE}</p>\n<p>Art. 3º A receita:</p>\n<p><b> EMBED Excel.Sheet.8 </b></p>\n<p>Art. 4º A despesa:</p>\n"
        "<p> EMBED Excel.Sheet.8 </p>\n<p>Art. 5º Fim.</p>\n")
OUTRO = {"Workbook": workbook([["Saúde"]]), "\x03PRINT": wmf("Saúde")}


class PlanilhaNoDocTest(unittest.TestCase):
    """O separador do campo diz a pasta do objeto: o primeiro campo aponta para a segunda pasta."""
    def converter(self, objetos, html=HTML):
        bruto = doc_word((TEXTO, True))
        separadores = [0x400 + k for k, c in enumerate(TEXTO) if c == "\x14"]
        trechos = [(fc, fc + 1, sprm(0x6A03, struct.pack("<I", n))) for fc, n in zip(separadores, (20, 10))]
        fluxos = {("ObjectPool", pasta, nome): dados for pasta, objeto in objetos.items() for nome, dados in objeto.items()}
        txt = TEXTO.replace("\x13", "").replace("\x14\x01\r\x15", "")
        with mock.patch("comum.planilha_word.fluxos_ole", return_value=fluxos), \
                mock.patch("comum.numeracao_word.trechos_de_letra", return_value=trechos), \
                mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(html, txt)):
            return motivo_retencao_word(bruto) or extrair_texto(bruto, "x.doc")[0]

    def test_cada_tabela_no_lugar_do_campo_dela(self):
        html = self.converter({"_10": OBJETO, "_20": OUTRO})
        ordem = [html.index(t) for t in ("A receita:", "Saúde", "Art. 4º", "Legislativa", "Art. 5º")]
        self.assertEqual(ordem, sorted(ordem))
        self.assertEqual((html.count("<table>"), html.count("EMBED"), html.count("<!--")), (2, 0, 0))

    def test_objeto_ilegivel_retem(self):
        self.assertIn("1 em linha", self.converter({"_10": OBJETO}))
        self.assertIn("2 em linha", self.converter({}))


class PlanilhaNoRtfTest(unittest.TestCase):
    @staticmethod
    def objeto(fluxos):
        ole1 = bytes.fromhex("01050000020000000e000000") + b"Excel.Sheet.8\0" + b"\0" * 12
        return (r"{\object\objemb{\*\objclass Excel.Sheet.8}{\*\objdata " + (ole1 + cfb(fluxos)).hex()
                + r"}{\result {\pict\wmetafile8 0100}}}")

    def converter(self, bruto):
        def run(args, **_):
            # o textutil lê o RTF que lhe deram: aqui, as linhas dele
            linhas = Path(args[-1]).read_bytes().decode("cp1252").split("\r\n")[1:]
            html = "".join(f"<p>{p.replace(chr(92) + 'par', '').rstrip('}')}</p>\n" for p in linhas)
            return mock.Mock(returncode=0, stdout=html.encode("utf-8"))
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=run):
            return extrair_texto(bruto, "x.rtf")[0]

    def test_planilha_legivel_vira_tabela_e_a_outra_retem(self):
        bruto = rtf(EPIGRAFE_RTF, "Art. 1 A receita:", self.objeto(OBJETO), "Art. 2 Fim.")
        self.assertIsNone(motivo_retencao_rtf(bruto))
        html = self.converter(bruto)
        self.assertLess(html.index("Art. 1"), html.index("<table>"))
        self.assertLess(html.index("808.996.413"), html.index("Art. 2"))
        self.assertNotIn("PLANILHAEMBUTIDA", html)
        ruim = rtf(EPIGRAFE_RTF, "Art. 1 A receita:", self.objeto(OBJETO), self.objeto({**OBJETO, "\x03PRINT": wmf("x")}))
        self.assertIn("1 no .rtf", motivo_retencao_rtf(ruim))
        with self.assertRaises(DocWordRetido):
            self.converter(ruim)


class MarcaDaPlanilhaTest(unittest.TestCase):
    MARCA = comum._MARCA_DE_PLANILHA.format(0)

    def test_paragrafo_com_texto_fica_antes_da_tabela(self):
        self.assertEqual(por_planilhas(f"<p>Quadro {self.MARCA}</p><p>b</p>", ["<table/>"]),
                         ("<p>Quadro </p>\n<table/><p>b</p>", None))
        self.assertEqual(por_planilhas(f"<p><b>\xa0{self.MARCA}</b></p>", ["<table/>"]), ("<table/>", None))

    def test_marca_perdida_retem(self):
        html, motivo = por_planilhas("<p>a</p>", ["<table/>"])
        self.assertIsNone(html)
        self.assertIn("sem lugar", motivo)


if __name__ == "__main__":
    unittest.main()
