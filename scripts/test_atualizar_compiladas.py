#!/usr/bin/env python3
"""Testes de atualizar_compiladas.py: que norma precisa do texto compilado, e quando a página do Planalto serve."""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atualizar_compiladas as ac  # noqa: E402
from baixar_decretos_planalto import nota_de_revogacao  # noqa: E402

NORMA = "leis-ordinarias/2021/lei-14133-2021-04-01"
CABECALHO = ('---\ntitulo: "Lei nº 14.133 de 01/04/2021"\nementa: "Lei de Licitações."\nrevogada: null\nversao_texto: "%s"\nurn: "urn:lex:br:federal:lei:2021-04-01;14133"\n'
             'fonte: "https://normas.leg.br/x"\nbaixado_em: 2026-10-27\n---\n# Lei nº 14.133 de 01/04/2021\n\n')
ARTIGOS = ["Art. 1º Esta Lei estabelece normas gerais de licitação e contratação para as administrações públicas diretas, autárquicas e fundacionais.",
           "Art. 2º Esta Lei aplica-se a alienação e concessão de direito real de uso de bens, a compra e a locação.",
           "Art. 3º Não se subordinam ao regime desta Lei os contratos que tenham por objeto operação de crédito, interno ou externo."]
ORIGINAL = CABECALHO % "original" + "LEI Nº 14.133, DE 1 DE ABRIL DE 2021\n\nLei de Licitações.\n\nO PRESIDENTE DA REPÚBLICA Faço saber:\n\n" + "\n\n".join(ARTIGOS) + "\n"
LEI_NOVA, OUTRA = "leis-ordinarias/2023/lei-14770-2023-12-22", "leis-ordinarias/2024/lei-14981-2024-09-20"


def pagina(*artigos, epigrafe="LEI Nº 14.133, DE 1º DE ABRIL DE 2021", notas=("Lei de Licitações.",)):
    miolo = "".join(f"<p>{x}</p>" for x in ("<b>%s</b>" % epigrafe,) + tuple(notas) + ("<b>O PRESIDENTE DA REPÚBLICA</b> Faço saber que o Congresso decreta:",) + artigos)
    return f"<html><body>{miolo}</body></html>"


