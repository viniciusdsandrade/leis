"""Regressões do coletor do Catálogo de Legislação Municipal de São Paulo."""
import base64
import datetime as dt
import gzip
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_legislacao_sp as sp  # noqa: E402

HOJE = dt.date(2026, 12, 3)


def resultado(slug, titulo, situacoes=("SEM REVOGAÇÃO EXPRESSA",)):
    paragrafos = "".join(f"\n<p>{s}</p>\n" for s in situacoes)
    return (f'<div class="bx-resultado">\n <a href="/leis/{slug}">\n <h4>{titulo}</h4>\n <p>Ementa com <a href="/leis/outra">Lei</a></p>\n </a>\n'
            f'<ul class="collapsible"><li><table><tbody><tr><td class="nameMeta">Situação</td>\n\n<td>{paragrafos}</td></tr></tbody></table></li></ul>\n</div>')


def busca(itens, pagina=1, total=1):
    miolo = "".join(resultado(*i) for i in itens) or "<div><p>Nenhum resultado encontrado</p></div>"
    marca = f"<span>Página {pagina} de {total}</span>" if itens else ""
    return f'<div id="resultados" data-name="resultados">{miolo}</div><ul class="pagination">{marca}</ul>'


def pagina(titulo, corpo, slug, anexos="", ementa="Ementa do ato."):
    secao = f'<div class="bx-leis historyBox"><h3>Anexos</h3><div id="anexos" class="row"><ul>{anexos}</ul></div></div>' if anexos else ""
    return (f'<div class="bx-leis"><h4>{titulo}</h4><a href="/{slug}/detalhe/6b10278341b8357f5458ff5f">Detalhes da Norma</a>'
            f'<div class="col s12 push-s0 bx-ementa customStyle">\n<p>{ementa}</p> \n</div><div class="col s12 customStyle">\n{corpo}\n'
            f'<div class="bx-mensagem "><p>Este texto não substitui o original publicado no Diário Oficial da Cidade de São Paulo</p></div></div></div>{secao}')


def detalhes(publicacao="02/12/2026", assinatura="01/12/2026"):
    return (f'<table><tr><td class="nameMeta">Data de assinatura</td>\n<td>{assinatura}</td></tr>'
            f'<tr><td class="nameMeta">Data de publicação</td>\n<td>{publicacao}</td></tr>'
            f'<tr><td class="nameMeta">Fonte</td>\n<td><a href="https://x">Diário Oficial da Cidade\n de {publicacao}\n ,\n p. 4</a></td></tr></table>')


SLUG = "decreto-65763-de-1-de-dezembro-de-2026"
CORPO = ("<p>DECRETO nº 65.763, de 1º de DEZembro de 2026</p><p> </p><p>Prorroga o prazo do art. 4º do "
         '<a href="/leis/decreto-61016-de-18-de-janeiro-de-2022">Decreto nº 61.016, de 18 de janeiro de 2022</a>.</p>'
         "<p>RICARDO NUNES, Prefeito do Município de São Paulo, no uso das atribuições que lhe são conferidas por lei,</p>"
         "<p>D E C R E T A:</p><p>Art. 1º O prazo fica prorrogado até 31 de dezembro de 2027.</p>"
         "<p>Art. 2º Este decreto entrará em vigor na data de sua publicação.</p>"
         "<p>PREFEITURA DO MUNICÍPIO DE SÃO PAULO, aos 1º de dezembro de 2026, 473º da fundação de São Paulo.</p>"
         '<p>Documento original assinado nº   <span contenteditable="false"><a class="ancora_sei" '
         'href="https://diariooficial.prefeitura.sp.gov.br/md_epubli_visualizar.php?ORIGINAL">169483827</a></span></p>')
ANEXO_NO_DOC = ("<p>Anexo Único integrante do Decreto nº 65.763, de 1º de dezembro de 2026</p><p>Anexo nº  <span><a class=\"ancora_sei\" "
                'href="http://diariooficial.prefeitura.sp.gov.br/md_epubli_visualizar.php?ANEXO">161503676</a></span></p>')
ITEM = {"slug": SLUG, "titulo": "DECRETO Nº 65.763 de 1 de Dezembro de 2026", "situacao": "SEM REVOGAÇÃO EXPRESSA"}


def sem_anexo(url):
    raise AssertionError(f"nenhum anexo deveria ser pedido: {url}")


def montar(corpo=CORPO, item=None, detalhe=None, baixar=sem_anexo, **kw):
    item = item or ITEM
    campos = sp.ler_detalhe(detalhe or detalhes())
    return sp.montar(item, pagina(item["titulo"], corpo, item["slug"], **kw), "f" * 64, campos, baixar, HOJE)


