"""Índice dos números do Paraná com mais de um cadastro na fonte: estaduais/PR/cadastros-repetidos.json.

O Sistema Estadual de Legislação cadastra em registros separados (codAto) o ato, a republicação dele ("Reproduzido por
ter sido publicado com incorreção") e a corrigenda, com o mesmo número e quase sempre a mesma data. O acervo guarda os
registros como a fonte os publica; este índice só os agrupa por tipo, número e ano. Nada é apagado, fundido ou renomeado.

Classe de cada grupo, pela nota que os textos trazem e pela semelhança entre eles:

- corrigenda: um dos registros só corrige o outro ("CORRIGENDA", "ERRATA");
- republicação: um dos registros traz a nota de reprodução ou republicação, e a semelhança é de 0,3 para cima;
- mesmo texto sem nota: nenhum traz nota, e a semelhança é de 0,6 para cima;
- outro texto: os demais, com ou sem nota (o número que se repete entre órgãos ou que a fonte trocou, a parte vetada que
  a Assembleia promulgou, a republicação de um trecho).

A semelhança é a razão entre as sequências de quatro palavras comuns e as totais dos dois textos, sem acento e sem o que
muda de um registro para outro por natureza: o título, a linha da edição do Diário Oficial, a nota de republicação e as
seções de anexo. No grupo de três ou mais, vale a menor entre os pares. Serve para separar os casos, não para decidir.

    python3 -I scripts/estados/cadastros_repetidos_pr.py               # grava o índice a partir do index do Git
    python3 -I scripts/estados/cadastros_repetidos_pr.py --conferir    # só diz se o índice gravado está em dia
"""
import argparse
import collections
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
PASTA = "estaduais/PR"
SAIDA = "estaduais/PR/cadastros-repetidos.json"
ARQUIVO = re.compile(r"estaduais/PR/(?P<pasta>[^/_][^/]*)/\d{4}/[a-z]+(?:-[a-z]+)*-(?P<numero>\d[^/]*)-(?P<ano>\d{4})-id(?P<cod>\d+)\.md")
CORRIGENDA = re.compile(r"\b(?:corrigenda|errata)\b", re.I)
REPUBLICACAO = re.compile(r"\b(?:reproduzid[oa]s?|reprodu[çc][ãa]o|republicad[oa]s?|republica[çc][ãa]o)\b", re.I)
PUBLICADO = re.compile(r"^Publicado no (Di[áa]rio Oficial) n[º°o]?\.? ?(\S+) de (.+)$", re.M)
AVISO = re.compile(r"Este texto n[ãa]o substitui", re.I)
ANEXO = "\n## Anexo da fonte:"
NOTA_CURTA = 200  # a linha mais longa que cita uma republicação é texto do ato
INICIO = 700  # a corrigenda se declara no começo do texto; adiante, a palavra pode só citar outra
SEMELHANTE, SEMELHANTE_COM_NOTA = 0.6, 0.3
DESCRICAO = ("Números do Paraná com mais de um cadastro (codAto) no Sistema Estadual de Legislação, por tipo, número e ano "
             "(scripts/estados/cadastros_repetidos_pr.py). Os registros ficam no acervo como a fonte os publica; o índice só os agrupa.")


def git(*args):
    return subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, check=True).stdout


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")


def sequencias(texto, n=4):
    palavras = re.findall(r"\w+", sem_acento(texto))
    return collections.Counter(tuple(palavras[i:i + n]) for i in range(max(1, len(palavras) - n + 1)))


def miolo(campos, corpo):
    """O texto do ato, sem as linhas que identificam o registro."""
    return "\n".join(l for l in corpo.splitlines()
                     if l.strip() != campos.get("titulo") and not PUBLICADO.match(l) and not AVISO.search(l)
                     and not (len(l) < NOTA_CURTA and REPUBLICACAO.search(l)))


def semelhanca(textos):
    """A menor semelhança entre os pares de textos, de 0 a 1."""
    contagens = [sequencias(t) for t in textos]
    menor = 1.0
    for i, a in enumerate(contagens):
        for b in contagens[:i]:
            menor = min(menor, sum((a & b).values()) / sum((a | b).values()))
    return round(menor, 2)