class QuemPrecisa(unittest.TestCase):
    def test_a_lista(self):
        with tempfile.TemporaryDirectory() as raiz:
            def gravar(caminho, texto):
                os.makedirs(os.path.dirname(os.path.join(raiz, caminho)), exist_ok=True)
                with open(os.path.join(raiz, caminho), "w", encoding="utf-8") as f:
                    f.write(texto)
            compilada, revogada, conferida = (NORMA.replace("14133", n) for n in ("14134", "14135", "14136"))
            gravar(NORMA + ".md", ORIGINAL)
            gravar(compilada + ".md", CABECALHO % "compilada (texto vigente)")
            gravar(revogada + ".md", ORIGINAL.replace("revogada: null", "revogada: true"))
            gravar(conferida + ".md", ORIGINAL.replace("urn:", "texto_conferido_em: 2024-01-01\nurn:", 1))
            alvos = [NORMA, compilada, revogada, conferida, "medidas-provisorias/2021/mpv-1-2021-01-01"]
            linhas = [{"norma": LEI_NOVA, "altera": {a: ["art. 1º"] for a in alvos}}, {"norma": OUTRA, "revoga": {NORMA: [""]}, "menciona": {compilada: [""]}},
                      {"norma": "leis-ordinarias/2026/lei-15555-2026-11-26", "acrescenta": {compilada: [""]}}]
            gravar("_relacoes/leis-ordinarias/2020.jsonl", "".join(json.dumps(x) + "\n" for x in linhas))
            lista = {norma: novas for norma, _texto, novas in ac.alvos(raiz, os.path.join(raiz, "_relacoes"))}
        # revogar a norma inteira não lhe muda o texto; a compilada só entra pela mudança de depois da cópia, e a conferida, de depois da conferência
        self.assertEqual(lista, {NORMA: {LEI_NOVA: True}, compilada: {"leis-ordinarias/2026/lei-15555-2026-11-26": False}})

    def test_enderecos(self):
        for norma, esperado in ((NORMA, "_ato2019-2022/2021/lei/l14133.htm"), ("leis-ordinarias/2002/lei-10406-2002-01-10", "leis/2002/l10406.htm"),
                                ("leis-ordinarias/1990/lei-8078-1990-09-11", "leis/l8078.htm"), ("leis-complementares/2000/lcp-101-2000-05-04", "leis/lcp/lcp101.htm"),
                                ("decretos-lei/1940/del-2848-1940-12-07", "decreto-lei/1937-1946/del2848.htm"), ("decretos-lei/1967/del-200-1967-02-25", "decreto-lei/1965-1988/del0200.htm"),
                                ("decretos/1972/dec-70235-1972-03-06", "decreto/d70235.htm"), ("leis-ordinarias/1850/lei-556-1850-06-25", "leis/lim/lim556.htm")):
            with self.subTest(norma):
                self.assertEqual(ac.enderecos(norma)[0], esperado)
        self.assertIn("_ato2004-2006/2004/lei/l10.861.htm", ac.enderecos("leis-ordinarias/2004/lei-10861-2004-04-14"))
        self.assertIn("leis/l8745cons.htm", ac.enderecos("leis-ordinarias/1993/lei-8745-1993-12-09"))

    def test_epigrafe(self):
        for epigrafe, especie, numero, data, confere in (
                ("LEI Nº 14.133, DE 1º DE ABRIL DE 2021", "LEI", "14133", "2021-04-01", True), ("LEI COMPLEMENTAR Nº 192, 11 DE MARÇO DE 2022", "LEI COMPLEMENTAR", "192", "2022-03-11", True),
                ("LEI N o 4.902, DE 16 DE DEZEMBRO DE 1965.", "LEI", "4902", "1965-12-16", True), ("LEI Nº 3.327-A, DE 3 DE DEZEMBRO DE 1957", "LEI", "3327-a", "1957-12-03", True),
                ("LEI Nº 3.327, DE 3 DE DEZEMBRO DE 1957", "LEI", "3327-a", "1957-12-03", False), ("LEI Nº 14.133, DE 1º DE ABRIL DE 2021", "LEI", "14", None, False),
                ("LEI Nº 200.500", "LEI", "200", None, False), ("LEI Nº 94, DE 10 DE SETEMBRO DE 1935", "LEI", "94", "1947-09-16", False)):
            with self.subTest(epigrafe, numero=numero):
                self.assertEqual(ac.epigrafe_confere("**%s**\n\nEmenta." % epigrafe, especie, numero, data), confere)


