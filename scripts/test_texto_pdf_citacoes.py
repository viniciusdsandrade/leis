"""Citação de outra norma quebrada na linha do PDF não pode abrir parágrafo novo."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import texto_pdf_para_md


class CitacaoQuebradaNaLinha(unittest.TestCase):
    def test_citacao_apos_preposicao_continua_a_frase(self):
        corpo = texto_pdf_para_md("Art. 6º O Conselho deve ser composto, nos termos da\n"
                                  "Lei nº 16.301, de 13 de outubro de 2022, de 24 conselheiros.\n")
        self.assertEqual(corpo.count("\n\n"), 0)
        self.assertIn("nos termos da Lei nº 16.301", corpo)

    def test_lista_de_leis_com_artigo_no_fim_da_linha(self):
        corpo = texto_pdf_para_md("Art. 1º Ficam revogadas a Lei nº 10.266, de 1999; a\n"
                                  "Lei nº 10.525, de 2000; a Lei nº 10.764, de 2001.\n")
        self.assertNotIn("\n\n", corpo.strip())

    def test_epigrafe_depois_de_ponto_final_abre_bloco(self):
        corpo = texto_pdf_para_md("Art. 2º Esta Lei entra em vigor.\nLEI Nº 5, DE 1 DE JANEIRO DE 2000\nArt. 1º Texto.\n")
        self.assertEqual(corpo.strip().count("\n\n"), 2)

    def test_ementa_em_maiusculas_que_termina_em_conectivo_continua(self):
        corpo = texto_pdf_para_md("REVOGA O ITEM 6 DO INCISO XIV DO ART. 27 DA\n"
                                  "LEI Nº 6.031, DE 28 DE DEZEMBRO DE 1988, QUE DISPÕE SOBRE O USO DO SOLO.\n")
        self.assertEqual(corpo.strip().count("\n\n"), 0)

    def test_letra_isolada_em_maiuscula_nao_e_conectivo(self):
        corpo = texto_pdf_para_md("ANEXO A\nANEXO B\n")
        self.assertEqual(corpo.strip().count("\n\n"), 1)

    def test_inciso_terminado_em_e_ainda_abre_novo_bloco(self):
        corpo = texto_pdf_para_md("Art. 3º Compete:\nI - fiscalizar; e\nII - julgar.\n")
        self.assertIn("\n\n", corpo.strip())
        self.assertEqual(corpo.strip().count("\n\n"), 2)


class CabecalhosERodapesBorda(unittest.TestCase):
    def test_cabecalho_repetido_no_topo_e_removido(self):
        corpo = texto_pdf_para_md("CÂMARA MUNICIPAL DE CAMPINAS\nArt. 1º Texto.\n\f"
                                  "CÂMARA MUNICIPAL DE CAMPINAS\nArt. 2º Mais texto.\n")
        self.assertNotIn("CÂMARA MUNICIPAL", corpo)
        self.assertIn("**Art. 1º** Texto.", corpo)
        self.assertIn("**Art. 2º** Mais texto.", corpo)

    def test_epigrafe_repetida_em_republicacao_preserva_primeira_ocorrencia(self):
        corpo = texto_pdf_para_md("LEI Nº 10.680, DE 13 DE NOVEMBRO DE 2000\nArt. 1º A.\n\f"
                                  "LEI Nº 10.680, DE 13 DE NOVEMBRO DE 2000\nArt. 1º A alterado.\n")
        self.assertEqual(corpo.count("LEI Nº 10.680"), 1)
        self.assertIn("**Art. 1º** A.", corpo)
        self.assertIn("**Art. 1º** A alterado.", corpo)

    def test_linha_repetida_no_meio_da_pagina_nao_e_removida(self):
        linhas = [f"Linha {i}" for i in range(12)] + ["Dotação orçamentária 01.02.03"] + [f"Linha {i}" for i in range(12, 24)]
        texto_pag = "\n".join(linhas)
        corpo = texto_pdf_para_md(f"{texto_pag}\n\f{texto_pag}\n")
        self.assertEqual(corpo.count("Dotação orçamentária 01.02.03"), 2)

    def test_timbre_de_duas_linhas_e_rodape_com_contador_de_pagina_saem(self):
        pagina = ("{n}\nCÂMARA MUNICIPAL DE MANAUS\nDIRETORIA LEGISLATIVA\nArt. {n}º Texto do artigo {n}.\n"
                  "Rua Padre Agostinho, 850 – São Raimundo\nPágina {n} de 3\n")
        corpo = texto_pdf_para_md("\f".join(pagina.format(n=n) for n in (1, 2, 3)))
        for sobra in ("CÂMARA MUNICIPAL", "DIRETORIA LEGISLATIVA", "Rua Padre Agostinho"):
            self.assertNotIn(sobra, corpo)
        self.assertEqual([corpo.count(f"Texto do artigo {n}.") for n in (1, 2, 3)], [1, 1, 1])


class LinhaRepetidaQueECorpo(unittest.TestCase):
    """A linha que se repete na borda de mais da metade das páginas só é cabeçalho ou rodapé quando está colada à ponta
    da página. Os casos vêm de leis de Porto Alegre e de Manaus em que a regra antiga tirava texto do ato."""

    def test_reticencias_e_fecho_nr_da_lei_que_altera_ficam(self):
        # Lei Complementar 922/2021 de Porto Alegre: a linha só de pontos fecha a página 1 e abre a 2 e a 3
        pontos = "." * 110
        texto = "\f".join([
            "LEI COMPLEMENTAR Nº 922, DE 29 DE NOVEMBRO DE 2021.\nAltera a Lei Complementar nº 7, de 1973.\n"
            "Art. 1º Fica alterado o art. 3º, conforme segue:\n“Art. 3º " + pontos + "\nb) texto novo da alínea.” (NR)\n"
            "Art. 2º Fica alterado o § 5º do art. 20, conforme segue:\n“Art. 20. " + pontos + "\n" + pontos + "\n",
            pontos + "\n§ 5º Texto novo do parágrafo.” (NR)\nArt. 3º Fica incluído o § 3º no art. 21, conforme segue:\n"
            "“Art. 21. " + pontos + "\n" + pontos + "\n",
            pontos + "\n§ 3º Texto novo do parágrafo terceiro.” (NR)\nArt. 4º Esta Lei Complementar entra em vigor na data "
            "de sua publicação.\nPREFEITURA MUNICIPAL DE PORTO ALEGRE, 29 de novembro de 2021.\n",
        ])
        corpo = texto_pdf_para_md(texto)
        self.assertEqual(corpo.count(pontos), 7)
        self.assertEqual(corpo.count("(NR)"), 3)

    def test_frase_repetida_perto_do_pe_fica(self):
        # "alterações posteriores, conforme segue:" é a penúltima linha de duas das três páginas
        paginas = []
        for n in (1, 2, 3):
            paginas.append(f"Art. {n}º Fica alterado o art. {n}0 da Lei Complementar nº 7, de 1973, e\n"
                           "alterações posteriores, conforme segue:\n" + (f"“Art. {n}0. Texto novo do artigo {n}0.”\n" if n < 3
                                                                           else "“Art. 30. Texto.”\nMais uma linha.\n"))
        corpo = texto_pdf_para_md("\f".join(paginas))
        self.assertEqual(corpo.count("alterações posteriores, conforme segue:"), 3)

    def test_ementa_do_ato_que_vem_duas_vezes_no_pdf_fica(self):
        # Lei 2.612/2020 de Manaus: a página 1 traz o texto compilado e a 2, o fac-símile do diário; a primeira linha da
        # ementa é a quinta linha das duas
        texto = ("CÂMARA MUNICIPAL DE MANAUS\nDIRETORIA LEGISLATIVA\nLEI N. 2.612, DE 05 DE JUNHO DE 2020\n"
                 "(DOM 05.06.2020 – N. 4856, ANO XXI)\nDISPÕE sobre a obrigatoriedade de\nsupermercados fornecerem álcool.\n"
                 "Art. 1.º Os supermercados fornecerão álcool em gel.\n\f"
                 "Manaus, sexta-feira, 05 de junho de 2020. Ano XXI, Edição 4856\nPoder Executivo\n"
                 "LEI Nº 2.612, DE 05 DE JUNHO DE 2020\nFAÇO SABER que o Poder Legislativo decretou\n"
                 "DISPÕE sobre a obrigatoriedade de\nsupermercados fornecerem álcool líquido.\n")
        corpo = texto_pdf_para_md(texto)
        self.assertEqual(corpo.count("DISPÕE sobre a obrigatoriedade de"), 2)

    def test_inciso_no_topo_de_uma_pagina_e_no_meio_de_outra_fica(self):
        meio = [f"Linha {i} do fac-símile." for i in range(3)] + ["I – Batalhão de Policiamento Ambiental;"]
        texto = ("LEI N. 1, DE 2 DE JANEIRO DE 2020\nArt. 1º São órgãos:\n\f"
                 "I – Batalhão de Policiamento Ambiental;\nII – Centro de Controle de Zoonoses.\n\f" + "\n".join(meio) + "\n")
        corpo = texto_pdf_para_md(texto)
        self.assertEqual(corpo.count("I – Batalhão de Policiamento Ambiental;"), 2)

    def test_local_e_data_no_pe_de_duas_paginas_fica_com_as_assinaturas(self):
        # Lei 2.650/2020 de Manaus: o fecho é a última linha do texto compilado e do fac-símile
        texto = ("CÂMARA MUNICIPAL DE MANAUS\nLEI N. 2.650, DE 10 DE AGOSTO DE 2020\nArt. 5.° Esta Lei entra em vigor na data "
                 "da sua publicação.\nManaus, 10 de agosto de 2020.\nARTHUR VIRGÍLIO NETO\nPrefeito de Manaus\n\f"
                 "CÂMARA MUNICIPAL DE MANAUS\nEste texto não substitui o publicado no DOM.\n\f"
                 "Poder Executivo\nLEI Nº 2.650, DE 10 DE AGOSTO DE 2020\nArt. 5.° Esta Lei entra em vigor.\n"
                 "Manaus, 10 de agosto de 2020.\nARTHUR VIRGÍLIO NETO\nPrefeito de Manaus\n")
        corpo = texto_pdf_para_md(texto)
        for linha in ("Manaus, 10 de agosto de 2020.", "ARTHUR VIRGÍLIO NETO", "Prefeito de Manaus"):
            self.assertEqual(corpo.count(linha), 2, linha)
        self.assertNotIn("CÂMARA MUNICIPAL", corpo)

    def test_ementa_abaixo_da_epigrafe_repetida_fica(self):
        pagina = "LEI Nº 10.680, DE 13 DE NOVEMBRO DE 2000\nDenomina Praça da Paz o logradouro que especifica.\nArt. 1º {}.\n"
        corpo = texto_pdf_para_md(pagina.format("A") + "\f" + pagina.format("B"))
        self.assertEqual(corpo.count("LEI Nº 10.680"), 1)
        self.assertEqual(corpo.count("Denomina Praça da Paz"), 2)

    def test_rodape_sai_tambem_da_pagina_que_traz_o_fecho(self):
        # Decreto Legislativo 1.128/1998 de Campinas: o endereço da Câmara fecha as duas páginas; na primeira, abaixo
        # do local e data e do número da página
        rodape = "Avenida da Saudade, nº 1.004 – Ponte Preta – Campinas – SP"
        texto = ("CÂMARA MUNICIPAL DE CAMPINAS\nDECRETO LEGISLATIVO Nº 1.128, DE 24 DE AGOSTO DE 1998\n"
                 "Artigo 5º Este Decreto Legislativo entra em vigor na data de sua publicação.\n"
                 f"Campinas, 24 de agosto de 1998\n1\n{rodape}\n\f"
                 f"CÂMARA MUNICIPAL DE CAMPINAS\nFrancisco Sellin\nPresidente\n2\n{rodape}\n")
        corpo = texto_pdf_para_md(texto)
        self.assertNotIn("Avenida da Saudade", corpo)
        self.assertIn("Campinas, 24 de agosto de 1998", corpo)
        self.assertIn("Francisco Sellin", corpo)

    def test_carimbo_no_pe_de_toda_pagina_sai(self):
        # Decreto 10.600/1991 de Campinas: o carimbo fecha as três páginas, e duas trazem uma data perto do pé
        texto = ("DECRETO Nº 10.600 DE 31 DE OUTUBRO DE 1991\nArtigo 1º Texto.\nNUMERO DE TOQUES: 2675\n\f"
                 "Artigo 9º Este Decreto entra em vigor.\nCampinas, 31 de outubro de 1991\nNUMERO DE TOQUES: 2675\n\f"
                 "JACÓ BITTAR\nPrefeito Municipal\nGabinete do Prefeito, em 31 de outubro de 1991.\n"
                 "NUMERO DE TOQUES: 2675\n")
        corpo = texto_pdf_para_md(texto)
        self.assertNotIn("TOQUES", corpo)
        self.assertIn("Campinas, 31 de outubro de 1991", corpo)

    def test_carimbo_abaixo_de_assinaturas_que_nao_se_repetem_sai(self):
        # Decreto 7.124/1982 de Campinas: as duas páginas trazem uma data perto do pé, e o carimbo fecha as duas,
        # abaixo de assinaturas diferentes
        texto = ("DECRETO Nº 7.124, DE 10 DE MAIO DE 1982\nArtigo 1º Texto.\nCampinas, 10 de maio de 1982\n"
                 "DR. FRANCISCO AMARAL\nPrefeito Municipal\nNUMERO DE TOQUES: 1682\n\f"
                 "DR. CARLOS SOARES JÚNIOR\nSecretário dos Negócios Jurídicos\n"
                 "Departamento de Expediente do Gabinete do Prefeito, em 10 de maio de 1982.\n"
                 "DR. RUY DE ALMEIDA BARBOSA\nSecretário-Chefe do Gabinete do Prefeito\nNUMERO DE TOQUES: 1682\n")
        corpo = texto_pdf_para_md(texto)
        self.assertNotIn("TOQUES", corpo)
        for fica in ("Campinas, 10 de maio de 1982", "DR. FRANCISCO AMARAL", "Prefeito Municipal",
                     "DR. RUY DE ALMEIDA BARBOSA", "Secretário-Chefe do Gabinete do Prefeito"):
            self.assertIn(fica, corpo)

    def test_data_sem_ponto_no_pe_nao_deixa_o_bloco_subir(self):
        # o ato duas vezes no PDF, com o fecho sem ponto final: a linha acima dele também se repete, e fica
        ato = ("LEI Nº 2.650, DE 10 DE AGOSTO DE 2020\nArt. 1º Texto do artigo.\n"
               "revogadas as disposições em contrário.\nManaus, 10 de agosto de 2020\nDAVID ALMEIDA\n"
               "Prefeito de Manaus\n")
        corpo = texto_pdf_para_md(ato + "\f" + ato + "\fANEXO ÚNICO\nTabela de valores\n")
        self.assertEqual(corpo.count("revogadas as disposições em contrário."), 2)
        self.assertEqual(corpo.count("DAVID ALMEIDA"), 2)
        self.assertEqual(corpo.count("Manaus, 10 de agosto de 2020"), 2)

    def test_linha_do_timbre_com_o_contador_de_pagina_nao_interrompe_o_bloco(self):
        # Lei 10.845/2001 de Campinas: a primeira linha de cada página traz o contador, e a nota vem abaixo dela
        nota = "Publicada no Diário Oficial do Município de Campinas em 25/05/2001"
        texto = (f"CÂMARA MUNICIPAL DE CAMPINAS 1/2\n{nota}\nLEI Nº 10.845, DE 24 DE MAIO DE 2001.\nArt. 1º Texto.\n\f"
                 f"CÂMARA MUNICIPAL DE CAMPINAS 2/2\n{nota}\nArt. 7º Mais texto.\n")
        corpo = texto_pdf_para_md(texto)
        self.assertNotIn("Publicada no Diário Oficial", corpo)
        self.assertEqual(corpo.count("CÂMARA MUNICIPAL DE CAMPINAS"), 2)
        from comum import CONTADOR_NA_PONTA
        for linha, resto in (("CÂMARA MUNICIPAL DE CAMPINAS 1/2", "CÂMARA MUNICIPAL DE CAMPINAS"),
                             ("ESTADO DO RIO GRANDE DO NORTE 2", "ESTADO DO RIO GRANDE DO NORTE"),
                             ("Diário Oficial Página 3 de 10", "Diário Oficial")):
            self.assertEqual(CONTADOR_NA_PONTA.sub("", linha), resto)
        for linha in ("Manaus, 15 de julho de 2020.", "Lei 8.666", "FGS-1 2.345,00", "12"):
            self.assertIsNone(CONTADOR_NA_PONTA.search(linha), linha)

    def test_cabecalho_do_diario_com_dia_da_semana_nao_e_fecho(self):
        from comum import LOCAL_E_DATA
        for fecho in ("Manaus, 10 de agosto de 2020.", "PREFEITURA MUNICIPAL DE PORTO ALEGRE, 29 de novembro de 2021.",
                      "Palácio Felipe Camarão, em Natal, 20 de janeiro de 2017.", "CAMPINAS, 3 DE MAIO DE 1999"):
            self.assertTrue(LOCAL_E_DATA.fullmatch(fecho), fecho)
        for outra in ("Manaus, segunda-feira, 10 de agosto de 2020", "LEI Nº 10.680, DE 13 DE NOVEMBRO DE 2000",
                      "Lei Complementar nº 7, de 7 de dezembro de 1973,", "Esta Lei entra em vigor em 1º de janeiro de 2025."):
            self.assertFalse(LOCAL_E_DATA.fullmatch(outra), outra)

    def test_posicoes_do_bloco_colado_a_ponta(self):
        from comum import cabecalhos_e_rodapes
        paginas = [["", "TIMBRE", "2", "SUBTIMBRE", "Corpo da página 1.", "SUBTIMBRE", "Rodapé", ""],
                   ["TIMBRE", "__________", "SUBTIMBRE", "Corpo da página 2.", "Rodapé", "Página 2 de 2"]]
        # o "SUBTIMBRE" depois do corpo da página 1 não está colado a nenhuma ponta
        self.assertEqual(cabecalhos_e_rodapes(paginas), {(0, 1), (0, 3), (0, 6), (1, 0), (1, 2), (1, 4)})
        self.assertEqual(cabecalhos_e_rodapes(paginas[:1]), set())


class RotacaoDasPaginas(unittest.TestCase):
    """Scanner em paisagem grava a página com /Rotate 90: o OCR tem que ler a página girada como o leitor a vê."""
    PDF = (b"%%PDF-1.4\n1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n"
           b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n"
           b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] %s >> endobj\n"
           b"trailer << /Root 1 0 R >>\n%%%%EOF\n")

    def test_pdfinfo_informa_a_rotacao_de_cada_pagina(self):
        import os
        import shutil
        import tempfile
        from comum import rotacao_das_paginas
        if not shutil.which("pdfinfo"):
            self.skipTest("pdfinfo ausente")
        with tempfile.TemporaryDirectory() as tmp:
            for rotate, esperado in ((b"/Rotate 90", [90]), (b"", [0])):
                pdf = os.path.join(tmp, "a.pdf")
                with open(pdf, "wb") as f:
                    f.write(self.PDF % rotate)
                self.assertEqual(rotacao_das_paginas(pdf), esperado)


class ColunasDaPagina(unittest.TestCase):
    """Páginas de livro digitalizadas em dupla: duas colunas de texto separadas por uma calha, com ou sem sombra."""

    @staticmethod
    def pagina(largura=400, altura=600, colunas=((20, 180), (220, 380)), calha_cinza=255, cabecalho=None):
        """PGM sintético: linhas de texto são faixas de 4 px alternando tinta e papel, com letras simuladas por
        pixels alternados; `cabecalho` = (y0, y1) de uma faixa que atravessa a página inteira."""
        pixels = bytearray(b"\xff" * (largura * altura))
        for y in range(altura):
            for x0, x1 in colunas:
                if 40 <= y < altura - 40 and (y // 4) % 2 == 0:
                    for x in range(x0, x1):
                        pixels[y * largura + x] = 0 if (x // 3) % 2 == 0 else 255
            if cabecalho and cabecalho[0] <= y < cabecalho[1] and (y // 2) % 2 == 0:
                for x in range(10, largura - 10):
                    pixels[y * largura + x] = 0
        if calha_cinza != 255:
            for y in range(altura):
                for x in range(colunas[0][1] + 5, colunas[1][0] - 5):
                    pixels[y * largura + x] = calha_cinza
        return b"P5\n# teste\n%d %d\n255\n" % (largura, altura) + bytes(pixels)

    def test_le_pgm_binario(self):
        from comum import ler_pgm
        largura, altura, pixels = ler_pgm(self.pagina(largura=40, altura=30, colunas=((2, 18), (22, 38))))
        self.assertEqual((largura, altura, len(pixels)), (40, 30, 1200))

    def test_duas_colunas_com_calha_clara(self):
        from comum import detectar_colunas
        layout = detectar_colunas(self.pagina())
        self.assertIsNotNone(layout)
        x0, x1 = layout["calha"]
        self.assertTrue(175 <= x0 <= 185 and 215 <= x1 <= 225, layout)
        self.assertEqual((layout["topo"], layout["base"]), (0, 600))

    def test_sombra_da_encadernacao_na_calha_nao_atrapalha(self):
        from comum import detectar_colunas
        layout = detectar_colunas(self.pagina(calha_cinza=40))
        self.assertIsNotNone(layout)
        self.assertTrue(175 <= layout["calha"][0] <= 190 and 210 <= layout["calha"][1] <= 225, layout)

    def test_cabecalho_que_atravessa_as_colunas_fica_fora(self):
        from comum import detectar_colunas
        layout = detectar_colunas(self.pagina(cabecalho=(12, 28)))
        self.assertIsNotNone(layout)
        self.assertTrue(28 <= layout["topo"] <= 40, layout)

    def test_numero_de_pagina_na_borda_da_coluna_sai(self):
        from comum import sem_numero_de_pagina_nas_bordas
        self.assertEqual(sem_numero_de_pagina_nas_bordas("— 43 —\nArt. 1.° — Texto.\nCampinas, 1909.\n- 44 -\n"), "Art. 1.° — Texto.\nCampinas, 1909.")
        # no meio do texto a linha fica: pode ser dispositivo ou valor
        self.assertEqual(sem_numero_de_pagina_nas_bordas("Art. 1.° — Texto.\n- 44 -\nArt. 2.° — Mais."), "Art. 1.° — Texto.\n- 44 -\nArt. 2.° — Mais.")

    def test_uma_coluna_so_e_texto_atravessando_o_meio_nao_sao_colunas(self):
        from comum import detectar_colunas
        self.assertIsNone(detectar_colunas(self.pagina(colunas=((20, 380),))))
        # metade das linhas atravessa a calha: não é layout de duas colunas
        self.assertIsNone(detectar_colunas(self.pagina(cabecalho=(100, 400))))
        # texto só de um lado
        self.assertIsNone(detectar_colunas(self.pagina(colunas=((20, 180),))))


class FraseQueAtravessaAPagina(unittest.TestCase):
    def md(self, antes, depois):
        return texto_pdf_para_md(f"Art. 1º Fica criado o cargo.\n\n{antes}\n\n1\n\f\n\n{depois}\n\nArt. 3º Vigência.\n")

    def test_continua_a_frase(self):
        self.assertIn("os cargos de professor e de diretor,", self.md("Art. 2º São extintos os cargos de", "professor e de diretor, na forma da lei."))

    def test_paragrafo_e_alinea_novos(self):
        self.assertIn("\n\nEsta regra", self.md("Art. 2º São extintos os cargos.", "Esta regra vale para todos."))
        self.assertIn("\n\na) professor", self.md("Art. 2º São extintos os cargos de", "a) professor;").replace("**", ""))


if __name__ == "__main__":
    unittest.main()