def ler(texto):
    """(campos do cabeçalho, corpo sem o H1 e sem as seções de anexo) de um arquivo do acervo."""
    cabecalho, corpo = texto.split("\n---\n", 1)
    campos = {}
    for linha in cabecalho.splitlines():
        chave, dois_pontos, valor = linha.partition(":")
        if dois_pontos:
            valor = valor.strip()
            campos[chave] = json.loads(valor) if valor.startswith('"') else valor
    return campos, corpo.lstrip("\n").split("\n\n", 1)[-1].split(ANEXO)[0]


def nota(campos, corpo):
    if CORRIGENDA.search(campos.get("ementa", "")) or CORRIGENDA.search(corpo[:INICIO]):
        return "corrigenda"
    return "republicação" if REPUBLICACAO.search(corpo) else None


def classe(notas, valor):
    if "corrigenda" in notas:
        return "corrigenda"
    if "republicação" in notas:
        return "republicação" if valor >= SEMELHANTE_COM_NOTA else "outro texto"
    return "mesmo texto sem nota" if valor >= SEMELHANTE else "outro texto"


def grupos(nomes):
    """{(pasta, ano, número sem zeros à esquerda): [(codAto, caminho)]} dos números com mais de um cadastro."""
    achados = collections.defaultdict(list)
    for nome in nomes:
        m = ARQUIVO.fullmatch(nome)
        if m:
            achados[(m["pasta"], m["ano"], m["numero"].lstrip("0") or "0")].append((int(m["cod"]), nome))
    return {k: sorted(v) for k, v in achados.items() if len(v) > 1}


def ordem(chave):
    pasta, ano, numero = chave
    digitos = re.match(r"[\d.]+", numero).group().replace(".", "")
    return pasta, ano, int(digitos), numero


def indice():
    nomes = git("ls-files", "-z", "--", PASTA).decode("utf-8").split("\0")
    repetidos = grupos(nomes)
    processo = subprocess.Popen(["git", "cat-file", "--batch"], cwd=RAIZ, stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def blob(nome):
        processo.stdin.write(f":{nome}\n".encode("utf-8"))
        processo.stdin.flush()
        cabeca = processo.stdout.readline().split()
        if len(cabeca) != 3 or cabeca[1] != b"blob":
            raise RuntimeError(f"fora do index: {nome}")
        dados = processo.stdout.read(int(cabeca[2]))
        processo.stdout.read(1)
        return dados.decode("utf-8")

    saida = []
    for chave in sorted(repetidos, key=ordem):
        cadastros, textos, datas = [], [], set()
        for cod, nome in repetidos[chave]:
            campos, corpo = ler(blob(nome))
            publicado = PUBLICADO.search(corpo)
            cadastros.append({"codAto": str(cod), "path": nome, "data": campos.get("data", ""),
                              "publicacao": f"{publicado[1]} nº {publicado[2]} de {publicado[3].strip()}" if publicado else "",
                              "nota": nota(campos, corpo)})
            textos.append(miolo(campos, corpo))
            datas.add(campos.get("data", ""))
        valor = semelhanca(textos)
        pasta, ano, numero = chave
        saida.append({"tipo": pasta, "numero": numero, "ano": ano, "classe": classe({c["nota"] for c in cadastros}, valor),
                      "semelhanca": valor, "mesma_data": len(datas) == 1, "cadastros": cadastros})
    processo.stdin.close()
    processo.stdout.close()
    processo.wait()
    resumo = {}
    for g in saida:
        resumo.setdefault(g["tipo"], {}).setdefault(g["classe"], 0)
        resumo[g["tipo"]][g["classe"]] += 1
    return {"descricao": DESCRICAO, "total": len(saida), "resumo": {t: dict(sorted(r.items())) for t, r in sorted(resumo.items())}, "grupos": saida}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--conferir", action="store_true", help="só diz se o índice gravado está em dia")
    a = p.parse_args()
    dados = indice()
    conteudo = json.dumps(dados, ensure_ascii=False, indent=1) + "\n"
    destino = RAIZ / SAIDA
    print(json.dumps({"total": dados["total"], "resumo": dados["resumo"]}, ensure_ascii=False))
    if a.conferir:
        em_dia = destino.exists() and destino.read_text(encoding="utf-8") == conteudo
        print("em dia" if em_dia else "desatualizado: rode sem --conferir")
        return 0 if em_dia else 1
    destino.write_text(conteudo, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
