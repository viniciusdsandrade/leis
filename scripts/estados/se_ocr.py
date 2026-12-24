"""Sergipe: os decretos escaneados que o `se.py` retém porque a camada de OCR da fonte não se lê, lidos de novo da imagem.

O PDF do LegisOn traz por baixo da imagem o texto do escâner, muitas vezes só ruído ("DECRETO Ü E P^lf^^cro DE 1986"). Aqui a imagem passa
pela leitura dupla do Vision (`comum.ocr_dupla`), que o `comum.escaneado_para_md` compara e monta em parágrafos e tabelas. O decreto entra
se o texto é legível (também no começo), tem artigo e traz dois destes dados do índice da fonte: o número, a data e a ementa. Entra com o
aviso de OCR e no registro de pendências, no estado `texto_por_ocr_sem_revisao`, fora do progresso até ser conferido. O que não passa fica em `_falhas-ocr.jsonl`.

    python3 -I scripts/estados/se_ocr.py --legison PASTA --leituras PASTA            # confere e conta
    python3 -I scripts/estados/se_ocr.py --legison PASTA --leituras PASTA --gravar   # e grava os decretos e o manifesto

`--legison` é o cache do `se.py` (`detalhes/` e `pdf/`), e `--leituras`, a pasta com `<id>.json.gz`: {pdf, sha256, paginas}. A leitura que
falta é feita na hora, e a incompleta é refeita em outra resolução (`<id>@200.json.gz`)."""
import argparse
import collections
import concurrent.futures
import functools
import gzip
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum  # noqa: E402
import se  # noqa: E402
from juntar_letras import CURTAS  # noqa: E402

TIMBRE = ("Governo de Sergipe", "Estado de Sergipe", "Governo do Estado de Sergipe", "Poder Executivo", "Gabinete do Governador")
RODAPE = ("Extraído do Portal de Legislação do Governo de Sergipe - LegisOn",
          "Extraído do Portal de Legislação do Governo de Sergipe - LegisOn https://legislacao.se.gov.br/")
CARIMBO = re.compile(r"[^\n]*Extra[íi]do do Portal de Legisla[çc][ãa]o do Governo de Sergipe[^\n]*\n?(?:https?://legislacao\.se\.gov\.br/?[^\n]*\n?)?")
VERSAO = "original (PDF do ato no LegisOn, lido da imagem por OCR)"
COMECO = 60  # palavras longas do começo do texto: a epígrafe, a ementa e o preâmbulo, que têm de se ler tão bem quanto o resto
# "orçamen to", "contrá rio": a linha da máquina de escrever partia a palavra sem hífen
PARTIDA = re.compile(r"(?<![\w/.-])([^\W\d_]{2,15}) (?=([a-zà-ú]{1,12})(?![\w/]))")


def juntar_partidas(texto, lexico):
    """As duas metades que juntas são uma palavra do léxico, inteiras de novo, se ao menos uma delas não é palavra. A segunda nunca é
    "a", "e", "as" ou "os": "tubérculos e" não é "tuberculose"."""
    def conhecida(p):
        return p.lower() in CURTAS or se.normalizar(p) in lexico

    def troca(m):
        a, b = m.groups()
        inteira = se.normalizar(a + b)
        solta = len(b) < 3 and b in CURTAS or conhecida(a) and conhecida(b)
        return a if len(inteira) >= 5 and inteira in lexico and not solta else m[0]
    return PARTIDA.sub(troca, texto)


def leitura(leituras, id_, pdf, dpi=None):
    """As páginas da leitura dupla, da pasta ou feitas agora."""
    arquivo = os.path.join(leituras, f"{id_}{f'@{dpi}' if dpi else ''}.json.gz")
    if not os.path.exists(arquivo):
        with open(pdf, "rb") as f:
            bruto = f.read()
        lida = {"pdf": os.path.basename(pdf), "sha256": hashlib.sha256(bruto).hexdigest(), "paginas": comum.ocr_dupla(bruto, dpi)}
        with gzip.open(arquivo + ".tmp", "wt", encoding="utf-8") as f:
            json.dump(lida, f, ensure_ascii=False)
        os.replace(arquivo + ".tmp", arquivo)
    with gzip.open(arquivo, "rt", encoding="utf-8") as f:
        return json.load(f)["paginas"]


def corpo_da_imagem(leituras, id_, pdf, lexico):
    """(corpo, resolução da leitura aceita, motivo da retenção)."""
    paginas = leitura(leituras, id_, pdf)
    corpo, motivo = comum.escaneado_para_md(paginas, TIMBRE, RODAPE, lexico)
    if motivo and comum.LEITURA_INCOMPLETA.search(motivo) and len(paginas) <= comum.PAGINAS_DA_RELEITURA:
        for dpi in comum.RELEITURAS_DPI:
            relido, outro = comum.escaneado_para_md(leitura(leituras, id_, pdf, dpi), TIMBRE, RODAPE, lexico)
            if not outro:
                return relido, dpi, None
    return corpo, None, motivo


