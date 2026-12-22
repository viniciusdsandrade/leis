"""OCR recortado do PDF sem camada de texto: o carimbo 1Doc da margem direita e o timbre acima do fio ficam fora.

Em João Pessoa, o PDF impresso pelo "Microsoft: Print To PDF" desenha o texto como contorno, e o OCR da página inteira
punha as linhas verticais do carimbo no meio dos parágrafos ("Realocação de CÍCERO DE LUCENA FILHO Dotações
Orçamentárias", Lei 15.415/2024) e o lema do brasão ("INTREPIDA & ORIGIND") no começo de cada página.

Nas leis dos anos 1990, o timbre é o da Câmara ("Casa de Napoleão Laureano"), e a epígrafe é um formulário com o número
e a data datilografados nas lacunas, que o OCR só lê na ordem quando lê a página por linha, da esquerda para a direita
(ocr.swift --linhas). O PDF com camada de texto traz o mesmo timbre.

O texto recortado já vem sem o timbre e sem o rodapé, e nele o valor de uma célula de tabela que cai na borda de mais da
metade das páginas não sai como rodapé repetido, nem o dia datilografado na lacuna da epígrafe como número de página.
"""
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum  # noqa: E402


def pagina(largura=400, altura=600, corpo=(40, 350), carimbo=None, fio=None, pontos=()):
    """PGM sintético: linhas de texto de 4 px alternando tinta e papel, com letras simuladas por pixels alternados, de
    x = corpo[0] a corpo[1] e de y = 120 a altura - 40; `carimbo` = (x0, x1, y0, y1), faixa vertical de colunas de
    tinta de 4 px separadas por 2 px de papel, como as linhas de texto vertical do carimbo (a corrida horizontal de
    tinta é curta); `fio` = (y, x0, x1), linha horizontal de 2 px; `pontos`, pixels de tinta soltos (x, y)."""
    pixels = bytearray(b"\xff" * (largura * altura))
    for y in range(120, altura - 40):
        if (y // 4) % 2 == 0:
            for x in range(corpo[0], corpo[1] + 1):
                pixels[y * largura + x] = 0 if (x // 3) % 2 == 0 or x == corpo[1] else 255
    if carimbo:
        x0, x1, y0, y1 = carimbo
        for y in range(y0, y1):
            for x in range(x0, x1 + 1):
                if (x - x0) % 6 < 4 or x == x1:
                    pixels[y * largura + x] = 0
    if fio:
        y, x0, x1 = fio
        for yy in (y, y + 1):
            for x in range(x0, x1 + 1):
                pixels[yy * largura + x] = 0
    for x, y in pontos:
        pixels[y * largura + x] = 0
    return b"P5\n%d %d\n255\n" % (largura, altura) + bytes(pixels)


def ler(pgm):
    return comum.ler_pgm(pgm)


class FioDoTimbre(unittest.TestCase):
    def test_fio_no_topo_e_achado_pela_ultima_linha(self):
        self.assertEqual(comum.fio_do_timbre(*ler(pagina(fio=(60, 40, 380)))), 61)

    def test_texto_nao_e_fio(self):
        self.assertIsNone(comum.fio_do_timbre(*ler(pagina(corpo=(40, 380)))))

    def test_fio_abaixo_do_quarto_de_cima_nao_e_timbre(self):
        self.assertIsNone(comum.fio_do_timbre(*ler(pagina(fio=(200, 40, 380)))))


class FaixaDoCarimbo1Doc(unittest.TestCase):
    CARIMBO = (372, 392, 300, 560)  # de 93% a 98% da largura, como o de João Pessoa

    def test_corta_no_meio_do_vao_entre_o_corpo_e_a_faixa(self):
        self.assertEqual(comum.faixa_do_carimbo_1doc(*ler(pagina(carimbo=self.CARIMBO))), (350 + 372) // 2)

    def test_sem_tinta_na_margem_direita_nao_ha_faixa(self):
        self.assertIsNone(comum.faixa_do_carimbo_1doc(*ler(pagina())))

    def test_corpo_que_encosta_na_faixa_recusa(self):
        with self.assertRaises(ValueError):
            comum.faixa_do_carimbo_1doc(*ler(pagina(corpo=(40, 369), carimbo=self.CARIMBO)))

    def test_faixa_larga_demais_nao_e_o_carimbo(self):
        with self.assertRaises(ValueError):
            comum.faixa_do_carimbo_1doc(*ler(pagina(corpo=(40, 300), carimbo=(340, 392, 300, 560))))

    def test_fio_do_timbre_e_pixel_solto_nao_fecham_o_vao(self):
        # o fio do timbre de João Pessoa vai quase até a faixa; o antisserrilhado deixa um pixel solto no vão
        pgm = pagina(carimbo=self.CARIMBO, fio=(60, 40, 380), pontos=((365, 400),))
        self.assertEqual(comum.faixa_do_carimbo_1doc(*ler(pgm)), (350 + 372) // 2)


class Rodape(unittest.TestCase):
    def test_rodape_de_pagina_sai_do_fim(self):
        self.assertEqual(comum.sem_rodape_de_pagina("Art. 4º Esta Lei entra em vigor.\n\nPágina 2 de 6\n"),
                         "Art. 4º Esta Lei entra em vigor.\n\n")

    def test_no_meio_da_pagina_a_linha_fica(self):
        texto = "Página 1 de 3\nArt. 1º Um.\nArt. 2º Dois.\nArt. 3º Três.\nArt. 4º Quatro."
        self.assertEqual(comum.sem_rodape_de_pagina(texto), texto)


class TimbreSemFio(unittest.TestCase):
    """O timbre digitalizado de 2019, sem fio: o brasão, que o OCR lê como "CABERI", e três linhas de nome."""

    TIMBRE = "CABERI\nEstado da Paraíba\nPrefeitura Municipal de João Pessoa\nGabinete do Prefeito\n"
    LEI = "LEI ORDINÁRIA N° 13.900, 30 DE DEZEMBRO DE 2019.\nDENOMINA DE RUA LIONS CLUBE\nArt. 1º Fica denominada"

    CHAVES = {"estadodaparaiba", "prefeituramunicipaldejoaopessoa", "gabinetedoprefeito"}

    def test_timbre_antes_da_epigrafe_sai(self):
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(self.TIMBRE + self.LEI), (self.LEI, self.CHAVES))

    def test_outra_coisa_antes_da_epigrafe_fica(self):
        texto = self.TIMBRE + "Projeto de autoria do Vereador Fulano de Tal, aprovado em sessão\n" + self.LEI
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(texto), (texto, set()))
        # linha curta com dispositivo não é ruído do brasão
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe("ANEXO I\n" + self.LEI), ("ANEXO I\n" + self.LEI, set()))

    def test_sem_epigrafe_no_comeco_fica(self):
        texto = self.TIMBRE + "\n".join(f"linha {k} do texto corrido da página" for k in range(8)) + "\n" + self.LEI
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(texto), (texto, set()))
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(self.LEI), (self.LEI, set()))

    def test_timbre_da_primeira_pagina_sai_do_topo_das_outras(self):
        pagina = "INTREPIDA & ORIGIND\nEstado da Paraiba\nPrefeitura Municipal de João Pessoa\nGabinete do Prefeito\n"
        self.assertEqual(comum.sem_timbre_repetido(pagina + "III - A lei que estabelecer a revisão geral", self.CHAVES),
                         "III - A lei que estabelecer a revisão geral")
        # o título curto logo abaixo do timbre fica
        self.assertEqual(comum.sem_timbre_repetido(pagina + "CAPÍTULO II\nArt. 10. Texto.", self.CHAVES),
                         "CAPÍTULO II\nArt. 10. Texto.")

    def test_tabela_de_orgaos_abaixo_do_timbre_fica(self):
        tabela = "ÓRGÃO\nGabinete do Prefeito\nSecretaria da Fazenda"
        self.assertEqual(comum.sem_timbre_repetido(self.TIMBRE + tabela, self.CHAVES), tabela)
        tabela = "Gabinete do Prefeito\nSecretaria da Fazenda"
        self.assertEqual(comum.sem_timbre_repetido(self.TIMBRE + tabela, self.CHAVES), tabela)
        # o OCR pulou o "Gabinete do Prefeito" do timbre: o da tabela, depois do "ÓRGÃO", não é timbre
        tabela = "ÓRGÃO\nGabinete do Prefeito\nSecretaria da Fazenda"
        timbre = "Estado da Paraíba\nPrefeitura Municipal de João Pessoa\n"
        self.assertEqual(comum.sem_timbre_repetido(timbre + tabela, self.CHAVES), tabela)

    def test_pagina_sem_timbre_fica(self):
        for texto in ("do Município.\nArt. 5º Esta Lei entra em vigor.",
                      "Art. 3º O Gabinete do Prefeito\nGabinete do Prefeito\nArt. 4º"):
            self.assertEqual(comum.sem_timbre_repetido(texto, self.CHAVES), texto)
        self.assertEqual(comum.sem_timbre_repetido(self.TIMBRE + self.LEI, set()), self.TIMBRE + self.LEI)

    def test_nome_da_casa_e_timbre(self):
        # o timbre da Câmara numa lei de 1998, com a epígrafe do formulário lida por linha
        timbre = ("TREPIDA AS ORIGINE\nESTADO DA PARAÍBA\nCÂMARA MUNICIPAL DE JOÃO PESSOA\n"
                  "- Casa de Napoleão Laureano -\n")
        lei = "LEI N.° 8.747_, DE 30 _DE DEZEMBRO DE 1998.\nAUTOR: VEREADOR RICARDO VIEIRA COUTINHO"
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(timbre + lei),
                         (lei, {"estadodaparaiba", "camaramunicipaldejoaopessoa", "casadenapoleaolaureano"}))
        self.assertTrue(comum._linha_de_timbre("Casa Napoleão Laureano"))
        # "Casa" com dispositivo ou numa frase longa não é o nome da Casa
        for ln in ("Casa da Lei Municipal", "Casa de apoio às famílias atingidas pelas chuvas de março"):
            self.assertFalse(comum._linha_de_timbre(ln), ln)

    def test_epigrafe_colada_pelo_ocr(self):
        # 1998: o OCR cola o "LEI" ao "N.°", e a epígrafe ainda fecha o timbre da Câmara
        timbre = "ESTADO DA PARAÍBA\nCÂMARA MUNICIPAL DE JOÃO PESSOA\n•\n- Casa de Napoleão Laureano -\n"
        lei = "LEIN.° 8.748 _ DE 30 DE DEZEMBRO DE 1998.\nAUTOR: VEREADOR HUMBERTO TROCOLLI JÚNIOR"
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(timbre + lei)[0], lei)
        # outra palavra começada por "LEIN" não é epígrafe: sem epígrafe, o texto fica
        texto = timbre + "LEINE DA SILVA, MORADORA DO BAIRRO DOS ESTADOS\nArt. 1º Fica reconhecida."
        self.assertEqual(comum.sem_timbre_antes_da_epigrafe(texto), (texto, set()))

    def test_ruido_entre_os_nomes_so_quando_a_primeira_pagina_tem(self):
        # 2021: o logotipo põe "cidade que cuida" entre as linhas de nome, e o OCR lê cada página de um jeito
        timbre = "JOÃO\nPESSOA\nPREFEITURA\ncidade que cuida\nGABINETE DO PREFEITO\n"
        lei = "LEI COMPLEMENTAR N° 143, DE 07 DE DEZEMBRO DE 2021.\nPROMOVE ADEQUAÇÕES"
        texto, chaves = comum.sem_timbre_antes_da_epigrafe(timbre + lei)
        self.assertEqual((texto, chaves), (lei, {"prefeitura", "gabinetedoprefeito", comum.RUIDO_ENTRE_NOMES}))
        resto = "VI - atuar nos processos perante o Tribunal de Contas"
        self.assertEqual(comum.sem_timbre_repetido(timbre.replace("cidade", "cidado") + resto, chaves), resto)
        # o ruído depois do último nome fica: o corte é no último nome
        self.assertEqual(comum.sem_timbre_repetido(timbre + "CAPÍTULO VI\nArt. 10.", chaves), "CAPÍTULO VI\nArt. 10.")
        # sem ruído entre os nomes na primeira página, o "ÓRGÃO" da tabela fecha o timbre, como antes
        self.assertNotIn(comum.RUIDO_ENTRE_NOMES, self.CHAVES)
        tabela = "ÓRGÃO\nGabinete do Prefeito\nSecretaria da Fazenda"
        self.assertEqual(comum.sem_timbre_repetido("Estado da Paraíba\nPrefeitura Municipal de João Pessoa\n" + tabela,
                                                   self.CHAVES), tabela)

    def test_lema_e_slogan_de_2015(self):
        # o lema do brasão e o slogan, na mesma altura, saem do OCR por linha como dois ruídos curtos
        timbre = "PREFEITURA DE\nJOAO\nPESSOA\nTREPIDA A ORIGINE\nPRA VIVER MELHOR\nGABINETE DO PREFEITO\n"
        lei = "LEI ORDINÁRIA N° 13.155, DE 30 DE DEZEMBRO DE 2015.\nINCLUI O CULTO ESPECIAL DE NATAL"
        texto, chaves = comum.sem_timbre_antes_da_epigrafe(timbre + lei)
        self.assertEqual((texto, chaves), (lei, {"prefeiturade", "gabinetedoprefeito", comum.RUIDO_ENTRE_NOMES}))
        pagina = timbre.replace("TREPIDA A", "B") + "Art. 2º Esta Lei entra em vigor."
        self.assertEqual(comum.sem_timbre_repetido(pagina, chaves), "Art. 2º Esta Lei entra em vigor.")


