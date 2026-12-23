"""A letra de cada desenho, tirada da fonte embutida no PDF, e as linhas da página."""
import importlib.util
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sigpub_extrair as x  # noqa: E402


def fonte(pares):
    """Um TrueType só com a tabela cmap, no formato 4: {letra: desenho}."""
    cs = sorted(pares)
    n = len(cs) + 1
    s = struct.pack(">HHHHHHH", 4, 16 + 8 * n, 0, 2 * n, 0, 0, 0) + struct.pack(f">{n}H", *cs, 0xFFFF) + b"\0\0"
    s += struct.pack(f">{n}H", *cs, 0xFFFF) + struct.pack(f">{n}H", *[(pares[c] - c) & 0xFFFF for c in cs], 1) + struct.pack(f">{n}H", *[0] * n)
    cmap = struct.pack(">HHHHI", 0, 1, 3, 1, 12) + s
    return b"\0\1\0\0" + struct.pack(">HHHH", 1, 0, 0, 0) + struct.pack(">4sIII", b"cmap", 0, 28, len(cmap)) + cmap


TNR = {0x20: 3, 0xA0: 3, ord("A"): 36, 0x2013: 177, 0x201C: 179, 0x201D: 180}
CMAP = "1 beginbfchar\n<0003> <0020>\nendbfchar\n3 beginbfrange\n<0024> <0025> [<0020> <0042>]\n<0026> <0028> <0043>\n<00B1> <00B4> <2013>\nendbfrange"


class Letras(unittest.TestCase):
    def test_tabelas(self):
        self.assertEqual(x.cmap_da_fonte(fonte(TNR)), {3: {0x20, 0xA0}, 36: {65}, 177: {0x2013}, 179: {0x201C}, 180: {0x201D}})
        self.assertEqual(x.tounicode(CMAP), {3: " ", 36: " ", 37: "B", 38: "C", 39: "D", 40: "E", 177: "–", 178: "—", 179: "―", 180: "‖"})

    def test_a_letra_que_virou_espaco_e_as_aspas(self):
        certa = x.tabela_certa(x.tounicode(CMAP), x.cmap_da_fonte(fonte(TNR)))
        self.assertEqual([certa[c] for c in (3, 36, 37, 177, 179, 180)], [" ", "A", "B", "–", "“", "”"])
        self.assertIsNone(x.tabela_certa(certa, x.cmap_da_fonte(fonte(TNR))))  # já está certa
        self.assertIsNone(x.tabela_certa({17: "2", 36: " "}, {17: {46}, 36: {65}}))  # a fonte embutida discorda num número: não serve de prova
        self.assertEqual(x.tabela_certa({36: " ", 40: "fi"}, {36: {65}, 40: {0xFB01}}), {36: "A", 40: "fi"})

    def test_a_fonte_sem_tabela(self):
        U = {c - 29: chr(c) for c in range(0x41, 0x5B)}  # A-Z
        self.assertEqual([x.TIMES[n] for n in (3, 36, 112, 171, 172, 177, 179, 180, 182)], [{ord(c)} for c in " Aé…À–“”’"])
        self.assertEqual(x.tabela_certa({**U, 179: "―", 114: " "}, x.sem_tabela("/ABCDEF+Times New Roman,Bold", {**U, 179: "―", 114: " "})), {**U, 179: "“", 114: "ê"})
        self.assertEqual(x.sem_tabela("/ABCDEF+Arial", U), {})
        self.assertEqual(x.sem_tabela("/Times New Roman", {n + 1: u for n, u in U.items()}), {})  # outra numeração

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "sem pypdf")
    def test_copia_com_a_tabela_refeita(self):
        import pypdf
        from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, NameObject, TextStringObject
        w = pypdf.PdfWriter()
        p = w.add_blank_page(200, 200)

        def fluxo(dados):
            s = DecodedStreamObject()
            s.set_data(dados)
            return w._add_object(s)

        def dic(**k):
            return DictionaryObject({NameObject("/" + a): NameObject(v) if isinstance(v, str) else v for a, v in k.items()})
        fd = w._add_object(dic(Type="/FontDescriptor", FontName="/TNR", FontFile2=fluxo(fonte(TNR))))
        d = w._add_object(dic(Type="/Font", Subtype="/CIDFontType2", BaseFont="/TNR", CIDToGIDMap="/Identity", FontDescriptor=fd))
        f = w._add_object(dic(Type="/Font", Subtype="/Type0", BaseFont="/TNR", Encoding="/Identity-H", DescendantFonts=ArrayObject([d]), ToUnicode=fluxo(CMAP.encode())))
        p[NameObject("/Resources")] = dic(Font=dic(F1=f))
        w.add_metadata({"/Title": TextStringObject("t")})
        with tempfile.TemporaryDirectory() as t:
            w.write(t + "/a.pdf")
            antes = Path(t, "a.pdf").read_bytes()
            self.assertEqual(x.letras_certas(t + "/a.pdf", t + "/b.pdf"), t + "/b.pdf")
            self.assertEqual(Path(t, "a.pdf").read_bytes(), antes)
            F = pypdf.PdfReader(t + "/b.pdf").pages[0]["/Resources"]["/Font"]["/F1"]
            self.assertEqual(x.tounicode(F["/ToUnicode"].get_data().decode())[36], "A")
            self.assertEqual(x.letras_certas(t + "/b.pdf", t + "/c.pdf"), t + "/b.pdf")  # nada mais a corrigir


