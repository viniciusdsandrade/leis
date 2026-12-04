"""Ceará: título digitado à mão, texto tachado, data decidida pelas leis vizinhas e pendências, sem rede."""
import gzip
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ce  # noqa: E402
import comum  # noqa: E402
import releitura  # noqa: E402

FIM = '</div>\n<div class="clr"></div>\n<!-- Item extra fields -->'
EMENTA = ('<div class="itemExtraFields"><h3>Informações adicionais</h3><ul><li><span>.:</span> <span>Dispõe sobre a carreira.</span></li></ul></div>'
          '<div class="itemContentFooter"><span>Lido <b>12</b> vezes</span></div>')


def item(titulo, texto, anexos=""):
    return (f'<h2 class="itemTitle">{titulo} <a class="itemPrintLink" href="#">Imprimir</a></h2>'
            f'<div class="itemFullText">{texto}{FIM}{EMENTA}<ul class="itemAttachments">{anexos}</ul>')


class Titulo(unittest.TestCase):
    def test_numero_letra_e_datas(self):
        for titulo, esperado in (
            ("LEI N.º 13.810, DE 16.08.06 (D.O. DE 18.08.06)", ("13810", "", "2006-08-16", "2006-08-18")),
            ("LEI N. 10.294-A, DE 31/07/79 (D.O. 31/08/79)", ("10294", "A", "1979-07-31", "1979-08-31")),
            ("LEI N.º 10.494, DE 14 DE MAIO DE 1981- D.O. DE 15.05.81", ("10494", "", "1981-05-14", "1981-05-15")),
            ("LEI N.º 17.180, DE 20.03.06.20 (D.O. 20.03.20)", ("17180", "", "2020-03-20", "2020-03-20")),
            ("LEI Nº 14,825, DE 20 DE DEZEMBRO DE 2010 (DO27.12.10)", ("14825", "", "2010-12-20", "2010-12-27")),
            ("LEI N.° 10 354, DE 29/11/79 (D.O.29-11-79)", ("10354", "", "1979-11-29", "1979-11-29")),
            ("LEI º 14.811, DE 06 DE DEZEMBRO DE 2010 (D.O 07.12.10)", ("14811", "", "2010-12-06", "2010-12-07")),
            ("LEI COMPLEMNTAR Nº 91, DE 20 DE DEZEMBRO 2010 (22.12.10)", ("91", "", "2010-12-20", "2010-12-22")),
            ("EMENDA CONSTITUCIONAL N.º 130", ("130", "", "", "")),
            ("LEI N.º 12.000, DE 31.02.92", ("12000", "", "", "")),  # o dia não existe
        ):
            self.assertEqual(ce.ler_titulo(titulo), esperado, titulo)

    def test_tipo(self):
        for titulo, pasta in (("LEI Nº COMPLEMENTAR Nº 26, DE 15.01.01", "leis-complementares"), ("LEI COMPLEMNTAR Nº 91", "leis-complementares"),
                              ("LEI N.º 1, DE 2.1.90", "leis-ordinarias"), ("EMENDA CONSTITUCIONAL Nº 1", "emendas-constitucionais")):
            self.assertEqual(ce.tipo_de(titulo)[0], pasta, titulo)
        self.assertIsNone(ce.tipo_de("LEIS TEMÁTICAS"))


