"""A lista do Alepe Legis põe a situação e o aviso ao lado do nome. Até dezembro de 2026 essas linhas não eram lidas."""
import contextlib
import io
import tempfile
import unittest
from unittest.mock import patch

import pe


def linha(nome, publicacao, textos="<a href='texto.aspx?id=1&tipo=TEXTOORIGINAL'></a>"):
    return (
        '<tr>\r\n  <td class="td-nome-norma col-md-3">\r\n'
        f'    <span class="nome-norma">{nome}</span>\r\n'
        f'    <span class="publicacao">{publicacao}</span>\r\n  </td>\r\n'
        f'  <td class="textos">{textos}</td>\r\n'
        '  <td><div class="ementa-norma"><div class="fLeft">Dispõe sobre algo.</div></div></td>\r\n</tr>\r\n'
    )


COMUM = linha("<a href='texto.aspx?id=74130&tipo='''>Lei Ordinária n° 5.785</a>", "Publicada no DOE 28/12/1965")
REVOGADA = linha(
    "<a href='texto.aspx?id=39125&tipo='''>Lei Ordinária n° 5.783</a>",
    "Publicada no DOE 23/12/1965 <br /><span class='revogado'>Revogada </span>",
)
REGULAMENTADA = linha(
    "<a href='texto.aspx?id=10727&tipo='''>Lei Ordinária n° 6.123</a>",
    "Publicada no DOE 13/03/1973 <br /><span class='regulamentado'>Regulamentada </span>",
)
INCONSTITUCIONAL = linha(
    "<a href='texto.aspx?id=4176&tipo='''>Lei Ordinária n° 10.256</a>",
    "Publicada no DOE 31/12/1988 <br /><span class='regulamentado'>Declarada Inconstitucional </span>",
)
REVOGADA_COM_AVISO = linha(
    "<a href='texto.aspx?id=2043&tipo='''>Lei Ordinária n° 10.651</a><span class='update warning'>Aguardando atualização</span>",
    "Publicada no DOE 26/11/1991 <br /><span class='revogado'>Revogada </span>",
)
SEM_ARQUIVO = linha("Lei Ordinária n° 6.134", "Publicada no DOE 06/09/1968", "<div class='sprite txt-original inativo'></div>")


class ListaComSituacao(unittest.TestCase):
    def test_le_todas_as_linhas_com_a_situacao_e_o_aviso(self):
        lidas = list(pe.linhas(COMUM + REVOGADA + REGULAMENTADA + INCONSTITUCIONAL + REVOGADA_COM_AVISO, "1"))
        self.assertEqual(
            [(x["id"], x["nome"], x["publicacao"], x["situacao"], x["aviso"]) for x in lidas],
            [
                ("74130", "Lei Ordinária n° 5.785", "Publicada no DOE 28/12/1965", "", ""),
                ("39125", "Lei Ordinária n° 5.783", "Publicada no DOE 23/12/1965", "Revogada", ""),
                ("10727", "Lei Ordinária n° 6.123", "Publicada no DOE 13/03/1973", "Regulamentada", ""),
                ("4176", "Lei Ordinária n° 10.256", "Publicada no DOE 31/12/1988", "Declarada Inconstitucional", ""),
                ("2043", "Lei Ordinária n° 10.651", "Publicada no DOE 26/11/1991", "Revogada", "Aguardando atualização"),
            ],
        )
        self.assertTrue(all(x["ementa"] == "Dispõe sobre algo." and x["textos"] == ["TEXTOORIGINAL"] for x in lidas))

    def test_norma_sem_arquivo_e_dita_e_nao_entra_no_indice(self):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            self.assertEqual([x["id"] for x in pe.linhas(COMUM + SEM_ARQUIVO, "1")], ["74130"])
        self.assertIn("na lista sem arquivo: Lei Ordinária n° 6.134, Publicada no DOE 06/09/1968", saida.getvalue())

    def test_linha_em_forma_nova_para_a_coleta(self):
        nova = COMUM.replace('<span class="publicacao">', '<em>novo</em><span class="publicacao">')
        with self.assertRaisesRegex(ValueError, "a lista tem 2 normas e só 1 foram lidas"):
            list(pe.linhas(REVOGADA + nova, "1"))


