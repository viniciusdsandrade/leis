"""Trava de legibilidade do OCR no baixar_organicas_sapl.py: o léxico-base para o município com poucos atos sem OCR
(João Pessoa tinha 2) e a trava em todo host, não só em Campinas."""
import ast
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_organicas_sapl as b  # noqa: E402

CABECALHO = '---\ntitulo: "Lei"\n---\n\n'

# Lei recente de capital nordestina, com nomes próprios de lá: o OCR limpo tem de passar só com o léxico-base.
LIMPO = ("Dispõe sobre a denominação de logradouro público no Município de João Pessoa e dá outras providências. "
         "A Câmara Municipal de João Pessoa aprova e o Prefeito Municipal sanciona a seguinte Lei: Art. 1º Fica "
         "denominada Rua José Pereira da Silva a atual Rua Projetada, localizada no bairro de Mangabeira. Art. 2º "
         "As despesas decorrentes da execução desta Lei correrão por conta de dotações orçamentárias próprias. "
         "Art. 3º Esta Lei entra em vigor na data de sua publicação, revogadas as disposições em contrário.")

# Camada de OCR de um decreto de Sergipe de 1978, da amostra do LegisOn: tem de ficar retida.
RUIM = ("Decreto M.^JCC DiiZl Di; OUTUBRO VE 1978 Aprova reformulação de Programas cie Aplicação do Fuudo de Participa "
        "ção dos Municípios (FPM), e dá osT tras providencias. O GOVERNADOR 1.0 EsiTADO D12 SERGIPE, no uso ».<e suas "
        "atribuições legais e de acordo com o item III, art. 79 do 1>.-ereto Fc derai n9 77. 565, dc 10 dc maio de "
        "1076, e Parecer CONDE.SE/CATM-U0l, de 2 DECRETA; Art. 1º - Ficam aprovada.*» as modificações? propostas P£ los "
        "Executivos Municipais, aos Programas de Aplicação do FUNDO DE PARTICIPAÇÃO r 08 MUNICÍPIOS (FPM), para o "
        "corrente exercício 197o, dt Art. 4º - Revo >am-se as disposições em.contrário. JCSÊ ROLLEMiJERG LEITE "
        "GOVERNADORDO ESTADO Maria Tcrciia Fciizola Soares Secretário Gerai do Governo, Em Exercício GoyrtMO po estado "
        "de SEiGirE CONSOLIDAÇÃO GERAL DA REF OftMULAÇÃO DOS PIANOS DE APLICAÇÃO OO F.P.M. EXERCÍCIO FINANCEIRO DE "
        "Valoram CATEGORIA ECONÔMICA Hnlto")


def ato(pasta, nome, corpo):
    p = pasta / nome
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(CABECALHO + corpo, encoding="utf-8")


class LexicoDoMunicipio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        raiz = Path(tmp.name)
        self.pasta, self.cache = raiz / "municipais/PB/joao-pessoa", raiz / "cache"
        self.base = raiz / "base.json"
        self.base.write_text(json.dumps(["orçamento", "suplementar"]), encoding="utf-8")

    def lexico(self, minimo=300):
        with patch.object(b, "LEXICO_BASE", self.base), patch.object(b, "MINIMO_DE_ATOS_DO_LEXICO_PROPRIO", minimo):
            return b.lexico_do_municipio(self.pasta, self.cache)

    def test_municipio_com_poucos_atos_sem_ocr_ganha_o_lexico_base(self):
        for i in range(3):
            ato(self.pasta, f"leis-ordinarias/{i}.md", "Fica denominada a praça Tambaú.")
        lexico = self.lexico()
        self.assertIn("tambaú", lexico)  # do município: está em três atos
        self.assertIn("orçamento", lexico)  # do léxico-base
        self.assertEqual(json.loads((self.cache / "lexico-municipio.json").read_text()), sorted(lexico))

    def test_municipio_com_atos_bastantes_fica_so_com_o_proprio(self):
        for i in range(3):
            ato(self.pasta, f"leis-ordinarias/{i}.md", "Fica denominada a praça Tambaú.")
        lexico = self.lexico(minimo=3)
        self.assertIn("tambaú", lexico)
        self.assertNotIn("orçamento", lexico)

    def test_ato_com_ocr_nao_conta_nem_empresta_palavras(self):
        for i in range(3):
            ato(self.pasta, f"leis-ordinarias/{i}.md",
                b.AVISO_OCR_INICIO + " sem revisão.\n\nFica denominada a praça Tambaú.")
        lexico = self.lexico(minimo=1)  # nenhum ato sem OCR: o léxico-base entra
        self.assertNotIn("tambaú", lexico)
        self.assertIn("orçamento", lexico)


