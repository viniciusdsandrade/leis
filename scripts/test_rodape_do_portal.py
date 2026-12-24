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


class Assembleias(unittest.TestCase):
    def test_piaui_sem_o_que_o_sei_acrescenta_e_com_quem_assinou(self):
        corpo = ("# Lei nº 9.156\n\nLEI Nº 9156, DE 14 DE DEZEMBRO DE 2026\n\n**Art. 1º** Fica reconhecida a utilidade\n\n"
                 "LEI 9156 (0027971116) SEI 00010.012059/2026-79 / pg. 1\n\npública da entidade.\n\n"
                 "Documento assinado eletronicamente por FULANO DE TAL, Governador do Estado do Piauí, em 15/12/2026, às 18:15.\n\n"
                 "A autenticidade deste documento pode ser conferida no site https://sei.pi.gov.br/sei/controlador\\_externo.php? acao=documento\\_conferir"
                 "&id\\_orgao\\_acesso\\_externo=0, informando o código verificador 0027971116 e o código CRC 369E3CDC.\n\n"
                 "Referência: Caso responda este Documento, indicar expressamente o Processo nº SEI nº 0027971116 00010.012059/2026-79\n\n"
                 "LEI 9156 (0027971116) SEI 00010.012059/2026-79 / pg. 2\n")
        self.assertEqual(r.limpar("PI", corpo), "# Lei nº 9.156\n\nLEI Nº 9156, DE 14 DE DEZEMBRO DE 2026\n\n**Art. 1º** Fica reconhecida a utilidade "
                         "pública da entidade.\n\nDocumento assinado eletronicamente por FULANO DE TAL, Governador do Estado do Piauí, em 15/12/2026, às 18:15.\n")

    def test_piaui_sem_o_oficio_do_protocolo_antes_da_epigrafe(self):
        corpo = ("# Decreto\n\nGOVERNO DO ESTADO DO PIAUÍ SECRETARIA DE GOVERNO DO ESTADO DO PIAUÍ - SEGOV-PI SETOR DE PROTOCOLO ALEPI - SEGOV-PI Telefone: - "
                 "http://www.pi.gov.br\n\nPROPOSIÇÃO 2026/SEGOV-PI/GAB/PROTO-ALEPI Teresina/PI, 27 de outubro de 2026.\n\nDECRETO LEGISLATIVO Nº 1129\n")
        self.assertEqual(r.limpar("PI", corpo), "# Decreto\n\nDECRETO LEGISLATIVO Nº 1129\n")

    def test_amazonas_tira_o_timbre_e_o_endereco_de_cada_folha_e_junta_a_frase(self):
        sede = "Av. Mário Ypiranga Monteiro, 3950 Parque 10 de Novembro, Manaus, Amazonas CEP 69.050-030"
        timbre = "PODER LEGISLATIVO ASSEMBLEIA LEGISLATIVA DO ESTADO DO AMAZONAS"
        corpo = f"# Lei\n\n{timbre}\n\nLEI Nº 1\n\n**Art. 1º** Fica o Poder Executivo autorizado a abrir crédito\n\n{sede}\n\n{timbre}\n\nsuplementar.\n\n{sede}\n"
        self.assertEqual(r.limpar("AM", corpo), "# Lei\n\nLEI Nº 1\n\n**Art. 1º** Fica o Poder Executivo autorizado a abrir crédito suplementar.\n")

    def test_o_endereco_e_o_orgao_citados_na_norma_ficam(self):
        corpo = ("# Lei\n\nLEI Nº 1\n\n**Art. 2º** A premiação será na Assembleia, situada na Avenida Mário Ypiranga Monteiro, n. 3.950, Parque Dez.\n\n"
                 "ASSEMBLEIA LEGISLATIVA\n\nPODER LEGISLATIVO\n")
        self.assertEqual(r.limpar("AM", corpo), corpo)

    def test_rondonia_guarda_o_primeiro_carimbo_do_diario(self):
        diario = "Diário Oficial do Estado de Rondônia nº 231 Disponibilização: 03/12/2026 Publicação: 03/12/2026"
        corpo = (f"# Lei\n\n{diario}\n\nGOVERNO DO ESTADO DE RONDÔNIA GOVERNADORIA - CASA CIVIL\n\nLEI N° 6.586\n\n**Art. 1°** Texto.\n\n{diario}\n\n"
                 "**Art. 2°** Texto.\n\nhttps://sei.sistemas.ro.gov.br/sei/controlador.php?acao=documento\\_imprimir\\_web&id\\_documento=4812197&infr… 2/3\n\n"
                 "A auten cidade deste documento pode ser conferida no site portal do SEI, informando o código verificador 4192592 e o código CRC 6CF777CE.\n")
        self.assertEqual(r.limpar("RO", corpo), f"# Lei\n\n{diario}\n\nLEI N° 6.586\n\n**Art. 1°** Texto.\n\n**Art. 2°** Texto.\n")

    def test_rondonia_tira_a_marca_d_agua_que_caiu_em_cima_do_rodape(self):
        marca = ("Lei N°do PortalDE de15 Legislação do Governo de Sergipe - LegisOn https://legislacao.se.gov.br/ 6.597, DE DEZEMBRO DE 2026. "
                 "(79852908) SEI 0030.007627/2026-81 / pg. 1")
        corpo = (f"# Lei\n\nLEI N° 6.606\n\n**Art. 3°** Somente produzirá efeito impeditivo à nomeação, designação, contratação ou\n\nLei N°do PortalDE inclusão, a "
                 f"decisão definitiva.\n\n{marca}\n\n**Art. 4°** Texto.\n\nde modo a sinalizar\n\nLei N°do6.584, a mudança de comportamento.\n\nLei N°do PortalDE\n")
        self.assertEqual(r.limpar("RO", corpo), "# Lei\n\nLEI N° 6.606\n\n**Art. 3°** Somente produzirá efeito impeditivo à nomeação, designação, contratação ou "
                                                "inclusão, a decisão definitiva.\n\n**Art. 4°** Texto.\n\nde modo a sinalizar a mudança de comportamento.\n")
        for certo in ("Lei N° do Estado, a mudança.", "Lei Nº 6.584, a mudança."):
            self.assertEqual(r.limpar("RO", f"# Lei\n\nLEI N° 1\n\n{certo}\n"), f"# Lei\n\nLEI N° 1\n\n{certo}\n")

    def test_roraima_tira_o_timbre_o_endereco_e_a_conferencia_do_sei(self):
        corpo = ('# Lei\n\nEstado de Roraima\n\n"Amazônia: patrimônio dos brasileiros"\n\nLEI Nº 2.434, DE 2 DE DEZEMBRO DE 2026.\n\n**Art. 1º** Texto.\n\n'
                 "Lei Ordinária CASA CIVIL/DATL/LEGISLATIVO 25297649 SEI 13101.0003449/2026.26 / pg. 1\n\nGOVERNO DE RORAIMA “Amazônia: Patrimônio dos Brasileiros”\n\n"
                 "**Art. 2º** Texto. A autenticidade do documento pode ser conferida no endereço https://sei.rr.gov.br/autenticar informando o código verificador 25297649 "
                 "e o código CRC 5D06F0A1.\n\nPalácio Senador Hélio Campos, 2 de dezembro de 2026.\n\n(assinatura eletrônica)\n\n"
                 "Documento assinado eletronicamente por Antonio Denarium, Governador do Estado de Roraima, em 02/12/2026\n\n13101.0003449/2026.26 25297649v3\n\n"
                 "GABINETE DO GOVERNADOR Palácio Senador Hélio Campos - Praça do Centro Cívico - Centro - Boa Vista - Roraima - Brasil - CEP 69.301-380\n")
        self.assertEqual(r.limpar("RR", corpo), "# Lei\n\nLEI Nº 2.434, DE 2 DE DEZEMBRO DE 2026.\n\n**Art. 1º** Texto.\n\n**Art. 2º** Texto.\n\n"
                         "Palácio Senador Hélio Campos, 2 de dezembro de 2026.\n\nDocumento assinado eletronicamente por Antonio Denarium, Governador do Estado de Roraima, "
                         "em 02/12/2026\n")

    def test_roraima_guarda_o_que_a_norma_diz_da_praca_e_do_lema(self):
        corpo = ('# Lei\n\nLEI Nº 9\n\n**Art. 1º** O lema "Amazônia: Patrimônio dos Brasileiros" constará dos impressos.\n\n'
                 "**Art. 2º** A feira ocorrerá na Praça do Centro Cívico, em Boa Vista.\n\nASSEMBLEIA LEGISLATIVA DO ESTADO DE RORAIMA\n")
        self.assertEqual(r.limpar("RR", corpo), corpo)

    def test_alagoas_e_processo_sei_citado_na_norma(self):
        self.assertEqual(r.limpar("AL", "# Lei\n\nESTADO DE ALAGOAS GABINETE DO GOVERNADOR\n\nLEI Nº 9\n\nGABINETE DO GOVERNADOR\n"),
                         "# Lei\n\nLEI Nº 9\n\nGABINETE DO GOVERNADOR\n")
        corpo = "# Lei\n\nLEI Nº 9\n\nIsenção de QAV (Processo SEI n. 0041.001710/2023-75) e outras.\n"
        self.assertEqual(r.limpar("RO", corpo), corpo)


if __name__ == "__main__":
    unittest.main()
