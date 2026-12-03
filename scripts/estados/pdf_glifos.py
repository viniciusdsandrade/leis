"""Mapa de caracteres para o PDF que embute a fonte sem dizer que letra é cada glifo.

O pdftotext só dá as letras de uma fonte composta (Type0) que traga o mapa `ToUnicode`; sem ele, devolve o número do glifo
("$1(;2" no lugar de "ANEXO"). O relatório do orçamento do Paraná usa sempre a CumberlandAMT: em 2.775 anexos o PDF traz o
mapa dela e em 277, refeitos no PDFCreator, não traz. O contorno de cada glifo é igual, byte a byte, nos dois casos: o mapa
aprendido nos primeiros (pdf_glifos_mapa.py) dá as letras dos outros. Se um só glifo do PDF estiver fora dele, nada se lê
(ValueError).

    python3 scripts/estados/pdf_glifos.py <pasta de anexos .gz>     refaz pdf_glifos_mapa.py (exige pypdf)
"""
import collections
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
try:
    from pdf_glifos_mapa import MAPA
except ImportError:  # só na primeira vez, para gerar o arquivo
    MAPA = {}

ARQUIVO = os.path.join(AQUI, "pdf_glifos_mapa.py")
FONTES = {"CumberlandAMT", "CumberlandAMT-Bold"}
INTEIRO = {2: ">H", 4: ">I"}


def nome_da_fonte(nome):
    """"/BRFMCU+CumberlandAMT-Bold-Identity-H" -> "CumberlandAMT-Bold"."""
    return re.sub(r"(-Identity-H)+$", "", re.sub(r"^/?([A-Z]{6}\+)?", "", nome))


def contornos(fonte):
    """Contorno de cada glifo de uma fonte TrueType, pela ordem; o do glifo composto traz o contorno dos componentes."""
    tabelas = {}
    for i in range(struct.unpack(">H", fonte[4:6])[0]):
        nome, _, inicio, tamanho = struct.unpack(">4sIII", fonte[12 + 16 * i : 28 + 16 * i])
        tabelas[nome] = fonte[inicio : inicio + tamanho]
    loca, glyf = tabelas[b"loca"], tabelas[b"glyf"]
    longo = struct.unpack(">h", tabelas[b"head"][50:52])[0]
    passo = 4 if longo else 2
    pos = [struct.unpack(INTEIRO[passo], loca[i : i + passo])[0] * (1 if longo else 2) for i in range(0, len(loca) - passo + 1, passo)]
    simples = [glyf[a:b] for a, b in zip(pos, pos[1:])]

    def inteiro(dados, nivel=0):
        if len(dados) < 10 or struct.unpack(">h", dados[:2])[0] >= 0:
            return dados
        if nivel > 5:
            raise ValueError("glifo composto em ciclo")
        saida, i = [dados[:10]], 10
        while True:
            marcas, componente = struct.unpack(">HH", dados[i : i + 4])
            i += 4
            resto = (4 if marcas & 1 else 2) + (2 if marcas & 8 else 4 if marcas & 0x40 else 8 if marcas & 0x80 else 0)
            saida.append(struct.pack(">H", marcas) + inteiro(simples[componente], nivel + 1) + dados[i : i + resto])
            i += resto
            if not marcas & 0x20:
                return b"".join(saida) + dados[i:]

    return [inteiro(d) for d in simples]


def ler_tounicode(cmap):
    """Mapa ToUnicode -> {código: caracteres}."""
    texto = cmap.decode("latin-1")
    letras = lambda h: bytes.fromhex(h.replace(" ", "")).decode("utf-16-be")  # noqa: E731
    mapa = {}
    for bloco in re.findall(r"beginbfchar(.*?)endbfchar", texto, re.S):
        for codigo, valor in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f ]+)>", bloco):
            mapa[int(codigo, 16)] = letras(valor)
    for bloco in re.findall(r"beginbfrange(.*?)endbfrange", texto, re.S):
        for de, ate, valor in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(\[.*?\]|<[0-9A-Fa-f ]+>)", bloco, re.S):
            de, ate = int(de, 16), int(ate, 16)
            if valor[0] == "[":
                mapa.update((de + k, letras(v)) for k, v in enumerate(re.findall(r"<([0-9A-Fa-f ]+)>", valor)))
            else:
                base = letras(valor[1:-1])
                mapa.update((de + k, base[:-1] + chr(ord(base[-1]) + k)) for k in range(ate - de + 1))
    return mapa


def escrever_tounicode(mapa):
    """{código: caractere} -> mapa ToUnicode, em blocos de até cem, o limite do formato."""
    linhas = [f"<{g:04X}> <{c.encode('utf-16-be').hex().upper()}>" for g, c in sorted(mapa.items())]
    blocos = "\n".join(f"{len(b)} beginbfchar\n" + "\n".join(b) + "\nendbfchar" for b in (linhas[i : i + 100] for i in range(0, len(linhas), 100)))
    return ("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CMapType 2 def\n1 begincodespacerange\n"
            f"<0000> <FFFF>\nendcodespacerange\n{blocos}\nendcmap\nCMapName currentdict /CMap defineresource pop\nend\nend").encode("ascii")


