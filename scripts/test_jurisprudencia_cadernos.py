"""Cadernos de súmulas do STF e do STJ em seções, com o que o CNJ sabe de mais novo, e os precedentes abertos do STJ."""
import csv
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_jurisprudencia as coletor  # noqa: E402

STF = """SÚMULA 86
Não está sujeito ao impôsto de consumo automóvel usado, trazido do exte-
rior pelo proprietário. (Superada)
Data de Aprovação
Sessão Plenária de 13/12/1963
Referência Legislativa
Lei nº 2.974/1956, art. 3º, "b"; e art.
4º.
Decreto nº 26.149/1949, art. 2º.
Precedentes RE 41879
Publicações: DJ de 01/10/1959
RTJ 10/586

RE 49535 EI
Publicação: DJ de 13/09/1962"""

STJ = """Súmula 212
DIREITO TRIBUTÁRIO - COMPENSAÇÃO

Enunciado

A COMPENSAÇÃO DE CREDITOS TRIBUTARIOS NÃO PODE SER DEFERIDA EM AÇÃO
CAUTELAR.

A Primeira Seção, na sessão de 11 de maio de 2005, deliberou pela
ALTERAÇÃO do enunciado da Súmula n. 212.
REDAÇÃO ANTERIOR (decisão de 23/09/1998, DJ 02/10/1998, PG. 250):
A COMPENSAÇÃO NÃO PODE SER DEFERIDA POR MEDIDA LIMINAR.

Órgão Julgador

PRIMEIRA SEÇÃO

Data da Decisão

11/05/2005

Fonte

DJ DATA:23/05/2005 PG:00371
RSSTJ VOL.:00015 PG:00401

Excerto dos Precedentes Originários

"A embargante buscava o sucesso da tese que

Página 921 de 2847

admite a compensação em mandado de segurança." (REsp 2404 MS, Rel.

Ministro CLAUDIO SANTOS, julgado em 24/04/1990

"Esta Corte já firmou o entendimento."

Precedentes

REsp 676678 RS 2004/0086677-0 Decisão:18/11/2004

DJ DATA:06/12/2004 PG:00338"""


class Cadernos(unittest.TestCase):
    def test_verbete_do_stf(self):
        s = coletor.secoes_do_caderno("stf", STF)
        self.assertEqual(list(s), ["Enunciado", "Data de aprovação", "Referência legislativa", "Precedentes"])
        self.assertEqual(s["Enunciado"], "Não está sujeito ao impôsto de consumo automóvel usado, trazido do exterior pelo proprietário. (Superada)")
        self.assertEqual(s["Referência legislativa"], 'Lei nº 2.974/1956, art. 3º, "b"; e art. 4º.  \nDecreto nº 26.149/1949, art. 2º.')
        self.assertEqual(s["Precedentes"], "RE 41879  \nPublicações: DJ de 01/10/1959  \nRTJ 10/586\n\nRE 49535 EI  \nPublicação: DJ de 13/09/1962")

    def test_verbete_do_stj_com_o_enunciado_do_cnj(self):
        cnj = "A compensação de créditos tributários não pode ser deferida em ação cautelar."
        s = coletor.secoes_do_caderno("stj", STJ, cnj)
        self.assertEqual(s["Enunciado"], cnj)
        self.assertEqual(s["Observação"].split("\n\n"), [
            "A Primeira Seção, na sessão de 11 de maio de 2005, deliberou pela ALTERAÇÃO do enunciado da Súmula n. 212.",
            "REDAÇÃO ANTERIOR (decisão de 23/09/1998, DJ 02/10/1998, PG. 250):", "A COMPENSAÇÃO NÃO PODE SER DEFERIDA POR MEDIDA LIMINAR."])
        self.assertEqual(s["Assunto"], "DIREITO TRIBUTÁRIO - COMPENSAÇÃO")
        self.assertEqual(s["Excerto dos precedentes originários"].split("\n\n"), [
            '"A embargante buscava o sucesso da tese que admite a compensação em mandado de segurança." (REsp 2404 MS, Rel. '
            "Ministro CLAUDIO SANTOS, julgado em 24/04/1990", '"Esta Corte já firmou o entendimento."'])
        self.assertEqual(s["Precedentes"], "REsp 676678 RS 2004/0086677-0 Decisão:18/11/2004  \nDJ DATA:06/12/2004 PG:00338")

    def test_o_enunciado_do_cnj_so_entra_no_lugar_do_que_e_igual_a_ele(self):
        self.assertEqual(coletor.secoes_do_caderno("stj", STJ, "Outro enunciado.")["Enunciado"],
                         "A COMPENSAÇÃO DE CREDITOS TRIBUTARIOS NÃO PODE SER DEFERIDA EM AÇÃO CAUTELAR.")
        colado = STJ.replace("CAUTELAR.\n\nA Primeira", "CAUTELAR. (*) A Primeira")
        s = coletor.secoes_do_caderno("stj", colado, "A compensação de créditos tributários não pode ser deferida em ação cautelar.")
        self.assertTrue(s["Observação"].startswith("A Primeira Seção"), s["Observação"])

    def test_vigencia_pelo_caderno_e_depois_dele_pelo_cnj(self):
        def cabecalho(tribunal, corpo, registro=None):
            numero = re.search(r"\d+", corpo)[0]
            texto = coletor.documento_do_caderno(tribunal, numero, "Súmula", f"Súmula nº {numero}", "https://x", corpo, registro, "2026-10-15")
            return dict(re.findall(r"(?m)^(\w+): (.*)$", texto.split("\n---\n")[0]))
        superada = cabecalho("stf", STF)
        self.assertEqual((superada["situacao"], superada["revogada"], superada["data"]), ('"Superada"', "true", "1963-12-13"))
        alterada = cabecalho("stj", STJ, {"tese": "", "situacao": "Vigente"})
        self.assertEqual((alterada["situacao"], alterada["revogada"]), ('"Alterada"', "false"))
        cancelada = cabecalho("stj", STJ, {"tese": "", "situacao": "Cancelado"})
        self.assertEqual((cancelada["situacao"], cancelada["revogada"]),
                         ('"Cancelada, segundo o Banco Nacional de Precedentes do CNJ"', "true"))
        citada = STJ.replace("pela\nALTERAÇÃO do enunciado da Súmula n. 212", "pelo\nCANCELAMENTO da Súmula n. 21")
        self.assertNotIn("situacao", cabecalho("stj", citada))


