"""As tabelas do .doc do Word lidas do binário (tabelas_word) e a remontagem delas no HTML do textutil
(comum.refazer_tabelas)."""
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
from comum import _abrir_doc_word, com_numeracao, refazer_tabelas, texto_do_word  # noqa: E402
from numeracao_word import ALGARISMO, Paragrafo, sem_texto_oculto  # noqa: E402
from tabelas_word import Celula, Tabela, TabelaIlegivel, blocos_do_doc  # noqa: E402
from test_comum_campos_word import textutil  # noqa: E402
from test_numeracao_word import EM_TABELA, FIM_DE_LINHA, doc_com_listas, lvl, na_lista, sprm  # noqa: E402

PRIMEIRA, CONTINUA = 0x60, 0x20  # as marcas da mescla vertical


def linha(bordas, *celulas, marcas=None):
    """Os parágrafos de uma linha de tabela: um por célula, ou a lista dos parágrafos dela; e a marca do fim."""
    marcas = marcas or [0] * len(celulas)
    definicao = (bytes([len(celulas)]) + struct.pack(f"<{len(bordas)}h", *bordas)
                 + b"".join(struct.pack("<H", m) + b"\0" * 18 for m in marcas))
    paragrafos = []
    for celula in celulas:
        textos = [celula] if isinstance(celula, str) else celula
        paragrafos += [(t + "\r", 0, EM_TABELA) for t in textos[:-1]] + [(textos[-1] + "\x07", 0, EM_TABELA)]
    fim = FIM_DE_LINHA + sprm(0xD608, struct.pack("<H", len(definicao) + 1) + definicao)
    return [*paragrafos, ("\x07", 0, fim)]


def blocos(bruto, numerados=()):
    doc = _abrir_doc_word(bruto)[0]
    return blocos_do_doc(doc, sem_texto_oculto(doc, texto_do_word(bruto)[0]), numerados)


def tabela(*linhas):
    """Tabela de células simples, [[texto]]."""
    return Tabela([[Celula([c], 1, 1) if isinstance(c, str) else c for c in textos] for textos in linhas], False)


def corrido(html):
    """O HTML sem as quebras de linha e os recuos."""
    return "".join(parte.strip() for parte in html.splitlines())


