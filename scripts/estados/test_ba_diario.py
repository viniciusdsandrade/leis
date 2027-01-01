"""O Diário Oficial da Bahia: sumário em pastas, saltos da numeração e leitura das matérias."""
import datetime as dt
import gzip
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ba_diario as b  # noqa: E402
import data_da_epigrafe  # noqa: E402

SUMARIO = """<ul id="tree" class="filetree"> <li><span class="folder">EXECUTIVO</span> <ul>
<li><span class="folder">LEIS</span> <ul> <li><span class="file"><a class="linkMateria" identificador="7" pagina=""data-id="8" data-protocolo="9"data-materia-id="7"> #9 - LEI 15246</a></span></li></ul></li>
<li><span class="folder">DECRETOS NUMERADOS</span> <ul> <li><span class="file"><a class="linkMateria" data-id="91252" data-protocolo="81553" data-materia-id="90314"> #81553 - Dec16991</a></span> </li></ul></li>
<li><span class="folder">DECRETOS SIMPLES</span> <ul> <li><span class="file"><a class="linkMateria" data-id="1" data-materia-id="90333"> #81572 - 3008DECRETOS SIMPLES</a></span></li></ul></li>
</ul></li> <li><span class="folder">LICITAÇÕES</span> <ul><li><span class="folder">Leilão</span> <ul><li><a class="linkMateria" data-materia-id="5"> #1 - LEILÃO 3</a></li></ul></li></ul></li></ul>"""

DECRETO = """<p><b>DECRETO NUMERADO</b></p><p><b>DECRETO Nº 25.0<i></i>20 DE 18 DE DEZEMBRO DE 2026</b></p><p><b>Altera o Decreto nº 24.367, na forma que indica.</b></p>
<p><b>O GOVERNADOR DO ESTADO DA BAHIA</b>, no uso de suas atribuições,</p><p><b>D E C R E T A</b></p><p><b>Art. 1º</b> - O vértice fica em <b>E:</b> <b>561.041</b>,<b>220m</b>.</p>
<p>PALÁCIO DO GOVERNO DO ESTADO DA BAHIA, em 18 de dezembro de 2026.</p><p><b><i>FULANO DE TAL</i></b></p><p><b><i>Governador</i></b></p>"""


class Sumario(unittest.TestCase):
    def test_pastas_id_e_titulo(self):
        materias = b.ler_sumario(SUMARIO)
        self.assertEqual(materias[0], (("EXECUTIVO", "LEIS"), 7, "LEI 15246"))
        self.assertEqual(materias[1], (("EXECUTIVO", "DECRETOS NUMERADOS"), 90314, "Dec16991"))
        self.assertEqual(materias[3][0], ("LICITAÇÕES", "Leilão"))

    def test_so_leis_e_decretos_numerados(self):
        self.assertEqual([i for p, i, t in b.ler_sumario(SUMARIO) if b.de_atos(p, t)], [7, 90314])


