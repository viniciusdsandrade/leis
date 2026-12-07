"""Goiás: o texto por OCR dos atos que o Legisla publica só com a epígrafe e a ementa.

Em dezembro de 2026, 13.175 atos de Goiás estão no registro de pendências no estado pagina_em_imagem_sem_transcricao: a
página traz só a epígrafe e a ementa, e o texto do ato está num arquivo digitalizado ligado a ela ("texto do ato"). O
piloto de 6/12/2026 mediu o OCR de 199 desses arquivos, e a decisão foi a opção 3 do relatório dele: o ato que passa na
trava média ganha o texto, com o aviso de OCR, mas continua no registro de pendências, no estado texto_por_ocr_sem_revisao,
e fora do progresso até alguém conferir. O ilegível e o que não passa ficam como estão.

Etapas, todas retomáveis:
    python3 -I scripts/estados/go_ocr.py baixar      # o arquivo de cada pendência, a 1 pedido por segundo, para o cache
    python3 -I scripts/estados/go_ocr.py converter   # pdftotext, ou o OCR do Vision no PDF escaneado, e as medidas
    python3 -I scripts/estados/go_ocr.py aplicar     # o texto no Markdown e a pendência no estado novo

A trava média pede, no texto que veio por OCR:
- o número do ato nos 1.500 primeiros caracteres;
- a data do metadado por extenso ("27 de novembro de 1937");
- algum artigo ("Art. 1", "artigo 2");
- nenhuma epígrafe completa de outro ato no começo de uma linha: o arquivo pode ser a página do Diário Oficial, com outros
  atos;
- um trecho do começo do texto com semelhança de ao menos 0,80 com a ementa;
- ao menos 85% das palavras no vocabulário dos atos de Goiás publicados com o texto da página.
No piloto, 89 dos 199 atos passam nela.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import difflib
import hashlib
import json
import os
import random
import re
import sys
import threading
import unicodedata

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.path.dirname(os.path.abspath(__file__))]
from comum import RAIZ_ESTADUAIS, documento_para_md, yaml_str  # noqa: E402
import pendencias_integralidade  # noqa: E402

UF = "GO"
RAIZ = os.path.dirname(RAIZ_ESTADUAIS)
CACHE = os.path.join(RAIZ_ESTADUAIS, UF, "_fonte", "textos-do-ato")
MEDIDAS = os.path.join(CACHE, "medidas.jsonl")
MANIFESTO = os.path.join(RAIZ_ESTADUAIS, UF, "_ocr_sem_revisao.jsonl")
ANTES = "pagina_em_imagem_sem_transcricao"
ESTADO = "texto_por_ocr_sem_revisao"
MOTIVO = ("O texto do ato veio por OCR do arquivo digitalizado ligado à página da fonte, sem revisão: pode ter erro de "
          "reconhecimento, inclusive no número e na data.")
REGRA = ("scripts/estados/go_ocr.py: o texto por OCR que passa na trava média do piloto de 6/12/2026 entra no Markdown, "
         "com o aviso, e o ato fica fora do progresso até ser conferido")
AVISO = ("> Texto obtido por OCR, sem revisão, do arquivo digitalizado ligado à página da fonte; pode conter erros de "
         "reconhecimento. Da página vem só o que está antes de \"Texto do ato\".")
SECAO = "## Texto do ato"
AVISO_DO_CONVERSOR = re.compile(r"^> Texto obtido por OCR[^\n]*\n+")
MESES = ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro",
         "dezembro"]
OUTRA_EPIGRAFE = re.compile(r"(?im)^[ *#>]*(lei|decreto[- ]lei|decreto)\s+n\s*[.º°o]*\s*(\d[\d.\s]{0,7}\d|\d)\s*[,.-]?\s*"
                            r"de\s+\d{1,2}\s*[º°o]?\s*de\s+(?:janeiro|fevereiro|mar[cç]o|abril|maio|junho|julho|agosto|"
                            r"setembro|outubro|novembro|dezembro)\s+de\s+\d{4}")
ementa_minima, conhecidas_minimo, ilegivel_abaixo = 0.80, 0.85, 0.70


# ------------------------------------------------------------------------------------------------------------ medidas
def normalizar(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()


def palavras(s, minimo=3):
    return [p for p in normalizar(s).split() if len(p) >= minimo and not p.isdigit()]


def numero_rx(numero):
    digitos = re.sub(r"\D", "", numero).lstrip("0") or "0"
    return re.compile(r"(?<!\d)0*" + r"\W?".join(digitos) + r"(?!\d)")


def melhor_janela(alvo, texto):
    """Maior semelhança (difflib) entre `alvo` e um trecho de `texto` do tamanho dele."""
    if not alvo or not texto:
        return 0.0
    n, melhor = len(alvo), 0.0
    passo = max(10, n // 8)
    sm = difflib.SequenceMatcher(autojunk=False)
    sm.set_seq2(alvo)
    for i in range(0, max(1, len(texto) - n + 1), passo):
        sm.set_seq1(texto[i:i + n + n // 5])
        if sm.real_quick_ratio() <= melhor or sm.quick_ratio() <= melhor:
            continue
        melhor = max(melhor, sm.ratio())
    return round(melhor, 3)


def medir(campos, corpo, vocabulario):
    """As medidas do texto convertido contra o número, a data e a ementa do Markdown publicado."""
    sem_aviso = AVISO_DO_CONVERSOR.sub("", corpo)
    texto = normalizar(sem_aviso)
    numero, data, ementa = str(campos.get("numero", "")), str(campos.get("data", "")), str(campos.get("ementa", ""))
    m = {"ocr": bool(AVISO_DO_CONVERSOR.match(corpo))}
    m["numero_no_inicio"] = bool(numero and numero_rx(numero).search(texto[:1500]))
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", data):
        a, mes, d = data.split("-")
        m["data_por_extenso"] = bool(re.search(rf"\b0?{int(d)}\s*o?\s*de\s+{MESES[int(mes) - 1]}\s+de\s+{a}\b", texto[:3000]))
    else:
        m["data_por_extenso"] = False
    m["tem_artigo"] = bool(re.search(r"\bart(?:igo)?\s*\d", texto))
    proprio = numero_rx(numero) if numero else None
    m["outras_epigrafes"] = [x[0] for x in OUTRA_EPIGRAFE.finditer(sem_aviso)
                             if not (proprio and proprio.search(re.sub(r"\D", "", x[2])))][:5]
    m["ementa_trecho"] = melhor_janela(normalizar(ementa), texto[:6000]) if ementa else 0.0
    tokens = palavras(sem_aviso, 3)
    m["palavras"] = len(tokens)
    m["palavras_conhecidas"] = round(sum(t in vocabulario for t in tokens) / len(tokens), 3) if tokens else 0.0
    return m


def falhas(m):
    """O que a trava média não aceita nas medidas `m`; vazio, se o texto passa."""
    saida = []
    if not m["ocr"]:
        saida.append("o texto não veio por OCR")
    if not m["numero_no_inicio"]:
        saida.append("sem o número no começo")
    if not m["data_por_extenso"]:
        saida.append("sem a data por extenso")
    if not m["tem_artigo"]:
        saida.append("sem artigo")
    if m["outras_epigrafes"]:
        saida.append("com epígrafe de outro ato")
    if m["ementa_trecho"] < ementa_minima:
        saida.append("longe da ementa")
    if m["palavras_conhecidas"] < conhecidas_minimo:
        saida.append("palavras conhecidas abaixo de 85%")
    return saida


def vocabulario(registrados, limite=4000, semente=7):
    """Palavras de até `limite` atos de Goiás sorteados entre os publicados com o texto da página (fora do registro)."""
    candidatos = []
    for pasta in ("leis-ordinarias", "decretos", "decretos-lei"):
        for base, _, nomes in os.walk(os.path.join(RAIZ_ESTADUAIS, UF, pasta)):
            candidatos += [os.path.relpath(os.path.join(base, n), RAIZ) for n in nomes if n.endswith(".md")]
    candidatos = sorted(c for c in candidatos if c not in registrados)
    random.Random(semente).shuffle(candidatos)
    vocab = set()
    for c in candidatos[:limite]:
        with open(os.path.join(RAIZ, c), encoding="utf-8") as f:
            vocab.update(palavras(f.read(), 3))
    return vocab


# ------------------------------------------------------------------------------------------------------------ arquivos
def cabecalho(texto):
    """Os campos do cabeçalho do Markdown publicado."""
    campos = {}
    for linha in texto[4:].split("\n---\n", 1)[0].splitlines():
        k, _, v = linha.partition(": ")
        campos[k] = json.loads(v) if v.startswith('"') else v
    return campos


def arquivo_do_ato(entrada):
    """O endereço do arquivo digitalizado: o que a página chama de "texto do ato", ou o único arquivo ligado a ela."""
    anexos = entrada["evidencia"].get("trecho", {}).get("anexos", [])
    texto = [a["url"] for a in anexos if a["nome"] == "texto do ato"]
    if texto:
        return texto[0]
    return anexos[0]["url"] if len(anexos) == 1 else None


def chave(url):
    return hashlib.sha256(url.encode()).hexdigest()[:20]


def no_cache(url, extensao):
    return os.path.join(CACHE, chave(url) + extensao)


def pendencias(estado):
    """{caminho: entrada} das pendências de Goiás no `estado`."""
    return {p: e for p, e in pendencias_integralidade.carregar(RAIZ).items()
            if p.startswith(f"estaduais/{UF}/") and e["estado"] == estado}


def sha256_de(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# -------------------------------------------------------------------------------------------------------------- etapas
def baixar(linhas=2):
    from robots_txt import RedeConformeRobots
    rede = RedeConformeRobots(rps=1)
    urls = sorted({u for e in pendencias(ANTES).values() if (u := arquivo_do_ato(e))})
    faltam = [u for u in urls if not os.path.exists(no_cache(u, ".json"))]
    print(f"[{UF}] {len(urls)} arquivos; faltam {len(faltam)}", flush=True)
    os.makedirs(CACHE, exist_ok=True)

    def um(url):
        st, dados, ct = rede.get(url, tentativas=3, timeout=180)
        with open(no_cache(url, ".bin.tmp"), "wb") as f:
            f.write(dados)
        os.replace(no_cache(url, ".bin.tmp"), no_cache(url, ".bin"))
        meta = {"url": url, "status": st, "content_type": ct, "bytes": len(dados),
                "sha256": hashlib.sha256(dados).hexdigest(), "baixado_em": dt.date.today().isoformat()}
        with open(no_cache(url, ".json.tmp"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False)
        os.replace(no_cache(url, ".json.tmp"), no_cache(url, ".json"))  # a conversão pode estar lendo ao mesmo tempo
        return st

    conta = {}
    with cf.ThreadPoolExecutor(linhas) as ex:
        futuros = {ex.submit(um, u): u for u in faltam}
        for n, fut in enumerate(cf.as_completed(futuros), 1):
            try:
                st = fut.result()
            except Exception as e:  # noqa: BLE001 - fica sem o .json e volta na próxima rodada
                st = "erro"
                print(f"[{UF}] {futuros[fut]}: {e}", flush=True)
            conta[st] = conta.get(st, 0) + 1
            if n % 200 == 0 or n == len(faltam):
                print(f"[{UF}] {n}/{len(faltam)} {conta}", flush=True)


def converter(linhas=4):
    registro = pendencias_integralidade.carregar(RAIZ)
    vocab = vocabulario(set(registro))
    print(f"[{UF}] vocabulário: {len(vocab)} palavras", flush=True)
    alvos = [(p, e, arquivo_do_ato(e)) for p, e in sorted(registro.items())
             if p.startswith(f"estaduais/{UF}/") and e["estado"] == ANTES]

    def um(alvo):
        caminho, entrada, url = alvo
        r = {"path": caminho, "arquivo": url}
        if not url:
            return dict(r, situacao="sem arquivo do texto do ato")
        if not os.path.exists(no_cache(url, ".json")):
            return dict(r, situacao="não baixado")
        with open(no_cache(url, ".json"), encoding="utf-8") as f:
            meta = json.load(f)
        r["sha256_arquivo"] = meta["sha256"]
        if meta["status"] != 200 or not meta["bytes"]:
            return dict(r, situacao=f"HTTP {meta['status']}")
        if meta["content_type"].startswith("text/html"):
            # os endereços do domínio antigo (gabinetecivil.goias.gov.br) devolvem uma página do portal, e não o arquivo
            return dict(r, situacao="o endereço devolve uma página, e não o arquivo")
        if os.path.exists(no_cache(url, ".md")):
            with open(no_cache(url, ".md"), encoding="utf-8") as f:
                corpo = f.read()
        elif os.path.exists(no_cache(url, ".motivo")):
            with open(no_cache(url, ".motivo"), encoding="utf-8") as f:
                return dict(r, situacao="sem texto", motivo=f.read())
        else:
            with open(no_cache(url, ".bin"), "rb") as f:
                corpo, motivo = documento_para_md(f.read(), url, meta["content_type"])
            destino = no_cache(url, ".md" if corpo else ".motivo")
            with open(destino + ".tmp", "w", encoding="utf-8") as f:
                f.write(corpo or motivo)
            os.replace(destino + ".tmp", destino)
            if not corpo:
                return dict(r, situacao="sem texto", motivo=motivo)
        with open(os.path.join(RAIZ, caminho), encoding="utf-8") as f:
            m = medir(cabecalho(f.read()), corpo, vocab)
        return dict(r, situacao="convertido", **m, falhas=falhas(m))

    trava, conta = threading.Lock(), {}
    with cf.ThreadPoolExecutor(linhas) as ex, open(MEDIDAS + ".tmp", "w", encoding="utf-8") as saida:
        for n, r in enumerate(ex.map(um, alvos), 1):
            with trava:
                saida.write(json.dumps(r, ensure_ascii=False) + "\n")
            chave_conta = "passa" if r.get("falhas") == [] else r["situacao"]
            conta[chave_conta] = conta.get(chave_conta, 0) + 1
            if n % 500 == 0 or n == len(alvos):
                print(f"[{UF}] {n}/{len(alvos)} {conta}", flush=True)
    os.replace(MEDIDAS + ".tmp", MEDIDAS)


def novo_markdown(texto, url, corpo_ocr):
    """O Markdown com o arquivo no cabeçalho, o aviso logo depois do título e o texto por OCR no fim, na seção própria."""
    fim = texto.index("\n---\n", 4)
    linhas = texto[4:fim].split("\n")
    titulo, _, corpo = texto[fim + 5:].partition("\n")
    if not any(x.startswith("arquivo:") for x in linhas):
        onde = next(k for k, x in enumerate(linhas) if x.startswith("fonte:"))
        linhas.insert(onde + 1, f"arquivo: {yaml_str(url)}")
    ocr = AVISO_DO_CONVERSOR.sub("", corpo_ocr).strip()
    return "---\n" + "\n".join(linhas) + f"\n---\n{titulo}\n\n{AVISO}\n\n{corpo.strip()}\n\n{SECAO}\n\n{ocr}\n"


def aplicar():
    hoje = dt.date.today().isoformat()
    registro = pendencias_integralidade.ler(RAIZ)
    por_caminho = {e["path"]: e for e in registro}
    manifesto = {}
    if os.path.exists(MANIFESTO):
        with open(MANIFESTO, encoding="utf-8") as f:
            manifesto = {(x := json.loads(linha))["path"]: x for linha in f}
    novos, mudados = 0, []
    with open(MEDIDAS, encoding="utf-8") as f:
        medidas = [json.loads(linha) for linha in f]
    for r in medidas:
        e = por_caminho.get(r["path"])
        if r.get("falhas") != [] or not e or e["estado"] != ANTES:
            continue
        caminho = os.path.join(RAIZ, r["path"])
        if sha256_de(caminho) != e["sha256_md"]:
            mudados.append(r["path"])
            continue
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        with open(no_cache(r["arquivo"], ".md"), encoding="utf-8") as f:
            corpo_ocr = f.read()
        with open(caminho + ".tmp", "w", encoding="utf-8") as f:
            f.write(novo_markdown(texto, r["arquivo"], corpo_ocr))
        os.replace(caminho + ".tmp", caminho)
        medidas_do_ato = {k: r[k] for k in ("numero_no_inicio", "data_por_extenso", "tem_artigo", "ementa_trecho", "palavras",
                                            "palavras_conhecidas")}
        manifesto[r["path"]] = {"path": r["path"], "fonte": e["evidencia"]["fonte"], "sha256_fonte": e["evidencia"]["sha256_fonte"],
                                "arquivo": r["arquivo"], "sha256_arquivo": r["sha256_arquivo"], "medidas": medidas_do_ato,
                                "anexos": e["evidencia"].get("trecho", {}).get("anexos", []), "aplicado_em": hoje}
        novos += 1
    with open(MANIFESTO + ".tmp", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for _, x in sorted(manifesto.items()))
    os.replace(MANIFESTO + ".tmp", MANIFESTO)
    sha_manifesto = sha256_de(MANIFESTO)
    relativo = os.path.relpath(MANIFESTO, RAIZ)
    for i, e in enumerate(registro):
        x = manifesto.get(e["path"])
        if not x:
            continue
        registro[i] = {"path": e["path"], "sha256_md": sha256_de(os.path.join(RAIZ, e["path"])), "estado": ESTADO, "motivo": MOTIVO,
                       "evidencia": {"manifesto": relativo, "sha256_manifesto": sha_manifesto, "fonte": x["fonte"],
                                     "sha256_fonte": x["sha256_fonte"], "arquivo": x["arquivo"],
                                     "sha256_arquivo": x["sha256_arquivo"], "regra": REGRA,
                                     "detectado_por": f"OCR por scripts/estados/go_ocr.py, {x['aplicado_em']}",
                                     "trecho": {"medidas": x["medidas"], "anexos": x["anexos"]}}}
    pendencias_integralidade.gravar(RAIZ, registro, hoje)
    print(f"[{UF}] {novos} atos ganham o texto por OCR; {len(manifesto)} no manifesto; "
          f"{len(mudados)} mudaram desde o registro e ficam como estão", flush=True)
    for p in mudados[:10]:
        print("   mudou:", p, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("etapa", choices=("baixar", "converter", "aplicar"))
    etapa = ap.parse_args().etapa
    {"baixar": baixar, "converter": converter, "aplicar": aplicar}[etapa]()
