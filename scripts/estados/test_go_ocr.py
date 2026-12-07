"""O texto por OCR dos atos de Goiás que a página traz só com a epígrafe e a ementa: a trava média, o Markdown que o ato
ganha e a pendência, que muda de estado mas fica no registro, fora do progresso."""
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.path.dirname(os.path.abspath(__file__))]
import go_ocr  # noqa: E402
import pendencias_integralidade  # noqa: E402

URL = "https://legisla.casacivil.go.gov.br/api/v1/arquivos/10509"
OCR = ("> Texto obtido por OCR a partir de PDF escaneado; pode conter erros de reconhecimento.\n\n"
       "ESTADO DE GOIAZ\n\nDECRETO-LEI N° 003, DE 27 DE NOVEMBRO DE 1937\n\nRevoga a Lei n.º 133, de 10 de junho de 1937.\n\n"
       "O Governador do Estado de Goiaz, usando das suas atribuições, decreta:\n\n"
       "**Art. 1º** Fica revogada a Lei n.º 133, de 10 de junho de 1937.\n\n**Art. 2º** Revogam-se as disposições em contrário.")
CAMPOS = {"numero": "003", "data": "1937-11-27", "ementa": "Revoga a Lei n.º 133, de 10 de junho de 1937."}
MD = ('---\ntitulo: "Decreto-Lei nº 003, de 27/11/1937"\nuf: "GO"\ntipo: "Decreto-Lei"\nnumero: "003"\ndata: 1937-11-27\n'
      'ementa: "Revoga a Lei n.º 133, de 10 de junho de 1937."\nversao_texto: "compilada (Legisla Goiás)"\n'
      'fonte: "https://legisla.casacivil.go.gov.br/pesquisa_legislacao/102910"\nbaixado_em: 2026-10-13\n---\n'
      '# Decreto-Lei nº 003, de 27/11/1937\n\nDECRETO-LEI N° 003, DE 27 DE NOVEMBRO DE 1937\n\n'
      'Revoga a Lei n.º 133, de 10 de junho de 1937.\n\n(D.O. de 28-11-1937)\n')


def entrada(caminho, estado=go_ocr.ANTES, anexos=({"nome": "texto do ato", "url": URL},), md=MD):
    return {"path": caminho, "sha256_md": hashlib.sha256(md.encode()).hexdigest(), "estado": estado, "motivo": "m",
            "evidencia": {"manifesto": "estaduais/GO/_anexos_pendentes.jsonl", "sha256_manifesto": "0" * 64,
                          "fonte": "https://legisla.casacivil.go.gov.br/pesquisa_legislacao/102910", "sha256_fonte": "1" * 64,
                          "trecho": {"anexos": list(anexos)}}}


class TravaTests(unittest.TestCase):
    def medir(self, corpo, vocab=None):
        m = go_ocr.medir(CAMPOS, corpo, set(go_ocr.palavras(corpo)) if vocab is None else vocab)
        return m, go_ocr.falhas(m)

    def test_texto_do_ato_passa(self):
        m, falhas = self.medir(OCR)
        self.assertEqual(falhas, [])
        self.assertTrue(m["ocr"] and m["numero_no_inicio"] and m["data_por_extenso"] and m["tem_artigo"])

    def test_cada_criterio_reprova(self):
        casos = {
            "o texto não veio por OCR": go_ocr.AVISO_DO_CONVERSOR.sub("", OCR),
            "sem o número no começo": OCR.replace("N° 003", "N° 004"),
            "sem a data por extenso": OCR.replace("27 DE NOVEMBRO", "28 DE NOVEMBRO"),
            "sem artigo": re.sub(r"\*\*Art\. \dº\*\* ", "", OCR),
            "com epígrafe de outro ato": OCR + "\n\nLEI Nº 140, DE 2 DE DEZEMBRO DE 1937\n\nDispõe sobre outra coisa.",
            "longe da ementa": OCR.replace("Revoga a Lei n.º 133, de 10 de junho de 1937.", "Xyz.").replace(
                "Fica revogada a Lei n.º 133, de 10 de junho de 1937.", "Fica."),
        }
        for falha, corpo in casos.items():
            self.assertIn(falha, self.medir(corpo)[1], falha)
        self.assertIn("palavras conhecidas abaixo de 85%", self.medir(OCR, vocab=set())[1])

    def test_a_propria_epigrafe_nao_conta_como_de_outro_ato(self):
        corpo = OCR.replace("DECRETO-LEI N° 003, DE 27 DE NOVEMBRO DE 1937", "DECRETO-LEI N° 3, DE 27 DE NOVEMBRO DE 1937")
        self.assertEqual(self.medir(corpo)[0]["outras_epigrafes"], [])


class ArquivoTests(unittest.TestCase):
    def test_texto_do_ato_ou_o_unico_arquivo(self):
        outro = {"nome": "Baixar arquivo", "url": URL + "9"}
        self.assertEqual(go_ocr.arquivo_do_ato(entrada("x.md", anexos=(outro, {"nome": "texto do ato", "url": URL}))), URL)
        self.assertEqual(go_ocr.arquivo_do_ato(entrada("x.md", anexos=(outro,))), URL + "9")
        self.assertIsNone(go_ocr.arquivo_do_ato(entrada("x.md", anexos=(outro, dict(outro, url=URL + "8")))))