class TabelasDoDocTest(unittest.TestCase):
    def test_tabela_entre_paragrafos(self):
        bruto = doc_com_listas([("Anexo\r", 0, b""), *linha([0, 100, 900], "Nível", ["R$", "mensal"]),
                                *linha([0, 100, 900], "", "10"), ("Fim\r", 0, b"")])
        self.assertEqual(blocos(bruto), ([
            "Anexo", Tabela([[Celula(["Nível"], 1, 1), Celula(["R$", "mensal"], 1, 1)],
                             [Celula([""], 1, 1), Celula(["10"], 1, 1)]], False), "Fim"], set()))

    def test_celulas_que_ocupam_mais_de_uma_coluna(self):
        # 40 e 900 são a mesma fronteira que 0 e 930; a segunda linha começa mais à direita
        bruto = doc_com_listas([*linha([0, 900], "TÍTULO"), *linha([400, 600, 930], "a", "b"),
                                *linha([40, 400, 600, 900], "1", "2", "3")])
        self.assertEqual(blocos(bruto)[0][0].linhas, [
            [Celula(["TÍTULO"], 3, 1)], [Celula([], 1, 1), Celula(["a"], 1, 1), Celula(["b"], 1, 1)],
            [Celula(["1"], 1, 1), Celula(["2"], 1, 1), Celula(["3"], 1, 1)]])

    def test_mescla_vertical(self):
        bordas = [0, 500, 900]
        bruto = doc_com_listas([*linha(bordas, "A", "1", marcas=[PRIMEIRA, 0]),
                                *linha(bordas, "", "2", marcas=[CONTINUA, 0]),
                                *linha(bordas, "", "3", marcas=[CONTINUA, 0]), *linha(bordas, "B", "4")])
        esperado = [[Celula(["A"], 1, 3), Celula(["1"], 1, 1)], [Celula(["2"], 1, 1)], [Celula(["3"], 1, 1)],
                    [Celula(["B"], 1, 1), Celula(["4"], 1, 1)]]
        achados, omitidos = blocos(bruto)
        self.assertEqual((achados[0].linhas, omitidos), (esperado, {3, 6}))
        # a célula com número de lista não está vazia (item 13 do anexo do Decreto 11.601/2004 de Belo Horizonte)
        achados, omitidos = blocos(bruto, {3})
        self.assertEqual(([len(da_linha) for da_linha in achados[0].linhas], omitidos), ([2, 2, 1, 2], {6}))

    def test_linha_oculta_sai_e_palavra_oculta_tambem(self):
        # Lei 1.533/2004 do Acre: linhas inteiras da relação de bens escondidas
        bruto = doc_com_listas([*linha([0, 100, 900], "56", "Mesa"), *linha([0, 100, 900], "57", "Bebedouro"),
                                *linha([0, 100, 900], "58", "Fogão velho")], ocultos=[(9, 23), (32, 37)])
        achados, omitidos = blocos(bruto)
        self.assertEqual([[c.paragrafos for c in da_linha] for da_linha in achados[0].linhas],
                         [[["56"], ["Mesa"]], [["58"], ["Fogão " + "\0" * 5]]])
        self.assertEqual(omitidos, {3, 4})

    def test_texto_oculto_no_cabecalho_da_pagina(self):
        # LC 95/2001 do Acre: as peças do texto vão além do documento principal
        bruto = doc_com_listas([("Art. 1º\r", 0, b""), ("timbre\r", 0, b"")], ocultos=[(10, 12)])
        self.assertEqual(sem_texto_oculto(_abrir_doc_word(bruto)[0], "Art. 1º\r"), "Art. 1º\r")

    def test_recusa_a_linha_que_nao_fecha(self):
        for paragrafos in ([("a\x07", 0, EM_TABELA), ("b\r", 0, b"")], [("a\x07", 0, EM_TABELA)],
                           [("a\x07", 0, EM_TABELA), ("\x07", 0, FIM_DE_LINHA)], linha([0, 900, 100], "a", "b")):
            with self.subTest(paragrafos=paragrafos), self.assertRaises(TabelaIlegivel):
                blocos(doc_com_listas(paragrafos))


