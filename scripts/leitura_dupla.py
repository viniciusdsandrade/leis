"""Junta as duas leituras que o Vision faz da mesma página (ocr.swift --dupla).

O leitor de linhas (VNRecognizeTextRequest) às vezes não vê um pedaço da página limpa e não avisa: na Lei 2.069/2026 de João
Pessoa, "Art. 4º Será" está impresso e não foi lido. O leitor de documentos (RecognizeDocumentsRequest, do macOS 26) erra em outros
lugares. `fundir` alinha as linhas dos dois: o que um só leu entra, e a palavra em que discordam fica a que o vocabulário do acervo
conhece. `s`, as manchas com a forma de linha de texto que nenhum dos dois leu, diz o que ainda pode faltar."""
import difflib
import re
from collections import Counter
import unicodedata

from leiaute_ocr import CALHA, ROTULO, Caixa

PALAVRA = re.compile(r"[^\W\d_]+")
FECHO = re.compile(r"^\W*(?:gabinete|pa[çc]o|sala das sess)", re.I)
NOME = re.compile(r"[A-ZÀ-Ü][A-ZÀ-Ü.' -]{7,}")


def chave(pedaco):
    limpo = unicodedata.normalize("NFD", pedaco.lower())
    return re.sub(r"[^a-z0-9§]", "", "".join(c for c in limpo if not unicodedata.combining(c)).replace("º", "").replace("°", ""))


def conhecida(pedaco, vocabulario):
    """O pedaço é só de palavras do vocabulário, ou é número?"""
    palavras = PALAVRA.findall(pedaco.lower())
    if re.search(r"\d", pedaco):
        return all(p in "oaºª" for p in palavras)
    return bool(palavras) and all(p in vocabulario for p in palavras)


def _caixas(linhas):
    """As linhas do leitor em Caixa; a altura da letra vem zerada no texto em pé."""
    return [Caixa(x, y, largura, altura, 1.0, inclinacao, letra or altura, texto)
            for x, y, largura, altura, inclinacao, letra, texto in linhas or () if texto.strip() and largura > 0]


def de_pe(pagina):
    """A página escaneada de cabeça para baixo, com as posições viradas. O Vision lê as letras do mesmo jeito, mas nela a borda de cima da linha
    fica embaixo da outra, e os artigos sairiam do último para o primeiro."""
    linhas = [linha for leitor in "td" for linha in (pagina or {}).get(leitor) or () if linha[2] > linha[3] and len(linha[6]) > 5]
    if sum(linha[5] < 0 for linha in linhas) * 2 <= len(linhas):
        return pagina
    return {**pagina, **{k: [[1 - x - largura, 1 - y - altura, largura, altura, *(-a for a in resto[:2]), *resto[2:]]
                             for x, y, largura, altura, *resto in pagina[k]] for k in "tdsr" if pagina.get(k)}}


# o carimbo que a Casa Civil da Paraíba põe ao lado do brasão: "Certifico, para os devidos fins que esta LEI foi publicada no DOE. Nesta Data,
# 02/12/2026. Vera Lúcia Sá. Gerência Executiva de Registro de Atos e Legislação da Casa Civil do Governador"
CERTIDAO = re.compile(r"(?i)certifico, p.ra os |\bfoi publicad[ao] n[oa] ?D|executiva de registro|\bda casa civil d[oe] gov")


def sem_certidao(pagina):
    """A primeira página sem o carimbo de publicação do canto de cima, à direita. As duas frases dele provam que é o carimbo e dizem até onde vai: a
    epígrafe, que às vezes começa na altura em que ele termina, fica."""
    def do_carimbo(linhas):
        return [linha for linha in linhas or () if linha[0] > 0.5 and linha[1] < 0.3 and CERTIDAO.search(linha[6])]
    marcas = {leitor: do_carimbo((pagina or {}).get(leitor)) for leitor in "td"}
    if max(map(len, marcas.values())) < 2:
        return pagina
    achadas = [linha for linhas in marcas.values() for linha in linhas]
    esquerda, fim = min(linha[0] for linha in achadas) - 0.08, max(linha[1] + linha[3] for linha in achadas)
    return {**pagina, **{k: [linha for linha in pagina[k] if linha[0] < esquerda or linha[1] + linha[3] / 2 > fim] for k in "tdsr" if pagina.get(k)}}


