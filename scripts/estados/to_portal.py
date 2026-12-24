"""Tocantins: as leis que o portal da Assembleia tem e o acervo ainda não (www.al.to.leg.br/legislacaoEstadual).

O robots.txt pede 10 s entre pedidos e veda a paginação da lista (`pagPaginaAtual`), que o `to_historico.py` usava. O filtro por data é livre:
o índice sai de janelas de data partidas até caberem numa página, de 20 leis. O texto é o PDF de `/arquivo/<id>`, pela camada textual, em
parágrafos e com as tabelas em bloco (`bloco_do_pdf`); o PDF escaneado passa pela leitura dupla do Vision, com o aviso de OCR.

    python3 -I scripts/estados/to_portal.py --pasta PASTA --coletar            # índice em PASTA/lista e PDFs em PASTA/pdf; retoma
    python3 -I scripts/estados/to_portal.py --pasta PASTA                      # confere e conta o que está em PASTA
    python3 -I scripts/estados/to_portal.py --pasta PASTA --gravar             # e grava as leis

A lei retida vai para `estaduais/TO/_falhas-portal.jsonl` com o motivo.
"""
import argparse
import collections
import datetime as dt
import gzip
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bloco_do_pdf  # noqa: E402
import comum  # noqa: E402
import pendencias_integralidade  # noqa: E402
import se  # noqa: E402
import uso_privado  # noqa: E402
from data_da_epigrafe import data_da_epigrafe, epigrafe_de_outra  # noqa: E402
from pdf_texto_fiel import extrair_camada_textual, imagens_alem_de  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

UF, B = "TO", "https://www.al.to.leg.br"
TIPOS = {"ordinária": ("leis-ordinarias", "Lei Ordinária", "l"), "complementar": ("leis-complementares", "Lei Complementar", "lc")}
TITULO = re.compile(r"Lei nº ([\d.]+)(?:\s*-\s*([A-Z]))? de (\d{4}) \((ordinária|complementar)\)")
EPIGRAFE = re.compile(r"(?im)^\W{0,4}(LEI (?:COMPLEMENTAR )?N[^\n]{4,80}?\bDE\s+\d{4})\b")
PUBLICADA = re.compile(r"(?i)publicad[ao] no (Di[áa]rio Oficial n[^\s\d]*\s*[\d.]+)")
LEGIBILIDADE_MINIMA = 0.85  # parte das palavras do OCR que está no léxico dos decretos de outras UFs, o mesmo de Sergipe
COMECO = dt.date(1989, 1, 1)
MESES = "janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split()
rede = RedeConformeRobots(rps=1, headers={"User-Agent": "Mozilla/5.0 (compatible; coletor/1.0)"})


def limpo(trecho):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", trecho)).split())


def plano(texto):
    return " ".join(re.findall(r"[a-z0-9]+", se.normalizar(texto)))


def ler_lista(pagina):
    """([{id, titulo, data, ementa}], total) de uma página da lista."""
    leis = []
    for artigo in re.findall(r'(?s)<article class="resultado">(.*?)</article>', pagina):
        m = re.search(r'(?s)href="/arquivo/(\d+)">(.*?)</a>', artigo)
        data = re.search(r'datetime="([\d-]+)"', artigo)
        ementa = re.search(r'(?s)resultado-ementa">(.*?)</p>', artigo)
        leis.append({"id": int(m[1]), "titulo": limpo(m[2]), "data": data[1] if data else "", "ementa": limpo(ementa[1]) if ementa else ""})
    total = re.search(r"([\d.]+)\s*resultados?", re.sub(r"</?strong>", "", pagina))
    return leis, int(total[1].replace(".", "")) if total else len(leis)


def pagina(pasta, a, b, filtro, pedir):
    """(leis, total) da lista de `a` a `b`, guardada em PASTA/lista; None se ela não foi pedida ainda."""
    arquivo = os.path.join(pasta, "lista", f"{a}_{b}{filtro.replace('&documento.', '_').replace('=', '-')}.html.gz")
    if not os.path.exists(arquivo):
        if not pedir:
            return None
        st, dados, _ = rede.get(f"{B}/legislacaoEstadual?documento.dataInicio={a}&documento.dataFinal={b}{filtro}", timeout=120)
        if st != 200 or b"resultado" not in dados:
            raise OSError(f"lista de {a} a {b}: HTTP {st}")
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        with gzip.open(arquivo, "wb") as f:
            f.write(dados)
    with gzip.open(arquivo) as f:
        return ler_lista(f.read().decode("utf-8", "replace"))


