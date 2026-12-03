"""Conversão conferida de página em HTML e releitura de atos já publicados.

As primeiras coletas estaduais (outubro de 2026) descartavam o texto tachado, o ordinal que a fonte traz tachado ("1<s>º</s>")
e, às vezes, a redação anterior inteira. Aqui ficam as peças que os coletores usam para ler de novo a página: a conversão só
vale se o texto visível e o tachado do Markdown forem os da página, e o arquivo só é regravado se a leitura nova trouxer
tudo o que ele já tinha.
"""
import collections
import hashlib
import html as htmllib
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ_ESTADUAIS, html_para_md, yaml_str  # noqa: E402
from pe_fidelidade_visivel import assinatura_numerica, texto_visivel_html, texto_visivel_markdown  # noqa: E402
from tachado import classes_tachadas, marcado_na_fonte, so_letras, tachado_do_markdown  # noqa: E402

REGISTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados", "pendencias-integralidade-publicadas.json")
COMENTARIO = re.compile(r"<!--.*?-->", re.S)
IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
ITALICO = re.compile(r"</?(?:i|em)\b[^>]*>", re.I)
NEGRITO = re.compile(r"</?(?:b|strong)\b[^>]*>", re.I)
FONTE_NO_ESTILO = re.compile(r"""(?:mso-[a-z]+-)?font-(?:weight|style)\s*:[^;"'>]*;?""", re.I)
DO_WORD = re.compile(r"""mso-[a-z]+-font-(?:weight|style)\s*:[^;"'>]*;?""", re.I)  # o html2md toma por negrito e itálico
CONTROLE = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x80-\x9f\ufffd]")
NAO_REPRESENTADO = re.compile(r"<(ol|object|embed|iframe|svg|canvas|input|select|textarea|math|pre)\b", re.I)
ABRE, FECHA = r"(?:<(?:b|i|u|font|strong|em|span)\b[^>]*>\s*)*", r"(?:\s*</(?:b|i|u|font|strong|em|span)>)*"
ORDINAL = re.compile(rf"<(s|strike|del)\b[^>]*>\s*({ABRE})(&deg;|&ordm;|&ordf;|°|º|ª|o|a)({FECHA})\s*</\1>", re.I)
TACHADO_ANTES = re.compile(rf"</(?:s|strike|del)>{FECHA}\s*{ABRE}$", re.I)
TACHADO_DEPOIS = re.compile(rf"^{FECHA}\s*{ABRE}<(?:s|strike|del)\b", re.I)
TABELA = re.compile(r"<table\b(?:(?!<table\b).)*?</table>", re.S | re.I)
LINHA = re.compile(r"<tr\b.*?</tr>", re.S | re.I)
CELULA = re.compile(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", re.S | re.I)
TITULO = re.compile(r"(?m)^(#+ .*)$")
PRIMEIRO_ARTIGO = re.compile(r"(?mi)^[*~_\s]*Art(?:igo)?s?\.?\s*(?:1\b|1[º°o]|[úu]nico)")
NOTAS_REFEITAS = 40  # palavras que podem sair das notas de cabeçalho


class Retida(Exception):
    """A leitura da página não é fiel: o motivo vai para o relatório ou para _falhas.jsonl."""


def sem_ordinal_tachado(html):
    """"1<s>º</s>" -> "1º", salvo no meio de um trecho tachado. A letra só é ordinal, minúscula, depois de algarismo ou de "n"."""
    def trocar(m):
        if m[3].isalpha() and m[3] not in "ºª" and not (
                m[3].islower() and re.search(r"[\dnN]$", re.sub(r"<[^>]*>", "", html[max(0, m.start() - 200) : m.start()]))):
            return m[0]
        if TACHADO_ANTES.search(html[max(0, m.start() - 200) : m.start()]) or TACHADO_DEPOIS.match(html[m.end() : m.end() + 200]):
            return m[0]
        return m[2] + m[3] + m[4]
    return ORDINAL.sub(trocar, html)


def desmontar(html):
    """A tabela em que nenhuma linha tem mais de uma célula preenchida é diagramação e vira parágrafos; as de dados ficam."""
    guardadas = []

    def trocar(m):
        partes = []
        for linha in LINHA.findall(m[0]):
            cheias = [c for c in CELULA.findall(linha) if texto_visivel_html(c)]
            if len(cheias) > 1:
                guardadas.append(m[0])
                return f"\ue000{len(guardadas) - 1}\ue001"
            partes += cheias
        return "<div>" + "</div><div>".join(partes) + "</div>"

    anterior = None
    while anterior != html:
        anterior, html = html, TABELA.sub(trocar, html)
    while "\ue000" in html:
        html = re.sub("\ue000(\\d+)\ue001", lambda m: guardadas[int(m[1])], html)
    return html


def proteger(html):
    """Fora das tabelas, o sinal que o Markdown leria como tabela, código ou fio ("|", "`" e a linha de traços) vira marca."""
    saida, tabelas = [], 0
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)[^>]*>|<[^>]*>|[^<]+", html):
        if m[2]:
            tabelas += (m[2].lower() == "table") * (-1 if m[1] else 1)
            saida.append(m[0])
        elif m[0][0] == "<" or tabelas > 0:
            saida.append(m[0])
        else:
            saida.append(re.sub(r"^(\s*)-(?=--)", "\\1\ue012", m[0]).replace("|", "\ue010").replace("`", "\ue011"))
    return "".join(saida)