class Saltos(unittest.TestCase):
    def test_salto_da_numeracao_com_as_datas_vizinhas(self):
        d = dt.date
        datas = {10: d(2016, 1, 5), 11: d(2016, 1, 6), 14: d(2016, 1, 9), 20000: d(2016, 2, 1), 5: d(2001, 1, 1)}
        self.assertEqual(b.saltos(datas), [(12, 13, d(2016, 1, 6), d(2016, 1, 9))])
        self.assertEqual(b.dias_dos([(12, 13, d(2016, 1, 6), d(2016, 1, 7))], d(2016, 1, 9)), [d(2016, 1, 9), d(2016, 1, 8), d(2016, 1, 7), d(2016, 1, 6)])

    def test_depois_da_ultima_ignora_o_numero_errado(self):
        d = dt.date
        datas = {15201: d(2026, 7, 1), 15202: d(2026, 7, 3), 15203: d(2026, 8, 14), 19528: d(2026, 8, 1), 13000: d(2014, 1, 1)}
        self.assertEqual(b.depois_da_ultima(datas, d(2026, 12, 24)), (15204, 15603, d(2026, 8, 14), d(2026, 12, 24)))

    def test_a_primeira_edicao_em_html_traz_atos_da_vespera(self):
        d = dt.date
        datas = {16230: d(2015, 7, 10), 16232: d(2015, 7, 14), 16236: d(2015, 7, 20), 16240: d(2015, 7, 27)}
        self.assertEqual(b.saltos(datas), [(16237, 16239, d(2015, 7, 20), d(2015, 7, 27))])

    def test_titulo_com_o_numero_errado(self):
        d = dt.date
        datas = {21195: {d(2022, 2, 25)}, 22194: {d(2023, 7, 31)}, 18607: {d(2018, 9, 17)}, 20019: {d(2020, 9, 25), d(2022, 1, 6)}}
        for titulo, dia, errado in (("Dec21195", d(2023, 8, 1), True), ("Dec22194", d(2023, 8, 1), False), ("Dec119628", d(2020, 4, 10), True), ("Dec18607rep", d(2018, 10, 23), False),
                                    ("Dec20019", d(2020, 9, 26), False), ("25.05.2020_DECRETOS NUMERADOS", d(2020, 5, 26), True)):
            self.assertEqual(b.fora_de_epoca(titulo, datas, dia), errado, titulo)
        for titulo in ("Dec23193_retificação", "Retificação Decreto Numerado 20.306 e 20.308", "RET. DEC. NUMERADO16382", "Refticação_Dec18428", "ERRATA"):
            self.assertTrue(b.RETIFICACAO.search(titulo), titulo)
        for titulo in ("Dec16957rep", "Secretaria", "DECRETO 1"):
            self.assertFalse(b.RETIFICACAO.search(titulo), titulo)
        self.assertEqual(b.numeros_do("LEI Nº 14.267 DE 23.05.2020"), {14267})
        self.assertEqual(b.numeros_do("DECRETO Nº 20.253 DE 25 DE FEVEREIRO DE 2021"), {20253})
        self.assertEqual(b.numeros_do("25.05.2020_DECRETOS NUMERADOS"), set())

    def test_a_serie_antiga_e_os_financeiros_nao_escondem_o_que_falta(self):
        normas = {"decretos/1973/decreto-no-23800-de-09-de-novembro-de-1973.md": ("23800", "1973-11-09"), "decretos/2025/decreto-no-23799-de-17-de-junho-de-2025.md": ("23.799", "2025-06-17"),
                  "decretos/2025/decreto-no-23801-de-17-de-junho-de-2025.md": ("23801", "2025-06-17"), "decretos/2016/decreto-financeiro-no-136-de-11-de-outubro-de-2016.md": ("136", "2016-10-11")}
        with tempfile.TemporaryDirectory() as pasta, mock.patch.object(b.comum, "RAIZ_ESTADUAIS", pasta):
            for caminho, (numero, data) in normas.items():
                arquivo = os.path.join(pasta, "BA", caminho)
                os.makedirs(os.path.dirname(arquivo), exist_ok=True)
                with open(arquivo, "w", encoding="utf-8") as f:
                    f.write(f'---\nnumero: "{numero}"\ndata: {data}\n---\n# X\n')
            datas = b.mais_novas(b.datas_do_acervo("decretos"))
        self.assertEqual(datas, {23799: dt.date(2025, 6, 17), 23801: dt.date(2025, 6, 17)})
        self.assertEqual(b.saltos(datas), [(23800, 23800, dt.date(2025, 6, 17), dt.date(2025, 6, 17))])