def janela(pasta, a, b, achadas, cheias, pedir):
    """Põe em `achadas` as leis de `a` a `b`, partindo o período até caber numa página. O dia que não cabe é pedido também na ordem inversa
    e por tipo; se ainda faltar lei, vai para `cheias`."""
    lida = pagina(pasta, a, b, "", pedir)
    if not lida:
        return
    leis, total = lida
    if total > len(leis) and a < b:
        meio = a + (b - a) // 2
        janela(pasta, a, meio, achadas, cheias, pedir)
        janela(pasta, meio + dt.timedelta(1), b, achadas, cheias, pedir)
        return
    do_dia = {lei["id"]: lei for lei in leis}
    for filtro in ("&documento.ordem=antigos", "&documento.tipo=complementar", "&documento.tipo=complementar&documento.ordem=antigos"):
        if len(do_dia) < total:
            do_dia.update((lei["id"], lei) for lei in (pagina(pasta, a, b, filtro, pedir) or ([], 0))[0])
    if len(do_dia) < total:
        cheias.append({"dia": str(a), "leis": total, "lidas": len(do_dia)})
    achadas.update(do_dia)


def indice(pasta, fim, pedir=False):
    """({id: lei}, dias com mais leis do que a página mostra)."""
    achadas, cheias, a = {}, [], COMECO
    while a <= fim:
        b = min((a.replace(day=28) + dt.timedelta(4)).replace(day=1) - dt.timedelta(1), fim)
        janela(pasta, a, b, achadas, cheias, pedir)
        a = b + dt.timedelta(1)
    return achadas, cheias


def do_acervo():
    """(chaves {(pasta, número, ano)}, ids do portal) das leis do Tocantins publicadas."""
    chaves, ids = set(), set()
    for pasta, _, _ in TIPOS.values():
        for raiz, _, arquivos in os.walk(os.path.join(comum.RAIZ_ESTADUAIS, UF, pasta)):
            for a in arquivos:
                with open(os.path.join(raiz, a), encoding="utf-8") as f:
                    cab = f.read(6000).split("\n---\n")[0]
                numero, data = re.search(r'(?m)^numero: "?([^"\n]*)', cab), re.search(r'(?m)^data: "?(\d{4})', cab)
                chaves.add((pasta, re.sub(r"[^\dA-Z]", "", numero[1].upper()).lstrip("0"), data[1] if data else os.path.basename(raiz)))
                ids.update(int(i) for i in re.findall(r"al\.to\.leg\.br/arquivo/(\d+)", cab))
    return chaves, ids


def chave_da(lei):
    """(pasta, número com a letra, ano) da lei do índice; o ano é o do título, que é o da lei mesmo quando a data da lista erra."""
    m = TITULO.fullmatch(lei["titulo"])
    if not m:
        raise ValueError(f"título que não se lê: {lei['titulo']}")
    return TIPOS[m[4]][0], m[1].replace(".", "").lstrip("0") + (m[2] or ""), m[3]


def faltam(achadas):
    chaves, ids = do_acervo()
    return [lei for _, lei in sorted(achadas.items()) if lei["id"] not in ids and chave_da(lei) not in chaves]


def corpo_do(bruto):
    """(corpo em Markdown, versão, motivo da retenção, imagens) do arquivo da lei."""
    if not bruto.startswith(b"%PDF"):
        corpo, motivo = comum.documento_para_md(bruto, "", "")
        return corpo, "documento do portal da Assembleia Legislativa", motivo, []
    try:
        blocos, _ = extrair_camada_textual(bruto)
    except ValueError as e:
        corpo, motivo = comum.escaneado_para_md(comum.ocr_dupla(bruto), (), (), se.lexico())
        if not motivo and (se.legibilidade(corpo, se.lexico()) or 0) < LEGIBILIDADE_MINIMA:
            motivo = "OCR pouco legível"
        return corpo and comum.AVISO_OCR + corpo, "PDF do portal da Assembleia Legislativa, lido da imagem por OCR", motivo and f"{e}; {motivo}", []
    corpo = bloco_do_pdf.refeito(blocos)
    return corpo, "PDF do portal da Assembleia Legislativa, pela camada textual", None if corpo else "o texto em parágrafos não bate com o do PDF", imagens_alem_de(bruto, ())


