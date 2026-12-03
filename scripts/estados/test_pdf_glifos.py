"""Testes de scripts/estados/pdf_glifos.py, com uma fonte TrueType montada à mão."""
import hashlib
import io
import json
import os
import struct
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdf_glifos  # noqa: E402

try:
    import pypdf
except ImportError:
    pypdf = None

SIMPLES = [struct.pack(">h", 1) + bytes([k]) * 12 for k in range(1, 5)]  # quatro contornos quaisquer


def fonte(glifos, longo=True):
    glyf, pos = b"".join(glifos), [0]
    for g in glifos:
        pos.append(pos[-1] + len(g))
    loca = struct.pack(f">{len(pos)}I", *pos) if longo else struct.pack(f">{len(pos)}H", *[p // 2 for p in pos])
    tabelas = {b"glyf": glyf, b"head": bytes(50) + struct.pack(">h", int(longo)) + bytes(2), b"loca": loca}
    saida, dados = b"\x00\x01\x00\x00" + struct.pack(">HHHH", len(tabelas), 0, 0, 0), b""
    for nome, t in tabelas.items():
        saida += struct.pack(">4sIII", nome, 0, 12 + 16 * len(tabelas) + len(dados), len(t))
        dados += t
    return saida + dados


def sha(dados):
    return hashlib.sha1(dados).hexdigest()


class Glifos(unittest.TestCase):
    def test_nome_da_fonte(self):
        for nome in ("/BRFMCU+CumberlandAMT-Bold-Identity-H", "RXIMFU+CumberlandAMT-Bold-Identity-H-Identity-H", "CumberlandAMT-Bold"):
            self.assertEqual(pdf_glifos.nome_da_fonte(nome), "CumberlandAMT-Bold")

    def test_contornos_nos_dois_formatos_de_loca(self):
        for longo in (True, False):
            self.assertEqual(pdf_glifos.contornos(fonte([SIMPLES[0], b"", SIMPLES[1]], longo)), [SIMPLES[0], b"", SIMPLES[1]])

    def test_composto_traz_o_contorno_do_componente_e_nao_o_numero_dele(self):
        composto = lambda gid: struct.pack(">hhhhhHHbb", -1, 0, 0, 0, 0, 0x2, gid, 5, 6)  # noqa: E731
        a = pdf_glifos.contornos(fonte([SIMPLES[0], SIMPLES[1], composto(1)]))[2]
        b = pdf_glifos.contornos(fonte([SIMPLES[0], SIMPLES[2], SIMPLES[1], composto(2)]))[3]
        self.assertEqual(a, b)
        self.assertIn(SIMPLES[1], a)
        with self.assertRaises(ValueError):
            pdf_glifos.contornos(fonte([SIMPLES[0], composto(1)]))

    def test_tounicode_ida_e_volta(self):
        mapa = {g: chr(0x41 + g % 26) for g in range(3, 250)}
        self.assertEqual(pdf_glifos.ler_tounicode(pdf_glifos.escrever_tounicode(mapa)), mapa)
        cmap = b"1 beginbfchar <0003> <0020> endbfchar 2 beginbfrange <0024> <0026> <0041> <0030> <0031> [<00E7> <00660069>] endbfrange"
        self.assertEqual(pdf_glifos.ler_tounicode(cmap), {3: " ", 0x24: "A", 0x25: "B", 0x26: "C", 0x30: "ç", 0x31: "fi"})

    def test_mapa_do_pdf_pelo_contorno_e_recusa_do_desconhecido(self):
        conhecidos = {sha(SIMPLES[1]): "A", sha(SIMPLES[2]): "ç", "vazio:3": " "}
        embutida = fonte([SIMPLES[0], b"", SIMPLES[2], b"", SIMPLES[1]])  # o glifo 0, de caractere ausente, não conta
        self.assertEqual(pdf_glifos.mapa_do_pdf(embutida, conhecidos), {2: "ç", 3: " ", 4: "A"})
        with self.assertRaisesRegex(ValueError, "contorno desconhecido"):
            pdf_glifos.mapa_do_pdf(fonte([SIMPLES[0], SIMPLES[3]]), conhecidos)

    def test_sem_mapa_le_o_pdffonts(self):
        saida = ("name  type  encoding  emb sub uni object ID\n----\n"
                 "BRFMCU+CumberlandAMT-Identity-H      CID TrueType      Identity-H       yes yes no     208  0\n"
                 "RXIMFU+CumberlandAMT-Bold-Identity-H CID TrueType      Identity-H       yes yes yes    212  0\n"
                 "ABCDEF+Outra                         CID TrueType      Identity-H       yes yes no      17  0\n")
        with mock.patch.object(pdf_glifos.subprocess, "run", return_value=mock.Mock(stdout=saida.encode())):
            self.assertEqual(pdf_glifos.sem_mapa(b"%PDF"), {"CumberlandAMT"})
            with mock.patch.object(pdf_glifos, "FONTES", set()):
                self.assertEqual(pdf_glifos.completar_mapa(b"%PDF"), (b"%PDF", []))

    def test_mapa_gravado(self):
        with open(pdf_glifos.ARQUIVO, encoding="utf-8") as f:
            mapa = json.load(f)
        self.assertEqual(set(mapa), pdf_glifos.FONTES)
        letras = set(mapa["CumberlandAMT"].values())
        self.assertLessEqual(set("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzÇÃÕÁÉÍÓÚçãõáéíóúº§.,-/ "), letras)

    @unittest.skipUnless(pypdf, "pypdf não instalado")
    def test_completa_e_aprende_em_pdf(self):
        from pypdf.generic import ArrayObject, DictionaryObject, NameObject, NumberObject, StreamObject

        def pdf(com_mapa):
            w = pypdf.PdfWriter()
            pagina, programa = w.add_blank_page(100, 100), StreamObject()
            programa.set_data(fonte([SIMPLES[0], b"", SIMPLES[1]]))
            descritor = w._add_object(DictionaryObject({NameObject("/FontFile2"): w._add_object(programa)}))
            descendente = w._add_object(DictionaryObject({NameObject("/FontDescriptor"): descritor, NameObject("/CIDToGIDMap"): NameObject("/Identity")}))
            composta = DictionaryObject({
                NameObject("/Subtype"): NameObject("/Type0"), NameObject("/BaseFont"): NameObject("/ABCDEF+CumberlandAMT-Identity-H"),
                NameObject("/Encoding"): NameObject("/Identity-H"), NameObject("/DescendantFonts"): ArrayObject([descendente])})
            if com_mapa:
                fluxo = StreamObject()
                fluxo.set_data(pdf_glifos.escrever_tounicode({1: " ", 2: "A"}))
                composta[NameObject("/ToUnicode")] = w._add_object(fluxo)
            pagina[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/F1"): w._add_object(composta)}),
                                                                 NameObject("/Versao"): NumberObject(1)})
            saida = io.BytesIO()
            w.write(saida)
            return saida.getvalue()

        mapa, usados = pdf_glifos.aprender([pdf(True), pdf(False)])
        self.assertEqual((mapa, usados), ({"CumberlandAMT": {sha(SIMPLES[1]): "A", "vazio:1": " "}}, 1))
        with mock.patch.object(pdf_glifos, "sem_mapa", return_value={"CumberlandAMT"}), \
                mock.patch.object(pdf_glifos.json, "load", return_value=mapa):
            completo, fontes = pdf_glifos.completar_mapa(pdf(False))
        self.assertEqual(fontes, ["CumberlandAMT"])
        (_, composta, _), = pdf_glifos.fontes_compostas(pypdf.PdfReader(io.BytesIO(completo)))
        self.assertEqual(pdf_glifos.ler_tounicode(composta["/ToUnicode"].get_object().get_data()), {1: " ", 2: "A"})


if __name__ == "__main__":
    unittest.main()