RETIFICACAO = """Retificações:

Nos Decretos Numerados publicados no Diário Oficial do Estado de 26.03.2026:

ONDE SE LÊ:

...DECRETO Nº 24.457 DE 25 DE MARÇO DE 2025...

...DECRETO Nº 24.458 DE 25 MARÇO DE 2025...

...PALÁCIO DO GOVERNO DO ESTADO DA BAHIA, em 25 de março de 2025....

LEIA-SE:

...DECRETO Nº 24.457 DE 25 DE MARÇO DE 2026...

...DECRETO Nº 24.458 DE 25 DE MARÇO DE 2026...

...PALÁCIO DO GOVERNO DO ESTADO DA BAHIA, em 25 de março de 2026...

No art. 2º do Decreto nº 23.605, de 17 de abril de 2025, publicado no D.O.E. de 18/04/25:

ONDE SE LÊ:

...Conv. ICMS 181/24...

LEIA-SE:

...Conv. ICMS 181/23..."""


def errata(trocas, edicao, corpo="", numero="1"):
    return {"id": 9, "edicao": edicao, "item": {"numero": numero}, "corpo": corpo, "trocas": trocas}


class Provas(unittest.TestCase):
    def lido(self, numero, data, fecho, edicao, titulo="", id_=1):
        texto = f"DECRETO Nº {numero}\n\nEmenta.\n\nO GOVERNADOR DO ESTADO\n\n**Art. 1º** - X.\n\nPALÁCIO DO GOVERNO DO ESTADO DA BAHIA, em {fecho}.\n\nFULANO\n\nGovernador"
        return {"ato": ("decretos", numero, data, texto), "titulo": titulo or f"Dec{numero}", "edicao": edicao, "id": id_, "imagens": [], "anexos": []}

    def test_retificacao_separada_por_ato(self):
        partes = b.partes_da_retificacao(RETIFICACAO)
        self.assertEqual(len(partes), 2)
        d = dt.date
        self.assertEqual(b.epigrafes_retificadas(partes[0]), [(("decretos", n, d(2025, 3, 25)), ("decretos", n, d(2026, 3, 25)), d(2026, 3, 26)) for n in (24457, 24458)])
        self.assertEqual(b.epigrafes_retificadas(partes[1]), [])

    def test_retificacao_da_epigrafe_troca_o_numero_do_ato_certo(self):
        d = dt.date
        # dois atos da mesma edição com a mesma epígrafe: o título diz qual é o da retificação
        lidos = [self.lido(18862, d(2019, 1, 21), "21 de janeiro de 2019", d(2019, 1, 22)), self.lido(18862, d(2019, 1, 21), "21 de janeiro de 2019", d(2019, 1, 22), "Dec18871")]
        b.retificar(lidos, [errata([(("decretos", 18862, d(2019, 1, 21)), ("decretos", 18871, d(2019, 1, 21)), d(2019, 1, 22))], d(2019, 1, 24))])
        self.assertEqual([x["ato"][1] for x in lidos], [18862, 18871])
        self.assertEqual(lidos[1]["observacao"], "A fonte dá o número 18862; a retificação do DOE de 24/01/2019 manda ler 18871.")
        # o ato de outra edição com a mesma epígrafe fica como está
        outro = [self.lido(22288, d(2023, 9, 25), "25 de setembro de 2023", d(2023, 10, 4))]
        b.retificar(outro, [errata([(("decretos", 22288, d(2023, 9, 25)), ("decretos", 22289, d(2023, 9, 25)), d(2023, 9, 26))], d(2023, 10, 4))])
        self.assertEqual(outro[0]["ato"][1], 22288)

    def test_retificacao_do_texto_vai_no_fim(self):
        d = dt.date
        erratas = [errata(b.epigrafes_retificadas(p), d(2025, 5, 3), p, "24154") for p in b.partes_da_retificacao(RETIFICACAO)]
        x = self.lido(23605, d(2025, 4, 17), "17 de abril de 2025", d(2025, 4, 18))
        do_texto = b.retificacoes_do_texto(x, erratas)
        self.assertEqual(do_texto, erratas[1:])  # a da epígrafe já está no número e na data
        x["anexos"] = [{"corpo": "| A | B |"}]
        self.assertRegex(b.texto_inteiro(x, do_texto), r"(?s)Governador\n\n\| A \| B \|\n\n## Retificação \(Diário Oficial do Estado de 03/05/2025, edição nº 24154\)\n\nNo art. 2º do Decreto nº 23.605")
        self.assertEqual(b.retificacoes_do_texto(self.lido(23606, d(2025, 4, 17), "17 de abril de 2025", d(2025, 4, 18)), erratas), [])

    def test_data_que_cabe_na_edicao_ou_na_vizinhanca(self):
        d = dt.date
        casos = [(d(2020, 5, 4), "04 de abril de 2020", d(2020, 5, 5), set(), d(2020, 5, 4)),  # o fecho errou o mês
                 (d(2022, 8, 2), "02 de agosto de 2023", d(2023, 8, 3), set(), d(2023, 8, 2)),  # a epígrafe errou o ano
                 (d(2017, 6, 6), "08 de junho de 2017", d(2017, 6, 9), {d(2017, 6, 8), None}, d(2017, 6, 8)),  # as duas cabem: decide a vizinha
                 (d(2016, 12, 6), "de de 2016", d(2016, 12, 7), set(), d(2016, 12, 6))]  # o fecho saiu sem o dia
        for epigrafe, fecho, edicao, vizinhas, certa in casos:
            x = self.lido(1, epigrafe, fecho, edicao)
            b.acertar_data(x, vizinhas)
            self.assertEqual((x["ato"][2], b.motivo_de(x)), (certa, None), fecho)
            # data_da_epigrafe.py não mexe na data que a observação prova
            arquivo = f'---\ntitulo: "Decreto nº 1, de {certa:%d/%m/%Y}"\nnumero: "1"\ndata: {certa}\nobservacao_fonte: "{x["observacao"]}"\n---\n\n# Decreto nº 1, de {certa:%d/%m/%Y}\n\n{x["ato"][3]}\n'
            self.assertIsNone(data_da_epigrafe.arquivo_corrigido(arquivo))
            self.assertIsNone(data_da_epigrafe.arquivo_corrigido(arquivo, data_da_epigrafe.data_pelo_fecho))
        x = self.lido(1, d(2017, 6, 6), "08 de junho de 2017", d(2017, 6, 9))  # as duas cabem e não há vizinha que decida
        b.acertar_data(x, set())
        self.assertIn("não é a do fecho", b.motivo_de(x))

    def test_data_longe_da_edicao_retem(self):
        d = dt.date
        x = self.lido(24457, d(2025, 3, 25), "25 de março de 2025", d(2026, 3, 26))
        self.assertIn("não bate com a da edição", b.motivo_de(x))
        self.assertIsNone(b.motivo_de(self.lido(18608, d(2018, 9, 17), "17 de setembro de 2018", d(2018, 10, 23), "Dec18608rep")))

    def test_republicacao_vale_com_a_data_da_primeira(self):
        d = dt.date
        primeira, outra = self.lido(17937, d(2017, 9, 12), "12 de setembro de 2017", d(2017, 9, 13)), self.lido(17937, d(2017, 9, 13), "13 de setembro de 2017", d(2017, 9, 14), "Dec17937rep.", 2)
        x = b.escolher([outra, primeira])
        self.assertEqual((x["id"], x["ato"][2]), (2, d(2017, 9, 12)))
        self.assertEqual(x["observacao"], "A fonte dá a data 2017-09-13, a da republicação; vale a da primeira publicação, 2017-09-12.")
        self.assertIsNone(b.escolher([primeira, self.lido(17937, d(2017, 9, 20), "20 de setembro de 2017", d(2017, 9, 21), id_=3)]))

    def test_mes_mal_digitado_e_fecho_sem_de(self):
        self.assertEqual(b.data_de("30", "SETEMRBO", "2016"), dt.date(2016, 9, 30))
        self.assertEqual(b.data_de("16", "ABRILDE", "2018"), dt.date(2018, 4, 16))
        self.assertIsNone(b.data_de("31", "abril", "2018"))
        self.assertIsNone(b.data_de("1", "calendas", "2018"))
        self.assertEqual(b.data_do_fecho("PALÁCIO DO GOVERNADOR DO ESTADO DA BAHIA, em 30 de janeiro 2020."), dt.date(2020, 1, 30))


