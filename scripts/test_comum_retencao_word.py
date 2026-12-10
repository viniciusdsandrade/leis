"""O .doc do Word que html_do_doc_word retém antes do textutil (comum.motivo_retencao_word): com comentários de
revisão, que o textutil põe no texto; com notas de rodapé ou de fim no Word 6 ou 95, que ele não traz; e, do Word 97
em diante, com imagem ou objeto embutido no texto do ato, que ele também não traz, ou com caixa de texto, que ele põe
no fim do documento."""
import os
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (DocWordRetido, documento_para_md, extrair_texto, html_do_doc_word,  # noqa: E402
                   motivo_retencao_docx, motivo_retencao_word, texto_do_word)
from test_comum_campos_word import cfb, doc_word, textutil  # noqa: E402

# posições, no FIB, do tamanho das notas de rodapé, dos comentários e das notas de fim
NOTAS_97, COMENTARIOS_97, NOTAS_DE_FIM_97 = 0x50, 0x5C, 0x60
NOTAS_6, COMENTARIOS_6, NOTAS_DE_FIM_6 = 0x38, 0x44, 0x48
WORD_6 = 0x0068  # o nFib do Word 95, o do .doc do Código Tributário de Porto Alegre
ASSINATURA_6 = {0: WORD_6 << 16 | 0xA5DC}  # wIdent e nFib do FIB desse .doc
TEXTO = ("Art. 1º Esta Lei entra em vigor.\r", True)
HTML, TXT = "<p>Art. 1º Esta Lei entra em vigor.</p>", "Art. 1º Esta Lei entra em vigor.\n"


class MotivoRetencaoWordTest(unittest.TestCase):
    def test_comentarios_retem_o_word_97_e_o_word_6(self):
        for nfib, contagens in ((0x00C1, {COMENTARIOS_97: 1949}), (WORD_6, {**ASSINATURA_6, COMENTARIOS_6: 1949}),
                                (WORD_6, {COMENTARIOS_6: 1949})):
            with self.subTest(contagens=contagens):
                motivo = motivo_retencao_word(doc_word(TEXTO, nfib=nfib, contagens=contagens))
                self.assertEqual(motivo, "comentários de revisão do Word, que o textutil põe no texto; conferir o "
                                         "documento")

    def test_notas_retem_so_o_word_6(self):
        for posicao in (NOTAS_6, NOTAS_DE_FIM_6):
            with self.subTest(posicao=hex(posicao)):
                motivo = motivo_retencao_word(doc_word(TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, posicao: 5568}))
                self.assertEqual(motivo, "notas de rodapé ou de fim do Word 6 ou 95, que o textutil não traz; "
                                         "conferir o documento")
        # do Word 97 em diante, o textutil traz as notas
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={NOTAS_97: 5568, NOTAS_DE_FIM_97: 30})))

    def test_cada_versao_le_o_tamanho_no_seu_lugar(self):
        # no Word 97, 0x44 e 0x48 são lProductCreated e lProductRevised
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={COMENTARIOS_6: 7, NOTAS_DE_FIM_6: 7})))
        # no Word 6, 0x5C e 0x60 vêm depois do ccpHdrTxbx e já não são tamanhos de parte do documento
        self.assertIsNone(motivo_retencao_word(doc_word(
            TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, COMENTARIOS_97: 7, NOTAS_DE_FIM_97: 7})))
        # o nFib 0xC1 já é do Word 97
        self.assertIsNotNone(motivo_retencao_word(doc_word(TEXTO, nfib=0x00C1, contagens={COMENTARIOS_97: 1})))
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, nfib=0x00C1, contagens={NOTAS_97: 1})))

    def test_documento_sem_comentarios_nem_notas_passa(self):
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO)))
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, nfib=WORD_6, contagens=ASSINATURA_6)))

    def test_o_que_nao_e_word_passa(self):
        self.assertIsNone(motivo_retencao_word(cfb({"Workbook": b"\x09\x08" * 3000})))
        self.assertIsNone(motivo_retencao_word(b"%PDF-1.4"))
        # assinatura que não é a do Word 6 em diante (0xA59B é a do Word 2)
        self.assertIsNone(motivo_retencao_word(doc_word(TEXTO, contagens={0: 0x00C1A59B, COMENTARIOS_97: 1949})))
        # FIB curto demais para ter as contagens
        self.assertIsNone(motivo_retencao_word(cfb({"WordDocument": b"\xec\xa5\xc1\x00".ljust(0x63, b"\0")})))