class Listagem(unittest.TestCase):
    def test_itens_usam_o_titulo_e_juntam_as_situacoes(self):
        itens = sp.itens_da_busca(busca([("decreto-65707-de-1-de-outubro-de-2026", "DECRETO Nº 65.607 de 1 de Outubro de 2026",
                                          ("REVOGADO(A) PARCIALMENTE", "SEM REVOGAÇÃO EXPRESSA"))]))
        self.assertEqual(itens, [{"slug": "decreto-65707-de-1-de-outubro-de-2026", "titulo": "DECRETO Nº 65.607 de 1 de Outubro de 2026",
                                  "situacao": "REVOGADO(A) PARCIALMENTE; SEM REVOGAÇÃO EXPRESSA"}])

    def test_lista_vazia_exige_o_aviso_do_portal(self):
        self.assertEqual(sp.itens_da_busca(busca([])), [])
        for quebrada in ("<html>página genérica</html>", '<div id="resultados"></div><ul class="pagination"></ul>'):
            with self.assertRaises(RuntimeError):
                sp.itens_da_busca(quebrada)

    def test_total_de_paginas(self):
        self.assertEqual(sp.paginas_da_busca(busca([("a", "t")], 2, 88)), 88)
        self.assertEqual(sp.paginas_da_busca(busca([])), 1)

    def test_endereco_da_busca(self):
        url = sp.url_da_busca("lei", dt.date(2026, 5, 1), dt.date(2026, 5, 31), 1)
        self.assertEqual(url, sp.BASE + "/busca?tipo%5B%5D=LEI&ano-inicial=01%2F05%2F2026&ano-final=31%2F05%2F2026")
        self.assertIn("/busca/pg/3?", sp.url_da_busca("lei", dt.date(2026, 5, 1), dt.date(2026, 5, 31), 3))

    def test_repeticao_entre_paginas_faz_reler_em_metades(self):
        de, ate = dt.date(2026, 5, 1), dt.date(2026, 5, 4)
        dez = [(f"lei-{n}", f"t{n}") for n in range(10)]
        respostas = {
            sp.url_da_busca("lei", de, ate, 1): busca(dez, 1, 2),
            sp.url_da_busca("lei", de, ate, 2): busca([("lei-9", "t9")], 2, 2),  # lei-10 foi pulada
            sp.url_da_busca("lei", de, dt.date(2026, 5, 2), 1): busca(dez[:6], 1, 1),
            sp.url_da_busca("lei", dt.date(2026, 5, 3), ate, 1): busca(dez[6:] + [("lei-10", "t10")], 1, 1),
        }
        achados = sp.listar_periodo(respostas.__getitem__, "lei", de, ate)
        self.assertEqual(sorted(achados), sorted(f"lei-{n}" for n in range(11)))

    def test_pagina_curta_no_meio_da_lista_e_erro(self):
        de = ate = dt.date(2026, 5, 1)
        respostas = {sp.url_da_busca("lei", de, ate, 1): busca([("lei-1", "t")], 1, 3), sp.url_da_busca("lei", de, ate, 2): busca([("lei-2", "t")], 2, 3),
                     sp.url_da_busca("lei", de, ate, 3): busca([("lei-3", "t")], 3, 3)}
        with self.assertRaises(RuntimeError):
            sp.listar_periodo(respostas.__getitem__, "lei", de, ate)


class PorNumero(unittest.TestCase):
    def test_numeros_fora_da_listagem(self):
        self.assertEqual(sp.fora_da_listagem([5, 1, 2, 7, 40, 41]), ([3, 4, 6], [(8, 39)]))
        self.assertEqual(sp.fora_da_listagem([]), ([], []))

    def test_endereco_leva_o_ponto_do_milhar(self):
        self.assertEqual(sp.url_do_numero("decreto", 65763), sp.BASE + "/busca?nr_lei=65.763&tipo%5B%5D=DECRETO")

    def test_numero_do_titulo_e_so_do_tipo_pedido(self):
        self.assertEqual(sp.numero_do_titulo("decreto", "DECRETO Nº 62.203 de 28 de Fevereiro de 2023"), 62203)
        self.assertIsNone(sp.numero_do_titulo("decreto", "PORTARIA EXECUTIVO Nº 65.510 de 4 de Setembro de 2026"))
        self.assertIsNone(sp.numero_do_titulo("lei", "LEI Nº 123-A de 4 de Setembro de 1926"))
        self.assertIsNone(sp.numero_do_titulo("decreto", "DECRETO sem número"))

    def test_o_que_falta_e_pedido_por_numero_e_fica_no_indice_do_ano_do_titulo(self):
        def ato(numero, ano=2023):
            return {"slug": f"decreto-{numero}", "titulo": f"DECRETO Nº {sp.com_pontos(str(numero))} de 28 de Fevereiro de {ano}", "situacao": ""}

        pedidos = []

        def ler(url):
            pedidos.append(url)
            if "62.203" in url:
                return busca([("decreto-62203", "DECRETO Nº 62.203 de 28 de Fevereiro de 2023"),
                              ("decreto-162203", "DECRETO Nº 162.203 de 1 de Março de 2023")])
            return busca([])

        fonte = type("F", (), {"pagina": staticmethod(ler)})
        with tempfile.TemporaryDirectory() as pasta, patch.object(sp, "INDICE", Path(pasta)), patch("builtins.print") as saida:
            arquivo = Path(pasta) / "decreto-2023.json"
            itens = [ato(62202), ato(62205), ato(63122, 2024)]
            arquivo.write_text(json.dumps({"tipo": "decreto", "ano": 2023, "itens": itens[:2]}), encoding="utf-8")
            for _ in range(2):  # pedir de novo não repete o ato no índice
                achados = sp.completar_por_numero(fonte, "decreto", itens)
            self.assertEqual([(i["slug"], i["por_numero"]) for i in achados], [("decreto-62203", True)])
            self.assertEqual([i["slug"] for i in json.loads(arquivo.read_text(encoding="utf-8"))["itens"]],
                             ["decreto-62202", "decreto-62205", "decreto-62203"])
        self.assertEqual(pedidos, [sp.url_do_numero("decreto", n) for n in (62203, 62204)] * 2)
        ditos = " ".join(c.args[0] for c in saida.call_args_list)
        self.assertIn("62206 a 63121 não pedidos (916 seguidos fora da listagem)", ditos)
        self.assertIn("2 números fora da listagem, 1 na busca por número; sem ato no catálogo: 62.204", ditos)