class MarkdownTests(unittest.TestCase):
    def test_arquivo_aviso_e_secao(self):
        novo = go_ocr.novo_markdown(MD, URL, OCR)
        cabecalho, _, corpo = novo[4:].partition("\n---\n")
        linhas = cabecalho.split("\n")
        self.assertEqual(linhas[linhas.index('fonte: "https://legisla.casacivil.go.gov.br/pesquisa_legislacao/102910"') + 1],
                         f'arquivo: "{URL}"')
        titulo, aviso, pagina = corpo.split("\n\n")[:3]
        self.assertEqual((titulo, aviso, pagina), ("# Decreto-Lei nº 003, de 27/11/1937", go_ocr.AVISO,
                                                   "DECRETO-LEI N° 003, DE 27 DE NOVEMBRO DE 1937"))
        self.assertRegex(aviso, r"^>\s*Texto obtido por OCR\b")  # o aviso que o MCP do acervo repassa
        self.assertIn("(D.O. de 28-11-1937)\n\n## Texto do ato\n\nESTADO DE GOIAZ", corpo)
        self.assertEqual(corpo.count("Texto obtido por OCR"), 1)
        self.assertTrue(novo.endswith("Revogam-se as disposições em contrário.\n"))


class AplicarTests(unittest.TestCase):
    PASSA = "estaduais/GO/decretos-lei/1937/dl-003-1937-id102910.md"
    REPROVADO = "estaduais/GO/decretos-lei/1937/dl-004-1937-id102911.md"
    OUTRO = "estaduais/GO/leis-ordinarias/2020/lei-1-2020-id1.md"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.tmp.name
        for caminho in (self.PASSA, self.REPROVADO, self.OUTRO):
            os.makedirs(os.path.dirname(os.path.join(r, caminho)), exist_ok=True)
            with open(os.path.join(r, caminho), "w", encoding="utf-8") as f:
                f.write(MD)
        self.registro = [entrada(self.REPROVADO), entrada(self.OUTRO, estado="anexo_em_arquivo_sem_transcricao"),
                         entrada(self.PASSA)]
        pendencias_integralidade.gravar(r, self.registro, "2026-12-03")
        cache = os.path.join(r, "estaduais/GO/_fonte/textos-do-ato")
        os.makedirs(cache)
        self.patches = [mock.patch.object(go_ocr, "RAIZ", r), mock.patch.object(go_ocr, "CACHE", cache),
                        mock.patch.object(go_ocr, "MEDIDAS", os.path.join(cache, "medidas.jsonl")),
                        mock.patch.object(go_ocr, "MANIFESTO", os.path.join(r, "estaduais/GO/_ocr_sem_revisao.jsonl"))]
        for p in self.patches:
            p.start()
        with open(go_ocr.no_cache(URL, ".md"), "w", encoding="utf-8") as f:
            f.write(OCR)
        medidas = go_ocr.medir(CAMPOS, OCR, set(go_ocr.palavras(OCR)))
        with open(go_ocr.MEDIDAS, "w", encoding="utf-8") as f:
            for caminho, falhas in ((self.PASSA, []), (self.REPROVADO, ["sem artigo"])):
                f.write(json.dumps(dict(path=caminho, arquivo=URL, sha256_arquivo="2" * 64, situacao="convertido",
                                        **medidas, falhas=falhas)) + "\n")

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def aplicar(self):
        with mock.patch("builtins.print"):
            go_ocr.aplicar()
        return pendencias_integralidade.ler(self.tmp.name)

    def test_so_o_que_passa_muda_de_estado_e_fica_no_registro(self):
        registro = self.aplicar()
        self.assertEqual([e["path"] for e in registro], [self.REPROVADO, self.OUTRO, self.PASSA])
        self.assertEqual(registro[:2], self.registro[:2])
        e = registro[2]
        with open(os.path.join(self.tmp.name, self.PASSA), "rb") as f:
            bruto = f.read()
        self.assertEqual((e["estado"], e["sha256_md"]), (go_ocr.ESTADO, hashlib.sha256(bruto).hexdigest()))
        self.assertIn("## Texto do ato", bruto.decode())
        self.assertEqual((e["evidencia"]["manifesto"], e["evidencia"]["arquivo"], e["evidencia"]["sha256_fonte"]),
                         ("estaduais/GO/_ocr_sem_revisao.jsonl", URL, "1" * 64))
        with open(go_ocr.MANIFESTO, "rb") as f:
            manifesto = f.read()
        self.assertEqual(e["evidencia"]["sha256_manifesto"], hashlib.sha256(manifesto).hexdigest())
        self.assertEqual([json.loads(x)["path"] for x in manifesto.decode().splitlines()], [self.PASSA])
        with open(os.path.join(self.tmp.name, self.REPROVADO), encoding="utf-8") as f:
            self.assertEqual(f.read(), MD)

    def test_aplicar_de_novo_nao_muda_nada(self):
        primeiro = self.aplicar()
        with open(os.path.join(self.tmp.name, self.PASSA), encoding="utf-8") as f:
            md = f.read()
        self.assertEqual(self.aplicar(), primeiro)
        with open(os.path.join(self.tmp.name, self.PASSA), encoding="utf-8") as f:
            self.assertEqual(f.read(), md)

    def test_ato_que_mudou_desde_o_registro_fica_como_esta(self):
        with open(os.path.join(self.tmp.name, self.PASSA), "a", encoding="utf-8") as f:
            f.write("\nmudou")
        registro = self.aplicar()
        self.assertEqual(registro[2]["estado"], go_ocr.ANTES)


if __name__ == "__main__":
    unittest.main()
