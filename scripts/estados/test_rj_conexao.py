"""A conexão do coletor do RJ desiste logo do endereço que não responde e lembra o que respondeu."""
import os
import socket
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rj  # noqa: E402

MORTO = "192.0.2.1"  # TEST-NET-1, reservado para documentação: nunca responde


class ConexaoComEsperaCurtaTests(unittest.TestCase):
    def setUp(self):
        self.servidor = socket.socket()
        self.servidor.bind(("127.0.0.1", 0))
        self.servidor.listen(8)
        self.porta = self.servidor.getsockname()[1]
        self.tentados = []
        rj._endereco_bom.clear()
        connect_real = socket.socket.connect
        tentados = self.tentados

        def connect(sock, alvo):
            tentados.append((alvo[0], sock.gettimeout()))
            if alvo[0] == MORTO:
                raise socket.timeout("sem resposta")
            return connect_real(sock, alvo)

        self.patches = [
            mock.patch.object(socket.socket, "connect", connect),
            mock.patch.object(rj.socket, "getaddrinfo", return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", (MORTO, self.porta)),
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", self.porta)),
            ]),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.servidor.close()
        rj._endereco_bom.clear()

    def test_pula_o_endereco_morto_com_espera_curta(self):
        sock = rj.conectar(("alerj.exemplo", self.porta), 180)
        sock.close()
        self.assertEqual([ip for ip, _ in self.tentados], [MORTO, "127.0.0.1"])
        self.assertTrue(all(espera == rj.ESPERA_CONEXAO for _, espera in self.tentados))

    def test_depois_de_conectar_vale_o_tempo_de_leitura_pedido(self):
        sock = rj.conectar(("alerj.exemplo", self.porta), 180)
        self.assertEqual(sock.gettimeout(), 180)
        sock.close()

    def test_a_conexao_seguinte_comeca_pelo_endereco_que_respondeu(self):
        rj.conectar(("alerj.exemplo", self.porta), 180).close()
        del self.tentados[:]
        rj.conectar(("alerj.exemplo", self.porta), 180).close()
        self.assertEqual([ip for ip, _ in self.tentados], ["127.0.0.1"])

    def test_sem_endereco_que_responda_repassa_o_erro(self):
        with mock.patch.object(rj.socket, "getaddrinfo", return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", (MORTO, self.porta))]):
            with self.assertRaises(OSError):
                rj.conectar(("alerj.exemplo", self.porta), 180)

    def test_importar_o_modulo_nao_troca_o_abridor_do_urllib(self):
        import urllib.request
        self.assertIsNone(urllib.request._opener)


if __name__ == "__main__":
    unittest.main()