class Identidade(unittest.TestCase):
    def test_titulo_do_catalogo(self):
        self.assertEqual(sp.ler_titulo("LEI Nº 18.412 de 3 de Março de 2026"), ("LEI", "18412", dt.date(2026, 3, 3)))
        for ruim in ("LEI Nº 18.412", "LEI Nº 18.412 de 31 de Fevereiro de 2026"):
            with self.assertRaises(sp.Retido):
                sp.ler_titulo(ruim)

    def test_ato_montado(self):
        ato = montar()
        self.assertEqual(ato["caminho"].as_posix(), "municipais/SP/sao-paulo/decretos/2026/decreto-65763-2026.md")
        cabecalho, resto = ato["conteudo"].split("\n---\n", 1)
        for linha in ('titulo: "Decreto nº 65.763, de 1º de dezembro de 2026"', 'numero: "65763"', 'data: "2026-12-01"', 'codigo_ibge: "3550308"',
                      'ementa: "Ementa do ato."', 'situacao: "SEM REVOGAÇÃO EXPRESSA"', 'data_publicacao: "2026-12-02"',
                      'publicacao: "Diário Oficial da Cidade de 02/12/2026, p. 4"', f'fonte: "{sp.BASE}/{SLUG}"', "revogada: null"):
            self.assertIn("\n" + linha, cabecalho)
        self.assertNotIn("observacao_fonte", cabecalho)
        corpo = resto.lstrip("\n").split("\n\n", 1)[1][:-1]
        self.assertIn(f'sha256_texto: "{hashlib.sha256(corpo.encode()).hexdigest()}"', cabecalho)
        self.assertIn("**Art. 1º** O prazo", corpo)
        self.assertIn("Documento original assinado nº 169483827", corpo)
        self.assertIsNone(ato["pendencia"])

    def test_data_da_epigrafe_prevalece_e_a_diferenca_fica_registrada(self):
        item = {"slug": "lei-18412-de-3-de-marco-de-2026", "titulo": "LEI Nº 18.412 de 3 de Março de 2026", "situacao": "ALTERADO"}
        corpo = CORPO.replace("DECRETO nº 65.763, de 1º de DEZembro de 2026", "LEI Nº 18.412, DE 27 DE FEVEREIRO DE 2026")
        ato = montar(corpo, item, detalhes("04/03/2026", "03/03/2026"))
        self.assertIn('\ndata: "2026-02-27"', ato["conteudo"])
        self.assertIn("o catálogo intitula este ato com a data 03/03/2026; a data deste arquivo é a da epígrafe, e a publicação é de 04/03/2026",
                      ato["conteudo"])
        self.assertEqual(ato["caminho"].name, "lei-18412-2026.md")

    def test_data_da_epigrafe_longe_da_publicacao_retem(self):
        item = {**ITEM, "titulo": "DECRETO Nº 65.763 de 2 de Dezembro de 2026"}
        for epigrafe in ("1º de DEZembro de 2025", "3 de dezembro de 2026"):  # ano trocado; data posterior à publicação
            with self.assertRaisesRegex(sp.Retido, "data da epígrafe"):
                montar(CORPO.replace("1º de DEZembro de 2026", epigrafe), item)

    def test_ano_trocado_no_catalogo_vale_a_epigrafe_confirmada_pelo_fecho(self):
        item = {**ITEM, "slug": "decreto-65763-de-1-de-dezembro-de-2025", "titulo": "DECRETO Nº 65.763 de 1 de Dezembro de 2025"}
        ato = montar(CORPO, item, detalhes("02/12/2025", "01/12/2025"))
        self.assertEqual(ato["caminho"].parent.name, "2026")
        self.assertIn("o catálogo dá a este ato a data 01/12/2025; a data deste arquivo é a da epígrafe e do fecho, 01/12/2026; "
                      "o catálogo dá a publicação em 02/12/2025, que não pode ser a deste ato", ato["conteudo"])
        for antes, depois in (("aos 1º de dezembro de 2026", "aos 1º de dezembro de 2025"), ("aos 1º de dezembro de 2026, ", "")):
            with self.assertRaisesRegex(sp.Retido, "data da epígrafe"):
                montar(CORPO.replace(antes, depois), item, detalhes("02/12/2025", "01/12/2025"))

    def test_publicacao_impossivel_no_catalogo_fica_fora_com_a_observacao(self):
        for data in ("30/11/2026", "02/12/4202", "31/05/2027"):  # anterior ao ato; ano mal digitado; 181 dias depois
            cabecalho = montar(CORPO, ITEM, detalhes(data))["conteudo"].split("\n---\n")[0]
            self.assertNotIn("\ndata_publicacao", cabecalho)
            self.assertIn(f'\npublicacao: "Diário Oficial da Cidade de {data}, p. 4"', cabecalho)
            self.assertIn(f'\nobservacao_fonte: "o catálogo dá a publicação em {data}, que não pode ser a deste ato', cabecalho)
        for data in ("01/12/2026", "30/05/2027"):  # no dia do ato; 180 dias depois
            cabecalho = montar(CORPO, ITEM, detalhes(data))["conteudo"].split("\n---\n")[0]
            self.assertIn("\ndata_publicacao", cabecalho)
            self.assertNotIn("\nobservacao_fonte", cabecalho)

    def test_epigrafe_sem_a_preposicao_da_data(self):
        for epigrafe in ("1º DEZembro de 2026", "1º de DEZembro 2026", "1   dezembro   2026", "1º D E DEZembro D E 2026",
                         "1º DEZEMBRO DE DE 2026", "1º DE DEZEMBRODE 2026"):
            ato = montar(CORPO.replace("1º de DEZembro de 2026", epigrafe))
            self.assertIn('\ndata: "2026-12-01"', ato["conteudo"])
            self.assertNotIn("observacao_fonte", ato["conteudo"])

    def test_epigrafe_com_o_numero_partido(self):
        for numero in ("nº 65. 763", "nº DE 65.763"):
            self.assertIn('\nnumero: "65763"', montar(CORPO.replace("nº 65.763", numero))["conteudo"])
        with self.assertRaisesRegex(sp.Retido, "epígrafe"):
            montar(CORPO.replace("nº 65.763", "nº 65. 764"))

    def test_epigrafe_sem_a_primeira_letra(self):
        for especie in ("ecreto", "ECRETO"):
            self.assertIn('\ndata: "2026-12-01"', montar(CORPO.replace("DECRETO nº 65.763", f"{especie} nº 65.763"))["conteudo"])
        with self.assertRaisesRegex(sp.Retido, "epígrafe"):
            montar(CORPO.replace("DECRETO nº 65.763", "ECRETO nº 65.673"))

    def test_mes_mal_digitado_vale_o_do_titulo_com_o_mesmo_dia_e_ano(self):
        ato = montar(CORPO.replace("1º de DEZembro de 2026", "1º de dezemrbo de 2026"))
        self.assertIn('\ndata: "2026-12-01"', ato["conteudo"])
        self.assertIn("a epígrafe traz o mês como 'dezemrbo'; a data deste arquivo é a do título do catálogo, com o mesmo dia e ano", ato["conteudo"])
        self.assertIn("traz o mês como 'DEZEMBR0'", montar(CORPO.replace("1º de DEZembro de 2026", "1º DE DEZEMBR0 DE 2026"))["conteudo"])
        for epigrafe in ("2 de dezemrbo de 2026", "1º de dezemrbo de 2025", "1º de agsoto de 2026", "31 de abril de 2026"):
            with self.assertRaisesRegex(sp.Retido, "data inválida na epígrafe"):
                montar(CORPO.replace("1º de DEZembro de 2026", epigrafe))

    def test_ano_mal_digitado_vale_o_do_titulo_confirmado_pelo_fecho(self):
        corpo = CORPO.replace("1º de DEZembro de 2026", "1º de dezembro de 20226")
        ato = montar(corpo)
        self.assertIn('\ndata: "2026-12-01"', ato["conteudo"])
        self.assertIn("a epígrafe traz o ano como '20226'; a data deste arquivo é a do título do catálogo e do fecho", ato["conteudo"])
        for antes, depois in (("aos 1º de dezembro de 2026", "aos 2 de dezembro de 2026"), ("1º de dezembro de 20226", "2 de dezembro de 20226")):
            with self.assertRaisesRegex(sp.Retido, "data inválida na epígrafe"):
                montar(corpo.replace(antes, depois))

    def test_epigrafe_de_outro_ato_retem(self):
        for antes, depois in (("DECRETO nº 65.763", "DECRETO nº 65.673"), ("DECRETO nº 65.763", "LEI nº 65.763"), ("DECRETO nº 65.763, de", "Norma de")):
            with self.assertRaisesRegex(sp.Retido, "epígrafe"):
                montar(CORPO.replace(antes, depois))

    def test_titulo_da_pagina_diferente_do_da_listagem_retem(self):
        with self.assertRaisesRegex(sp.Retido, "difere do da listagem"):
            sp.montar(ITEM, pagina("DECRETO Nº 65.764 de 1 de Dezembro de 2026", CORPO, SLUG), "f" * 64, {}, sem_anexo, HOJE)

    def test_pagina_so_com_a_ementa_retem_e_layout_novo_e_erro(self):
        with self.assertRaisesRegex(sp.Retido, "só a ementa"):
            montar("<p> </p>")
        with self.assertRaises(RuntimeError):
            sp.montar(ITEM, "<html>página genérica</html>", "f" * 64, {}, sem_anexo, HOJE)

    def test_texto_sem_artigo_nem_fecho_retem(self):
        with self.assertRaisesRegex(sp.Retido, "sem artigo nem fecho"):
            montar("<p>DECRETO Nº 65.763, DE 1º DE DEZEMBRO DE 2026</p><p>" + "Texto cortado pela fonte sem dispositivo algum. " * 4 + "</p>")


