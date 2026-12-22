"""Banco Nacional de Precedentes do CNJ: texto limpo, versões guardadas e nada regravado sem mudança."""
import io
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


class SemEspera:
    def esperar(self):
        pass


def pagina(*registros):
    return {"resultados": list(registros), "total": len(registros)}


class Texto(unittest.TestCase):
    def test_html_vira_paragrafo_e_a_frase_quebrada_fica_inteira(self):
        self.assertEqual(coletor.paragrafos_bnp("<p>É devida a <b>indeniza&ccedil;&atilde;o</b><br>por dano moral.</p><br>I - prova;<br>II - nexo."),
                         "É devida a indenização por dano moral.\n\nI - prova;\n\nII - nexo.")

    def test_a_quebra_escrita_por_extenso_tambem_e_quebra(self):
        self.assertEqual(coletor.paragrafos_bnp("Primeira frase.\\r\\nSegunda frase."), "Primeira frase.\n\nSegunda frase.")

    def test_o_que_o_markdown_leria_como_marcacao_fica_literal(self):
        self.assertEqual(coletor.paragrafos_bnp("1. Tese [sic] com *asterisco*"), "1\\. Tese \\[sic\\] com \\*asterisco\\*")

    def test_endereco_sozinho_e_no_meio_da_frase(self):
        self.assertEqual(coletor.paragrafos_bnp("https://www.tjsp.jus.br/a?b=1"), "[Inteiro teor](https://www.tjsp.jus.br/a?b=1)")
        self.assertEqual(coletor.paragrafos_bnp("Veja https://www.tjsp.jus.br/a_b."), "Veja <https://www.tjsp.jus.br/a_b>.")

    def test_nao_informado_e_vazio(self):
        for vazio in (None, "", "<p></p>", "Não informado", "nao informada.", ".", "-----"):
            self.assertEqual(coletor.paragrafos_bnp(vazio), "")
        self.assertEqual(coletor.paragrafos_bnp("Relatório.\n.\n(...)\nVoto."), "Relatório.\n\n(...)\n\nVoto.")


class Documento(unittest.TestCase):
    TEMA = {"id": "tjsp-irdr-7", "orgao": "TJSP", "tipo": "IRDR", "nr": 7, "questao": "Cabe a multa?", "tese": "Cabe.",
            "situacao": "Transitado em julgado", "ultimaAtualizacao": "02/03/2024", "highlight": {"tese": "x"}, "historico": [1]}

    def test_incidente_com_acordao_cortado_na_fonte(self):
        ementa = {"tipo": "Ementa de Mérito", "texto": "A" * 4000, "titulo": "Ementa"}
        repetida = {"tipo": "Decisão de Admissão", "texto": "Cabe."}
        texto = coletor.documento_bnp("IRDR", "TJSP", coletor.versoes_bnp(self.TEMA),
                                      {"relator": "Des.  Fulana", "textos": [ementa, repetida, {"tipo": "Vazio", "texto": None}]})
        self.assertIn('titulo: "IRDR nº 7 do TJSP"', texto)
        self.assertIn('relator: "Des. Fulana"', texto)
        self.assertIn("pesquisa?orgao=tjsp&tipo=IRDR&nr=7", texto)
        self.assertEqual(re.findall("(?m)^## (.*)$", texto), ["Questão", "Tese", "Situação", "Ementa de mérito", "Registro original do CNJ"])
        self.assertIn("que o corta em 4.000 caracteres", texto)
        self.assertNotIn("highlight", texto)
        self.assertNotIn("historico", texto)
        self.assertNotIn("revogada:", texto)  # o incidente cancelado não firma tese, mas não é norma revogada

    def test_enunciado_cancelado_no_cnj(self):
        texto = coletor.documento_bnp("SUM", "TJPE", [{"id": "tjpe-sum-3", "orgao": "TJPE", "tipo": "SUM", "nr": 3, "tese": "Enunciado.",
                                                       "situacao": "Cancelado"}], {})
        self.assertIn("revogada: true", texto)
        self.assertIn("## Enunciado\n\nEnunciado.\n", texto)

    def test_aspas_do_windows_no_registro_cru_saem_escapadas(self):
        registro = {"id": "tjrr-irdr-3", "orgao": "TJRR", "tipo": "IRDR", "nr": 3, "situacao": "Admitido",
                    "tese": "É nulo o contrato de \x93pirâmide financeira\x94."}
        texto = coletor.documento_bnp("IRDR", "TJRR", [registro], {})
        self.assertIn("contrato de “pirâmide financeira”.", texto)
        self.assertNotRegex(texto, "[\x7f-\x9f]")
        self.assertEqual(json.loads(texto.split("```json\n")[1].split("\n```")[0]), registro)

    def test_as_decisoes_da_mesma_acao_saem_da_mais_nova_para_a_mais_velha(self):
        cautelar = {"id": "stf-adi-1", "nr": 1, "tese": "Liminar.", "ultimaAtualizacao": "10/02/1996"}
        merito = {"id": "stf-adi-1", "nr": 1, "tese": "Mérito.", "ultimaAtualizacao": "05/04/2001"}
        documento = f"```json\n{json.dumps(merito)}\n```\n"
        self.assertEqual([v["tese"] for v in coletor.versoes_bnp(cautelar, documento)], ["Mérito.", "Liminar."])
        self.assertEqual(len(coletor.versoes_bnp({**merito, "tese": " Mérito. ", "situacao": "Outra"}, documento)), 1)


