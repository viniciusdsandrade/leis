"""O livro do TST em RTF: a formatação separa título, enunciado em vigor, trecho cancelado, tese e redação antiga."""
import os
import shutil
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_jurisprudencia as coletor  # noqa: E402

# Recortes do HTML que o textutil faz do livro, com os estilos dele.
ESTILOS = """<html><head><style type="text/css">
    p.rosto {margin: 0.0px 0.0px 0.0px 0.0px; text-align: center; font: 24.0px 'Times New Roman'}
    p.nota {margin: 0.0px 0.0px 0.0px 0.0px; font: 13.0px 'Times New Roman'}
    p.preto {margin: 13.0px 0.0px 0.0px 36.9px; font: 14.0px 'Times New Roman'}
    p.verm {margin: 2.0px 0.0px 0.0px 36.9px; font: 14.0px 'Times New Roman'; color: #ff0000}
    p.azul {margin: 6.0px 0.0px 0.0px 36.9px; font: 14.0px 'Times New Roman'; color: #0070c0}
    span.s2 {color: #000000}
    span.s6 {text-decoration: line-through}
    span.Apple-tab-span {white-space:pre}
  </style></head><body>
"""
TAB = '<span class="Apple-tab-span">\t</span>'
LIVRO = ESTILOS + f"""<p class="rosto">Índice Remissivo</p>
<p class="rosto">Súmulas</p>
<p class="nota">da Jurisprudência Uniforme</p>
<p class="preto"><b>SUM-6{TAB}EQUIPARAÇÃO SALARIAL (itens II e VI, alínea “b”, cancelados)<span class="Apple-converted-space">  </span>– Res. 225/2025</b></p>
<p class="preto">I - Só é possível nº<sup>s </sup>22 e 135 se *exercerem a mesma função.</p>
<p class="verm">II - Conta-se o tempo na função. (item cancelado)</p>
<p class="verm"><span class="s2">VI - É irrelevante, exceto: a) vantagem pessoal; </span>b) paradigma remoto.</p>
<p class="azul"><b>IRR-286{TAB}EQUIPARAÇÃO. (RR-1, Tribunal Pleno)</b></p>
<p class="azul">Tese reafirmada.</p>
<p class="preto">Histórico:</p>
<p class="preto">Redação original - RA 28/1969</p>
<p class="preto"><i>Nº 6 Quadro de <b>carreira</b>.</i></p>
<p class="preto"><br></p>
<p class="verm"><b>SUM-228ADICIONAL DE INSALUBRIDADE (cancelada)</b></p>
<p class="verm">Será calculado sobre o salário básico.</p>
<p class="rosto">SBDI-I</p>
<p class="nota">Orientações que tratam de matérias transitórias</p>
<p class="preto"><b>OJ-TP/OE-7{TAB}<span class="s6">Juros de mora</span> (nova redação)</b></p>
<p class="preto">Incidem juros. <b>SUM-9</b> não começa verbete aqui.</p>
<p class="rosto">Índice Remissivo</p>
<p class="preto"><b>SUM-6, I</b> Equiparação</p>
</body></html>"""


class LivroDoTST(unittest.TestCase):
    maxDiff = None

    def test_verbetes(self):
        sumula6, sumula228, oj = coletor.verbetes_tst(LIVRO)
        self.assertEqual(sumula6, ("SUM", "6", False, "SUM-6 EQUIPARAÇÃO SALARIAL (itens II e VI, alínea “b”, cancelados) – Res. 225/2025", "\n\n".join([
            "**SUM-6 EQUIPARAÇÃO SALARIAL (itens II e VI, alínea “b”, cancelados) – Res. 225/2025**",
            "I - Só é possível nºs 22 e 135 se \\*exercerem a mesma função.",
            "~~II - Conta-se o tempo na função. (item cancelado)~~",
            "VI - É irrelevante, exceto: a) vantagem pessoal; ~~b) paradigma remoto.~~",
            "**IRR-286 EQUIPARAÇÃO. (RR-1, Tribunal Pleno)**", "Tese reafirmada.",
            "## Histórico", "Redação original - RA 28/1969", "*Nº 6 Quadro de carreira.*"])))
        # o verbete inteiro cancelado já traz isso no cabeçalho do arquivo: o texto dele não sai tachado
        self.assertEqual(sumula228, ("SUM", "228", True, "SUM-228 ADICIONAL DE INSALUBRIDADE (cancelada)",
                                     "**SUM-228 ADICIONAL DE INSALUBRIDADE (cancelada)**\n\nSerá calculado sobre o salário básico."))
        self.assertEqual(oj, ("OJ-TP/OE", "7", False, "OJ-TP/OE-7 JUROS DE MORA (nova redação)",
                              "**OJ-TP/OE-7 JUROS DE MORA (nova redação)**\n\nIncidem juros. SUM-9 não começa verbete aqui."))

    def test_data(self):
        casos = [
            ("SUM-336 CONSTITUCIONALIDADE. DECRETO-LEI Nº 1.971, DE 30.11.1982 (mantida) - Res. 121/2003, DJ 19, 20 e 21.11.2003", "2003-11-21"),
            ("SUM-90 HORAS (cancelada a partir de 11.11.2017, pela Lei 13.467/2017) – Res. 225/2025, DEJT divulgado em 30.06, 01 e 02.07.2025", "2025-07-02"),
            ("SUM-164 JUNTADA (nova redação) - Res. 121/2003, DJ 21.11.2003 (cancelada) - Res. 210/2016, DEJT divulgado em 30.06, 1º e 04.07.2016", "2016-07-04"),
            ("SUM-194 DEPÓSITO PRÉVIO - (cancelada) – Res. nº 142/2007 – DJ 10, 11 e 15/10/2007", "2007-10-15"),
            ("OJ-TP/OE-6 EXECUÇÃO. LEI Nº 8.112, de 11.12.1990 (DJ 25.04.2007)", "2007-04-25"),
            ("OJ-SDI1-13 APPA (inserido dispositivo) – DEJT divulgado em 16, 17 e 18.11.2010 (mantida pelo Tribunal Pleno em 22.08.2016)", "2010-11-18"),
            ("OJ-SDC-2 ACORDO HOMOLOGADO (inserida em 27.03.1998)", "1998-03-27"),
            ("PN-5 ANOTAÇÕES DE COMISSÕES (positivo)", ""),
        ]
        for titulo, data in casos:
            self.assertEqual(coletor.data_do_verbete_tst(titulo), data, titulo)

    @unittest.skipUnless(shutil.which("textutil"), "sem textutil (só no macOS)")
    def test_letra_toda_em_maiusculas_do_rtf(self):
        rtf = (rb"{\rtf1\ansi\ansicpg1252{\fonttbl{\f0 Times New Roman;}}{\colortbl;\red255\green0\blue0;}\f0\fs28 "
               rb"{\b OJ-SDC-38\tab \caps Greve. Servi\'e7os essenciais \caps0 (inserida em 07.12.1998)}\par "
               rb"\'c9 abusiva a greve.\par {\cf1\b SUM-2 GRATIFICA\'c7\'c3O (cancelada)}\par}")
        self.assertEqual([v[:4] for v in coletor.verbetes_tst(coletor.html_do_livro_tst(rtf))], [
            ("OJ-SDC", "38", False, "OJ-SDC-38 GREVE. SERVIÇOS ESSENCIAIS (inserida em 07.12.1998)"),
            ("SUM", "2", True, "SUM-2 GRATIFICAÇÃO (cancelada)")])


if __name__ == "__main__":
    unittest.main()