class Conversao(unittest.TestCase):
    def test_tachado_e_tabela_preservados(self):
        corpo = CORPO.replace("<p>D E C R E T A:</p>", "<p><del>Art. 1º Texto antigo.</del></p><table><tr><td><p>A</p></td><td>1.000,00</td></tr></table>")
        conteudo = montar(corpo)["conteudo"]
        self.assertIn("~~Art. 1º Texto antigo.~~", conteudo)
        self.assertIn("<td>1.000,00</td>", conteudo)

    def test_marcacao_nao_representada_retem(self):
        casos = {"<ol><li>um</li></ol>": "ol", "<pre>a  b</pre>": "pre", "<p>x<sup>(1)</sup></p>": "sup",
                 "<p><del>sem fim</p>": "tachado", "<table><tr><td>x</td></tr>": "tabela"}
        for marcacao, motivo in casos.items():
            with self.assertRaisesRegex(sp.Retido, motivo):
                montar(CORPO + marcacao)

    def test_marcacao_que_so_agrupa_blocos_nao_muda_o_texto(self):
        corpo = CORPO.replace("<p>D E C R E T A:</p>", '<article class="x"><p>D E C R E T A:</p></article>')
        self.assertEqual(montar(corpo)["conteudo"], montar()["conteudo"])

    def test_sobrescrito_vira_caractere(self):
        self.assertIn("238,00 m² no art. 5º", montar(CORPO.replace("D E C R E T A:", "238,00 m<sup>2</sup> no art. 5<sup>o</sup>"))["conteudo"])

    def test_letra_perdida_na_conversao_retem(self):
        with patch.object(sp, "html_para_md", lambda corpo: "texto trocado"):
            with self.assertRaisesRegex(sp.Retido, "difere do texto da página"):
                montar()

    def test_marcacao_na_linha_nao_deixa_espaco(self):
        self.assertEqual(sp.texto('<p>Lei nº 14.485, de <a href="x">2007</a>, para</p><p>b</p>'), "Lei nº 14.485, de 2007, para b")