def tentativas(html):
    """O HTML e, um a um, o mesmo sem o que nem sempre tem forma em Markdown: o itálico e o negrito que se cruzam com outra
    marca, o negrito que só vale para escritas da direita para a esquerda e os sinais soltos."""
    yield html
    sem_italico = ITALICO.sub("", html)
    yield sem_italico
    yield (so_o_visto := DO_WORD.sub("", html))
    yield proteger(ITALICO.sub("", so_o_visto))
    yield proteger(NEGRITO.sub("", FONTE_NO_ESTILO.sub("", sem_italico)))


def desproteger(md):
    return md.replace("\ue010", "\\|").replace("\ue011", "\\`").replace("\ue012", "\\-")


def mesmo_texto(html, md):
    """O texto visível dos dois é o mesmo, fora o travessão que o html2md põe entre o rótulo e o nome no título."""
    fonte = texto_visivel_html(html)
    lido = texto_visivel_markdown(md)
    if lido != fonte and lido.count(" — ") > fonte.count(" — ") and any(" — " in ln for ln in TITULO.findall(md)):
        fonte, lido = fonte.replace(" — ", " "), lido.replace(" — ", " ")
    return lido == fonte and assinatura_numerica(lido) == assinatura_numerica(fonte)


TABELA_SEM_LINHA = re.compile(r"<table\b[^>]*>(?!\s*<(?:tr|t[dh]|tbody|thead|tfoot|caption|col))", re.I)