class Pagina(unittest.TestCase):
    def test_tachado_lista_e_aviso_da_casa(self):
        html = item("LEI N.º 1", "<p><strong>O texto desta Lei não substitui o publicado no Diário Oficial.</strong></p><p>Art. 1º Fica criado o cargo.</p>"
                    "<p><del>Art. 2º A despesa corre por conta do Tesouro.</del></p><ol><li>Auxiliar de serviços</li><li>Motorista oficial</li></ol>")
        self.assertEqual(ce.converter(ce.texto_da(html)), "**Art. 1º** Fica criado o cargo.\n\n~~Art. 2º A despesa corre por conta do Tesouro.~~\n\n"
                         "1\\. Auxiliar de serviços\n\n2\\. Motorista oficial")
        self.assertEqual((ce.titulo_da(html), ce.ementa_da(html)), ("LEI N.º 1", "Dispõe sobre a carreira."))

    def test_titulo_malformado(self):
        for bruto, esperado in (("\ufeffLEI Nº 11.211, DE 23.07.86", "LEI Nº 11.211, DE 23.07.86"), ("(*) LEI N.º 10.049, DE 17.09.76", "LEI N.º 10.049, DE 17.09.76"),
                                ("* LEI N. 9.694", "LEI N. 9.694"), ("(LEI N° 13.481, DE 27.05.04 (D.O. DE 04.06.04)", "LEI N° 13.481, DE 27.05.04 (D.O. DE 04.06.04)"),
                                ("LEI N° 19.646 <span>Destaque</span>", "LEI N° 19.646")):
            self.assertEqual(ce.titulo_da(item(bruto, "x")), esperado)
        self.assertEqual(ce.titulo_da("<title>LEI Nº 14.845,DE 28.12.10</title>" + item("", "x")), "LEI Nº 14.845,DE 28.12.10")
        self.assertEqual(ce.titulo_da(item("REVOGADA PELA LEI N.º 13.542", "x"), 4127), "LEI N.º 13.542")
        self.assertEqual(ce.titulo_da(item("10.785, DE 25.04.83", "x"), "8456"), "LEI 10.785, DE 25.04.83")
        self.assertEqual(ce.titulo_da(item("COMPLEMENTAR Nº 365", "x"), 11356), "LEI COMPLEMENTAR Nº 365")

    def test_texto_so_no_pdf(self):
        html = item("LEI Nº 13.729", "", '<li><a title="LEI.pdf" href="/index.php/item/download/1_a">x</a></li>')
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ce, "ARQUIVOS", d), mock.patch.object(ce.pdf_tachado, "estruturado") as estruturado, \
                mock.patch.object(ce.pdf_tachado, "converter", return_value="**VOLTAR**\n\n**O texto desta Lei não substitui o publicado no Diário Oficial**\n\nArt. 1º"):
            for resposta, certo in (((200, b"%PDF-1.4", ""), True), ((200, b"<html>", ""), False)):
                with mock.patch.object(ce.rede, "get", return_value=resposta) as get:
                    if certo:
                        self.assertEqual(ce.texto_do_anexo(6269, html), ("Art. 1º", "https://belt.al.ce.gov.br/index.php/item/download/1_a"))
                        self.assertEqual(ce.texto_do_anexo(6269, html)[0], "Art. 1º")  # a segunda vez sai do cache
                        self.assertEqual(get.call_count, 1)
                    else:
                        with self.assertRaises(releitura.Retida):
                            ce.texto_do_anexo(6163, html)
            self.assertEqual(estruturado.call_args[0][0], os.path.join(d, "6269.pdf"))

    def test_item_que_repete_a_lei_de_outro(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ce, "RAIZ_ESTADUAIS", d):
            pasta = os.path.join(d, "CE", "leis-ordinarias", "1983")
            os.makedirs(pasta)
            with open(os.path.join(pasta, "lei-10785-1983-id8349.md"), "w", encoding="utf-8") as f:
                f.write('---\ntitulo: "LEI Nº 10.785"\ndata: 1983-04-25\n---\n# LEI Nº 10.785\n\n**Art. 1º** Fica concedida a pensão.\n')
            def irmao(id_, data, corpo):
                return ce.item_irmao(id_, "leis-ordinarias", "lei", "10.785", data, corpo)
            self.assertEqual(irmao(8456, "1983-04-25", "Art. 1º - Fica concedida a pensao."), "8349")
            self.assertEqual(irmao(8456, "1983-04-25", "Art. 1º Fica concedida a pensão mensal."), "")  # traz mais que o publicado
            self.assertEqual(irmao(8456, "1984-04-25", "Art. 1º Fica concedida a pensão."), "")
            self.assertEqual(irmao(8349, "1983-04-25", "Art. 1º Fica concedida a pensão."), "")  # é ele mesmo

    def test_pagina_sem_ementa(self):
        html = '<div class="itemFullText"><p>Art. 1º Fica criado.</p></div>\n<div class="clr"></div>\n<div class="itemContentFooter">Lido</div>'
        self.assertEqual(ce.texto_da(html).strip(), "<p>Art. 1º Fica criado.</p>")

    def test_ementa_com_a_lei_inteira(self):
        html = item("LEI N.º 1", "x").replace("Dispõe sobre a carreira.", "O texto desta Lei não substitui o publicado no Diário Oficial. "
                                              "ALTERA A LEI. O GOVERNADOR DO ESTADO DO CEARÁ Faço saber")
        self.assertEqual(ce.ementa_da(html), "ALTERA A LEI.")

    def test_quebra_de_pagina(self):
        self.assertEqual(ce.converter("<p>Art. 1º<span>\f</span>Fica criado o cargo de auxiliar de serviços gerais.</p>"),
                         "**Art. 1º** Fica criado o cargo de auxiliar de serviços gerais.")
        with self.assertRaises(releitura.Retida):
            ce.converter("<p> </p>")