class Imagens(unittest.TestCase):
    BRUTO = b"\x89PNG\r\n\x1a\nconteudo"
    SHA = hashlib.sha256(BRUTO).hexdigest()
    NO_CORPO = f'<p><img style="width: 928px" src="data:image/png;base64,{base64.b64encode(BRUTO).decode()}"/></p>'

    def test_imagem_fica_de_fora_identificada_e_pendente(self):
        ato = montar(CORPO.replace("<p>Art. 2º", self.NO_CORPO + "<p>Art. 2º"))
        self.assertIn(f'\nimagens_nao_transcritas: "1 imagem no corpo do ato na página da fonte, sem transcrição neste arquivo: sha256 {self.SHA}"\n',
                      ato["conteudo"])
        self.assertEqual(ato["pendencia"]["estado"], "conteudo_visual_sem_transcricao")
        self.assertEqual(ato["pendencia"]["imagens"], [{"bytes": len(self.BRUTO), "formato": "image/png", "sha256": self.SHA}])
        corpo = ato["conteudo"].split("\n---\n", 1)[1]
        self.assertNotIn("img", corpo)
        self.assertEqual(corpo, montar()["conteudo"].split("\n---\n", 1)[1])  # o texto é o mesmo

    def test_logotipo_do_selo_de_assinatura_nao_e_conteudo(self):
        with patch.object(sp, "IMAGENS_SEM_CONTEUDO", {self.SHA: "selo"}):
            ato = montar(CORPO + self.NO_CORPO)
        self.assertIsNone(ato["pendencia"])
        self.assertNotIn("imagens_nao_transcritas", ato["conteudo"])

    def test_imagem_por_endereco(self):
        ato = montar(CORPO + "<p><IMG SRC='/static/mapa.png' alt=\"mapa\"></p>" + self.NO_CORPO)
        self.assertIn("2 imagens no corpo", ato["conteudo"])
        self.assertEqual(ato["pendencia"]["imagens"][0], {"url": f"{sp.BASE}/static/mapa.png"})

    def test_imagem_ilegivel_ou_sem_endereco_retem(self):
        for marcacao, motivo in (('<img alt="x">', "sem endereço"), ('<img src="data:image/png;base64,@@@">', "ilegível")):
            with self.assertRaisesRegex(sp.Retido, motivo):
                montar(CORPO + marcacao)

    def test_com_anexo_pendente_o_estado_e_o_do_anexo_e_a_imagem_fica_na_evidencia(self):
        pendencia = montar(CORPO + self.NO_CORPO + ANEXO_NO_DOC, baixar=lambda url: (200, b"PK\x03\x04"))["pendencia"]
        self.assertEqual(pendencia["estado"], "anexo_em_arquivo_sem_transcricao")
        self.assertEqual((len(pendencia["anexos"]), len(pendencia["imagens"])), (1, 1))


