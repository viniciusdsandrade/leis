"""Regressões do índice dos números do Paraná com mais de um cadastro."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cadastros_repetidos_pr as rep  # noqa: E402

TEXTO = ("Art. 1º. Fica declarado o estado de calamidade pública na área urbana do município, pelo prazo de noventa dias. "
         "Art. 2º. Este decreto entra em vigor na data de sua publicação, revogadas as disposições em contrário.")


def arquivo(cod, numero="4744", ano="1989", data="1989-02-10", ementa="Calamidade pública.", doe="2956 de 14 de Fevereiro de 1989", corpo=TEXTO,
            pasta="decretos", prefixo="dec"):
    nome = f"estaduais/PR/{pasta}/{ano}/{prefixo}-{numero}-{ano}-id{cod}.md"
    return nome, (f'---\ntitulo: "Decreto {numero}"\nnumero: "{numero}"\ndata: {data}\nementa: "{ementa}"\n---\n# Decreto {numero}\n\n'
                  f"Publicado no Diário Oficial no. {doe}\n\n{corpo}\n")


class Classes(unittest.TestCase):
    def test_nota(self):
        self.assertEqual(rep.nota({"ementa": "CORRIGENDA"}, TEXTO), "corrigenda")
        self.assertEqual(rep.nota({}, "CORRIGENDA ao Decreto nº 6543.\nOnde se lê: x"), "corrigenda")
        self.assertEqual(rep.nota({}, TEXTO + " (Reproduzido por ter sido publicado com incorreção)"), "republicação")
        self.assertIsNone(rep.nota({"ementa": "Altera."}, TEXTO))

    def test_corrigenda_citada_longe_do_comeco_nao_conta(self):
        self.assertIsNone(rep.nota({}, "x" * rep.INICIO + " corrigenda de 1990"))

    def test_classe(self):
        self.assertEqual(rep.classe({None, "republicação", "corrigenda"}, 1.0), "corrigenda")
        self.assertEqual(rep.classe({None, "corrigenda"}, 0.0), "corrigenda")
        self.assertEqual(rep.classe({None, "republicação"}, 0.3), "republicação")
        self.assertEqual(rep.classe({None, "republicação"}, 0.29), "outro texto")
        self.assertEqual(rep.classe({None}, 0.6), "mesmo texto sem nota")
        self.assertEqual(rep.classe({None}, 0.59), "outro texto")

    def test_semelhanca(self):
        self.assertEqual(rep.semelhanca([TEXTO, TEXTO.upper().replace("Ú", "U")]), 1.0)
        self.assertLess(rep.semelhanca([TEXTO, "Nomeia servidor para o cargo em comissão de assessor técnico da Secretaria."]), 0.1)
        # a menor entre os pares decide o grupo
        self.assertLess(rep.semelhanca([TEXTO, TEXTO, "Outro ato, sem nenhuma sequência em comum com os demais."]), 0.1)

    def test_miolo_tira_so_o_que_identifica_o_registro(self):
        corpo = ("Decreto 1\n\nPublicado no Diário Oficial no. 2956 de 14 de Fevereiro de 1989\n\nArt. 1º. Texto.\n\n(Republicado por incorreção)\n\n"
                 "Art. 2º. Fica republicada a tabela" + " de vencimentos" * 20 + "\n\n*Este texto não substitui o publicado no Diário Oficial do Estado*")
        self.assertEqual(rep.miolo({"titulo": "Decreto 1"}, corpo).split(), ("Art. 1º. Texto. Art. 2º. Fica republicada a tabela" + " de vencimentos" * 20).split())

    def test_grupos_por_tipo_numero_e_ano(self):
        nomes = ["estaduais/PR/decretos/1989/dec-4744-1989-id36712.md", "estaduais/PR/decretos/1989/dec-4744-1989-id56171.md",
                 "estaduais/PR/decretos/1990/dec-4744-1990-id9.md", "estaduais/PR/leis-ordinarias/1989/lei-4744-1989-id8.md",
                 "estaduais/PR/portarias/2019/port-003-2019-id1.md", "estaduais/PR/portarias/2019/port-3-2019-id2.md",
                 "estaduais/PR/resolucoes/2014/res-sn-2014-id5.md", "estaduais/PR/resolucoes/2014/res-sn-2014-id6.md",
                 "estaduais/PR/_indice/x/dec-1-1989-id1.md", "estaduais/PR/constituicao/1989/constituicao-pr-seti-2025.md"]
        self.assertEqual(rep.grupos(nomes), {
            ("decretos", "1989", "4744"): [(36712, nomes[0]), (56171, nomes[1])],
            ("portarias", "2019", "3"): [(1, nomes[4]), (2, nomes[5])]})

    def test_ordem_numerica(self):
        chaves = [("decretos", "1989", "10"), ("decretos", "1989", "9"), ("decretos", "1989", "9-A")]
        self.assertEqual(sorted(chaves, key=rep.ordem), [chaves[1], chaves[2], chaves[0]])


class Indice(unittest.TestCase):
    def test_le_o_index_do_git_e_nao_o_disco(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            subprocess.run(["git", "init", "-q", tmp], check=True)
            for nome, conteudo in (arquivo(36712), arquivo(56171, doe="2958 de 16 de Fevereiro de 1989", corpo=TEXTO + "\n\n(Reproduzido por ter sido publicado com incorreção)"
                                                           + rep.ANEXO + " arquivo\n\ntexto só deste cadastro"),
                                   arquivo(1, numero="5"), arquivo(2, numero="6", data="1989-03-01"), arquivo(3, numero="6", data="1989-03-02", corpo="Nomeia servidor.")):
                (raiz / nome).parent.mkdir(parents=True, exist_ok=True)
                (raiz / nome).write_text(conteudo, encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=tmp, check=True)
            nome, conteudo = arquivo(99, numero="5")
            (raiz / nome).write_text(conteudo, encoding="utf-8")  # fora do index
            with patch.object(rep, "RAIZ", raiz):
                dados = rep.indice()
                with patch.object(sys, "argv", ["x", "--conferir"]):
                    self.assertEqual(rep.main(), 1)
                with patch.object(sys, "argv", ["x"]):
                    self.assertEqual(rep.main(), 0)
                with patch.object(sys, "argv", ["x", "--conferir"]):
                    self.assertEqual(rep.main(), 0)
                self.assertEqual(json.loads((raiz / rep.SAIDA).read_text(encoding="utf-8")), dados)
        self.assertEqual(dados["total"], 2)
        self.assertEqual(dados["resumo"], {"decretos": {"outro texto": 1, "republicação": 1}})
        seis, republicado = dados["grupos"]
        self.assertEqual((seis["numero"], seis["classe"], seis["mesma_data"]), ("6", "outro texto", False))
        self.assertEqual([(c["codAto"], c["nota"], c["publicacao"]) for c in republicado["cadastros"]],
                         [("36712", None, "Diário Oficial nº 2956 de 14 de Fevereiro de 1989"),
                          ("56171", "republicação", "Diário Oficial nº 2958 de 16 de Fevereiro de 1989")])
        self.assertEqual(republicado["semelhanca"], 1.0)  # a edição, a nota e a seção de anexo não entram na comparação


if __name__ == "__main__":
    unittest.main()