class Materia(unittest.TestCase):
    def ato(self, pagina=DECRETO):
        return b.atos_da(b.em_markdown(pagina))

    def test_decreto_inteiro(self):
        (tipo, numero, data, texto), = self.ato()
        self.assertEqual((tipo, numero, data), ("decretos", 25020, dt.date(2026, 12, 18)))
        self.assertIsNone(b.motivo_da_retencao(data, texto))
        self.assertIn("E: 561.041,220m.", texto)
        self.assertIn("\n\nFULANO DE TAL\n\nGovernador", texto)
        slug, meta, corpo = b.converter((tipo, numero, data, texto), {"data": "19/12/2026", "numero": "24541"}, 9, b"x")
        meta = dict(meta)
        self.assertEqual(slug, "decreto-no-25020-de-18-de-dezembro-de-2026")
        self.assertEqual((meta["titulo"], meta["data"]), ("Decreto nº 25020, de 18/12/2026", "2026-12-18"))
        self.assertEqual(meta["ementa"], "Altera o Decreto nº 24.367, na forma que indica.")
        self.assertEqual(b.ementa_de(texto.replace("O GOVERNADOR DO", "A PRESIDENTE DO TRIBUNAL DE JUSTIÇA, NO EXERCÍCIO DO CARGO DE GOVERNADOR DO")), meta["ementa"])
        self.assertEqual(meta["publicacao"], "DOE 19/12/2026, edição nº 24541")
        self.assertNotIn("DECRETO NUMERADO", corpo)

    def test_dois_atos_na_mesma_materia(self):
        self.assertEqual([a[1] for a in self.ato(DECRETO + DECRETO.replace("25.0<i></i>20", "25.021"))], [25020, 25021])

    def test_epigrafe_com_erro_na_data_vale_a_do_fecho(self):
        (_, numero, data, texto), = self.ato(DECRETO.replace("20 DE 18 DE DEZEMBRO", "20 DE0 18 DE DEZEMBRO"))
        self.assertEqual((numero, data), (25020, dt.date(2026, 12, 18)))
        self.assertTrue(texto.startswith("DECRETO Nº 25.020 DE0 18"))

    def test_numero_com_espaco_no_meio(self):
        self.assertEqual([a[:3] for a in self.ato(DECRETO.replace("25.0<i></i>20", "25. 020"))], [("decretos", 25020, dt.date(2026, 12, 18))])
        self.assertEqual([a[:3] for a in self.ato(DECRETO.replace("25.0<i></i>20 DE 18", "25. 020 DE0 18"))], [("decretos", 25020, dt.date(2026, 12, 18))])

    def test_epigrafe_com_erro_de_digitacao(self):
        for errada in ("DECR ETO Nº 25.0<i></i>20 DE", "edneideDECRETO Nº 25.0<i></i>20 DE", "DECRETO 25.0<i></i>20 DE"):
            (tipo, numero, data, texto), = self.ato(DECRETO.replace("DECRETO Nº 25.0<i></i>20 DE", errada))
            self.assertEqual((tipo, numero, data), ("decretos", 25020, dt.date(2026, 12, 18)), errada)
            self.assertTrue(texto.startswith("DECR"), errada)

    def test_imagem_fica_marcada_no_lugar(self):
        img = '<img width=454 height=615\nsrc="/apifront/portal/materia_imagens/imagem/268">'
        for pagina in (DECRETO + f"<p>ANEXO ÚNICO</p><p>{img}</p>", DECRETO + f"<table><tr><td>ANEXO ÚNICO</td><td>{img}</td></tr></table>"):
            corpo, imagens, motivo = b.ler_materia((pagina + '<img width=9 height=9 src="/x/1"><p>Fim.</p>').encode())
            self.assertEqual((imagens, motivo), ([b.B + "/apifront/portal/materia_imagens/imagem/268"], None))
            self.assertEqual(corpo.count(b.SEM_IMAGEM), 1)
            (_, _, data, texto), = b.atos_da(corpo)
            self.assertIsNone(b.motivo_da_retencao(data, texto))

    def test_ressalva_e_pendencia_da_imagem(self):
        perdida, guardada = {"url": "a", "http": 404}, {"url": "b", "arquivo": "imagem-1.jpg", "sha256": "0"}
        for imagens, frase in (([guardada], "A matéria do Diário traz um trecho em imagem, que falta neste texto."),
                               ([perdida], "A matéria do Diário traz um trecho em imagem, que falta neste texto e que o site não entrega mais."),
                               ([guardada, guardada], "A matéria do Diário traz 2 trechos em imagem, que faltam neste texto."),
                               ([perdida, perdida], "A matéria do Diário traz 2 trechos em imagem, que faltam neste texto e que o site não entrega mais."),
                               ([perdida, guardada], "A matéria do Diário traz 2 trechos em imagem, que faltam neste texto; o site não entrega mais 1 deles.")):
            self.assertEqual(b.ressalva_das_imagens(imagens), frase)
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(b.comum, "RAIZ_ESTADUAIS", os.path.join(raiz, "estaduais")):
            md = os.path.join(raiz, "estaduais/BA/decretos/2016/x.md")
            os.makedirs(os.path.dirname(md))
            with open(md, "w") as f:
                f.write("# X\n")
            b.registrar_pendencias([(md, [("fonte", "u"), ("sha256_fonte", "0")], {"bruto": b"<p>", "anexos": [], "imagens": ["a"]}, [perdida])])
            (path, entrada), = b.pendencias_integralidade.carregar(raiz).items()
        self.assertEqual((path, entrada["estado"]), ("estaduais/BA/decretos/2016/x.md", "conteudo_visual_sem_transcricao"))
        self.assertIn("O site não entrega mais 1 dessas imagens (HTTP 404).", entrada["motivo"])

    def test_assinatura_na_mesma_linha_do_nome(self):
        self.assertTrue(b.ASSINATURA.search("\n\nRUI COSTA Governador\n"))
        self.assertFalse(b.ASSINATURA.search("\n\nao Gabinete do Governador do Estado.\n"))

    def test_retem_o_incompleto(self):
        def motivo(pagina):
            (_, _, data, texto), = self.ato(pagina)
            return b.motivo_da_retencao(data, texto)
        self.assertEqual(motivo(DECRETO.replace("PALÁCIO DO GOVERNO", "SALA")), "sem o fecho")
        self.assertEqual(motivo(DECRETO.replace("Governador<", "<")), "sem a assinatura")
        self.assertEqual(motivo(DECRETO.replace("Art. 1º", "Art. 2º")), "sem o art. 1º")
        self.assertIn("não é a do fecho", motivo(DECRETO.replace("em 18 de", "em 17 de")))