@unittest.skipUnless(b.LEXICO_BASE.exists(), "o checkout esparso do CI só traz os .py de scripts/")
class LexicoBase(unittest.TestCase):
    def setUp(self):
        self.lexico = json.loads(b.LEXICO_BASE.read_text(encoding="utf-8"))

    def test_versionado_em_ordem_e_sem_repeticao(self):
        self.assertEqual(self.lexico, sorted(set(self.lexico)))
        self.assertGreater(len(self.lexico), 15000)
        self.assertLessEqual({"decreto", "prefeito", "município", "orçamentárias", "revogadas"}, set(self.lexico))

    def test_ocr_limpo_passa_e_ocr_ilegivel_fica_retido(self):
        lexico = set(self.lexico)
        self.assertGreaterEqual(b.legibilidade(LIMPO, lexico), 0.9)
        self.assertLess(b.legibilidade(RUIM, lexico), b.LEGIBILIDADE_MINIMA)


class TravaEmTodoHost(unittest.TestCase):
    def test_a_trava_so_depende_de_o_texto_vir_de_ocr(self):
        """Até 7/12/2026 a trava ficava no bloco de Campinas, e o OCR dos outros hosts saía sem ela."""
        arvore = ast.parse(Path(b.__file__).read_text(encoding="utf-8"))
        executar = next(n for n in ast.walk(arvore) if isinstance(n, ast.FunctionDef) and n.name == "executar")
        chamadas = [n for n in ast.walk(executar)
                    if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "legibilidade"]
        self.assertEqual(len(chamadas), 1)

        def caminho(no, alvo, pilha=()):
            if no is alvo:
                return list(pilha)
            for filho in ast.iter_child_nodes(no):
                achado = caminho(filho, alvo, (*pilha, no))
                if achado is not None:
                    return achado
            return None

        condicoes = [ast.unparse(n.test) for n in caminho(executar, chamadas[0]) if isinstance(n, ast.If)]
        self.assertEqual(condicoes, ["corpo.startswith(AVISO_OCR_INICIO)"])


class CopiasDoHtml(unittest.TestCase):
    def test_fica_uma_copia_do_documento_repetido(self):
        doc = b"<html><body>LEI</body></html>"
        self.assertEqual(b.uma_copia_do_html(doc * 3), (doc, "o arquivo oficial traz o mesmo documento três vezes, iguais, e este arquivo traz uma"))
        longo = b"<html><body>" + b"LEI " * 300 + b'<a href="http://legislacaosirel-des.procempa.com.br/a.pdf">Anexo</a><p>MAPA</p>'
        oficial = longo.replace(b"-des.procempa.com.br", b".portoalegre.rs.gov.br")[:-3]
        self.assertEqual(b.uma_copia_do_html(longo * 2 + oficial)[0], oficial)
        for bruto in (longo + longo.replace(b"MAPA", b"TABELA"), doc, doc + doc.replace(b"LEI", b"LEI 2"), b"%PDF-1.4 <html><html>", b"\xd0\xcf\x11\xe0"):
            self.assertEqual(b.uma_copia_do_html(bruto), (bruto, None))


class BrasaoDoSirel(unittest.TestCase):
    def test_sai_so_o_resto_da_figura(self):
        for lixo in ('<table><tr>; font-size: 10pt"&gt;gif" alt="brasao.gif (2807 bytes)" width="50"&gt;</tr></table>\n\n',
                     "brasao.g Prefeitura Municipal de Porto (2807 Alegre bytes)\n\n", "brasao.gif Prefeitura Municipal de Porto (2807 bytes) Alegre\n\n"):
            self.assertEqual(b.sem_brasao_do_sirel(lixo + "LEI Nº 1"), "LEI Nº 1")
        self.assertEqual(b.sem_brasao_do_sirel("Prefeitura Municipal de Porto Alegre\n\nLEI"), "Prefeitura Municipal de Porto Alegre\n\nLEI")


