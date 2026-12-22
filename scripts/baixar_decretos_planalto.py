"""Baixa do Planalto o decreto que a base do Senado não traz inteiro.

O normas.leg.br, de onde sai o resto da legislação federal, não tem o texto de alguns decretos recentes e publica outros sem o
anexo: a página acaba no fecho, ou num "<<ANEXOS>>". O Portal da Legislação da Presidência tem os dois. O texto dele é o vigente,
com as alterações embutidas e a redação antiga tachada; o do decreto revogado vem todo tachado, e aqui fica sem o risco, com a
revogação no cabeçalho.

O anexo que a página guarda em arquivo próprio (.htm, .doc ou .pdf) entra no fim do texto.

Entra o decreto numerado do índice do Senado (`federal/_indice/DEC.json`, de scripts/indice_federal.py) que não está no acervo ou
que está nele só com a errata. O endereço sai do número e do ano, e a epígrafe da página tem de trazer o número e a data do índice.
O HTML original fica em `federal/_fonte/planalto-decretos/`; o que não entra vai para `federal/_falhas_planalto.jsonl`.

    python3 -I scripts/baixar_decretos_planalto.py --de 2003
    python3 -I scripts/baixar_decretos_planalto.py --de 2000 --refazer   # do cache, depois de mudar a conversão
    python3 -I scripts/baixar_decretos_planalto.py --amostra DEC-12502-2025-06-11,DEC-10088-2019-11-05
"""
import argparse
import datetime as dt
import gzip
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_federal as federal  # noqa: E402
from comum import Limitador, decodificar, extrair_texto, yaml_str  # noqa: E402
from html2md import convert  # noqa: E402
from identidade_decreto import extrair_epigrafe_decreto, numero_normalizado  # noqa: E402
from integridade_anexos_decreto import anexo_proprio_ausente  # noqa: E402
from integridade_html_federal import Visivel  # noqa: E402
from robots_txt import RedeConformeRobots  # noqa: E402

BASE = "https://www.planalto.gov.br/ccivil_03/"
FORA_DO_TEXTO = re.compile(r"<(script|style)\b.*?</\1\s*>|<!--.*?-->|<!\[.*?\]>", re.I | re.S)
IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
BRASAO = re.compile(r"<img\b[^>]*(?:\bbras(?:tra|ao)\b|Bras[ãa]o\s+das\s+Armas)[^>]*>", re.I)  # o de cada cabeçalho; a lei com partes promulgadas depois do veto tem dois
MARCA_DE_IMAGEM = "\ue000"
TABELA = re.compile(r"</?(?:table|thead|tbody|tfoot|tr|td|th|center)\b[^>]*>", re.I)
RISCO = re.compile(r"</?(?:strike|del|s)(?:\s[^>]*)?>|text-decoration\s*:\s*line-through", re.I)
SUBLINHADO = re.compile(r"</?u(?:\s[^>]*)?>", re.I)
ENTIDADE = re.compile(r"&(?!(?:lt|gt|amp|quot|#0*(?:34|38|60|62)|#x0*(?:22|26|3c|3e));)(?:[a-z]\w*|#\d+|#x[\da-f]+);", re.I)
ORDINAL = re.compile(r"\s*<sup\b[^>]*>\s*(o|a|os|as|º|ª)\s*</sup>", re.I)  # "Art. 1<sup>o</sup>", "n<sup>os</sup>"
ORDINAL_SOLTO = re.compile(r"~~([ºª])~~|(?<=\d)\*\* ?º|(?<=\d) º|(?<=\bn) º")  # "n~~º~~ 8.987", "**Art. 1** º Fica", "n º 5.683"
CELULA_DE_UM_PARAGRAFO = re.compile(r"(<t[dh]\b[^>]*>)\s*<p\b[^>]*>((?:(?!</?(?:p|t[dhr]|table)\b).)*)(?:</p>)?\s*(?=</?(?:t[dhr]|table)\b)", re.I)
BORDA_DE_CELULA = re.compile(r"\s*(</?(?:table|thead|tbody|tfoot|tr|td|th)\b[^>]*>)\s*")
# com as maiúsculas da página: a ementa cita "o Presidente da República" e "o art. 16 da Lei Complementar nº 95"
PREAMBULO = re.compile(r"\b(?:[OA]\s+(?:VICE-?\s*)?PRESIDENT[EA]\b|[OA]\s+Presidente\s+da\s+Rep|DECRETA\b|Art(?:igo)?\s*\.?\s*1\s*[º°o.]?(?!\w))")
ARQUIVO_DE_ANEXO = re.compile(r"<a\b[^>]*?\bhref\s*=\s*[\"']?\s*(?:\./)?(anexos?/[^\"'>#]+)\.(html?|docx?|rtf|pdf)\b", re.I)
NAVEGACAO = re.compile(r"(?:Vig[êe]ncia|Download\s+(?:para|d[eo]s?)\s+anexos?(?:\s+em\s+(?:word|pdf))?|(?:Vide\s+)?Texto\s+(?:compilado|atualizado"
                       r"|(?:(?:para|de)\s+)?impress[ãa]o)|N[ãa]o\s+remover|Up|Down|Mensagem\s+de\s+veto(?:\s+(?:total|parcial))?|Regulament(?:o|a[çc][ãa]o)"
                       r"|(?:Promulga[çc][ãa]o\s+(?:d[ae]s?\s+)?)?partes?\s+(?:vetadas?|mantidas?(?:\s+pelo\s+Congresso\s+Nacional)?)|Produ[çc][ãa]o\s+de\s+efeitos?)"
                       r"\b[\W_]*|[\W_]+", re.I)