class Coleta(unittest.TestCase):
    PUIL = {"id": "tnu-puil-1", "orgao": "TNU", "tipo": "PUIL", "nr": 1, "tese": "Tese original", "situacao": "Ativo"}

    def coletar(self, resposta, **k):
        with patch.object(coletor.urllib.request, "urlopen", return_value=io.BytesIO(json.dumps(resposta).encode())):
            return coletor.bnp(SemEspera(), "TNU", ["PUIL"], **k)

    def test_versao_nova_preserva_a_antiga_e_consulta_identica_nao_regrava(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(coletor, "RAIZ", tmp):
            self.assertEqual(self.coletar(pagina(self.PUIL)), {"ok": 1, "pulado": 0})
            capturada = (Path(tmp) / "_fonte/bnp/tnu-puil/pagina-1.json").read_bytes()
            nova = pagina({**self.PUIL, "tese": "Tese atualizada", "ultimaAtualizacao": "01/02/2026"})
            self.assertEqual(self.coletar(nova, atualizar=True), {"ok": 1, "pulado": 0})
            documento = Path(tmp) / "tnu/uniformizacao/puil-1.md"
            corpo = documento.read_text(encoding="utf-8")
            self.assertIn("## Tese\n\nTese atualizada\n", corpo)
            self.assertIn("Tese original", corpo.partition("## Registro anterior do CNJ")[2])
            self.assertEqual([p.read_bytes() for p in (Path(tmp) / "_fonte/bnp-capturas").glob("*.json")], [capturada])
            self.assertEqual(self.coletar(nova, atualizar=True), {"ok": 0, "pulado": 1})
            self.assertEqual(corpo, documento.read_text(encoding="utf-8"))

    def test_o_documento_da_fonte_do_tribunal_fica_como_esta(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(coletor, "RAIZ", tmp):
            proprio = Path(tmp) / "tnu/uniformizacao/puil-1.md"
            proprio.parent.mkdir(parents=True)
            proprio.write_text('---\ntitulo: "x"\n---\n', encoding="utf-8")
            self.assertEqual(self.coletar(pagina(self.PUIL)), {"ok": 0, "pulado": 1})
            self.assertEqual(proprio.read_text(encoding="utf-8"), '---\ntitulo: "x"\n---\n')

    def test_registro_de_outro_tribunal_e_pagina_incompleta_param_a_coleta(self):
        for resposta, erro in ((pagina({**self.PUIL, "orgao": "STF"}), "fora do filtro"), ({"resultados": [], "total": 3}, "antes do total")):
            with tempfile.TemporaryDirectory() as tmp, patch.object(coletor, "RAIZ", tmp), self.assertRaisesRegex(RuntimeError, erro):
                self.coletar(resposta)

    def test_so_os_tribunais_que_cadastram_precedente_guardado(self):
        parametros = {"gruposEspecies": [{"id": 1, "especies": ["IRDR", "CT", "IAC"]}, {"id": 2, "especies": ["CT"]}],
                      "orgaos": [{"sigla": "TJSP", "grupoEspecies": 1}, {"sigla": "TRE-SP", "grupoEspecies": 2}]}
        with tempfile.TemporaryDirectory() as tmp, patch.object(coletor, "RAIZ", tmp), \
                patch.object(coletor.urllib.request, "urlopen", return_value=io.BytesIO(json.dumps(parametros).encode())):
            self.assertEqual(coletor.tribunais_bnp(SemEspera()), {"TJSP": ["IRDR", "IAC"]})


if __name__ == "__main__":
    unittest.main()
