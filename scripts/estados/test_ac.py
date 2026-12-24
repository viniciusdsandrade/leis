import contextlib
import gzip
import hashlib
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac  # noqa: E402

PAGINA = """<div id="body-law"><p><b>{epigrafe}</b></p><p>Dispõe sobre a coleta.</p><p><s>Art. 1º Redação antiga da norma.</s></p>
<p>Art. 1º Redação nova da norma, dada por outra lei.</p><p>Rio Branco-Acre, 15 de setembro de 1987.</p><span
 id="texto_publicado_doe">Este texto não substitui o publicado no DOE de 16/09/1987</span>{anexos}</div>
<div id="modal_informacao"><table><tr><th colspan="2">{titulo}</th></tr><tr><td>Publicação</td><td>16/09/1987</td></tr>
<tr><td>Ementa</td><td>Dispõe sobre a coleta.</td></tr><tr><td>Alterações</td><td>{alteracoes}</td></tr></table></div>"""


def pagina(epigrafe="LEI N. 865, DE 15 DE SETEMBRO DE 1987", titulo="Lei Ordinária nº 865, de 15/09/1987", alteracoes="", anexos=""):
    return PAGINA.format(epigrafe=epigrafe, titulo=titulo, alteracoes=alteracoes, anexos=anexos)