# no FIB: o tamanho do texto das caixas de texto e os pares das âncoras dos objetos desenhados e do OfficeArt
CAIXAS_DE_TEXTO_97, PAR_ANCORAS, PAR_OFFICEART = 0x64, 40, 50
EPIGRAFE = "LEI Nº 11.130, DE 3 DE SETEMBRO DE 2018\r"
IMAGEM = "imagem ou objeto do Word que o textutil não traz ({}); conferir o documento"
CAIXA = "caixa de texto do Word, que o textutil põe no fim do texto; conferir o documento"
LINHA, FIGURA, CAIXA_DE_TEXTO = 20, 75, 202  # tipos de forma do OfficeArt
TEXTO_DA_FORMA, IMAGEM_DA_FORMA, PREENCHIMENTO = 0x0080, 0x0104, 0x0186


def registro(versao, instancia, tipo, conteudo=b""):
    return struct.pack("<HHI", versao | instancia << 4, tipo, len(conteudo)) + conteudo


def forma(spid, tipo, propriedades=None, grupo=False):
    """O registro de uma forma do OfficeArt: a identidade (id e opções) e as propriedades."""
    propriedades = propriedades or {}
    return registro(0xF, 0, 0xF004, registro(2, tipo, 0xF00A, struct.pack("<II", spid, 1 if grupo else 0))
                    + registro(3, len(propriedades), 0xF00B,
                               b"".join(struct.pack("<HI", opid, valor) for opid, valor in propriedades.items())))


def desenhos(ancoras, *formas, fim=None):
    """`na_tabela` do doc_word com os objetos desenhados: as âncoras [(posição no texto, id da forma)] e o OfficeArt,
    com o registro do documento e um desenho do texto principal, que tem um grupo com as formas dadas."""
    posicoes = [cp for cp, _ in ancoras] + [fim if fim is not None else max(cp for cp, _ in ancoras) + 1]
    plc = struct.pack(f"<{len(posicoes)}I", *posicoes) + b"".join(
        struct.pack("<I", spid).ljust(26, b"\0") for _, spid in ancoras)
    return {PAR_ANCORAS: plc,
            PAR_OFFICEART: registro(0xF, 0, 0xF000) + b"\0" + registro(
                0xF, 0, 0xF002, registro(0, 0, 0xF008, b"\0" * 8) + registro(0xF, 0, 0xF003, b"".join(formas)))}