class OndeEsta(unittest.TestCase):
    class Rede:
        def __init__(self, paginas):
            self.paginas, self.pedidos = paginas, []

        def get(self, url, timeout=60):
            self.pedidos.append(url[len(ac.BASE):])
            texto = self.paginas.get(self.pedidos[-1])
            return (200, texto.encode(), "text/html; charset=utf-8") if texto else (404, b"", "")

    def test_a_primeira_pagina_que_serve_e_nada_pedido_duas_vezes(self):
        # há duas séries de leis com o mesmo número, a de 1935 e a de 1946 em diante: a página pode ser a da outra
        norma, ano = "leis-ordinarias/1947/lei-94-1947-09-16", "LEI Nº 94, DE 16 DE SETEMBRO DE 1947"
        atual = ORIGINAL.replace("LEI Nº 14.133, DE 1 DE ABRIL DE 2021", ano)
        outra = pagina("Art. 1º Fica prorrogado o prazo do decreto.", epigrafe="LEI Nº 94, DE 10 DE SETEMBRO DE 1935")
        certa = pagina(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", APagina.NOVO, ARTIGOS[2], epigrafe=ano)
        with tempfile.TemporaryDirectory() as pasta:
            rede = self.Rede({"leis/1930-1949/l0094.htm": outra, "leis/1930-1949/l94.htm": certa})
            url, (corpo, _nota, _imagens, _erratas, _anexos) = ac.procurar(rede, norma, atual, {LEI_NOVA: True}, pasta)
            self.assertTrue(url.endswith("/leis/1930-1949/l94.htm"))
            self.assertIn("14.770", corpo)
            self.assertEqual(rede.pedidos, ["leis/1930-1949/l0094.htm", "leis/l0094.htm", "leis/1930-1949/l94.htm"])
            rede.pedidos = []
            ac.procurar(rede, norma, atual, {LEI_NOVA: True}, pasta)
            self.assertEqual(rede.pedidos, [])
            with self.assertRaisesRegex(ValueError, "só traz") as erro:
                ac.procurar(self.Rede({}), norma, atual.replace(ARTIGOS[0], "Art. 1º " + "outro texto qualquer " * 60), {LEI_NOVA: True}, pasta)
            self.assertTrue(erro.exception.args[1].endswith("/l0094.htm"))


    def test_a_pagina_que_o_servidor_so_tem_em_html(self):
        class Rede(self.Rede):
            def get(self, url, timeout=60):
                if url.endswith("d38817.htm") and "1950-1969" in url:
                    self.pedidos.append(url[len(ac.BASE):])
                    raise RuntimeError(f"falhou após 4 tentativas: {url}: HTTP Error 300: Multiple Choices")
                return super().get(url, timeout)
        norma = "decretos/1956/dec-38817-1956-03-05"
        with tempfile.TemporaryDirectory() as pasta:
            rede = Rede({"decreto/1950-1969/d38817.html": "<p>DECRETO Nº 38.817</p>"})
            achadas = list(ac.paginas(rede, norma, pasta))
            self.assertEqual([u[len(ac.BASE):] for u, _ in achadas], ["decreto/1950-1969/d38817.html"])
            rede.pedidos = []
            self.assertEqual(list(ac.paginas(rede, norma, pasta)), achadas)
            self.assertEqual(rede.pedidos, [])


class Pendentes(unittest.TestCase):
    def test_execucao_parcial_nao_apaga_as_outras(self):
        with tempfile.TemporaryDirectory() as pasta:
            arq = os.path.join(pasta, "p.jsonl")

            def normas(pendentes, vistas):
                ac.gravar_pendentes(arq, [{"norma": n, "motivo": "x"} for n in pendentes], vistas)
                with open(arq, encoding="utf-8") as f:
                    return [json.loads(l)["norma"] for l in f]
            self.assertEqual(normas(["c", "a", "b"], None), ["a", "b", "c"])
            self.assertEqual(normas(["d"], {"b", "d"}), ["a", "c", "d"])  # b foi resolvida, d é nova, a e c não foram vistas
            self.assertEqual(normas(["d"], None), ["d"])


class APagina(unittest.TestCase):
    NOVO = "Art. 2º Esta Lei aplica-se a tudo. (Redação dada pela Lei nº 14.770, de 2023)"

    def conferir(self, *artigos, atual=ORIGINAL, novas=None, **outros):
        return ac.conferir(NORMA, atual, novas or {LEI_NOVA: True}, pagina(*artigos, **outros))

    def test_o_texto_compilado_toma_o_lugar(self):
        corpo, nota, imagens, erratas, anexos = self.conferir(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2])
        self.assertIn("~~" + ARTIGOS[1] + "~~", corpo)
        self.assertEqual((nota, imagens, erratas, anexos), (None, 0, [], []))
        antigo = ORIGINAL.replace("urn:", "imagens_nao_transcritas: \"1 imagem\"\npublicacoes_posteriores: \"Retificação (DOU de 02/04/2021)\"\nurn:", 1) + "\n## Retificação (DOU de 02/04/2021)\n\nX\n"
        novo = ac.texto_novo(antigo, corpo, nota, imagens, erratas, anexos, "https://www.planalto.gov.br/y", "2026-12-22")
        self.assertNotIn("imagens_nao_transcritas", novo)
        self.assertIn('versao_texto: "compilada (texto vigente)"\n', novo)
        self.assertIn('fonte: "https://www.planalto.gov.br/y"\nbaixado_em: 2026-12-22\n---\n# Lei nº 14.133 de 01/04/2021\n\n', novo)
        self.assertTrue(novo.endswith("externo.\n\n## Retificação (DOU de 02/04/2021)\n\nX\n"))

    def test_o_que_impede_a_troca(self):
        riscado = f"<strike>{ARTIGOS[1]}</strike>"
        for motivo, artigos, outros in (
                ("epígrafe", (ARTIGOS[0], riscado, self.NOVO, ARTIGOS[2]), {"epigrafe": "LEI Nº 1.413, DE 1º DE ABRIL DE 2021"}),
                ("só traz", (ARTIGOS[0], self.NOVO), {}), ("não tem o art. 4", (ARTIGOS[0], riscado, self.NOVO, ARTIGOS[2]), {"atual": ORIGINAL + "\nArt. 4º Fica criado o cadastro nacional de fornecedores.\n"}),
                ("não cita lei-14981", (ARTIGOS[0], riscado, self.NOVO, ARTIGOS[2]), {"novas": {LEI_NOVA: True, OUTRA: True}}),
                ("sem mostrar a mudança: lei-14770", ARTIGOS, {"notas": ("(Vide Lei nº 14.770, de 2023)",)}),
                ("risca todos os artigos", [f"<strike>{x} (Lei nº 14.770)</strike>" for x in ARTIGOS], {}),
                ("deixa artigos sem risco", ARTIGOS, {"notas": ("(Revogada pela Lei nº 14.770, de 2023)",)})):
            with self.subTest(motivo), self.assertRaisesRegex(ValueError, motivo):
                self.conferir(*artigos, **outros)

    def test_trecho_que_a_pagina_nao_traz(self):
        longo = "Parágrafo único. " + " ".join(f"palavra{i}" for i in range(40)) + "."
        base = " ".join(f"termo{i} comum{i} repetido{i}" for i in range(400))
        self.assertIn("paragrafo unico palavra0 palavra1", ac.trecho_ausente(base + " " + longo, base))
        self.assertEqual(ac.trecho_ausente(base + " " + longo, base + " " + longo.replace("palavra7 ", "palavrra7 ")), "")  # um erro de digitação não conta

    def test_sem_mudanca_no_texto_o_original_fica(self):
        # a base diz que a lei mudou esta, mas não o dispositivo, e a página não mostra nada
        self.assertEqual(self.conferir(*ARTIGOS, novas={LEI_NOVA: False}), (None, None, 0, [], []))
        novo = ac.texto_novo(ORIGINAL, None, None, 0, [], [], "https://x", "2026-12-22")
        self.assertEqual(novo, ORIGINAL.replace("urn:", "texto_conferido_em: 2026-12-22\nurn:", 1))

    def test_a_norma_revogada_fica_sem_o_risco(self):
        corpo, nota, imagens, erratas, anexos = self.conferir(*(f"<strike>{x}</strike>" for x in ARTIGOS), notas=("(Revogada pela Lei nº 14.770, de 2023)", "Lei de Licitações."))
        self.assertNotIn("~~", corpo)
        novo = ac.texto_novo(ORIGINAL, corpo, nota, imagens, erratas, anexos, "https://x", "2026-12-22")
        self.assertIn("\nrevogada: true\n", novo)
        self.assertIn('observacao_fonte: "Revogada pela Lei nº 14.770, de 2023. O Planalto risca', novo)

    def test_a_revogada_em_lote_que_a_pagina_nao_riscou(self):
        # o Decreto 10.179/2019 revogou centenas de decretos, e o Planalto só pôs a nota em cada um
        with tempfile.TemporaryDirectory() as raiz, mock.patch.object(ac, "RAIZ", raiz):
            os.makedirs(os.path.join(raiz, "leis-ordinarias", "2023"))
            def revoga(texto):
                with open(os.path.join(raiz, "leis-ordinarias", "2023", "lei-14770-2023-12-22.md"), "w", encoding="utf-8") as f:
                    f.write("---\ntitulo: x\n---\n" + texto)
                return ac.revogadora_confirma("Revogada pela Lei nº 14.770, de 2023", NORMA)
            lista = "Art. 1º Fica declarada a revogação das seguintes leis:\n\nI – Lei nº 13.000, de 2 de maio de 2014;\n\nII – "
            self.assertTrue(revoga(lista + "Lei nº 14.133, de 1º de abril de 2021;"))
            self.assertTrue(revoga("Art. 9º Ficam revogadas a Lei nº 8.666, de 1993, e a Lei nº 14.133, de 1º de abril de 2021."))
            for texto in (lista + "o art. 5º da Lei nº 14.133, de 1º de abril de 2021;", lista + "Lei nº 14.133, de 3 de maio de 1999;",
                          lista + "Lei nº 114.133, de 2021;", "Art. 1º A Lei nº 14.133, de 1º de abril de 2021, passa a vigorar."):
                with self.subTest(texto):
                    self.assertFalse(revoga(texto))
            revoga(lista + "Lei nº 14.133, de 1º de abril de 2021;")
            corpo, nota, _imagens, _erratas, _anexos = self.conferir(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2], notas=("(Revogada pela Lei nº 14.770, de 2023)",))
        self.assertEqual(nota, "Revogada pela Lei nº 14.770, de 2023.")
        self.assertIn("~~" + ARTIGOS[1], corpo)  # o risco aqui é o da redação antiga, e fica

    def test_nota_de_revogacao_fora_da_forma(self):
        for texto, nota in (("(Revogado polo Decreto nº 8.894, de 2016) (Vigência)", "Revogado pelo Decreto nº 8.894, de 2016"),
                            ("Revogado pelo Dec. nº 3.224, de 28.10.99 Texto para impressão", "Revogado pelo Decreto nº 3.224, de 28.10.99"),
                            ("(Revogado pelo Decreto nº 7;392. de 2010)", "Revogado pelo Decreto nº 7.392, de 2010"),
                            ("Revogado pelo Decreto nº 5.755 Texto para impressão", "Revogado pelo Decreto nº 5.755"), ("Parte revogada pela Lei nº 14.770", None)):
            with self.subTest(texto):
                self.assertEqual(nota_de_revogacao(texto)[1], nota)

    def test_a_revogacao_de_uma_parte_nao_e_a_da_norma(self):
        corpo, nota, _imagens, _erratas, _anexos = self.conferir(f"<strike>{ARTIGOS[0]}</strike>", *ARTIGOS[1:], notas=("PARTE PRIMEIRA", "Parte revogada pela Lei nº 14.770, de 2023"))
        self.assertIsNone(nota)
        self.assertIn("~~" + ARTIGOS[0], corpo)

    def test_versoes_e_erratas_no_mesmo_arquivo(self):
        epigrafe = "LEI Nº 14.133, DE 1 DE ABRIL DE 2021"
        texto = "\n\n".join([epigrafe] + ARTIGOS + [epigrafe, "Lei de Licitações.", "RETIFICAÇÃO", "No art. 1º, onde se lê: A, leia-se: B."])
        versoes, erratas = ac.separar(texto, "14133")
        self.assertEqual((len(versoes), "\n".join(erratas).count("leia-se")), (1, 1))
        self.assertTrue(versoes[0].endswith(ARTIGOS[2]))
        self.assertEqual(ac.separar("Retificação\n\nOnde se lê: A\n\nLeia-se: B", "14133")[0], [])
        # o arquivo que só tem a errata recebe o texto que faltava, e a errata vai para o fim
        so_errata = CABECALHO % "republicação/retificação" + "RETIFICAÇÃO\n\nNo art. 1º, onde se lê: A, leia-se: B.\n"
        corpo, nota, imagens, erratas, anexos = self.conferir(*ARTIGOS, atual=so_errata, novas={LEI_NOVA: False})
        self.assertTrue(ac.texto_novo(so_errata, corpo, nota, imagens, erratas, anexos, "https://x", "2026-12-22").endswith("externo.\n\n## Retificação\n\nRETIFICAÇÃO\n\nNo art. 1º, onde se lê: A, leia-se: B.\n"))

    def test_a_lei_antiga_nao_fica_depois_da_nova(self):
        # "## LIVRO I" e "## ANEXO" são títulos da própria norma, e não publicações que vieram depois dela
        riscado = f"<strike>{ARTIGOS[1]}</strike>"
        for titulo in ("## LIVRO I", "## PARTE GERAL"):
            antigo = ORIGINAL.replace(ARTIGOS[0], f"{titulo}\n\n{ARTIGOS[0]}")
            corpo, nota, imagens, erratas, anexos = self.conferir(ARTIGOS[0], riscado, self.NOVO, ARTIGOS[2], atual=antigo)
            novo = ac.texto_novo(antigo, corpo, nota, imagens, erratas, anexos, "https://x", "2026-12-22")
            self.assertEqual([novo.count(a[9:]) for a in ARTIGOS] + [erratas], [1, 1, 1, []])
            with self.assertRaisesRegex(ValueError, "só traz"):  # e o que vem depois do título também é comparado
                self.conferir(ARTIGOS[0], self.NOVO, atual=antigo)

    def test_o_negrito_so_na_palavra_art(self):
        # "**Art**. 1º": sem ver os artigos, a norma inteira passava por errata, sem comparação, e ia para o fim do texto novo
        antigo = ORIGINAL.replace("Art. ", "**Art**. ")
        self.assertEqual(self.conferir(*ARTIGOS, atual=antigo, novas={LEI_NOVA: False}), (None, None, 0, [], []))
        corpo, _nota, _imagens, erratas, _anexos = self.conferir(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2], atual=antigo)
        self.assertEqual((erratas, corpo.count(ARTIGOS[2][9:])), ([], 1))
        versoes, erratas = ac.separar("LEI Nº 14.133\n\nEmenta.\n\nO PRESIDENTE, no uso das atribuições, decreta:\n\n**Art**. 1º A etiqueta onde se leia a expressão reforma.", "14133")
        self.assertEqual((len(versoes), erratas), (1, []))

    def test_o_topo_repetido_vai_com_a_errata_e_o_anexo_com_a_norma(self):
        epigrafe = "LEI Nº 14.133, DE 1 DE ABRIL DE 2021"
        inteiro = "\n\n".join([epigrafe, "O PRESIDENTE DA REPÚBLICA Faço saber:"] + ARTIGOS)
        versoes, erratas = ac.separar("\n\n".join([inteiro, epigrafe, "Lei de Licitações.", "(Publicada no Diário Oficial)", "Retificação", "No art. 1º, onde se lê: A, leia-se: B."]), "14133")
        self.assertEqual((versoes, len(erratas)), ([inteiro], 1))
        self.assertTrue(erratas[0].startswith(epigrafe + "\n\nLei de Licitações."))
        anexo = "LEI Nº 14.133, DE 1 DE ABRIL DE 2021\n\nArt. 1º O regulamento desta Lei é este."
        self.assertEqual(ac.separar(inteiro + "\n\n" + anexo, "14133"), ([inteiro + "\n\n" + anexo], []))
        with self.assertRaisesRegex(ValueError, "depois de uma errata"):
            self.conferir(*ARTIGOS, atual=ORIGINAL + "\nRetificação\n\nNo art. 1º, leia-se: B.\n\n" + "Art. 9º Outro texto do regulamento. " * 400)

    QUADRO = "## ANEXO II\n\n| " + " | ".join(f"cargo{i} | {i}" for i in range(60)) + " |"

    def test_cada_anexo_e_comparado_com_o_seu(self):
        antigo = ORIGINAL + "\n## ANEXO I\n\n" + "Regulamento da licitação pública federal, com as regras do certame. " * 3 + "\n\n" + self.QUADRO + "\n"
        mudou = (ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2])
        um = ("ANEXO I", "Regulamento da licitação pública federal, com as regras do certame. " * 3)
        colunas = "<table><tr><td>" + "</td><td>".join(f"cargo{i}" for i in range(60)) + "</td></tr><tr><td>" + "</td><td>".join(str(i) for i in range(60)) + "</td></tr></table>"

        def anexos(*pagina_):
            return self.conferir(*mudou, *pagina_, atual=antigo)[4]
        self.assertEqual(anexos(*um, "ANEXO II", colunas), [])  # as mesmas palavras, na ordem das colunas
        self.assertEqual(anexos(*um, "ANEXO II", "(Redação dada pela Lei nº 14.770, de 2023)", "Outro quadro."), [])
        with self.assertRaisesRegex(ValueError, "só traz"):
            anexos(*um, "ANEXO II", "Outro quadro, sem dizer por quê.")
        corpo, nota, imagens, erratas, fora = self.conferir(*mudou, *um, atual=antigo)
        self.assertEqual(len(fora), 1)
        novo = ac.texto_novo(antigo, corpo, nota, imagens, erratas, fora, "https://x", "2026-12-22")
        self.assertIn('observacao_fonte: "A página do Planalto não traz o anexo II. O que está depois do texto vem', novo)
        self.assertTrue(novo.endswith("e pode ter mudado.\n\n" + self.QUADRO + "\n"))
        self.assertEqual(novo.count("Regulamento da licitação"), 3)
        with self.assertRaisesRegex(ValueError, "não traz o anexo II, nem mostra mudança"):
            self.conferir(*ARTIGOS, *um, atual=antigo, novas={LEI_NOVA: False})

    def test_o_aviso_da_redacao_substituida_que_fica_sem_risco(self):
        self.assertEqual(ac.sem_o_risco("**Art. 2º** O grupo é vinculado ao Ministério."), ac.SEM_O_RISCO)
        self.assertIn("com a redação substituída antes da nova", ac.sem_o_risco("Art. 2º A.\n\nArt. 2º B. (Redação dada pelo Decreto nº 830, de 1962)"))
        self.assertEqual(ac.sem_o_risco("~~Art. 2º A.~~\n\nArt. 2º B. (Redação dada pelo Decreto nº 830, de 1962)"), ac.SEM_O_RISCO)

    def test_o_marcador_do_anexo_que_falta_continua(self):
        antigo = ORIGINAL + "\n&lt;&lt;Anexo>>\n"
        mudou = (ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2])
        novo = ac.texto_novo(antigo, *self.conferir(*mudou, atual=antigo), "https://x", "2026-12-23")
        self.assertTrue(novo.endswith("\n\n&lt;&lt;Anexo>>\n"), novo[-80:])
        com_anexo = ac.texto_novo(antigo, *self.conferir(*mudou, "ANEXO", "Quadro dos cargos.", atual=antigo), "https://x", "2026-12-23")
        self.assertNotIn("&lt;&lt;Anexo>>", com_anexo)

    def test_o_artigo_com_o_numero_errado_na_pagina(self):
        trocado = ARTIGOS[2].replace("Art. 3º Não", "Art. 8ºNão")
        self.assertIn("Art. 8º", self.conferir(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, trocado)[0])

    def test_o_decreto_nao_muda_o_texto_da_lei(self):
        decreto = "decretos/2022/dec-10922-2022-01-30"  # atualiza os valores, por delegação da própria lei
        mudou = (ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2])
        self.assertIn("14.770", self.conferir(*mudou, novas={LEI_NOVA: True, decreto: True})[0])
        with self.assertRaisesRegex(ValueError, "não cita dec-19404"):  # os decretos do Governo Provisório tinham força de lei
            self.conferir(*mudou, novas={LEI_NOVA: True, "decretos/1930/dec-19404-1930-11-14": True})

    def test_a_revogacao_desfeita(self):
        notas = ("Revogada pela Lei nº 14.770, de 2023", "Revigorada pela Lei nº 14.981, de 2024")
        self.assertIsNone(self.conferir(ARTIGOS[0], f"<strike>{ARTIGOS[1]}</strike>", self.NOVO, ARTIGOS[2], notas=notas)[1])
        riscados = [f"<strike>{x}</strike>" for x in ARTIGOS]
        for depois in (notas, ("Revigorada pela Lei nº 9.999, de 2000", "Revogada pela Lei nº 14.770, de 2023")):  # toda riscada, ou revogada de novo
            self.assertTrue(self.conferir(*riscados, notas=depois)[1].startswith("Revogada pela Lei nº 14.770"))

    def test_ementa_trocada(self):
        corpo = "**LEI Nº 1**\n\n~~Institui o Dia do Autismo.~~\n\nInstitui o Dia do Autismo e o do Orgulho. (Redação dada pela Lei nº 14.770, de 2023)\n\nO PRESIDENTE\n\nArt. 1º A"
        self.assertEqual(ac.ementa_nova(corpo, "Institui o Dia do Autismo."), "Institui o Dia do Autismo e o do Orgulho.")
        self.assertEqual(ac.ementa_nova(corpo, "Outra ementa."), "")
        self.assertEqual(ac.ementa_nova("**LEI**\n\nA.\n\nO PRESIDENTE\n\n~~Art. 1º A~~\n\nArt. 1º B", "A."), "")


if __name__ == "__main__":
    unittest.main()