class Anexos(unittest.TestCase):
    def test_documento_do_diario_oficial_e_anexo_e_o_original_assinado_nao(self):
        achados = sp.anexos_da_pagina("", CORPO + ANEXO_NO_DOC, SLUG)
        self.assertEqual(achados, [{"url": "https://diariooficial.prefeitura.sp.gov.br/md_epubli_visualizar.php?ANEXO", "riscado": False,
                                    "rotulo": "Anexo Único integrante do Decreto nº 65.763, de 1º de dezembro de 2026",
                                    "nome": "documento nº 161503676 do Diário Oficial da Cidade"}])

    def test_rotulo_na_mesma_linha_do_numero(self):
        corpo = '<p>x</p><p>Anexos integrantes da lei nº 18.550 <a href="https://diariooficial.prefeitura.sp.gov.br/md_epubli_visualizar.php?A">165779411</a></p>'
        self.assertEqual(sp.anexos_da_pagina("", corpo, "lei-x")[0]["rotulo"], "Anexos integrantes da lei nº 18.550")

    def test_secao_de_anexos(self):
        itens = (f'<li class="item"><a href="/leis/{SLUG}/anexo/66a7/Plantas da Lei.pdf" target="_blank">Plantas da Lei.pdf (6.24 MB)</a></li>'
                 f'<li class="item"><del><a href="/leis/{SLUG}/anexo/66a8/Quadro%201.docx">Quadro 1.docx (Redação dada pela Lei nº 18.081/2024) (92.99 KB)</a></del></li>')
        achados = sp.anexos_da_pagina(pagina("t", CORPO, SLUG, itens), CORPO, SLUG)
        self.assertEqual([(a["nome"], a["rotulo"], a["riscado"]) for a in achados],
                         [("Plantas da Lei.pdf", "Plantas da Lei.pdf", False),
                          ("Quadro 1.docx", "Quadro 1.docx (Redação dada pela Lei nº 18.081/2024)", True)])

    def test_anexo_de_outra_norma_citado_no_corpo_nao_e_do_ato(self):
        corpo = CORPO + '<p>veja <a href="/leis/lei-1-de-1-de-janeiro-de-2000/anexo/aa/mapa.pdf">mapa</a></p>'
        self.assertEqual(sp.anexos_da_pagina("", corpo, SLUG), [])

    def test_anexo_sem_transcricao_fiel_fica_identificado_e_pendente(self):
        bruto = b"PK\x03\x04conteudo"
        ato = montar(CORPO + ANEXO_NO_DOC, baixar=lambda url: (200, bruto))
        sha = hashlib.sha256(bruto).hexdigest()
        self.assertIn(f"## Anexo da fonte: Anexo Único integrante do Decreto nº 65.763, de 1º de dezembro de 2026\n\nDocumento nº 161503676 do Diário Oficial "
                      f"da Cidade (SHA-256 `{sha}`), sem transcrição neste arquivo: o arquivo é documento em ZIP do Office ou do LibreOffice, não PDF.",
                      ato["conteudo"])
        self.assertIn("\nanexos_nao_transcritos: ", ato["conteudo"])
        self.assertEqual(ato["pendencia"]["estado"], "anexo_em_arquivo_sem_transcricao")
        self.assertEqual(ato["pendencia"]["anexos"][0]["sha256"], sha)

    def test_anexo_transcrito(self):
        with patch.object(sp, "conferir_visuais_pdf", lambda b: ""), patch.object(sp, "extrair_camada_textual", lambda b: ("TEXTO DO ANEXO\n", "")):
            ato = montar(CORPO + ANEXO_NO_DOC, baixar=lambda url: (200, b"%PDF-1.6"))
        self.assertIn("TEXTO DO ANEXO\n", ato["conteudo"])
        self.assertIn("\nanexos_transcritos: ", ato["conteudo"])
        self.assertIsNone(ato["pendencia"])

    def test_copia_do_mesmo_arquivo_no_portal_nao_repete_a_transcricao(self):
        item = f'<li class="item"><a href="/leis/{SLUG}/anexo/66a7/Anexo.pdf" target="_blank">Anexo.pdf (1 MB)</a></li>'
        with patch.object(sp, "conferir_visuais_pdf", lambda b: ""), patch.object(sp, "extrair_camada_textual", lambda b: ("TEXTO DO ANEXO\n", "")):
            ato = montar(CORPO + ANEXO_NO_DOC, baixar=lambda url: (200, b"%PDF-1.6"), anexos=item)
        self.assertEqual(ato["conteudo"].count("TEXTO DO ANEXO"), 1)
        self.assertIn(": o mesmo arquivo, byte a byte, do documento nº 161503676 do Diário Oficial da Cidade, transcrito acima.", ato["conteudo"])
        self.assertIn('\nanexos_transcritos: "2 em PDF', ato["conteudo"])

    def test_anexo_nao_entregue_retem(self):
        for resposta in ((404, b""), (200, b"")):
            with self.assertRaisesRegex(sp.Retido, "anexo não entregue"):
                montar(CORPO + ANEXO_NO_DOC, baixar=lambda url: resposta)

    def test_remissao_a_anexo_ausente_da_pagina_e_pendencia(self):
        ato = montar(CORPO.replace("O prazo fica", "Conforme o Anexo Único deste decreto, o prazo fica"))
        self.assertEqual(ato["pendencia"]["estado"], "suplemento_ausente_na_transcricao")
        self.assertIn("Anexo Único deste decreto", ato["pendencia"]["remissoes"][0])

    def test_anexo_citado_na_redacao_dada_a_outro_ato_nao_e_pendencia(self):
        redacao = ("<p>Art. 1º O artigo 28 do Decreto nº 63.124 passa a vigorar com a seguinte redação:</p><p>“Art. 28. ........</p>"
                   "<p>§ 2º A edição dar-se-á em formato “.txt”, com a planilha do Anexo V deste decreto.%s (NR)</p>")
        self.assertIsNone(montar(CORPO.replace("<p>Art. 1º O prazo", redacao % "”" + "<p>Art. 1º O prazo"))["pendencia"])
        sem_par = montar(CORPO.replace("<p>Art. 1º O prazo", redacao % "" + "<p>Art. 1º O prazo"))
        self.assertIn("Anexo V deste decreto", sem_par["pendencia"]["remissoes"][0])
        referido = "<p>Art. 1º A rua da planta anexa ao referido decreto fica denominada nos termos do artigo 2º deste decreto.</p>"
        self.assertIsNone(montar(CORPO.replace("<p>Art. 1º O prazo", referido + "<p>Art. 1º O prazo"))["pendencia"])