# "Revogado pelo Decreto nº 9.670, de 2019", "nº 4.693, de 8.5.2003", "nº 10.473/2020" e, num deles, "pleo"
REVOGACAO = re.compile(r"(?<!Parte)(?<!Parte )\(?\s*(Revogad[oa]\s+p(?:el[oa]|leo)\s+(?:Decreto,?\s+de\s+\d{1,2}[º°o]?\s+de\s+[^\W\d]+\s+de\s+|[^()]*?(?:,\s*de\s+(?:[^()]*?[\s.])??|/))\d{4})\s*\)?(?=\W|$)", re.I)
# as que fogem da forma: "Revogado pelo Dec. nº 3.224, de 28.10.99", "polo Decreto nº 8.894, de 2016", "nº 7;392. de 2010", "nº 5.755", sem o ano
REVOGACAO_TORTA = re.compile(r"(?<!Parte)(?<!Parte )\(?\s*Revogad([oa])\s+p(?:el|ol|le)[oa]\s+(Dec\.|Decreto(?:-Lei)?|Lei(?:\s+Complementar)?)\s+n[\s.º°o]*(\d[\d.;]*\d)"
                             r"(?:[,.]?\s+de\s+(\d{1,2}\.\d{1,2}\.\d{2}(?:\d{2})?|\d\.?\d{3}))?\s*\)?(?=\W|$)", re.I)
ALTERACAO = re.compile(r"\((?:Reda[çc][ãa]o\s+dada|Inclu[ií]d[oa]|Revogad[oa]|Acrescid[oa]|Renumerad[oa])\s+pel[oa]\b", re.I)
SEM_O_RISCO = "O Planalto risca o texto inteiro do decreto revogado; aqui ele está sem o risco."


def endereco(numero, ano):
    """A página do decreto no Portal da Legislação, que guarda cada mandato numa pasta desde 2004."""
    numero = numero.lower()
    if ano >= 2007:
        inicio = (ano - 2007) // 4 * 4 + 2007
        return f"{BASE}_ato{inicio}-{inicio + 3}/{ano}/decreto/d{numero}.htm"
    if ano >= 2004:
        return f"{BASE}_ato2004-2006/{ano}/decreto/d{numero}.htm"
    return f"{BASE}decreto/{ano}/d{numero}.htm" if ano >= 2001 else f"{BASE}decreto/d{numero}.htm"