ROTULO_DE_ARTIGO = re.compile(r"\W{0,2}Art(?:igo|\.)?\s*(\d+)", re.I)


def em_ordem(paginas):
    """As páginas na ordem da lei. A folha solta passada no escâner de trás para frente vira um PDF que começa pela última página: os artigos sobem
    dentro de cada página e descem de uma para a outra, sem buraco."""
    faixas = []
    for pagina in paginas:
        numeros = [int(m[1]) for m in (ROTULO_DE_ARTIGO.match(linha[6]) for linha in sorted((pagina or {}).get("t") or (), key=lambda a: a[1])) if m]
        if numeros:
            faixas.append((numeros[0], numeros[-1]))
    ao_contrario = (len(faixas) > 1 and faixas[-1][0] <= 3 and all(primeiro <= ultimo for primeiro, ultimo in faixas)
                    and all(1 <= antes[0] - depois[1] <= 3 for antes, depois in zip(faixas, faixas[1:])))
    return paginas[::-1] if ao_contrario else paginas


def _pedacos(caixa, dono):
    """[(x0, x1, texto, dono)] das palavras da caixa, com o lugar estimado pelo número de letras."""
    saida, passo = [], caixa.largura / max(1, len(caixa.texto))
    for m in re.finditer(r"\S+", caixa.texto):
        saida.append((caixa.x + m.start() * passo, caixa.x + m.end() * passo, m.group(), dono))
    return saida


def _mesma_linha(a, b):
    """Os meios se encontram, na altura em que as duas caixas se sobrepõem (a linha pode estar torta)?"""
    x = (max(a.x, b.x) + min(a.x1, b.x1)) / 2
    ya = a.meio + a.inclinacao * ((x - a.x) / a.largura - 0.5)
    yb = b.meio + b.inclinacao * ((x - b.x) / b.largura - 0.5)
    return abs(ya - yb) < 0.5 * min(a.letra, b.letra)


def _mais_provavel(t, d):
    """Entre as duas leituras do mesmo sinal, a que tem cara de rótulo: "1º" e não "I°", "§ 2º" e não "82º", "05" e não "O5"."""
    for certo, errado in ((r"\W*\d+[º°]\W*", r"\W*[\dIlOST|]+[º°\"'*]?\W*"), (r"\W*§\s?\d+[º°]?\W*", r"\W*[8S5$]\s?\d+[º°]?\W*"),
                          (r"\W*\d+\W*", r"\W*(?=[\dIlOS]*[\dOS][\dIlOS]*)(?=.*\d|.*O[\dS])[\dIlOS]{2,}\W*"), (r"\W*[IVX]+\W*", r"\W*(?=.*[l1])[IVXl1]{2,}\W*")):
        for um, outro in ((t, d), (d, t)):
            if re.fullmatch(certo, um) and re.fullmatch(errado, outro) and not re.fullmatch(certo, outro):
                return um
    return None


def _escolher(ts, ds, vocabulario):
    """(pedaços, é número em dúvida): os do leitor de linhas, salvo se só o outro conhece as palavras."""
    if len(ts) == len(ds) == 1:
        certo = _mais_provavel(ts[0][2], ds[0][2])
        if certo:
            return [(*ts[0][:2], certo, ts[0][3])], False
    bons = [sum(conhecida(p[2], vocabulario) for p in lista) / len(lista) for lista in (ts, ds)]
    letras = [sum(len(chave(p[2])) for p in lista) for lista in (ts, ds)]
    if bons[1] > bons[0] and letras[1] >= 0.7 * letras[0]:
        dono, x0, x1 = ts[0][3], ts[0][0], ts[-1][1]
        passo = (x1 - x0) / len(ds)
        return [(x0 + i * passo, x0 + (i + 1) * passo, p[2], dono) for i, p in enumerate(ds)], False
    digitos = [re.sub(r"\D", "", "".join(p[2] for p in lista)) for lista in (ts, ds)]
    return ts, digitos[0] != digitos[1]


