"""Um byte inválido não pode trocar a codificação da página inteira: o acento perdido ou trocado viria em todo o texto."""
import unittest

from comum import decodificar


class DecodificarTest(unittest.TestCase):
    def test_codificacoes_inteiras(self):
        for nome in ("utf-8", "cp1252"):
            self.assertEqual(decodificar("Serviço de Desinfecção – São Paulo".encode(nome)), "Serviço de Desinfecção – São Paulo")
        self.assertEqual(decodificar("Ação".encode("latin-1"), "text/html; charset=iso-8859-1"), "Ação")

    def test_cp1252_com_byte_sem_valor(self):
        pagina = '<meta charset="windows-1252"><p>\x8fO serviço geral de desinfecção é feito'.encode("latin-1")
        self.assertEqual(decodificar(pagina), '<meta charset="windows-1252"><p>�O serviço geral de desinfecção é feito')

    def test_utf8_com_byte_invalido_continua_utf8(self):
        pagina = "Município de São José: instituição do índice".encode() + b"\xe7" + "ão".encode()
        self.assertEqual(decodificar(pagina), "Município de São José: instituição do índice�ão")

    def test_caractere_perdido_na_origem_nao_muda_a_leitura(self):
        pagina = "Constitui��o de São Paulo".encode() + b"\xff"
        self.assertEqual(decodificar(pagina), "Constitui��o de São Paulo�")


if __name__ == "__main__":
    unittest.main()