class ImagemEObjetoWordTest(unittest.TestCase):
    def motivo(self, texto, **mais):
        return motivo_retencao_word(doc_word((texto, True), **mais))

    def test_imagem_em_linha_depois_do_titulo_retem(self):
        # as tabelas da Lei 11.130/2018 de Belo Horizonte são imagens
        self.assertEqual(self.motivo(EPIGRAFE + "Art. 1º A tabela é esta:\r\x01\rArt. 2º Esta Lei entra em vigor.\r"),
                         IMAGEM.format("1 em linha"))
        self.assertEqual(self.motivo(EPIGRAFE + "Tabela 1.1 \x01\rTabela 1.2 \x01\r"), IMAGEM.format("2 em linha"))

    def test_brasao_do_timbre_passa(self):
        timbre = "\x01\rESTADO DE ALAGOAS\rGABINETE DO GOVERNADOR\r"
        lei = "LEI N.º 6.169, DE 31 DE JULHO DE 2000.\rArt. 1º Texto.\r"
        self.assertIsNone(self.motivo(timbre + lei))
        # o brasão na mesma linha do título, antes da primeira letra
        self.assertIsNone(self.motivo("\x01 " + lei))
        # as leis de Alagoas repetem o timbre, com o brasão, na folha do anexo
        self.assertIsNone(self.motivo(timbre + lei + timbre + "ANEXO ÚNICO À LEI N.º 6.169\rQuadro de cargos\r"))
        # a imagem que não vem à frente do timbre conta
        self.assertEqual(self.motivo(timbre + lei + timbre + "ANEXO ÚNICO\r\x01\r"), IMAGEM.format("1 em linha"))

    def test_o_timbre_cabe_em_poucas_letras(self):
        # a imagem depois de muito texto não é timbre, ainda que antes da primeira linha com cara de título
        anexo = "ANEXO I\r" + "Quadro de vencimentos dos cargos de provimento efetivo da carreira.\r" * 8
        self.assertEqual(self.motivo(anexo + "\x01\rLei nº 9.795, de 2009, art. 3º\r"), IMAGEM.format("1 em linha"))
        # e o sumário antes do título não muda o lugar do logotipo, que está no começo
        sumario = "\x01\rSUMÁRIO\r" + "TÍTULO I – DISPOSIÇÕES PRELIMINARES 4\r" * 12
        self.assertIsNone(self.motivo(sumario + "LEI ORGÂNICA DO MUNICÍPIO DE BELO HORIZONTE\rArt. 1º Texto.\r"))

    def test_documento_sem_titulo_conta_tudo(self):
        self.assertEqual(self.motivo("\x01\rANEXO VII\rAfastamentos mínimos\r"), IMAGEM.format("1 em linha"))

    def test_campo_de_objeto_retem(self):
        # a tabela de despesa da Lei 1.470/2002 do Acre é uma planilha do Excel
        self.assertEqual(self.motivo(EPIGRAFE + "Art. 1º Quadro:\r\x13 EMBED Excel.Sheet.8 \x14\x01\x15\r"),
                         IMAGEM.format("1 em linha; EMBED Excel.Sheet.8"))
        self.assertEqual(self.motivo(EPIGRAFE + '\x13 INCLUDEPICTURE "http://portal6.pbh.gov.br/a.gif" \\d \x15\r'),
                         IMAGEM.format("INCLUDEPICTURE"))
        self.assertEqual(self.motivo(EPIGRAFE + "x = \x13 EQ \\f(1;2) \x15 e \x13 embed Equation.3 \x14\x01\x15\r"),
                         IMAGEM.format("1 em linha; EMBED Equation.3, EQ"))
        # no timbre, o brasão colado do Paint passa
        self.assertIsNone(self.motivo("\x13 EMBED PBrush \x14\x01\x15\rESTADO DE ALAGOAS\r" + EPIGRAFE))

    def test_dado_de_hyperlink_e_campo_de_texto_passam(self):
        # dentro da instrução, o 0x01 é o dado do campo, e não imagem
        self.assertIsNone(self.motivo(EPIGRAFE + 'Lei nº \x13 HYPERLINK "https://exemplo.leg.br/6939" \x01\x146.939\x15\r'))
        self.assertIsNone(self.motivo(EPIGRAFE + "Tabela \x13 SEQ Tabela \\* ARABIC \x141\x15 e \x13 PRIVATE \x15\r"))

    def test_objeto_desenhado_conta_pelo_que_e(self):
        texto = EPIGRAFE + "Art. 1º Mapa:\r\x08\rArt. 2º Texto.\r"
        cp = texto.index("\x08")
        casos = (
            (forma(1026, FIGURA, {IMAGEM_DA_FORMA: 1}), IMAGEM.format("1 em figura ancorada")),
            (forma(1026, 1, {PREENCHIMENTO: 2}), IMAGEM.format("1 em figura ancorada")),
            (forma(1026, 0, grupo=True), IMAGEM.format("1 em grupo de formas")),
            (forma(1099, FIGURA, {IMAGEM_DA_FORMA: 1}), IMAGEM.format("1 em desenho que o arquivo não descreve")),
            (forma(1026, LINHA), None),
            (forma(1026, 1, {0x0181: 0xFFFFFF}), None),
        )
        for registro_da_forma, esperado in casos:
            with self.subTest(esperado=esperado):
                self.assertEqual(self.motivo(texto, na_tabela=desenhos([(cp, 1026)], registro_da_forma)), esperado)
        # sem o OfficeArt, não se sabe o que a âncora mostra
        self.assertEqual(self.motivo(texto), IMAGEM.format("1 em desenho que o arquivo não descreve"))
        # a figura solta do timbre passa, e a posição do Word conta o caractere fora do plano básico como dois
        self.assertIsNone(motivo_retencao_word(doc_word(
            ("\x08\r" + EPIGRAFE, True), na_tabela=desenhos([(0, 1026)], forma(1026, FIGURA, {IMAGEM_DA_FORMA: 1})))))
        astral = EPIGRAFE + "Art. 1º 𝑥 \x08\r"
        self.assertEqual(
            motivo_retencao_word(doc_word((astral, False), na_tabela=desenhos(
                [(astral.index("\x08") + 1, 1026)], forma(1026, FIGURA, {IMAGEM_DA_FORMA: 1})))),
            IMAGEM.format("1 em figura ancorada"))

    def test_assinatura_no_fecho_passa(self):
        # Lei 7.952/2017 de Alagoas: a assinatura do governador, entre a data e o nome
        fecho = ("Art. 2º Esta Lei entra em vigor.\rPALÁCIO REPÚBLICA DOS PALMARES, em Maceió, 12 de dezembro"
                 "                       de 2017, 200 anos de Emancipação Política e 128 anos de República.\r\r")
        nome = "\r\rJOSÉ RENAN VASCONCELOS CALHEIROS FILHO\rGovernador\rPublicada no DOE do dia 13/12/2017.\r"
        figura = forma(1026, FIGURA, {IMAGEM_DA_FORMA: 1})
        texto = EPIGRAFE + fecho + "\x08" + nome
        self.assertIsNone(self.motivo(texto, na_tabela=desenhos([(texto.index("\x08"), 1026)], figura)))
        self.assertIsNone(self.motivo(EPIGRAFE + fecho + "\x01" + nome))
        # duas figuras no fecho, a assinatura e o carimbo (Lei 8.438/2021)
        duas = EPIGRAFE + fecho + "\x08\r\r\x08" + nome
        cps = [i for i, c in enumerate(duas) if c == "\x08"]
        self.assertIsNone(self.motivo(duas, na_tabela=desenhos([(cps[0], 1026), (cps[1], 1027)], figura,
                                                                forma(1027, FIGURA, {IMAGEM_DA_FORMA: 1}))))
        # o cargo na mesma linha do nome
        self.assertIsNone(self.motivo(EPIGRAFE + fecho + "\x01\rFulano de Tal, Prefeito Municipal\r"))

    def test_imagem_fora_do_fecho_conta(self):
        fecho = "Belo Horizonte, 30 de maio de 1986\r"
        casos = (
            # depois do cargo, pode ser anexo
            fecho + "Sérgio Ferrara\rPrefeito de Belo Horizonte\r\x01\r",
            # o anexo logo depois da data
            fecho + "\x01\rANEXO I\rPerímetro\r",
            # o que vem depois tem algarismo: não é nome
            fecho + "\x01\rTabela 1 - Valores de 2026\rPrefeito\r",
            # sem a data antes
            "Art. 3º O mapa é este:\r\x01\rFulano de Tal\rPrefeito\r",
        )
        for texto in casos:
            with self.subTest(texto=texto[-40:]):
                self.assertEqual(self.motivo(EPIGRAFE + texto), IMAGEM.format("1 em linha"))
        # o grupo de formas no fecho conta: é desenho, não assinatura
        texto = EPIGRAFE + fecho + "\x08\rFulano de Tal\rPrefeito\r"
        self.assertEqual(self.motivo(texto, na_tabela=desenhos([(texto.index("\x08"), 1026)],
                                                               forma(1026, 0, grupo=True))),
                         IMAGEM.format("1 em grupo de formas"))

    def test_caixa_de_texto_retem_quando_tem_texto(self):
        # o textutil põe no fim do documento o "AT x VT / VR" da fórmula da Lei 6.706/1994 de Belo Horizonte
        texto = EPIGRAFE + "Art. 1º O valor é:\r\x08\rArt. 2º Texto.\r"
        ancora = desenhos([(texto.index("\x08"), 1026)], forma(1026, CAIXA_DE_TEXTO, {TEXTO_DA_FORMA: 0x10000}))
        for caixas, esperado in (("AT x VT\rVR\r\r", CAIXA), ("\r\r", None)):
            with self.subTest(caixas=caixas):
                bruto = doc_word((texto, True), (caixas, True), ccp=len(texto),
                                 contagens={CAIXAS_DE_TEXTO_97: len(caixas)}, na_tabela=ancora)
                self.assertEqual(texto_do_word(bruto), (texto, None))
                self.assertEqual(texto_do_word(bruto, 6), (caixas, None))
                self.assertEqual(motivo_retencao_word(bruto), esperado)
        # a caixa de texto do timbre passa: "Atualizada até setembro/2026", na Lei Orgânica de Belo Horizonte
        timbre = "\x08\rLEI ORGÂNICA DO MUNICÍPIO DE BELO HORIZONTE\rArt. 1º Texto.\r"
        self.assertIsNone(motivo_retencao_word(doc_word(
            (timbre, True), ("Atualizada até setembro/2026\r", True), ccp=len(timbre),
            contagens={CAIXAS_DE_TEXTO_97: 29}, na_tabela=desenhos([(0, 1026)], forma(1026, CAIXA_DE_TEXTO, {TEXTO_DA_FORMA: 0x10000})))))

    def test_estrutura_que_nao_fecha_nao_quebra(self):
        texto = EPIGRAFE + "Art. 1º Mapa:\r\x08\r"
        cp = texto.index("\x08")
        quebrado = desenhos([(cp, 1026)], forma(1026, LINHA))
        quebrado[PAR_OFFICEART] = quebrado[PAR_OFFICEART][:21]
        for na_tabela in (quebrado, {PAR_ANCORAS: b"\x01\x02\x03", PAR_OFFICEART: b"\xff" * 40}):
            with self.subTest():
                self.assertEqual(self.motivo(texto, na_tabela=na_tabela),
                                 IMAGEM.format("1 em desenho que o arquivo não descreve"))

    def test_comentarios_vem_antes(self):
        bruto = doc_word((EPIGRAFE + "\x01\r", True), contagens={COMENTARIOS_97: 12})
        self.assertIn("comentários de revisão", motivo_retencao_word(bruto))