def _juntar_linha(das_linhas, do_documento, vocabulario):
    """A linha com os pedaços dos dois leitores, em ordem; também quantos números ficaram em dúvida e quantos só um leu."""
    a = [p for i, c in enumerate(sorted(das_linhas)) for p in _pedacos(c, i)]
    b = [p for c in sorted(do_documento) for p in _pedacos(c, None)]
    saida, duvidas, novos = [], 0, 0
    iguais = difflib.SequenceMatcher(None, [chave(p[2]) or p[2] for p in a], [chave(p[2]) or p[2] for p in b], autojunk=False)
    for tipo, i0, i1, j0, j1 in iguais.get_opcodes():
        if tipo == "equal":
            for p, q in zip(a[i0:i1], b[j0:j1]):
                troca = not conhecida(p[2], vocabulario) and conhecida(q[2], vocabulario)
                saida.append((p[0], p[1], q[2] if troca else p[2], p[3]))
        elif tipo == "delete":  # o risco da rubrica que um só leitor tomou por letra solta: "João g Pessoa"
            saida += [p for p in a[i0:i1] if not (0 < j0 < len(b) and re.fullmatch(r"[^\W\d_aeouàáéíóúAEOÀÁÉÓ]|[{}|\\~^]", p[2]))]
        elif tipo == "replace":
            escolhidos, duvida = _escolher(a[i0:i1], b[j0:j1], vocabulario)
            saida += escolhidos
            duvidas += duvida
        else:
            entram = [p for p in b[j0:j1] if conhecida(p[2], vocabulario) or ROTULO.match(p[2] + " 1") or chave(p[2]) in ("art", "§")]
            saida += entram
            novos += len(entram)
    return saida, duvidas, novos


def _em_caixas(pedacos, das_linhas):
    """Refaz as caixas: o pedaço que só o segundo leitor viu entra na caixa vizinha, ou abre outra quando está longe dela."""
    modelos, grupos = sorted(das_linhas), []
    for p in sorted(pedacos, key=lambda p: p[0]) if any(p[3] is None for p in pedacos) else pedacos:
        g = grupos[-1] if grupos else None
        if g and (p[3] is not None and p[3] == g["dono"] or None in (p[3], g["dono"]) and p[0] - g["x1"] < CALHA):
            g["texto"].append(p[2])
            g["x1"] = max(g["x1"], p[1])
            g["dono"] = p[3] if g["dono"] is None else g["dono"]
        else:
            grupos.append({"x0": p[0], "x1": p[1], "texto": [p[2]], "dono": p[3]})
    saida = []
    for g in grupos:
        m = modelos[g["dono"] or 0]
        meio = m.meio + (m.inclinacao / m.largura) * ((g["x0"] + g["x1"]) / 2 - m.x - m.largura / 2)
        inclinacao = m.inclinacao * (g["x1"] - g["x0"]) / m.largura
        altura = m.letra + abs(inclinacao)
        saida.append(Caixa(g["x0"], meio - altura / 2, g["x1"] - g["x0"], altura, 1.0, inclinacao, m.letra, " ".join(g["texto"])))
    return saida


def _aproveitavel(texto, vocabulario):
    """A linha que só um leitor viu é texto, e não o risco de uma assinatura?"""
    pedacos = [p for p in texto.split() if chave(p)]
    bons = [p for p in pedacos if conhecida(p, vocabulario) and (len(chave(p)) > 2 or re.search(r"\d", p))]
    return bool(ROTULO.match(texto) and bons or len(bons) >= 2 and len(bons) >= 0.5 * len(pedacos) or NOME.fullmatch(texto.strip()))


def _coberta(caixa, outras):
    """A maior parte da caixa já está sob outra?"""
    x0, y0, x1, y1 = caixa.x, caixa.y, caixa.x1, caixa.y + caixa.altura
    area = sum(max(0, min(x1, o.x1) - max(x0, o.x)) * max(0, min(y1, o.y + o.altura) - max(y0, o.y)) for o in outras)
    return area > 0.4 * (x1 - x0) * (y1 - y0)