class TimbreNaCamadaDeTexto(unittest.TestCase):
    """O timbre da Câmara na camada de texto do PDF (Lei 10.703/2005) e o da Lei Orgânica, que não tem epígrafe."""

    TIMBRE = "ESTADO DA PARAÍBA\nCâmara Municipal de João Pessoa\nCasa de Napoleão Laureano\n"
    LEI = "LEI Nº 10.703, DE 30 DE DEZEMBRO DE 2005.\nDISPÕE SOBRE O PLANO PLURIANUAL DO MUNICÍPIO"

    def test_sai_da_primeira_pagina_e_do_topo_das_outras(self):
        texto = self.TIMBRE + self.LEI + "\f" + self.TIMBRE + "Art. 5º Esta Lei entra em vigor.\f"
        self.assertEqual(comum.sem_timbre_na_camada_de_texto(texto),
                         self.LEI + "\fArt. 5º Esta Lei entra em vigor.\f")

    def test_sem_epigrafe_nada_muda(self):
        texto = self.TIMBRE.replace("Casa de", "Casa") + "LEI ORGÂNICA\nDO MUNICÍPIO DE JOÃO PESSOA\f" + self.TIMBRE
        self.assertEqual(comum.sem_timbre_na_camada_de_texto(texto), texto)


class CarimboNoOCR(unittest.TestCase):
    def test_pedacos_do_carimbo_lidos_pelo_ocr(self):
        for pedaco in ("a validade das assinaturas, acesse https://joaopessoa.", "1doc.com.br/verif",
                       "Assinado por 1 pessoa: CÍCERO DE LUCENA FILHO", "Para verificar a validade"):
            self.assertTrue(comum.CARIMBO_1DOC_OCR.search(pedaco), pedaco)

    def test_texto_de_lei_nao_e_carimbo(self):
        for texto in ("realizará fiscalização periódica para verificação do cumprimento",
                      "CÍCERO DE LUCENA FILHO\nPrefeito", "Verificando-se a vacância do cargo de Prefeito"):
            self.assertFalse(comum.CARIMBO_1DOC_OCR.search(texto), texto)


