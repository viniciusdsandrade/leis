"""Testes da leitura das edições digitais do Diário Oficial de Salvador, com páginas de brinquedo: aqui não há PDF nem poppler."""
import hashlib
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dom_salvador as d  # noqa: E402
import salvador_ocr as o  # noqa: E402

LARGURA, ALTURA = 600.0, 800.0


def linha(x, y, texto, passo=5.0, alto=8.0):
    """As palavras de uma linha que começa em x, cada letra com `passo` de largura."""
    saida = []
    for palavra in texto.split():
        saida.append((x, y, x + passo * len(palavra), y + alto, palavra))
        x += passo * (len(palavra) + 1)
    return saida


def celulas(y, *pares):
    return [(x, y, x + 5.0 * len(t), y + 8.0, t) for x, t in pares]


def textos(pecas):
    return [[" ".join(p[4] for p in f) for f in fileiras] for _, _, fileiras in pecas]


ESQUERDA = ["Art. 1º Fica aprovado o regimento do conselho", "que com este se publica, na forma do anexo", "Art. 2º Este Decreto entra em vigor na data"]
DIREITA = ["de sua publicação, revogadas as disposições", "GABINETE DO PREFEITO, em 11 de dezembro", "o fim da coluna da direita, sem mais nada"]


class Pagina(unittest.TestCase):
    def duas_colunas(self, y=100):
        return [p for i, (a, b) in enumerate(zip(ESQUERDA, DIREITA)) for p in linha(40, y + 12 * i, a, 5.7) + linha(312, y + 12 * i, b)]

    def test_a_esquerda_vem_antes_da_direita(self):
        pecas, aberto = d.pecas_da_pagina(LARGURA, ALTURA, self.duas_colunas())
        self.assertEqual(textos(pecas), [ESQUERDA, DIREITA])
        self.assertFalse(aberto)

    def test_o_cabecalho_da_pagina_fica_de_fora(self):
        pecas, _ = d.pecas_da_pagina(LARGURA, ALTURA, linha(40, 20, "SALVADOR-BAHIA QUINTA-FEIRA") + self.duas_colunas())
        self.assertEqual(textos(pecas), [ESQUERDA, DIREITA])

    def test_a_linha_de_fora_a_fora_separa_as_faixas(self):
        titulo = "PLANO DE APLICAÇÃO BIMESTRAL DA SECRETARIA MUNICIPAL DA SAÚDE DE SALVADOR EM 2012"
        pecas, _ = d.pecas_da_pagina(LARGURA, ALTURA, self.duas_colunas() + linha(60, 200, titulo) + self.duas_colunas(400))
        self.assertEqual(textos(pecas), [ESQUERDA, DIREITA, [titulo], ESQUERDA, DIREITA])

    def test_a_tabela_larga_no_pe_nao_desloca_a_divisoria(self):
        # a tabela tem o seu vão em 265, onde só as linhas de cima cruzam
        tabela = [p for i in range(28) for p in linha(40, 430 + 12 * i, "ESCOLA MUNICIPAL DO BAIRRO") + linha(268, 430 + 12 * i, "RUA DO MEIO, SEM NÚMERO, ZONA URBANA")]
        colunas = [p for i in range(8) for p in self.duas_colunas(100 + 36 * i)]
        pecas, _ = d.pecas_da_pagina(LARGURA, ALTURA, colunas + tabela)
        self.assertEqual(textos(pecas)[:2], [ESQUERDA * 8, DIREITA * 8])


CREDITO = [celulas(100, (40, "PREFEITURA"), (100, "MUN."), (130, "DO"), (150, "SALVADOR"), (250, "CRÉDITO"), (300, "ADICIONAL"), (360, "SUPLEMENTAR")),
           celulas(112, (40, "ÓRGÃO"), (380, "SUPLEMENTAÇÃO"), (490, "ANULAÇÃO")),
           celulas(124, (40, "293002-FGM"), (120, "13.122.045.2000"), (220, "3.3.90.46"), (290, "000"), (400, "4.000")),
           celulas(136, (120, "13.122.045.2000"), (220, "3.1.90.11"), (290, "000"), (500, "4.000")),
           celulas(148, (200, "SUB-TOTAL"), (400, "4.000"), (500, "4.000")),
           celulas(160, (200, "TOTAL"), (240, "GERAL"), (400, "4.000"), (500, "4.000"))]