class Datas(unittest.TestCase):
    def ato(self, id_, numero, ato, fecho, diario="", titulo=""):
        return {"id": id_, "pasta": "leis-ordinarias", "numero": numero, "titulo": titulo, "ato": ato, "diario": diario, "fecho": fecho}

    def vizinhas(self, de, *datas):
        return [self.ato(f"v{de + k}", str(de + k), d, d) for k, d in enumerate(datas)]

    def data(self, ato, vizinhas=()):
        return ce.decidir([ato, *vizinhas])[ato["id"]]

    def test_so_uma_ou_as_duas_iguais(self):
        self.assertEqual(self.data(self.ato("1", "10", "2001-01-02", "")), "2001-01-02")
        self.assertEqual(self.data(self.ato("1", "10", "", "2001-01-03", "2001-01-02")), "2001-01-03")
        self.assertEqual(self.data(self.ato("1", "10", "", "")), "")

    def test_a_que_cabe_entre_as_vizinhas(self):
        antes, depois = self.vizinhas(8, "1998-07-10", "1998-07-13"), self.vizinhas(11, "1998-07-15", "1998-07-15")
        self.assertEqual(self.data(self.ato("1", "10", "1989-07-14", "1998-07-14", "1989-07-17"), antes + depois), "1998-07-14")
        self.assertEqual(self.data(self.ato("1", "10", "1998-07-14", "1989-07-14", "1989-07-17"), antes + depois), "1998-07-14")

    def test_a_que_antecede_a_publicacao(self):
        self.assertEqual(self.data(self.ato("1", "10", "2016-05-16", "2014-05-16", "2014-06-04")), "2014-05-16")
        # a republicação é de meses depois: não prova o fecho
        self.assertEqual(self.data(self.ato("1", "10", "2012-12-21", "2013-01-21", "2013-02-05", "(Republicado por Incorreção)")), "2012-12-21")

    def test_sem_prova_fica_a_do_titulo(self):
        self.assertEqual(self.data(self.ato("1", "10", "2001-01-02", "2001-01-03")), "2001-01-02")

    def test_fecho(self):
        self.assertEqual(ce.data_do_fecho("**PALÁCIO DA ABOLIÇÃO,** em Fortaleza, aos 14 de maio de 1981.\n\nAutoria: x"), "1981-05-14")
        self.assertEqual(ce.data_do_fecho("PAÇO DA ASSEMBLEIA LEGISLATIVA, em Fortaleza, aos 1º dias do mês de março de 2.002."), "2002-03-01")
        self.assertEqual(ce.data_do_fecho("Publicada em 14 de maio de 1981."), "")


class Pendencias(unittest.TestCase):
    def estado(self, texto, anexos="", id_="1"):
        html = item("LEI N.º 1", texto, anexos)
        return ce.pendencias(id_, html, ce.texto_da(html))

    def test_anexo_ligado_e_anexado(self):
        pdf = "https://www2.al.ce.gov.br/legislativo/legislacao5/leis2023/18500_anexo.pdf"
        self.assertEqual(self.estado(f'<p>Art. 1º <a href="{pdf}">Anexo Único</a></p>'),
                         {"estado": "anexo_em_arquivo_sem_transcricao", "anexos": [{"nome": "Anexo Único", "url": pdf}]})
        self.assertEqual(self.estado("<p>Art. 1º</p>", '<li><a title="ANEXO I.pdf" href="/index.php/item/download/1_a">x</a></li>')["anexos"],
                         [{"nome": "ANEXO I.pdf", "url": "https://belt.al.ce.gov.br/index.php/item/download/1_a"}])

    def test_o_pdf_do_proprio_texto_nao_e_pendencia(self):
        self.assertEqual(self.estado("<p>Art. 1º</p>", '<li><a title="LEI 1.pdf" href="/index.php/item/download/1_a">x</a></li>'), {})

    def test_pagina_sem_texto(self):
        anexo = '<li><a title="LEI 1.pdf" href="/index.php/item/download/1_a">x</a></li>'
        self.assertEqual(self.estado(" ", anexo)["estado"], "pagina_em_imagem_sem_transcricao")
        self.assertEqual(self.estado("<p>A LEI ESTÁ COMO IMAGEM</p>", anexo, "9648")["estado"], "pagina_em_imagem_sem_transcricao")
        self.assertEqual(self.estado(" ", anexo, "6269"), {})  # o texto do PDF está no arquivo

    def test_imagens(self):
        self.assertEqual(self.estado('<p>Art. 1º <img src="/legislativo/legislacao5/leis77/10091_arquivos/image001.gif"></p>'), {})  # fio do Word
        self.assertEqual(self.estado('<p><img src="/legislativo/legislacao5/leis77/10091_arquivos/image002.gif"><img src="file:///C:/a.gif"></p>'),
                         {"estado": "conteudo_visual_sem_transcricao", "imagens": [
                             "https://belt.al.ce.gov.br/legislativo/legislacao5/leis77/10091_arquivos/image002.gif",
                             "imagem que a página não publica (endereço no computador de quem a fez)"]})


