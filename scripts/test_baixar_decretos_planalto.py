"""Decretos do Planalto (baixar_decretos_planalto.py) e registro das lacunas (registrar_lacunas_federais.py)."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_decretos_planalto as planalto  # noqa: E402
import pendencias_integralidade  # noqa: E402
import registrar_lacunas_federais as lacunas  # noqa: E402

CABECA = ('<html><head><title>D1</title><style>p{x:y}</style></head><body><!-- Up --><table><tr><td><img src="Brastra.gif"></td>'
          '<td>Presid&ecirc;ncia da Rep&uacute;blica<br>Casa Civil</td></tr></table>')
FECHO = ("<p>Bras&iacute;lia, 6 de junho de 2013; 192<sup>o</sup> da Independ&ecirc;ncia e 125<u><sup>o</sup></u> da Rep&uacute;blica.</p>"
         "<p>DILMA ROUSSEFF<br><i>Guido Mantega</i></p><p>Este texto n&atilde;o substitui o publicado no DOU de 7.6.2013</p>")


def pagina(notas="", corpo="", fim="", preambulo="A PRESIDENTA DA REP&Uacute;BLICA</strong> , no uso da atribui&ccedil;&atilde;o que lhe confere o art. 84,"):
    return (f'{CABECA}<p align="center"><strong>DECRETO N&ordm; 8.025, DE 6 DE JUNHO DE 2013</strong></p><table><tr><td>{notas}</td>'
            "<td><p>Altera o Decreto n&ordm; 4.892, de 2003, para os fins do art. 16 da Lei Complementar n&ordm; 95, de 1998.</p></td></tr></table>"
            f"<p><strong>{preambulo}</p><p><strong>DECRETA</strong> :</p>"
            f'<p>Art. 1<sup>o</sup> {corpo or "O Decreto n<strike>&ordm;</strike> 4.892, de 2003, passa a vigorar com altera&ccedil;&otilde;es."}</p>'
            f"<p>Art. 2 &ordm; Este Decreto entra em vigor na data de sua publica&ccedil;&atilde;o.</p>{FECHO}{fim}"
            "<script>var f5 = '<p>x</p>';</script><p>N&atilde;o remover!</p></body></html>")


D = {"norma": "DEC-8025-2013-06-06", "tipo": "DEC-n", "numero": "8025", "normaNome": "Decreto nº 8.025 de 06/06/2013", "id": "1", "ementa": "Altera."}
INFO = {"nome": "Decreto", "data": "2013-06-06", "urn": "urn:lex:br:federal:decreto:2013-06-06;8025", "slug": "dec-8025-2013-06-06", "md": "x.md"}
URL = "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8025.htm"


class Pagina(unittest.TestCase):
    def test_lei_com_as_partes_vetadas_promulgadas_depois(self):
        lei = pagina(fim='<table><tr><td><img src="../LEIS/QUADRO/Brastra.gif"></td><td>Presid&ecirc;ncia</td></tr></table><p>LEI N&ordm; 8.025, DE 6 '
                         'DE JUNHO DE 2013</p><p>Fa&ccedil;o saber que eu promulgo as seguintes partes vetadas:</p>').replace("DECRETO N&ordm;", "LEI N&ordm;")
        corpo, nota, imagens = planalto.corpo_da_pagina(lei, "8025", "LEI")
        self.assertTrue(corpo.startswith("**LEI Nº 8.025, DE 6 DE JUNHO DE 2013**"), corpo[:80])
        self.assertIn("as seguintes partes vetadas", corpo)
        self.assertEqual((nota, imagens), (None, 0))  # o segundo brasão não é imagem do texto
        with self.assertRaisesRegex(ValueError, "epígrafe"):
            planalto.corpo_da_pagina(lei, "8025", "LEI COMPLEMENTAR")

    def test_data_errada_no_indice(self):
        d = planalto.federal.com_a_data_certa({**D, "norma": "DEC-13162-2026-12-13", "numero": "13162", "dataassinatura": "13/12/2026",
                                               "normaNome": "Decreto nº 13.162 de 13/12/2026"})
        info = planalto.federal.montar(d)
        self.assertEqual((info["slug"], info["data"], info["urn"]),
                         ("dec-13162-2026-11-12", "2026-11-12", "urn:lex:br:federal:decreto:2026-12-13;13162"))
        texto, _, _ = planalto.documento(d, info, pagina().replace("8.025, DE 6 DE JUNHO DE 2013", "13.162, DE 12 DE NOVEMBRO DE 2026"), URL)
        self.assertIn('\ntitulo: "Decreto nº 13.162 de 12/11/2026"\n', texto)
        self.assertIn('\nobservacao_fonte: "A base do Senado data o decreto de 13/12/2026, ', texto)
        self.assertIs(planalto.federal.com_a_data_certa(D), D)

    def test_endereco_segue_a_pasta_de_cada_mandato(self):
        base = planalto.BASE
        self.assertEqual(planalto.endereco("8025", 2013), base + "_ato2011-2014/2013/decreto/d8025.htm")
        self.assertEqual(planalto.endereco("6041", 2007), base + "_ato2007-2010/2007/decreto/d6041.htm")
        self.assertEqual(planalto.endereco("5296", 2004), base + "_ato2004-2006/2004/decreto/d5296.htm")
        self.assertEqual(planalto.endereco("4176", 2002), base + "decreto/2002/d4176.htm")
        self.assertEqual(planalto.endereco("3048", 1999), base + "decreto/d3048.htm")

    def test_o_texto_comeca_na_epigrafe_e_perde_a_navegacao(self):
        corpo, nota, imagens = planalto.corpo_da_pagina(pagina("<p>Texto para impress&atilde;o.</p><p>Up</p><p>(Vig&ecirc;ncia)</p>"), "8.025")
        self.assertTrue(corpo.startswith("**DECRETO Nº 8.025, DE 6 DE JUNHO DE 2013**\n\nAltera o Decreto nº 4.892"), corpo[:200])
        for fora in ("Casa Civil", "impressão", "Up", "Vigência", "remover", "f5"):
            self.assertNotIn(fora, corpo)
        self.assertIsNone(nota)
        self.assertEqual(imagens, 0)  # o brasão fica antes da epígrafe

    def test_ordinais_e_pontuacao(self):
        corpo, _, _ = planalto.corpo_da_pagina(pagina(), "8.025")
        self.assertIn("**A PRESIDENTA DA REPÚBLICA**, no uso", corpo)
        self.assertIn("**Art. 1º** O Decreto nº 4.892", corpo)
        self.assertIn("**Art. 2º** Este Decreto", corpo)
        self.assertIn("192º da Independência e 125º da República", corpo)

    def test_decreto_revogado_perde_o_risco_e_ganha_a_nota(self):
        for escrita, nota in (("Revogado pelo Decreto n&ordm; 11.585, de 2023", "Revogado pelo Decreto nº 11.585, de 2023"),
                              ("(Revogado pelo Decreto n&ordm; 4.693, de 8.5.2003)", "Revogado pelo Decreto nº 4.693, de 8.5.2003"),
                              ("Revogado pleo Decreto n&ordm; 10.473/2020", "Revogado pelo Decreto nº 10.473/2020"),
                              ("Revogado pelo Decreto de 25 de abril de 1991 Texto para impress&atilde;o", "Revogado pelo Decreto de 25 de abril de 1991")):
            corpo, achada, _ = planalto.corpo_da_pagina(pagina(f"<p>{escrita}</p>", "<strike>Fica alterado o Decreto.</strike>"), "8.025")
            self.assertEqual(achada, nota)
            self.assertNotIn("~~", corpo)
            self.assertNotIn("Revogado", corpo)

    def test_revogacao_de_um_artigo_nao_revoga_o_decreto(self):
        corpo, nota, _ = planalto.corpo_da_pagina(
            pagina(corpo="<strike>Texto antigo.</strike> (Revogado pelo Decreto n&ordm; 8.852, de 2016)"), "8.025")
        self.assertIsNone(nota)
        self.assertIn("~~Texto antigo.~~", corpo)

    def test_pagina_de_outro_decreto(self):
        with self.assertRaisesRegex(ValueError, "epígrafe"):
            planalto.corpo_da_pagina(pagina(), "8.026")


class Documento(unittest.TestCase):
    def test_data_da_epigrafe_tem_de_ser_a_do_indice(self):
        with self.assertRaisesRegex(ValueError, "não confere"):
            planalto.documento(D, {**INFO, "data": "2013-07-06"}, pagina(), URL)

    def test_cabecalho(self):
        texto, imagens, faltam = planalto.documento(D, INFO, pagina("<p>Revogado pelo Decreto n&ordm; 11.585, de 2023</p>"), URL)
        self.assertIn("\nrevogada: true\nobservacao_fonte: \"Revogado pelo Decreto nº 11.585, de 2023. O Planalto risca", texto)
        self.assertIn(f'\nversao_texto: "original"\nurn: "{INFO["urn"]}"\nfonte: "{URL}"\n', texto)
        self.assertEqual((imagens, faltam), (0, []))
        self.assertNotIn("forca_legal_fonte", texto)
        texto, _, _ = planalto.documento(D, INFO, pagina(), URL, forca=["NotInForce"])
        self.assertIn('\nrevogada: null\nforca_legal_fonte: "[\\"NotInForce\\"]"\nfonte_metadados: "https://normas.leg.br/api/public/normas?urn=', texto)

    def test_anexo_em_arquivo_proprio(self):
        ancora = ('<p><a href="Anexos/AND8025.htm#i">Anexo I</a> <a href="Anexos/AND8025.htm#ii">Anexo II</a> <a href="Anexos/T1.pdf">PDF</a> '
                  '<a href="Anexos/T1.doc">Word</a> <a href="../Ret/RetD8025.doc">Retifica&ccedil;&atilde;o</a> <a href="D9.htm#anexo">Outro</a></p>')
        self.assertEqual(planalto.anexos_a_parte(ancora), ["Anexos/AND8025.htm", "Anexos/T1.doc"])
        anexo = (b"<html><body><p>ANEXO I</p><img src='a.gif'><table><tr><td rowspan=2><p>Cargo </p></td><td> <p>Quantidade de cargos</p></td></tr>"
                 b"<tr><td><p>25 cargos em comiss\xe3o</p></td></tr></table></body></html>")
        texto, imagens, faltam = planalto.documento(D, INFO, pagina(fim=ancora.split(" <a href=\"Anexos/T1.pdf")[0] + "</p>"), URL,
                                                    lambda nome: (anexo, "text/html; charset=windows-1252"))
        self.assertIn('\nanexos_transcritos: "AND8025.htm"\n', texto)
        self.assertIn('<td rowspan="2">Cargo</td><td>Quantidade de cargos</td></tr><tr><td>25 cargos em comissão</td>', texto)
        self.assertEqual((imagens, faltam), (1, []))
        self.assertNotIn(planalto.MARCA_DE_IMAGEM, texto)

    def test_anexo_que_nao_se_le(self):
        def falha(nome):
            raise ValueError("HTTP 404")
        fim = '<p><a href="Anexo/VI.htm">Anexo VI</a></p>'
        with self.assertRaisesRegex(ValueError, "VI.htm: HTTP 404"):
            planalto.documento(D, INFO, pagina(fim=fim), URL, falha)
        texto, _, faltam = planalto.documento(D, INFO, pagina(fim=fim), URL, falha, anexo_pendente=True)
        self.assertEqual(faltam, ["VI.htm"])
        self.assertIn('\nanexos_nao_transcritos: "VI.htm"\n', texto)

    def test_anexo_que_a_pagina_nao_traz(self):
        corpo = "Fica aprovada, na forma do Anexo a este Decreto, a Estrutura Regimental do Minist&eacute;rio."
        with self.assertRaisesRegex(ValueError, "não traz o anexo"):
            planalto.documento(D, INFO, pagina(corpo=corpo), URL)
        _, _, faltam = planalto.documento(D, INFO, pagina(corpo=corpo), URL, anexo_pendente=True)
        self.assertEqual(len(faltam), 1)


class Registro(unittest.TestCase):
    def test_entra_a_lacuna_nova_e_sai_a_resolvida(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            for n in ("a", "b", "c"):
                (raiz / "federal/decretos/2013").mkdir(parents=True, exist_ok=True)
                (raiz / f"federal/decretos/2013/{n}.md").write_text(n)
            linha = lambda n, **k: json.dumps({"path": f"federal/decretos/2013/{n}.md", "url": "u", "sha256_html": "0", **k}) + "\n"  # noqa: E731
            anexos, imagens = raiz / "federal/_anexo_pendente.jsonl", raiz / "federal/_conteudo_visual_pendente.jsonl"
            anexos.write_text(linha("a", anexos=["VI.htm"]) + linha("ausente"))
            imagens.write_text(linha("b", imagens=2) + linha("c", imagens=1))
            outra = {"path": "federal/decretos/2013/c.md", "sha256_md": "0" * 64, "estado": "x", "motivo": "m", "evidencia": {"manifesto": "outro"}}
            pendencias_integralidade.gravar(raiz, [outra], "2026-12-21")
            novos, retirados = lacunas.atualizar(raiz, "2026-12-21")
            self.assertEqual([(x["path"][-4:], x["estado"]) for x in novos],
                             [("a.md", "suplemento_ausente_na_transcricao"), ("b.md", "conteudo_visual_sem_transcricao")])
            self.assertEqual(novos[0]["sha256_md"], hashlib.sha256(b"a").hexdigest())
            self.assertEqual(novos[0]["evidencia"]["trecho"], {"anexos": ["VI.htm"]})
            self.assertEqual(retirados, [])
            (raiz / "federal/decretos/2013/b.md").write_text("b, gravado de novo")
            self.assertEqual(lacunas.atualizar(raiz, "2026-12-21"), ([], []))
            self.assertEqual(pendencias_integralidade.carregar(raiz)["federal/decretos/2013/b.md"]["sha256_md"],
                             hashlib.sha256("b, gravado de novo".encode()).hexdigest())
            anexos.write_text("")
            self.assertEqual(lacunas.atualizar(raiz, "2026-12-21"), ([], ["federal/decretos/2013/a.md"]))
            self.assertEqual(sorted(pendencias_integralidade.carregar(raiz)), ["federal/decretos/2013/b.md", "federal/decretos/2013/c.md"])

    def test_o_marcador_sem_o_anexo_entra_e_sai_quando_o_anexo_chega(self):
        nota = "Os anexos estão publicados no DO de 29.12.1992, págs. 18229/18232."
        for texto, marcadores in (("Art. 1º\n\n&lt;&lt;ANEXOS>>\n", ["ANEXOS"]), (f"&lt;&lt;Anexo I>>\n\n<<Tabela >>\n\n{nota}\n", ["Anexo I", "Tabela"]),
                                  ("&lt;&lt;ANEXO>>\n\n" + "RELAÇÃO NOMINAL " * 20, []),
                                  ("&lt;&lt;ANEXO>>, CLBR, ANO 1852, VOL 01, TABELA (MODELO N. 06)\n\n" + "MODELO Nº 7 " * 20, ["ANEXO"]), ("&lt;&lt;Verba Especial>>\n", []), ("Art. 1º\n", [])):
            self.assertEqual(lacunas.marcadores_sem_anexo(texto), marcadores)
        with tempfile.TemporaryDirectory() as pasta:
            raiz = Path(pasta)
            md = raiz / "federal/leis-ordinarias/1992/lei-8547-1992-12-28.md"
            md.parent.mkdir(parents=True)
            md.write_text('---\nfonte: "https://normas.leg.br/?urn=x"\n---\n&lt;&lt;ANEXOS>>\n', encoding="utf-8")
            pendencias_integralidade.gravar(raiz, [], "2026-12-23")
            novos, _ = lacunas.atualizar(raiz, "2026-12-23")
            self.assertEqual([(x["path"], x["evidencia"]["fonte"]) for x in novos],
                             [("federal/leis-ordinarias/1992/lei-8547-1992-12-28.md", "https://normas.leg.br/?urn=x")])
            pendencias_integralidade.carregar(raiz)
            md.write_text("---\n---\n&lt;&lt;ANEXOS>>\n\n" + "Tabela com os cargos. " * 20, encoding="utf-8")
            self.assertEqual(lacunas.atualizar(raiz, "2026-12-23"), ([], ["federal/leis-ordinarias/1992/lei-8547-1992-12-28.md"]))


if __name__ == "__main__":
    unittest.main()
