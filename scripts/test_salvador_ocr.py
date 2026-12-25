"""Testes da leitura por OCR das edições escaneadas do Diário Oficial de Salvador: aqui não há PDF, imagem nem o Vision."""
import collections
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import salvador_ocr as o  # noqa: E402
import votacao_ocr as v  # noqa: E402

FRASES = [([o.chave_do_modelo(w) for w in p.split()], p.split()) for p in (
    "Este Decreto entra em vigor na data de sua publicação.", "Secretário Municipal da Fazenda",
    "no uso de suas atribuições, com fundamento no artigo ##, inciso XXVII da Lei Orgânica do Município e na Lei nº #.###, de ## de dezembro de ####,",
    "Fica aprovado, para o #º bimestre do exercício de ####, o Plano de Aplicação Bimestral - PAB",
    "GABINETE DO PREFEITO MUNICIPAL DO SALVADOR, em ## de maio de ####.")]
LEXICO = {v.chave(w) for c, p in FRASES for w in p if "#" not in w} | {"so", "ana", "de", "janeiro", "saude", "secretaria"}


class Votacao(unittest.TestCase):
    def test_vale_a_mais_votada(self):
        self.assertEqual(v.votar("Este Decreto eatra em\nvigor", ["Este Decreto entra em vigor", "Este Decreto entra em vigor"], set()), "Este Decreto entra em\nvigor")

    def test_o_lexico_desempata(self):
        self.assertEqual(v.votar("Uilidade Pública", ["Utilidade Pública"], {"utilidade", "publica"}), "Utilidade Pública")


class Modelo(unittest.TestCase):
    def corrigido(self, texto):
        return o.pelo_modelo(texto, FRASES, LEXICO)

    def test_corrige_a_letra_e_guarda_o_rotulo(self):
        self.assertEqual(self.corrigido("**Artigo 3º** - Este Decreto eatra em | vigor na data de ana pablicação."),
                         "**Artigo 3º** - Este Decreto entra em vigor na data de sua publicação.")

    def test_numero_nao_se_troca(self):
        lido = "so uso de suas atribaições, com fundamento no artigo 52, inciso XXVIII de Lei Organica do Municiplo e na Lei nº 7.934, de 29 de dezembro de 2010,"
        self.assertEqual(self.corrigido(lido), "no uso de suas atribuições, com fundamento no artigo 52, inciso XXVIII de Lei Orgânica do Município e na Lei nº 7.934, "
                                               "de 29 de dezembro de 2010,")

    def test_palavra_que_existe_nao_vira_outra(self):
        for lida in ("GABINETE DO PREFEITO MUNICIPAL DO SALVADOR, em 28 de janeiro de 2011.", "Secretária Municipal da Saúde"):
            self.assertEqual(self.corrigido(lida), lida)
        self.assertEqual(self.corrigido("GABINETE DO PREFEITO MUNICIPAL DO SALVADOR, em 28 de janelro de 2011."),
                         "GABINETE DO PREFEITO MUNICIPAL DO SALVADOR, em 28 de janelro de 2011.")

    def test_sigla_nao_vira_outra(self):
        frase = "Fica aprovado, para o 2º bimestre do exercício de 2012, o Plano de Aplicação Bimestral - PMB"
        self.assertEqual(self.corrigido(frase), frase)

    def test_nao_poe_palavra_que_o_ocr_nao_viu(self):
        self.assertEqual(self.corrigido("Este Decreto entra em vigor na data"), "Este Decreto entra em vigor na data")

    def test_frase_que_nao_e_de_modelo_fica_como_esta(self):
        frase = "Fica concedida a Medalha 2 de Julho, em ouro, às personalidades abaixo indicadas"
        self.assertEqual(self.corrigido(frase), frase)


class Acertos(unittest.TestCase):
    def test_lei_com_apostrofo(self):
        self.assertEqual(o.acertos("a Lei a' 7.980, de 20 de maio"), "a Lei nº 7.980, de 20 de maio")

    def test_sujeira_e_ano(self):
        self.assertEqual(o.acertos("a contar da! publicação | desta Lei, a 1º de novembro de 3011"), "a contar da publicação desta Lei, a 1º de novembro de 2011")
        self.assertEqual(o.acertos("no valor de RS 80.000.000,00"), "no valor de R$ 80.000.000,00")

    def test_alineas(self):
        self.assertEqual(o.alineas("d) um;\n\ne) dois;\n\n1) três;\n\n9) quatro;"), "d) um;\n\ne) dois;\n\nf) três;\n\ng) quatro;")
        self.assertEqual(o.alineas("1) um;\n\n2) dois;"), "1) um;\n\n2) dois;")

    def test_civil_nao_e_algarismo_romano(self):
        self.assertEqual(o.juntar_partidas("o Plano de Aplicação Bimestral da Casa\n\nCIVIL - constante do anexo."),
                         "o Plano de Aplicação Bimestral da Casa CIVIL - constante do anexo.")

    def test_romanos(self):
        self.assertEqual(o.romanos("I - um;\n11 - dois;\n111 - três;"), "I - um;\nII - dois;\nIII - três;")
        self.assertEqual(o.romanos("1 - um;\n2 - dois;"), "1 - um;\n2 - dois;")


