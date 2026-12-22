"""Testes da marca "~~" no texto que o PDF traz riscado (riscos_pdf). Os de PDF precisam do poppler-utils."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
import riscos_pdf  # noqa: E402

ANTIGA = "Art. 3.º A identificação será feita por carteira da União dos Estudantes."
NOVA = "Art. 3.º A identificação será feita por cartão. (Redação dada pela Lei n. 959, de 05.04.2006)"


def pdf(linhas, tracos):
    """PDF de uma página: `linhas` em Helvetica 10, a 16 pontos uma da outra; `tracos`, em operadores do PDF, por cima."""
    partes = ["BT /F1 10 Tf"] + [f"1 0 0 1 40 {780 - 16 * j} Tm ({linha.replace('(', chr(92) + '(').replace(')', chr(92) + ')')}) Tj"
                                 for j, linha in enumerate(linhas)] + ["ET"] + tracos
    fluxo = "\n".join(partes).encode("cp1252")
    objetos = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>",
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
               b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R >> >> /Contents 5 0 R >>",
               b"<< /Length " + str(len(fluxo)).encode() + b" >>\nstream\n" + fluxo + b"\nendstream"]
    saida, posicoes = bytearray(b"%PDF-1.4\n"), []
    for k, obj in enumerate(objetos, 1):
        posicoes.append(len(saida))
        saida += f"{k} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(saida)
    saida += f"xref\n0 {len(objetos) + 1}\n0000000000 65535 f \n".encode() + b"".join(f"{p:010d} 00000 n \n".encode() for p in posicoes)
    return bytes(saida + f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())


def risco(linha, largura=400, altura=3):
    """O traço que passa `altura` pontos acima do pé das letras da linha."""
    return f"40 {780 - 16 * linha + altura} {largura} 0.6 re f"


class PalavrasDoPdf(unittest.TestCase):
    def riscadas(self, *tracos):
        return [texto for texto, risco in riscos_pdf.palavras_do_pdf(pdf(["LEI N. 749, DE 2004", ANTIGA, NOVA], list(tracos))) if risco]

    def test_retangulo_fino_no_meio_da_linha(self):
        self.assertEqual(self.riscadas(risco(1)), ANTIGA.split())

    def test_linha_tracada(self):
        self.assertEqual(self.riscadas("0.6 w 40 767 m 440 767 l S"), ANTIGA.split())
        self.assertEqual(self.riscadas("q 0.5 0 0 0.5 0 0 cm 1 w 80 1534 m 880 1534 l S Q"), ANTIGA.split())

    def test_sublinhado_e_fio_de_tabela_nao_sao_risco(self):
        self.assertEqual(riscos_pdf.palavras_do_pdf(pdf(["LEI N. 749, DE 2004", ANTIGA], [risco(0, altura=-1.5), risco(1, altura=10)])), [])

    def test_so_a_palavra_coberta(self):
        self.assertEqual(self.riscadas(risco(2, largura=16)), ["Art."])


class Riscar(unittest.TestCase):
    def palavras(self, *linhas):
        return [(palavra, risco) for linha, risco in linhas for palavra in linha.split()]

    def test_paragrafo_inteiro(self):
        corpo = f"**Art. 3.º**{ANTIGA[8:]}\n\n**Art. 3.º**{NOVA[8:]}\n"
        self.assertEqual(riscos_pdf.riscar(corpo, self.palavras(("DIRETORIA LEGISLATIVA", False), (ANTIGA, True), (NOVA, False), ("1", False))),
                         f"~~**Art. 3.º**{ANTIGA[8:]}~~\n\n**Art. 3.º**{NOVA[8:]}\n")

    def test_pontuacao_colada_e_negrito_que_comeca_no_sinal(self):
        corpo = '"**§ 1.º** Às entidades."  (Revogado pela Lei n. 595)\n'
        self.assertEqual(riscos_pdf.riscar(corpo, self.palavras(('"§ 1.º Às entidades."', True), ("(Revogado pela Lei n. 595)", False))),
                         '~~"**§ 1.º** Às entidades."~~  (Revogado pela Lei n. 595)\n')

    def test_palavra_que_o_pdf_quebra_na_linha(self):
        self.assertEqual(riscos_pdf.riscar("A contribuição de melhoria fica extinta.\n", self.palavras(("A contri- buição de melhoria", True), ("fica extinta.", False))),
                         "~~A contribuição de melhoria~~ fica extinta.\n")

    def test_um_risco_por_paragrafo_e_por_celula(self):
        corpo = "I – o Prefeito;\n\nII – o Vice.\n\n| APC-1 | R$ 1.320,00 |\n"
        self.assertEqual(riscos_pdf.riscar(corpo, self.palavras(("I – o Prefeito; II – o Vice. APC-1 R$ 1.320,00", True))),
                         "~~I – o Prefeito;~~\n\n~~II – o Vice.~~\n\n| ~~APC-1~~ | ~~R$ 1.320,00~~ |\n")

    def test_celulas_que_saem_em_outra_ordem(self):
        corpo = "| Farmacêutico | Curso superior completo em Farmácia |\n| Bioquímico | Registro no conselho |\n\nVigente.\n"
        lido = self.palavras(("Farmacêutico Curso superior Bioquímico completo em Farmácia Registro no conselho", True), ("Vigente.", False))
        self.assertEqual(riscos_pdf.riscar(corpo, lido), "| ~~Farmacêutico~~ | ~~Curso superior completo em Farmácia~~ |\n"
                                                         "| ~~Bioquímico~~ | ~~Registro no conselho~~ |\n\nVigente.\n")

    def test_texto_sem_par_entre_dois_riscos_fica_sem_marca(self):
        corpo = "Fica extinto o cargo de chefe de seção.\n\nTexto vigente que o PDF não traz riscado.\n\nFica extinta a função de motorista.\n"
        lido = self.palavras(("Fica extinto o cargo de chefe de seção. Fica extinta a função de motorista.", True))
        self.assertIn("\n\nTexto vigente que o PDF não traz riscado.\n\n", riscos_pdf.riscar(corpo, lido))

    def test_cabecalho_da_pagina_riscado_nao_conta(self):
        lido = self.palavras(("C ÂMARA M UNICIPAL DE M ANAUS", True), ("Fica extinto o cargo.", True), ("Vigente.", False))
        self.assertEqual(riscos_pdf.riscar("Fica extinto o cargo.\n\nVigente.\n", lido, "câmaramunicipaldemanaus"), "~~Fica extinto o cargo.~~\n\nVigente.\n")

    def test_risco_que_comeca_no_numero_do_artigo(self):
        lido = self.palavras(("Art.", False), ("8.º O procedimento de concessão.", True), ("Vigente.", False))
        self.assertEqual(riscos_pdf.riscar("**Art. 8.º** O procedimento de concessão.\n\nVigente.\n", lido),
                         "~~**Art. 8.º** O procedimento de concessão.~~\n\nVigente.\n")

    def test_sem_risco_o_corpo_fica_igual(self):
        self.assertEqual(riscos_pdf.riscar("**Art. 1.º** Fica criada.\n", []), "**Art. 1.º** Fica criada.\n")

    def test_norma_riscada_por_inteiro_fica_sem_as_marcas(self):
        texto = " ".join(f"palavra{i}" for i in range(120))
        self.assertEqual(riscos_pdf.riscar(texto + "\n", self.palavras((texto, True), ("Declarada inconstitucional.", False))), texto + "\n")

    def test_risco_que_nao_se_acha_no_texto(self):
        with self.assertRaisesRegex(RuntimeError, "só 0 das 5 palavras riscadas"):
            riscos_pdf.riscar("**Art. 1.º** Fica criada.\n", self.palavras(("Outro texto que não está", True)))

    def test_do_pdf_ao_markdown(self):
        bruto = pdf(["LEI N. 749, DE 7 DE JANEIRO DE 2004", "", ANTIGA, "", NOVA], [risco(2)])
        corpo, motivo = comum.documento_para_md(bruto, "https://exemplo.leg.br/lei.pdf", "application/pdf")
        self.assertIsNone(motivo)
        self.assertEqual(riscos_pdf.riscar(corpo, riscos_pdf.palavras_do_pdf(bruto)),
                         f"LEI N. 749, DE 7 DE JANEIRO DE 2004\n\n~~**Art. 3.º**{ANTIGA[8:]}~~\n\n**Art. 3.º**{NOVA[8:]}\n")


if __name__ == "__main__":
    unittest.main()
