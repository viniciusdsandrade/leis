"""Releitura dos atos de Goiás: texto tachado, arquivos ligados à página e situação."""
import gzip
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import go  # noqa: E402
import releitura  # noqa: E402

VER_LEI = '<a href="https://legisla.casacivil.go.gov.br/api/v1/arquivos/12020"><img src="/assets/ver_lei.jpg"></a>'
BRASAO = '<table><tr><td><p><img src="/assets/brasao_goias.gif"><br><strong>GOVERNO DO ESTADO DE GOIÁS</strong></p></td></tr></table>'
FICHA = BRASAO + "<p>LEI Nº 3.412, DE 26 DE JUNHO DE 1961.</p><p>Dá nova redação ao artigo 2º da Lei nº 3.051.</p>"
TEXTO = "<p>Art. 1º Fica criado o cargo de provimento em comissão que especifica, com as atribuições do regulamento.</p>" * 12


class Converter(unittest.TestCase):
    def test_tachado_volta_e_a_tabela_de_leiaute_sai(self):
        md = go.converter(BRASAO + "<table><tr><td> </td><td><p><strike>Fixa normas sobre a execução de despesas do Poder Executivo.</strike></p></td></tr></table>")
        self.assertEqual(md, "**GOVERNO DO ESTADO DE GOIÁS**\n\n~~Fixa normas sobre a execução de despesas do Poder Executivo.~~")

    def test_texto_fora_das_celulas_nao_se_perde(self):
        md = go.converter("<table><tbody><tr><p>Institui o Dia Estadual do Produtor Rural no Estado de Goiás.</p>"
                          "<table><tr><td>Art. 1º Fica instituído.</td></tr></table></tr></tbody></table>")
        self.assertIn("Institui o Dia Estadual do Produtor Rural", md)
        self.assertIn("Art. 1º", md)

    def test_codigo_do_windows_1252(self):
        self.assertIn("II – Secretaria de Estado", go.converter("<p>II \x96 Secretaria de Estado de Esporte e Lazer do Estado de Goiás</p>"))
        with self.assertRaises(releitura.Retida):
            go.converter("<p>SÍ\x8dMBOLO do cargo de provimento em comissão de que trata esta lei</p>")

    def test_etiqueta_do_word_e_colspan_vazio(self):
        md = go.converter('<p><st1:personname productid="em Decreto Judici\x81rio">em Decreto Judiciário</st1:personname> do Estado de Goiás</p>'
                          '<table><tr><td colspan="">Cargo</td><td>Quantidade</td></tr><tr><td>Auxiliar</td><td>2</td></tr></table>')
        self.assertIn("em Decreto Judiciário do Estado", md)
        self.assertNotIn("colspan", md)
        self.assertIn("Auxiliar", md)

    def test_asterisco_no_titulo(self):
        self.assertIn("ANEXO III \\*", go.converter("<h3>ANEXO III *</h3><p>Denominação do cargo e vencimento básico mensal</p>"))


class Pendencias(unittest.TestCase):
    def estado(self, html, ementa=""):
        return go.pendencias(html, go.converter(html), ementa)

    def test_so_a_ficha_com_o_texto_em_arquivo(self):
        self.assertEqual(self.estado(FICHA + VER_LEI), {
            "estado": "pagina_em_imagem_sem_transcricao",
            "anexos": [{"nome": "texto do ato", "url": "https://legisla.casacivil.go.gov.br/api/v1/arquivos/12020"}]})

    def test_o_original_digitalizado_de_um_texto_transcrito_nao_e_pendencia(self):
        self.assertEqual(self.estado(BRASAO + TEXTO + VER_LEI), {})

    def test_anexo(self):
        html = TEXTO + '<a href="https://legisla.casacivil.go.gov.br/api/v1/arquivos/16960">Download dos Anexos</a>'
        self.assertEqual(self.estado(html)["estado"], "anexo_em_arquivo_sem_transcricao")
        self.assertEqual(self.estado(html)["anexos"][0]["nome"], "Download dos Anexos")
        self.assertEqual(self.estado(TEXTO + '<a href="downloads/anexo_decreto_6.359.zip"><img src="/assets/winzip.jpg"></a>')["anexos"],
                         [{"nome": "arquivo", "url": "https://legisla.casacivil.go.gov.br/downloads/anexo_decreto_6.359.zip"}])

    def test_o_que_nao_e_anexo(self):
        for rotulo in ("Vide ADI nº 5126329.53.2017.8.09.0000", "Este texto não substitui o publicado no D.O. de 10-7-2018",
                       "- Vide Lei nº 12.210, de 20-12-1993, Anexo 13"):
            self.assertEqual(self.estado(TEXTO + f'<a href="https://legisla.casacivil.go.gov.br/api/v1/arquivos/1">{rotulo}</a>'), {}, rotulo)
        self.assertEqual(self.estado(TEXTO + '<a href="/pesquisa_legislacao/1/lei-1">Anexo</a>'), {})

    def test_imagem_no_corpo(self):
        html = TEXTO + '<p><img src="https://legisla.casacivil.go.gov.br/api/v1/arquivos/17011"></p>'
        self.assertEqual(self.estado(html), {"estado": "conteudo_visual_sem_transcricao",
                                             "imagens": ["https://legisla.casacivil.go.gov.br/api/v1/arquivos/17011"]})
        embutida = self.estado(TEXTO + '<img src="data:image/png;base64,AAAA">')["imagens"][0]
        self.assertTrue(embutida.startswith("data:image/png;base64, sha256 "), embutida)


