#!/usr/bin/env python3
"""Tira do texto das normas o rodapé que o portal da fonte põe na página ou em cada folha do PDF.

A página de leis da Bahia termina com o endereço e o horário da Casa Civil. O PDF da Assembleia gaúcha traz "http://www.al.rs.gov.br/legis 3" no pé de
cada folha, muitas vezes no meio de uma frase, e "FIM DO DOCUMENTO" na última. O da Assembleia de Mato Grosso traz "Redação Original Página 1 de 1
Horário de compilação: 12/03/2025 20:31". Nada disso é da norma. O carimbo de Mato Grosso diz ainda se o texto é o publicado ou o compilado, e isso
vai para `versao_texto`, que o site mostra na ficha da norma.

    git -c core.quotepath=off ls-files 'estaduais/RS/*.md' | python3 -I scripts/rodape_do_portal.py [--versoes carimbos.json] [--gravar]

O coletor já passa por aqui (comum.gravar). `--versoes` é um JSON {caminho: carimbo} para as normas de Mato Grosso cujo texto já perdeu o carimbo.
"""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hifen_de_linha import unir

BAHIA = re.compile(r"(?:\s*\*\*| — )Casa Civil \| Estado da Bahia(?:\*\*)?\n\n3ª Avenida, nº 390, Centro Administrativo da Bahia[^\n]*\n[\s\S]{0,400}?"
                   r"Todo o conteúdo desse site está publicado sob a licença\s+Creative Commons Atribuição-SemDerivações 3\.0 Brasil\.\s*\Z")
BAHIA_HTML = re.compile(r'\s*(?:&lt;|<)div class="field\s*\Z')
LEGIS = re.compile(r"http://www\.al\.rs\.gov\.br/legis(?:comp)?(?:[ \t]*(\d{1,4})(?![\d.,/:]))?")
FIM_DO_DOCUMENTO = re.compile(r"\s*\bFIM DO DOCUMENTO\.?(?=\s*(?:Legislação revisada pelo Gabinete de Consultoria Legislativa\.)?\s*\Z)")
ALMT = re.compile(r"Redação Original|Texto Compilado - Atualizado até a data (\d\d/\d\d/\d{4})")
ALMT_FOLHA = re.compile(r"(?:(?:Redação Original|Texto Compilado - Atualizado até a data \d\d/\d\d/\d{4}) )?P[áa]gina \d+ de \d+ Hor[áa]rio de compila[çc][ãa]o: \d\d/\d\d/\d{4} \d\d:\d\d")
ALMT_SOLTO = re.compile(r"Texto Compilado - Atualizado até a data \d\d/\d\d/\d{4}|\bRedação Original\b(?: PTJ$)?", re.M)
VERSAO_MT = "redação atual (PDF gerado pela ALMT)"
PAGINA = re.compile(r"\bPágina (\d{1,4}) de (\d{1,4})\b")
MARCA = "\0"


def _continua(anterior, bloco):
    """A frase que a folha cortou: a de cima não fechou e a de baixo começa em minúscula."""
    ultima = anterior.rsplit("\n", 1)[-1]
    return bool(re.search(r"[^\W\d_]{2}-?$|[\w%°ºª)],$", ultima) and re.match(r"[a-zà-ú]+[\s,]|[a-zà-ú]{4,}[.;:]", bloco) and not re.match(r"[#|<>`]", ultima))


def _sem_marcas(corpo):
    """Tira as marcas deixadas no lugar do rodapé. O parágrafo que era só rodapé some, e a frase que a folha cortou volta a ser uma só."""
    saida, cortou = [], False
    for bloco in corpo.split("\n\n"):
        cortou = cortou or bloco.lstrip().startswith(MARCA)
        corta = bloco.rstrip().endswith(MARCA)
        if MARCA in bloco:
            linhas = [(linha, re.sub(rf" *{MARCA} *", " ", linha).strip() if MARCA in linha else linha) for linha in bloco.split("\n")]
            bloco = "\n".join(nova for velha, nova in linhas if nova or MARCA not in velha)
            if not bloco.strip():
                cortou = True
                continue
        if cortou and saida and _continua(saida[-1].rstrip(), bloco):
            saida[-1] = unir(saida[-1].rstrip(), bloco)
        else:
            saida.append(bloco)
        cortou = corta
    return "\n\n".join(saida)


