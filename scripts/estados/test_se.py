"""Os decretos de Sergipe no LegisOn, sem rede: o índice em CSV, o cache do detalhe e do PDF, os sinais de que o texto é
o do decreto, a camada de OCR da fonte e o Markdown."""
import gzip
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.path.dirname(os.path.abspath(__file__))]
import comum  # noqa: E402
import se  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

CSV = ("\ufeffTipo de Ato|Número|Ementa|Tags|Consolidado|Data do Ato|Data de Publicação|Data de Cadastro\r\n"
       "Decreto Numerado|1478|Altera o inciso I do art. 1º do Decreto nº 570.|Ato Original|NÃO|09/06/2025|10/06/2025|"
       "10/06/2025\r\n"
       'Decreto Numerado|391|"Regulamenta o Plano\r\nde Metas  do Servidor. "|Ato Original, Ato Consolidado|SIM|23/08/2023|'
       "24/08/2023|24/08/2023\r\n"
       "Decreto Numerado|7011|Abre crédito.|Ato Original|NÃO|11/06/0195|11/06/1985|21/01/2026\r\n"
       "Decreto Numerado|1572|Declara de utilidade pública.||NÃO|06/10/2025|07/10/2025|08/10/2025\r\n"
       "Decreto Numerado|1572|Declara de utilidade pública.|Ato Original|NÃO|06/10/2025|07/10/2025|07/10/2025\r\n"
       "Decreto Numerado|Anexo30949|Anexo.|Ato Original|NÃO|11/01/2018|12/01/2018|01/03/2022\r\n"
       "Decreto Numerado|20250|Abre crédito.|Ato Original|NÃO|27/11/2001|01/01/1901|08/03/2022\r\n").encode("utf-8")
CARIMBO = "Extraído do Portal de Legislação do Governo de Sergipe - LegisOn https://legislacao.se.gov.br/\n"
DIGITAL = ("                    GOVERNO DO ESTADO\n"
           "             DECRETO Nº 1.478\n"
           "         DE 09 DE JUNHO DE 2025\n\n"
           "                         Altera o inciso I do art. 1º do Decreto nº 570, de 24 de\n"
           "                         janeiro de 2024, e dá providências correlatas.\n\n"
           "        O GOVERNADOR DO ESTADO DE SERGIPE, no uso das atribuições que lhe são\n"
           "conferidas nos termos do art. 84 da Constituição Estadual;\n\n"
           "          D E C R E T A:\n\n"
           "        Art. 1º Fica alterado o inciso I do art. 1º do Decreto nº 570, de 24 de janeiro de 2024.\n\n"
           "                                    1\n\n" + CARIMBO + "\f"
           "        Art. 2º Este Decreto entra em vigor na data de sua publicação.\n\n"
           "        Aracaju, 09 de junho de 2025; 204º da Independência e 137º da República.\n\n"
           "                       FÁBIO MITIDIERI\n" + CARIMBO + "\f")
EMENTA_OCR = ("Abre, em favor da Secretaria de Estado do Planejamento crédito suplementar no valor de Cr$ 200.000.000 para "
              "reforço de dotação consignada no vigente Orçamento.")
OCR = ("                     G O V E R N O OE SERGIPE\n\n"
       "                         DECRETO\n"
       "                  DE 05 DESeTeWBRODE 1985\n\n"
       "            Abre, em favor da Secretaria de Estado do Plane jamento crédito suplementar no valor de &$\n"
       "            200.000.000 para reforço de dotação consignada no vigente Orçamento.\n\n"
       "     0 GOVERNADOR DO ESTADO DE SERGIPE, no uso das atribuições que lhe são conferidas,\n"
       "                DECRETA:\n"
       "          Art. 19 - Fica aberto, em favor da Secretaria de Estado do Planejamento, crédito suplementar.\n"
       "          Art. 29 - Este Decreto entrará em vigor na data de sua publicação.\n" + CARIMBO + "\f")
VISION = "GOVERNO DE SERGIPE\nDECRETO Nº7.208\nDE 05 DESETEMBRODE 1985\nDECRETA:\nArt. 1º - Fica aberto\n"
LISTA = ("page   num  type   width height color comp bpc  enc interp  object ID x-ppi y-ppi size ratio\n"
         "--------------------------------------------------------------------------------------------\n"
         "   1     0 image    2480  3508  gray    1   1  jbig2  no        10  0   300   300  120K  11%\n"
         "   1     1 smask    2480  3508  gray    1   8  image  no        10  0   300   300  1.0K  1%\n"
         "   2     2 image     100   100  rgb     3   8  jpeg   no        20  0   300   300 5.0K  17%\n")