def mapa_do_pdf(fonte, conhecidos):
    """{código: caractere} dos glifos da fonte embutida, pelo contorno; ValueError se algum não é conhecido."""
    mapa = {int(k.split(":")[1]): c for k, c in conhecidos.items() if k.startswith("vazio:")}  # espaços: sem contorno
    for gid, contorno in enumerate(contornos(fonte)):
        if gid and contorno:  # o glifo 0 é o de caractere ausente
            letra = conhecidos.get(hashlib.sha1(contorno).hexdigest())
            if letra is None:
                raise ValueError("fonte sem mapa de caracteres e com glifo de contorno desconhecido")
            mapa[gid] = letra
    return mapa


def fontes_compostas(leitor):
    """(nome, dicionário da fonte, fonte TrueType embutida ou None) de cada fonte Type0 das páginas, sem repetir."""
    vistas = set()
    for pagina in leitor.pages:
        recursos = pagina.get("/Resources")
        fontes = recursos.get_object().get("/Font") if recursos else None
        for ref in (fontes.get_object().values() if fontes else ()):
            fonte = ref.get_object()
            if fonte.get("/Subtype") != "/Type0" or id(fonte) in vistas:
                continue
            vistas.add(id(fonte))
            descendente = fonte["/DescendantFonts"].get_object()[0].get_object()
            descritor = descendente.get("/FontDescriptor")
            arquivo = descritor.get_object().get("/FontFile2") if descritor else None
            direta = str(fonte.get("/Encoding")) == "/Identity-H" and str(descendente.get("/CIDToGIDMap", "/Identity")) == "/Identity"
            yield nome_da_fonte(str(fonte.get("/BaseFont"))), fonte, arquivo.get_object().get_data() if arquivo and direta else None


def sem_mapa(bruto):
    """Nomes das fontes conhecidas que o PDF embute sem mapa de caracteres, pelo pdffonts."""
    binario = shutil.which("pdffonts") or "/opt/homebrew/bin/pdffonts"
    with tempfile.NamedTemporaryFile(suffix=".pdf") as arquivo:
        arquivo.write(bruto)
        arquivo.flush()
        saida = subprocess.run([binario, arquivo.name], capture_output=True, timeout=120).stdout.decode("utf-8", "replace")
    return {nome_da_fonte(ln.split()[0]) for ln in saida.splitlines()[2:]
            if re.search(r"\bCID TrueType\s+Identity-H\s+yes\s+\w+\s+no\b", ln)} & FONTES


def completar_mapa(bruto):
    """(PDF com o mapa de caracteres que faltava, nomes das fontes completadas); o próprio PDF quando não falta mapa."""
    if not sem_mapa(bruto):
        return bruto, []
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, StreamObject

    escritor = PdfWriter(clone_from=PdfReader(io.BytesIO(bruto), strict=False))
    feitas = set()
    for nome, fonte, embutida in fontes_compostas(escritor):
        if nome in MAPA and "/ToUnicode" not in fonte and embutida:
            fluxo = StreamObject()
            fluxo.set_data(escrever_tounicode(mapa_do_pdf(embutida, MAPA[nome])))
            fonte[NameObject("/ToUnicode")] = escritor._add_object(fluxo)
            feitas.add(nome)
    saida = io.BytesIO()
    escritor.write(saida)
    return saida.getvalue(), sorted(feitas)


def aprender(pdfs):
    """{fonte: {contorno: caractere}} dos PDF que trazem o mapa; ValueError se um contorno vale mais de uma letra."""
    from pypdf import PdfReader
    from pypdf.errors import PyPdfError

    achados, usados = collections.defaultdict(lambda: collections.defaultdict(set)), 0
    for bruto in pdfs:
        try:
            fontes = list(fontes_compostas(PdfReader(io.BytesIO(bruto), strict=False)))
        except PyPdfError:
            continue
        uteis = [(n, f, e) for n, f, e in fontes if n in FONTES and "/ToUnicode" in f and e]
        usados += bool(uteis)
        for nome, fonte, embutida in uteis:
            desenhos = contornos(embutida)
            for gid, letra in ler_tounicode(fonte["/ToUnicode"].get_object().get_data()).items():
                if 0 < gid < len(desenhos):
                    chave = hashlib.sha1(desenhos[gid]).hexdigest() if desenhos[gid] else f"vazio:{gid}"
                    achados[nome][chave].add(letra)
    ambiguos = {n: {k: sorted(v) for k, v in m.items() if len(v) > 1} for n, m in achados.items()}
    if any(ambiguos.values()):
        raise ValueError(f"contorno com mais de uma letra: {ambiguos}")
    return {n: {k: v.pop() for k, v in sorted(m.items())} for n, m in sorted(achados.items())}, usados


def main():
    def pdfs(pasta):
        for nome in sorted(os.listdir(pasta)):
            with open(os.path.join(pasta, nome), "rb") as f:
                bruto = gzip.decompress(f.read())
            if b"%PDF-" in bruto[:1024]:
                yield bruto

    mapa, usados = aprender(pdfs(sys.argv[1]))
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        f.write(f'"""Caractere de cada contorno (SHA-1) das fontes de pdf_glifos.py, tirado de {usados} PDF. Gerado; não edite."""\n')
        f.write("MAPA = " + json.dumps(mapa, ensure_ascii=False, indent=4, sort_keys=True) + "\n")
    print(usados, "PDF com o mapa;", {n: len(m) for n, m in mapa.items()})


if __name__ == "__main__":
    main()