NOMES = "JOÃO HENRIQUE\n\nPrefeito\n\nGERALDO DIAS ABBEHUSEN\n\nChefe da Casa Civil"
ATO = "DECRETO Nº 22.077 de 09 de setembro de 2011\n\nDECRETA:\n\n**Art. 1º** - Fica aprovado.\n\nGABINETE DO PREFEITO MUNICIPAL DO SALVADOR, em 09 de setembro de 2011.\n\n" + NOMES


class Valores(unittest.TestCase):
    def test_extenso(self):
        self.assertEqual(o.extensos_certos("no valor de R$ 11.088.000,00(Oaze milhões e oitenta e olto mil reais), na"),
                         "no valor de R$ 11.088.000,00(Onze milhões e oitenta e oito mil reais), na")
        self.assertEqual(o.valor_do_extenso("hum milhão duzentos e três mil reais e dez centavos".split()), 120300010)
        self.assertIsNone(o.valor_que_nao_bate("R$ 11.088.000,00 (onze milhões e oitenta e oito mil reais)"))
        self.assertEqual(o.valor_que_nao_bate("R$ 11.068.000,00 (onze milhões e oitenta e oito mil reais)"), "R$ 11.068.000,00 (onze milhões e oitenta e oito mil reais)")


class Conferencia(unittest.TestCase):
    LEXICO = {v.chave(w) for w in ATO.split()}

    def conferir(self, corpo=ATO, numero="22077", data="2011-09-09", publicado="2011-09-10"):
        return o.conferir("DECRETO", numero, data, corpo, {"data": publicado}, self.LEXICO)

    def test_ato_inteiro(self):
        self.assertEqual(self.conferir(), ("2011-09-09", None))

    def test_motivos(self):
        self.assertIn("não se lê", self.conferir(numero="2207")[1])
        self.assertIn("a epígrafe diz", self.conferir(data="2011-09-08")[1])
        self.assertIn("não combina com a da edição", self.conferir(publicado="2012-03-01")[1])
        self.assertIn("só se lê uma data", self.conferir(ATO.replace(", em 09 de setembro de 2011.", ""), publicado="2011-09-30")[1])
        self.assertIn("sem o art. 1º", self.conferir(ATO.replace("**Art. 1º** - ", ""))[1])
        self.assertIn("assinatura do prefeito", self.conferir(ATO.replace("\n\nPrefeito", ""))[1])
        self.assertIn("falta o cargo", self.conferir(ATO.replace("\n\nChefe da Casa Civil", ""))[1])
        self.assertIn("pouco legível", self.conferir(ATO.replace("Fica aprovado.", "Fzca aprqvado blorgh qwerty zxcvb asdfg poiuy lkjhg"))[1])

    def test_numero_longe_dos_vizinhos(self):
        aceitos = {("DECRETO", str(21950 + n)): [({"numero": 5420 + n}, "2011-08-01", "")] for n in range(8)}
        aceitos["DECRETO", "21293"] = [({"numero": 5424}, "2011-08-05", "")]
        aceitos["DECRETO", "20735"] = [({"numero": 5425}, "2011-08-06", "Republicado por ter saído com incorreção")]
        self.assertEqual(o.fora_da_sequencia(aceitos), {("DECRETO", "21293")})

    def test_nomes_e_cargos_na_forma_mais_comum(self):
        lexico = {v.chave(w) for w in "Chefe da de Casa Civil Cana Prefeito Secretário Secretária Municipal Saúde Fazenda".split()}
        def certa(antes, depois):
            return o.assinaturas_certas([NOMES] * 8 + [NOMES.replace(antes, depois)], lexico)[-1]
        self.assertEqual(certa("ABBEHUSEN", "ABBEHUSEM"), (NOMES, None))
        self.assertEqual(certa("Chefe da Casa Civil", "Cbefe da Casa Clvil"), (NOMES, None))
        self.assertEqual(certa("Chefe da Casa Civil", "Cheio de Casa Chvil"), (NOMES, None))  # o cargo que a mesma pessoa tem nos outros
        outro = "Secretária Municipal da Saúde"  # o cargo que existe fica, ainda que raro
        self.assertEqual(certa("Chefe da Casa Civil", outro), (NOMES.replace("Chefe da Casa Civil", outro), None))
        self.assertEqual(certa("Chefe da Casa Civil", "Chefe de Case Civil"), (NOMES, None))
        self.assertEqual(certa("Chefe da Casa Civil", "Xyzw kkjh qq")[1], "Xyzw kkjh qq")

    def test_epigrafe(self):
        chave = ("DECRETO", "21968")
        self.assertEqual(o.epigrafe_limpa("DECRETO Nº 21.968 de 06 de.\\_.agosto. de 2011 Abre ao Orçamento\n\nO PREFEITO", chave, "2011-08-06"),
                         "DECRETO Nº 21.968 de 06 de agosto de 2011\n\nAbre ao Orçamento\n\nO PREFEITO")
        self.assertEqual(o.epigrafe_limpa("DECRETO N° \\_21.968 de\\_.2.de.002 de 2011 '\n\nAbre", chave, "2011-08-09"), "DECRETO Nº 21.968 de 09 de agosto de 2011\n\nAbre")
        self.assertEqual(o.epigrafe_limpa(ATO, ("DECRETO", "22077"), "2011-09-09"), ATO)