class Quadros(unittest.TestCase):
    def test_credito(self):
        md, linhas = d.quadro(CREDITO)
        self.assertEqual(linhas, 6)
        self.assertEqual(md.split("\n")[4:], [
            "| Órgão/Unidade | Projeto/Atividade | Elemento de despesa | Fonte | Suplementação | Anulação |",
            "| --- | --- | --- | --- | ---: | ---: |",
            "| 293002-FGM | 13.122.045.2000 | 3.3.90.46 | 000 | 4.000 |  |",
            "|  | 13.122.045.2000 | 3.1.90.11 | 000 |  | 4.000 |",
            "| SUB-TOTAL |  |  |  | 4.000 | 4.000 |",
            "| TOTAL GERAL |  |  |  | 4.000 | 4.000 |"])

    def test_credito_que_nao_soma(self):  # uma soma errada é da publicação; as duas, da leitura
        errado = CREDITO[:5] + [celulas(160, (200, "TOTAL"), (240, "GERAL"), (400, "7.000"), (500, "4.000"))]
        self.assertIsNotNone(d.quadro(errado))
        errado[2] = celulas(124, (40, "293002-FGM"), (120, "13.122.045.2000"), (220, "3.3.90.46"), (290, "000"), (400, "9.000"))
        self.assertIsNone(d.quadro(errado))

    def plano(self, total):
        return [celulas(100, (40, "ORGÃO:"), (80, "26"), (95, "-"), (105, "Secretaria")),
                celulas(112, (40, "U.O"), (90, "CÓDIGO"), (190, "DENOMINAÇÃO"), (330, "FONTE"), (480, "APROVADO")),
                celulas(124, (40, "260002"), (90, "08.122.045.2001"), (190, "Manutenção"), (245, "dos"), (330, "000-Tesouro"), (485, "82.000")),
                celulas(133, (190, "Serviços")),
                celulas(150, (40, "260002"), (90, "14.131.045.2537"), (190, "Informação"), (330, "000-Tesouro"), (485, "10.000")),
                celulas(170, (330, "TOTAL"), (360, "DO"), (375, "ÓRGÃO"), (485, total))]

    def test_plano(self):
        md, linhas = d.plano(self.plano("92.000"))
        self.assertEqual(linhas, 6)
        self.assertIn("| 260002 | 08.122.045.2001 | Manutenção dos Serviços | 000-Tesouro | 82.000 |\n", md)
        self.assertTrue(md.endswith("| TOTAL DO ÓRGÃO |  |  |  | 92.000 |"))
        self.assertIsNone(d.plano(self.plano("99.000")))

    def test_o_decreto_e_o_quadro_dizem_o_mesmo_valor(self):
        corpo = "no valor de R$ {} (reais)\n\n| Suplementação |\n| TOTAL GERAL |  |  |  | 4.000 |  |"
        self.assertIsNone(d.falta_no_anexo(corpo.format("4.000,00")))
        self.assertIn("o quadro soma", d.falta_no_anexo(corpo.format("7.500,00")))

    def test_falta_o_quadro(self):
        ementa = "DECRETO Nº 22.939\n\nAltera o Quadro de Detalhamento da Despesa\n\nO PREFEITO"
        self.assertTrue(d.falta_o_quadro(ementa + "\n\nANEXO AO DECRETO Nº 22.939 / 2012"))
        self.assertFalse(d.falta_o_quadro(ementa + "\n\n| Órgão/Unidade | Projeto |"))
        self.assertTrue(d.falta_o_quadro("DECRETO Nº 23.730\n\nRegulamenta\n\nO PREFEITO\n\nANEXO AO DECRETO Nº 23.730 / 2012"))
        self.assertFalse(d.falta_o_quadro("DECRETO Nº 23.530\n\nProrroga o prazo\n\nO PREFEITO\n\nPrefeito"))


def ato(numero, resto=""):
    return f"DECRETO Nº {numero}\n\nArt. 1º Fica aprovado.\n\nJOÃO HENRIQUE\nPrefeito\n{o.FIM}\n\n{resto}"


class Recorte(unittest.TestCase):
    def test_o_anexo_vai_para_o_decreto_do_seu_numero(self):
        blocos = [("22976", ato("22.976", "ANEXO AO DECRETO Nº 22.978/2012\n\nquadro do 22.978")), ("22978", ato("22.978"))]
        self.assertEqual([a for _, a in d.com_anexos(blocos)], [[], ["ANEXO AO DECRETO Nº 22.978/2012\n\nquadro do 22.978"]])

    def test_o_regimento_que_fala_do_prefeito_nao_acaba_ali(self):
        regimento = "ANEXO AO DECRETO Nº 22.984\n\nArt. 3º Tem por finalidade assessorar o\n\nPrefeito no trato de assuntos militares\n\nArt. 4º Compete ao serviço"
        self.assertEqual(d.com_anexos([("22984", ato("22.984", regimento))])[0][1], [regimento])

    def test_o_anexo_acaba_na_assinatura_de_outro_ato(self):
        resto = "ANEXO AO DECRETO Nº 23.001\n\no anexo\n\nJOÃO HENRIQUE\nPrefeito\n\noutra coisa"
        self.assertEqual(d.com_anexos([("23001", ato("23.001", resto))])[0][1], ["ANEXO AO DECRETO Nº 23.001\n\no anexo"])

    def test_frase_cortada(self):
        self.assertEqual(d.frase_cortada("aos limites do art. 3º\n\nabastecimento, armazenagem"), "abastecimento, armazenagem")
        self.assertIsNone(d.frase_cortada("compete:\n\nproferir parecer"))
        self.assertIsNone(d.frase_cortada("Unidade Temática\n\n| a | b |\n\npara a Cidade"))  # o resto de uma célula

    def test_falta_cargo(self):
        fim = "Prefeito\n\nGERALDO DIAS ABBEHUSEN\n\nChefe da Casa Civil\n\nOSCIMAR ALVES TORRES"
        self.assertTrue(o.falta_cargo("JOÃO HENRIQUE\n\n" + fim))
        self.assertFalse(o.falta_cargo("JOÃO HENRIQUE\n\n" + fim + "\n\nSecretário Municipal da Fazenda, em exercício"))

    def test_assinaturas_na_mesma_linha(self):
        texto = "Chefe da Casa Civil OSCIMAR ALVES TORRES Secretário Municipal de Planejamento"
        self.assertEqual(d.em_markdown(texto, [], []), "Chefe da Casa Civil\n\nOSCIMAR ALVES TORRES\n\nSecretário Municipal de Planejamento")


