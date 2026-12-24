import datetime as dt
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import to_portal as to  # noqa: E402


def artigo(id_, numero, data, tipo="ordinária"):
    return (f'<article class="resultado"><h3><a href="/arquivo/{id_}">Lei nº {numero} de {data[:4]} ({tipo})</a></h3><time datetime="{data}">x</time>'
            '<p class="resultado-ementa">Institui &amp; <b>dispõe</b>.</p></article>')


def lista(leis, total=None):
    return (f"<p><strong>{total or len(leis)}</strong> resultados</p>" + "".join(artigo(*lei) for lei in leis)).encode()


class ToPortal(unittest.TestCase):
    def test_ler_lista(self):
        leis, total = to.ler_lista(lista([(7, "4.281", "2023-12-28")], 1234).decode())
        self.assertEqual((leis, total), ([{"id": 7, "titulo": "Lei nº 4.281 de 2023 (ordinária)", "data": "2023-12-28", "ementa": "Institui & dispõe ."}], 1234))
        self.assertEqual(to.ler_lista("<strong>1.234</strong> resultados")[1], 1234)

    def test_janela_parte_o_periodo_e_pede_o_dia_cheio_ao_contrario(self):
        dia = [(n, str(n), "1992-01-13") for n in range(1, 24)]
        pedidos = []

        def get(url, **_):
            pedidos.append(re.sub(r".*dataInicio=", "", url))
            a, b = re.search(r"dataInicio=([\d-]+)&documento\.dataFinal=([\d-]+)", url).groups()
            if not a <= "1992-01-13" <= b:
                return 200, b"nenhum resultado", ""
            if "complementar" in url:
                return 200, lista([], 0) + b"resultado", ""
            return 200, lista((dia[::-1] if "antigos" in url else dia)[:20], 23), ""

        with tempfile.TemporaryDirectory() as d, mock.patch.object(to.rede, "get", side_effect=get), mock.patch.object(to, "COMECO", dt.date(1992, 1, 12)):
            achadas, cheias = to.indice(d, dt.date(1992, 1, 14), True)
            self.assertEqual((sorted(achadas), cheias), (list(range(1, 24)), []))
            self.assertIn("1992-01-13&documento.dataFinal=1992-01-13&documento.ordem=antigos", pedidos)
            feitos = len(pedidos)
            self.assertEqual(len(to.indice(d, dt.date(1992, 1, 14))[0]), 23)  # retoma pelo que está guardado
            self.assertEqual(len(pedidos), feitos)

    def test_chave(self):
        self.assertEqual(to.chave_da({"titulo": "Lei nº 129 de 2021 (complementar)"}), ("leis-complementares", "129", "2021"))
        with self.assertRaises(ValueError):
            to.chave_da({"titulo": "Resolução nº 3 de 2021"})

    def converter(self, corpo, data="1992-04-09", titulo="Lei nº 388 de 1992 (ordinária)"):
        with mock.patch.object(to, "corpo_do", lambda bruto: (corpo, "PDF", None, [])):
            return dict(to.converter({"id": 9, "titulo": titulo, "data": data, "ementa": "Altera."}, b"%PDF")[0])

    def test_escolhidas(self):
        lidas = [(2, [], "LEI Nº 1\n\ncompilada", b""), (1, [], "LEI Nº 1\n\nantiga", b""), (3, [], "LEI Nº 1\n\nParte mantida pela Assembleia", b"")]
        self.assertEqual([v[0] for v in to.escolhidas(lidas)], [2, 3])

    def test_converter(self):
        corpo = "LEI Nº 388, DE 09 DE ABRIL DE 1992.\n\nPublicado no Diário Oficial nº 134\n\nAltera a Lei nº 348/91.\n\n**Art. 1º** Fica.\n"
        meta = self.converter(corpo, data="1992-04-15")
        self.assertEqual((meta["titulo"], meta["data"], meta["publicacao"]), ("LEI Nº 388, DE 09 DE ABRIL DE 1992", "1992-04-09", "Diário Oficial nº 134"))
        with self.assertRaisesRegex(ValueError, "outra lei"):  # o PDF que o portal pendurou na lei errada
            self.converter(corpo.replace("Altera a Lei", "Orça a Lei"), titulo="Lei nº 488 de 1992 (ordinária)")
        # o número ou o ano que o título da lista traz errado
        self.assertEqual(self.converter(corpo, titulo="Lei nº 38 de 1992 (ordinária)")["numero"], "388")
        self.assertEqual(self.converter(corpo, titulo="Lei nº 388 de 1997 (ordinária)")["data"], "1992-04-09")
        with self.assertRaisesRegex(ValueError, "sem data"):
            self.converter("**Art. 1º** Fica.\n", data="1993-01-04")
        # a epígrafe sem um dos "de", com a lista na data da importação; e a complementar que a lista traz como ordinária
        sem_de = corpo.replace("DE 09 DE ABRIL DE 1992", "DE 1º MARÇO DE 1992")
        self.assertEqual(self.converter(sem_de, data="2013-09-27")["data"], "1992-03-01")
        self.assertEqual(self.converter(corpo.replace("LEI Nº", "LEI COMPLEMENTAR Nº"))["tipo"], "Lei Complementar")


if __name__ == "__main__":
    unittest.main()
