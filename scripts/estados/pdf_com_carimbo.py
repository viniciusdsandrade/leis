"""Camada textual do PDF assinado digitalmente, sem o carimbo da margem nem o rodapé da autenticação.

O sistema da Assembleia do Espírito Santo imprime, desde 2023, o nome e o CPF de cada signatário na vertical, junto à margem
direita, e, por cima do rodapé da página, o endereço em que se confere a assinatura. O `pdftotext -layout` mistura os dois com
as linhas do ato; por isso a página é lida recortada à esquerda do carimbo e acima do rodapé. O que o recorte tira tem de ser
só o carimbo, a autenticação e o rodapé da página: havendo qualquer outra palavra, ou se faltar no texto lido alguma letra do
resto da página, nada se lê (ValueError).
"""
import collections
import html as htmllib
import os
import re
import shutil
import subprocess
import tempfile

from pdf_texto_fiel import ILEGIVEL, formatar_camada_textual

PAGINA = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', re.S)
PALAVRA = re.compile(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>')
DO_CARIMBO = re.compile(r"Assinado|digitalmente|por|Data:|\d\d/\d\d/\d{4}|\d\d:\d\d:\d\d|[A-ZÀ-Ú'.-]+(?::\d{11,14})?|:?\d{11,14}")
AUTENTICACAO = "Autenticar documento em com o identificador Documento assinado digitalmente conforme "
FUNDAMENTOS = ("MP n° 2.200-2/2001, que institui a Infra-estrutura de Chaves Públicas Brasileira - ICP-Brasil.",
               "MP n° 2.200-2/2001, que institui a infraestrutura de Chaves Públicas Brasileira - ICP-Brasil.",
               "MP n° 2.200-2/2001, que institui a Infra-estrutura de Chaves Públicas Brasileira - ICP - Brasil.",
               "art. 4º, II da Lei 14.063/2020.")
ENDERECO = re.compile(r"https?://www3\.al\.es\.gov\.br/autenticidade|[0-9A-F]{20,},")
DO_RODAPE = re.compile(r"DECRETO|LEGISLATIVO|RESOLUÇÃO|LEI|N[º°.]+|(?:PDL|PR|PL)?[\d.]+/\d{2,4}|PDL|PR|PL|Página|de|\d{1,3}")
NOTA = (" O carimbo da assinatura digital, na margem, e o rodapé com o endereço da autenticação não fazem parte do ato e ficaram "
        "de fora.")


def pdftotext(*argumentos):
    r = subprocess.run([shutil.which("pdftotext") or "/opt/homebrew/bin/pdftotext", "-q", *argumentos, "-"], capture_output=True, timeout=120)
    if r.returncode:
        raise ValueError("pdftotext falhou: " + r.stderr.decode("utf-8", "replace")[:200])
    return r.stdout.decode("utf-8", "strict")


def letras(palavras):
    return collections.Counter("".join("".join(palavras).split()))


def recorte(largura, altura, palavras):
    """((x, y) do canto inferior direito da área do ato, palavras que ficam nela) de uma página.

    palavras: [(x0, y0, x1, y1, texto)]."""
    x, y = largura + 1, altura + 1
    # vertical: mais alta que larga, depois de 85% da largura
    verticais = [p for p in palavras if p[0] > largura * 0.85 and len(p[4]) > 1 and (p[3] - p[1]) > 1.5 * (p[2] - p[0])]
    if verticais:
        x = min(p[0] for p in verticais) - 1
        faixa = [p for p in palavras if p[2] > x]
        if any(p[0] < x for p in faixa):
            raise ValueError("palavra do ato na faixa do carimbo")
        fora = [p[4] for p in faixa if not DO_CARIMBO.fullmatch(p[4])]
        if fora or not any(p[4] == "Assinado" for p in faixa):
            raise ValueError(f"texto na margem que não é carimbo: {' '.join(fora)[:60]}")
    restantes = [p for p in palavras if p[2] <= x]
    autenticar = [p for p in restantes if p[4] == "Autenticar"]
    if autenticar:
        y = min(p[1] for p in autenticar) - 1
        while True:  # a linha de rodapé da página fica por baixo da autenticação: sobe até não cortar palavra nenhuma
            cortadas = [p for p in restantes if p[3] > y > p[1]]
            if not cortadas:
                break
            y = min(p[1] for p in cortadas) - 1
        zona = [p[4] for p in restantes if p[1] > y]
        sobra = collections.Counter(w for w in zona if not ENDERECO.fullmatch(w))
        esperados = [collections.Counter((AUTENTICACAO + f).split()) for f in FUNDAMENTOS]
        if not any(not (e - sobra) and all(DO_RODAPE.fullmatch(w) for w in sobra - e) for e in esperados):
            raise ValueError("rodapé com texto que não é da autenticação")
    return (x, y), [p[4] for p in restantes if p[1] <= y]


def texto_sem_carimbo(bruto):
    """(transcrição em Markdown, texto puro) da camada textual do PDF, sem carimbo nem rodapé de autenticação."""
    if not bruto.startswith(b"%PDF"):
        raise ValueError("fonte não é PDF")
    textos, houve = [], False
    with tempfile.TemporaryDirectory() as pasta:
        caminho = os.path.join(pasta, "fonte.pdf")
        with open(caminho, "wb") as f:
            f.write(bruto)
        for n, (largura, altura, miolo) in enumerate(PAGINA.findall(pdftotext("-bbox", caminho)), 1):
            palavras = [(float(a), float(b), float(c), float(d), htmllib.unescape(w)) for a, b, c, d, w in PALAVRA.findall(miolo)]
            (x, y), ficam = recorte(float(largura), float(altura), palavras)
            houve = houve or len(ficam) < len(palavras)
            texto = pdftotext("-layout", "-enc", "UTF-8", "-f", str(n), "-l", str(n), "-x", "0", "-y", "0", "-W", str(int(x)), "-H", str(int(y)), caminho)
            if letras([texto]) != letras(ficam):
                raise ValueError("o recorte do carimbo perde texto do ato")
            textos.append(texto.rstrip("\f"))
    texto = "\f".join(textos)
    if ILEGIVEL.search(texto):
        raise ValueError("camada textual sem mapa de caracteres")
    if len(re.sub(r"\W", "", texto)) < 80:
        raise ValueError("camada textual insuficiente; exige avaliação visual/OCR")
    md = formatar_camada_textual(texto)
    return (md.replace("exigem consulta ao PDF oficial.", "exigem consulta ao PDF oficial." + NOTA, 1) if houve else md), texto
