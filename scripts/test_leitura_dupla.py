"""Testes da junção das duas leituras do Vision (leitura_dupla) e da montagem pela posição na página (leiaute_ocr)."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
import leiaute_ocr as leiaute  # noqa: E402
import leitura_dupla as dupla  # noqa: E402

VOCABULARIO = set("""art será garantida a liberdade de expressão e manifestação religiosa durante o os as no da do em na que fica instituído programa
municipal cadastro servidores lei entra vigor data sua publicação esta por conta das dotações próprias despesas correrão município
prefeito gabinete joão pessoa cargo quantidade valor professor diretor assessor é vedada cobrança taxa""".split())
TOPO, PE = ("prefeitura de", "joão pessoa", "gabinete do prefeito", "câmara municipal de joão pessoa"), ("prefeitura municipal de joão pessoa",)


def linha(y, texto, x=0.134, largura=None, letra=0.013):
    """Uma linha do leitor, com a largura pelo número de letras."""
    return [x, y, largura or min(0.76, 0.0085 * len(texto)), letra, 0, letra, texto]


def pagina(t, d=None, s=(), r=()):
    return {"t": t, "d": t if d is None else d, "s": list(s), "r": list(r)}


def fundida(*args, **k):
    caixas, relatorio = dupla.fundir(pagina(*args, **k), VOCABULARIO)
    return [c.texto for c in sorted(caixas, key=lambda c: (round(c.meio, 2), c.x))], relatorio


class Fundir(unittest.TestCase):
    def test_comeco_de_linha_que_so_o_segundo_leu(self):
        # Lei 2.069/2026: "Art. 4º Será" impresso e perdido pelo primeiro leitor
        t = [[0.233, 0.593, 0.644, 0.013, 0, 0.013, "garantida a liberdade de expressão e manifestação religiosa durante o"]]
        d = [[0.133, 0.594, 0.746, 0.013, 0, 0.013, "Art. 4º Será garantida a liberdade de expressão e manifestação religiosa durante o"]]
        textos, relatorio = fundida(t, d)
        self.assertEqual(textos, ["Art. 4º Será garantida a liberdade de expressão e manifestação religiosa durante o"])
        self.assertEqual(relatorio["novos"], 3)

    def test_linha_inteira_que_so_um_leu(self):
        a, b = linha(0.3, "Fica instituído o programa municipal"), linha(0.32, "da liberdade religiosa no município")
        self.assertEqual(fundida([a], [a, b])[0], [a[6], b[6]])
        self.assertEqual(fundida([a, b], [a])[0], [a[6], b[6]])
        self.assertEqual(fundida([a], [a, linha(0.32, "xqz wrt")])[0], [a[6]])  # o risco da assinatura

    def test_palavra_errada_fica_a_que_o_vocabulario_conhece(self):
        self.assertEqual(fundida([linha(0.3, "Fica instituído o prograna municipal")], [linha(0.3, "Fica instituido o programa municipal")])[0],
                         ["Fica instituído o programa municipal"])

    def test_rotulos(self):
        for t, d, certo in (("I°", "1º", "1º"), ("82º", "§2º", "§2º"), ("O5", "05", "05"), ("IIl", "III", "III"), ("1º", "19", "1º")):
            with self.subTest((t, d)):
                self.assertEqual(fundida([linha(0.3, f"a taxa {t} da lei")], [linha(0.3, f"a taxa {d} da lei")])[0], [f"a taxa {certo} da lei"])

    def test_numero_em_que_discordam_fica_o_do_primeiro_e_conta(self):
        textos, relatorio = fundida([linha(0.3, "taxa de 1.320,00 da lei")], [linha(0.3, "taxa de 1.820,00 da lei")])
        self.assertEqual((textos, relatorio["duvidas"]), (["taxa de 1.320,00 da lei"], 1))

    def test_letra_solta_da_rubrica(self):
        self.assertEqual(fundida([linha(0.3, "município de João g Pessoa")], [linha(0.3, "município de João Pessoa")])[0], ["município de João Pessoa"])

    def test_sem_o_segundo_leitor(self):
        t = [linha(0.3, "Fica instituído o programa municipal")]
        self.assertEqual(fundida(t, [])[0], [t[0][6]])
        self.assertEqual(dupla.fundir({"t": t, "d": None, "s": [], "r": []}, VOCABULARIO)[0][0].texto, t[0][6])

    def test_mancha_entre_linhas_do_texto(self):
        larga = [linha(0.30, "a" * 90), linha(0.36, "b" * 90)]
        falta = lambda t, s: dupla.falta_no_corpo(*zip(*[dupla.fundir(pagina(t, s=s), VOCABULARIO)]))  # noqa: E731
        self.assertEqual(falta(larga, [[0.2, 0.33, 0.3, 0.012]]), [(1, [0.2, 0.33, 0.3, 0.012])])
        self.assertEqual(falta(larga[:1], [[0.2, 0.33, 0.3, 0.012]]), [])  # a rubrica, depois da última linha
        self.assertEqual(falta(larga, [[0.2, 0.33, 0.01, 0.012]]), [])


def montar(*paginas):
    texto, tabelas, tirados = leiaute.montar([[leiaute.Caixa(x, y, lg, a, 1.0, i, lt, t) for x, y, lg, a, i, lt, t in p] for p in paginas], TOPO, PE)
    return [" ".join(p.split()) for p in texto.replace("\f", "\n\n").split("\n\n") if p.strip()], tabelas, tirados


class Montar(unittest.TestCase):
    CORPO = [linha(0.16, "LEI ORDINÁRIA N° 2.069, DE 20 DE AGOSTO DE 2026.", 0.3), linha(0.20, "INSTITUI O PROGRAMA", 0.49, 0.38),
             linha(0.215, "MUNICIPAL.", 0.49), linha(0.27, "O PREFEITO DO MUNICÍPIO FAÇO SABER QUE O PODER LEGISLATIVO DECRETA E EU SANCIONO", largura=0.745),
             linha(0.287, "A SEGUINTE LEI:"), linha(0.33, "Art. 1º Fica instituído o programa municipal, na forma da lei que o criou e das demais", largura=0.745),
             linha(0.347, "normas."), linha(0.38, "Art. 2º Esta Lei entra em vigor na data de sua publicação.")]

    def test_paragrafos_sem_o_timbre(self):
        timbre = [linha(0.09, "Câmaas Municipal de Joãn Pessoa", 0.39), linha(0.12, "Gabinete do Prefeito", 0.42)]
        paragrafos, tabelas, tirados = montar(timbre + self.CORPO)
        self.assertEqual(paragrafos, ["LEI ORDINÁRIA N° 2.069, DE 20 DE AGOSTO DE 2026.", "INSTITUI O PROGRAMA MUNICIPAL.",
                                      "O PREFEITO DO MUNICÍPIO FAÇO SABER QUE O PODER LEGISLATIVO DECRETA E EU SANCIONO A SEGUINTE LEI:",
                                      "Art. 1º Fica instituído o programa municipal, na forma da lei que o criou e das demais normas.",
                                      "Art. 2º Esta Lei entra em vigor na data de sua publicação."])
        self.assertEqual((tabelas, len(tirados)), ([], 2))

    def test_carimbo_vai_para_o_fim_e_a_frase_que_cita_o_diario_fica(self):
        carimbo = [linha(0.36, "PUBLICADO NO SEMANÁRIO", 0.6), linha(0.375, "OFICIAL N.º 1747", 0.6), linha(0.39, "de 19 a 25 de 07 de 2020", 0.6), linha(0.41, "Fulano", 0.6)]
        paragrafos, _, tirados = montar(self.CORPO[:6] + carimbo)
        self.assertEqual(paragrafos[-1], "PUBLICADO NO SEMANÁRIO OFICIAL N.º 1747 de 19 a 25 de 07 de 2020")
        self.assertEqual(tirados, ["Fulano"])
        frase = linha(0.36, "já publicada no Diário Oficial do Município, e o valor da taxa da lei que a criou no ano", largura=0.745)
        self.assertIn("já publicada no Diário Oficial", montar(self.CORPO[:6] + [frase])[0][-1])

    def test_tabela_e_rotulo_com_espaco_largo(self):
        linhas = [[linha(y, a, 0.15), linha(y, b, 0.5), linha(y, c, 0.7)] for y, a, b, c in (
            (0.42, "CARGO", "QUANTIDADE", "VALOR"), (0.44, "Professor", "10", "1.320,00"), (0.46, "Diretor", "2", "2.100,00"))]
        _, tabelas, _ = montar(self.CORPO + sum(linhas, []))
        self.assertEqual(tabelas, ["| CARGO | QUANTIDADE | VALOR |\n|---|---|---|\n| Professor | 10 | 1.320,00 |\n| Diretor | 2 | 2.100,00 |"])
        artigos = [c for y, n in ((0.42, 3), (0.46, 4), (0.50, 5)) for c in (linha(y, f"Art. {n}º"), linha(y, "É vedada a cobrança da taxa.", 0.25))]
        paragrafos, tabelas, _ = montar(self.CORPO + artigos)
        self.assertEqual((tabelas, paragrafos[-1]), ([], "Art. 5º É vedada a cobrança da taxa."))

    def test_nao_sao_tabelas(self):
        fecho = [linha(0.45, "PAÇO DA PREFEITURA", 0.13), linha(0.45, "MUNICIPAL", 0.4), linha(0.45, "JOÃO", 0.7), linha(0.47, "PESSOA, EM 30", 0.13),
                 linha(0.47, "DE DEZEMBRO", 0.4), linha(0.47, "DE 2003.", 0.7)]
        self.assertEqual(montar(self.CORPO + fecho)[1], [])
        quadro = [c for y, a, b, v in ((0.42, "CARGO", "QUANTIDADE", "VALOR"), (0.44, "Professor", "10", "1,00"), (0.46, "Diretor", "2", "2,00"),
                                       (0.48, "Art. 3º O recurso necessário à", "abertura do crédito", "previsto")) for c in (linha(y, a, 0.13), linha(y, b, 0.5), linha(y, v, 0.75))]
        paragrafos, tabelas, _ = montar(self.CORPO + quadro)
        self.assertNotIn("Art. 3º", tabelas[0])
        self.assertIn("Art. 3º O recurso necessário à", paragrafos[-1])

    def test_caixa_sem_altura_nao_trava(self):
        montar([linha(0.95, "x", letra=0)])


class Rotulos(unittest.TestCase):
    def test_numero_pela_sequencia(self):
        r = leiaute.rotulos_em_sequencia
        self.assertEqual(r("Art. 19 Fica\n\nArt. 2º Esta\n"), "Art. 1º Fica\n\nArt. 2º Esta\n")
        self.assertEqual(r("Art. 1º Fica\n\nArt. 28 Esta\n\nArt. 38 Esta\n\nArt. 45 Esta\n"), "Art. 1º Fica\n\nArt. 2º Esta\n\nArt. 3º Esta\n\nArt. 4º Esta\n")
        self.assertEqual(r("Art. 1e - Fica\n\nArt. 28 Esta\n\nArt. 3º Esta\n").split("\n\n")[1], "Art. 2º Esta")
        self.assertEqual(r("Art. 3º O\n\nArt. 4e - As\n\nArt. 58... (VETADO)\n\nArt. 6º Os\n").split("\n\n")[1:3], ["Art. 4º - As", "Art. 5º ... (VETADO)"])
        self.assertEqual(r("Art. 8º O\n\nArt. 98 Esta\n\nArt. 10 Os\n").split("\n\n")[1], "Art. 9º Esta")
        alteracao = "Art. 1º A lei passa a vigorar assim:\n\nArt. 29 Fica\n\nArt. 30 Fica\n\nArt. 2º Esta\n"
        self.assertEqual(r(alteracao), alteracao)
        self.assertEqual(r("Art. 1º O\n\nArt. 2º O\n\nArt. 3º Fica\n\nArt. A\"' As\n\nArt. 5º Esta\n").split("\n\n")[3], "Art. 4º As")
        self.assertEqual(r("Art. 1º Fica:\n\n81°. Um\n\n82. Dois\n"), "Art. 1º Fica:\n\n§ 1º Um\n\n§ 2º Dois\n")
        self.assertEqual(r("Art. 7°O Poder\n"), "Art. 7° O Poder\n")

    def test_rotulo_torto_do_artigo_que_falta(self):
        r = leiaute.rotulos_em_sequencia
        for torto in ("1rt. 3° O Poder", "Ari. 3\" O Poder", ", 3° - O Poder", "- Art, 3° O Poder"):
            with self.subTest(torto):
                self.assertRegex(r(f"Art. 1º Fica\n\nArt. 2º Esta\n\n{torto}\n\nArt. 4º Esta\n"), "\n\nArt. 3[º°] O Poder\n\nArt. 4º")
        self.assertEqual(r("Art. 1º Fica de João Pessoa rt. 2° Os\n\nArt. 3º Esta\n"), "Art. 1º Fica de João Pessoa\n\nArt. 2º Os\n\nArt. 3º Esta\n")
        citado = "Art. 1º Fica, nos termos do art. 7° Os\n\nArt. 2º Esta\n"
        self.assertEqual(r(citado), citado)

    def test_artigo_ausente(self):
        for numeros, falta in (([1, 2, 3], None), ([1, 3], 2), ([2, 3], 1), ([1, 2, 10, 12, 3], 11), ([1, 3, 2], None), ([5, 6], None)):
            with self.subTest(numeros):
                self.assertEqual(leiaute.artigo_ausente("\n\n".join(f"**Art. {n}{'º' if n < 10 else '.'}** Fica" for n in numeros)), falta)

    def test_restos_do_timbre(self):
        r = leiaute.sem_restos_do_timbre
        self.assertEqual(r("JOÃOPESSOA CARAMETEI\n\nLE ORDINÁRIA N° 12.649\n"), "LEI ORDINÁRIA N° 12.649\n")
        self.assertEqual(r("OLEI ORDINÁRIA N° 13.049\n"), "LEI ORDINÁRIA N° 13.049\n")
        for fica in ("PUBLICADO NO DOE/JP 1082\n\nLEI N° 1\n", "ALTERA a\n\nArt. 1º Fica\n\nLEI N° 1\n"):
            self.assertEqual(r(fica), fica)

    def test_artigo_colado(self):
        self.assertEqual(leiaute.separar_artigos("Art. 2º Do uso. Art. 3º Constituem\n\nArt. 4º Esta"), "Art. 2º Do uso.\n\nArt. 3º Constituem\n\nArt. 4º Esta")
        citado = "Art. 2º Conforme a lei. Art. 9º Constituem\n\nArt. 3º Esta"
        self.assertEqual(leiaute.separar_artigos(citado), citado)


class NoConversor(unittest.TestCase):
    def test_escaneado_para_md(self):
        corpo, motivo = comum.escaneado_para_md([pagina(Montar.CORPO)], TOPO, PE, VOCABULARIO)
        self.assertIsNone(motivo)
        self.assertIn("\n\n**Art. 2º** Esta Lei entra em vigor", corpo)
        corpo, motivo = comum.escaneado_para_md([pagina(Montar.CORPO + [linha(0.36, "x" * 90)], s=[[0.2, 0.343, 0.3, 0.01]])], TOPO, PE, VOCABULARIO)
        self.assertIsNone(corpo)
        self.assertRegex(motivo, "há texto que o OCR não leu na página 1, a 34% da altura")

    def test_retidos(self):
        sem = [linha(0.38, "Art. 3º Esta Lei entra em vigor na data de sua publicação.")]
        self.assertEqual(comum.escaneado_para_md([pagina(Montar.CORPO[:7] + sem)], TOPO, PE, VOCABULARIO),
                         (None, "o art. 2 não aparece no texto que o OCR leu; conferir na imagem"))
        muitas = [linha(0.1 + k / 100, "palavras diferentes lidas pelos leitores daqui " * 2) for k in range(80)]
        outras = [linha(0.1 + k / 100, "borrado ilegivel torto quebrado " * 3) for k in range(80)]
        self.assertRegex(comum.escaneado_para_md([pagina(muitas, outras)], TOPO, PE, VOCABULARIO)[1], "os dois leitores do OCR só concordam em 0%")

    def test_pagina_de_verificacao_da_assinatura_sai(self):
        verificacao = [linha(0.1, "VERIFICAÇÃO DAS ASSINATURAS"), linha(0.2, "Código para verificação: 2D30-5C98"),
                       linha(0.3, "Este documento foi assinado digitalmente pelos seguintes signatários")]
        corpo, motivo = comum.escaneado_para_md([pagina(Montar.CORPO), pagina(verificacao)], TOPO, PE, VOCABULARIO)
        self.assertIsNone(motivo)
        self.assertNotIn("verificação", corpo)

    def test_artigo_que_o_leitor_pulou_e_procurado_em_outra_resolucao(self):
        lidas = []

        def ocr(_, dpi=None):
            lidas.append(dpi)
            return [dpi]

        faltando, inteira = (None, "o art. 2 não aparece no texto que o OCR leu; conferir na imagem"), ("**Art. 1º** Fica criada. " * 9, None)
        with mock.patch.object(comum, "ocr_dupla", ocr), mock.patch.object(
                comum, "escaneado_para_md", lambda paginas, *_: inteira if paginas == [300] else faltando):
            corpo, motivo = comum.pdf_lido_da_imagem(b"%PDF", (TOPO, PE, VOCABULARIO))
        self.assertIsNone(motivo)
        self.assertIn("Fica criada", corpo)
        self.assertEqual(lidas, [None, 200, 300])
        with mock.patch.object(comum, "ocr_dupla", ocr), mock.patch.object(comum, "escaneado_para_md", lambda *_: faltando):
            self.assertEqual(comum.pdf_lido_da_imagem(b"%PDF", (TOPO, PE, VOCABULARIO)), faltando)

    def test_pagina_de_cabeca_para_baixo(self):
        certa = {"t": [[0.1, 0.1, 0.6, 0.02, 0, 0.02, "Art. 1º Fica criada a rua."], [0.1, 0.3, 0.5, 0.02, 0, 0.02, "Art. 2º Esta Lei entra em vigor."]],
                 "d": None, "s": [[0.2, 0.5, 0.1, 0.01]], "r": []}
        virada = {"t": [[1 - x - w, 1 - y - h, w, h, -i, -b, s] for x, y, w, h, i, b, s in certa["t"]], "d": None, "s": [[0.7, 0.49, 0.1, 0.01]], "r": []}
        de_pe = dupla.de_pe(virada)
        for linha, esperada in zip(de_pe["t"] + de_pe["s"], certa["t"] + certa["s"]):
            for a, b in zip(linha, esperada):
                self.assertEqual(a, b) if isinstance(a, str) else self.assertAlmostEqual(a, b)
        self.assertIs(dupla.de_pe(certa), certa)
        self.assertEqual(dupla.de_pe({}), {})

    def test_folhas_escaneadas_de_tras_para_frente(self):
        def pagina(*artigos):
            return {"t": [[0.1, 0.1 * k, 0.5, 0.02, 0, 0.02, f"Art. {n}º Texto."] for k, n in enumerate(artigos, 1)]}

        tres = [pagina(9, 10), pagina(4, 7, 8), pagina(1, 2, 3)]
        self.assertEqual(dupla.em_ordem(tres), tres[::-1])
        for certas in ([pagina(1, 2), pagina(3, 4)], [pagina(167, 2), pagina(3, 5)], [pagina(19, 49), pagina(5, 6)], [pagina(1, 2)], [{}, pagina(1)]):
            self.assertIs(dupla.em_ordem(certas), certas)

    def test_carimbo_de_publicacao_da_paraiba_sai_da_primeira_pagina(self):
        def linha(x, y, largura, texto):
            return [x, y, largura, 0.015, 0, 0.015, texto]

        lei = [linha(0.4143, 0.1206, 0.2122, "ESTADO DA PARAÍBA"), linha(0.1428, 0.1524, 0.1776, "LEI N° 14.760"),
               linha(0.5939, 0.1569, 0.2918, "DE DEZEMBRO DE 2026."), linha(0.5184, 0.2542, 0.3796, "Concede o Título de Cidadão")]
        carimbo = [linha(0.6347, 0.0377, 0.2776, "Certifico, para os devaios fins que esta"), linha(0.6347, 0.0538, 0.2102, "LEI foi publicada no DO E"),
                   linha(0.7049, 0.0665, 0.1947, "02/12/2026"), linha(0.6385, 0.1088, 0.2698, "Gerência Executiva de Registro de Ato"),
                   linha(0.6449, 0.1234, 0.2612, "ogisisção da Casa Civil do Governado")]
        pagina = {"t": carimbo[:2] + lei + carimbo[2:], "d": lei + carimbo[:1], "s": [[0.7, 0.08, 0.1, 0.02]]}
        self.assertEqual(dupla.sem_certidao(pagina), {"t": lei, "d": lei, "s": []})
        # uma frase parecida no texto da lei não basta, e fora do canto de cima ela não conta
        for certa in ({"t": lei + [linha(0.6, 0.2, 0.3, "foi publicada no DOE")]}, {"t": [linha(x, 0.7, w, s) for x, _, w, _, _, _, s in carimbo]}, {}):
            self.assertIs(dupla.sem_certidao(certa), certa)

    def test_artigo_que_a_lei_nao_tem(self):
        corpo = "**Art. 1º** Fica denominada.\n\n**Art. 3º** Esta Lei entra em vigor.\n"
        self.assertEqual(leiaute.artigo_ausente(corpo), 2)
        self.assertIsNone(leiaute.artigo_ausente(corpo, [2]))
        self.assertIsNone(leiaute.artigo_ausente(corpo.replace("**Art. 3º**", "Artigo 2º Compete ao Presidente:\n\n**Art. 3º**")))

    def test_sem_o_vision_o_documento_fica_retido(self):
        with mock.patch.object(comum, "extrair_texto", return_value=(None, "")), mock.patch.object(comum, "ocr_dupla", return_value=None):
            self.assertEqual(comum.documento_para_md(b"%PDF-1.4", "x.pdf", leiaute=(TOPO, PE, VOCABULARIO)),
                             (None, "PDF escaneado, e a leitura dupla do Vision só roda no macOS"))


class ControlesDoWindows(unittest.TestCase):
    def test_o_travessao_do_cp1252(self):
        self.assertEqual("ICMS \x96 L.C. RESÍDUOS\x8d".translate(comum.CONTROLES_DO_WINDOWS), "ICMS – L.C. RESÍDUOS")


if __name__ == "__main__":
    unittest.main()