class TestAc(unittest.TestCase):
    def test_le_a_ficha(self):
        ato = ac.ler(pagina(alteracoes="Revogada pela Lei nº 900 , de 1º de Julho de 1988."))
        self.assertEqual((ato["tipo"], ato["numero"], ato["letra"], ato["data"]), ("lei ordinaria", "865", "", "1987-09-15"))
        self.assertEqual((ato["publicacao"], ato["ementa"]), ("16/09/1987", "Dispõe sobre a coleta."))
        self.assertEqual(ato["nota"], "Este texto não substitui o publicado no DOE de 16/09/1987")

    def test_numero_com_letra(self):
        self.assertEqual(ac.ler(pagina(titulo="Lei Ordinária nº 318 - A, de 03/03/1970"))["letra"], "A")

    def test_id_que_nao_existe(self):
        self.assertIsNone(ac.ler(pagina(titulo="Lei Complementar nº , de")))

    def test_titulo_que_nao_se_le_e_erro(self):
        with self.assertRaisesRegex(ValueError, "não se lê"):
            ac.ler(pagina(titulo="Lei Ordinária nº 865/1987"))

    def test_anexos(self):
        linha = '<table><tr class="x"><td>Anexo Único</td><td><a href="https://legis.ac.gov.br/anexos/1/a.pdf">baixar</a></td></tr></table>'
        self.assertEqual(ac.ler(pagina(anexos=linha))["anexos"], [("Anexo Único", "https://legis.ac.gov.br/anexos/1/a.pdf")])

    def test_revogada_so_quando_o_ato_inteiro_foi(self):
        self.assertTrue(ac.revogada("Revogada pela Lei nº 865 , de 15 de Setembro de 1987."))
        self.assertTrue(ac.revogada("Modificada pela Lei nº 5, de 1º de Maio de 1970. Revogada pela Lei nº 9, de 2 de Maio de 1971."))
        self.assertIsNone(ac.revogada("Modificada pela Lei nº 4.396, de 19 de Agosto de 2024."))
        self.assertIsNone(ac.revogada(""))

    def test_situacao_sem_espaco_solto(self):
        self.assertEqual(ac.situacao("Revogada pela Lei nº 318 - A , de 03 de Março de 1970."), "Revogada pela Lei nº 318-A, de 03 de Março de 1970.")

    def test_epigrafe(self):
        ato = ac.ler(pagina())
        md, imagens = ac.texto(ato, "https://legis.ac.gov.br/detalhar/18")
        self.assertIsNone(ac.confere_epigrafe(md, ato))
        self.assertIn("~~Art. 1º Redação antiga da norma.~~", md)
        self.assertEqual(imagens, [])
        self.assertIn("outro ato", ac.confere_epigrafe(md, ato | {"numero": "866"}))
        self.assertIn("outra data", ac.confere_epigrafe(md, ato | {"data": "1988-09-15"}))

    def test_situacao_no_arquivo_publicado(self):
        ato = ac.ler(pagina(alteracoes="Revogada pela Lei nº 900 , de 1º de Julho de 1988."))
        url = "https://legis.ac.gov.br/detalhar/18"
        do_legis = f'---\ntitulo: "x"\nementa: "e"\nsituacao: null\nrevogada: null\nfonte: "{url}"\n---\n# x\n\ncorpo\n\n---\nfim\n'
        self.assertEqual(ac.com_situacao(do_legis, ato, url), '---\ntitulo: "x"\nementa: "e"\nsituacao: "Revogada pela Lei nº 900, de 1º de Julho de '
                         f'1988."\nrevogada: true\nfonte: "{url}"\n---\n# x\n\ncorpo\n\n---\nfim\n')
        do_sapl = '---\nementa: "e"\nfonte: "https://sapl.al.ac.leg.br/norma/576"\n---\n# x\n'
        novo = ac.com_situacao(do_sapl, ato, url)
        self.assertIn(f'revogada: true\nsituacao_url: "{url}"\nfonte: "https://sapl', novo)
        self.assertEqual(ac.com_situacao(novo, ato, url), novo)
        self.assertEqual(ac.com_situacao(do_sapl, ac.ler(pagina()), url), do_sapl)

    def test_so_entra_o_que_o_acervo_nao_tem(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ac, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")):
            os.makedirs(os.path.join(d, "estaduais", "AC", "leis-ordinarias", "1987"))
            with gzip.open(os.path.join(d, "18.html.gz"), "wb") as f:
                f.write(pagina().encode("utf-8"))
            resultado, detalhe = ac.processar(18, d, ac.do_acervo(), False)
            self.assertEqual((resultado, detalhe), ("nova", None))
            with open(os.path.join(d, "estaduais", "AC", "leis-ordinarias", "1987", "a.md"), "w", encoding="utf-8") as f:
                f.write('---\nnumero: "865"\ndata: ""\n---\n')  # a norma sem data está na pasta do ano
            self.assertEqual(ac.processar(18, d, ac.do_acervo(), False), ("já no acervo", None))

    def test_letra_que_so_o_estilo_mostra(self):
        corpo = '<ol start="2" style="margin-left:0cm;list-style-type: lower-alpha;"><li><span>o prazo;</span></li><li>a forma.</li></ol>'
        self.assertEqual(ac.com_as_letras(corpo), "<div>b) <span>o prazo;</span></div><div>c) a forma.</div>")
        self.assertIn("<ol>", ac.com_as_letras("<ol><li>sem estilo</li></ol>"))

    def test_no_lugar_do_ocr(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ac, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")):
            pasta = os.path.join(d, "estaduais", "AC", "leis-ordinarias", "1987")
            os.makedirs(pasta)
            with gzip.open(os.path.join(d, "18.html.gz"), "wb") as f:
                f.write(pagina().encode("utf-8"))
            cabecalho = '---\ntitulo: "x"\nnumero: "865"\ndata: 1987-09-15\nfonte: "https://sapl.al.ac.leg.br/norma/7"\n---\n# x\n\n'
            for nome, corpo in (("ocr", ac.AVISO_OCR + "Art. 1° Redaçào nova da norna.\n"), ("longo", ac.AVISO_OCR + "tabela de vencimentos " * 80), ("texto", "Art. 1º Redação.\n")):
                with open(os.path.join(pasta, nome + ".md"), "w", encoding="utf-8") as f:
                    f.write(cabecalho + corpo)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(ac.no_lugar_do_ocr(d, d, True), {"trocada": 1, "mantida": 1})
            with open(os.path.join(pasta, "ocr.md"), encoding="utf-8") as f:
                novo = f.read()
            self.assertIn('fonte: "https://legis.ac.gov.br/detalhar/18"', novo)
            self.assertIn("A Assembleia tem o ato escaneado: https://sapl.al.ac.leg.br/norma/7", novo)
            self.assertIn("Redação nova da norma", novo)
            self.assertNotIn("OCR", novo)

    def test_codigos_da_fonte(self):
        self.assertEqual(ac.legivel("\uf0b7 Lei\nPPA 2024-2027 \uf0b2 7\nA \uf0de B"), "• Lei\nPPA 2024-2027 ◈ 7\nA ⇒ B")
        self.assertEqual(ac.legivel("PolíƟca cienơ\uf0deca, Quali\uf0decar"), "Política científica, Qualificar")

    def test_anexos_no_fim_do_ato(self):
        velho = '---\ntitulo: "x"\nfonte: "https://legis.ac.gov.br/detalhar/9"\n---\n# x\n\n**Art. 1º** Texto do ato.\n'
        plano = "ANEXO I\nA tabela de vencimentos do quadro permanente dos servidores do Estado do Acre em vigor.\n"
        blocos = "> Aviso.\n\nPágina 1 da camada textual do PDF:\n\n```text\n" + plano + "```\n"
        anexos, imagens = [("Anexo I.pdf", "https://legis.ac.gov.br/anexos/9/a_0.pdf"), ("Mapa.pdf", "https://legis.ac.gov.br/anexos/9/b_0.pdf")], []
        with mock.patch.object(ac, "extrair_camada_textual", lambda bruto: (blocos, plano)), mock.patch.object(ac, "imagens_alem_de", lambda *a: imagens):
            def so_o_primeiro(url):
                return b"%PDF" if "a_0" in url else None

            novo, pendentes = ac.com_anexos(velho, anexos, so_o_primeiro)
            self.assertEqual([(p[0], p[1]) for p in pendentes], [("anexo_em_arquivo_sem_transcricao", "Mapa.pdf")])
            self.assertIn("\n## Anexo da fonte: Anexo I.pdf\n", novo)
            self.assertIn("A tabela de vencimentos do quadro permanente", novo)
            self.assertIn('\nanexos_nao_transcritos: "1: Mapa.pdf (o portal não entrega o arquivo)"\n---\n# x', novo)
            self.assertEqual(ac.com_anexos(novo, anexos, so_o_primeiro), (novo, pendentes))  # refeito, sai igual e com as mesmas pendências
            com_hash = velho.replace("\n---\n", '\nsha256_texto: "' + "0" * 64 + '"\n---\n')
            mudado = ac.com_anexos(com_hash, anexos[:1], lambda url: b"%PDF")[0]
            self.assertIn(hashlib.sha256(mudado.split("# x\n\n", 1)[1].encode("utf-8")).hexdigest(), mudado)
            ja = velho.rstrip("\n") + "\n\n" + plano
            self.assertEqual(ac.com_anexos(ja, anexos[:1], lambda url: b"%PDF"), (ja, []))  # o PDF repete o que está no ato
            imagens.append((1, "600x400"))
            _, pendentes = ac.com_anexos(velho, anexos[:1], lambda url: b"%PDF")
            self.assertEqual(pendentes[0][0], "conteudo_visual_sem_transcricao")


if __name__ == "__main__":
    unittest.main()