def fundir(pagina, vocabulario):
    """(caixas, relatório) da página lida pelos dois: `pagina` é o JSON do ocr.swift --dupla.

    O relatório traz `novos`, os pedaços que só o leitor de documentos viu; `duvidas`, os números em que eles discordam; e
    `sem_leitura`, as manchas [(x, y, largura, altura)] que nenhum leu."""
    em_pe = [c for c in _caixas(pagina["t"]) if c.altura > 1.5 * c.largura]
    linhas = [c for c in _caixas(pagina["t"]) if c not in em_pe]
    segundas = [c for c in _caixas(pagina["d"]) if c.altura <= 1.5 * c.largura]
    grupos, soltas = [], []
    for c in linhas:
        grupos.append(([c], []))
    for d in segundas:
        pares = [g for g in grupos if any(min(c.x1, d.x1) > max(c.x, d.x) and _mesma_linha(c, d) for c in g[0])]
        if not pares:
            soltas.append(d)
            continue
        for outro in pares[1:]:  # o segundo leitor juntou o que o primeiro partiu
            pares[0][0].extend(outro[0])
            pares[0][1].extend(outro[1])
            grupos.remove(outro)
        pares[0][1].append(d)
    saida, duvidas, novos = list(em_pe), 0, 0
    for das_linhas, do_documento in grupos:
        if not do_documento:
            saida += das_linhas
            continue
        pedacos, d, n = _juntar_linha(das_linhas, do_documento, vocabulario)
        duvidas, novos = duvidas + d, novos + n
        saida += _em_caixas(pedacos, das_linhas)
    for c in soltas + _caixas(pagina.get("r")):
        if _aproveitavel(c.texto, vocabulario) and not _coberta(c, saida):
            saida.append(c)
            novos += len(c.texto.split())
    manchas = [m for m in pagina["s"] if not _coberta(Caixa(*m, 1.0, 0, m[3], ""), saida)]
    return saida, {"novos": novos, "duvidas": duvidas, "sem_leitura": manchas}



PALAVRA = re.compile(r"[a-zà-ú]{4,}")


def acordo(paginas):
    """(palavras, fração delas que os dois leitores leram igual). Na lei de uma página a rubrica e o carimbo pesam, e a fração cai
    a 0,4 com o texto certo; no texto longo, abaixo de 0,8 a imagem é ruim (quadro miúdo, página do Semanário em duas colunas)."""
    todas = iguais = 0
    for pagina in filter(None, paginas):
        a, b = (Counter(PALAVRA.findall(" ".join(linha[6] for linha in pagina[k] or ()).lower())) for k in "td")
        todas += max(sum(a.values()), sum(b.values()))
        iguais += sum((a & b).values())
    return todas, iguais / todas if todas else 0.0


def falta_no_corpo(paginas, relatorios, menor=0.045, perto=0.055):
    """[(página, mancha)] das que têm largura de palavra e ficam entre duas linhas largas do texto, uma acima e outra abaixo: há
    texto ali que nenhum dos dois leu. O timbre, a rubrica, o nome de quem assinou e o carimbo não ficam entre linhas assim."""
    achadas = []
    for n, (relatorio, pagina) in enumerate(zip(relatorios, paginas), 1):
        largas = [c for c in pagina if c.largura > 0.45]
        for m in relatorio["sem_leitura"]:
            x, y, largura, altura = m
            meio = y + altura / 2
            acima = [c for c in largas if 0 < meio - c.meio < perto and c.x - 0.02 < x and x + largura < c.x1 + 0.02]
            abaixo = [c for c in largas if 0 < c.meio - meio < perto and c.x - 0.02 < x and x + largura < c.x1 + 0.02]
            if largura >= menor and altura < 0.03 and acima and abaixo and not any(FECHO.search(c.texto) for c in acima):
                achadas.append((n, m))
    return achadas
