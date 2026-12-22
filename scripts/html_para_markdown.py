#!/usr/bin/env python3
"""Passa para Markdown a norma cujo corpo é o HTML da página da fonte, com classes e estilos em cada parágrafo.

As palavras têm de ser as mesmas, na mesma ordem: a norma em que uma letra ou um algarismo muda fica como está e sai na lista. Só há uma diferença
admitida, a letra ou o número da lista (<ol>), que o navegador escreve e o HTML não traz. O endereço dos links e o texto riscado continuam.

    python3 -I scripts/html_para_markdown.py --lista caminhos.txt            # confere e conta
    python3 -I scripts/html_para_markdown.py --lista caminhos.txt --gravar
"""
import argparse
import collections
import concurrent.futures
import hashlib
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402
import juntar_letras  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
# o que vem antes do texto da fonte: o título do arquivo e os avisos do acervo
ABERTURA = re.compile(r"\n*(?:# [^\n]*\n+)?(?:>[^\n]*\n+)*")
SEM_TEXTO = re.compile(r"(?is)<!--.*?-->|<(style|script)\b.*?</\1\s*>")
ETIQUETA = re.compile(r"</?[A-Za-z][^<>]*>")
RISCADO = re.compile(r"(?i)line-through|<(?:s|strike|del)\b")
LISTA = re.compile(r"(?i)<ol\b")
MARCADOR_DE_LISTA = re.compile(r"(?m)(?:^\s*|(?<=>)\s*)(?:\d{1,3}|[a-z]{1,2}|[ivxlc]+)[.)]\s", re.I)
LINK = re.compile(r"(?is)<a\b[^>]*?\bhref=(?:\"(https?://[^\"]+)\"|'(https?://[^']+)')[^>]*>(.*?)</a>")


def palavras(texto, markdown=False):
    if markdown:
        texto = re.sub(r"\]\((?:[^()\s]|\([^()\s]*\))*(?: \"[^\"]*\")?\)", "]", texto.replace("\\", ""))
    texto = html.unescape(html.unescape(ETIQUETA.sub(" ", SEM_TEXTO.sub(" ", texto))))  # há fonte que escapa duas vezes: "&amp;#x2013;"
    return "".join(re.findall(r"[^\W_]+", texto))


def tabela_enxuta(m):
    """A tabela sem os espaços entre as etiquetas; a que só tem uma célula com texto é leiaute, e vira parágrafo."""
    t = re.sub(r"\s*(</?(?:table|tbody|thead|tr|td|th)\b[^>]*>)\s*", r"\1", m[0])
    cheias = [c for c in re.findall(r"(?s)<t[dh]\b[^>]*>(.*?)</t[dh]>", t) if re.sub(r"<[^>]+>|\s|&nbsp;|\xa0", "", c)]
    if len(cheias) != 1 or "<table" in t[6:]:
        return t
    linhas = [" ".join(re.sub(r"</?(?:p|span)\b[^>]*>", "", p).split()) for p in cheias[0].split("</p>")]
    texto = re.sub(r"</?em>", "*", re.sub(r"</?strong>", "**", "\n\n".join(p for p in linhas if p)))
    return texto if "<" not in texto else t


def converter(corpo):
    """(Markdown, None) ou (None, motivo)."""
    links = []

    def guardar(m):
        links.append(html.unescape(m[1] or m[2]).strip().replace(" ", "%20").replace("(", "%28").replace(")", "%29"))
        return f"\ue000{m[3]}\ue001{len(links) - 1}\ue002" if palavras(m[3]) else m[3]

    md = comum.html_para_md(LINK.sub(guardar, corpo.replace("&#10;", "\n").replace("&#32;", " ")))
    md = re.sub(r"\ue001(\d+)\ue002", lambda m: f"]({links[int(m[1])]})", md.replace("\ue000", "["))
    md = re.sub(r"(?s)<table\b.*?</table>", tabela_enxuta, md).strip()
    antes, depois = palavras(corpo), palavras(md, markdown=True)
    if antes != depois and not (LISTA.search(corpo) and antes == palavras(MARCADOR_DE_LISTA.sub("", md), markdown=True)):
        return None, "as palavras mudam"
    if RISCADO.search(corpo) and "~~" not in md:
        return None, "o texto riscado se perde"
    if any(f"]({u})" not in md for u in links):
        return None, "um endereço se perde"
    if re.search(r"(?i)<img\b", corpo) and not re.search(r"!\[|<img", md):
        return None, "uma imagem se perde"
    return md, None


def refazer(texto):
    """(texto novo do arquivo, None) ou (None, motivo)."""
    cabecalho, resto = texto.split("\n---\n", 1)
    abertura = ABERTURA.match(resto).group()
    corpo = resto[len(abertura):]
    if not ETIQUETA.search(corpo):
        return None, "sem HTML"
    md, motivo = converter(corpo)
    if motivo:
        return None, motivo
    sha = re.search(r'(?m)^sha256_texto: "?(\w{64})"?$', cabecalho)
    if sha:
        if hashlib.sha256(corpo.strip().encode()).hexdigest() != sha[1]:
            return None, "sha256_texto não é o do corpo publicado"
        cabecalho = cabecalho.replace(sha[1], hashlib.sha256(md.encode()).hexdigest())
    cabecalho = re.sub(r"\nrepresentacao_corpo: [^\n]*", "", cabecalho)  # dizia que o corpo era o HTML da fonte
    return f"{cabecalho}\n---\n{abertura.rstrip()}\n\n{md}\n", None


def tratar(caminho):
    antes = (RAIZ / caminho).read_text(encoding="utf-8")
    return (caminho, antes, *refazer(antes))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lista", required=True, type=Path, help="arquivo com um caminho por linha")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    conta, trocas, exemplos = collections.Counter(), {}, collections.defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor() as ex:
        for caminho, antes, novo, motivo in ex.map(tratar, a.lista.read_text(encoding="utf-8").split("\n")[:-1], chunksize=50):
            conta[motivo or "convertida"] += 1
            if motivo:
                exemplos[motivo].append(caminho)
                continue
            trocas[hashlib.sha256(antes.encode()).hexdigest()] = hashlib.sha256(novo.encode()).hexdigest()
            if a.gravar:
                (RAIZ / caminho).write_text(novo, encoding="utf-8")
    print(dict(conta))
    for motivo, caminhos in exemplos.items():
        print(motivo, *caminhos[:12], sep="\n  ")
    if a.gravar:
        print(juntar_letras.atualizar_integridade(RAIZ, trocas), "registros de integralidade atualizados")


if __name__ == "__main__":
    main()
