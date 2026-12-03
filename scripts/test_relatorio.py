"""Testes de scripts/relatorio.py: contagem das normas sem texto a partir de _falhas.jsonl."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import relatorio  # noqa: E402


def base_com(linhas, arquivos=()):
    """Pasta de um estado com o registro de falhas e os .md dados (caminhos relativos)."""
    pasta = tempfile.TemporaryDirectory()
    with open(os.path.join(pasta.name, "_falhas.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in linhas)
    for caminho in arquivos:
        destino = os.path.join(pasta.name, caminho)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino, "w").close()
    return pasta


class TestChave(unittest.TestCase):
    def test_identificador_em_campo_proprio(self):
        self.assertEqual(relatorio.chave_da_falha({"id": 7141, "norma": "Lei 1", "motivo": "x"}), "7141")
        self.assertEqual(relatorio.chave_da_falha({"cod": "40602", "norma": "Lei 5241/2017"}), "40602")
        self.assertEqual(relatorio.chave_da_falha({"urn": "urn:lex:br;a:b:lei:2024-10-23;1", "http": 404}),
                         "urn:lex:br;a:b:lei:2024-10-23;1")
        self.assertEqual(relatorio.chave_da_falha({"norma": "dne-280-2014", "motivo": "sem link"}), "dne-280-2014")
        self.assertEqual(relatorio.chave_da_falha({"pdf": "arquivos/lei1_1993_2.pdf", "norma": "Lei 1/1993"}),
                         "arquivos/lei1_1993_2.pdf")

    def test_identificador_dentro_do_item(self):
        self.assertEqual(relatorio.chave_da_falha({"item": "{'id': '31722', 'tipo': '1'}", "erro": "x"}), "31722")
        self.assertEqual(relatorio.chave_da_falha({"item": "{'id': 4108, '__str__': 'Lei'}", "erro": "x"}), "4108")
        self.assertEqual(relatorio.chave_da_falha({"item": "{'Data': '2018', 'IdNorma': '187593', 'IdTema': '430'}"}),
                         "187593")
        self.assertEqual(relatorio.chave_da_falha({"item": "11411", "erro": "x"}), "11411")
        self.assertEqual(relatorio.chave_da_falha({"item": "{'lista': 'l', 'url': 'https://a/Lei nº 9.pdf'}"}),
                         "https://a/Lei nº 9.pdf")

    def test_identificador_so_na_url(self):
        self.assertEqual(relatorio.chave_da_falha({"url": "https://a/i.php?view=item&id=11411", "http": 404}), "11411")
        cortado = {"item": "{'Data': '2018-09-10', 'Ementa': 'Declara de utilidade",
                   "erro": "falhou após 4 tentativas: https://a/norma/187593: <urlopen error>"}
        self.assertEqual(relatorio.chave_da_falha(cortado), "187593")

    def test_coluna_deslocada_do_csv_nao_vira_identificador(self):
        a = {"item": "{'Lei': 'Lei', 'cod': 'Em vigor'}", "erro": "falhou: https://a/norma.aspx?id=Em vigor: URL"}
        b = {"item": "{'Lei': 'Outra', 'cod': 'Em vigor'}", "erro": "falhou: https://a/norma.aspx?id=Em vigor: URL"}
        self.assertNotEqual(relatorio.chave_da_falha(a), relatorio.chave_da_falha(b))


class TestFalhas(unittest.TestCase):
    def test_a_mesma_norma_em_varias_rodadas_conta_uma_vez_com_o_motivo_mais_recente(self):
        linhas = [{"id": "1", "motivo": "sem arquivo", "status": "sem_texto"},
                  {"id": "2", "motivo": "sem arquivo", "status": "sem_texto"},
                  {"id": "1", "motivo": "documento vazio", "status": "sem_texto"}]
        with base_com(linhas) as pasta:
            self.assertEqual(relatorio.falhas(pasta), {"sem arquivo": 1, "documento vazio": 1})

    def test_norma_que_entrou_depois_nao_conta(self):
        linhas = [{"item": "{'id': '31722', 'tipo': '1'}", "erro": "sem rede", "status": "erro"},
                  {"item": "{'id': '31723', 'tipo': '1'}", "erro": "sem rede", "status": "erro"}]
        with base_com(linhas, ["leis-ordinarias/1976/lei-7141-1976-id31722.md"]) as pasta:
            self.assertEqual(relatorio.falhas(pasta), {"erro": 1})

    def test_arquivo_achado_pelo_numero_e_pela_data(self):
        url = "https://a/decreto/2018/decreto-63696-10.09.2018.html"
        linhas = [{"item": "{'Ementa': 'Declara", "erro": f"falhou após 4 tentativas: {url}: <urlopen>", "status": "erro"},
                  {"item": "{'urn': 'urn:lex:br;mt:estadual:resolucao:1994-12-14;30594'}", "erro": "500", "status": "erro"},
                  {"item": "{'urn': 'urn:lex:br;mt:estadual:resolucao:1994-12-14;30494'}", "erro": "500", "status": "erro"}]
        arquivos = ["decretos/2018/dec-63696-2018-09-10-id187591.md", "resolucoes/1994/res-30594-1994-12-14.md"]
        with base_com(linhas, arquivos) as pasta:
            self.assertEqual(relatorio.falhas(pasta), {"erro": 1})

    def test_arquivo_em_pasta_tecnica_nao_e_norma_publicada(self):
        with base_com([{"id": "9", "motivo": "x", "status": "sem_texto"}], ["_referencias/a-id9.md"]) as pasta:
            self.assertEqual(relatorio.falhas(pasta), {"x": 1})

    def test_anotacao_sem_status_nao_conta_e_indice_conta(self):
        linhas = [{"norma": "dne-1-2014", "motivo": "vazio", "registrado_em": "2026-10-16"},
                  {"status": "indice", "tipo": "3", "ano": "1983", "erro": "HTTP Error 500"}]
        with base_com(linhas) as pasta:
            self.assertEqual(relatorio.falhas(pasta), {"indice": 1})

    def test_sem_registro_nao_ha_falha(self):
        with tempfile.TemporaryDirectory() as pasta:
            self.assertEqual(relatorio.falhas(pasta), {})


if __name__ == "__main__":
    unittest.main()