ORIGINAL = """<div id="divTexto"><p>LEI Nº 17.708, DE 31 DE MARÇO DE 2022.</p><p>Autoriza a transferência que especifica.</p>
<p>Art. 1º Fica o Estado autorizado a transferir os recursos.</p></div>"""
OUTRO_ATO = """<div id="divTexto"><p>LEI Nº 17.810, DE 9 DE JUNHO DE 2022.</p><p>Institui benefício continuado para familiares.</p>
<p>Art. 1º Fica instituído o benefício continuado.</p></div>"""


class TextoDaFonte(unittest.TestCase):
    def test_letras_do_mac(self):
        errado = "LEI N¼ 18.139, DE 18 DE JANEIRO DE 2023. Disp›e sobre a organiza\x8d‹o; fun\x8d‹o, a\x8d‹o, ra\x8da, pre\x8do \xa0 AUDIæNCIA"
        certo = "LEI Nº 18.139, DE 18 DE JANEIRO DE 2023. Dispõe sobre a organização; função, ação, raça, preço \xa0 AUDIÊNCIA"
        self.assertEqual(pe.letras_do_mac(errado), certo)
        self.assertEqual(pe.letras_do_mac(certo), certo)
        for texto in ("Seção “única” – art. 1º", "um \x8d solto", errado + " então"):
            self.assertEqual(pe.letras_do_mac(texto), texto)

    def test_ponto_antes_do_numero_da_epigrafe(self):
        item = {"id": "14389", "tipo": "6", "nome": "Decreto do Executivo n° 24.864", "publicacao": "Publicada no DOE 07/11/2002"}
        corpo = "DECRETO Nº .24.864, DE 06 DE NOVEMBRO DE 2002.\n\nArt. 1º Fica alterado o decreto."
        self.assertEqual(pe.identidade_do_texto(item, corpo)[1], "2002-11-06")
        with self.assertRaises(ValueError):
            pe.identidade_do_texto(item, corpo.replace("Nº .24", "Nº 1.24"))

    def test_versao_atualizada_de_outro_ato_cede_a_original(self):
        item = {
            "id": "62473", "tipo": "1", "ano": "2022", "nome": "Lei Ordinária n° 17.708", "situacao": "Revogada", "aviso": "",
            "publicacao": "Publicada no DOE 01/04/2022", "ementa": "Autoriza a transferência.", "textos": ["TEXTOATUALIZADO", "TEXTOORIGINAL"],
        }

        def baixa(url, timeout):
            return 200, (ORIGINAL if url.endswith("TEXTOORIGINAL") else OUTRO_ATO).encode(), "text/html; charset=utf-8"

        with tempfile.TemporaryDirectory() as raiz:
            pastas = lambda uf, pasta, ano, slug: (f"{raiz}/{uf}/{pasta}/{ano}/{slug}.md", f"{raiz}/{uf}/_fonte/{slug}.html.gz")  # noqa: E731
            with patch.object(pe, "RAIZ_ESTADUAIS", raiz), patch.object(pe, "caminhos", pastas), patch.object(pe.rede, "get", baixa):
                self.assertEqual(pe.processar(item)[0], "ok")
            with open(f"{raiz}/PE/leis-ordinarias/2022/lei-17708-2022-id62473.md", encoding="utf-8") as f:
                texto = f.read()
        for trecho in ('versao_texto: "original"', "tipo=TEXTOORIGINAL", 'revogada: true\nsituacao: "Revogada"', "LEI Nº 17.708",
                       "não traz a epígrafe deste ato"):
            self.assertIn(trecho, texto)
        self.assertNotIn("17.810", texto)


if __name__ == "__main__":
    unittest.main()
