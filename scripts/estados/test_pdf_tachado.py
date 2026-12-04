"""PDF com trecho riscado: parágrafos, negrito, riscado e colunas, a partir do texto estruturado do MuPDF."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdf_tachado  # noqa: E402


def linha(y, trechos, x=85.0, direita=None):
    """Linha de corpo 12; trechos: [(texto, riscado, negrito)]."""
    fontes, tamanho = "", sum(len(t) for t, _, _ in trechos)
    for texto, riscado, negrito in trechos:
        letras = "".join(f'<char c="{"&quot;" if c == chr(34) else c}" flags="{16 + riscado}"/>' for c in texto)
        fontes += f'<font name="ABC+Arial{"-Bold" if negrito else ""}" size="12">{letras}</font>'
    return f'<line bbox="{x} {y} {direita or x + 5 * tamanho} {y + 11}">{fontes}</line>'


def documento(*paginas):
    return ("<document>" + "".join(f"<page><block>{''.join(p)}</block></page>" for p in paginas) + "</document>").encode()


class Pdf(unittest.TestCase):
    def test_paragrafo_de_duas_linhas_riscado_e_redacao_nova(self):
        xml = documento([
            linha(100, [("II - para a carreira de Oficial, como Cadete do Curso de Formação;", 0, 0)]),
            linha(126, [("III -para as carreiras de Oficial de Saúde e Capelão, na Polícia Militar, e", 1, 0)], x=139, direita=510),
            linha(140, [("Complementar, como aluno.", 1, 0)], direita=343),
            linha(154, [("III -", 0, 1), (" para as carreiras de Oficial de Saúde e de Oficial", 0, 0)], direita=510),
            linha(168, [("Capelão, como aluno. (Redação dada pela Lei n° 13.768, de", 0, 0)], direita=510),
            linha(182, [("04.05.06)", 0, 0)], direita=127)])
        self.assertEqual(pdf_tachado.converter(xml).split("\n\n"), [
            "II - para a carreira de Oficial, como Cadete do Curso de Formação;",
            "~~III -para as carreiras de Oficial de Saúde e Capelão, na Polícia Militar, e Complementar, como aluno.~~",
            "**III -** para as carreiras de Oficial de Saúde e de Oficial Capelão, como aluno. (Redação dada pela Lei n° 13.768, de 04.05.06)"])

    def test_paragrafo_que_passa_de_pagina_e_titulo_centrado(self):
        xml = documento(
            [linha(700, [("CAPÍTULO II", 0, 1)], x=268, direita=327), linha(714, [("DO INGRESSO NO QUADRO", 0, 1)], x=200, direita=400),
             linha(740, [("Art. 12. A seleção ocorre por meio de concurso público de provas, de caráter", 0, 0)], direita=510)],
            [linha(87, [("eliminatório, e títulos.", 0, 0)], direita=260), linha(114, [("Parágrafo único. Vale o edital.", 0, 0)], direita=510)])
        self.assertEqual(pdf_tachado.converter(xml).split("\n\n"), [
            "**CAPÍTULO II**", "**DO INGRESSO NO QUADRO**",
            "Art. 12. A seleção ocorre por meio de concurso público de provas, de caráter eliminatório, e títulos.", "Parágrafo único. Vale o edital."])

    def test_riscado_de_parte_da_palavra_e_negrito_riscado(self):
        xml = documento([linha(100, [("§ 3º", 1, 1), (" A idade não se aplica. (", 1, 0), ("Revogado pela Lei n° 14.113)", 0, 0)], direita=510)])
        self.assertEqual(pdf_tachado.converter(xml), "~~**§ 3º** A idade não se aplica. (~~Revogado pela Lei n° 14.113)")

    def test_colunas_numeral_hifen_invisivel_e_asterisco(self):
        xml = documento([linha(100, [("POSTOS", 0, 0)], direita=130), linha(100, [("CAPITÃO", 0, 0)], x=300, direita=340),
                         linha(130, [("XIV-", 0, 0)], direita=110), linha(130, [("Uma Vara * da Jus\xadtiça;", 0, 0)], x=140, direita=300)])
        self.assertEqual(pdf_tachado.converter(xml).split("\n\n"), ["POSTOS | CAPITÃO", "XIV- Uma Vara \\* da Justiça;"])


    def test_palavra_composta_partida_no_fim_da_linha(self):
        xml = documento([linha(100, [("Art. 5º O Vice-", 0, 0)], direita=510), linha(114, [("Presidente e o Primeiro-", 0, 0)], direita=510),
                         linha(128, [("Tenente dar-", 0, 0)], direita=510), linha(142, [("se-ão posse.", 0, 0)], direita=200)])
        self.assertEqual(pdf_tachado.converter(xml), "Art. 5º O Vice-Presidente e o Primeiro-Tenente dar-se-ão posse.")


if __name__ == "__main__":
    unittest.main()
