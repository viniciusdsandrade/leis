"""Gera o léxico-base da trava de legibilidade do OCR do baixar_organicas_sapl.py.

São as palavras (de três letras ou mais, em minúsculas, como as conta o PALAVRA do coletor) presentes em três ou mais
de 10.000 atos municipais publicados sem OCR, sorteados com a semente 7 entre os Markdown de `municipais/` na HEAD. O
coletor junta este léxico ao do próprio município quando o município tem menos de 300 atos sem OCR no acervo: com o
léxico só do município, João Pessoa (2 atos) reteria todo texto que viesse de OCR.

Com 10.000 atos, 82 dos 860 textos municipais com OCR publicados em 7/12/2026 ficam abaixo dos 85% só com este léxico
(com 3.000, 149; com 30.000, 45). Os escaneados ilegíveis da amostra de decretos de Sergipe ficam abaixo nos três: o
léxico maior deixa passar mais ruído de OCR.

Lê os arquivos pelo Git (ls-tree e cat-file), não pelo disco, para dar o mesmo resultado num checkout esparso.

    python3 -I scripts/gerar_lexico_municipal.py
"""
import json
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar_organicas_sapl import AVISO_OCR_INICIO, LEXICO_BASE, PALAVRA  # noqa: E402

RAIZ_REPO = Path(__file__).resolve().parent.parent
ATOS = 10000
SEMENTE = 7
MINIMO_DE_ATOS_POR_PALAVRA = 3


def markdown_municipais():
    nomes = subprocess.check_output(["git", "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", "municipais"],
                                    cwd=RAIZ_REPO).decode().split("\0")
    return sorted(n for n in nomes if n.endswith(".md") and not any(p.startswith(("_", ".")) for p in Path(n).parts))


def ler(nomes):
    """Os corpos dos arquivos, na ordem pedida, pelo git cat-file --batch."""
    processo = subprocess.Popen(["git", "cat-file", "--batch"], cwd=RAIZ_REPO, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE)
    try:
        for nome in nomes:
            processo.stdin.write(f"HEAD:{nome}\n".encode())
            processo.stdin.flush()
            cab = processo.stdout.readline().split()
            if len(cab) != 3 or cab[1] != b"blob":
                raise RuntimeError(f"objeto Git indisponível: {nome}")
            bruto = processo.stdout.read(int(cab[2]))
            processo.stdout.read(1)
            yield bruto.decode("utf-8")
    finally:
        processo.stdin.close()
        processo.stdout.close()
        processo.wait()


def gerar(nomes, atos=ATOS, semente=SEMENTE):
    nomes = list(nomes)
    random.Random(semente).shuffle(nomes)
    docs, usados = {}, 0
    for texto in ler(nomes):
        corpo = texto.split("\n---\n", 1)[-1]
        if AVISO_OCR_INICIO in corpo:
            continue
        for w in set(PALAVRA.findall(corpo.lower())):
            docs[w] = docs.get(w, 0) + 1
        usados += 1
        if usados >= atos:
            break
    return sorted(w for w, n in docs.items() if n >= MINIMO_DE_ATOS_POR_PALAVRA), usados


def main():
    lexico, usados = gerar(markdown_municipais())
    LEXICO_BASE.write_text(json.dumps(lexico, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"{len(lexico)} palavras de {usados} atos sem OCR em {LEXICO_BASE.relative_to(RAIZ_REPO)}")


if __name__ == "__main__":
    main()
