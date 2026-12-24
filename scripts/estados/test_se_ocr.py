import gzip
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import se_ocr  # noqa: E402

LEXICO = frozenset("orcamento suplementares contrario estadual tuberculose declaracao vigente decreto governador estado sergipe credito dotacao "
                   "publicacao disposicoes revogam".split())
IT = {"numero": "5382", "data": "1982-06-22", "ementa": "Abre crédito suplementar ao vigente orçamento da Secretaria da Indústria."}
CORPO = ("DECRETO N° 5.382\n\nDE 22 DE JUNHO DE 1982\n\nAbre crédito suplementar ao vigente orçamento da Secretaria da Indústria.\n\n"
         "O GOVERNADOR DO ESTADO DE SERGIPE, no uso das atribuições que lhe confere a Constituição,\n\nDECRETA:\n\n"
         "**Art. 1º** Fica aberto o crédito suplementar ao vigente orçamento.\n\n**Art. 2º** Revogam-se as disposições em contrário.\n")


class TestSeOcr(unittest.TestCase):
    def test_junta_a_palavra_partida_pela_maquina(self):
        juntar = lambda t: se_ocr.juntar_partidas(t, LEXICO)  # noqa: E731
        self.assertEqual(juntar("no vigente orçamen to, em contrá rio"), "no vigente orçamento, em contrário")
        self.assertEqual(juntar("Créditos Suplemen tares do Esta dual"), "Créditos Suplementares do Estadual")
        self.assertEqual(juntar("orça men to"), "orça men to")  # três pedaços: o do meio não forma palavra com nenhum
        self.assertEqual(juntar("tubérculos e raízes"), "tubérculos e raízes")
        self.assertEqual(juntar("Lei 5.382 de claração"), "Lei 5.382 declaração")

    def test_carimbo(self):
        texto = "e Comércio\n\nExtraído do Portal de Legislação do Governo de Sergipe - LegisOn https://legislacao.se.gov.br/\n\nfim"
        self.assertEqual(se_ocr.CARIMBO.sub("", texto), "e Comércio\n\n\nfim")

    def conferir(self, corpo, minima=0.3, **it):
        medidas = {}
        with mock.patch.object(se_ocr.se, "lexico", lambda: LEXICO), mock.patch.object(se_ocr.se, "LEGIBILIDADE_MINIMA", minima):
            return se_ocr.conferir(corpo, IT | it, medidas), medidas

    def test_aceita_o_decreto_do_indice(self):
        motivo, medidas = self.conferir(CORPO)
        self.assertIsNone(motivo)
        self.assertEqual(medidas["sinais"], ["número", "data", "ementa"])

    def test_retem_o_de_outro_numero_e_o_sem_texto(self):
        outro = CORPO.replace("22 DE JUNHO", "23 DE JUNHO")
        self.assertRegex(self.conferir(outro, numero="5999")[0], "não traz dois destes dados")
        self.assertRegex(self.conferir("DECRETO")[0], "não tem texto")
        self.assertRegex(self.conferir(CORPO + "do Portal de Legislação do Governo\n")[0], "carimbo")

    def test_um_sinal_so_nao_basta(self):
        so_o_numero = CORPO.replace("22 DE JUNHO", "2Z DE JUNBO").replace("Abre crédito suplementar ao vigente orçamento da Secretaria da Indústria.", "Abra credlto suplemantar.")
        motivo, medidas = self.conferir(so_o_numero)
        self.assertEqual(medidas["sinais"], ["número"])
        self.assertRegex(motivo, "não traz dois destes dados")

    def test_o_comeco_ilegivel_retem(self):
        legivel = " ".join(["orçamento vigente do estado"] * 400)
        ruim = CORPO.replace("O GOVERNADOR", " ".join(["lagela ragulanantarra confaridas"] * 20) + "\n\nO GOVERNADOR") + legivel
        self.assertIsNone(self.conferir(CORPO + legivel)[0])
        self.assertRegex(self.conferir(ruim, minima=0.6)[0], "começo do texto")

    def test_nomeacao_sem_artigo(self):
        sem_artigo = CORPO.replace("**Art. 1º** Fica aberto", "Nomear membro titular com").replace("**Art. 2º** ", "")
        self.assertIsNone(self.conferir(sem_artigo)[0])
        self.assertRegex(self.conferir(sem_artigo.replace("DECRETA:", "x"))[0], "artigo")

    def test_a_leitura_guardada_nao_se_repete(self):
        with tempfile.TemporaryDirectory() as d:
            with gzip.open(os.path.join(d, "7.json.gz"), "wt", encoding="utf-8") as f:
                json.dump({"pdf": "7-a.pdf", "sha256": "", "paginas": [{"t": []}]}, f)
            with mock.patch.object(se_ocr.comum, "ocr_dupla", side_effect=AssertionError):
                self.assertEqual(se_ocr.leitura(d, 7, "/nao/existe.pdf"), [{"t": []}])

    def test_registro_distingue_a_imagem_da_camada(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(se_ocr.se, "RAIZ_ESTADUAIS", os.path.join(d, "estaduais")):
            md = os.path.join(d, "estaduais", "SE", "decretos", "1982", "dec-5382-1982-id1.md")
            os.makedirs(os.path.dirname(md))
            with open(md, "w", encoding="utf-8") as f:
                f.write("x")
            arquivo = {"caminho": "https://exemplo/a.pdf?assinatura"}
            se_ocr.se.anotar_no_manifesto(md, IT, arquivo, b"%PDF", {}, leitura="imagem")
            gravado = []
            with mock.patch.object(se_ocr.se.pendencias_integralidade, "ler", lambda raiz: []), \
                    mock.patch.object(se_ocr.se.pendencias_integralidade, "gravar", lambda raiz, registro, hoje: gravado.extend(registro)):
                self.assertEqual(se_ocr.se.registrar_pendencias("2026-12-24"), 1)
            self.assertEqual((gravado[0]["estado"], gravado[0]["motivo"]), ("texto_por_ocr_sem_revisao", se_ocr.se.MOTIVO_DA_IMAGEM))
            self.assertIn("se_ocr.py", gravado[0]["evidencia"]["regra"])


if __name__ == "__main__":
    unittest.main()