class HtmlDoDocWordTest(unittest.TestCase):
    def converter(self, bruto):
        """((html, motivo), vezes que o textutil rodou)"""
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "a.doc")
            with open(src, "wb") as f:
                f.write(bruto)
            with mock.patch("comum.subprocess.run", side_effect=textutil(HTML, TXT)) as run:
                return html_do_doc_word(src), run.call_count

    def test_comentarios_retem_antes_do_textutil(self):
        bruto = doc_word(TEXTO, contagens={COMENTARIOS_97: 1949})
        (html, motivo), vezes = self.converter(bruto)
        self.assertEqual((html, vezes), (None, 0))
        self.assertIn("comentários de revisão do Word", motivo)
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(HTML, TXT)):
            with self.assertRaises(DocWordRetido):
                extrair_texto(bruto, "https://exemplo.leg.br/a.doc")
            corpo, motivo = documento_para_md(bruto, "https://exemplo.leg.br/a.doc")
        self.assertIsNone(corpo)
        self.assertIn("comentários de revisão do Word", motivo)

    def test_imagem_retem_antes_do_textutil(self):
        bruto = doc_word((EPIGRAFE + "Tabela 1.1 \x01\r", True))
        (html, motivo), vezes = self.converter(bruto)
        self.assertEqual((html, vezes), (None, 0))
        self.assertEqual(motivo, IMAGEM.format("1 em linha"))
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), \
                mock.patch("comum.subprocess.run", side_effect=textutil(HTML, TXT)):
            corpo, motivo = documento_para_md(bruto, "https://exemplo.leg.br/a.doc")
        self.assertEqual((corpo, motivo), (None, IMAGEM.format("1 em linha")))

    def test_notas_do_word_6_retem_antes_do_textutil(self):
        (html, motivo), vezes = self.converter(doc_word(TEXTO, nfib=WORD_6, contagens={**ASSINATURA_6, NOTAS_6: 5568}))
        self.assertEqual((html, vezes), (None, 0))
        self.assertIn("Word 6 ou 95", motivo)

    def test_notas_do_word_97_e_word_6_sem_notas_passam(self):
        for bruto in (doc_word(TEXTO, contagens={NOTAS_97: 120}), doc_word(TEXTO, nfib=WORD_6, contagens=ASSINATURA_6)):
            with self.subTest():
                (html, motivo), vezes = self.converter(bruto)
                self.assertEqual((html, motivo, vezes), (HTML, None, 2))