class OcrPorLinha(unittest.TestCase):
    """O _ocr_de_png pede ao Vision a leitura por linha e não aceita calado o binário que não a conhece."""

    def ler(self, linhas, returncode=0, stdout="LEI N.° 8.747, DE 30 DE DEZEMBRO DE 1998.\n".encode(), stderr=b""):
        resposta = subprocess.CompletedProcess([], returncode, stdout, stderr)
        with tempfile.NamedTemporaryFile() as binario, patch.object(comum, "OCR_BIN", binario.name), \
                patch.object(comum._servidor_ocr, "ler", return_value=None), \
                patch.object(comum.subprocess, "run", return_value=resposta) as run:
            return comum._ocr_de_png("p1.png", linhas=linhas), run.call_args.args[0][1:]

    def test_pede_a_leitura_por_linha(self):
        self.assertEqual(self.ler(True), ("LEI N.° 8.747, DE 30 DE DEZEMBRO DE 1998.\n", ["--linhas", "p1.png"]))
        self.assertEqual(self.ler(False)[1], ["p1.png"])

    def test_binario_sem_a_opcao_recusa(self):
        with self.assertRaisesRegex(RuntimeError, "documento não reconhecido.*recompile"):
            self.ler(True, returncode=2, stdout=b"", stderr="documento não reconhecido\n".encode())
        # sem a opção, o erro do OCR segue como antes: página vazia
        self.assertEqual(self.ler(False, returncode=2, stdout=b"")[0], "")