def escolhidas(lidas):
    """Das publicações de uma lei no portal, [(id, meta, corpo, bruto)], a mais nova (o texto compilado mais recente) e, à parte, o que a
    Assembleia manteve depois do veto."""
    mantidas = [v for v in lidas if re.search(r"(?i)\bparte mantida\b", v[2][:1500])]
    demais = [v for v in lidas if v not in mantidas]
    return [max(g, key=lambda v: v[0]) for g in (demais, mantidas) if g]


def data_na_epigrafe(corpo):
    """A data da epígrafe, mesmo sem um dos "de" ("DE 24 DE MAIO 1999", "DE 1º MARÇO DE 2012"), ou None."""
    m = re.search(r"(?im)^LEI (?:COMPLEMENTAR )?N\S*\s*[\d.]+(?:-[A-Z])?,? DE (\d{1,2})[º°o]? (?:(?:DE|E) )?([A-ZÇ]+) (?:DE )?(\d{4})\b", re.sub(r"[*\\]", "", corpo[:3000]))
    if not m or se.normalizar(m[2]) not in MESES:
        return None
    try:
        return dt.date(int(m[3]), MESES.index(se.normalizar(m[2])) + 1, int(m[1])).isoformat()
    except ValueError:
        return None


def converter(lei, bruto):
    """(meta, corpo) da lei; ValueError com o motivo quando ela não entra."""
    pasta, numero, ano = chave_da(lei)
    corpo, versao, motivo, imagens = corpo_do(bruto)
    if motivo:
        raise ValueError(motivo)
    corpo = uso_privado.ler(corpo)  # os marcadores e o "≤" da fonte Symbol
    da_epigrafe = data_na_epigrafe(corpo)
    if epigrafe_de_outra(corpo, numero):
        # o portal errou o número no título ("263" por "2.063"): vale o da epígrafe, se a ementa da lista é a do arquivo
        outro = re.search(r"(?i)\bN[^\d\n]{0,4}([\d.]+)", (EPIGRAFE.search(re.sub(r"[*\\]", "", corpo[:3000])) or [""])[0])
        outro = outro[1].replace(".", "").lstrip("0") if outro else ""
        mesma = lei["ementa"] and plano(lei["ementa"])[:80] in plano(corpo[:4000])
        if not outro or not mesma or not da_epigrafe or da_epigrafe != lei["data"] and (len(lei["ementa"]) < 40 or da_epigrafe[:4] not in (ano, lei["data"][:4])):
            raise ValueError("a epígrafe do arquivo é de outra lei")
        numero = outro
    data = data_da_epigrafe(corpo, numero) or da_epigrafe
    if data and data[:4] == lei["data"][:4]:
        ano = data[:4]  # o ano do título é que está errado: "Lei nº 1605 de 2010" é de 1º de setembro de 2005
    if not data or data[:4] != ano:
        if lei["data"][:4] != ano:
            raise ValueError(f"sem data: a epígrafe dá {data}, a lista, {lei['data']}, e o título, {ano}")
        data = lei["data"]
    epigrafe = EPIGRAFE.search(re.sub(r"[*\\]", "", corpo[:3000]))
    if epigrafe:  # a Lei Complementar nº 122 de 2019 está na lista como ordinária
        pasta = TIPOS["complementar" if re.match(r"(?i)LEI COMPLEMENTAR", epigrafe[1]) else "ordinária"][0]
    tipo = next(t for t in TIPOS.values() if t[0] == pasta)[1]
    titulo = " ".join(epigrafe[1].split()) if epigrafe and re.sub(r"\D", "", epigrafe[1])[:len(numero)] == numero else lei["titulo"]
    publicacao = PUBLICADA.search(corpo[:3000])
    meta = [("titulo", titulo), ("uf", UF), ("tipo", tipo), ("numero", numero), ("data", data), ("ementa", lei["ementa"]),
            ("versao_texto", versao), ("publicacao", publicacao[1] if publicacao else ""), ("fonte", f"{B}/arquivo/{lei['id']}"),
            ("id_fonte", f"ALETO:{lei['id']}"), ("sha256_fonte", hashlib.sha256(bruto).hexdigest())]
    if imagens:
        meta.append(("imagens_nao_transcritas", str(len(imagens))))
    return meta, corpo