class Vigencia(unittest.TestCase):
    def test_ato_sem_situacao_no_catalogo_fica_sem_o_campo(self):
        ato = montar(item={**ITEM, "situacao": ""})
        self.assertNotIn("\nsituacao:", ato["conteudo"])
        self.assertIn("\nrevogada: null\n", ato["conteudo"])

    def test_so_a_revogacao_total_e_conclusiva(self):
        for situacao in ("REVOGADO", "REVOGADA", "REVOGADO(A)"):
            self.assertIs(sp.vigencia(situacao), True)
        for situacao in ("SEM REVOGAÇÃO EXPRESSA", "ALTERADO", "REVOGADO(A) PARCIALMENTE", "REVOGADO(A) PARCIALMENTE; SEM REVOGAÇÃO EXPRESSA",
                         "DECLARADO INCONSTITUCIONAL", "EFICÁCIA PARCIALMENTE SUSPENSA", ""):
            self.assertIsNone(sp.vigencia(situacao))


class FonteFalsa:
    """Páginas em memória no lugar da rede e do cache."""

    def __init__(self, paginas, anexos=None):
        self.paginas, self.anexos = paginas, anexos or {}

    def guardada(self, url, destino, marca):
        conteudo = self.paginas[url]
        if marca not in conteudo:
            raise RuntimeError(f"sem o conteúdo esperado: {url}")
        return conteudo.encode("utf-8")

    def anexo(self, url):
        return self.anexos.get(url, (404, b""))


