"""O texto que só o Senado tem: a transcrição na página, a epígrafe e a data do fecho."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baixar_senado_publicacoes as b  # noqa: E402

DECRETO = "**DECRETO N. 1911 - DE 6 DE NOVEMBRO DE 1870**\n\nAutoriza o Governo.\n\n**Art. 1º** Fica o Governo autorizado para conceder um anno de licença.\n"
FECHO_CERTO = ("Resolvem baixar o seguinte:\n\nATO INSTITUCIONAL Nº 99, DE 1 DE SETEMBRO DE 1969\n\n" + "Considerando o que consta. " * 9
         + "\n\nBrasília, 31 de agosto de 1969; 148º da Independência.\n")
FICHA = {"publicacoes": {"publicacao": [
    {"tipo": "RET", "idBinario": None, "temTexto": "N", "data": "10/01/1969"},
    {"tipo": "REP", "idBinario": "9", "temTexto": "S", "data": "03/01/1969", "dispositivo": "Republicação   [DOU]"},
    {"tipo": "PUB", "idBinario": "7", "temTexto": "S", "data": "31/12/1968", "dispositivo": "Publicação Original [DOU]"}]}}


class TextoDoSenado(unittest.TestCase):
    def test_epigrafe(self):
        for texto, certo in ((DECRETO, ("1911", "1870-11-06")), ("PROCLAMAÇÃO - DE 5 DE OUTUBRO DE 1821", (None, "1821-10-05")),
                             ("DECRETO N. 2.620 - de 11 de Settembro de 1860", ("2620", "1860-09-11")), ("ATO COMPLEMENTAR Nº 40 (*)", ("40", None)),
                             ("ATO Nº 9, DISPÕE SÔBRE O ART. 8° DO ATO INSTITUCIONAL DE 9 DE ABRIL DE 1964", ("9", None)),
                             ("Hei por bem mandar que se execute.", None)):
            self.assertEqual(b.epigrafe(texto), certo, texto)

    def test_conferencia(self):
        self.assertEqual(b.conferir(DECRETO, "1911", "1870-11-06"), (None, None))
        self.assertIn("número 1911", b.conferir(DECRETO, "1912", "1870-11-06")[0])
        self.assertIn("data 1870-11-06", b.conferir(DECRETO, "1911", "1870-11-07")[0])
        self.assertEqual(b.conferir(FECHO_CERTO, "99", "1969-08-31"), (None, "1969-09-01"))
        self.assertIsNotNone(b.conferir(FECHO_CERTO, "99", "1969-08-30")[0])

    def test_so_as_publicacoes_com_texto_na_ordem_em_que_sairam(self):
        self.assertEqual(b.transcricoes(FICHA), [("PUB", "7", "Publicação Original [DOU]"), ("REP", "9", "Republicação [DOU]")])
        self.assertEqual(b.transcricoes({"publicacoes": None}), [])

    def test_a_pagina_sem_a_moldura(self):
        pagina = f"<html><body><nav>Menu</nav><div>{b.AVISO_DO_SENADO}</div><html><head><xml>0.0000</xml></head><body><p>DECRETO N. 1</p><img src=x></body></html><footer>Fim</footer></body></html>"
        self.assertEqual(b.corpo_da_pagina(pagina), ("DECRETO N. 1", 1))
        with self.assertRaises(ValueError):
            b.corpo_da_pagina("<html><body>Página não encontrada</body></html>")

    def test_arquivo(self):
        d = {"id": "603009", "tipo": "DPL-n", "numero": "1911", "normaNome": "Decreto do Poder Legislativo  nº 1.911 de 06/11/1870", "ementa": "AUTORIZA.",
             "dataassinatura": "06/11/1870"}
        texto = b.documento(d, b.federal.montar(d), {}, [("PUB", "Publicação Original", DECRETO.strip()), ("RET", "Retificação", "Leia-se dois annos.")])
        self.assertIn('\nnumero: "1911"\ndata: 1870-11-06\n', texto)
        self.assertIn("\n---\n# Decreto do Poder Legislativo nº 1.911 de 06/11/1870\n\n**DECRETO N. 1911", texto)
        self.assertTrue(texto.endswith("## Retificação\n\nLeia-se dois annos.\n"))
        self.assertNotIn("urn:", texto)


if __name__ == "__main__":
    unittest.main()