def docx(*paragrafos):
    """.docx mínimo: o document.xml com os parágrafos dados, cada um texto ou um pedaço de XML já pronto."""
    import io as _io
    import zipfile as _zipfile
    corpo = "".join(p if p.startswith("<") else f"<w:p><w:r><w:t>{p}</w:t></w:r></w:p>" for p in paragrafos)
    buf = _io.BytesIO()
    with _zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", '<?xml version="1.0"?><w:document xmlns:w="w"><w:body>' + corpo
                   + "</w:body></w:document>")
    return buf.getvalue()


FIGURA_DOCX = '<w:p><w:r><w:drawing><wp:inline><a:graphic><pic:pic><a:blip r:embed="rId5"/></pic:pic></a:graphic></wp:inline></w:drawing></w:r></w:p>'
CAIXA_DOCX = '<w:p><w:r><w:drawing><wps:wsp><wps:txbx><w:txbxContent><w:p><w:r><w:t>Nota</w:t></w:r></w:p></w:txbxContent></wps:txbx></wps:wsp></w:drawing></w:r></w:p>'


class ImagemDocxTest(unittest.TestCase):
    MOTIVO = "imagem ou objeto do Word que o textutil não traz (1 no .docx); conferir o documento"

    def test_anexo_em_imagem_retem(self):
        # Lei 9.431/2024 de Alagoas: o Anexo Único, a tabela do crédito, é uma imagem
        bruto = docx("LEI Nº 9.431, DE 17 DE DEZEMBRO DE 2024.", "Art. 1º Fica aberto o crédito do Anexo Único.",
                      "ANEXO ÚNICO", FIGURA_DOCX)
        self.assertEqual(motivo_retencao_docx(bruto), self.MOTIVO)
        self.assertEqual(motivo_retencao_docx(docx("LEI Nº 1, DE 2 DE MAIO DE 2020", "Art. 1º Texto.",
                                                   "<w:p><w:r><w:object><o:OLEObject ProgID=\"Excel.Sheet.8\"/></w:object></w:r></w:p>")),
                         self.MOTIVO)
        with mock.patch("comum.shutil.which", return_value="/usr/bin/textutil"), self.assertRaises(DocWordRetido):
            extrair_texto(bruto, "x.docx")

    def test_timbre_assinatura_e_caixa_passam(self):
        # o brasão antes do título (Lei Complementar 78/2006 do Piauí)
        self.assertIsNone(motivo_retencao_docx(docx(FIGURA_DOCX, "LEI COMPLEMENTAR Nº 78, DE 01 DE DEZEMBRO DE 2006",
                                                    "Art. 1º Texto.")))
        # a assinatura entre a data e o nome de quem assina
        self.assertIsNone(motivo_retencao_docx(docx("LEI Nº 1, DE 2 DE MAIO DE 2020", "Art. 1º Texto.",
                                                    "Maceió, 2 de maio de 2020.", FIGURA_DOCX, "FULANO DE TAL",
                                                    "Governador")))
        # a caixa de texto e a forma sem imagem: o textutil traz o texto dela
        self.assertIsNone(motivo_retencao_docx(docx("LEI Nº 1, DE 2 DE MAIO DE 2020", "Art. 1º Texto.", CAIXA_DOCX)))
        # o que não é .docx passa
        self.assertIsNone(motivo_retencao_docx(b"PK\x03\x04 quebrado"))


if __name__ == "__main__":
    unittest.main()