def registrar_pendencias(gravadas):
    """Põe no registro de pendências as leis de [(caminho do Markdown, meta)] lidas por OCR ou com imagem que o texto não traz; devolve quantas."""
    raiz = os.path.dirname(comum.RAIZ_ESTADUAIS)
    registro, novas = {e["path"]: e for e in pendencias_integralidade.ler(raiz)}, 0
    for md, meta in gravadas:
        ocr, imagens = "OCR" in meta["versao_texto"], meta.get("imagens_nao_transcritas")
        if not ocr and not imagens:
            continue
        novas += 1
        with open(md, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        path = os.path.relpath(md, raiz).replace(os.sep, "/")
        registro[path] = {
            "path": path, "sha256_md": sha, "estado": "texto_por_ocr_sem_revisao" if ocr else "conteudo_visual_sem_transcricao",
            "motivo": ("O PDF do portal é uma imagem: o texto saiu do OCR, conferido por regras, sem revisão humana." if ocr else
                       "O PDF do portal traz imagem que este arquivo não transcreve."),
            "evidencia": {"fonte": meta["fonte"], "sha256_fonte": meta["sha256_fonte"],
                          "regra": "PDF sem camada de texto, lido por OCR" if ocr else "imagem no corpo do PDF, fora o brasão e o timbre",
                          "detectado_por": f"scripts/estados/to_portal.py, {dt.date.today().isoformat()}",
                          "trecho": {"versao_texto": meta["versao_texto"], "imagens_nao_transcritas": int(imagens or 0)}}}
    pendencias_integralidade.gravar(raiz, list(registro.values()), dt.date.today().isoformat())
    return novas


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pasta", required=True)
    p.add_argument("--ate", type=dt.date.fromisoformat, default=dt.date.today())
    p.add_argument("--coletar", action="store_true")
    p.add_argument("--gravar", action="store_true")
    a = p.parse_args(argv)
    achadas, cheias = indice(a.pasta, a.ate, a.coletar)
    novas, conta, falhas, versoes, gravadas = faltam(achadas), collections.Counter(), [], {}, []
    chaves, _ = do_acervo()
    print(f"[TO] {len(achadas)} leis no índice, {len(novas)} fora do acervo, {len(cheias)} dias com leis que a lista não mostra", flush=True)
    for lei in novas:
        arquivo = os.path.join(a.pasta, "pdf", str(lei["id"]))
        if not os.path.exists(arquivo):
            if not a.coletar:
                conta["sem o arquivo"] += 1
                continue
            st, dados, _ = rede.get(f"{B}/arquivo/{lei['id']}", timeout=180)
            if st != 200 or not dados:
                conta[f"HTTP {st}"] += 1
                continue
            os.makedirs(os.path.dirname(arquivo), exist_ok=True)
            with open(arquivo, "wb") as f:
                f.write(dados)
        if a.coletar:
            continue
        with open(arquivo, "rb") as f:
            bruto = f.read()
        try:
            meta, corpo = converter(lei, bruto)
        except ValueError as e:
            conta["retida"] += 1
            falhas.append({"url": f"{B}/arquivo/{lei['id']}", "titulo": lei["titulo"], "motivo": str(e)})
            print(lei["titulo"], lei["id"], e, flush=True)
            continue
        pasta, numero, ano = next(t[0] for t in TIPOS.values() if t[1] == dict(meta)["tipo"]), dict(meta)["numero"], dict(meta)["data"][:4]
        if (pasta, numero, ano) in chaves:  # só no título da lista ela parecia outra
            conta["já no acervo"] += 1
            continue
        versoes.setdefault((pasta, numero, ano), []).append((lei["id"], meta, corpo, bruto))
    for (pasta, numero, ano), lidas in versoes.items():
        for id_, meta, corpo, bruto in escolhidas(lidas):
            conta["escaneada" if "OCR" in dict(meta)["versao_texto"] else "nova"] += 1
            if a.gravar:
                sigla = next(t for t in TIPOS.values() if t[0] == pasta)[2]
                md, fonte = comum.caminhos(UF, pasta, ano, f"{sigla}-{numero.lower()}-{ano}-aleto{id_}")
                comum.gravar(md, fonte, bruto, meta, f"# {meta[0][1]}\n\n{corpo.strip()}\n")
                gravadas.append((md, dict(meta)))
        conta["outra versão da mesma lei"] += len(lidas) - len(escolhidas(lidas))
    print("[TO]", dict(conta))
    if a.gravar:
        with open(os.path.join(comum.RAIZ_ESTADUAIS, UF, "_falhas-portal.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in falhas)
        print(registrar_pendencias(gravadas), "no registro de pendências")


if __name__ == "__main__":
    main()