FALSO_OCR = """#!%s
import os, sys
{antes}
for caminho in sys.stdin:
    caminho = caminho.rstrip("\\n")
    estado, corpo = ("erro", "documento não reconhecido") if caminho == "ruim" else ("ok", f"{{os.getpid()}} {{sys.argv[1:]}} {{caminho}} ção\\n")
    if caminho == "cai":
        os._exit(7)
    if caminho == "trava":
        import time
        time.sleep(30)
    corpo = corpo.encode()
    sys.stdout.buffer.write(f"{{estado}} {{len(corpo)}}\\n".encode() + corpo)
    sys.stdout.buffer.flush()
""" % sys.executable


@unittest.skipIf(os.name == "nt", "o script de mentira usa a linha #!")
class ServidorDeOCR(unittest.TestCase):
    """Um processo lê muitos arquivos; o binário sem --servidor volta ao processo por arquivo."""

    def servidor(self, antes=""):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        falso = os.path.join(tmp.name, "ocr")
        with open(falso, "w", encoding="utf-8") as f:
            f.write(FALSO_OCR.format(antes=antes))
        os.chmod(falso, 0o755)
        troca = patch.object(comum, "OCR_BIN", falso)
        troca.start()
        self.addCleanup(troca.stop)
        s = comum.ServidorOCR()
        self.addCleanup(s.fechar)
        return s

    def test_o_mesmo_processo_le_varios_arquivos(self):
        s = self.servidor()
        lidos = [s.ler(f"{i}.png", "--linhas") for i in range(3)]
        self.assertEqual({t.split()[0] for t, _ in lidos}, {lidos[0][0].split()[0]})
        self.assertTrue(lidos[2][0].endswith("['--linhas', '--servidor'] 2.png ção\n"))
        self.assertNotEqual(s.ler("x.png")[0].split()[0], lidos[0][0].split()[0])  # sem --linhas, outro processo
        self.assertEqual(s.ler("ruim", "--linhas"), ("", "documento não reconhecido"))

    def test_troca_o_processo_depois_de_muitos_arquivos(self):
        s = self.servidor()
        s.USOS = 2
        self.assertEqual(len({s.ler("a.png")[0].split()[0] for _ in range(6)}), 3)

    def test_o_processo_que_cai_ou_trava_nao_derruba_os_seguintes(self):
        s = self.servidor()
        self.assertEqual(s.ler("cai"), ("", "saída 7: o OCR parou no meio do arquivo"))
        self.assertIn("a.png", s.ler("a.png")[0])
        with self.assertRaises(subprocess.TimeoutExpired):
            s.ler("trava", prazo=0.3)
        self.assertIn("b.png", s.ler("b.png")[0])

    def test_binario_sem_o_modo_servidor(self):
        s = self.servidor(antes="sys.stderr.write('documento não reconhecido'); sys.exit(2)")
        self.assertIsNone(s.ler("a.png"))
        self.assertFalse(s.sabe)


