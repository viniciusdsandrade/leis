"""Conversão conferida e regras de regravação da releitura de atos publicados; não usam a rede."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura as r  # noqa: E402

TEXTO = "Texto do artigo com tamanho bastante para o documento."


class Conversao(unittest.TestCase):
    def test_ordinal_tachado_volta_a_ser_ordinal(self):
        self.assertEqual(r.sem_ordinal_tachado("Lei n<s><font>º</font></s> 1"), "Lei n<font>º</font> 1")
        self.assertEqual(r.sem_ordinal_tachado("art. 1<strike>&ordm;</strike> e 2<s>o</s>"), "art. 1&ordm; e 2o")

    def test_ordinal_entre_trechos_tachados_continua_tachado(self):
        html = "<s>Art. 3</s><s>º</s><s> Revogado.</s>"
        self.assertEqual(r.sem_ordinal_tachado(html), html)

    def test_letra_tachada_que_nao_e_ordinal_fica(self):
        for html in ("<td><s>A</s></td>", "<p>nível <s>a</s></p>", "<td>1</td><td><s>O</s></td>"):
            self.assertEqual(r.sem_ordinal_tachado(html), html)

    def test_tachado_de_verdade_fica(self):
        self.assertIn("~~redação anterior~~", r.converter(f"<p>{TEXTO}</p><p><strike>redação anterior</strike></p>"))

    def test_tachado_que_a_folha_de_estilo_da_por_classe(self):
        folha = ("<style><!--\n p.velho, li.velho\n\t{margin:0cm;\n\ttext-decoration:line-through;}\nspan.novo {text-decoration:none;}\n-->"
                 "</style>")
        for paragrafo, tachado in (
                ("<p class=velho>Redação anterior.</p>", "~~Redação anterior.~~"),
                ("<p class='MsoNormal Velho' align=center>Redação anterior.</p>", "~~Redação anterior.~~"),
                ("<p class=velho style='margin:0'>Redação anterior.</p>", "~~Redação anterior.~~"),
                # o descendente não desfaz a decoração do elemento que o contém
                ("<p class=velho><span class=novo style='text-decoration:none;text-line-through:\r\nnone'>Redação</span> anterior.</p>",
                 "~~Redação anterior.~~"),
                ("<p class=velho style='text-decoration:none'>Redação anterior.</p>", None),
                ("<div class=outra>Redação anterior.</div>", None),
                ("<td class=velho>Redação anterior.</td>", None)):
            with self.subTest(paragrafo):
                md = r.converter(f"<head>{folha}</head><p>{TEXTO}</p>{paragrafo}")
                self.assertIn(tachado or "Redação anterior.", md)
                self.assertEqual("~~" in md, tachado is not None)
        # o que só o Word lê não vale; o seletor que não é de classe simples retém
        self.assertNotIn("~~", r.converter(f"<!--[if gte mso 10]>{folha}<![endif]--><p class=velho>{TEXTO}</p>"))
        with self.assertRaisesRegex(r.Retida, "seletor de CSS"):
            r.converter(f"<style>div p.velho {{text-decoration:line-through}}</style><p class=velho>{TEXTO}</p>")

    def test_propriedades_do_word_nao_sao_da_pagina(self):
        html = (f"<p><span style='text-decoration:none;text-line-through:none'>{TEXTO}</span> <span style='mso-bidi-font-weight:bold'>nem</span> "
                "<span style='mso-bidi-font-style:italic'>isto</span> <span style='FONT-WEIGHT: bold'>mas</span> "
                "<span style='mso-x:y;font-style:italic'>sim</span></p>")
        self.assertEqual(r.converter(html), f"{TEXTO} nem isto **mas** *sim*")

    def test_tachado_que_o_leitor_de_markdown_nao_reconheceria(self):
        for html, md in (("<s>publicado em 04/12/</s>56.", "<del>publicado em 04/12/</del>56."),
                         ("<s>a) revogada; d</s>) Auditoria", "~~a) revogada; d~~) Auditoria"),
                         ("nº 1<s>(um)</s> e <s>dois</s>", "nº 1<del>(um)</del> e ~~dois~~"),
                         ("<s>R$ 1,00</s> <s>(um real)</s>.", "~~R$ 1,00~~ ~~(um real)~~.")):
            with self.subTest(html):
                self.assertIn(md, r.converter(f"<p>{TEXTO}</p><p>{html}</p>"))

    def test_nome_revogado_fica_tachado_no_titulo_antes_do_que_vale(self):
        md = r.converter(f"<p>CAPÍTULO VII</p><p><s>DA DISPONIBILIDADE</s></p><p>DA EXTINÇÃO DO CARGO</p><p>{TEXTO}</p>")
        self.assertIn("#### CAPÍTULO VII — ~~DA DISPONIBILIDADE~~ DA EXTINÇÃO DO CARGO\n", md)
        md = r.converter(f"<p>CAPÍTULO VII</p><p><s><b>DA DISPONIBILIDADE</b></s></p><p><b>DA EXTINÇÃO DO CARGO</b></p><p>{TEXTO}</p>")
        self.assertIn("#### CAPÍTULO VII — ~~DA DISPONIBILIDADE~~ DA EXTINÇÃO DO CARGO\n", md)

    def test_nome_revogado_sem_o_que_vale_nao_entra_no_titulo(self):
        md = r.converter(f"<p>CAPÍTULO VII</p><p><s>DA DISPONIBILIDADE</s></p><p>{TEXTO}</p>")
        self.assertIn("#### CAPÍTULO VII\n\n~~DA DISPONIBILIDADE~~\n\n", md)
        md = r.converter(f"<p>TÍTULO I</p><p><s>CAPÍTULO I</s></p><p>DAS DISPOSIÇÕES GERAIS</p><p>{TEXTO}</p>")
        self.assertNotIn("TÍTULO I — ~~CAPÍTULO I~~", md)

    def test_s_aberto_antes_do_fecho_do_span(self):
        self.assertIn("A) ~~**B)**~~ ~~Quadro auxiliar~~", r.converter(f"<p>{TEXTO}</p><p><span>A)<s></span> <b>B)</b> Quadro auxiliar</s></p>"))

    def test_retidas(self):
        casos = {
            "caractere de controle": f"<p>{TEXTO} �</p>",
            "marcação que o Markdown não representa: ol": f"<p>{TEXTO}</p><ol><li>um</li></ol>",
            "trecho oculto": f'<p>{TEXTO}</p><p style="display:none">segredo</p>',
            "texto vazio": "<p>curto</p>",
        }
        for motivo, html in casos.items():
            with self.subTest(motivo), self.assertRaisesRegex(r.Retida, motivo):
                r.converter(html)

    def test_tabela_desenhada_com_sinais_e_acento_grave(self):
        html = f"<p>{TEXTO}</p><div><font>-----------</font><br>SÍMBOLO | VALOR |<br>--------|-------|<br>DAS-1 | 10,00 | `rgãos e `rgão</div><table><tr><td>a|b</td><td>2</td></tr></table>"
        md = r.converter(html)
        self.assertIn("SÍMBOLO \\| VALOR \\|", md)
        self.assertIn("\\-----------", md)
        self.assertIn("\\`rgãos", md)
        self.assertNotRegex(md, "[\ue010-\ue012]")
        self.assertIn("| VALOR", r.converter(f"<p>{TEXTO}</p><p>SÍMBOLO | VALOR</p>"))  # sem a proteção, quando não é preciso

    def test_travessao_do_titulo(self):
        for nome in ("DA POLÍCIA", "DA UNIVERSIDADE — UDESC"):
            md = r.converter(f"<p>CAPÍTULO I<br>{nome}</p><p>{TEXTO}</p><p>O quadro — o atual — fica.</p>")
            self.assertIn("CAPÍTULO I — " + nome, md)
        self.assertFalse(r.mesmo_texto("<p>a — b</p>", "a b"))
        self.assertFalse(r.mesmo_texto("<p>a b</p>", "a — b"))  # fora do título, o travessão a mais não se aceita

    def test_negrito_que_cruza_com_outra_marca(self):
        html = f"<p><b><i>Etienne<b> Venturote</b>. </i>A MESA</b> {TEXTO}</p>"
        self.assertTrue(r.mesmo_texto(html, r.converter(html)))
        self.assertIn("**A MESA**", r.converter(f"<p><b>A MESA</b> {TEXTO}</p>"))  # o negrito só sai quando nada mais serve
        word = "<p><span>E<span style='mso-bidi-font-weight:bold;mso-bidi-font-style:\r\nitalic'>tienne</span></span> <b>A MESA</b> "
        md = r.converter(word + f"{TEXTO}</p><p>a<b>b <i>c</b></i></p>")
        self.assertTrue(r.mesmo_texto(word + f"{TEXTO}</p><p>ab c</p>", md))

    def test_o_cabecalho_html_nao_conta(self):
        self.assertEqual(r.converter(f'<html><head><meta content="AUTORIZA��O"></head><body><p>{TEXTO}</p></body></html>'), TEXTO)

    def test_marcacao_aceita_por_quem_chama(self):
        self.assertIn(TEXTO, r.converter(f"<pre>{TEXTO}</pre>", aceitos={"pre"}))

    def test_diagramacao_vira_paragrafo_e_dados_ficam(self):
        html = (f"<table><tr><td></td><td>{TEXTO}</td></tr></table>"
                "<table><tr><td>Cargo</td><td>Valor</td></tr><tr><td>Agente</td><td>10,00</td></tr></table>")
        md = r.converter(html, diagramacao=True)
        self.assertEqual(md.count("Agente"), 1)
        self.assertNotIn("<td></td>", md)
        self.assertTrue(md.startswith(TEXTO))


class Regravacao(unittest.TestCase):
    LEI = "Alterada pela Lei 1/2000\n\nArt. 1º O primeiro artigo.\n\nArt. 2º O segundo."

    def test_marca_de_tabela_solta(self):
        texto = "<p>Art. 1º Fica aprovado o quadro anexo, que esta Lei institui.</p>"
        quadro = "<table><tbody><tr><td>Cargo</td><td>Vagas</td></tr></tbody></table>"
        self.assertIn("<td>Vagas</td>", r.converter(texto + quadro + "<table> "))
        self.assertNotIn("<table", r.converter(texto + "<table><p>Florianópolis, 12 de julho de 2022.</p>"))
        with self.assertRaises(r.Retida):  # a tabela com linhas, sem fecho
            r.converter(texto + "<table><tr><td>Cargo</td></tr>")

    def test_comparar(self):
        self.assertEqual(r.comparar(self.LEI, self.LEI), "igual")
        self.assertEqual(r.comparar(self.LEI, self.LEI.replace("1º", "**1º**")), "mesmo texto")
        self.assertEqual(r.comparar("| A | B |\n| --- | --- |\n| 1 | x &amp; y |", "<table><tr><td><p>A</p></td><td>B</td></tr> <tr><td>1</td><td>x & y</td></tr></table>"), "mesmo texto")
        self.assertEqual(r.comparar("<table><tr><td>1</td></tr></table>", "<table><tr><td><del>1</del></td></tr></table>"), "só a forma")
        self.assertEqual(r.comparar("10 m2 de área.", "10 m<sup>2</sup> de área."), "só a forma")
        self.assertEqual(r.comparar(self.LEI, self.LEI.replace("O segundo.", "~~O segundo.~~")), "ordinais ou marcação")
        self.assertEqual(r.comparar("Art. 1o artigo de lei.", "Art. 1º artigo de lei."), "a página não traz 1 palavras do arquivo")
        self.assertEqual(r.comparar("Art. 1 artigo de lei.", "Art. 1º artigo de lei."), "ordinais ou marcação")
        self.assertEqual(r.comparar(self.LEI, self.LEI + "\n\n~~Art. 3º Revogado.~~"), "com texto novo")
        self.assertEqual(r.comparar("um\n\ndois", "dois\n\num"), "só a forma")

    def test_o_texto_dos_artigos_nao_pode_sumir(self):
        self.assertTrue(r.comparar(self.LEI, self.LEI.replace("O segundo.", "")).startswith("a página não traz"))

    def test_as_notas_de_cabecalho_podem_mudar(self):
        novo = self.LEI.replace("Alterada pela Lei 1/2000", "Alterada pelas Leis: 2/2001; 3/2002") + "\n\n~~Art. 3º Redação antiga.~~"
        self.assertEqual(r.comparar(self.LEI.replace("Alterada", "Link para a pesquisa das Leis: Alterada"), novo), "com texto novo")

    def test_a_palavra_so_redividida_nao_falta(self):
        self.assertEqual(r.falta("Diretor-Presidente de apoio", "Diretor Presi dente de apoio"), 0)
        self.assertEqual(r.falta("m<sup>3</sup> de gás", "m3 de gás"), 0)
        self.assertEqual(r.falta("valor de 100", "valor de 10"), 1)

    def test_novo_cabecalho(self):
        cab = 'titulo: "T"\nversao_texto: "v"\nfonte: "u"\nbaixado_em: 2026-10-12'
        self.assertEqual(r.novo_cabecalho(cab, [("revogada", True), ("anexos_transcritos", "1")], "2026-12-03"),
                         'titulo: "T"\nrevogada: true\nversao_texto: "v"\nfonte: "u"\nanexos_transcritos: "1"\nbaixado_em: 2026-12-03')

    def test_registro_refaz_so_as_proprias_entradas(self):
        with tempfile.TemporaryDirectory() as raiz:
            estaduais = os.path.join(raiz, "estaduais")
            os.makedirs(os.path.join(estaduais, "XX"))
            for nome in ("a.md", "b.md", "c.md"):
                with open(os.path.join(estaduais, "XX", nome), "w", encoding="utf-8") as f:
                    f.write(nome)
            registro = os.path.join(raiz, "registro.json")
            de_outra = {"path": "estaduais/XX/b.md", "sha256_md": "0", "estado": "outro", "motivo": "m", "evidencia": {"manifesto": "x"}}
            with open(registro, "w", encoding="utf-8") as f:
                json.dump({"pendentes": [de_outra]}, f)
            linha = {"estado": "e", "fonte": "u", "sha256_html": "1", "imagens": ["i"]}
            with mock.patch.object(r, "RAIZ_ESTADUAIS", estaduais), mock.patch.object(r, "REGISTRO", registro):
                pendentes = os.path.join(estaduais, "XX", "_pend.jsonl")
                r.registrar([{"path": f"estaduais/XX/{n}.md", **linha} for n in "cab"], pendentes, {"e": "motivo"}, "col.py", "2026-12-03")
                r.registrar([{"path": "estaduais/XX/a.md", **linha}], pendentes, {"e": "motivo"}, "col.py", "2026-12-04")
            with open(registro, encoding="utf-8") as f:
                dados = json.load(f)["pendentes"]
        self.assertEqual([i["path"] for i in dados], ["estaduais/XX/b.md", "estaduais/XX/a.md"])
        self.assertEqual(dados[0], de_outra)
        self.assertEqual(dados[1]["evidencia"]["detectado_por"], "releitura por col.py, 2026-12-03")

    def test_registro_refeito_guarda_o_lugar_de_cada_entrada(self):
        with tempfile.TemporaryDirectory() as raiz:
            estaduais = os.path.join(raiz, "estaduais")
            os.makedirs(os.path.join(estaduais, "XX"))
            for nome in ("a.md", "c.md", "d.md"):
                with open(os.path.join(estaduais, "XX", nome), "w", encoding="utf-8") as f:
                    f.write(nome)
            registro = os.path.join(raiz, "registro.json")
            de_outra = {"path": "estaduais/YY/z.md", "sha256_md": "0", "estado": "outro", "motivo": "m", "evidencia": {"manifesto": "x"}}
            with open(registro, "w", encoding="utf-8") as f:
                json.dump({"pendentes": []}, f)
            linha = {"estado": "e", "fonte": "u", "sha256_html": "1", "imagens": ["i"]}
            with mock.patch.object(r, "RAIZ_ESTADUAIS", estaduais), mock.patch.object(r, "REGISTRO", registro):
                pendentes = os.path.join(estaduais, "XX", "_pend.jsonl")
                r.registrar([{"path": f"estaduais/XX/{n}.md", **linha} for n in "ac"], pendentes, {"e": "motivo"}, "col.py", "2026-12-03")
                with open(registro, encoding="utf-8") as f:
                    dados = json.load(f)
                dados["pendentes"].append(de_outra)  # outra frente registrou depois
                with open(registro, "w", encoding="utf-8") as f:
                    json.dump(dados, f)
                with open(os.path.join(estaduais, "XX", "c.md"), "w", encoding="utf-8") as f:
                    f.write("c relido")
                r.registrar([{"path": f"estaduais/XX/{n}.md", **linha} for n in "acd"], pendentes, {"e": "motivo"}, "col.py", "2026-12-04")
            with open(registro, encoding="utf-8") as f:
                dados = json.load(f)["pendentes"]
        self.assertEqual([i["path"] for i in dados], ["estaduais/XX/a.md", "estaduais/XX/c.md", "estaduais/YY/z.md", "estaduais/XX/d.md"])
        self.assertEqual(dados[1]["sha256_md"], hashlib.sha256(b"c relido").hexdigest())


class TestListaNumerada(unittest.TestCase):
    def test_marcas_do_navegador(self):
        html = ('<ol type="a"><li>um</li><li style="list-style-type: upper-roman">dois</li></ol><ol start="27" type="A"><li>três</li><li></li></ol>'
                '<ul><li>solto</li></ul><ol><li value="4">quatro<ol type="i"><li>quinto</li></ol></li><li>seis</li></ol>')
        self.assertEqual(r.enumerar(html), '<div><div>a. um</div><div>II. dois</div></div><div><div>AA. três</div><div></div></div>'
                         '<ul><li>solto</li></ul><div><div>4. quatro<div><div>i. quinto</div></div></div><div>5. seis</div></div>')

    def test_lista_sem_marca(self):
        self.assertEqual(r.enumerar('<ol style="list-style: none"><li>um</li></ol>'), "<div><div>um</div></div>")


if __name__ == "__main__":
    unittest.main()