def conferir(corpo, it, medidas):
    """O motivo de reter o texto, ou None; `medidas` recebe o que se mediu."""
    if len(re.sub(r"\W", "", corpo)) < 200:
        return "a imagem não tem texto legível"
    if "portal de legislacao do governo" in se.normalizar(corpo):
        return "sobrou parte do carimbo do LegisOn no texto"
    conhecidas = se.legibilidade(corpo, se.lexico())
    medidas["palavras_conhecidas"] = None if conhecidas is None else round(conhecidas, 3)
    if conhecidas is not None and conhecidas < se.LEGIBILIDADE_MINIMA:
        return f"OCR pouco legível: {int(conhecidas * 100)}% das palavras de quatro letras ou mais estão no léxico"
    comeco = se.palavras_longas(corpo)[:COMECO]
    if sum(p in se.lexico() for p in comeco) < se.LEGIBILIDADE_MINIMA * len(comeco):
        return "OCR pouco legível no começo do texto"
    medidas["sinais"] = achados = se.sinais(corpo, it["numero"], it["data"], it["ementa"])
    if len(achados) < 2:
        return "o OCR não traz dois destes dados do índice: o número, a data e a ementa"
    plano = se.normalizar(re.sub(r"[*\\]", "", corpo))
    # a nomeação não tem artigo: "DECRETA: Fica nomeado..."
    if not se.ARTIGO.search(plano) and not ({"número", "data"} <= set(achados) and re.search(r"(?m)^(?:decreta|resolve)\b", plano)):
        return "nenhuma linha do texto começa com artigo"
    return None


def converter(it, legison, leituras, aplicar):
    """(resultado, detalhe) de um decreto do índice."""
    lexico = se.lexico()
    if se.retido_sem_pedido(it) or se.ja_gravado(it):
        return "já no acervo ou fora do padrão", None
    ficha = os.path.join(legison, "detalhes", se.chave(it["numero"]) + ".json")
    if not os.path.exists(ficha):
        return "sem ficha", None
    with open(ficha, encoding="utf-8") as f:
        det = json.load(f).get("data") or {}
    if (det.get("numero") or "").strip() != it["numero"] or (det.get("dataAto") or "")[:10] != se.data_iso(it["data_no_indice"]):
        return "ficha de outro decreto", None
    arquivo = se.arquivo_original(det)
    pdf = arquivo and os.path.join(legison, "pdf", os.path.basename(se.caminho_pdf(det.get("id"), arquivo)))
    if not pdf or not os.path.exists(pdf):
        return "sem PDF", None
    if not os.path.exists(os.path.join(leituras, f"{det['id']}.json.gz")):
        return "sem leitura", None
    medidas = {}
    corpo, dpi, motivo = corpo_da_imagem(leituras, det["id"], pdf, lexico)
    if not motivo:
        corpo = juntar_partidas(CARIMBO.sub("", corpo), lexico).strip() + "\n"
        motivo = conferir(corpo, it, medidas)
    if motivo:
        return "retido", {"numero": it["numero"], "data": it["data"], "id": det["id"], "motivo": motivo, **medidas}
    if dpi:
        medidas["resolucao"] = dpi
    md = se.destino_md(it, det["id"])[0]
    if aplicar:
        with open(pdf, "rb") as f:
            bruto = f.read()
        se.anotar_no_manifesto(md, it, arquivo, bruto, medidas, leitura="imagem")
        meta = [(k, VERSAO if k == "versao_texto" else v) for k, v in se.metadados(it, arquivo)]
        fonte = os.path.join(se.CACHE, "ocr", f"{det['id']}.json.gz")
        with gzip.open(os.path.join(leituras, f"{det['id']}{f'@{dpi}' if dpi else ''}.json.gz")) as f:
            comum.gravar(md, fonte, f.read(), meta, f"# {se.titulo_do(it)}\n\n{comum.AVISO_OCR}{corpo}")
    return "novo", {"path": os.path.relpath(md, os.path.dirname(se.RAIZ_ESTADUAIS)), "medidas": medidas}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--legison", required=True)
    p.add_argument("--leituras", required=True)
    p.add_argument("--numeros", help="só estes, separados por vírgula")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    itens = se.selecionar(se.indice(), None, set(a.numeros.split(",")) if a.numeros else ())
    conta, motivos, falhas = collections.Counter(), collections.Counter(), []
    um = functools.partial(converter, legison=a.legison, leituras=a.leituras, aplicar=a.gravar)
    with concurrent.futures.ProcessPoolExecutor(6) as ex:
        for n, (resultado, detalhe) in enumerate(ex.map(um, itens, chunksize=20), 1):
            if n % 1000 == 0:
                print(n, "de", len(itens), dict(conta), flush=True)
            conta[resultado] += 1
            if resultado == "retido":
                falhas.append(detalhe)
                motivos[re.sub(r"\d+", "#", detalhe["motivo"])[:80]] += 1
    print(dict(conta))
    for motivo, n in motivos.most_common():
        print(f"  {n:5d}  {motivo}")
    if a.gravar:
        with open(os.path.join(se.RAIZ_ESTADUAIS, se.UF, "_falhas-ocr.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in falhas)
        print(se.registrar_pendencias(), "no registro de pendências")


if __name__ == "__main__":
    main()