class PrecedentesSTJ(unittest.TestCase):
    CAMPOS = ("sequencialPrecedente", "tipoPrecedente", "numeroPrecedente", "situacao", "dataJulgamento", "teseFirmada",
              "numeroRepercussaoGeralSTF", "descricaoRepercussaoGeral")

    def coletar(self, tmp, *linhas):
        pasta = Path(tmp) / "_fonte/stj"
        pasta.mkdir(parents=True, exist_ok=True)
        with open(pasta / "Temas.csv", "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows([self.CAMPOS, *linhas])
        (pasta / "Temas.csv.json").write_text(json.dumps({"url": "https://x/temas.csv", "last_modified": "2026-12-21"}), encoding="utf-8")
        with patch.object(coletor, "RAIZ", tmp):
            return coletor.stj_precedentes(None)

    def test_cada_tipo_na_sua_pasta_e_o_andamento_de_fora(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.coletar(
                tmp, ("1", "Tema", "1", "Julgado", "2008-01-01", "Tese.", "", ""), ("2", "IAC", "1", "Admitido", "", "", "", ""),
                ("3", "PUIL", "1", "Julgado", "", "", "", ""), ("4", "", "1470", "Julgado", "", "", "", ""),
                ("5", "", "1475", "Relevância reconhecida", "", "", "", ""), ("6", "Controvérsia", "1", "Pendente", "", "", "", ""),
                ("7", "SIRDR", "1", "Deferida", "", "", "", ""))["ok"], 5)
            self.assertEqual(sorted(p.relative_to(Path(tmp) / "stj").as_posix() for p in (Path(tmp) / "stj").rglob("*.md")), [
                "assuncao-de-competencia/iac-1.md", "relevancia/tema-1475.md", "repetitivos/tema-1.md", "repetitivos/tema-1470.md",
                "uniformizacao/puil-1.md"])

    def test_tipo_novo_na_fonte_para_a_coleta(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(RuntimeError, "tipo novo"):
            self.coletar(tmp, ("1", "Tema novo", "1", "", "", "", "", ""))

    def test_linhas_do_mesmo_tema_so_acrescentam_o_que_muda(self):
        with tempfile.TemporaryDirectory() as tmp:
            linhas = [("9", "Tema", "8", "Julgado", "2008-01-01", "Tese.", n, d) for n, d in (("10", "Primeiro."), ("20", "Segundo."))]
            self.coletar(tmp, *linhas)
            documento = Path(tmp) / "stj/repetitivos/tema-8.md"
            corpo = documento.read_text(encoding="utf-8")
            self.assertEqual(corpo.count("### teseFirmada"), 1)
            self.assertEqual(re.findall(r"### numeroRepercussaoGeralSTF\n\n(\d+)", corpo), ["10", "20"])
            documento.write_text(corpo.replace("baixado_em: ", "baixado_em: 2020-01-01 #"), encoding="utf-8")
            self.assertEqual(self.coletar(tmp, *linhas), {"ok": 0, "pulado": 1})  # só a data da coleta mudou


if __name__ == "__main__":
    unittest.main()