class OcrPdfRecortado(unittest.TestCase):
    """A ordem do recorte, com o pdftoppm e o OCR trocados por imagens sintéticas e textos prontos."""

    def rodar(self, pgm, ocr, carimbo_1doc=True, timbre=True, paginas=1):
        """`ocr`: o texto de cada recorte, pelo nome ("p2") ou pela primeira letra ("t", timbre; "p", página)."""
        pedidos, self.linhas = [], []
        with tempfile.TemporaryDirectory() as tmp:
            arquivo = os.path.join(tmp, "g.pgm")
            with open(arquivo, "wb") as f:
                f.write(pgm)

            def imagem(pdf, n, pasta, nome, *args):
                pedidos.append((nome, args))
                return arquivo if nome.startswith("g") else nome

            def ler(png, linhas=False):
                self.linhas.append(linhas)
                return ocr[png] if png in ocr else ocr[png[0]]

            with patch.object(comum, "numero_de_paginas", return_value=paginas), \
                    patch.object(comum, "_pagina_em_imagem", side_effect=imagem), \
                    patch.object(comum, "_ocr_de_png", side_effect=ler):
                return comum.ocr_pdf_recortado(b"%PDF-1.4", carimbo_1doc=carimbo_1doc, timbre=timbre), pedidos

    @staticmethod
    def recorte(pedidos, nome):
        args = next(a for n, a in pedidos if n == nome)
        return {k: int(args[args.index(k) + 1]) for k in ("-x", "-y", "-W", "-H")}

    def test_le_abaixo_do_timbre_e_a_esquerda_do_carimbo(self):
        pgm = pagina(carimbo=FaixaDoCarimbo1Doc.CARIMBO, fio=(60, 40, 380))
        ocr = {"t": "INTREPIDA & ORIGIND\nPREFEITURA DE JOÃO PESSOA\nGabinete do Prefeito\n",
               "p": "Art. 1º Fica autorizado.\nPágina 1 de 3\n"}
        (texto, motivo), pedidos = self.rodar(pgm, ocr)
        self.assertEqual((texto, motivo), ("Art. 1º Fica autorizado.", None))
        self.assertEqual(self.recorte(pedidos, "p1"), {"-x": 0, "-y": 63 * 3, "-W": 361 * 3, "-H": (600 - 63) * 3})
        self.assertEqual(self.recorte(pedidos, "t1"), {"-x": 0, "-y": 0, "-W": 361 * 3, "-H": 62 * 3})
        # o timbre e a página são lidos por linha
        self.assertEqual(self.linhas, [True, True])

    def test_acima_do_fio_com_dispositivo_nao_e_timbre(self):
        # o fio de cima de uma tabela, com o título do anexo acima dele, não é timbre: a página é lida inteira
        pgm = pagina(fio=(60, 40, 380))
        ocr = {"t": "ANEXO I\nPREFEITURA DE JOÃO PESSOA\n", "p": "ANEXO I\nQuadro de dotações\n"}
        (texto, motivo), pedidos = self.rodar(pgm, ocr, carimbo_1doc=False)
        self.assertEqual(texto, "ANEXO I\nQuadro de dotações")
        self.assertEqual(self.recorte(pedidos, "p1")["-y"], 0)
        self.assertEqual(self.recorte(pedidos, "p1")["-W"], 400 * 3)

    def test_timbre_sem_fio_sai_da_primeira_pagina_e_das_outras(self):
        pgm = pagina()
        timbre = "CABERI\nEstado da Paraíba\nPrefeitura Municipal de João Pessoa\nGabinete do Prefeito\n"
        ocr = {"p1": timbre + "LEI ORDINÁRIA N° 13.900, 30 DE DEZEMBRO DE 2019.\nArt. 1º Fica denominada.\n",
               "p2": "INTREPIDA & ORIGIND\n" + timbre.split("\n", 1)[1] + "Art. 2º O Poder Executivo.\n"}
        (texto, motivo), _ = self.rodar(pgm, ocr, carimbo_1doc=False, paginas=2)
        self.assertEqual((texto, motivo), ("LEI ORDINÁRIA N° 13.900, 30 DE DEZEMBRO DE 2019.\nArt. 1º Fica denominada.\f"
                                           "Art. 2º O Poder Executivo.", None))

    def test_corpo_que_encosta_no_carimbo_recusa(self):
        pgm = pagina(corpo=(40, 369), carimbo=FaixaDoCarimbo1Doc.CARIMBO)
        (texto, motivo), _ = self.rodar(pgm, {}, timbre=False)
        self.assertIsNone(texto)
        self.assertIn("encosta na faixa do carimbo 1Doc na página 1", motivo)

    def test_sobra_do_carimbo_no_texto_recusa(self):
        pgm = pagina(carimbo=FaixaDoCarimbo1Doc.CARIMBO)
        (texto, motivo), _ = self.rodar(pgm, {"p": "Art. 1º Fica autorizado.\nvalidade das assinaturas\n"}, timbre=False)
        self.assertIsNone(texto)
        self.assertIn("sobrou parte do carimbo", motivo)


