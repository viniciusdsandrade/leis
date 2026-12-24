"""Prepara a página escaneada de duas colunas para o OCR.

O Vision funde a linha recuada com a de baixo quando a página está torta ou a entrelinha é curta ("janeiro de 201GABINETE DO PREFEITO"), e
troca letras no preto e branco puro do escâner. Aqui a página é endireitada e partida na calha entre as colunas, o quadro que ocupa a
largura toda fica inteiro, as linhas de texto são afastadas umas das outras e o traço é suavizado. Só com o numpy: a página vem do
`pdftoppm` e sai em PNG."""
import struct
import subprocess
import zlib

import numpy as np

TINTA = 140  # o cinza abaixo do qual o ponto é tinta


def pagina(pdf, n, dpi=300):
    """A página `n` do PDF, em tons de cinza."""
    dados = subprocess.run(["pdftoppm", "-gray", "-r", str(dpi), "-f", str(n), "-l", str(n), pdf], capture_output=True, check=True).stdout
    _, medidas, _, pontos = dados.split(b"\n", 3)
    largura, altura = map(int, medidas.split())
    return np.frombuffer(pontos, np.uint8)[:largura * altura].reshape(altura, largura)


def girar(a, graus):
    """A imagem girada `graus`, para ângulos pequenos: cada bloco de colunas sobe ou desce, e cada bloco de linhas anda para o lado."""
    if abs(graus) < 0.04:
        return a
    t = np.tan(np.radians(graus))
    for sinal in (1, -1):  # primeiro as colunas, depois as linhas, que são as colunas da transposta
        altura, largura = a.shape
        passos = np.round((np.arange(largura) - largura / 2) * t * sinal).astype(int)
        b = np.full_like(a, 255)
        cortes = [0, *(np.flatnonzero(np.diff(passos)) + 1).tolist(), largura]
        for x0, x1 in zip(cortes, cortes[1:]):
            k = max(-altura, min(altura, int(passos[x0])))
            b[max(0, -k):altura - max(0, k), x0:x1] = a[max(0, k):altura + min(0, k), x0:x1]
        a = b.T
    return np.ascontiguousarray(a)