class Acervo(unittest.TestCase):
    """O que o coletor toma por já guardado."""
    def test_nomes_fora_do_padrao_e_numero_vazio(self):
        normas = {"decretos/2020/decreto-n-o-19991-de-11-de-setembro-de-2020.md": ("19991", "2020-09-11", ""),
                  "decretos/2020/decreto-financeiro-no-19992-de-11-de-setembro-de-2020.md": ("19992", "2020-09-11", ""),
                  "decretos/2018/decreto-no-18116-de-03-de-janeiro-de-2018.md": ("18116A", "2018-01-03", "DECRETO Nº 18.116-A DE 03 DE JANEIRO DE 2018"),
                  "leis-ordinarias/2017/lei-no13668-de-04-de-janeiro-de-2017.md": ("", "2017-01-04", "LEI Nº.13.668 DE 04 DE JANEIRO DE 2017"),
                  "leis-ordinarias/2025/lei-ndeg-14858-de-12-de-fevereiro-de-2025.md": ("14858", "2025-02-12", ""),
                  "leis-ordinarias/2024/lei-n-14663-de-09-de-abril-de-2024.md": ("14.663", "2024-04-09", ""),
                  "leis-ordinarias/2024/lei-no-14665-de-09-de-abril-de-2024.md": ("", "2024-04-09", "DECRETO Nº 14.665 DE 09 DE ABRIL DE 2024")}
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(b.comum, "RAIZ_ESTADUAIS", raiz):
            for caminho, (numero, data, epigrafe) in normas.items():
                os.makedirs(os.path.dirname(f"{raiz}/BA/{caminho}"), exist_ok=True)
                with open(f"{raiz}/BA/{caminho}", "w", encoding="utf-8") as f:
                    f.write(f'---\nnumero: "{numero}"\ndata: {data}\n---\n# X\n\n{epigrafe}\n')
            self.assertEqual(b.datas_do_acervo("decretos"), {19991: {dt.date(2020, 9, 11)}})
            self.assertEqual(b.datas_do_acervo("leis-ordinarias"), {13668: {dt.date(2017, 1, 4)}, 14663: {dt.date(2024, 4, 9)}, 14858: {dt.date(2025, 2, 12)}})