class Coleta(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        raiz = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        destino = raiz / "municipais/SP/sao-paulo"
        self.registro = raiz / "scripts/dados/pendencias-integralidade-publicadas.json"
        for nome, valor in (("RAIZ", raiz), ("DESTINO", destino), ("FONTE", raiz / "_fonte"), ("FALHAS", destino / "_falhas.jsonl"),
                            ("PENDENTES", destino / "_anexos_pendentes.jsonl"), ("REGISTRO", self.registro)):
            troca = patch.object(sp, nome, valor)
            troca.start()
            self.addCleanup(troca.stop)
        self.destino = destino

    def fonte(self, corpo=CORPO, item=ITEM, anexos=None):
        return FonteFalsa({f"{sp.BASE}/{item['slug']}": pagina(item["titulo"], corpo, item["slug"]),
                           f"{sp.BASE}/{item['slug']}/detalhe/6b10278341b8357f5458ff5f": detalhes()}, anexos)

    def test_grava_pula_e_regrava_so_o_que_mudou(self):
        arquivo = self.destino / "decretos/2026/decreto-65763-2026.md"
        self.assertEqual(sp.coletar(self.fonte(), [ITEM], False, HOJE), {"novo": 1})
        original = arquivo.read_text(encoding="utf-8")
        self.assertEqual(sp.coletar(self.fonte(CORPO.replace("2027", "2028")), [ITEM], False, HOJE), {"pulado": 1})
        self.assertEqual(sp.coletar(self.fonte(), [ITEM], True, HOJE + dt.timedelta(days=5)), {"igual": 1})
        self.assertEqual(arquivo.read_text(encoding="utf-8"), original)
        self.assertEqual(sp.coletar(self.fonte(CORPO.replace("2027", "2028")), [ITEM], True, HOJE), {"regravado": 1})
        self.assertIn("2028", arquivo.read_text(encoding="utf-8"))

    def test_arquivo_de_outro_coletor_nao_e_refeito(self):
        arquivo = self.destino / "decretos/2026/decreto-65763-2026.md"
        arquivo.parent.mkdir(parents=True)
        arquivo.write_text(f'---\nversao_texto: "texto original do decreto"\nfonte: "{sp.BASE}/{SLUG}"\n---\n\n# x\n\ncorpo\n', encoding="utf-8")
        self.assertEqual(sp.coletar(self.fonte(), [ITEM], True, HOJE), {"pulado": 1})
        self.assertIn("texto original do decreto", arquivo.read_text(encoding="utf-8"))

    def test_dois_enderecos_com_o_mesmo_numero_e_ano(self):
        outro = {**ITEM, "slug": "ato-executivo-65763-de-1-de-dezembro-de-2026"}
        paginas = {**self.fonte().paginas, **self.fonte(item=outro).paginas}
        contagem = sp.coletar(FonteFalsa(paginas), [ITEM, outro], False, HOJE)
        self.assertEqual(contagem, {"novo": 1, "retido": 1})
        falha = json.loads((self.destino / "_falhas.jsonl").read_text(encoding="utf-8"))
        self.assertIn("mesmo tipo, número e ano em dois endereços", falha["motivo"])
        self.assertEqual(falha["fonte"], f"{sp.BASE}/{outro['slug']}")

    def test_retido_sai_da_lista_quando_passa_a_entrar(self):
        self.assertEqual(sp.coletar(self.fonte("<p> </p>"), [ITEM], False, HOJE), {"retido": 1})
        self.assertIn("só a ementa", (self.destino / "_falhas.jsonl").read_text(encoding="utf-8"))
        self.assertEqual(sp.coletar(self.fonte(), [ITEM], False, HOJE), {"novo": 1})
        self.assertEqual((self.destino / "_falhas.jsonl").read_text(encoding="utf-8"), "")

    def test_erro_de_layout_nao_vira_retencao(self):
        fonte = self.fonte()
        fonte.paginas[f"{sp.BASE}/{SLUG}"] = "<html>página genérica de conteúdo inexistente</html>"
        self.assertEqual(sp.coletar(fonte, [ITEM], False, HOJE), {"erro": 1})
        self.assertFalse((self.destino / "_falhas.jsonl").exists())

    def test_registro_de_pendencias(self):
        outra = {"path": "municipais/SP/campinas/decretos/1973/x.md", "sha256_md": "a" * 64, "estado": "e", "motivo": "m", "evidencia": {"fonte": "f"}}
        self.registro.parent.mkdir(parents=True)
        self.registro.write_text(json.dumps({"data": "2026-11-01", "pendentes": [outra]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        anexos = {"https://diariooficial.prefeitura.sp.gov.br/md_epubli_visualizar.php?ANEXO": (200, b"PK\x03\x04x")}
        sp.coletar(self.fonte(CORPO + ANEXO_NO_DOC, anexos=anexos), [ITEM], False, HOJE)
        self.assertEqual(sp.registrar_pendencias(HOJE), (1, 0, 1))
        dados = json.loads(self.registro.read_text(encoding="utf-8"))["pendentes"]
        arquivo = self.destino / "decretos/2026/decreto-65763-2026.md"
        self.assertEqual(dados[0], outra)
        self.assertEqual(dados[1]["sha256_md"], hashlib.sha256(arquivo.read_bytes()).hexdigest())
        self.assertEqual(dados[1]["evidencia"]["trecho"]["anexos"][0]["nome"], "documento nº 161503676 do Diário Oficial da Cidade")
        # refeito sem o anexo, o ato deixa o manifesto e o registro; a entrada da outra frente fica
        sp.coletar(self.fonte(), [ITEM], True, HOJE)
        self.assertEqual(sp.registrar_pendencias(HOJE), (0, 1, 0))
        self.assertEqual(json.loads(self.registro.read_text(encoding="utf-8"))["pendentes"], [outra])


class Cache(unittest.TestCase):
    def test_pagina_generica_nao_entra_no_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            fonte, destino = sp.Fonte(), Path(tmp) / "p.html.gz"
            with patch.object(fonte, "buscar", lambda url: (200, b"pagina generica")), self.assertRaises(RuntimeError):
                fonte.guardada("u", destino, 'class="bx-leis"')
            self.assertFalse(destino.exists())
            with patch.object(fonte, "buscar", lambda url: (200, b'<div class="bx-leis">')):
                fonte.guardada("u", destino, 'class="bx-leis"')
            self.assertEqual(gzip.decompress(destino.read_bytes()), b'<div class="bx-leis">')
            self.assertEqual(sp.Fonte(so_cache=True).guardada("u", destino, "x"), b'<div class="bx-leis">')

    def test_so_cache_nao_vai_a_rede(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(FileNotFoundError):
            sp.Fonte(so_cache=True).guardada("https://x/y", Path(tmp) / "nada", "x")

    def test_endereco_com_espacos_vai_escapado(self):
        fonte, pedidos = sp.Fonte(), []
        fonte.redes[sp.HOST] = type("R", (), {"get": lambda self, url, **kw: pedidos.append(url) or (200, b"x", "")})()
        fonte.buscar(f"{sp.BASE}/leis/lei-1/anexo/66/Quadro 1 – Conceitos.pdf")
        self.assertEqual(pedidos, [f"{sp.BASE}/leis/lei-1/anexo/66/Quadro%201%20%E2%80%93%20Conceitos.pdf"])
        with self.assertRaises(sp.Retido):
            fonte.buscar("https://outro.exemplo/anexo.pdf")

    def test_robots_que_veda_interrompe(self):
        generica, livre = (200, b"<!DOCTYPE html><p>User-agent: generica</p>"), (200, b"User-agent: *\nDisallow: /admin\n")
        casos = [(generica, (403, b""), None), (livre, livre, None), ((200, b"User-agent: *\nDisallow: /busca\n"), livre, sp.HOST),
                 (generica, (200, b"User-agent: *\nDisallow: /\n"), sp.HOST_DOC)]
        for portal, diario, vedado in casos:
            fonte = sp.Fonte()
            for host, resposta in ((sp.HOST, portal), (sp.HOST_DOC, diario)):
                fonte.redes[host] = type("R", (), {"get": lambda self, url, r=resposta: (*r, "")})()
            if vedado:
                with self.assertRaisesRegex(RuntimeError, vedado):
                    fonte.conferir_robots()
            else:
                fonte.conferir_robots()


class Comando(unittest.TestCase):
    def test_anos(self):
        self.assertEqual(sp.anos("2024-2026,1975"), [2024, 2025, 2026, 1975])


if __name__ == "__main__":
    unittest.main()