def angulo(a):
    """Quantos graus girar para as linhas de texto ficarem na horizontal: o ângulo em que a tinta mais se junta em faixas."""
    passo_do_ponto = max(2, a.shape[1] // 900)  # na resolução alta, menos pontos dão o mesmo ângulo
    q = a[::passo_do_ponto, ::passo_do_ponto] < TINTA
    y, x = np.nonzero(q)
    if len(y) < 200:
        return 0.0
    altura, x = q.shape[0], x - q.shape[1] / 2
    melhor = (0.0, 0.0)
    for passo, alcance in ((0.2, 1.6), (0.05, 0.2)):
        centro = melhor[1]
        for g in np.arange(centro - alcance, centro + alcance + 1e-9, passo):
            faixas = np.bincount(np.clip(np.round(y - x * np.tan(np.radians(g))).astype(int) + 60, 0, altura + 119), minlength=altura + 120)
            nitidez = float((np.diff(faixas.astype(float)) ** 2).sum())
            if nitidez > melhor[0]:
                melhor = (nitidez, float(g))
    return melhor[1]


def entrelinhas(a, dpi=300):
    """As alturas em que cortar a coluna: os vales de tinta entre duas linhas de texto."""
    e = dpi / 300
    faixas = np.convolve((a < TINTA).sum(1).astype(float), np.ones(5) / 5, "same")
    raio, vizinha, cortes = round(12 * e), round(34 * e), []
    for y in range(raio + 2, len(faixas) - raio - 2):
        if faixas[y] == faixas[y - raio:y + raio + 1].min() and (not cortes or y - cortes[-1] > 16 * e):
            pico = min(faixas[max(0, y - vizinha):y].max(), faixas[y:y + vizinha].max())
            if pico > 12 * e and faixas[y] < 0.35 * pico:
                cortes.append(y)
    return cortes


def espacada(a, dpi=300):
    """A coluna com mais branco entre as linhas de texto."""
    vao, partes, antes = np.full((round(22 * dpi / 300), a.shape[1]), 255, np.uint8), [], 0
    for y in entrelinhas(a, dpi):
        partes += [a[antes:y], vao]
        antes = y
    return np.vstack(partes + [a[antes:]])


def suave(a, vezes):
    """A imagem com cada ponto na média dos vizinhos, `vezes` vezes: o traço de um bit só ganha meio-tom, e o OCR erra menos."""
    b = np.pad(a, 1, constant_values=255).astype(np.float32)
    for _ in range(vezes):
        b[1:-1, 1:-1] = (b[1:-1, 1:-1] + b[:-2, 1:-1] + b[2:, 1:-1] + b[1:-1, :-2] + b[1:-1, 2:]) / 5
    return b[1:-1, 1:-1].astype(np.uint8)


def trechos(mascara):
    """[(começo, fim)] dos trechos seguidos de True."""
    muda = np.flatnonzero(np.diff(np.concatenate([[False], mascara, [False]]).astype(np.int8)))
    return list(zip(muda[::2].tolist(), muda[1::2].tolist()))


def abaixo_do_timbre(a):
    """A altura em que o texto começa: abaixo do fio que fecha o cabeçalho ou, na página que abre uma seção, do fio embaixo do nome dela
    ("ATOS DO PODER EXECUTIVO"). Mais de dois fios no alto são de uma tabela."""
    altura = a.shape[0]
    fios = trechos((a[:int(altura * 0.2)] < TINTA).mean(1) > 0.55)
    if not fios:
        return int(altura * 0.1)
    abre_secao = len(fios) == 2 and 0.05 * altura < fios[1][0] - fios[0][0] < 0.11 * altura
    return fios[1 if abre_secao else 0][1] + 8


def calha(corpo):
    """O meio da faixa branca entre as duas colunas, procurado perto do meio da folha: na página par a margem da esquerda é maior.
    Ganha a posição que fica em branco no maior número de janelas da página; na tabela, os fios riscam todas."""
    altura, largura = corpo.shape
    a, b, meia, janela = int(largura * 0.42), int(largura * 0.58), max(2, int(largura * 0.006)), max(1, altura // 28)
    tinta, brancas = corpo < TINTA, np.zeros(b - a, int)
    for y in range(0, altura - janela + 1, janela):
        if tinta[y:y + janela].sum() > 0.002 * janela * largura:
            na_faixa = np.convolve(tinta[y:y + janela, a - meia:b + meia].sum(0), np.ones(2 * meia + 1), "valid")[:b - a]
            brancas += na_faixa <= 6
    if not brancas.max():
        return largura // 2
    inicio, fim = max(trechos(brancas >= brancas.max() - 1), key=lambda t: t[1] - t[0])
    return a + (inicio + fim) // 2


def de_fora_a_fora(corpo, x):
    """[(começo, fim)] das faixas em que o texto ou o quadro atravessa a calha `x`: título, tabela ou anexo da largura da página."""
    altura, largura = corpo.shape
    tinta, meia = corpo < TINTA, max(2, int(largura * 0.006))
    faixa = tinta[:, x - 2 * meia:x + 2 * meia + 1]
    # um cisco na calha não conta: a linha que atravessa cobre boa parte dela
    cruzam = [(a, b) for a, b in trechos(tinta[:, x - meia:x + meia + 1].any(1)) if faixa[a:b].any(0).mean() >= 0.4]
    juntas = []
    for a, b in cruzam:
        if juntas and a - juntas[-1][1] < 0.07 * altura:
            juntas[-1][1] = b
        else:
            juntas.append([a, b])
    vazias = tinta.sum(1) < 0.003 * largura
    for z in juntas:  # até a linha em branco mais próxima; um cisco não a ocupa
        while z[0] > 0 and not vazias[z[0]]:
            z[0] -= 1
        while z[1] < altura - 1 and not vazias[z[1]]:
            z[1] += 1
    return [tuple(z) for z in juntas]


def medir(a):
    """As medidas da página, em frações dela: o começo do texto, o ângulo, a calha e as faixas de fora a fora."""
    altura = a.shape[0]
    topo = abaixo_do_timbre(a)
    corpo = a[topo:]
    graus = angulo(corpo)
    corpo = girar(corpo, graus)
    x = calha(corpo)
    return {"topo": topo / altura, "graus": graus, "calha": x / a.shape[1],
            "inteiras": [[p / len(corpo), q / len(corpo)] for p, q in de_fora_a_fora(corpo, x)]}


def recortar(a, medidas):
    """[(nome, imagem)] das peças da página na ordem da leitura: a coluna esquerda e a direita entre duas faixas de fora a fora."""
    altura, largura = a.shape
    corpo = girar(a[round(medidas["topo"] * altura):], medidas["graus"])
    x, n, antes, pecas = round(medidas["calha"] * largura), len(corpo), 0, []
    for p, q in [(round(p * n), round(q * n)) for p, q in medidas["inteiras"]] + [(n, n)]:
        if p - antes > 0.012 * altura:
            pecas += [("esquerda", corpo[antes:p, :x]), ("direita", corpo[antes:p, x:])]
        if q > p:
            pecas.append(("inteira", corpo[p:q]))
        antes = q
    return pecas


def preparar(peca, dpi, vezes):
    """A peça endireitada, com as linhas afastadas e o traço suave."""
    return suave(espacada(girar(peca, angulo(peca)), dpi), vezes)


def png(a):
    """Os bytes do PNG da imagem em tons de cinza."""
    def bloco(tipo, dados):
        return struct.pack(">I", len(dados)) + tipo + dados + struct.pack(">I", zlib.crc32(tipo + dados))
    altura, largura = a.shape
    linhas = np.hstack([np.zeros((altura, 1), np.uint8), a]).tobytes()
    return (b"\x89PNG\r\n\x1a\n" + bloco(b"IHDR", struct.pack(">IIBBBBB", largura, altura, 8, 0, 0, 0, 0))
            + bloco(b"IDAT", zlib.compress(linhas, 1)) + bloco(b"IEND", b""))