class Lote(unittest.TestCase):
    """O coletor de ponta a ponta, com o Diário guardado em disco."""
    def decreto(self, numero, corpo="", data="18 DE DEZEMBRO DE 2018"):
        return DECRETO.replace("25.0<i></i>20", numero).replace("18 DE DEZEMBRO DE 2026", data).replace("18 de dezembro de 2026", data.lower()) + corpo

    def guarda(self, arquivo, conteudo):
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        with (gzip.open if arquivo.endswith(".gz") else open)(arquivo, "wb") as f:
            f.write(conteudo.encode())

    def edicao(self, pasta, dia, id_, materias):
        self.guarda(f"{pasta}/dias/2018/{dia}.json.gz", json.dumps({"itens": [{"id": id_, "numero": str(id_), "data": f"{dia:%d/%m/%Y}"}]}))
        linhas = "".join(f'<li><span class="file"><a class="linkMateria" data-materia-id="{i}"> #1 - {titulo}</a></span></li>' for i, titulo, _ in materias)
        self.guarda(f"{pasta}/sumarios/2018/{id_}.html.gz", f'<ul class="filetree"><li><span class="folder">EXECUTIVO</span><ul><li><span class="folder">DECRETOS NUMERADOS</span><ul>{linhas}</ul></li></ul></li></ul>')
        for i, _, pagina in materias:
            self.guarda(f"{pasta}/materias/2018/{i}.html.gz", pagina)

    def test_anexo_errata_imagem_e_titulo_errado(self):
        img = '<p>ANEXO II</p><p><img width=100 height=100 src="/apifront/portal/materia_imagens/imagem/{}"></p>'
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(b.comum, "RAIZ_ESTADUAIS", raiz + "/estaduais"), mock.patch("builtins.print"):
            for caminho, numero, data in (("decretos/2018/decreto-no-18790-de-17-de-dezembro-de-2018.md", 18790, "2018-12-17"), ("decretos/2018/decreto-no-18795-de-19-de-dezembro-de-2018.md", 18795, "2018-12-19"),
                                          ("leis-ordinarias/2018/lei-no-14000-de-17-de-dezembro-de-2018.md", 14000, "2018-12-17"), ("leis-complementares/2018/lei-complementar-no-46-de-29-de-outubro-de-2018.md", 46, "2018-10-29")):
                self.guarda(f"{raiz}/estaduais/BA/{caminho}", f'---\nnumero: "{numero}"\ndata: {data}\n---\n# X\n')
            pasta = raiz + "/coleta"
            self.edicao(pasta, dt.date(2018, 12, 19), 500, [
                (1, "Dec18791", self.decreto("18.791")), (2, "ANEXO_Dec18791", "<p>ANEXO ÚNICO</p><table><tr><td>A</td><td>B</td></tr></table>"),
                (3, "Dec118792", self.decreto("18.792", img.format(7) + img.format(8))), (4, "Dec18793", self.decreto("17.793")), (5, "Dec18794", self.decreto("18. 794").replace("Art. 1º", "Art. 2º"))])
            self.edicao(pasta, dt.date(2018, 12, 20), 501, [
                (6, "Dec18793_retificação", "<p>No Decreto Numerado publicado no D.O.E. de 19.12.2018:</p><p>ONDE SE LÊ:</p><p>...DECRETO Nº 17.793 DE 18 DE DEZEMBRO DE 2018...</p><p>LEIA-SE:</p><p>...DECRETO Nº 18.793 DE 18 DE DEZEMBRO DE 2018...</p>"),
                (9, "Dec18791_retificação", "<p>No art. 1º do Decreto nº 18.791, de 18 de dezembro de 2018, publicado no DOE de 19/12/2018:</p><p>ONDE SE LÊ:</p><p>...561...</p><p>LEIA-SE:</p><p>...562...</p>")])
            self.guarda(pasta + "/imagens/7", "GIF89a")
            self.guarda(pasta + "/imagens/8.404", "")
            b.main(["--pasta", pasta, "--gravar"])
            base = f"{raiz}/estaduais/BA/decretos/2018/decreto-no-{{}}-de-18-de-dezembro-de-2018.md"
            textos = {}
            for n in (18791, 18792, 18793):
                with open(base.format(n), encoding="utf-8") as f:
                    textos[n] = f.read()
            originais = sorted(x.replace("-de-18-de-dezembro-de-2018", "") for x in os.listdir(f"{raiz}/estaduais/BA/_fonte/decretos/2018"))
            pendentes = b.pendencias_integralidade.carregar(raiz)
            with open(f"{raiz}/estaduais/BA/_falhas-diario.jsonl", encoding="utf-8") as f:
                falhas = [json.loads(linha) for linha in f]
        self.assertRegex(textos[18791], r"(?s)Governador\n\nANEXO ÚNICO\n.*\| A \| B \|.*## Retificação \(Diário Oficial do Estado de 20/12/2018, edição nº 501\)")
        self.assertIn("O sumário do Diário dá o número 118792; a epígrafe do texto dá 18792. A matéria do Diário traz 2 trechos em imagem, que faltam neste texto; o site não entrega mais 1 deles.", textos[18792])
        self.assertEqual(textos[18792].count(b.SEM_IMAGEM), 2)
        self.assertIn('observacao_fonte: "A fonte dá o número 17793; a retificação do DOE de 20/12/2018 manda ler 18793."', textos[18793])
        self.assertEqual(originais, ["decreto-no-18791-anexo-2.html.gz", "decreto-no-18791-retificacao-9.html.gz", "decreto-no-18791.html.gz", "decreto-no-18792-imagem-7.gif", "decreto-no-18792.html.gz",
                                     "decreto-no-18793-retificacao-6.html.gz", "decreto-no-18793.html.gz"])
        self.assertEqual([os.path.basename(x) for x in pendentes], ["decreto-no-18792-de-18-de-dezembro-de-2018.md"])
        self.assertEqual([(x["titulo"], x["motivo"]) for x in falhas], [("Decreto nº 18794", "sem o art. 1º")])


if __name__ == "__main__":
    unittest.main()