class NumeroNaBorda(unittest.TestCase):
    """O valor de 6.588.012,00 da Lei 15.416/2024 de João Pessoa, no fim da página 1 e no total do anexo: duas das três
    páginas, como o rodapé repetido. O timbre que se repete em todas sai do mesmo jeito."""

    PAGINAS = [
        "PREFEITURA MUNICIPAL DE JOÃO PESSOA\nLEI Nº 15.416, DE 26 DE DEZEMBRO DE 2024.\n"
        "Art. 1º Fica aberto crédito especial no valor de\nR$\n6.588.012,00",
        "PREFEITURA MUNICIPAL DE JOÃO PESSOA\nArt. 2º Esta Lei entra em vigor na data de sua publicação.",
        "PREFEITURA MUNICIPAL DE JOÃO PESSOA\nANEXO I\nSUBTOTAL\n6.588.012,00",
    ]

    def test_so_com_manter_numeros(self):
        texto = "\f".join(self.PAGINAS)
        for manter, vezes in ((False, 0), (True, 2)):
            md = comum.texto_pdf_para_md(texto, manter_numeros=manter)
            self.assertEqual((md.count("6.588.012,00"), "PREFEITURA" in md), (vezes, False), manter)
        for numero in ("R$ 1.967.578,00", "04.122.5001.112587", "100,00"):
            self.assertTrue(comum.NUMERO_SO.fullmatch(numero), numero)
        self.assertFalse(comum.NUMERO_SO.fullmatch("Lei 15.416"))

    def test_dia_sozinho_na_linha(self):
        # 1990: o dia datilografado na lacuna sai sozinho na linha; o número de página fica na ponta da página
        texto = ("LEI N° 6.603\n28\nDE Dezembro DE 1990.\nDenomina de rua ROSILDA GONDIM DA SILVA.\f"
                 "2\nArt. 2º Esta Lei entra em vigor na data de sua publicação.\n3")
        for manter in (False, True):
            md = comum.texto_pdf_para_md(texto, manter_numeros=manter)
            palavras = md.split()
            self.assertEqual(("28" in palavras, "2" in palavras, "3" in palavras), (manter, False, False), manter)
            # sem o dia, a linha vazia que fica no lugar dele parte a epígrafe em dois parágrafos
            self.assertEqual("LEI N° 6.603 28 DE Dezembro DE 1990." in md, manter, manter)


