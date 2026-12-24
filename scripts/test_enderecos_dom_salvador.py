import html
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enderecos_dom_salvador as e  # noqa: E402

VELHO = "https://portal-api.dioly.com.br/uploads/pdfs/4c9f9847-175f-4653-9c72-1a4fbf9006e5_"
NOVO = "https://dom.salvador.ba.gov.br/diario/arquivo/01K/pdf"


def doc(numero, data, url=NOVO):
    return {"numero_edicao": numero, "data_edicao": data, "pdf_url": url}


class EnderecosDomSalvador(unittest.TestCase):
    def test_edicao(self):
        for nome, esperado in (("dom-6879-11-07-2017.pdf", (6879, "2017-07-11")), ("dom-6879-11-07-2017-1.pdf", (6879, "2017-07-11")),
                               ("dom-6879-11-07-2017_(1).pdf", (6879, "2017-07-11")), ("DOM-2012-04-04-5586.pdf", (5586, "2012-04-04")),
                               ("DOL-2010-06-16-3449.pdf", None), ("dol_29.11.18.pdf", None)):
            self.assertEqual(e.edicao(VELHO + nome), esperado, nome)

    def test_edicao_repetida_nao_entra(self):
        paginas = [{"documentos": [doc(7811, "2020-10-09"), doc(7811, "2020-10-09", NOVO + "?extra"), doc(6879, "2017-07-11")]}]
        self.assertEqual(e.por_edicao(paginas), {(6879, "2017-07-11"): NOVO})

    def test_trocar(self):
        velho = VELHO + "dom-6879-11-07-2017.pdf"
        cabecalho = f'---\ntitulo: "x"\nfonte: "{velho}"\nfonte_texto: "{velho}"\nbaixado_em: 2026-10-29'
        novo = f'---\ntitulo: "x"\nfonte: "{NOVO}"\nfonte_original: "{velho}"\nfonte_texto: "{NOVO}"\nbaixado_em: 2026-10-29'
        self.assertEqual(e.trocar(cabecalho, {(6879, "2017-07-11"): NOVO}), novo)
        self.assertEqual(e.trocar(novo, {(6879, "2017-07-11"): NOVO + "2"}), novo)  # rodar de novo não troca a fonte original
        self.assertEqual(e.trocar(cabecalho, {(6879, "2017-07-12"): NOVO}), cabecalho)  # o número com outra data é outra edição

    def test_ler_pagina(self):
        dados = html.escape(json.dumps({"props": {"documentos": {"last_page": 2}}}))
        self.assertEqual(e.ler_pagina(f'<div id="app" data-page="{dados}">'.encode()), {"last_page": 2})


if __name__ == "__main__":
    unittest.main()