INFO = ("Page    1 size: 595.276 x 841.89 pts (A4)\nPage    1 rot:  0\n"
        "Page    2 size: 595.276 x 841.89 pts (A4)\nPage    2 rot:  0\n")
ARQUIVO = {"caminho": "https://api.staging.pge.se.gov.br/minio/legisonprd/uploads/atos/37186/DN-1478-2025.pdf"
                      "?X-Amz-Expires=3600&X-Amz-Signature=abc", "nomeArquivo": "DN-1478-2025.pdf"}
DETALHE = {"success": True, "statusCode": 200, "data": {
    "id": 37186, "numero": "1478", "dataAto": "2025-06-09T00:00:00", "disponivel": True, "arquivo": ARQUIVO,
    "arquivoAtualizadoPdf": None}}


def item(numero="1478"):
    return next(it for it in se.ler_indice(CSV) if it["numero"] == numero)


class RedeFalsa:
    def __init__(self, *respostas):
        self.respostas, self.pedidos = list(respostas), []

    def get(self, url, accept="*/*", tentativas=4, timeout=120):
        self.pedidos.append(url)
        resposta = self.respostas.pop(0)
        if isinstance(resposta, Exception):
            raise resposta
        return resposta


class ComCache(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = raiz = os.path.join(self.tmp.name, "estaduais")  # a raiz do acervo é a pasta temporária
        for alvo, valor in ((se, "RAIZ_ESTADUAIS"), (comum, "RAIZ_ESTADUAIS")):
            p = mock.patch.object(alvo, valor, raiz)
            p.start()
            self.addCleanup(p.stop)
        p = mock.patch.object(se, "CACHE", os.path.join(raiz, "SE", "_fonte", "legison"))
        p.start()
        self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(se.PARAR.clear)

    def rede(self, *respostas):
        falsa = RedeFalsa(*respostas)
        p = mock.patch.object(se, "_rede", falsa)
        p.start()
        self.addCleanup(p.stop)
        return falsa

    def guardar(self, detalhe=DETALHE, pdf=b"%PDF-1.7 decreto"):
        se.gravar_bytes(se.caminho_detalhe(detalhe.get("data", {}).get("numero", "1478")), json.dumps(detalhe).encode())
        if pdf:
            se.gravar_bytes(se.caminho_pdf(detalhe["data"]["id"], detalhe["data"]["arquivo"]), pdf)


class IndiceTests(unittest.TestCase):
    def test_le_o_csv_com_bom_aspas_e_quebra_de_linha(self):
        itens = se.ler_indice(CSV)
        self.assertEqual([it["numero"] for it in itens], ["1478", "391", "7011", "1572", "1572", "Anexo30949", "20250"])
        plano = itens[1]
        self.assertEqual(plano["ementa"], "Regulamenta o Plano de Metas do Servidor.")
        self.assertEqual(plano["tags"], ["Ato Original", "Ato Consolidado"])
        self.assertTrue(plano["consolidado"])
        self.assertEqual((plano["data"], plano["publicacao"]), ("2023-08-23", "2023-08-24"))
        self.assertIsNone(itens[2]["data"])  # 11/06/0195
        self.assertEqual(itens[2]["data_no_indice"], "11/06/0195")

    def test_a_data_errada_do_indice_e_corrigida(self):
        with mock.patch.object(se, "DATA_ERRADA", {("391", "23/08/2023"): "2022-08-23"}):
            certo = se.ler_indice(CSV)[1]
        self.assertEqual((certo["data"], certo["data_no_indice"]), ("2022-08-23", "23/08/2023"))
        for (_numero, no_indice), data in se.DATA_ERRADA.items():
            self.assertNotEqual(se.data_iso(no_indice), data)

    def test_csv_de_outro_formato_para(self):
        with self.assertRaises(RuntimeError):
            se.ler_indice(CSV.replace("Data de Cadastro".encode(), b"Cadastro"))
        with self.assertRaises(RuntimeError):
            se.ler_indice(CSV.replace(b"Decreto Numerado|391", b"Lei Ordinaria|391"))

    def test_data(self):
        self.assertEqual(se.data_iso("02/12/2025"), "2025-12-02")
        self.assertIsNone(se.data_iso("11/06/0195"))
        self.assertIsNone(se.data_iso("31/02/2020"))
        self.assertIsNone(se.data_iso("02/12/2026", hoje=se.dt.date(2026, 12, 1)))
        self.assertEqual(se.data_iso("01/01/1901"), "1901-01-01")

    def test_publicacao_so_quando_plausivel(self):
        itens = {it["numero"]: it for it in se.ler_indice(CSV)}
        self.assertEqual(se.publicacao_plausivel(itens["1478"]), "2025-06-10")
        self.assertIsNone(se.publicacao_plausivel(itens["20250"]))  # 01/01/1901, no lugar da que falta

    def test_selecao_tira_repetidos_e_filtra(self):
        itens = se.ler_indice(CSV)
        self.assertEqual(len(se.selecionar(itens)), 6)  # o 1572 repetido, com a mesma data, entra uma vez
        self.assertEqual([it["numero"] for it in se.selecionar(itens, anos=(2023, 2024))], ["391"])
        self.assertEqual([it["numero"] for it in se.selecionar(itens, numeros_={"1572", "7011"})], ["7011", "1572"])
        self.assertEqual(len(se.selecionar(itens, limite=2)), 2)

    def test_retido_sem_pedido(self):
        self.assertIn("data do ato inválida", se.retido_sem_pedido(item("7011")))
        self.assertIn("número fora do padrão", se.retido_sem_pedido(item("Anexo30949")))
        self.assertIsNone(se.retido_sem_pedido(item("1478")))

    def test_chave(self):
        self.assertEqual(se.chave("26007/A"), "26007-a")
        self.assertEqual(se.chave("7678-A"), "7678-a")
        self.assertEqual(se.chave("1478"), "1478")


class RedeTests(ComCache):
    def test_rede_segue_o_robots_e_nao_passa_de_um_pedido_por_segundo(self):
        with mock.patch.object(se, "_rede", None):
            rede = se.rede()
            self.assertIsInstance(rede, RedeConformeRobots)
            self.assertLessEqual(rede.rps * 2, 1)  # dois hosts da PGE-SE, 0,5 por segundo cada

    def test_detalhe_e_pdf_vao_para_o_cache(self):
        rede = self.rede((200, json.dumps(DETALHE).encode(), "application/json; charset=utf-8"),
                         (200, b"%PDF-1.7 decreto", "application/pdf"))
        se.baixar_detalhe("1478")
        self.assertEqual(rede.pedidos[0], f"{se.API}/act/details?Number=1478&ActTypeId=4")
        self.assertEqual(rede.pedidos[1], ARQUIVO["caminho"])
        with open(se.caminho_pdf(37186, ARQUIVO), "rb") as f:
            self.assertEqual(f.read(), b"%PDF-1.7 decreto")
        self.assertTrue(os.path.exists(se.caminho_detalhe("1478")))
        se.baixar_detalhe("1478")  # já no cache: nenhum pedido
        self.assertEqual(len(rede.pedidos), 2)

    def test_sem_o_pdf_o_detalhe_nao_fica_no_cache(self):
        self.rede((200, json.dumps(DETALHE).encode(), "application/json"), RuntimeError("falhou após 3 tentativas"))
        with self.assertRaises(RuntimeError):
            se.baixar_detalhe("1478")
        self.assertFalse(os.path.exists(se.caminho_detalhe("1478")))  # a URL vencida não se guarda

    def test_numero_com_barra_vai_codificado(self):
        rede = self.rede((404, b"", ""))
        se.baixar_detalhe("26007/A")
        self.assertEqual(rede.pedidos, [f"{se.API}/act/details?Number=26007%2FA&ActTypeId=4"])
        with open(se.caminho_detalhe("26007/A"), encoding="utf-8") as f:
            self.assertEqual(json.load(f), {"_http": 404})

    def test_pdf_que_falta_no_minio_fica_marcado(self):
        self.rede((200, json.dumps(DETALHE).encode(), "application/json"), (404, b"", ""))
        se.baixar_detalhe("1478")
        self.assertTrue(os.path.exists(se.caminho_pdf(37186, ARQUIVO) + ".http404"))
        self.assertEqual(se.converter(item())[1]["motivo"], "o MinIO não tem o PDF que o detalhe aponta (HTTP 404)")

    def test_recusa_para_a_coleta(self):
        for respostas in ([(403, b"", "")], [(200, b"<html>desafio</html>", "text/html")],
                          [(200, json.dumps(DETALHE).encode(), "application/json"), (200, b"<html>x</html>", "text/html")],
                          [RuntimeError("falhou após 3 tentativas: HTTP Error 429: Too Many Requests")]):
            with self.subTest(respostas=respostas):
                se.PARAR.clear()
                self.rede(*respostas)
                with self.assertRaises(se.Recusa):
                    se.baixar(item())
                self.assertTrue(se.PARAR.is_set())
                self.assertEqual(se.baixar(item()), ("pulado", None))  # parou: nada mais se pede

    def test_retido_sem_pedido_nao_pede(self):
        rede = self.rede()
        self.assertEqual(se.baixar(item("7011")), ("pulado", None))
        self.assertEqual(rede.pedidos, [])


class SinaisTests(unittest.TestCase):
    def test_numero(self):
        rx = se.padrao_numero("13630")
        self.assertTrue(rx.match("13.630 de"))
        self.assertTrue(rx.match("13630,"))
        self.assertFalse(rx.match("13.6301"))
        self.assertFalse(rx.search("113.630"))
        self.assertFalse(se.padrao_numero("630").search("13.630"))  # o 630 não é o fim do 13.630
        sufixo = se.padrao_numero("7678-A")
        self.assertTrue(sufixo.match("7.678-a de"))
        self.assertTrue(sufixo.match("7678/a"))
        self.assertFalse(sufixo.match("7.678-b"))
        self.assertIsNone(se.padrao_numero("Anexo30949"))

    def test_data(self):
        rx = se.padrao_data("1985-09-05")
        self.assertTrue(rx.search("de 05 desetembrode 1985;"))
        self.assertTrue(rx.search("aracaju, 5 de setembro de 1985"))
        self.assertFalse(rx.search("15 de setembro de 1985"))
        self.assertTrue(se.padrao_data("1986-03-01").search(se.normalizar("1º de março de 1986")))

    def test_sinais_do_texto_digital_e_do_ocr(self):
        self.assertEqual(se.sinais(DIGITAL, "1478", "2025-06-09", item()["ementa"]), ["número", "data", "ementa"])
        self.assertEqual(se.sinais(DIGITAL, "1478", "2025-06-09", "Aprova outra coisa"), ["número", "data"])
        self.assertEqual(se.sinais(OCR, "7208", "1985-09-05", EMENTA_OCR), ["ementa"])
        self.assertEqual(se.sinais(VISION, "7208", "1985-09-05", "outra ementa"), ["número", "data"])

    def test_outras_epigrafes(self):
        self.assertEqual(se.outras_epigrafes(DIGITAL, "1478"), [])
        dois = DIGITAL + "             DECRETO Nº 1.479\n         DE 09 DE JUNHO DE 2025\n"
        self.assertEqual(se.outras_epigrafes(dois, "1478"), ["1479"])

    def test_cobertura_de_imagens(self):
        cobertura = se.cobertura_de_imagens(LISTA, INFO)
        self.assertAlmostEqual(cobertura[1], 1.0, places=2)  # a máscara não conta
        self.assertLess(cobertura[2], 0.01)
        with self.assertRaises(RuntimeError):
            se.cobertura_de_imagens("outra coisa", INFO)


class LegibilidadeTests(unittest.TestCase):
    def test_palavras_longas_sem_acento(self):
        self.assertEqual(se.palavras_longas("Justiça e dotação; D E C R E T A; Art. 12 do crédito"),
                         ["justica", "dotacao", "credito"])

    def test_legibilidade_sem_acento_dos_dois_lados(self):
        lexico_ = frozenset(se.palavras_longas("Tribunal de Justiça, crédito suplementar, dotação orçamentária"))
        texto = "Tribunal de Justica, credito suplementar, dotacao orcamentaria. " * 5  # a camada de 1989, sem acento
        self.assertEqual(se.legibilidade(texto, lexico_), 1.0)
        self.assertEqual(se.legibilidade(texto + "xxxx yyyy " * 10, lexico_), 30 / 50)
        self.assertIsNone(se.legibilidade("Tribunal de Justiça", lexico_))  # menos de 20 palavras: não se mede

    def test_lexico_de(self):
        textos = ["Decreto aprova o regulamento", "Decreto altera o regulamento", "Decreto revoga o regulamento", "Portaria"]
        self.assertEqual(se.lexico_de(textos), ["decreto", "regulamento"])  # em 3 textos ou mais

    def test_lexico_le_o_arquivo_sem_o_cabecalho(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = os.path.join(tmp, "lexico.txt")
            with open(arq, "w", encoding="utf-8") as f:
                f.write("# cabeçalho\n# 2 palavras.\ndecreto\nregulamento\n")
            with mock.patch.object(se, "LEXICO", arq), mock.patch.object(se, "_lexico", None):
                self.assertEqual(se.lexico(), frozenset({"decreto", "regulamento"}))
            with mock.patch.object(se, "LEXICO", os.path.join(tmp, "falta.txt")), mock.patch.object(se, "_lexico", None):
                with self.assertRaises(SystemExit):
                    se.lexico()

    def test_monta_o_lexico_com_os_decretos_de_outras_ufs_sem_ocr(self):
        with tempfile.TemporaryDirectory() as raiz:
            def md(caminho, corpo):
                destino = os.path.join(raiz, caminho)
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                with open(destino, "w", encoding="utf-8") as f:
                    f.write(f'---\ntitulo: "X"\n---\n# X\n\n{corpo}\n')

            for i in range(3):
                md(f"estaduais/PR/decretos/2020/dec-{i}.md", "Fica aprovado o regulamento estadual.")
                md(f"estaduais/SE/decretos/2020/dec-{i}.md", "Sergipano sergipano.")  # a própria UF fica de fora
                md(f"estaduais/PR/leis-ordinarias/2020/lei-{i}.md", "Legislativo legislativo.")  # e o que não é decreto
            md("estaduais/BA/decretos/2020/dec-ocr.md", "> Texto obtido por OCR a partir de PDF escaneado.\n\nFica borrado.")
            md("estaduais/PR/decretos/2020/dec-pendente.md", "Fica aprovado o anexo que falta.")
            registro = os.path.join(raiz, "scripts", "dados", "pendencias-integralidade-publicadas", "estaduais", "PR.json")
            os.makedirs(os.path.dirname(registro))
            with open(registro, "w", encoding="utf-8") as f:
                json.dump({"pendentes": [{"path": "estaduais/PR/decretos/2020/dec-pendente.md"}]}, f)
            git = ["git", "-c", "user.name=teste", "-c", "user.email=teste@exemplo.invalid", "-c", "commit.gpgsign=false",
                   "-c", "core.hooksPath=/dev/null"]
            for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "acervo"]):
                subprocess.run(git + args, cwd=raiz, check=True, capture_output=True)
            with mock.patch.object(se, "RAIZ_ESTADUAIS", os.path.join(raiz, "estaduais")), \
                    mock.patch.object(se, "LEXICO", os.path.join(raiz, "lexico.txt")), \
                    mock.patch.object(se, "LEXICO_ATOS", 10):
                _, candidatos, atos, palavras_ = se.montar_lexico()
            self.assertEqual((candidatos, atos, palavras_), (4, 3, 4))  # nem o do registro de pendências, nem o com OCR
            with open(os.path.join(raiz, "lexico.txt"), encoding="utf-8") as f:
                linhas = f.read().splitlines()
            self.assertTrue(linhas[0].startswith("# Léxico"))
            self.assertEqual([x for x in linhas if not x.startswith("#")], ["aprovado", "estadual", "fica", "regulamento"])