class DocumentoParaMd(unittest.TestCase):
    """O recorte só entra no PDF lido por OCR; o do carimbo, só quando o OCR da página inteira leu o carimbo."""

    CORPO = "Art. 1º Fica o Poder Executivo autorizado a abrir crédito especial no orçamento vigente do Município.\n"

    def converter(self, ocr_inteiro, **opcoes):
        chamadas = []

        def recortado(bruto, carimbo_1doc=False, timbre=False):
            chamadas.append({"carimbo_1doc": carimbo_1doc, "timbre": timbre})
            return self.CORPO, None

        with patch.object(comum, "extrair_texto", return_value=(None, "")), \
                patch.object(comum, "ocr_pdf_detalhado", return_value=(ocr_inteiro, "pagina")), \
                patch.object(comum, "ocr_pdf_recortado", side_effect=recortado):
            corpo, motivo = comum.documento_para_md(b"%PDF-1.4 sem texto", "https://x/a.pdf", **opcoes)
        return corpo, motivo, chamadas

    def test_carimbo_lido_pelo_ocr_liga_o_recorte(self):
        corpo, motivo, chamadas = self.converter(self.CORPO + "a validade das assinaturas, acesse", carimbo_1doc=True)
        self.assertIsNone(motivo)
        self.assertEqual(chamadas, [{"carimbo_1doc": True, "timbre": False}])
        self.assertTrue(corpo.startswith(comum.AVISO_OCR) and "assinaturas" not in corpo)

    def test_sem_carimbo_no_ocr_so_o_timbre(self):
        _, _, chamadas = self.converter(self.CORPO, carimbo_1doc=True, timbre=True)
        self.assertEqual(chamadas, [{"carimbo_1doc": False, "timbre": True}])

    def test_sem_opcao_nada_muda(self):
        corpo, motivo, chamadas = self.converter(self.CORPO + "a validade das assinaturas")
        self.assertEqual((chamadas, motivo), ([], None))
        self.assertIn("assinaturas", corpo)

    def test_timbre_sai_da_camada_de_texto(self):
        camada = TimbreNaCamadaDeTexto.TIMBRE + TimbreNaCamadaDeTexto.LEI + "\n" + self.CORPO
        for timbre in (True, False):
            with patch.object(comum, "extrair_texto", return_value=(None, camada)), \
                    patch.object(comum, "pdf_escaneado", return_value=False):
                corpo, motivo = comum.documento_para_md(b"%PDF-1.4 com texto", "https://x/a.pdf", timbre=timbre)
            self.assertIsNone(motivo)
            self.assertIn("10.703", corpo)
            self.assertEqual("Napoleão" in corpo, not timbre, timbre)

    def test_texto_do_ocr_nao_passa_pela_camada_de_texto(self):
        with patch.object(comum, "sem_timbre_na_camada_de_texto") as camada:
            self.converter(self.CORPO, timbre=True)
        camada.assert_not_called()

    def test_numero_na_borda_fica_so_no_texto_recortado(self):
        texto = "\f".join(NumeroNaBorda.PAGINAS)
        with patch.object(comum, "extrair_texto", return_value=(None, "")), \
                patch.object(comum, "ocr_pdf_detalhado", return_value=(texto, "pagina")), \
                patch.object(comum, "ocr_pdf_recortado", return_value=(texto, None)):
            recortado, _ = comum.documento_para_md(b"%PDF-1.4 sem texto", "https://x/a.pdf", timbre=True)
            inteiro, _ = comum.documento_para_md(b"%PDF-1.4 sem texto", "https://x/a.pdf")
        self.assertEqual((recortado.count("6.588.012,00"), inteiro.count("6.588.012,00")), (2, 0))

    def test_recusa_do_recorte_recusa_o_documento(self):
        with patch.object(comum, "extrair_texto", return_value=(None, "")), \
                patch.object(comum, "ocr_pdf_detalhado", return_value=(self.CORPO + "1doc.com.br/verif", "pagina")), \
                patch.object(comum, "ocr_pdf_recortado", return_value=(None, "o corpo encosta na faixa")):
            self.assertEqual(comum.documento_para_md(b"%PDF-1.4", "https://x/a.pdf", carimbo_1doc=True),
                             (None, "o corpo encosta na faixa"))