def _rio_grande(corpo):
    if "```text" in corpo:  # a transcrição que preserva a disposição das linhas diz no aviso que a paginação ficou
        return corpo
    partes, fim, vez = [], 0, 0
    for m in LEGIS.finditer(corpo):
        vez += 1
        inicio, resto = corpo.rfind("\n", 0, m.start()) + 1, corpo[m.end():].split("\n", 1)[0]
        sozinha = not corpo[inicio:m.start()].strip() and not resto.strip()
        # no meio da linha, o número só é o da folha se segue a contagem; senão pode ser do texto
        ate = m.end() if m[1] is None or sozinha or int(m[1]) in (vez, vez + 1) else m.start(1)
        partes += [corpo[fim:m.start()], MARCA]
        fim = ate
    if not partes:
        return corpo
    corpo = _sem_marcas("".join(partes) + corpo[fim:])
    return FIM_DO_DOCUMENTO.sub("", corpo).rstrip("\n") + "\n"


def _mato_grosso(corpo):
    folhas = [tuple(map(int, m.groups())) for m in PAGINA.finditer(corpo)]
    # sem o carimbo, "Página 3 de 12" só é o pé da folha se todas contam até o mesmo total e em ordem
    contadas = len(folhas) > 1 and len({total for _, total in folhas}) == 1 and all(a[0] < b[0] for a, b in zip(folhas, folhas[1:])) and folhas[-1][0] <= folhas[-1][1]
    if not ALMT_FOLHA.search(corpo) and not contadas:
        return corpo
    corpo = ALMT_SOLTO.sub(MARCA, ALMT_FOLHA.sub(MARCA, corpo))
    return _sem_marcas(PAGINA.sub(MARCA, corpo) if contadas else corpo).rstrip("\n") + "\n"


def _bahia(corpo):
    novo = BAHIA_HTML.sub("", BAHIA.sub("", corpo))
    return corpo if novo == corpo else novo.rstrip("\n") + "\n"


POR_UF = {"BA": _bahia, "MT": _mato_grosso, "RS": _rio_grande}


def limpar(uf, corpo):
    """O corpo da norma sem o rodapé do portal da UF."""
    return POR_UF[uf](corpo) if uf in POR_UF else corpo


def versao_da_almt(texto):
    """O `versao_texto` que o carimbo da Assembleia de Mato Grosso prova, ou None."""
    m = ALMT.search(texto)
    if not m:
        return None
    return f"compilada, atualizada até {m[1]} (PDF gerado pela ALMT)" if m[1] else "original (PDF gerado pela ALMT)"


def arquivo_limpo(texto, carimbo=""):
    """O arquivo .md sem o rodapé do portal, ou None, se não há o que mudar."""
    fim = texto.find("\n---\n", 4)
    uf = re.search(r'(?m)^uf: "?([A-Z]{2})', texto[:fim]) if fim > 0 else None
    if not uf or uf[1] not in POR_UF:
        return None
    cabecalho, corpo = texto[:fim], texto[fim + 5:]
    novo = limpar(uf[1], corpo)
    if uf[1] == "MT" and (versao := versao_da_almt(carimbo or (corpo if ALMT_FOLHA.search(corpo) else ""))):
        cabecalho = cabecalho.replace(f'versao_texto: "{VERSAO_MT}"', f'versao_texto: "{versao}"', 1)
    saida = cabecalho + "\n---\n" + novo
    return None if saida == texto else saida


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava; sem isso, só conta")
    ap.add_argument("--versoes", help="JSON {caminho: carimbo da ALMT}")
    args = ap.parse_args(argv)
    versoes = json.loads(Path(args.versoes).read_text(encoding="utf-8")) if args.versoes else {}
    conta, hashes = collections.Counter(), {}
    for caminho in filter(None, map(str.strip, sys.stdin)):
        if "/_" in caminho:  # as pastas de evidência e de índice guardam o que a fonte deu
            continue
        arquivo = Path(caminho)
        texto = arquivo.read_text(encoding="utf-8")
        novo = arquivo_limpo(texto, versoes.get(caminho, ""))
        if novo is None:
            continue
        conta["/".join(caminho.split("/")[:2])] += 1
        if args.gravar:
            hashes[hashlib.sha256(texto.encode()).hexdigest()] = hashlib.sha256(novo.encode()).hexdigest()
            arquivo.write_text(novo, encoding="utf-8")
    print(sum(conta.values()), "normas", dict(conta))
    if args.gravar:
        from juntar_letras import atualizar_integridade
        print(atualizar_integridade(Path("."), hashes), "registros de integralidade atualizados")


if __name__ == "__main__":
    main()