class CamadaDoEscaner(unittest.TestCase):
    def test_o_aviso_da_camada_do_escaner_liga_a_trava(self):
        """26 leis de Porto Alegre de 1991 sairiam com "a Despesa d~ Administraç~o ~ireta", sem aviso nenhum."""
        self.assertTrue(b.AVISO_CAMADA_DE_OCR.startswith(b.AVISO_OCR_INICIO))
        codigo = Path(b.__file__).read_text(encoding="utf-8")
        self.assertLess(codigo.index("corpo = AVISO_CAMADA_DE_OCR + corpo"), codigo.index("leg = legibilidade(corpo, lexico)"))


class MotorDeOCR(unittest.TestCase):
    """Sem o Vision nem o Tesseract, o PDF escaneado saía como ilegível, em silêncio: a worktree do piloto de João
    Pessoa não tinha o link para o scripts/bin/ocr, em 7/12/2026."""

    def test_sem_vision_nem_tesseract_nao_ha_motor(self):
        import comum
        with patch.object(comum, "OCR_BIN", "/nao/existe/ocr"):
            with patch.object(comum.shutil, "which", return_value=None):
                self.assertFalse(comum.ocr_disponivel())
            with patch.object(comum.shutil, "which", side_effect=lambda programa: "/usr/bin/" + programa):
                self.assertTrue(comum.ocr_disponivel())

    def test_a_coleta_recusa_comecar_sem_motor(self):
        import subprocess
        scripts = Path(b.__file__).resolve().parent
        codigo = ("import runpy, sys; sys.path.insert(0, %r); import comum; comum.OCR_BIN = '/nao/existe/ocr'; "
                  "sys.argv = ['baixar_organicas_sapl.py', '--descobrir', 'sapl.exemplo.leg.br']; "
                  "runpy.run_path(%r, run_name='__main__')") % (str(scripts), str(scripts / "baixar_organicas_sapl.py"))
        with tempfile.TemporaryDirectory() as vazio:  # PATH vazio: nem tesseract nem pdftoppm
            r = subprocess.run([sys.executable, "-I", "-c", codigo], capture_output=True, text=True,
                               env={"PATH": vazio}, timeout=120)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertIn("sem motor de OCR", r.stderr)



class CamadaDeOcr(unittest.TestCase):
    """camada_de_ocr, com as saídas do pdfinfo, do pdffonts e do pdfimages da primeira página."""

    def camada(self, programa, fontes, imagem):
        saidas = {"pdfinfo": f"Creator:        \nProducer:       {programa}\n",
                  "pdffonts": "name type\n---- ----\n" + "".join(f"{f}  Type 1  WinAnsi\n" for f in fontes),
                  "pdfimages": "page num type width height\n----\n" + (f"1 0 image {imagem[0]} {imagem[1]} gray 1\n" if imagem else "")}
        with patch("comum.subprocess.run", side_effect=lambda c, **_k: SimpleNamespace(stdout=saidas[c[0]])):
            return b.camada_de_ocr(b"%PDF-1.5")

    def test_escaner_e_programa_de_ocr(self):
        for programa, fontes, imagem in (("", ["Helvetica"], (2480, 3508)), ("ABBYY FineReader 12 Sprint", ["RKBIQO+Cordia", "LDUOOY+Sylfaen"], (2480, 3508)),
                                         ("Adobe Acrobat Pro 11 Paper Capture Plug-in", ["HiddenHorzOCR", "Helvetica"], (1069, 1228)),
                                         ("", ["HPDFAA+PTSans-Regular"], (1652, 2336)), ("Created By SAMSUNG MFP", ["Helvetica"], (824, 1168))):
            self.assertTrue(self.camada(programa, fontes, imagem), programa or fontes)

    def test_documento_digital_com_brasao_ou_fundo(self):
        for programa, fontes, imagem in (("Microsoft Word 2016", ["ABCDEF+Arial"], (2480, 3508)), ("Microsoft Word 2016", ["Times-Roman"], (300, 320)),
                                         ("Adobe Acrobat Pro DC Paper Capture Plug-in", ["Times-Roman"], (158, 215)), ("", ["ABCDEF+PTSans-Regular", "ABCDEF+Arial"], (1652, 2336))):
            self.assertFalse(self.camada(programa, fontes, imagem), programa or fontes)


if __name__ == "__main__":
    unittest.main()