ANTIGO = """---
titulo: "Decreto nº 23030, de 9 de julho de 2012"
versao_texto: "publicação original no Diário Oficial do Município (Dioly)"
extrator: "dioly-raw-v2"
sha256_extrator_geometria: "aa"
sha256_pdf: "bb"
sha256_texto: "cc"
publicacao: "DOM nº 5647 de 10/07/2012"
baixado_em: 2026-10-29
---

# Decreto nº 23030, de 9 de julho de 2012

{}"""
EDICAO = {"numero": 5647, "data": "2012-07-10", "sha256": "dd", "url": "https://dom.salvador.ba.gov.br/x/pdf", "baixado_em": "2026-12-24"}


class Refazer(unittest.TestCase):
    def refazer(self, antigo, novo):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "decreto.md")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(ANTIGO.format(antigo))
            return d.refazer(caminho, EDICAO, "23030", novo)

    def test_troca_o_texto_corrido_e_guarda_o_cabecalho(self):
        corpo = "DECRETO Nº 23.030\n\n**Art. 1º** - Fica aprovado o plano da SETAD."
        texto, motivo = self.refazer("DECRETO Nº 23.030 Art. 1º - Fica aprovado o plano da SETAD. ANO XXV - No 5.647 MUNICÍPIO\n", corpo)
        self.assertIsNone(motivo)
        cabecalho, _, resto = texto.partition("\n---\n\n")
        self.assertTrue(resto.endswith(f"\n\n{corpo}\n"))
        for campo in ('extrator: "dom-salvador-v1"', 'sha256_pdf: "dd"', "baixado_em: 2026-10-29", f'sha256_texto: "{hashlib.sha256((corpo + chr(10)).encode()).hexdigest()}"'):
            self.assertIn(campo, cabecalho)
        self.assertNotIn("geometria", cabecalho)

    def test_nao_troca_quando_perde_texto(self):
        texto, motivo = self.refazer("Art. 1º - Fica aprovado o plano. ORGÃO Manutenção dos Serviços Técnicos 100.000 Tesouro\n", "**Art. 1º** - Fica aprovado o plano.")
        self.assertIsNone(texto)
        self.assertIn("faltam", motivo)

    def test_a_sobra_do_ato_seguinte_pode_sair(self):
        antigo = "Art. 1º - Fica aprovado o plano. JOÃO HENRIQUE Prefeito\n\nDECRETOS SIMPLES\n\nNomear MARCOS DE ARAÚJO para exercer o cargo em comissão\n"
        self.assertIsNone(self.refazer(antigo, "**Art. 1º** - Fica aprovado o plano.\n\nJOÃO HENRIQUE\n\nPrefeito")[1])


class Documento(unittest.TestCase):
    def test_cabecalho(self):
        caminho, texto = o.documento(EDICAO, "LEI", "8317", "2012-07-09", "LEI Nº 8.317\n\nrepublicada por incorreção", digital=True)
        self.assertEqual(caminho, "municipais/BA/salvador/leis-ordinarias/2012/leis-ordinarias-8317-2012-dom-5647-lo-8317.md")
        self.assertIn('versao_texto: "publicação original no Diário Oficial do Município; republicada por incorreção"\n', texto)
        self.assertIn('titulo: "Lei nº 8317, de 9 de julho de 2012"\n', texto)

    def test_a_ultima_republicacao_vale(self):
        a, b, c = ("e1", "d", "texto"), ("e2", "d", "Republicado por ter saído incompleto"), ("e3", "d", "texto")
        self.assertEqual(o.escolher_versao([a, b, c]), b)
        self.assertEqual(o.escolher_versao([a, c]), a)


class Lacunas(unittest.TestCase):
    def test_so_as_edicoes_entre_os_vizinhos_do_que_falta(self):
        edicoes = [{"data_edicao": f"2013-01-{dia:02d}"} for dia in range(1, 29)]
        publicados = {"decretos": {23800: "2013-01-05", 23801: "2013-01-06", 23803: "2013-01-09"}}
        dias = [e["data_edicao"][-2:] for e in d.nas_lacunas(edicoes, publicados)]
        self.assertTrue(set(dias) >= {"06", "07", "08", "09"})
        self.assertNotIn("20", dias)


if __name__ == "__main__":
    unittest.main()