class Assinaturas(unittest.TestCase):
    def test_colunas_fora_da_mesma_altura(self):
        linhas = [[(0.35, 0.53, "BRUNO SOARES REIS")], [(0.41, 0.48, "Prefeito")],
                  [(0.13, 0.30, "JULIO FON SIMÕES"), (0.53, 0.76, "THIAGO MARTINS DANTAS")],
                  [(0.07, 0.36, "Secretário de Governo em exercício"), (0.52, 0.78, "Secretário Municipal de Gestão")],
                  [(0.53, 0.77, "JOÃO XAVIER NUNES FILHO")], [(0.10, 0.33, "RENATA GENDIROBA VIDAL")],
                  [(0.47, 0.82, "Secretário Municipal de Desenvolvimento")], [(0.06, 0.37, "Secretária Municipal de Comunicação")], [(0.62, 0.68, "Urbano")]]
        Caixa, Linha = collections.namedtuple("Caixa", "x x1 texto"), collections.namedtuple("Linha", "caixas")
        self.assertEqual(o.assinaturas_em_texto([Linha([Caixa(*c) for c in linha]) for linha in linhas]).split("\n\n"), [
            "BRUNO SOARES REIS", "Prefeito", "JULIO FON SIMÕES", "Secretário de Governo em exercício", "THIAGO MARTINS DANTAS", "Secretário Municipal de Gestão",
            "RENATA GENDIROBA VIDAL", "Secretária Municipal de Comunicação", "JOÃO XAVIER NUNES FILHO", "Secretário Municipal de Desenvolvimento Urbano"])


class Numeros(unittest.TestCase):
    def test_numero_da_epigrafe(self):
        for especie, lido, certo in (("LEI", "8.317", "8317"), ("LEI", "8.3171", "8317"), ("LEI", "10.001", "10001"), ("LEI COMPLEMENTAR", "059", "59"),
                                     ("LEI COMPLEMENTAR", "74", "74"), ("DECRETO", "22. 784", "22784"), ("DECRETO", "2.283", "2283")):
            self.assertEqual(o.numero_de(especie, lido), certo)


    def test_lei_grudada_no_n(self):
        texto = "LEIN° 7.962/2011\n\nRenova o reconhecimento.\n\nO PREFEITO MUNICIPAL DO SALVADOR,\n\nconforme disposto na\nLei n° 5.391/1998"
        self.assertEqual([a[:2] for a in o.atos(texto)], [("LEI", "7962")])

    def test_pela_ordem_da_edicao(self):
        def lidos(*numeros):
            return [n for _, n, _ in o.pela_ordem([("LEI", n, None) for n in numeros])]
        self.assertEqual(lidos("7958", "1959", "1960", "7961"), ["7958", "7959", "7960", "7961"])
        self.assertEqual(lidos("22600", "22621", "22602"), ["22600", "22601", "22602"])
        self.assertEqual(lidos("21716", "21719", "21718"), ["21716", "21719", "21718"])  # perto do certo: pode ser só a ordem na página
        self.assertEqual(lidos("7958", "1859", "7960"), ["7958", "1859", "7960"])  # dois algarismos diferentes

    def test_epigrafe_com_o_numero_corrigido(self):
        self.assertEqual(o.epigrafe_limpa("LEI Nº 3.017/2011\n\nInstitui", ("LEI", "8017"), "2011-07-05"), "LEI Nº 8.017/2011\n\nInstitui")


class Datas(unittest.TestCase):
    def test_com_sujeira(self):
        for lida, certa in (("08.. de maia. ...... de 2012", "2012-05-08"), ("07 de I maio de 2012", "2012-05-07"), ("1 6de abril de 2012", "2012-04-16"), ("de.. de 2012", None)):
            self.assertEqual(o.data_por_extenso(lida), certa)


class Paginas(unittest.TestCase):
    def test_le_da_primeira_a_ultima_pagina_com_ato(self):
        self.assertEqual(o.paginas_de_atos(["capa", "sumário", "O PREFEITO MUNICIPAL DO SALVADOR", "uma tabela", "ANEXO AO DECRETO Nº 22.182", "avisos"]), [3, 4, 5])
        self.assertEqual(o.paginas_de_atos(["capa", "avisos"]), [])


if __name__ == "__main__":
    unittest.main()