class Linhas(unittest.TestCase):
    def setUp(self):
        x.MARGEM.clear()
        x.MARGEM.update(meio=297.7, e=283.3, d=566.9, i=566.9)

    def test_pedacos_da_mesma_linha_em_fontes_diferentes(self):
        def linha(y0, y1, *ws):
            return [(a, y0, b, y1, t) for a, b, t in ws]
        W = linha(696.8, 706.8, (225.8, 251.3, "Institui"), (256.7, 261.2, "o"), (266.5, 283.5, "“Dia"))
        W += linha(698.7, 706.8, (28.7, 44.2, "LEI"), (49.6, 61.3, "N.º"), (66.7, 89.3, "7.809,"), (217.4, 220.4, "-"))
        W += linha(707.3, 717.2, (127.0, 136.0, "no"), (142.1, 179.5, "Município"))
        W += linha(709.2, 717.3, (28.7, 65.7, "Municipal"), (71.8, 80.8, "do"), (86.9, 121.0, "Jiu-Jitsu”"))
        self.assertEqual(x.linhas_palavras(W).split("\n")[1], "Municipal do Jiu-Jitsu” no Município")
        self.assertRegex(x.linhas_palavras(W).split("\n")[0], "^LEI N.º 7.809, +- Institui o “Dia\x1e$")

    def test_so_a_borda_da_folha_e_cabecalho(self):
        def linha(y, texto, x0=28.0):
            ws, a = [], x0
            for t in texto.split():
                ws.append(f'<word xMin="{a}" yMin="{y}" xMax="{a + 6 * len(t)}" yMax="{y + 9}">{t}</word>')
                a += 6 * len(t) + 4
            return f'<line xMin="{x0}" yMin="{y}" xMax="{a}" yMax="{y + 9}">{"".join(ws)}</line>'
        folha = [linha(10.1, "Pernambuco , 27 de Agosto de 2026 • Diário Oficial dos Municípios do Estado de Pernambuco • ANO XVII | Nº 4170"),
                 linha(35.2, "Art. 2º Esta Lei entra em vigor na data de sua publicação no Diário Oficial dos Municípios do Estado, revogadas"),
                 linha(46.2, "as disposições em contrário."), linha(804.5, "42"), linha(819.9, "www.diariomunicipal.com.br/amupe"), linha(819.9, "221", 560.0)]
        el = x.ET.fromstring(f'<page xmlns="http://www.w3.org/1999/xhtml" width="595.32" height="841.92">{"".join(folha)}</page>')
        vazio = {"largura": 595.32, "altura": 841.92, "reguas_colunas": [], "tabelas_largura_total": []}
        self.assertEqual(x.e.texto_da_pagina(el, vazio)[0].replace("\x1e", "").split("\n"),
                         ["Art. 2º Esta Lei entra em vigor na data de sua publicação no Diário Oficial dos Municípios do Estado, revogadas", "as disposições em contrário.", "42"])

    def test_celulas_com_meia_linha_de_diferenca_ficam_separadas(self):
        W = [(28.0, 100.0, 60.0, 108.0, "Cargo"), (100.0, 104.0, 140.0, 112.0, "Vagas"), (28.0, 109.0, 60.0, 117.0, "efetivo")]
        self.assertEqual(x.linhas_palavras(W).split("\n"), ["Cargo", "Vagas", "efetivo"])


if __name__ == "__main__":
    unittest.main()