def converter(html, diagramacao=False, aceitos=()):
    """HTML do ato -> Markdown; Retida quando o texto ou o tachado não saem iguais aos da página.

    `diagramacao`: as tabelas sem dados viram parágrafos. `aceitos`: marcações da lista NAO_REPRESENTADO que a fonte usa sem
    que o texto dependa delas. As imagens saem: quem chama decide antes o que fazer com elas."""
    html = sem_ordinal_tachado(IMAGEM.sub("", COMENTARIO.sub("", html)))
    if len(re.findall(r"<table\b", html, re.I)) > len(re.findall(r"</table\b", html, re.I)):
        html = TABELA_SEM_LINHA.sub("", html)  # a marca solta, que nada abre
    corpo = re.sub(r"<head\b.*?</head>", "", html, flags=re.S | re.I)
    if CONTROLE.search(corpo):
        raise Retida("caractere de controle ou não reconhecido")
    for m in NAO_REPRESENTADO.finditer(corpo):
        if m[1].lower() not in aceitos:
            raise Retida(f"marcação que o Markdown não representa: {m[1].lower()}")
    tachado, escondido = marcado_na_fonte(html)
    if escondido:
        raise Retida("trecho oculto na página: " + escondido[:60])
    usadas = {c for m in re.findall(r"""\bclass\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", corpo, re.I) for c in " ".join(m).split()}
    if usadas & classes_tachadas(html):
        raise Retida("tachado por classe de CSS")
    fonte = desmontar(html) if diagramacao else html
    for fragmento in tentativas(fonte):
        try:
            md = desproteger(html_para_md(fragmento))
        except ValueError as e:
            raise Retida(f"conversão do corpo: {e}") from e
        if mesmo_texto(html, md):
            break
    else:
        raise Retida("o texto do Markdown difere do texto da página")
    if tachado_do_markdown(md) != tachado:
        raise Retida("o alcance do tachado difere do da página")
    if len(so_letras(md)) < 40:
        raise Retida("texto vazio")
    return md.strip()


# ------------------------------------------------------------------------------------------------- arquivo publicado
def cabecalho_e_corpo(texto):
    """(linhas do cabeçalho, linha de título, corpo) de um arquivo do acervo."""
    fim = texto.index("\n---\n", 4)
    titulo, _, corpo = texto[fim + 5 :].partition("\n")
    return texto[4:fim], titulo, corpo.strip()


def palavras(md):
    """Palavras do texto, sem marcação; o ordinal não conta, porque a leitura de outubro o perdia quando sublinhado."""
    limpo = htmllib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</?su[bp]>", "", md))).replace("\\", "")
    return collections.Counter(re.findall(r"\w+", re.sub("[ºª°]", "", limpo)))


def falta(antigo, novo):
    """Quantas palavras do texto antigo o novo não traz; a palavra que só mudou de divisão não conta."""
    a, b = palavras(antigo), palavras(novo)
    letras = collections.Counter("".join(a.elements())) - collections.Counter("".join(b.elements()))
    return sum((a - b).values()) if letras else 0


def novo_cabecalho(cabecalho, campos, hoje, retirar=()):
    """O cabeçalho gravado com os campos novos: o lógico entra antes de versao_texto; os demais, no fim."""
    sai = {"baixado_em", *(c for c, _ in campos), *retirar}
    linhas = [ln for ln in cabecalho.split("\n") if ln.split(":", 1)[0] not in sai]
    for chave, valor in campos:
        if isinstance(valor, bool):
            onde = next((k for k, ln in enumerate(linhas) if ln.startswith("versao_texto:")), len(linhas))
            linhas.insert(onde, f"{chave}: {str(valor).lower()}")
        else:
            linhas.append(f"{chave}: {yaml_str(valor)}")
    return "\n".join([*linhas, f"baixado_em: {hoje}"])


def do_primeiro_artigo(md):
    m = PRIMEIRO_ARTIGO.search(md)
    return md[m.start() :] if m else md


def sem_forma(md):
    """O texto com o tachado, os ordinais, os expoentes e os títulos, sem o que só faz a tabela, o negrito e o espaço."""
    sem_fio = re.sub(r"^\|[ :|-]+\|$", "", md, flags=re.M)
    return re.sub(r"[\s|*\\]+", "", htmllib.unescape(re.sub(r"<(?!/?su[bp]>)[^>]+>", "", sem_fio)))


def comparar(antigo, novo):
    """Como o corpo novo difere do antigo: "igual", "mesmo texto" (com a tabela, o negrito ou o espaço em outra marcação),
    "ordinais ou marcação", "só a forma", "com texto novo" ou "a página não traz N palavras". As notas de cabeçalho (alterações,
    ações, publicação), que a fonte refaz, podem mudar; o texto dos artigos, não."""
    if novo == antigo:
        return "igual"
    if sem_forma(antigo) == sem_forma(novo):
        return "mesmo texto"
    if (perdidas := falta(antigo, novo)) and (perdidas > NOTAS_REFEITAS or falta(do_primeiro_artigo(antigo), novo)):
        return f"a página não traz {perdidas} palavras do arquivo"
    if re.sub(r"[\W_ºª]+", "", antigo) == re.sub(r"[\W_ºª]+", "", novo):
        return "ordinais ou marcação"
    return "com texto novo" if palavras(novo) != palavras(antigo) else "só a forma"


def registrar(linhas, pendentes, motivos, coletor, hoje):
    """Grava o manifesto `pendentes` (JSONL) e refaz, no registro de pendências de integralidade, as entradas que vêm dele;
    as das outras frentes não mudam, e o ato que já está lá por outra frente fica com a entrada dela.

    linhas: [{path, estado, fonte, sha256_html, e o que falta em anexos, anexos_com_imagem ou imagens}]."""
    raiz = os.path.dirname(RAIZ_ESTADUAIS)
    with open(pendentes, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in sorted(linhas, key=lambda x: x["path"]))
    with open(pendentes, "rb") as f:
        sha_manifesto = hashlib.sha256(f.read()).hexdigest()
    with open(REGISTRO, encoding="utf-8") as f:
        dados = json.load(f)
    manifesto = os.path.relpath(pendentes, raiz)
    anteriores = {i["path"]: i for i in dados["pendentes"] if isinstance(i["evidencia"], dict) and i["evidencia"].get("manifesto") == manifesto}
    entradas = [i for i in dados["pendentes"] if i["path"] not in anteriores]
    ocupados = {i["path"] for i in entradas}
    for linha in sorted(linhas, key=lambda x: x["path"]):
        if linha["path"] in ocupados:
            continue
        with open(os.path.join(raiz, linha["path"]), "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        antes = anteriores.get(linha["path"])
        entradas.append({
            "path": linha["path"], "sha256_md": sha, "estado": linha["estado"], "motivo": motivos[linha["estado"]],
            "evidencia": {"manifesto": manifesto, "sha256_manifesto": sha_manifesto, "fonte": linha["fonte"], "sha256_fonte": linha["sha256_html"],
                          "regra": f"{coletor}: o anexo ou a imagem sem transcrição não retém o ato; as demais travas valem",
                          "detectado_por": antes["evidencia"]["detectado_por"] if antes else f"releitura por {coletor}, {hoje}",
                          "trecho": {k: linha[k] for k in ("anexos", "anexos_com_imagem", "imagens") if k in linha}}})
    dados["pendentes"] = entradas
    with open(REGISTRO + ".tmp", "w", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
    os.replace(REGISTRO + ".tmp", REGISTRO)
