import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import rodape_do_portal as r

BAHIA = ("**Casa Civil | Estado da Bahia**\n\n3ª Avenida, nº 390, Centro Administrativo da Bahia - Salvador - Bahia\n\nCEP: 41.745-005\n\n"
         "Horário de funcionamento: De segunda à sexta-feira das 08:30 às 12:00 e 13:30 às 18:00h\n\nEmail: contato@exemplo.gov.br\n\n"
         "Exerça sua cidadania. Fale com a Ouvidoria, ligue 162.\n\nTodo o conteúdo desse site está publicado sob a licença  \n"
         "Creative Commons Atribuição-SemDerivações 3.0 Brasil.\n")
LEGIS = "http://www.al.rs.gov.br/legis"
FOLHA = "Página 1 de 2 Horário de compilação: 12/03/2025 20:31"


class Rodape(unittest.TestCase):
    def test_bahia(self):
        self.assertEqual(r.limpar("BA", "# Lei\n\nJURACY\n\nGovernador\n\n" + BAHIA), "# Lei\n\nJURACY\n\nGovernador\n")
        self.assertEqual(r.limpar("BA", '# Lei\n\nPresidente\n\n&lt;div class="field\n'), "# Lei\n\nPresidente\n")
        self.assertEqual(r.limpar("BA", "# Lei\n\n## ANEXO IX — " + BAHIA.replace("**", "")), "# Lei\n\n## ANEXO IX\n")
        meio = "# Lei\n\n**Casa Civil | Estado da Bahia**\n\n**Art. 1º** O texto segue.\n"
        self.assertEqual(r.limpar("BA", meio), meio)

    def test_rio_grande_do_sul_tira_a_folha_e_emenda_a_frase(self):
        corpo = (f"# Lei\n\n**Art. 1º** O imóvel com as\n\n{LEGIS} 1\n\nseguintes medidas:\n\nI - frente;\n\n{LEGIS} 2\n\nII - fundos, da\n\n{LEGIS}\n\n"
                 f"**Art. 2º** Vigora.\n\nPALÁCIO PIRATINI, 3 de maio.\n\nFIM DO DOCUMENTO\n\n{LEGIS}comp 4\n")
        self.assertEqual(r.limpar("RS", corpo), "# Lei\n\n**Art. 1º** O imóvel com as seguintes medidas:\n\nI - frente;\n\nII - fundos, da\n\n"
                                                "**Art. 2º** Vigora.\n\nPALÁCIO PIRATINI, 3 de maio.\n")

    def test_rio_grande_do_sul_no_meio_da_linha(self):
        self.assertEqual(r.limpar("RS", f"# Lei\n\nI - o apoio aos {LEGIS} 1\n\nmunicípios.\n"), "# Lei\n\nI - o apoio aos municípios.\n")
        self.assertEqual(r.limpar("RS", f"# Lei\n\nCódigo 41 - {LEGIS} 1 Órgão 20.\n"), "# Lei\n\nCódigo 41 - Órgão 20.\n")
        self.assertEqual(r.limpar("RS", f"# Lei\n\nCódigo {LEGIS} 41 itens de {LEGIS} 1.200,00.\n"), "# Lei\n\nCódigo 41 itens de 1.200,00.\n")

    def test_o_que_nao_muda(self):
        for corpo in (f"# Lei\n\n```text\nArt. 1º\n{LEGIS} 1\n```\n", "# Lei\n\nFIM DO DOCUMENTO\n", "# Lei\n\nConsulte http://www.al.rs.gov.br/ na rede.\n"):
            self.assertEqual(r.limpar("RS", corpo), corpo)
        self.assertEqual(r.limpar("SC", f"# Lei\n\n{LEGIS} 1\n"), f"# Lei\n\n{LEGIS} 1\n")

    def test_mato_grosso(self):
        corpo = f"# Lei\n\nXII - auxiliar no cadastramento de {FOLHA} processos.\n\nTexto Compilado - Atualizado até a data 18/12/2003 {FOLHA}\n"
        self.assertEqual(r.limpar("MT", corpo), "# Lei\n\nXII - auxiliar no cadastramento de processos.\n")
        self.assertEqual(r.versao_da_almt(corpo), "compilada, atualizada até 18/12/2003 (PDF gerado pela ALMT)")
        self.assertEqual(r.versao_da_almt(f"Redação Original {FOLHA}"), "original (PDF gerado pela ALMT)")
        self.assertIsNone(r.versao_da_almt("**Art. 1º** O texto."))

    def test_mato_grosso_sem_o_carimbo(self):
        self.assertEqual(r.limpar("MT", "# Lei\n\nPágina 1 de 3\n\n**Art. 1º** O imóvel com as\n\nPágina 2 de 3\n\nseguintes medidas.\n\nPágina 3 de 3\n"),
                         "# Lei\n\n**Art. 1º** O imóvel com as seguintes medidas.\n")
        for corpo in ("# Lei\n\nPágina 1 de 1\n", "# Lei\n\nPágina 1 de 3\n\nPágina 1 de 3\n", "# Lei\n\nPágina 1 de 3\n\nPágina 2 de 5\n"):
            self.assertEqual(r.limpar("MT", corpo), corpo)

    def test_arquivo(self):
        arquivo = f'---\ntitulo: "Lei nº 1"\nuf: "MT"\nversao_texto: "{r.VERSAO_MT}"\n---\n# Lei nº 1\n\n**Art. 1º** O texto.\n'
        self.assertIsNone(r.arquivo_limpo(arquivo))
        novo = r.arquivo_limpo(arquivo.rstrip("\n") + f"\n\nRedação Original {FOLHA}\n")
        self.assertEqual(novo, arquivo.replace(r.VERSAO_MT, "original (PDF gerado pela ALMT)"))
        self.assertIsNone(r.arquivo_limpo(novo))
        self.assertEqual(r.arquivo_limpo(arquivo, "Redação Original"), novo)  # o carimbo que só está no PDF

    def test_linha_de_comando(self):
        with tempfile.TemporaryDirectory() as tmp:
            md = Path(tmp, "lei.md")
            texto = f'---\ntitulo: "Lei nº 1"\nuf: "RS"\n---\n# Lei nº 1\n\nO texto.\n\n{LEGIS} 1\n'
            md.write_text(texto, encoding="utf-8")
            prova = Path(tmp, "_fonte", "antes.md")
            prova.parent.mkdir()
            prova.write_text(texto, encoding="utf-8")
            comando = [sys.executable, str(Path(r.__file__))]
            subprocess.run(comando, input=f"{md}\n", text=True, check=True, cwd=tmp, capture_output=True)
            self.assertEqual(md.read_text(encoding="utf-8"), texto)
            subprocess.run([*comando, "--gravar"], input=f"{md}\n{prova}\n", text=True, check=True, cwd=tmp, capture_output=True)
            self.assertTrue(md.read_text(encoding="utf-8").endswith("O texto.\n"))
            self.assertEqual(prova.read_text(encoding="utf-8"), texto)


if __name__ == "__main__":
    unittest.main()