class EntradaTests(unittest.TestCase):
    def test_a_conversao_nao_comeca_sem_motor_de_ocr(self):
        with mock.patch.object(se.shutil, "which", lambda programa: f"/usr/bin/{programa}"), \
                mock.patch.object(se, "ocr_disponivel", return_value=False), \
                mock.patch.object(se, "lexico", side_effect=AssertionError("passou da conferência dos programas")):
            for etapa in ("converter", "coletar"):
                with self.subTest(etapa=etapa), self.assertRaises(SystemExit) as saida:
                    se.main([etapa])
                self.assertIn("ou o tesseract com o pdftoppm", str(saida.exception))


class CorpoTests(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(se, "_lexico", frozenset(se.palavras_longas(OCR + DIGITAL + VISION + EMENTA_OCR)))
        p.start()
        self.addCleanup(p.stop)

    def nao_chama(self):
        raise AssertionError("o OCR do Vision não devia ser pedido")

    def test_digital_sem_carimbo_e_sem_aviso(self):
        corpo, motivo = se.corpo_do_texto(DIGITAL, [], "1478", "2025-06-09", "Altera o inciso I", ocr=self.nao_chama)
        self.assertIsNone(motivo)
        self.assertNotIn("Extraído do Portal", corpo)
        self.assertNotIn("Texto obtido por OCR", corpo)
        self.assertIn("**Art. 1º** Fica alterado", corpo)
        self.assertIn("**Art. 2º** Este Decreto", corpo)

    def test_digital_exige_numero_e_data(self):
        _, motivo = se.corpo_do_texto(DIGITAL, [], "1478", "2025-06-10", "")
        self.assertEqual(motivo, "o texto não traz a data do índice")
        _, motivo = se.corpo_do_texto(DIGITAL, [], "1477", "2025-06-10", "")
        self.assertEqual(motivo, "o texto não traz o número nem a data do índice")

    def test_digital_com_epigrafe_de_outro_decreto(self):
        dois = DIGITAL + "             DECRETO Nº 1.479\n         DE 09 DE JUNHO DE 2025\n"
        _, motivo = se.corpo_do_texto(dois, [], "1478", "2025-06-09", "")
        self.assertEqual(motivo, "o texto traz a epígrafe de outro decreto: 1479")

    def test_escaneado_usa_a_camada_da_fonte_com_aviso(self):
        corpo, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=lambda: VISION)
        self.assertIsNone(motivo)
        self.assertTrue(corpo.startswith(se.AVISO))
        self.assertTrue(corpo.startswith("> Texto obtido por OCR"))  # a marca que o acervo e o servidor MCP procuram
        self.assertIn("**Art. 1º** - Fica aberto", corpo)  # corrigir_ocr: "Art. 19", "Art. 29" -> 1º, 2º
        self.assertIn("**Art. 2º** - Este Decreto", corpo)
        self.assertNotIn("Extraído do Portal", corpo)

    def test_escaneado_corrige_o_ordinal_lido_como_algarismo_nos_titulos(self):
        lido = OCR.replace("Art. 19", "Art. 12").replace("Art. 29", "Art. 20")
        corpo, motivo = se.corpo_do_texto(lido, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=lambda: VISION)
        self.assertIsNone(motivo)
        self.assertIn("**Art. 1º** - Fica aberto", corpo)
        self.assertIn("**Art. 2º** - Este Decreto", corpo)
        fora = OCR.replace("Art. 19", "Art. 12").replace("Art. 29", "Art. 33")  # 33 não é o 2º: nada muda
        corpo, _ = se.corpo_do_texto(fora, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=lambda: VISION)
        self.assertIn("**Art. 12** - Fica aberto", corpo)

    def test_nascido_do_word_nao_passa_pela_correcao(self):
        doze = DIGITAL.replace("Art. 1º", "Art. 12").replace("Art. 2º", "Art. 22")
        corpo, motivo = se.corpo_do_texto(doze, [], "1478", "2025-06-09", "", ocr=self.nao_chama)
        self.assertIsNone(motivo)
        self.assertIn("**Art. 12** Fica alterado", corpo)

    def test_escaneado_sem_sinal_na_camada_pede_o_vision(self):
        pedidos = []

        def vision():
            pedidos.append(1)
            return VISION

        corpo, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", "Aprova outra coisa", ocr=vision)
        self.assertIsNone(motivo)
        self.assertEqual(pedidos, [1])
        self.assertIn("Plane jamento", corpo)  # o texto continua o da camada da fonte
        _, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=lambda: "")
        self.assertEqual(motivo, "OCR sem o número do decreto e sem a data com a ementa do índice, na camada da fonte e "
                                 "no OCR do Vision da primeira página")

    def test_escaneado_com_o_numero_na_camada_nao_pede_o_vision(self):
        com_numero = OCR.replace("                         DECRETO\n", "                         DECRETO Nº 7.208\n")
        corpo, motivo = se.corpo_do_texto(com_numero, [1], "7208", "1985-09-05", "", ocr=self.nao_chama)
        self.assertIsNone(motivo)

    def test_data_sozinha_nao_basta(self):
        so_a_data = "GOVERNO DE SERGIPE\nDECRETO N\nDE 05 DE SETEMBRO DE 1985\n"
        _, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", "Aprova outra coisa", ocr=lambda: so_a_data)
        self.assertTrue(motivo.startswith("OCR sem o número do decreto"))  # pode ser outro decreto do mesmo dia
        corpo, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=lambda: so_a_data)
        self.assertIsNone(motivo)  # a data do Vision e a ementa da camada

    def test_camada_com_as_letras_separadas(self):
        separado = OCR.replace("Abre, em favor da Secretaria de Estado", "A b r e e m f a v o r d a S e c r e t a r i a d e")
        separado = separado.replace("crédito suplementar", "c r é d i t o s u p l e m e n t a r " * 3)
        _, motivo = se.corpo_do_texto(separado, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=self.nao_chama)
        self.assertTrue(motivo.startswith("camada de OCR com as letras separadas"))

    def test_escaneado_pouco_legivel_fica_retido(self):
        with mock.patch.object(se, "_lexico", frozenset(se.palavras_longas(EMENTA_OCR))):
            _, motivo = se.corpo_do_texto(OCR, [1], "7208", "1985-09-05", EMENTA_OCR, ocr=self.nao_chama)
            self.assertRegex(motivo, r"^camada de OCR pouco legível: \d+,\d% das palavras de quatro letras ou mais estão "
                                     r"no léxico dos decretos estaduais, abaixo de 85%$")
            corpo, motivo = se.corpo_do_texto(DIGITAL, [], "1478", "2025-06-09", "")
            self.assertIsNone(motivo)  # o nascido do Word não passa pela trava

    def test_pagina_escaneada_sem_camada(self):
        _, motivo = se.corpo_do_texto(OCR + "   \n" + CARIMBO + "\f", [1, 2], "7208", "1985-09-05", EMENTA_OCR)
        self.assertEqual(motivo, "página escaneada sem camada de OCR: 2")

    def test_sem_artigo(self):
        sem = DIGITAL.replace("Art. 1º", "Fica").replace("Art. 2º", "Fica")
        _, motivo = se.corpo_do_texto(sem, [], "1478", "2025-06-09", "")
        self.assertEqual(motivo, "nenhuma linha do texto começa com artigo")