class RefazerTabelasTest(unittest.TestCase):
    def test_abertura_que_o_textutil_come(self):
        # Lei 1.602/2004 do Acre: a primeira linha num parágrafo, e as outras em células sem tabela
        html = ("<p>Anexo</p><p><b>ITEM</b> | BEM</p><td><p>1</p></td><td><p><i>Mesa</i> azul</p></td></tr>"
                "</tbody></table><p>Fim</p>")
        novo = refazer_tabelas(html, ["Anexo", tabela(["Item", "Bem"], ["1", "Mesa azul"]), "Fim"])
        self.assertEqual(corrido(novo), "<p>Anexo</p><table><tbody><tr><td><p><b>ITEM</b></p></td><td><p>BEM</p></td>"
                         "</tr><tr><td><p>1</p></td><td><p><i>Mesa</i> azul</p></td></tr></tbody></table><p>Fim</p>")

    def test_tabela_inteira_fica_como_veio(self):
        html = "<table><tr><td><p>A</p></td><td><p>B</p></td></tr><tr><td><p>1</p></td><td><p>2</p></td></tr></table>"
        certa = tabela(["A", "B"], ["1", "2"])
        self.assertEqual(refazer_tabelas(html, [certa]), html)
        self.assertEqual(refazer_tabelas(html, ["só texto"]), html)
        # as duas linhas numa só (Lei 979/1991 do Acre)
        junta = html.replace("</tr><tr>", "")
        self.assertEqual(corrido(refazer_tabelas(junta, [certa])).count("<tr>"), 2)

    def test_formato_que_passa_de_uma_celula_a_outra(self):
        novo = refazer_tabelas("<p><b>A<i>B</i> | C</b>D<br>E</p>", [tabela(["AB", "C"], ["D\x0bE"])])
        self.assertEqual(corrido(novo), "<table><tbody><tr><td><p><b>A<i>B</i></b></p></td><td><p><b>C</b></p></td>"
                         "</tr><tr><td><p>D<br>E</p></td></tr></tbody></table>")

    def test_paragrafo_vizinho_colado_na_tabela(self):
        # Lei 11.914/2025 de Belo Horizonte: a nota de depois da tabela no parágrafo da última linha
        html = '<p class="a"><b>Anexo 1</b> | <b>2 |  | <i>(NR)</i></b></p><p>Art. 2º</p>'
        novo = refazer_tabelas(html, ["Anexo", tabela(["1", "2"]), "(NR)", "Art. 2º"])
        self.assertEqual(corrido(novo), '<p class="a"><b>Anexo</b></p><table><tbody><tr><td><p><b>1</b></p></td>'
                         '<td><p><b>2</b></p></td></tr></tbody></table><p class="a"><b><i>(NR)</i></b></p><p>Art. 2º</p>')

    def test_duas_tabelas_no_mesmo_paragrafo(self):
        novo = refazer_tabelas("<p>A | B |  | C | D</p>", [tabela(["A", "B"]), "", tabela(["C", "D"])])
        self.assertEqual((novo.count("<table>"), novo.count("|"), novo.count("<p>")), (2, 0, 4))

    def test_barra_do_texto(self):
        # Lei 11.377/2022 de Belo Horizonte: a barra dentro da célula fica; na ponta, não se distingue do separador
        novo = refazer_tabelas("<p>a | b | c</p>", [tabela(["a | b", "c"])])
        self.assertIn("<p>a | b</p>", novo)
        html = "<p>a | | c</p>"
        self.assertEqual(refazer_tabelas(html, [tabela(["a |", "c"])]), html)

    def test_fica_como_esta_o_que_nao_se_acha(self):
        html = "<p>A | X</p>"
        self.assertEqual(refazer_tabelas(html, [tabela(["A", "B"])]), html)
        self.assertEqual(refazer_tabelas("<p>A | B</p>", [tabela(["A", "B"])._replace(aninhada=True)]), "<p>A | B</p>")

    def test_mesclas_e_celula_vazia(self):
        mesclada = Tabela([[Celula(["A"], 2, 1), Celula(["B"], 1, 2)], [Celula([], 1, 1), Celula([""], 1, 1)]], False)
        self.assertEqual(corrido(refazer_tabelas("<p>A | B</p>", [mesclada])),
                         '<table><tbody><tr><td colspan="2"><p>A</p></td><td rowspan="2"><p>B</p></td></tr>'
                         "<tr><td></td><td><p><br></p></td></tr></tbody></table>")


class DocDoWordTest(unittest.TestCase):
    def test_numero_na_celula_vazia_depois_da_quebra_de_pagina(self):
        html = "<p>a</p><table><tr><td><p><br></p></td><td><p>bcde</p></td></tr></table>"
        paragrafos = [Paragrafo("a", ""), Paragrafo("\x0c", ""), Paragrafo("", "2.", True), Paragrafo("bcde", "", True)]
        self.assertEqual(com_numeracao(html, paragrafos)[0], html.replace("<p><br>", "<p>2.<br>"))

    def test_do_binario_ao_html(self):
        item = [(t, e, g + na_lista(1) if t == "\x07" and g == EM_TABELA else g)
                for t, e, g in linha([0, 100, 900], "", "Mesa de madeira")]
        bruto = doc_com_listas([("Relação de bens\r", 0, b""), *item, ("Fim da lista\r", 0, b"")],
                               {5: [lvl(1, ALGARISMO, "\x00.")]}, [(5, [])])
        saidas = textutil("<html><body><p>Relação de bens</p><p>Mesa de madeiraFim da lista</p></body></html>",
                          "Relação de bens\n\x07Mesa de madeira\x07\x07Fim da lista\n")
        with tempfile.NamedTemporaryFile(suffix=".doc") as arquivo, mock.patch.object(comum.subprocess, "run", saidas):
            arquivo.write(bruto)
            arquivo.flush()
            html, motivo = comum.html_do_doc_word(arquivo.name)
        self.assertIsNone(motivo)
        self.assertIn("<table><tbody><tr><td><p>1.<br></p></td><td><p>Mesa de madeira</p></td></tr></tbody></table>"
                      "<p>Fim da lista</p>", corrido(html))


if __name__ == "__main__":
    unittest.main()