class SaplJoaoPessoa(unittest.TestCase):
    """O coletor do SAPL liga os dois recortes para João Pessoa e os passa até o documento_para_md."""

    def test_joao_pessoa_tem_carimbo_e_timbre(self):
        import baixar_organicas_sapl as b
        self.assertIn("sapl.joaopessoa.pb.leg.br", b.HOSTS_CARIMBO_1DOC & b.HOSTS_TIMBRE_COM_FIO)

    def test_corpo_de_fonte_passa_o_timbre(self):
        import baixar_organicas_sapl as b
        with patch.object(b, "documento_para_md", return_value=("corpo", None)) as conversao:
            b.corpo_de_fonte(b"%PDF-1.4", "https://x/a.pdf", carimbo_1doc=True, timbre=True)
        self.assertEqual(conversao.call_args.kwargs, {"colunas": False, "carimbo_1doc": True, "timbre": True, "leiaute": None})

    def test_executar_liga_o_timbre_pelo_host(self):
        import ast
        import baixar_organicas_sapl as b
        with open(b.__file__, encoding="utf-8") as f:
            arvore = ast.parse(f.read())
        executar = next(n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name == "executar")
        chamadas = [n for n in ast.walk(executar) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "corpo_de_fonte"]
        self.assertEqual(len(chamadas), 1)
        opcoes = {k.arg: ast.unparse(k.value) for k in chamadas[0].keywords}
        self.assertEqual(opcoes.get("timbre"), "host in HOSTS_TIMBRE_COM_FIO")
        self.assertEqual(opcoes.get("carimbo_1doc"), "host in HOSTS_CARIMBO_1DOC")


if __name__ == "__main__":
    unittest.main()
