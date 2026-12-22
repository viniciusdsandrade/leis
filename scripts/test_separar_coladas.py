"""Testes de separar_coladas.py."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import separar_coladas as s  # noqa: E402

VOCAB = s.Vocabulario({**{p: 5000 for p in ("eventos", "município", "calendário", "oficial", "será", "realizado", "comunidade", "abrir", "créditos",
                                            "suplementares", "terra", "público", "cadastrado", "distância", "administração", "logradouro")},
                       "socioeducativo": 9, "socio": 90, "educativo": 900, "ncia": 200, "dista": 200, "mento": 300, "costa": 900}, {"cavalhada": 4})


class SepararColadas(unittest.TestCase):
    def sep(self, texto):
        return s.separar_texto(texto, VOCAB)[0]

    def test_maiuscula_no_meio(self):
        self.assertEqual(self.sep("Calendário Oficial deEventos doMunicípio,"), "Calendário Oficial de Eventos do Município,")
        self.assertEqual(self.sep("naCavalhada, noBinômio"), "na Cavalhada, no Binômio")

    def test_so_minusculas(self):
        self.assertEqual(self.sep("serárealizado"), "será realizado")
        self.assertEqual(self.sep("dacomunidade umlogradouropúblico"), "da comunidade um logradouro público")
        self.assertEqual(self.sep("abrircréditossuplementares"), "abrir créditos suplementares")

    def test_palavra_que_existe_ou_que_nao_se_divide(self):
        for t in ("socioeducativo", "aterrado", "distancia", "acostamento", "Xyzwado", "PROCEMPA", "https://exemplo.org/daAdministração", "McDonald"):
            self.assertEqual(self.sep(t), t)

    def test_datas_e_vogais(self):
        self.assertEqual(self.sep("de 30 de dezembro de1958, de 08maio de 1987 ea terra eo Fundo"), "de 30 de dezembro de 1958, de 08 maio de 1987 e a terra e o Fundo")
        for t in ("anexo A1", "de 1º de maio", "nº 3de4", "Código1234"):
            self.assertEqual(self.sep(t), t)

    def test_so_entram_espacos(self):
        t = "Oficial de EventosMunicípio, serárealizado"
        self.assertEqual(self.sep(t).replace(" ", ""), t.replace(" ", ""))

    def test_o_arquivo_ganha_a_nota_e_o_hash_novo(self):
        corpo = "Art. 1º Fica na daAdministração."
        texto = f'---\nementa: "Cria doMunicípio"\nfonte_texto: "https://x/a.html"\nsha256_texto: "{hashlib.sha256(corpo.encode()).hexdigest()}"\n---\n\n# Lei\n\n{corpo}\n'
        novo, n = s.refazer(texto, VOCAB)
        certo = s.NOTA + "Art. 1º Fica na da Administração."
        self.assertEqual(n, 1)
        self.assertTrue(novo.endswith("# Lei\n\n" + certo + "\n"))
        self.assertIn(hashlib.sha256(certo.encode()).hexdigest(), novo)
        self.assertIn('ementa: "Cria do Município"', novo)
        with self.assertRaises(ValueError):
            s.refazer(texto.replace("Fica", "Ficam"), VOCAB)


if __name__ == "__main__":
    unittest.main()