class Releitura(unittest.TestCase):
    def test_reler(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ce, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")), \
                mock.patch.object(comum, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")), \
                mock.patch.object(ce, "RESPOSTAS", os.path.join(d, "respostas")), mock.patch.object(ce, "PENDENTES", os.path.join(d, "p.jsonl")), \
                mock.patch.object(ce.releitura, "registrar") as registrar:
            os.makedirs(os.path.join(d, "respostas"))
            velho = os.path.join(d, "estaduais", "CE", "leis-ordinarias", "sem-ano", "lei-sn-sem-ano-id7.md")
            os.makedirs(os.path.dirname(velho))
            with open(velho, "w", encoding="utf-8") as f:
                f.write('---\ntitulo: "LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)"\nuf: "CE"\ntipo: "Lei Ordinária"\nnumero: ""\ndata: ""\n'
                        'ementa: "Dispõe sobre a carreira."\nversao_texto: "x"\nfonte: "y"\nbaixado_em: 2026-10-13\n---\n'
                        '# LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)\n\nArt. 1º Fica criado.\n\nLido **12** vezes Última modificação\n\nTweet\n')
            html = item("LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)", "<p>Art. 1º Fica criado.</p><p><del>Art. 2º Revogado o artigo anterior.</del></p>")
            with gzip.open(os.path.join(d, "respostas", "7.html.gz"), "wb") as f:
                f.write(html.encode())
            ce.reler(aplicar=True)
            novo = os.path.join(d, "estaduais", "CE", "leis-ordinarias", "2010", "lei-14748-2010-id7.md")
            self.assertFalse(os.path.exists(velho))
            with open(novo, encoding="utf-8") as f:
                texto = f.read()
            self.assertIn('numero: "14.748"\ndata: 2010-07-26\n', texto)
            self.assertTrue(texto.endswith("\n\n**Art. 1º** Fica criado.\n\n~~Art. 2º Revogado o artigo anterior.~~\n"), texto)
            self.assertEqual(registrar.call_args[0][0], [])

    def test_rodape_sai_do_texto_que_nao_muda(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ce, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")), \
                mock.patch.object(comum, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")), \
                mock.patch.object(ce, "RESPOSTAS", os.path.join(d, "respostas")), mock.patch.object(ce, "PENDENTES", os.path.join(d, "p.jsonl")), \
                mock.patch.object(ce.releitura, "registrar"):
            os.makedirs(os.path.join(d, "respostas"))
            velho = os.path.join(d, "estaduais", "CE", "leis-ordinarias", "sem-ano", "lei-sn-sem-ano-id7.md")
            os.makedirs(os.path.dirname(velho))
            with open(velho, "w", encoding="utf-8") as f:
                f.write('---\ntitulo: "LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)"\nuf: "CE"\ntipo: "Lei Ordinária"\nnumero: ""\ndata: ""\n'
                        'ementa: "Dispõe sobre a carreira."\nversao_texto: "x"\nfonte: "y"\nbaixado_em: 2026-10-13\n---\n'
                        '# LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)\n\nArt. 1º Fica criada a carreira de analista do Poder Executivo.\n')
            with gzip.open(os.path.join(d, "respostas", "7.html.gz"), "wb") as f:
                f.write(item("LEI 14.748, DE 26.07.10 (D.O. DE 02.08.10)", "<p>Art. 1º Fica criada a carreira de analista do Poder Executivo.</p>").encode())
            ce.reler(aplicar=True)
            novo = os.path.join(d, "estaduais", "CE", "leis-ordinarias", "2010", "lei-14748-2010-id7.md")
            with open(novo, encoding="utf-8") as f:
                limpo = f.read()
            with open(novo, "a", encoding="utf-8") as f:
                f.write("\nLido **12** vezes\n\nTweet\n")
            ce.reler(aplicar=True)  # o texto é o mesmo da página: só o rodapé do site sai
            with open(novo, encoding="utf-8") as f:
                self.assertEqual(f.read(), limpo)

    def test_pagina_do_cache_sem_rede(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ce, "RESPOSTAS", d), mock.patch.object(ce, "rede", None):
            with gzip.open(os.path.join(d, "7.html.gz"), "wb") as f:
                f.write("<p>ação</p>".encode())
            open(os.path.join(d, "8.404"), "w").close()
            self.assertEqual((ce.pagina(7), ce.pagina(8)), ((200, "<p>ação</p>"), (404, "")))


if __name__ == "__main__":
    unittest.main()