class ConverterTests(ComCache):
    def test_markdown_do_decreto(self):
        self.guardar()
        with mock.patch.object(se, "ler_pdf", return_value=(DIGITAL, [], 0)):
            self.assertEqual(se.converter(item()), ("ok", None))
            self.assertEqual(se.converter(item()), ("pulado", None))
        md = os.path.join(self.raiz, "SE", "decretos", "2025", "dec-1478-2025-id37186.md")
        with open(md, encoding="utf-8") as f:
            texto = f.read()
        cabecalho = texto.split("\n---\n", 1)[0].splitlines()[1:-1]
        self.assertEqual(cabecalho, [
            'titulo: "Decreto nº 1478/2025"', 'uf: "SE"', 'tipo: "Decreto"', 'numero: "1478"', "data: 2025-06-09",
            'data_publicacao: "2025-06-10"', 'ementa: "Altera o inciso I do art. 1º do Decreto nº 570."',
            'versao_texto: "original (PDF do ato no LegisOn)"', 'fonte: "https://legislacao.se.gov.br/decreto-numerado/1478"',
            'arquivo: "https://api.staging.pge.se.gov.br/minio/legisonprd/uploads/atos/37186/DN-1478-2025.pdf"'])
        self.assertIn("\n---\n# Decreto nº 1478/2025\n\nGOVERNO DO ESTADO\n\nDECRETO Nº 1.478 DE 09 DE JUNHO DE 2025\n", texto)
        fonte = os.path.join(self.raiz, "SE", "_fonte", "decretos", "2025", "dec-1478-2025-id37186.html.gz")
        with gzip.open(fonte, "rb") as f:
            self.assertEqual(f.read(), b"%PDF-1.7 decreto")

    def test_consolidado_avisa_do_compilado(self):
        detalhe = {"data": {**DETALHE["data"], "id": 28209, "numero": "391", "dataAto": "2023-08-23T00:00:00"}}
        self.guardar(detalhe)
        digital = DIGITAL.replace("1.478", "391").replace("09 DE JUNHO DE 2025", "23 DE AGOSTO DE 2023")
        with mock.patch.object(se, "ler_pdf", return_value=(digital, [], 0)):
            self.assertEqual(se.converter(item("391")), ("ok", None))
        md = os.path.join(self.raiz, "SE", "decretos", "2023", "dec-391-2023-id28209.md")
        with open(md, encoding="utf-8") as f:
            self.assertIn(f'versao_texto: "{se.VERSAO_CONSOLIDADO}"', f.read())

    def test_retencoes(self):
        outro = {"data": {**DETALHE["data"], "dataAto": "2022-01-21T00:00:00", "id": 25549}}
        casos = [
            ({"_http": 404}, None, "o LegisOn não tem o detalhe do decreto (HTTP 404)"),
            (outro, b"%PDF", "a rota de detalhe devolve outro decreto com o mesmo número: o de 2022-01-21, id 25549"),
            ({"data": {**DETALHE["data"], "disponivel": False}}, None, "o LegisOn marca o decreto como indisponível"),
            ({"data": {**DETALHE["data"], "arquivo": None}}, None, "o detalhe não aponta o PDF do decreto"),
        ]
        for bruto, pdf, motivo in casos:
            with self.subTest(motivo=motivo):
                se.gravar_bytes(se.caminho_detalhe("1478"), json.dumps(bruto).encode())
                status, falha = se.converter(item())
                self.assertEqual((status, falha["motivo"]), ("sem_texto", motivo))

    def test_riscado_retem(self):
        self.guardar()
        with mock.patch.object(se, "ler_pdf", return_value=(DIGITAL, [], 12)):
            self.assertEqual(se.converter(item())[1]["motivo"], "12 letras riscadas no PDF")

    def escaneado(self):
        """Converte o 1478 como se o PDF fosse escaneado, com a camada de OCR e o Vision falsos."""
        self.guardar()
        camada = OCR.replace("DE 05 DESeTeWBRODE 1985", "DE 09 DEJUNHODE 2025")
        vision = "GOVERNO DE SERGIPE\nDECRETO Nº 1.478\nDE 09 DE JUNHO DE 2025\n"
        with mock.patch.object(se, "ler_pdf", return_value=(camada, [1], 0)), \
                mock.patch.object(se, "ocr_da_primeira_pagina", return_value=vision), \
                mock.patch.object(se, "_lexico", frozenset(se.palavras_longas(camada))):
            return se.converter(item())

    def registro(self):
        arq = os.path.join(self.tmp.name, "scripts", "dados", "pendencias-integralidade-publicadas", "estaduais", "SE.json")
        if not os.path.exists(arq):
            return None
        with open(arq, encoding="utf-8") as f:
            return json.load(f)

    def test_escaneado_entra_no_registro_de_pendencias(self):
        self.maxDiff = None
        self.assertEqual(self.escaneado(), ("ok", None))
        caminho = "estaduais/SE/decretos/2025/dec-1478-2025-id37186.md"
        self.assertEqual(se.registrar_pendencias(hoje="2026-12-07"), 1)
        with open(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl"), encoding="utf-8") as f:
            manifesto = [json.loads(linha) for linha in f]
        self.assertEqual(manifesto, [{
            "path": caminho, "fonte": "https://legislacao.se.gov.br/decreto-numerado/1478",
            "arquivo": "https://api.staging.pge.se.gov.br/minio/legisonprd/uploads/atos/37186/DN-1478-2025.pdf",
            "sha256_arquivo": hashlib.sha256(b"%PDF-1.7 decreto").hexdigest(), "aplicado_em": se.dt.date.today().isoformat(),
            "medidas": {"letras_soltas": manifesto[0]["medidas"]["letras_soltas"], "palavras_conhecidas": 1.0,
                        "sinais_da_camada": ["data"], "sinais_do_vision": ["número", "data"], "titulos_corrigidos": 2}}])
        registro = self.registro()
        self.assertEqual((registro["data"], registro["criterio"]), ("2026-12-07", se.pendencias_integralidade.CRITERIO))
        [pendencia] = registro["pendentes"]
        with open(os.path.join(self.tmp.name, caminho), "rb") as f:
            self.assertEqual(pendencia["sha256_md"], hashlib.sha256(f.read()).hexdigest())
        self.assertEqual((pendencia["path"], pendencia["estado"]), (caminho, "texto_por_ocr_sem_revisao"))
        evidencia = pendencia["evidencia"]
        self.assertEqual(evidencia["manifesto"], "estaduais/SE/_ocr_sem_revisao.jsonl")
        with open(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl"), "rb") as f:
            self.assertEqual(evidencia["sha256_manifesto"], hashlib.sha256(f.read()).hexdigest())
        self.assertEqual(evidencia["trecho"], {"medidas": manifesto[0]["medidas"]})
        self.assertEqual(se.pendencias_integralidade.carregar(self.tmp.name)[caminho]["estado"], se.ESTADO)  # o formato

    def test_nascido_do_word_conta_no_progresso(self):
        self.guardar()
        with mock.patch.object(se, "ler_pdf", return_value=(DIGITAL, [], 0)):
            self.assertEqual(se.converter(item()), ("ok", None))
        self.assertEqual(se.registrar_pendencias(), 0)
        self.assertIsNone(self.registro())
        self.assertFalse(os.path.exists(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl")))

    def test_o_registro_acompanha_o_markdown(self):
        self.escaneado()
        md = os.path.join(self.raiz, "SE", "decretos", "2025", "dec-1478-2025-id37186.md")
        with open(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl"), encoding="utf-8") as f:
            anotacao = f.read()
        with open(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl"), "a", encoding="utf-8") as f:
            f.write(anotacao.replace(se.dt.date.today().isoformat(), "2027-01-02"))  # reconvertido depois: vale a última
        self.assertEqual(se.registrar_pendencias(), 1)
        with open(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl"), encoding="utf-8") as f:
            self.assertEqual([json.loads(x)["aplicado_em"] for x in f], ["2027-01-02"])
        self.assertTrue(self.registro()["pendentes"][0]["evidencia"]["detectado_por"].endswith(", 2027-01-02"))
        with open(md, "a", encoding="utf-8") as f:
            f.write("\nreconvertido\n")
        se.registrar_pendencias()
        with open(md, "rb") as f:
            self.assertEqual(self.registro()["pendentes"][0]["sha256_md"], hashlib.sha256(f.read()).hexdigest())
        os.remove(md)  # o decreto saiu do acervo: sai do manifesto e do registro
        self.assertEqual(se.registrar_pendencias(), 0)
        self.assertIsNone(self.registro())
        self.assertFalse(os.path.exists(os.path.join(self.raiz, "SE", "_ocr_sem_revisao.jsonl")))

    def test_sem_cache_espera_o_download(self):
        self.assertEqual(se.converter(item()), ("pulado", None))
        self.guardar(pdf=None)
        self.assertEqual(se.converter(item()), ("pulado", None))


if __name__ == "__main__":
    unittest.main()
