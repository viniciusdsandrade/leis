"""Testes de scripts/estados/spl_agape.py (Assembleias do ES e de SE), sem rede."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spl_agape as spl  # noqa: E402

BRASAO = "480164abb70d2106aa105e34957d8e42d19c3eee97db55a91fae86ab1f0b3c97"
URL = "https://www3.al.es.gov.br/Arquivo/Documents/legislacao/html/LEI10.html"
LEI = {"cod": "7", "tipo": "3", "titulo": "Lei Ordinária n° 1.234/1990", "numero": "1234", "ano": "1990",
       "data": "05/03/1990", "situacao": "Em Vigor", "ementa": "Dispõe."}


def cartao(cod, titulo, ementa, situacao="Em Vigor", maiusculas=True):
    return f"""<div class="kt-widget5__section border-bottom">
      <a href="norma.aspx?id={cod}&amp;tipo=3" class="kt-widget5__title">{titulo}</a>
      <a class="kt-widget5__desc">{ementa.upper() if maiusculas else ementa}</a>
      <button onclick="EscutarTexto('{ementa}')"></button>
      <span>Data:</span> <span class="x">05/03/1990</span> <span>Situação:</span> <span class="x">{situacao}</span>
      <div class="no-print btns-action-consulta"></div></div>"""


def pagina(cartoes, proxima=False):
    return ('<input type="hidden" name="__VIEWSTATE" id="__VIEWSTATE" value="a&amp;b" />' + "".join(cartoes)
            + '<a id="ContentPlaceHolder1_lbNext" class="x"' + (' href="javascript:p()"' if proxima else "") + ">Próxima</a>")


def documento(corpo, estilo=""):
    return f"<html><head><title>t</title><style>{estilo}</style></head><body>{corpo}</body></html>"


TEXTO = ("<p>LEI Nº 1.234, DE 5 DE MARÇO DE 1990</p><p>Institui a Semana da Leitura nas escolas públicas.</p>"
         "<p>Art. 1º Fica instituída a Semana da Leitura.</p>")


class TestListagem(unittest.TestCase):
    def test_aspas_e_virgulas_da_ementa_nao_deslocam_os_campos(self):
        item, = spl.cartoes(cartao("83", "Emenda n° 06/1990", "Altera o &quot;caput&quot; do art. 62, da Lei nº 10", "Revogada"), "2")
        self.assertEqual(item, {"cod": "83", "tipo": "2", "titulo": "Emenda n° 06/1990", "numero": "6", "ano": "1990",
                                "data": "05/03/1990", "situacao": "Revogada",
                                "ementa": 'Altera o "caput" do art. 62, da Lei nº 10'})

    def test_descricao_que_difere_da_falada_prevalece(self):
        html = cartao("83", "Lei n° 1.234-A/1990", "Dispõe sobre x.", maiusculas=False).replace("EscutarTexto('Disp", "EscutarTexto('Op")
        item, = spl.cartoes(html, "3")
        self.assertEqual((item["numero"], item["ementa"]), ("1234-A", "Dispõe sobre x."))

    def test_norma_fora_dos_cartoes_acusa_mudanca_de_leiaute(self):
        with self.assertRaises(spl.ListagemIncompleta):
            spl.cartoes(cartao("1", "Lei n° 1/1990", "x") + '<a href="norma.aspx?id=2">outra</a>', "3")

    def fonte(self, paginas):
        f = spl.Fonte("ES", rps=1000)
        f.pedidos, fila = [], list(paginas)
        f.abrir = lambda navegador, url, campos=None: (f.pedidos.append(campos), fila.pop(0))[1]
        return f

    def lote(self, de, quantos, proxima):
        return pagina([cartao(str(i), f"Lei n° {i}/1990", "x") for i in range(de, de + quantos)], proxima)

    def test_percorre_as_paginas_ate_a_ultima(self):
        f = self.fonte([self.lote(1, 10, True), self.lote(1, 100, True), self.lote(101, 100, True), self.lote(201, 3, False)])
        self.assertEqual(len(f.listar_ano("3", "1990")), 203)
        self.assertEqual(f.pedidos[1]["__VIEWSTATE"], "a&b")
        self.assertEqual(f.pedidos[-1]["__EVENTTARGET"], "ctl00$ContentPlaceHolder1$lbNext")

    def test_pagina_incompleta_no_meio_e_ano_vazio_sao_listagem_incompleta(self):
        for paginas in ([self.lote(1, 10, True), self.lote(1, 99, True)], [pagina([])],
                        [self.lote(1, 10, True), self.lote(1, 100, True), self.lote(1, 100, False)]):
            with self.assertRaises(spl.ListagemIncompleta):
                self.fonte(paginas).listar_ano("3", "1990")

    def test_especies_com_total_e_anos(self):
        html = ("<div class='card'><div>Lei Ordinária (12.975)</div><div class='card-body'>"
                "<a href='consulta-legislacao.aspx?tipo=3&ano=1990'>1990</a><a href='consulta-legislacao.aspx?tipo=3&ano=1991'>1991</a></div>")
        self.assertEqual(spl.ler_especies(html), {"3": (12975, ["1991", "1990"])})
        with self.assertRaises(spl.ListagemIncompleta):
            spl.ler_especies("<html></html>")


class TestTexto(unittest.TestCase):
    def converter(self, html, sha=BRASAO):
        return spl.converter(html, URL, lambda endereco: sha)

    def retida(self, html, trecho, sha=BRASAO):
        with self.assertRaises(spl.Retida) as e:
            self.converter(html, sha)
        self.assertIn(trecho, str(e.exception))

    def test_timbre_e_ementa_em_tabela_de_leiaute_viram_paragrafos(self):
        html = documento("<table><tr><td><img src=brasao.png></td><td><p><b>Estado de Sergipe</b></p></td></tr></table>" + TEXTO
                         + "<table><tr><td></td><td>Ementa recuada</td></tr></table>")
        md = self.converter(html)
        self.assertNotIn("<table", md)
        self.assertIn("**Estado de Sergipe**", md)
        self.assertIn("\nEmenta recuada", md)

    def test_tabela_de_dados_fica(self):
        md = self.converter(documento(TEXTO + "<table><tr><td>Cargo</td><td>Vagas</td></tr><tr><td>Agente</td><td>3</td></tr></table>"))
        self.assertIn("<table", md)

    def test_classe_da_folha_de_estilo_do_word_tacha(self):
        folha = "<!-- p.velho {text-decoration:line-through} -->"
        md = self.converter(documento(TEXTO + "<p class=velho>Art. 2º Esta Lei vigora em 30 dias.</p>", folha))
        self.assertIn("~~Art. 2º Esta Lei vigora em 30 dias.~~", md.replace("**", ""))

    def test_redacao_vigente_que_o_word_marca_como_nao_tachada(self):
        velha, nova = "Art. 2º Esta Lei vigora em 30 dias.", "Art. 2º Esta Lei vigora em 60 dias. (Redação dada pela Lei nº 2)"
        html = documento(TEXTO + f"<p class=velho><span style='text-line-through:none'>Art. </span>{velha[5:]}</p><p class=velho><b>"
                         f"<span style='font-size:9pt;text-decoration:none;text-line-through:none'>{nova}</span></b></p>", "<!-- .velho {text-decoration:line-through} -->")
        self.assertIn(f"~~{nova}~~", self.converter(html).replace("**", ""))
        md = spl.converter(html, URL, lambda endereco: None, [], True).replace("**", "")
        self.assertIn("\n" + nova, md)
        self.assertIn("Art. ~~2º Esta Lei vigora em 30 dias.~~", md)

    def test_redacao_anterior_fica_tachada(self):
        md = self.converter(documento(TEXTO + "<p><s>Art. 2º Esta Lei vigora em 30 dias.</s> (Revogado)</p>"))
        self.assertIn("~~Art. 2º Esta Lei vigora em 30 dias.~~ (Revogado)", md.replace("**", ""))

    def test_travas(self):
        self.retida(documento(TEXTO + "<img src='mapa.png'>"), "imagem no corpo", "0" * 64)
        self.retida(documento(TEXTO + "<img src='file:///c:/x.png'>"), "imagem no corpo")
        for controle in ("\x93", "\x03", "\ufffd"):
            self.retida(documento(TEXTO + f"<p>valor{controle}entre</p>"), "decodificação")
        self.retida(documento(TEXTO + "<ol><li>um</li></ol>"), "ol")
        self.retida(documento(TEXTO + "<p style='display: none'>oculto</p>"), "oculto")
        self.retida(documento(TEXTO + "<p class='velho'>antes</p>", "div p.velho {text-decoration: line-through}"), "classe de CSS")
        self.retida(documento("<p>LEI Nº 1.234</p>"), "texto vazio")

    def test_imagem_do_ato_vai_para_a_lista(self):
        imagens = []
        html = documento("<img src='image001.jpg'>" + TEXTO + "<img src='mapa.png'><img src='mapa.png'>")
        self.assertIn("Art. 1º", spl.converter(html, URL, lambda endereco: None, imagens))  # o brasão que falta abre a página
        self.assertEqual([i.rsplit("/", 1)[-1] for i in imagens], ["mapa.png"])

    def test_brasao_grande_depois_do_texto_esta_no_lugar_de_um_anexo(self):
        for onde, tamanho, esperado in (("fim", "width=597 height=558", 1), ("fim", "style='width:447.75pt;height:300pt'", 1),
                                        ("fim", "width=74 height=74", 0), ("fim", "", 0), ("comeco", "width=597 height=558", 0)):
            img, imagens = f"<img {tamanho} src='image001.jpg'>", []
            spl.converter(documento(img + TEXTO if onde == "comeco" else TEXTO + img), URL, lambda endereco: BRASAO, imagens)
            self.assertEqual(len(imagens), esperado, (onde, tamanho))

    def test_fio_e_ponto_nao_sao_conteudo(self):
        for tamanho, esperado in (("width=600 height=2", 0), ("style='width:1.5pt;height:1.5pt'", 0), ("width='100%' height=30", 1),
                                  ("width=50 height=50 style='border-width:0'", 1)):
            imagens = []
            spl.converter(documento(TEXTO + f"<img {tamanho} src='image002.gif'>"), URL, lambda endereco: "0" * 64, imagens)
            self.assertEqual(len(imagens), esperado, tamanho)

    def test_quadro_so_em_vml_depois_do_texto_e_conteudo(self):
        vml = "<v:shape style='width:450pt;height:255pt'><v:imagedata src='image001.wmz'/></v:shape>"
        for corpo, esperado in ((TEXTO + vml, ["image001.wmz"]), (vml + TEXTO, []), (TEXTO + vml + "<img src='image002.gif' width=600>", ["image002.gif"]),
                                (TEXTO + f"<!--[if gte vml 1]>{vml}<![endif]--><img src='image002.gif'>", ["image002.gif"])):
            imagens = []
            spl.converter(documento(corpo), URL, lambda endereco: "0" * 64, imagens)
            self.assertEqual([i.rsplit("/", 1)[-1] for i in imagens], esperado)

    def test_pdf_com_imagem_desconhecida_ou_arquivo_que_nao_e_do_word(self):
        lido = ("Markdown", "x" * 90 + "\fAnexo\f")
        for imagens, esperado in (([], []), ([(1, "300x200")], ["página 1, 300x200"])):
            achadas = []
            with mock.patch.object(spl, "texto_sem_carimbo", return_value=lido), mock.patch.object(spl, "imagens_alem_de", return_value=imagens):
                self.assertEqual(spl.texto_do_arquivo(b"%PDF-1.5", achadas)[0], "Markdown")
            self.assertEqual(achadas, esperado)
        with mock.patch.object(spl, "texto_sem_carimbo", return_value=lido), mock.patch.object(spl, "imagens_alem_de", return_value=[(2, "9x9")]):
            with self.assertRaisesRegex(spl.Retida, "página só em imagem"):
                spl.texto_do_arquivo(b"%PDF-1.5", [])
        with mock.patch.object(spl, "texto_sem_carimbo", side_effect=ValueError("rodapé com texto")):
            with self.assertRaisesRegex(spl.Retida, "PDF: rodapé"):
                spl.texto_do_arquivo(b"%PDF-1.5", [])
        with self.assertRaisesRegex(spl.Retida, "arquivo do Word"):
            spl.texto_do_arquivo(b"PK\x03\x04nada", [])

    def test_epigrafe_da_republicacao_e_sem_til(self):
        it = {"numero": "10145"}
        for linha in ("(\\*) resoluçao nº 10.145, de 20 de junho de 2024", "RESOLUÇÃO 10. 145, DE 20 DE JUNHO DE 2024"):
            self.assertTrue(spl.epigrafe_de(linha, it, spl.RESOLUCAO))
        with self.assertRaises(spl.Retida):
            spl.epigrafe_de("RESOLUÇÃO Nº 10.144, DE 2024", it, spl.RESOLUCAO)
        for vazia in ("(\\*)", "\xad", "**"):  # a linha que se reduz a nada não é a epígrafe
            with self.assertRaises(spl.Retida):
                spl.epigrafe_de(vazia + "\n\nRESOLUÇÃO Nº 10.144, DE 2024", it, spl.RESOLUCAO)

    def test_brasao_embutido_e_brasao_que_o_site_nao_tem(self):
        html = documento(TEXTO + "<img src='data:image/png;base64,YnJhc8Ojbw=='>")
        self.retida(html, "imagem no corpo que não é o brasão: data:image/png")
        with mock.patch.object(spl, "BRASOES", {hashlib.sha256("brasão".encode()).hexdigest()}):
            self.assertIn("Art. 1º", self.converter(html))
        self.assertIn("Art. 1º", self.converter(documento(TEXTO + "<img src='../HTML/brasao.png'>"), None))
        self.retida(documento(TEXTO + "<img src='image003.gif'>"), "imagem no corpo", None)

    def test_italico_aninhado_que_o_markdown_nao_representa_sai_sem_italico(self):
        md = self.converter(documento(TEXTO + "<p><i><s>“<b>Art. 39 </b>Os empréstimos dos planos</s></i></p>"))
        self.assertIn("Os empréstimos dos planos", md)
        self.assertNotIn("Art. 39***", md)

    def test_pre_do_word_e_paragrafo(self):
        md = self.converter(documento(TEXTO + "<pre style='text-align:center'><i><span\nstyle='font-size:12pt'>Concede Título de Cidadã</span></i></pre>"))
        self.assertIn("Concede Título de Cidadã", md)
        self.assertNotIn("```", md)

    def test_paragrafo_oculto_e_vazio_do_word_nao_retem(self):
        self.assertIn("Art. 1º", self.converter(documento(TEXTO + "<p style='color:black;display:none;\nmso-hide:all'><o:p>&nbsp;</o:p></p>")))

    def test_classe_tachada_que_o_corpo_nao_usa_nao_retem(self):
        self.assertIn("Art. 1º", self.converter(documento(TEXTO, ".velho {text-decoration: line-through}")))

    def test_texto_so_em_comentario_condicional_nao_conta(self):
        self.assertNotIn("VML", self.converter(documento(TEXTO + "<!--[if gte vml 1]><v:shape>VML</v:shape><![endif]-->")))

    def test_alcance_do_tachado(self):
        fonte = "<p><s>Art. <b>2º</b></s> fica <span style='text-decoration:line-through'>x<br>y</span><i style='visibility: hidden'>z</i></p>"
        self.assertEqual(spl.marcado_na_fonte(fonte), ("Art2ºxy", "z"))
        self.assertEqual(spl.tachado_do_markdown("~~**Art. 2º**~~ fica ~~x~~ <table><tr><td><del>y &amp; z</del></td></tr></table>"), "Art2ºxyz")


class TestIdentidade(unittest.TestCase):
    def test_texto_de_outra_norma_nao_muda_a_ementa(self):
        fonte, corpo = spl.Fonte("ES"), "LEI Nº 1.234, DE 5 DE MARÇO DE 1990\n\nCria o Parque Estadual da Serra.\n\nArt. 1º Fica criado o Parque Estadual da Serra."
        lei = {**LEI, "ementa": "Declara de utilidade pública a Associação Monte Sinai."}
        fonte.texto = lambda *a: (URL, b"", "text/html")
        with mock.patch.object(spl, "converter", lambda *a: corpo):
            meta = dict(spl.montar(fonte, lei)[3])
            self.assertEqual(meta["ementa_na_fonte"], lei["ementa"])
            with mock.patch.dict(spl.CONFERIDAS["ES"], {"7": {"texto_de_outra": "Lei nº 1.235/1990 (código 8)"}}):
                meta = dict(spl.montar(fonte, lei)[3])
        self.assertEqual((meta["ementa"], meta.get("ementa_na_fonte")), (lei["ementa"], None))
        self.assertIn("Lei nº 1.235/1990 (código 8)", meta["observacao_fonte"])

    def test_ementa_da_listagem_que_so_e_mais_especifica_fica(self):
        propria = "Abre crédito suplementar para o fim que especifica."
        for ementa, fica in (("Abre Crédito Suplementar no valor de R$ 40.000,00 em favor da Secretaria da Agricultura.", True),
                             ("Encaminho o projeto que abre crédito suplementar em favor da Secretaria.", False),
                             ("Abre Crédito Suplementar em favor da Secretaria. * Ver Decreto nº 1.", False),
                             ("Autoriza a doação de imóvel à Prefeitura de Serra.", False)):
            self.assertEqual(spl.mais_especifica(ementa, propria), fica, ementa)

    def test_ementa_do_texto_sem_a_redacao_tachada_e_sem_as_notas(self):
        corpo = ("LEI Nº 1.234, DE 1990\n\n(Norma revogada pela Lei nº 5, de 1999\n\n~~Institui a Comenda A.~~\n\n"
                 "Institui a Comenda B. (Redação dada pela Lei nº 9)\n\nO GOVERNADOR DO ESTADO\n\nArt. 1º Fica instituída.")
        self.assertEqual(spl.ementa_do_texto(corpo, "LEI Nº 1.234, DE 1990"), "Institui a Comenda B.")
        corpo = "LEI Nº 1.234, DE 1990\n\n~~Institui a Comenda A.~~\n\n~~O GOVERNADOR DO ESTADO~~\n\n~~Art. 1º Fica instituída.~~"
        self.assertEqual(spl.ementa_do_texto(corpo, "LEI Nº 1.234, DE 1990"), "Institui a Comenda A.")

    def test_epigrafe_da_propria_norma(self):
        comeco = spl.CONFIG["ES"]["tipos"]["3"][3]
        md = "# t\n\nrevogada pela LEI Nº 9.621, DE 2025\n\n~~**LEI Nº 1.234, DE 5 DE MARÇO DE 1990**~~\n\nArt. 1º"
        self.assertEqual(spl.epigrafe_de(md, LEI, comeco), "LEI Nº 1.234, DE 5 DE MARÇO DE 1990")
        self.assertTrue(spl.epigrafe_de("LEI Nº 1 234, DE 5 DE MARÇO DE 1990", LEI, comeco))
        for outra in ("LEI Nº 12.345, DE 1990", "LEI COMPLEMENTAR Nº 1.234, DE 1990", "LEI Nº 1.234.567", "DECRETO Nº 1.234"):
            with self.assertRaises(spl.Retida):
                spl.epigrafe_de(outra, LEI, comeco)

    def test_especies(self):
        tipos = spl.CONFIG["ES"]["tipos"]
        for tipo, linha in (("2", "EMENDA CONSTITUCIONAL Nº 44, DE 11"), ("2", "EMENDA À CONSTITUIÇÃO Nº 044"),
                            ("5", "DECRETO LEGISLATIVO N.º 44/2018"), ("7", "Resolução nº 44, de 2018"), ("8", "LEI DELEGADA N° 44")):
            self.assertTrue(spl.epigrafe_de(linha, {**LEI, "numero": "44"}, tipos[tipo][3]))

    def test_epigrafe_com_letra_com_travessao_e_sem_o_sinal_de_numero(self):
        tipos = spl.CONFIG["SE"]["tipos"]
        com_letra = {**LEI, "numero": "8435-A"}
        self.assertTrue(spl.epigrafe_de("LEI Nº 8.435A, DE 18 DE JUNHO DE 2018", com_letra, tipos["4"][3]))
        self.assertTrue(spl.epigrafe_de("LEI Nº 8.435-A, DE 18 DE JUNHO DE 2018", com_letra, tipos["4"][3]))
        for outra in ("LEI Nº 8.435-A, DE 18 DE JUNHO DE 2018", "LEI Nº 8.435A"):
            with self.assertRaises(spl.Retida):
                spl.epigrafe_de(outra, {**LEI, "numero": "8435"}, tipos["4"][3])
        with self.assertRaises(spl.Retida):
            spl.epigrafe_de("LEI Nº 8.435, DE 5 DE JULHO DE 2018", com_letra, tipos["4"][3])
        for linha in ("DECRETO–LEI Nº 309, DE 6 DE MARÇO DE 1970", "DECRETO-LEI 309, DE 6 DE MARÇO DE 1970"):
            self.assertTrue(spl.epigrafe_de(linha, {**LEI, "numero": "309"}, tipos["7"][3]))

    def test_assinada_em_dezembro_e_publicada_em_janeiro(self):
        self.assertTrue(spl.perto("1950-12-30", "1951-01-10"))
        self.assertFalse(spl.perto("1950-03-30", "1951-01-10"))
        self.assertFalse(spl.perto("", "1951-01-10"))

    def test_epigrafe_sem_data_usa_a_do_fecho_perto_da_publicacao(self):
        corpo = "DECRETO LEGISLATIVO Nº 15/71\n\nArt. 1º Aprova o convênio de 2 de maio de 1970.\n\n**PALÁCIO DOMINGOS MARTINS**, em 29 de novembro de 1971."
        self.assertEqual(spl.data_do_fecho(corpo, "1971-12-02"), "1971-11-29")
        self.assertEqual(spl.data_do_fecho(corpo, "1972-12-02"), "")
        self.assertEqual(spl.data_do_fecho("Vitória, 31 de fevereiro de 1971.", "1971-03-02"), "")
        corpo = "Palácio Anchieta, em Vitória, 17 de janeiro de 1955.\n\nPublique-se.\n\nVitória, em 22 de janeiro de 1955."
        self.assertEqual(spl.data_do_fecho(corpo, "1955-01-22"), "1955-01-17")

    def test_ano_que_a_listagem_erra_so_vale_se_o_fecho_confirma_a_epigrafe(self):
        epigrafe = "LEI Nº 1.234, DE 22 DE NOVEMBRO DE 1988\n\nArt. 1º Fica denominada Escola a escola da sede.\n\n"
        for fecho, ano in (("Vitória, 22 de novembro de 1988.", "1988"), ("Vitória, 7 de maio de 1992.", None)):
            fonte, gravados = spl.Fonte("ES"), []
            fonte.texto = lambda *a: (URL, b"", "text/html")
            with mock.patch.object(spl, "converter", lambda *a: epigrafe + fecho), mock.patch.object(spl, "gravar", lambda *a: gravados.append(a)):
                if ano:
                    spl.processar(fonte, LEI)
                    md, _, _, meta, _ = gravados[0]
                    self.assertTrue(md.endswith("/leis-ordinarias/1988/lei-1234-1988-id7.md"), md)
                    self.assertEqual((dict(meta)["data"], dict(meta)["data_na_fonte"], dict(meta)["titulo"]),
                                     ("1988-11-22", "1990-03-05", "Lei Ordinária nº 1234/1988"))
                else:
                    with self.assertRaises(spl.Retida):
                        spl.processar(fonte, LEI)

    def test_assinada_num_ano_e_publicada_meses_depois_fica_no_ano_da_listagem(self):
        lei = {**LEI, "numero": "2848", "ano": "1974", "data": "11/05/1974"}
        corpo = "LEI Nº 2.848, DE 28 DE DEZEMBRO DE 1973\n\nArt. 1º Fica aberto o crédito."
        fonte = spl.Fonte("ES")
        fonte.texto = lambda *a: (URL, b"", "text/html")
        with mock.patch.object(spl, "converter", lambda *a: corpo):
            md, _, _, meta, titulo, _, _ = spl.montar(fonte, lei)
        self.assertTrue(md.endswith("/leis-ordinarias/1974/lei-2848-1974-id7.md"), md)
        self.assertEqual((dict(meta)["data"], dict(meta)["data_na_fonte"], titulo), ("1973-12-28", "1974-05-11", "Lei Ordinária nº 2848/1974"))
        # o mesmo dia e mês em anos seguidos é erro de digitação: só o texto conferido à mão diz de quem
        self.assertFalse(spl.publicada_no_ano_seguinte("1996-01-07", "1997-01-07"))
        corpo = "LEI Nº 2.848, DE 11 DE MAIO DE 1973\n\nArt. 1º Fica aberto o crédito."
        with mock.patch.object(spl, "converter", lambda *a: corpo):
            with self.assertRaises(spl.Retida):
                spl.montar(fonte, lei)
            with mock.patch.dict(spl.CONFERIDAS["ES"], {"7": {"ano_do_texto_errado": True}}):
                md, _, _, meta, _, _, _ = spl.montar(fonte, lei)
        self.assertEqual((dict(meta)["data"], dict(meta).get("data_na_fonte")), ("1974-05-11", None))
        self.assertIn("1973-05-11", dict(meta)["observacao_fonte"])

    def test_fecho_e_listagem_contra_a_epigrafe(self):
        fonte = spl.Fonte("ES")
        fonte.texto = lambda *a: (URL, b"", "text/html")
        corpo = "LEI Nº 1.234, DE 5 DE FEVEREIRO DE 1990\n\nArt. 1º Fica aberto o crédito.\n\nPalácio Anchieta, em Vitória, {} de março de 1990."
        for dia, data, observada in (("5", "1990-03-05", True), ("4", "1990-02-05", False)):
            with mock.patch.object(spl, "converter", lambda *a: corpo.format(dia)):
                meta = dict(spl.montar(fonte, LEI)[3])
            self.assertEqual((meta["data"], "1990-02-05" in meta.get("observacao_fonte", "")), (data, observada))

    def test_excecoes_conferidas_a_mao(self):
        texto = "\n\nArt. 1º Fica aberto o crédito.\n\nVitória, em 5 de março de 1990."
        fonte = spl.Fonte("ES")
        fonte.texto = lambda *a: (URL, b"", "text/html")

        def montar(corpo, conferida):
            with mock.patch.object(spl, "converter", lambda *a: corpo + texto), mock.patch.dict(spl.CONFERIDAS["ES"], {"7": conferida} if conferida else {}):
                return dict(spl.montar(fonte, LEI)[3])

        # a epígrafe com erro de digitação só entra como foi conferida
        torta = "LEI Nº 1.2334, DE 5 DE MARÇO DE 1990"
        with self.assertRaises(spl.Retida):
            montar(torta, {})
        with self.assertRaises(spl.Retida):
            montar(torta, {"epigrafe": "LEI Nº 1.2335, DE 5 DE MARÇO DE 1990"})
        self.assertEqual(montar(torta, {"epigrafe": torta})["data"], "1990-03-05")
        # sem epígrafe, com a data e a observação conferidas
        meta = montar("O GOVERNADOR faz saber:", {"sem_epigrafe": True, "data": "1990-03-06", "observacao": "Sem epígrafe."})
        self.assertEqual((meta["data"], meta["data_na_fonte"], meta["observacao_fonte"]), ("1990-03-06", "1990-03-05", "Sem epígrafe."))

    def test_excecoes_da_listagem_valem_so_na_sua_uf(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(spl.CONFERIDAS["ES"], {"7": {"numero": "1235", "ano": "1991", "epigrafe": "x"}}):
            for uf, esperado in (("ES", ("1235", "1991")), ("SE", ("1234", "1990"))):
                fonte = spl.Fonte(uf, so_cache=True)
                fonte.pasta = os.path.join(d, uf)
                fonte.especies = lambda relistar=False: {"3": (1, ["1990"])}
                os.makedirs(os.path.join(fonte.pasta, "listagem"))
                with open(os.path.join(fonte.pasta, "listagem", "3-1990.json"), "w", encoding="utf-8") as f:
                    json.dump([LEI], f)
                (item,), faltou = fonte.indice(["3"])
                self.assertEqual(((item["numero"], item["ano"]), item["ano_na_lista"], faltou), (esperado, "1990", []))
                self.assertNotIn("epigrafe", item)

    def test_ementa_de_outra_norma(self):
        corpo = ("**RESOLUÇÃO Nº 4.199, DE 30 DE NOVEMBRO DE 2015.**\n\n(Vide Resolução nº 1)\n\nConcede Comenda “Augusto Ruschi” a ANDRÉ RUSCHI, conce-\ndendo o "
                 "título de Espírito-\nSantense.\n\n**A MESA DA ASSEMBLEIA LEGISLATIVA**, promulga:\n\n**Art. 1º** Fica concedida a Comenda a André Ruschi.")
        epigrafe = "RESOLUÇÃO Nº 4.199, DE 30 DE NOVEMBRO DE 2015."
        for ementa, outra in (("Concede a Medalha do Mérito Grazielle Loureiro a Eduardo Santos.", True), ("Concede a Comenda Augusto Ruschi ao Sr. André Ruschi.", False),
                              ("Concede a Comenda Augusto Ruschi ao Sr. Eduardo Santos.", True), ("Dispõe sobre o Estado.", False)):
            self.assertEqual(spl.ementa_de_outra(ementa, corpo), outra, ementa)
        self.assertEqual(spl.ementa_do_texto(corpo, epigrafe), "Concede Comenda “Augusto Ruschi” a ANDRÉ RUSCHI, concedendo o título de Espírito-Santense.")
        self.assertEqual(spl.ementa_do_texto(corpo.replace("A MESA", "ELA"). replace("Art.", "1"), epigrafe), "")
        self.assertEqual(spl.ementa_do_texto("RESOLUÇÃO Nº 1\n\nA MESA DA ASSEMBLEIA", "RESOLUÇÃO Nº 1"), "")

    def test_a_ementa_do_texto_prevalece_e_a_da_listagem_fica_anotada(self):
        fonte, gravados = spl.Fonte("ES"), []
        fonte.texto = lambda *a: (URL, b"", "text/html")
        corpo = "LEI Nº 1.234, DE 22 DE FEVEREIRO DE 1990\n\nCria a Escola Técnica de Colatina.\n\nO GOVERNADOR\n\nArt. 1º Fica criada a escola."
        with mock.patch.object(spl, "converter", lambda *a: corpo), mock.patch.object(spl, "gravar", lambda *a: gravados.append(a)):
            spl.processar(fonte, {**LEI, "ementa": "Reajusta vencimentos de servidores."})
            spl.processar(fonte, {**LEI, "ementa": "Cria Escola Técnica em Colatina."})
        meta, outra = (dict(g[3]) for g in gravados)
        self.assertEqual((meta["ementa"], meta["ementa_na_fonte"]), ("Cria a Escola Técnica de Colatina.", "Reajusta vencimentos de servidores."))
        self.assertEqual((outra["ementa"], "ementa_na_fonte" in outra), ("Cria Escola Técnica em Colatina.", False))

    def test_duas_normas_com_o_mesmo_texto(self):
        fonte = spl.Fonte("ES")
        textos = {"7": b"a", "8": b"a", "9": b"b"}
        fonte.texto = lambda it, *a: (URL, textos[it["cod"]], "text/html")
        corpo = "LEI Nº 1.234, DE 22 DE FEVEREIRO DE 1990\n\nCria a Escola Técnica de Colatina.\n\nO GOVERNADOR\n\nArt. 1º Fica criada a escola."
        certa, errada, diferente = {**LEI, "cod": "8", "ementa": "Cria a Escola Técnica de Colatina."}, {**LEI, "cod": "7", "ementa": "Reajusta vencimentos."}, {**LEI, "cod": "9"}
        with mock.patch.object(spl, "converter", lambda html, *a: corpo + html):
            self.assertEqual(spl.repetida(fonte, errada, corpo + "a", [certa, errada, diferente]), "8")
            self.assertEqual(spl.repetida(fonte, certa, corpo + "a", [certa, errada, diferente]), "")
            self.assertEqual(spl.repetida(fonte, {**errada, "cod": "9", "ementa": certa["ementa"]}, corpo + "b", [certa, errada]), "")
            self.assertEqual(spl.repetida(fonte, {**certa, "cod": "10"}, corpo + "a", [certa, errada]), "8")
        self.assertEqual(spl.chave_da_norma({**LEI, "numero": "01.234"}), spl.chave_da_norma({**LEI, "numero": "1234"}))

    def test_norma_nao_emitida_e_sem_numero_ficam_de_fora_sem_consultar_o_texto(self):
        fonte = spl.Fonte("ES")
        fonte.texto = lambda *a: self.fail("não devia pedir o texto")
        for muda in ({"situacao": "Não Emitida. Falha de Sequência."}, {"numero": ""}):
            with self.assertRaises(spl.Retida):
                spl.processar(fonte, {**LEI, **muda})


class TestReleitura(unittest.TestCase):
    EPIGRAFE, FECHO = "LEI Nº 1.234, DE 22 DE FEVEREIRO DE 1990", "Vitória, 22 de fevereiro de 1990."
    ARTIGO = "~~**Art. 1º** Fica denominada Escola Estadual a escola da sede do município, com as turmas que hoje tem.~~"

    def reler(self, corpo_gravado, corpo_da_pagina, **campos):
        fonte = spl.Fonte("ES")
        fonte.baixar = lambda url, arquivo: (200, b"<p>", "text/html")
        meta = {"titulo": "Lei Ordinária nº 1234/1990", "uf": "ES", "tipo": "Lei Ordinária", "numero": "1234", "data": "1990-02-22", "ementa": LEI["ementa"],
                "situacao": LEI["situacao"], "revogada": False, "versao_texto": spl.VERSAO_HTML, "fonte": f"{fonte.base}/legislacao/norma.aspx?id=7",
                "arquivo": URL, "data_na_fonte": "1990-03-05", **campos}
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "lei-1234-1990-id7.md")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("\n".join(["---", *spl.cabecalho(list(meta.items())), "baixado_em: 2026-10-13", "---", ""]) + f"# {meta['titulo']}\n\n{corpo_gravado}")
            with mock.patch.object(spl, "converter", lambda *a: corpo_da_pagina), mock.patch.object(spl, "caminhos", lambda *a: (caminho, "")):
                return spl.reler_norma(fonte, LEI, caminho, "2026-12-03")

    def test_texto_que_faltava_entra(self):
        inteiro = f"{self.EPIGRAFE}\n\n{self.ARTIGO}\n\n{self.FECHO}"
        situacao, _, novo, _ = self.reler(f"{self.EPIGRAFE}\n\n{self.FECHO}", inteiro)
        self.assertEqual(situacao, "com texto novo")
        self.assertIn(self.ARTIGO, novo)
        self.assertIn("\nbaixado_em: 2026-12-03\n", novo)

    def test_pagina_sem_o_texto_gravado_nao_muda_o_arquivo(self):
        situacao, _, novo, _ = self.reler(f"{self.EPIGRAFE}\n\n{self.ARTIGO}\n\n{self.FECHO}", f"{self.EPIGRAFE}\n\n{self.FECHO}")
        self.assertRegex(situacao, "a página não traz")
        self.assertIsNone(novo)

    def test_texto_igual_so_muda_o_cabecalho_que_difere(self):
        texto = f"{self.EPIGRAFE}\n\n{self.ARTIGO}\n\n{self.FECHO}"
        self.assertEqual(self.reler(texto, texto)[0::2], ("igual", None))
        situacao, _, novo, _ = self.reler(texto, texto, data="1990-03-05")
        self.assertEqual(situacao, "só o cabeçalho")
        self.assertIn("\ndata: 1990-02-22\n", novo)

    def test_texto_de_outra_norma_fica_retido(self):
        self.assertRegex(self.reler("x", "RESOLUÇÃO Nº 5.107, DE 2 DE MAIO DE 2017")[0], "retida: epígrafe")

    def test_norma_com_imagem_que_muda_de_pasta_deixa_o_caminho_antigo_do_manifesto(self):
        def linha(path, cod):
            return {"path": path, "fonte": f"https://www3.al.es.gov.br/legislacao/norma.aspx?id={cod}", "estado": "conteudo_visual_sem_transcricao"}

        velha, outra = linha("estaduais/ES/resolucoes/1982/res-1372-1982-id7.md", 7), linha("estaduais/ES/resolucoes/1982/res-1373-1982-id8.md", 8)
        nova = linha("estaduais/ES/resolucoes/1983/res-1372-1983-id7.md", 7)
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(spl, "RAIZ_ESTADUAIS", raiz), \
                mock.patch.object(spl.releitura, "registrar") as registrar:
            os.makedirs(os.path.join(raiz, "ES"))
            with open(os.path.join(raiz, "ES", "_anexos_pendentes.jsonl"), "w", encoding="utf-8") as f:
                f.writelines(json.dumps(d) + "\n" for d in (velha, outra))
            spl.registrar_imagens("ES", [nova])
            self.assertEqual(registrar.call_args[0][0], [outra, nova])
            spl.registrar_imagens("ES", [], {outra["fonte"]})  # a norma lida agora já não tem imagem
            self.assertEqual(registrar.call_args[0][0], [velha])

    def test_releitura_interrompida_registra_as_imagens_do_que_gravou(self):
        normas = [{**LEI, "cod": "7"}, {**LEI, "cod": "8"}]
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(spl, "RAIZ_ESTADUAIS", raiz), mock.patch.object(spl, "registrar_imagens") as registrar, \
                mock.patch.object(spl, "reler_norma") as ler:
            pasta = os.path.join(raiz, "ES", "leis-ordinarias", "1990")
            os.makedirs(pasta)
            for norma in normas:
                with open(os.path.join(pasta, f"lei-1234-1990-id{norma['cod']}.md"), "w", encoding="utf-8") as f:
                    f.write("---\nbaixado_em: 2026-10-01\n---\n")
            ler.side_effect = [("só a forma", os.path.join(pasta, "lei-1234-1990-id7.md"), "---\nnovo\n", {"fonte": "f7"}), KeyboardInterrupt]
            with self.assertRaises(KeyboardInterrupt):
                spl.reler(spl.Fonte("ES"), normas, "2026-12-03", True)
        registrar.assert_called_once()
        self.assertEqual(registrar.call_args[0][1], [{"fonte": "f7"}])


class TestFonte(unittest.TestCase):
    def fonte(self, respostas):
        f = spl.Fonte("ES")
        f.pedidos = []

        def baixar(url, arquivo):
            f.pedidos.append(url)
            return respostas.get(url.split("/legislacao/")[1], (404, b"", ""))
        f.baixar = baixar
        return f

    def test_texto_ligado_na_pagina_com_acento_e_espaco(self):
        f = self.fonte({"norma.aspx?id=7": (200, "<a href='/Arquivo/Documents/legislacao/html/LEI Nº 9.htm?v=1'>".encode(), "text/html; charset=utf-8"),
                        "html/LEI%20N%C2%BA%209.htm": (200, b"<p>x</p>", "text/html")})
        self.assertEqual(f.texto(LEI, ["LEI"])[0], "https://www3.al.es.gov.br/Arquivo/Documents/legislacao/html/LEI%20N%C2%BA%209.htm")

    def test_nome_pelo_padrao_quando_a_pagina_nao_liga_texto(self):
        f = self.fonte({"norma.aspx?id=7": (200, b"<a href='/Arquivo/Documents/legislacao/html/'>", ""),
                        "html/LEI12341990.html": (200, b"<p>x</p>", "")})
        self.assertTrue(f.texto(LEI, ["LEI"])[0].endswith("LEI12341990.html"))

    def test_arquivo_do_texto_original_quando_nao_ha_html(self):
        f = self.fonte({"norma.aspx?id=7": (200, b"<a href='/Arquivo/Documents/legislacao/image/A1.pdf'><a href='/Arquivo/Documents/legislacao/image/A1.pdf'>", ""),
                        "image/A1.pdf": (200, b"%PDF-1.5", "application/pdf")})
        self.assertEqual(f.texto(LEI, ["LEI"])[:2], ("https://www3.al.es.gov.br/Arquivo/Documents/legislacao/image/A1.pdf", b"%PDF-1.5"))

    def test_dois_textos_formato_desconhecido_ou_nada(self):
        for pagina_da_norma, motivo in ((b"<a href='/Arquivo/Documents/legislacao/image/A1.pdf'>", "não encontrado"),
                                        (b"<a href='/Arquivo/Documents/legislacao/html/A.html'><a href='/Arquivo/Documents/legislacao/html/B.html'>", "mais de um"),
                                        (b"<a href='/Arquivo/Documents/legislacao/html/A.mht'>", "não lê"), (b"", "não encontrado")):
            with self.assertRaises(spl.Retida) as e:
                self.fonte({"norma.aspx?id=7": (200, pagina_da_norma, "")}).texto(LEI, ["LEI"])
            self.assertIn(motivo, str(e.exception))

    def test_cache_guarda_a_resposta_e_a_ausencia(self):
        with tempfile.TemporaryDirectory() as pasta:
            f, pedidos = spl.Fonte("ES", rps=1000), []
            f.rede.get = lambda url, timeout: (pedidos.append(url), (404, b"", "") if "nada" in url else (200, "é".encode(), "text/html"))[1]
            for nome in ("a", "nada"):
                arq = os.path.join(pasta, "x", nome + ".gz")
                self.assertEqual(f.baixar("https://h/" + nome, arq), f.baixar("https://h/" + nome, arq))
            self.assertEqual(len(pedidos), 2)
            f.so_cache = True
            with self.assertRaises(spl.ForaDoCache):
                f.baixar("https://h/outro", os.path.join(pasta, "x", "outro.gz"))


class TestReconciliacao(unittest.TestCase):
    def test_sai_a_falha_da_norma_que_entrou_e_a_de_codigo_deslocado(self):
        with tempfile.TemporaryDirectory() as pasta:
            arq = os.path.join(pasta, "_falhas.jsonl")
            with open(arq, "w", encoding="utf-8") as f:
                for d in ({"cod": "1", "motivo": "velho"}, {"cod": "2", "motivo": "velho"}, {"cod": "30", "motivo": "outra espécie"},
                          {"item": "{'cod': 'Em Vigor'}", "status": "erro"}, {"status": "indice", "tipo": "3", "ano": "1983"}):
                    f.write(json.dumps(d) + "\n")
            spl.reconciliar(arq, {"1", "2"}, [{"cod": "2", "motivo": "novo"}, {"status": "indice", "tipo": "7", "ano": "2026"}])
            with open(arq, encoding="utf-8") as f:
                self.assertEqual([json.loads(ln) for ln in f], [{"cod": "2", "motivo": "novo"}, {"cod": "30", "motivo": "outra espécie"},
                                                               {"status": "indice", "tipo": "7", "ano": "2026"}])



class TestDesenhoVml(unittest.TestCase):
    QUADRO = ("<!--[if gte vml 1]><v:group style='width:300pt;height:60pt' coordsize=\"3000,600\">"
              "<v:group style='position:absolute;width:3000;height:600' coordsize=\"300,60\">"
              "<v:rect style='position:absolute;left:10;top:2;width:100;height:15'><v:textbox><div><p>CARGO</p></div></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:200;top:2;width:50;height:15'><v:textbox><p>VAGAS</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:10;top:6;width:60;height:15'><v:textbox><p>Especialista</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:71;top:6;width:3;height:15'><v:textbox><p>,</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:76;top:6;width:3;height:15'><v:textbox><p>e</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:80;top:6;width:40;height:15'><v:textbox><p>M<span>u</span>sico</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:200;top:6.5;width:50;height:15'><v:textbox><p>67</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:280;top:6;width:5;height:15'><v:textbox><p>N</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:280;top:21;width:5;height:15'><v:textbox><p>Í</p></v:textbox></v:rect>"
              "<v:rect style='position:absolute;left:280;top:36;width:5;height:15'><v:textbox><p>V</p></v:textbox></v:rect>"
              "</v:group></v:group><![endif]--><![if !vml]><img src='image001.gif' v:shapes='x'><![endif]>")

    def test_caixas_viram_fileiras_e_celulas(self):
        caixas = spl.caixas_do_desenho(self.QUADRO)
        vertical = spl.texto_vertical(caixas)
        self.assertEqual(sorted(caixas[k][4] for k in vertical), ["N", "V", "Í"])
        self.assertEqual(spl.fileiras(c for k, c in enumerate(caixas) if k not in vertical), ["CARGO | VAGAS", "Especialista, e Musico | 67"])

    def test_texto_vertical(self):
        def caixa(topo, esquerda, texto, altura=10, largura=4):
            return (topo, esquerda, altura, largura, texto)
        caixas = [caixa(0, 0, "estudos", largura=28), caixa(0, 30, "e"), caixa(0, 36, "projetos", largura=32),
                  caixa(12, 0, "dados", largura=20), caixa(12, 30, "e"), caixa(12, 36, "tabulação", largura=36),
                  caixa(24, 0, "meio", largura=16), caixa(24, 30, "e"), caixa(24, 36, "fim", largura=12),  # "e" alinhados por acaso
                  *(caixa(10 * k, 200, letra) for k, letra in enumerate("NÍVEIS")),
                  caixa(90, 200, "D"), caixa(100, 200, "E"),  # "DE", abaixo de "NÍVEIS", depois de um espaço
                  caixa(0, 300, "A"), caixa(0, 350, "B"), caixa(0, 400, "C"),  # rótulos das colunas de um quadro
                  caixa(50, 100, "N I V E I S D E A T U A Ç Ã O", altura=150)]
        self.assertEqual(sorted(caixas[k][4] for k in spl.texto_vertical(caixas)),
                         sorted([*"NÍVEIS", "D", "E", "N I V E I S D E A T U A Ç Ã O"]))

    def test_texto_vai_antes_do_paragrafo_e_da_tabela_da_ancora(self):
        html = f"<p>Art. 1º Texto.</p><p class=x>ANEXO II{self.QUADRO}</p><p>fim</p>"
        self.assertEqual(spl.desenhos_vml(html), "<p>Art. 1º Texto.</p><p>CARGO | VAGAS<br>Especialista, e Musico | 67</p>"
                                                 "<p class=x>ANEXO II<![if !vml]><img src='image001.gif' v:shapes='x'><![endif]></p><p>fim</p>")
        html = f"<p>Art. 1º</p><table><tr><td><p>a{self.QUADRO}</p></td></tr></table>"
        self.assertTrue(spl.desenhos_vml(html).startswith("<p>Art. 1º</p><p>CARGO | VAGAS<br>Especialista, e Musico | 67</p><table>"))

    def test_desenho_sem_caixa_de_texto_fica(self):
        html = "<p>a<!--[if gte vml 1]><v:shape style='width:10pt'><v:imagedata src='x.png'/></v:shape><![endif]--></p>"
        self.assertEqual(spl.desenhos_vml(html), html)


if __name__ == "__main__":
    unittest.main()