class Indice(unittest.TestCase):
    """A API recusa de vez em quando uma página no meio da lista; a recusa não pode passar por fim da lista."""

    def coletar(self, respostas):
        pedidos = iter(respostas)

        def get(url, _tipo):
            status, ids = next(pedidos)
            return status, json.dumps({"total_resultados": 3, "resultados": [{"id": i} for i in ids]}).encode(), None
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(go, "RAIZ_ESTADUAIS", raiz), mock.patch.object(go, "TIPOS", {1: "lei"}), \
                mock.patch.object(go.rede, "get", get), mock.patch.object(go.time, "sleep"):
            return [i["id"] for i in go.indice(refazer=True)]

    def test_pede_de_novo_a_pagina_recusada(self):
        self.assertEqual(self.coletar([(200, [1, 2]), (403, []), (200, [2, 3])]), [1, 2, 3])

    def test_recusa_que_nao_passa_para_a_coleta(self):
        with self.assertRaisesRegex(RuntimeError, "página 2 do tipo 1"):
            self.coletar([(200, [1, 2])] + [(503, [])] * 4)

    def test_a_lista_que_acaba_antes_do_total_fica_com_o_que_veio(self):
        self.assertEqual(self.coletar([(200, [1, 2]), (200, [])]), [1, 2])


class Situacao(unittest.TestCase):
    def test_muda_com_a_fonte(self):
        cab = 'numero: "1"\nsituacao: "Em Vigor"\nrevogada: false\nversao_texto: "x"'
        self.assertEqual(go.com_situacao(cab, 3), 'numero: "1"\nsituacao: "Revogada"\nrevogada: true\nversao_texto: "x"')
        self.assertEqual(go.com_situacao(cab, 8), 'numero: "1"\nsituacao: "Caducada"\nversao_texto: "x"')
        self.assertEqual(go.com_situacao(cab, 1), cab)
        self.assertEqual(go.com_situacao(cab, 99), cab)
        futura = 'situacao: "Vigente a partir de 09/12/2026"'
        self.assertEqual(go.com_situacao(futura, 1), futura)


class Releitura(unittest.TestCase):
    def test_reler_ato(self):
        with tempfile.TemporaryDirectory() as pasta, mock.patch.object(go, "RESPOSTAS", pasta):
            html = BRASAO + "<p>LEI Nº 1, DE 2 DE MAIO DE 1997.</p><p><strike>Art. 1º Fica proibida a admissão de pessoal.</strike></p>"
            with gzip.open(os.path.join(pasta, "9.json.gz"), "wb") as f:
                f.write(json.dumps({"conteudo": html, "ementa": "Proíbe a admissão.", "estado_legislacao_id": 3}).encode())
            md = os.path.join(pasta, "lei-1-1997-id9.md")
            with open(md, "w", encoding="utf-8") as f:
                f.write('---\ntitulo: "Lei Ordinária nº 1"\nsituacao: "Revogada"\nrevogada: true\nversao_texto: "compilada"\n'
                        'baixado_em: 2026-10-14\n---\n# Lei Ordinária nº 1\n\n**GOVERNO DO ESTADO DE GOIÁS**\n\nLEI Nº 1, DE 2 DE MAIO DE 1997.\n')
            situacao, texto, pendente = go.reler_ato(md, "9", "2026-12-03")
            self.assertEqual((situacao, pendente), ("com texto novo", {}))
            self.assertIn("~~Art. 1º Fica proibida a admissão de pessoal.~~", texto)
            self.assertIn("baixado_em: 2026-12-03\n---\n# Lei Ordinária nº 1\n\n**GOVERNO", texto)
            self.assertEqual(go.reler_ato(md, "10", "2026-12-03"), ("sem página", None, {}))


if __name__ == "__main__":
    unittest.main()