def sem_navegacao(linha):
    """O que sobra da linha sem os atalhos da página: "Vigência Texto para impressão" não sobra nada."""
    resto = re.sub(r"[*_\\~]", "", linha).strip()
    while True:
        m = NAVEGACAO.match(resto)
        if not m or not m[0]:
            return resto
        resto = resto[m.end():].strip()


def preparar(pagina):
    """A página sem o que não é texto, com MARCA_DE_IMAGEM no lugar das imagens, os ordinais em "º" e as células das tabelas
    sem parágrafo próprio."""
    pagina = FORA_DO_TEXTO.sub("", pagina)
    corpo = re.search(r"<body\b", pagina, re.I)
    pagina = ENTIDADE.sub(lambda m: html.unescape(m[0]), IMAGEM.sub(MARCA_DE_IMAGEM, BRASAO.sub("", pagina[corpo.start() if corpo else 0:])))
    pagina = re.sub(r"\s+", " ", SUBLINHADO.sub("", pagina))
    pagina = ORDINAL.sub(lambda m: {"o": "º", "a": "ª", "os": "ºs", "as": "ªs"}.get(m[1].lower(), m[1]), pagina)
    return CELULA_DE_UM_PARAGRAFO.sub(r"\1\2", pagina)


def em_markdown(pagina):
    """O Markdown do trecho da página, com o ordinal junto do número e as tabelas sem espaço entre as células."""
    texto = ORDINAL_SOLTO.sub(lambda m: m[1] or ("º**" if m[0][0] == "*" else "º"), convert(pagina)).replace("\uf0b7", "•")  # o marcador da fonte Symbol
    return [BORDA_DE_CELULA.sub(r"\1", x) if "<table" in x else x for x in texto.strip().split("\n")]


def anexos_a_parte(pagina):
    """Os arquivos da pasta de anexos da página, na ordem em que ela os traz. O anexo que está em .doc e em .pdf entra uma vez."""
    formatos = {}
    for caminho, formato in ARQUIVO_DE_ANEXO.findall(FORA_DO_TEXTO.sub("", pagina)):
        formatos.setdefault(re.sub(r"\s+", " ", html.unescape(caminho)), []).append(formato)
    return [f"{caminho}.{min(f, key=lambda x: ('htm', 'doc', 'rtf', 'pdf').index(x.lower().rstrip('lx')))}" for caminho, f in formatos.items()]


def inicio_do_bloco(pagina, ate):
    return max(pagina.rfind(b, 0, ate) for b in ("<p", "<h", "<div", "<P", "<H", "<DIV"))


def nota_de_revogacao(texto):
    """(expressão da nota, "Revogado pelo Decreto nº 9.670, de 2019") achada em `texto`, o que vem entre a epígrafe e o preâmbulo, ou (None, None)."""
    m = REVOGACAO.search(texto)
    if m:
        return REVOGACAO, " ".join(m[1].split()).replace("pleo", "pelo")
    m = REVOGACAO_TORTA.search(texto)
    if not m:
        return None, None
    genero, especie, numero, quando = m.groups()
    quando = (quando or "").replace(".", "") if re.fullmatch(r"\d\.?\d{3}", quando or "") else quando
    return REVOGACAO_TORTA, (f"Revogad{genero} pel{'a' if especie.lower().startswith('lei') else 'o'} {especie.replace('Dec.', 'Decreto')} nº {numero.replace(';', '.')}"
                             + (f", de {quando}" if quando else ""))


