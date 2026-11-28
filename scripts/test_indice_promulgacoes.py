"""Índice dos decretos de promulgação: a regra da ementa separa o ato internacional do ato interno."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import indice_promulgacoes as ip

INTERNACIONAL = "instrumento e marca internacional na ementa"
NO_COMECO = "instrumento logo depois do verbo, sem marca de ato interno"


class Regra(unittest.TestCase):
    def test_atos_internacionais_entram(self):
        casos = {
            "PROMULGA A CONVENÇÃO FIRMADA EM BRUXELAS EM 15 DE MARÇO DE 1886 ENTRE O BRASIL E OUTROS ESTADOS": INTERNACIONAL,
            "Promulga o Acordo de Cooperação Educacional entre o Governo da República Federativa do Brasil e o Governo de "
            "Barbados": INTERNACIONAL,
            "DISPÕE SOBRE A EXECUÇÃO DO QUARTO PROTOCOLO ADICIONAL AO ACORDO DE COMPLEMENTAÇÃO ECONOMICA 59, ENTRE OS "
            "GOVERNOS DA REPUBLICA FEDERATIVA DO BRASIL": INTERNACIONAL,
            # "firmado no Rio de Janeiro" não é a marca ("firmado em"), mas o tratado vem logo depois do verbo
            "MANDA EXECUTAR O TRATADO INTERAMERICANO DE ASSISTENCIA RECIPROCA, FIRMADO NO RIO DE JANEIRO A 02/09/1947": NO_COMECO,
            "PROMULGA O ACORDO DE MIGRAÇÃO BRASIL-ESPANHA.": NO_COMECO,
            "PROMULGA A CONVENÇÃO UNICA SOBRE ENTORPECENTES.": NO_COMECO,
            "PROMULGA AS CONVENÇÕES PARA ADOÇÃO DE UMA LEI UNIFORME EM MATERIA DE CHEQUES.": NO_COMECO,
        }
        for ementa, regra in casos.items():
            with self.subTest(ementa[:40]):
                self.assertEqual(ip.regra(ementa), regra)

    def test_atos_internos_ficam_de_fora(self):
        for ementa in (
            "PROMULGA A LEI SOBRE O CASAMENTO CIVIL.",
            "PROMULGA O CODIGO PENAL.",
            "MANDA EXECUTAR O REGULAMENTO PARA OS FOGUISTAS DA ARMADA CONTRATADOS.",
            "DISPÕE SOBRE A EXECUÇÃO DOS CONVENIOS NACIONAIS DE ESTATISTICA MUNICIPAL E DÁ OUTRAS PROVIDENCIAS.",
            "MANDA EXECUTAR A TABELA DOS VENCIMENTOS DOS EMPREGADOS DA RECEBEDORIA DO RIO DE JANEIRO.",
            "Aprova o Regulamento da Secretaria de Estado das Relações Exteriores.",
            "",
        ):
            with self.subTest(ementa[:40]):
                self.assertEqual(ip.regra(ementa), "")


if __name__ == "__main__":
    unittest.main()