def corpo_da_pagina(pagina, numero, especie="DECRETO", manter_risco=False):
    """(texto em Markdown a partir da epígrafe, nota de revogação, número de imagens nele) da página da norma `numero`.

    Na norma revogada o risco sai, porque o Planalto risca tudo; `manter_risco` é para a página que não riscou o texto inteiro."""
    pagina = preparar(pagina)
    visivel = re.sub(r"<[^>]*>", lambda m: " " * len(m[0]), pagina)  # as mesmas posições, sem as marcas
    algarismos = r"[.\s]*".join(re.sub(r"\D", "", numero))
    epigrafe = re.search(especie.replace(" ", r"\s+") + r"\s*N[\s.º°o]*" + algarismos + r"\b", visivel, re.I)
    if not epigrafe:
        raise ValueError("a página não traz a epígrafe da norma")
    inicio = max(inicio_do_bloco(pagina, epigrafe.start()), 0)
    preambulo = PREAMBULO.search(visivel, epigrafe.end())
    if not preambulo:
        raise ValueError("a página não traz o preâmbulo da norma")
    corte = inicio_do_bloco(pagina, preambulo.start())
    corte = corte if corte > epigrafe.end() else preambulo.start()
    # a ementa e as notas ("Revogado pelo...", "Vigência", "Texto para impressão") ficam numa tabela de duas colunas, sem bordas
    abertura, resto = (x.replace(MARCA_DE_IMAGEM, "") for x in (TABELA.sub(" <br> ", pagina[inicio:corte]), pagina[corte:]))
    forma, nota = nota_de_revogacao(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", abertura)).split()))
    if nota and not manter_risco:  # tudo está riscado porque o decreto foi revogado: o risco não distingue mais nada
        abertura, resto = RISCO.sub("", abertura), RISCO.sub("", resto)
    linhas = []
    for linha in em_markdown(abertura):
        linha = forma.sub("", linha).strip() if nota else linha.strip()
        if sem_navegacao(linha):
            linhas.append(re.sub(r"\s{2,}", " ", linha))
    texto = []
    for linha in em_markdown(resto):
        if re.fullmatch(r"\W*(?:N[ãa]o\s+remover|Download\s+para\s+anexos?.{0,60})\W*|[~\\*\s]+", linha, re.I):
            linha = ""
        elif not linha.startswith(("|", "<table")):  # o espaço antes da pontuação vem das marcas da página, e não do texto
            linha = re.sub(r"(?<=[^\W_]|[*”\")º]) +(?=[,;:](?:\*|\s|$))", "", linha)
        texto.append(linha)
    corpo = re.sub(r"\n{3,}", "\n\n", "\n".join(texto)).strip()
    return "\n\n".join(linhas) + "\n\n" + corpo + "\n", nota, pagina.count(MARCA_DE_IMAGEM, inicio)


def versao_do_texto(corpo, revogacao):
    return "original" if not ALTERACAO.search(corpo) else "compilada até a revogação" if revogacao else "compilada (texto vigente)"


def corpo_do_anexo(bruto, tipo, arquivo, sem_risco):
    """(texto em Markdown, número de imagens) do arquivo de um anexo."""
    marcado, texto = extrair_texto(bruto, arquivo, tipo)
    imagens = 0
    if marcado is None:
        texto = texto.replace("\f", "\n").strip()
    else:
        marcado = preparar(marcado)
        imagens = marcado.count(MARCA_DE_IMAGEM)
        texto = "\n".join(em_markdown((RISCO.sub("", marcado) if sem_risco else marcado).replace(MARCA_DE_IMAGEM, "")))
    if len(re.sub(r"<[^>]+>|\W", "", texto)) < 40:
        raise ValueError("arquivo sem texto")
    return texto, imagens


def documento(d, info, pagina, url, ler_anexo=None, anexo_pendente=False, forca=None):
    """(arquivo do decreto, número de imagens sem transcrição, anexos que faltam), ou ValueError com o que impede a gravação.

    `ler_anexo(nome)` dá o conteúdo e o content-type de um arquivo de anexo da página. Sem `anexo_pendente`, o decreto que ficaria
    sem algum anexo não é gravado. `forca` é a situação do decreto na base do Senado."""
    numero = federal.numero_oficial(d)
    corpo, revogacao, imagens = corpo_da_pagina(pagina, numero)
    encontrada = extrair_epigrafe_decreto(corpo)
    if not encontrada or (encontrada["numero"], encontrada["data"]) != (numero_normalizado(numero), info["data"]):
        raise ValueError(f"a epígrafe não confere com o índice ({numero}, {info['data']}): {encontrada and encontrada['epigrafe']}")
    if len(corpo) < 200 or not re.search(r"(?m)^\W*Art(?:igo)?\W{0,8}(?:\d|[úu]nico)", corpo, re.I):
        raise ValueError("a página não traz o corpo do decreto")
    transcritos, faltam = [], []
    for nome in anexos_a_parte(pagina):
        try:
            texto, n = corpo_do_anexo(*ler_anexo(nome), nome, bool(revogacao))
        except Exception as e:  # o arquivo não está no portal, não se lê ou não tem texto
            if not anexo_pendente:
                raise ValueError(f"anexo {nome}: {e}") from e
            faltam.append(nome.rsplit("/", 1)[1])
            continue
        corpo += f"\n{texto}\n"
        imagens += n
        transcritos.append(nome.rsplit("/", 1)[1])
    if not transcritos and not faltam and anexo_proprio_ausente(corpo, Visivel()):
        if not anexo_pendente:
            raise ValueError("a página também não traz o anexo do decreto")
        faltam.append("o anexo não está na página da fonte")
    cab = ["---", f"titulo: {yaml_str(d['normaNome'].strip())}", f"tipo: {yaml_str(info['nome'])}", f"numero: {yaml_str(numero)}",
           f"data: {info['data']}", f"ementa: {yaml_str((d.get('ementa') or '').strip())}", f"revogada: {'true' if revogacao else 'null'}"]
    if forca is not None:
        cab += [f"forca_legal_fonte: {yaml_str(json.dumps(forca))}", f"fonte_metadados: {yaml_str(federal.API_NORMA.format(info['urn']))}"]
    observacao = [f"{revogacao}. {SEM_O_RISCO}"] if revogacao else []
    if d.get("data_na_fonte"):
        observacao.append(f"A base do Senado data o decreto de {d['data_na_fonte']}, e a URN segue essa data; o Planalto traz a certa.")
    if observacao:
        cab.append(f"observacao_fonte: {yaml_str(' '.join(observacao))}")
    if imagens:
        cab.append("imagens_nao_transcritas: " + yaml_str(f"{imagens} {'imagem' if imagens == 1 else 'imagens'} na página da fonte, sem "
                                                          "transcrição neste arquivo"))
    if transcritos:
        cab.append("anexos_transcritos: " + yaml_str("; ".join(transcritos)))
    if faltam:
        cab.append("anexos_nao_transcritos: " + yaml_str("; ".join(faltam)))
    cab += [f"versao_texto: {yaml_str(versao_do_texto(corpo, revogacao))}", f"urn: {yaml_str(info['urn'])}", f"fonte: {yaml_str(url)}", f"id_senado: {yaml_str(d['id'])}",
            f"baixado_em: {dt.date.today().isoformat()}", "---", ""]
    return "\n".join(cab) + f"# {d['normaNome'].strip()}\n\n" + corpo, imagens, faltam


def pendente(info, refazer=False):
    if not os.path.exists(info["md"]) or federal._e_so_republicacao(info["md"]):
        return True
    with open(info["md"], encoding="utf-8") as f:
        return refazer and f'\nfonte: "{BASE}' in f.read(8000)


def ler(rede, url, nome):
    """(conteúdo, content-type) de `url`, que fica guardado em `nome`.gz na pasta das fontes."""
    fonte = os.path.join(federal.RAIZ, "_fonte", "planalto-decretos", nome + ".gz")
    if os.path.exists(fonte):
        with gzip.open(fonte, "rb") as f:
            return f.read(), ""
    status, bruto, tipo = rede.get(urllib.parse.quote(url, safe=":/%"), timeout=90)
    if status != 200 or not bruto:
        raise ValueError(f"HTTP {status} em {url}")
    os.makedirs(os.path.dirname(fonte), exist_ok=True)
    with gzip.open(fonte + ".tmp", "wb") as f:
        f.write(bruto)
    os.replace(fonte + ".tmp", fonte)
    return bruto, tipo


def baixar(rede, d, info, anexo_pendente=False):
    url = endereco(federal.numero_oficial(d), int(info["data"][:4]))
    bruto, tipo = ler(rede, url, info["slug"] + ".html")
    pagina = decodificar(bruto, tipo)
    nomes = anexos_a_parte(pagina)

    def ler_anexo(nome):
        extensao = os.path.splitext(nome)[1].lower()
        return ler(rede, urllib.parse.urljoin(url, nome), f"{info['slug']}.anexo-{nomes.index(nome) + 1}{extensao}")

    _, meta = federal.obter_metadados(info["urn"], d["id"])
    forca = federal.como_lista(meta.get("legislationLegalForce")) if meta else None
    texto, imagens, faltam = documento(d, info, pagina, url, ler_anexo, anexo_pendente, forca)
    os.makedirs(os.path.dirname(info["md"]), exist_ok=True)
    with open(info["md"] + ".tmp", "w", encoding="utf-8") as f:
        f.write(texto)
    os.replace(info["md"] + ".tmp", info["md"])
    if imagens or faltam:
        registro = {"norma": d["norma"], "urn": info["urn"], "url": url, "sha256_html": hashlib.sha256(bruto).hexdigest()}
        registro.update({"anexos": faltam} if faltam else {"imagens": imagens})
        federal.anotar_pendente(federal.ANEXO_PENDENTE if faltam else federal.VISUAL_PENDENTE, info["md"], registro)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--de", type=int, default=2003, help="primeiro ano")
    ap.add_argument("--ate", type=int, default=dt.date.today().year)
    ap.add_argument("--amostra", default="", help="lista de normas do Senado (DEC-12502-2025-06-11,...), que ignora os anos")
    ap.add_argument("--refazer", action="store_true", help="converte de novo também os decretos que já vieram do Planalto")
    ap.add_argument("--anexo-pendente", action="store_true", help="grava também o decreto sem o anexo que não está na página ou que não "
                    "se lê, e o anota em federal/_anexo_pendente.jsonl, para o registro de pendências de integralidade")
    ap.add_argument("--rps", type=float, default=1)
    ap.add_argument("--limite", type=int, default=0)
    a = ap.parse_args()
    amostra = set(filter(None, a.amostra.split(",")))
    alvos = [(d, federal.montar(d)) for d in federal.carregar_indice({"DEC-n"})]
    alvos = [(d, i) for d, i in alvos if (d["norma"] in amostra if amostra else a.de <= int(i["data"][:4]) <= a.ate) and pendente(i, a.refazer)]
    alvos.sort(key=lambda x: x[1]["data"], reverse=True)
    federal.LIMITE = Limitador(4)  # os metadados vêm da base do Senado
    rede, cont = RedeConformeRobots(a.rps), {"ok": 0, "erro": 0}
    for d, info in alvos[:a.limite or None]:
        try:
            baixar(rede, d, info, a.anexo_pendente)
            cont["ok"] += 1
        except Exception as e:  # rede, página sem o decreto, conversão recusada
            cont["erro"] += 1
            print("erro", info["slug"], str(e)[:200], flush=True)
            with open(os.path.join(federal.RAIZ, "_falhas_planalto.jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps({"fonte": endereco(federal.numero_oficial(d), int(info["data"][:4])), "norma": d["norma"], "urn": info["urn"],
                                    "erro": str(e)[:300]}, ensure_ascii=False) + "\n")
    federal.ordenar_pendentes()
    print("FIM", cont, "de", len(alvos), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
