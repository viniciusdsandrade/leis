"""Paraná — Sistema Estadual de Legislação (Casa Civil, legislacao.pr.gov.br).

Índice: listarAtosAno.do?action=listarAtos&anoAto=AAAA (POST com codTipoAto), um ano por vez; os decretos,
que a fonte lista por mês, com &mesAto=M (13 é o ano inteiro).
Texto: pesquisarAto.do?action=exibir&codAto=N&tipoVisualizacao=compilado (texto compilado).

Uso: python3 -I scripts/estados/pr.py [--tipo leis-ordinarias] [--anos 2020-2026] [--rps 0.25] [--so-indice] [limite]
     python3 -I scripts/estados/pr.py --tipo decretos --anos 2026 --conferir   (fecha o lote contra o índice)
     python3 -I scripts/estados/pr.py --atos 14467,14471 [--rps 0.2]   (atos que nenhuma listagem entrega)
O índice guarda em _indice cada página por tipo e ano, então uma coleta interrompida retoma de onde parou.
Listagem de ano sem ato algum é falha da fonte (HTTP 200 com página de erro): não é guardada e o ano é pedido
mês a mês; o mês que também falhar é avisado e a execução termina com erro. Os atos desse mês continuam
acessíveis pelo codAto: --atos os pede um a um e tira a epígrafe, o ano e a súmula da página de cada ato.
O servidor recusa (HTTP 403) quem pede demais: a primeira recusa interrompe a coleta inteira, sem registrar
falha para os itens restantes, e a coleta deve recomeçar mais tarde em ritmo menor.

Anexos: o ato que traz a tabela "ANEXOS:" remete a arquivos em PDF (quadros de crédito orçamentário, tabelas, mapas)
que não estão no HTML. Sem `--anexos` ele fica retido. Com `--anexos`, cada arquivo é pedido à fonte
(exibirAto.do?action=abrirAnexo&codArquivoAnexado=N, guardado em _indice/anexos) e entra no fim do texto pela camada
textual do PDF, página por página, com a disposição das linhas preservada (pdf_texto_fiel), ou pelo texto do documento
do Word ou do LibreOffice (word_fiel). O ato continua retido, com o motivo, quando um dos arquivos é de outro formato,
traz imagem (salvo a que o programa gerador carimba na página, ver DIMENSOES_DE_INTERFACE) ou não tem camada textual.
Com `--anexos --anexo-pendente`, esse ato entra sem o arquivo que não dá transcrição fiel: o texto do ato e os anexos
transcritos ficam como sempre, o arquivo de fora ganha uma seção que só o identifica (nome, código e SHA-256), o
cabeçalho diz quais ficaram de fora (`anexos_nao_transcritos`) e o arquivo é anotado em estaduais/PR/
_anexos_pendentes.jsonl, de onde vai para o registro de pendências de integralidade
(scripts/dados/pendencias-integralidade-publicadas/estaduais/PR.json). O anexo que a fonte não entrega segue retendo o
ato.
"""
import datetime as dt
import glob
import gzip
import hashlib
import html as htmllib
import http.cookiejar
import json
import os
import re
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.parse
import urllib.request
import urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ_ESTADUAIS, Limitador, Rede, caminhos, decodificar, executar, gravar, html_para_md  # noqa: E402
from pdf_glifos import completar_mapa  # noqa: E402
from pdf_texto_fiel import conferir_visuais_pdf, extrair_camada_textual  # noqa: E402
import word_fiel  # noqa: E402

UF = "PR"
B = "https://www.legislacao.pr.gov.br/legislacao"
# codTipoAto do sistema da Casa Civil -> (pasta, tipo canônico, prefixo do arquivo). O seletor da
# pesquisa oferece sete tipos; o infralegal entra junto, como nos demais estados.
TIPOS = {
    "10": ("constituicao", "Constituição Estadual", "ce"),
    "9": ("emendas-constitucionais", "Emenda Constitucional", "ec"),
    "3": ("leis-complementares", "Lei Complementar", "lc"),
    "1": ("leis-ordinarias", "Lei Ordinária", "lei"),
    "11": ("decretos", "Decreto", "dec"),
    "13": ("resolucoes", "Resolução", "res"),
    "14": ("portarias", "Portaria", "port"),
}
AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
rede = Rede(rps=1, headers={"User-Agent": AGENTE})  # o WAF já devolveu 403 a partir da segunda requisição; mantém-se devagar
RECUSA_HTTP = (401, 403, 429)
RECUSADO = threading.Event()  # ligado na primeira recusa da fonte; os demais itens não vão à rede
COM_ANEXOS = False  # ligado por --anexos: pede os arquivos anexos e transcreve a camada textual dos PDF
ANEXO_PENDENTE = False  # ligado por --anexo-pendente: o anexo sem transcrição fiel não retém o ato, vira pendência
ANEXOS_PENDENTES = "_anexos_pendentes.jsonl"  # em estaduais/PR: uma linha por arquivo gravado sem algum anexo
_PENDENTES_TRAVA = threading.Lock()
ANEXOS_NAO_COLETADOS = "anexos em PDF não coletados: o texto do ato ficaria incompleto"
SEM_TRANSCRICAO_FIEL = "anexo em PDF sem transcrição fiel: "
NAO_E_PDF = "o arquivo não é PDF"
ANEXO_VAZIO = "anexo vazio: a fonte respondeu sem conteúdo"
# Imagem que o programa que gerou o PDF carimba em cada página e que não traz nada do ato. Ela vale como recurso de
# interface só com as duas provas: as dimensões no inventário do pdfimages e o SHA-256 do PNG que ele extrai. Hoje é uma
# só: o anúncio da versão de avaliação vencida do PDF Complete ("Your complimentary use period has ended. Thank you for
# using PDF Complete."), no canto superior esquerdo das páginas (52 anexos de decretos de 2012, em 7/12/2026). O texto
# que o anúncio cobre está na camada textual.
DIMENSOES_DE_INTERFACE = {(1000, 350)}
HASHES_DE_INTERFACE = {"c9857e8f59f80ab2bbca4b22fbffc16a4492018072c222f04e6b03036aef0f9e"}
TABELA_DE_ANEXOS = re.compile(r'ANEXOS:\s*<table id="list_tabela"')
LINHA_DE_ANEXO = re.compile(
    r"javascript:exibirAnexo\((\d+)\);.*?_labelArquivoAnexadoHtml\">(.*?)</div>.*?_observacao\">(.*?)</div>"
    r".*?_nomeArquivoAnexado\">(.*?)</div>", re.S)
SEM_INDICE = []  # (codTipoAto, ano, mês) cuja listagem a fonte não entregou; ficam fora do recorte e do cache
# O mês sem atos e a página de erro trazem ambos "Nenhum registro encontrado"; só o erro preenche a mensagem AJAX.
SEM_ATOS = "Nenhum registro encontrado"
ERRO_DA_FONTE = "globalAjaxMsgError +="
TODOS_OS_MESES = 13  # nos tipos listados por mês (decretos), a fonte numera assim a opção do ano inteiro
_sessao = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
LINHA = re.compile(
    r"codAto=(\d+)&indice.*?_epigrafeAto\">(.*?)</div>.*?_descricaoItemAto\">(.*?)</div>.*?_dataPublicacao\">(.*?)</div>",
    re.S,
)
def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


MESES = {sem_acento(m): i for i, m in enumerate(
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}


def limpar(s):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def post(caminho, dados, tentativas=4):
    req = urllib.request.Request(f"{B}/{caminho}", data=urllib.parse.urlencode(dados).encode(), headers={"User-Agent": AGENTE})
    for n in range(tentativas):
        rede.limite.esperar()
        try:
            with _sessao.open(req, timeout=300) as r:
                return decodificar(r.read(), r.headers.get("Content-Type") or "")
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):
                raise RuntimeError(f"fonte recusou acesso (HTTP {e.code}); coleta interrompida") from e
            if n == tentativas - 1:
                raise
            time.sleep(30 * (n + 1))
        except Exception:
            if n == tentativas - 1:
                raise
            time.sleep(30 * (n + 1))


def faixa_de_anos(txt):
    """'2024' ou '2020-2026' em conjunto de anos."""
    if "-" in txt:
        ini, fim = txt.split("-")
        return set(range(int(ini), int(fim) + 1))
    return {int(txt)}


def codigos_de_tipo(txt):
    """Pastas (leis-ordinarias) ou codTipoAto (1), separados por vírgula, em conjunto de codTipoAto."""
    pedidos = {t.strip() for t in txt.split(",") if t.strip()}
    cods = {c for c, (pasta, _, _) in TIPOS.items() if c in pedidos or pasta in pedidos}
    desconhecidos = pedidos - cods - {TIPOS[c][0] for c in cods}
    if desconhecidos:
        raise ValueError(f"tipo desconhecido: {', '.join(sorted(desconhecidos))}; válidos: {', '.join(sorted(t[0] for t in TIPOS.values()))}")
    return cods


def filtrar(lista, tipos=None, anos=None):
    return [i for i in lista
            if (not tipos or i["tipo"] in tipos)
            and (not anos or ((i.get("ano") or "").isdigit() and int(i["ano"]) in anos))]


def cobertura(ids_indice, ids_md, ids_falha):
    """codAto do índice cobertos por markdown no disco ou por linha em `_falhas.jsonl`."""
    indice = {str(i) for i in ids_indice}
    md = {str(i) for i in ids_md}
    falha = {str(i) for i in ids_falha}
    return {
        "indice": len(indice),
        "md": len(indice & md),
        "falhas": len(indice & falha),
        "faltando": sorted(indice - md - falha, key=lambda s: int(s) if s.isdigit() else s),
    }


def pagina_de_anos(tipo, pasta, refazer):
    """Página de pesquisa do tipo, que lista os anos com atos; fica em _indice para a retomada."""
    cache = os.path.join(pasta, f"tipo-{tipo}-anos.html")
    if os.path.exists(cache) and not refazer:
        with open(cache, encoding="utf-8") as f:
            return f.read()
    st, dados, ctype = rede.get(f"{B}/listarAtosAno.do?action=iniciarProcesso&tipoAto={tipo}&orgaoUnidade=1100&retiraLista=true&site=1")
    if st in RECUSA_HTTP:
        raise RuntimeError(f"fonte recusou acesso (HTTP {st}); coleta interrompida")
    if st != 200:
        raise RuntimeError(f"índice tipo {tipo}: HTTP {st}")
    html = decodificar(dados, ctype)
    with open(cache, "w", encoding="utf-8") as f:
        f.write(html)
    return html


def pagina_do_indice(pasta, tipo, ano, refazer, mes=None):
    """Listagem do ano, ou de um mês dele, vinda do cache ou da fonte; None quando a fonte devolve erro.
    O ano (sem mês, ou TODOS_OS_MESES) vem da lista de anos com atos, então só vale com atos; o mês também vale
    vazio. Erro não fica no cache."""
    cache = os.path.join(pasta, f"tipo-{tipo}-{ano}{f'-{mes:02d}' if mes else ''}.html")

    def valida(h):
        return bool(LINHA.search(h)) or (mes not in (None, TODOS_OS_MESES) and SEM_ATOS in h and ERRO_DA_FONTE not in h)

    if os.path.exists(cache) and not refazer:
        with open(cache, encoding="utf-8") as f:
            h = f.read()
        if valida(h):
            return h
    h = post(
        f"listarAtosAno.do?action=listarAtos&anoAto={ano}{f'&mesAto={mes}' if mes else ''}&isPaginado=false",
        dict(codTipoAto=tipo, codTipoAtoSelecionado=tipo, codOrgaoUnidade="1100", codOrgaoUnidadeSelecionado="1100",
             pesquisou="", anoAtoPesquisado="0", paginaAtual="", isPaginado="false", site="1"),
    )
    if not valida(h):
        if os.path.exists(cache):
            os.remove(cache)
        return None
    with open(cache, "w", encoding="utf-8") as f:
        f.write(h)
    return h


def recortes_sem_indice():
    """Anos e meses que a fonte não listou, por extenso; o ano com os doze meses em falta aparece uma vez só."""
    por_ano = {}
    for tipo, ano, mes in SEM_INDICE:
        por_ano.setdefault((tipo, ano), []).append(mes)
    return ", ".join(
        f"{TIPOS[t][0]} {a}" + ("" if len(meses) == 12 else " (" + ", ".join(f"mês {m:02d}" for m in meses) + ")")
        for (t, a), meses in por_ano.items())


def listagem_do_ano(pasta, tipo, ano, refazer, meses, tem_listagem_anual, registrar=True):
    """Páginas da listagem de um ano: a do ano inteiro ou, se ela faltar, as dos meses. Sem a listagem do ano, ou
    com ela derrubada por um ato defeituoso (leis ordinárias de 1954), os meses saem um a um: os que a fonte
    anuncia ou, sem anúncio, os doze. O mês que também falhar entra em SEM_INDICE, se `registrar`."""
    if tem_listagem_anual:
        inteiro = pagina_do_indice(pasta, tipo, ano, refazer)
    elif TODOS_OS_MESES in meses:
        inteiro = pagina_do_indice(pasta, tipo, ano, refazer, TODOS_OS_MESES)
    else:
        inteiro = None
    if inteiro is not None:
        return [inteiro]
    paginas = []
    for mes in (m for m in meses if m != TODOS_OS_MESES):
        h = pagina_do_indice(pasta, tipo, ano, refazer, mes)
        if h is not None:
            paginas.append(h)
        elif registrar:
            SEM_INDICE.append((tipo, ano, mes))
    return paginas


def ano_da_epigrafe(epigrafe):
    """Ano da data da epígrafe ("Decreto 12323 - 18 de Dezembro de 2025", "... de 2025 - REPUBLICADO"), ou None."""
    m = re.search(r" de \w+ de (\d{4})\b", epigrafe)
    return m.group(1) if m else None


# Epígrafe com o ano de três dígitos, só tentada quando a de quatro não casa ("Decreto 7381 - 19 de Abril de 201")
EPIGRAFE_ANO_TRUNCADO = re.compile(r"(\d{1,2})[º°]? ?de (\w+) (?:de )?(\d{3})\b")
NUMERO_EPIGRAFE = re.compile(r"([\d.]+)\s*-\s*(\d{1,2})[º°]? ?de (\w+) (?:de )?(\d{4})")
NUMERO_EPIGRAFE_ANO_TRUNCADO = re.compile(r"([\d.]+)\s*-\s*(\d{1,2})[º°]? ?de (\w+) (?:de )?(\d{3})\b")


def _sem_um_digito(completo, truncado):
    """O ano truncado é o completo sem um dos dígitos ("2021" -> "201")."""
    return any(completo[:i] + completo[i + 1:] == truncado for i in range(len(completo)))


def consertar_mes(s):
    """Mês com o "ç" ou o "ô" perdido na codificação da fonte ("Portaria 38 - 26 de Marï¿½o de 2020")."""
    s = re.sub(r"(?i)\bmar(?:ï¿½|�)o\b", "Março", s)
    return re.sub(r"(?i)\bag(?:ï¿½|�)sto\b", "Agosto", s)


# Número de epígrafe fora do padrão "Número - dia de mês de ano", tentado só quando ele não casa, na ordem:
NUMERO_DE_RESERVA = (
    re.compile(r"^\D*?\b([\d.]+)\s+de\s+\d{1,2}[º°]? de \w+ (?:de )?\d{4}"),  # "Decreto 972 de 02 de abril de 2019"
    # "Portaria 22 - CCG - 09 de Julho de 2019", "Resolução Conjunta 01 CC/CM - 21 de Fevereiro de 2020"
    re.compile(r"(?<![/\d.])\b([\d.]+)\s*(?:-\s*)?[A-Z][A-Z/]*\s*-\s*\d{1,2}[º°]? de \w+ (?:de )?\d{4}"),
    re.compile(r"(?i)\bn\s*\.?\s*[º°]\s*\.?\s*0*(\d+)"),  # "RESOLUÇÃO CONUNTA CC/SGI Nº 02", "N.º 01/2023", "nº 09/2013"
    re.compile(r"^\D*?\b0*(\d+)/\d{4}\b"),  # "Resolução Conjunta 001/2018 SEMA/IAP/SEAB/ADAPAR/CC - 12 de Dezembro"
    re.compile(r"-\s*0*(\d+)\s+\d{1,2}/\d{1,2}/\d{4}\b"),  # "Resolução Conjunta SOT/SEAB/.../ADAPAR - 001 16/07/2025"
)


def numero_de_reserva(epigrafe):
    """Número da epígrafe fora do padrão (ver NUMERO_DE_RESERVA), ou "" quando nenhuma forma casa."""
    for rx in NUMERO_DE_RESERVA:
        m = rx.search(epigrafe)
        if m:
            return m.group(1)
    return ""


def data_da_publicacao(trecho):
    """Data da linha "Publicado no Diário Oficial nº. ... de 11 de Outubro de 2018" do ato, ou None."""
    p = re.search(r"Publicado no Di[áa]rio Oficial\b.{0,40}? de (\d{1,2})[º°]? de (\w+) (?:de )?(\d{4})\b", limpar(trecho))
    mes = MESES.get(sem_acento(p.group(2).lower())) if p else None
    if not mes:
        return None
    try:
        return dt.date(int(p.group(3)), mes, int(p.group(1)))
    except ValueError:
        return None


FECHO_CURITIBA = re.compile(r"Curitiba,?\s+(?:em\s+)?(\d{1,2})[º°]?\s+de\s+(\w+)\s+(?:de\s+)?(\d{4})\b")


def data_do_fecho(trecho):
    """Data do fecho ("Curitiba, em 18 de julho de 2017"), só quando a publicação vem de 0 a 60 dias depois; ou None."""
    fechos = FECHO_CURITIBA.findall(limpar(trecho))
    publicado = data_da_publicacao(trecho)
    mes = MESES.get(sem_acento(fechos[-1][1].lower())) if fechos else None
    if not mes or not publicado:
        return None
    try:
        data = dt.date(int(fechos[-1][2]), mes, int(fechos[-1][0]))
    except ValueError:
        return None
    return data if 0 <= (publicado - data).days <= 60 else None


EPIGRAFE_DESMENTIDA = "epígrafe com data posterior à publicação e de ano diferente do fecho"


def epigrafe_desmentida(titulo, trecho):
    """Retenção do ato cuja epígrafe é desmentida pela publicação e pelo fecho da própria página, ou None.

    "Decreto 10935 - 14 de Agosto de 2026" (codAto 384836) saiu no Diário Oficial de 9 de fevereiro de 2026 e fecha com
    "Curitiba, 14 de Agosto de 2025": o ano do título é erro da fonte. Com duas testemunhas contra a epígrafe o
    coletor não afirma nem o ano dela nem o do fecho (no codAto 384864 o fecho também troca o mês). Só a publicação
    anterior não basta: na maior parte desses casos o erro está na linha da publicação, e o fecho repete a epígrafe.
    """
    data, publicado = data_da_epigrafe(titulo, trecho), data_da_publicacao(trecho)
    fechos = FECHO_CURITIBA.findall(limpar(trecho))
    if not (data and publicado and fechos) or publicado.isoformat() >= data or fechos[-1][2] == data[:4]:
        return None
    return {"motivo": EPIGRAFE_DESMENTIDA, "epigrafe": data, "publicacao": publicado.isoformat(),
            "fecho": " de ".join(fechos[-1])}


EPIGRAFE_DE_ANO_ANTERIOR = "epígrafe com ano anterior ao do fecho, que os anos da Independência e da República confirmam"
# "Curitiba, em 25 de junho de 2019, 198º da Independência e 131º da República": a fonte conta 2019 como o 198º ano
# desde 1822 e o 131º desde 1889, o ano civil inteiro.
FECHO_COM_ERAS = re.compile(
    FECHO_CURITIBA.pattern + r",?\s+(\d{2,3})\s*[º°ªo.]?\s+da\s+Independ[êe]ncia\s+e\s+(\d{2,3})\s*[º°ªo.]?\s+da\s+Rep[úu]blica")


def epigrafe_de_ano_anterior_ao_fecho(titulo, trecho):
    """Retenção do ato que o próprio fecho data de um ano posterior ao da epígrafe, ou None.

    "Decreto 1798 - 25 de Junho de 2016" (codAto 221895) é o Decreto 1.798 de 2019: fecha com "Curitiba, em 25 de
    junho de 2019, 198º da Independência e 131º da República", cita lei de 2018 e é o número que falta entre os
    Decretos 1.797 e 1.799 de 2019. A fonte errou o ano no título e na linha da publicação ("... de 27 de Junho de
    2016"), então `epigrafe_desmentida` não o alcança. O fecho de ano posterior não vem de modelo antigo, que traria
    um ano anterior, e os anos das duas eras, escritos à parte, são a segunda testemunha contra a epígrafe. O ano
    dela nomearia a pasta e o arquivo. Quando o fecho tem o dia e o mês da epígrafe, `data_pelo_fecho` data o ato
    pelo fecho; senão o coletor não afirma nem o ano dela nem o do fecho, e o ato fica retido.

    Não retém o fecho de ano posterior sem as eras, nem aquele cujas eras dão o ano da epígrafe ("15 de outubro de
    2104, 193º da Independência", codAto 131075): aí o erro de digitação é do fecho. Também não retém quando outro
    fecho da página traz o ano da epígrafe, nem o fecho de ano anterior, em que a página não diz qual dos dois vale.
    """
    data = data_da_epigrafe(titulo, trecho)
    texto = limpar(trecho)
    com_eras = FECHO_COM_ERAS.findall(texto)
    if not data or not com_eras:
        return None
    dia, mes, ano, independencia, republica = com_eras[-1]
    if int(ano) <= int(data[:4]) or not 1821 + int(independencia) == int(ano) == 1888 + int(republica):
        return None
    if any(f[2] == data[:4] for f in FECHO_CURITIBA.findall(texto)):
        return None
    return {"motivo": EPIGRAFE_DE_ANO_ANTERIOR, "epigrafe": data, "fecho": f"{dia} de {mes} de {ano}"}


EPIGRAFE_FORA_DA_LISTAGEM = "epígrafe com ano diferente do da listagem e do fecho"


def epigrafe_de_ano_diferente_da_listagem(titulo, trecho, ano_da_listagem):
    """Retenção do ato que a fonte lista num ano, intitula com outro e fecha no ano da listagem, ou None.

    "Decreto 9153 - 07 de Janeiro de 2011" (codAto 58749) só é listado em 2010 e fecha com "Curitiba, em 29 de
    dezembro de 2010": o título traz a data em que o ato saiu no Diário Oficial, e os decretos de número vizinho
    (9.141 a 9.160) são de 29 de dezembro de 2010. O arquivo iria para a pasta de 2010 com a data de 2011. Com a
    listagem e o fecho contra a epígrafe, vale a data do fecho quando a publicação a acompanha (`data_pelo_fecho`);
    senão o coletor não afirma a data dela nem a do fecho, e o ato fica retido.

    Não retém quando o fecho traz o ano da epígrafe: aí é a listagem que destoa, e o ato segue como em `processar`.
    """
    data = data_da_epigrafe(titulo, trecho)
    fechos = FECHO_CURITIBA.findall(limpar(trecho))
    if not (data and fechos and ano_da_listagem) or data[:4] == ano_da_listagem:
        return None
    if fechos[-1][2] != ano_da_listagem or any(f[2] == data[:4] for f in fechos):
        return None
    return {"motivo": EPIGRAFE_FORA_DA_LISTAGEM, "epigrafe": data, "listagem": ano_da_listagem,
            "fecho": " de ".join(fechos[-1])}


def data_pelo_fecho(titulo, trecho, ano_da_listagem):
    """(data ISO, ano) do ato cuja epígrafe a própria página desmente e cujo fecho basta para datá-lo, ou None.

    São os atos de `epigrafe_de_ano_diferente_da_listagem` e de `epigrafe_de_ano_anterior_ao_fecho`, em dois casos:
    - listagem e fecho num ano, título em outro ("Decreto 9153 - 07 de Janeiro de 2011", de 29 de dezembro de 2010,
      listado só em 2010): vale a data do fecho quando a publicação vem de 0 a 60 dias depois dele (`data_do_fecho`);
    - fecho com as eras em ano posterior ao do título ("Decreto 1798 - 25 de Junho de 2016", de 2019): vale a data do
      fecho quando ele tem o dia e o mês do título, isto é, quando só o ano saiu errado, e a fonte lista o ato no ano
      do título ou no do fecho. O ato passa a ser do ano do fecho, que nomeia a pasta e o arquivo.
    Fora disso devolve None e as duas regras seguem retendo. Quem chama guarda a data do título no cabeçalho do
    arquivo, em `data_na_epigrafe_da_fonte`, como nos decretos federais e no CONFAZ; o título fica o da fonte.
    """
    na_epigrafe = data_da_epigrafe(titulo, trecho)
    if not na_epigrafe:
        return None
    if epigrafe_de_ano_diferente_da_listagem(titulo, trecho, ano_da_listagem):
        fecho = data_do_fecho(trecho)
        if fecho and str(fecho.year) == ano_da_listagem:
            return fecho.isoformat(), ano_da_listagem
    if epigrafe_de_ano_anterior_ao_fecho(titulo, trecho):
        dia, mes, ano = FECHO_COM_ERAS.findall(limpar(trecho))[-1][:3]
        mes = MESES.get(sem_acento(mes.lower()))
        if (int(dia), mes) != (int(na_epigrafe[8:10]), int(na_epigrafe[5:7])) or ano_da_listagem not in (None, na_epigrafe[:4], ano):
            return None
        try:
            fecho = dt.date(int(ano), mes, int(dia))
        except ValueError:
            return None
        if fecho <= dt.date.today():
            return fecho.isoformat(), ano
    return None


def data_sem_extenso(titulo, trecho):
    """Data do ato cuja epígrafe não a traz por extenso: a data numérica do título ("ADAPAR - 001 16/07/2025") ou,
    sem ela, a do fecho ("Curitiba, 20 de dezembro de 2021"), esta só quando a publicação vem de 0 a 60 dias depois."""
    m = re.search(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", titulo)
    if m:
        try:
            data = dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return ""
        return "" if data > dt.date.today() else data.isoformat()
    data = data_do_fecho(trecho)
    return data.isoformat() if data else ""


def data_da_epigrafe(titulo, trecho=""):
    """Data ISO da epígrafe do ato, ou "" quando não dá para afirmá-la.

    A fonte às vezes perde um dígito do ano no título da página ("Decreto 7381 - 19 de Abril de 201", publicado no
    Diário Oficial de 19 de abril de 2021; "Decreto 11318 - 10 de Outubro de 208", publicado em 11 de outubro de 2018).
    Nesse caso o dia e o mês são os da epígrafe e o ano sai da linha "Publicado no Diário Oficial nº. ... de 11 de
    Outubro de 2018" do próprio ato: o da publicação, ou o anterior (ato de dezembro publicado em janeiro), desde que o
    ano truncado seja esse ano sem um dígito e a publicação venha de 0 a 60 dias depois do ato. Quando o título também
    troca o mês ("Decreto 4042 - 21 de Janeiro de 994", publicado em 4 de outubro de 1994), vale o fecho do próprio ato,
    se tiver o dia do título e o ano que o truncado pode ser. Fora disso a data fica em branco, e a auditoria avisa.
    """
    titulo = consertar_mes(titulo)
    m = re.search(r"(\d{1,2})[º°]? ?de (\w+) (?:de )?(\d{4})", titulo) or EPIGRAFE_ANO_TRUNCADO.search(titulo)
    if not m or sem_acento(m.group(2).lower()) not in MESES:
        return data_sem_extenso(titulo, trecho)
    dia, mes, ano = int(m.group(1)), MESES[sem_acento(m.group(2).lower())], m.group(3)
    if len(ano) == 3:
        publicado = data_da_publicacao(trecho)
        if not publicado:
            return ""
        for candidato in (publicado.year, publicado.year - 1):
            if not _sem_um_digito(str(candidato), ano):
                continue
            try:
                data = dt.date(candidato, mes, dia)
            except ValueError:
                continue
            if 0 <= (publicado - data).days <= 60:
                return "" if data > dt.date.today() else data.isoformat()
        # codAto 33034: "Curitiba, em 21 de setembro de 1994", com a publicação 13 dias depois
        fecho = data_do_fecho(trecho)
        return fecho.isoformat() if fecho and fecho.day == dia and _sem_um_digito(str(fecho.year), ano) else ""
    try:
        data = dt.date(int(ano), mes, dia)
    except ValueError:
        return ""
    if data <= dt.date.today():
        return data.isoformat()
    # Ano impossível na epígrafe ("Decreto 7400 - 18 de Julho de 5017", codAto 177146): vale o fecho do próprio ato
    # ("Curitiba, em 18 de julho de 2017"), se tiver o dia e o mês da epígrafe e a publicação vier até 60 dias depois.
    fecho = data_do_fecho(trecho)
    return fecho.isoformat() if fecho and (fecho.month, fecho.day) == (mes, dia) else ""


_LISTADOS = {}  # (codTipoAto, ano) -> codAto que a listagem daquele ano traz
_LISTADOS_TRAVA = threading.Lock()


def listado_em(tipo, ano, cod):
    """A fonte lista o ato `cod` no ano `ano`? Lê a listagem daquele ano, do cache ou da fonte, uma vez só.
    Ano que a fonte não anuncia, ou cuja listagem falha, conta como não listado, sem registrar falha de índice."""
    with _LISTADOS_TRAVA:
        if (tipo, ano) not in _LISTADOS:
            pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
            html = pagina_de_anos(tipo, pasta, False)
            anuais = {a for _, a in re.findall(r"listarAtos\('(\d{4})', '(\d{4})'\)", html)}
            meses = sorted({int(m) for _, a, m in re.findall(r"listarAtosAnoMes\('(\d{4})', '(\d{4})', '(\d{1,2})'\)", html) if a == ano})
            paginas = listagem_do_ano(pasta, tipo, ano, False, meses or range(1, 13), ano in anuais, registrar=False) if ano in anuais or meses else []
            _LISTADOS[tipo, ano] = {c for c, *_ in LINHA.findall("".join(paginas))}
        return cod in _LISTADOS[tipo, ano]


def indice(refazer=False, tipos=None, anos=None):
    """Índice dos atos. `tipos` (codTipoAto) e `anos` (conjunto) limitam as páginas pedidas à fonte;
    só o índice completo é gravado em atos.json."""
    pasta = os.path.join(RAIZ_ESTADUAIS, UF, "_indice")
    arq = os.path.join(pasta, "atos.json")
    if os.path.exists(arq) and not refazer:
        return filtrar(json.load(open(arq, encoding="utf-8")), tipos, anos)
    itens = {}
    os.makedirs(pasta, exist_ok=True)
    for tipo in TIPOS:
        if tipos and tipo not in tipos:
            continue
        html = pagina_de_anos(tipo, pasta, refazer)
        anos_do_tipo = sorted({a for _, a in re.findall(r"listarAtos\('(\d{4})', '(\d{4})'\)", html)}, reverse=True)
        # Os decretos saem por listarAtosAnoMes: os doze meses e a opção 13, que é o ano inteiro.
        meses_do_tipo = {}
        for _, ano, mes in re.findall(r"listarAtosAnoMes\('(\d{4})', '(\d{4})', '(\d{1,2})'\)", html):
            meses_do_tipo.setdefault(ano, set()).add(int(mes))
        if not anos_do_tipo and not meses_do_tipo and not anos:  # um único ato (Constituição): a página já é o ato
            for cod in dict.fromkeys(re.findall(r'name="codAto" value="(\d+)"', html)):
                itens[cod, None] = {"codAto": cod, "tipo": tipo, "epigrafe": "", "ementa": "", "publicacao": ""}
        for ano in sorted(set(anos_do_tipo) | set(meses_do_tipo), reverse=True):
            if anos and int(ano) not in anos:
                continue
            meses = sorted(meses_do_tipo.get(ano) or range(1, 13))
            paginas = listagem_do_ano(pasta, tipo, ano, refazer, meses, ano in anos_do_tipo)
            # A chave leva o ano porque a fonte lista alguns atos em dois anos (o decreto republicado, no da data
            # e no da republicação); `processar` grava cada um num ano só.
            for cod, epi, ementa, pub in LINHA.findall("".join(paginas)):
                itens[cod, ano] = {"codAto": cod, "tipo": tipo, "ano": ano, "epigrafe": limpar(epi), "ementa": limpar(ementa), "publicacao": limpar(pub)}
        print(f"[{UF}] índice tipo {tipo}: {sum(1 for i in itens.values() if i['tipo'] == tipo)}", flush=True)
    lista = list(itens.values())
    if not tipos and not anos and not SEM_INDICE:
        with open(arq, "w", encoding="utf-8") as f:
            json.dump(lista, f, ensure_ascii=False)
    return lista


def pagina_do_ato(cod):
    """(HTTP, bytes, content-type) da página do ato, do cache de documentos ou da fonte; None quando a fonte
    recusa o acesso (e então liga RECUSADO). Toda resposta 200 fica no cache."""
    cache = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "documentos", cod + ".html.gz")
    if os.path.exists(cache):
        with open(cache, "rb") as f:
            return 200, gzip.decompress(f.read()), "text/html;charset=UTF-8"
    if RECUSADO.is_set():
        return None
    try:
        st, bruto, ctype = rede.get(f"{B}/exibirAto.do?action=iniciarProcesso&codAto={cod}", timeout=60, tentativas=1)
    except RuntimeError as e:
        if "HTTP Error 429" in str(e):
            RECUSADO.set()
            return None
        raise
    if st in RECUSA_HTTP:
        RECUSADO.set()
        return None
    if st == 200:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache, "wb") as f:
            f.write(gzip.compress(bruto))
    return st, bruto, ctype


def anexos_da_pagina(trecho):
    """[(codArquivoAnexado, rótulo, observação, nome do arquivo)] da tabela "ANEXOS:" da página do ato, ou None quando
    a tabela não é a que se espera (uma linha por chamada a exibirAnexo, cada código uma vez)."""
    tabela = TABELA_DE_ANEXOS.search(trecho)
    if not tabela:
        return None
    linhas = [(cod, limpar(rotulo), limpar(obs), limpar(nome)) for cod, rotulo, obs, nome in LINHA_DE_ANEXO.findall(trecho[tabela.start():])]
    chamadas = re.findall(r"exibirAnexo\((\d+)\)", trecho)
    if not linhas or [l[0] for l in linhas] != chamadas or len(set(chamadas)) != len(chamadas):
        return None
    return linhas


def arquivo_anexo(cod):
    """(HTTP, bytes) do arquivo anexo, do cache de anexos ou da fonte; None quando a fonte recusa o acesso (e então
    liga RECUSADO). Toda resposta 200 fica no cache."""
    cache = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "anexos", cod + ".gz")
    if os.path.exists(cache):
        with open(cache, "rb") as f:
            return 200, gzip.decompress(f.read())
    if RECUSADO.is_set():
        return None
    try:
        st, bruto, _ = rede.get(f"{B}/exibirAto.do?action=abrirAnexo&codArquivoAnexado={cod}", timeout=120, tentativas=1)
    except RuntimeError as e:
        if "HTTP Error 429" in str(e):
            RECUSADO.set()
            return None
        raise
    if st in RECUSA_HTTP:
        RECUSADO.set()
        return None
    if st == 200:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache, "wb") as f:
            f.write(gzip.compress(bruto))
    return st, bruto


def formato_do_arquivo(bruto):
    """ "PDF", ou o nome do que o arquivo anexo é, pelos primeiros bytes. A fonte chama de anexo em PDF também o
    documento do Word, do LibreOffice ou em RTF e a imagem solta; o nome do arquivo nem sempre diz o formato
    ("anexo52773_17935.doc" é RTF)."""
    if b"%PDF-" in bruto[:1024]:
        return "PDF"
    if bruto.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        return "documento do Office 97-2003"
    if bruto.startswith(b"PK\x03\x04"):
        return "documento em ZIP do Office ou do LibreOffice"
    if bruto.startswith(b"{\\rtf"):
        return "documento RTF"
    for assinatura, nome in ((b"\xff\xd8\xff", "JPEG"), (b"\x89PNG\r\n\x1a\n", "PNG"), (b"II*\x00", "TIFF"),
                             (b"MM\x00*", "TIFF"), (b"GIF8", "GIF")):
        if bruto.startswith(assinatura):
            return "imagem " + nome
    return "de formato não reconhecido"


def transcrever_anexos(anexos, pendente=False):
    """(seções em Markdown, descrição dos transcritos para o cabeçalho, None, pendentes) com a camada textual de
    cada PDF anexo; ou (None, None, motivo, None) quando um deles não dá transcrição fiel; ou None quando a fonte
    recusa o acesso.

    Com `pendente`, o arquivo sem transcrição fiel não retém o ato: ganha uma seção que só o identifica e entra em
    `pendentes`, uma lista de {codArquivoAnexado, nome, sha256, motivo, detalhe}. O arquivo que a fonte não entrega,
    ou entrega vazio, retém o ato nos dois modos: sem os bytes não há o que identificar.

    O arquivo que não é PDF não passa pelo inventário de imagens, que só lê PDF e o daria por "inconclusivo": o documento
    do Word ou do LibreOffice é transcrito por word_fiel; do que sobra, o motivo diz que não é PDF e o detalhe, o que é."""
    secoes, nomes, de_texto, pendentes = [], [], [], []
    for cod, rotulo, obs, nome in anexos:
        resposta = arquivo_anexo(cod)
        if resposta is None:
            return None
        st, bruto = resposta
        if st != 200:
            return None, None, {"motivo": "anexo em PDF não entregue pela fonte", "codArquivoAnexado": cod, "http": st}, None
        if not bruto:
            return None, None, {"motivo": ANEXO_VAZIO, "codArquivoAnexado": cod}, None
        falha, formato, fontes = None, formato_do_arquivo(bruto), ()
        if formato != "PDF":
            try:
                transcricao, com_imagem = word_fiel.markdown_fiel(bruto)
                if com_imagem:
                    raise word_fiel.NaoTranscrito("documento com imagem ou objeto")
            except word_fiel.NaoTranscrito as e:
                detalhe = f"{formato}: {e}" if word_fiel.formato(bruto) in ("doc", "docx", "odt") else formato
                falha = {"motivo": SEM_TRANSCRICAO_FIEL + NAO_E_PDF, "detalhe": detalhe, "codArquivoAnexado": cod}
        else:
            try:
                # qualquer outra imagem no PDF (quadro escaneado, mapa, brasão) pede conferência visual
                conferir_visuais_pdf(bruto, DIMENSOES_DE_INTERFACE, HASHES_DE_INTERFACE)
                legivel, fontes = completar_mapa(bruto)
                transcricao, _ = extrair_camada_textual(legivel)
            except (ValueError, OSError, subprocess.SubprocessError) as e:
                # o motivo vai sem o detalhe variável (a linha do inventário de imagens), para os casos se agruparem
                falha = {"motivo": SEM_TRANSCRICAO_FIEL + str(e).split(":")[0][:120],
                         "detalhe": re.sub(r"\s+", " ", str(e))[:200], "codArquivoAnexado": cod}
        if falha and not pendente:
            return None, None, falha, None
        sha = hashlib.sha256(bruto).hexdigest()
        titulo = rotulo if rotulo and rotulo != nome else "arquivo anexo"
        cabeca = (f"## Anexo da fonte: {titulo}\n\n" + (f"{obs}\n\n" if obs else "")
                  + f"Arquivo `{nome}` do sistema da Casa Civil (codArquivoAnexado {cod}, SHA-256 `{sha}`)")
        if falha:
            razao = falha["motivo"][len(SEM_TRANSCRICAO_FIEL):]
            if razao == NAO_E_PDF:
                razao = f"o arquivo é {formato}, não PDF"
            secoes.append(f"{cabeca}, sem transcrição neste arquivo: {razao}.")
            pendentes.append({"codArquivoAnexado": cod, "nome": nome, "sha256": sha, "motivo": falha["motivo"],
                              "detalhe": falha.get("detalhe", ""), "razao": razao})
            continue
        if fontes:
            cabeca += (". O PDF não traz o mapa de caracteres " + ("da fonte " if len(fontes) == 1 else "das fontes ") + " e ".join(fontes)
                       + ": as letras vêm do contorno dos glifos, igual ao de outros anexos do mesmo sistema que trazem o mapa")
        secoes.append(f"{cabeca}.\n\n" + transcricao.rstrip("\n"))
        (nomes if formato == "PDF" else de_texto).append(f"{nome} (sha256 {sha})")
    descricao = "; ".join(
        f"{len(lista)} {'arquivo' if len(lista) == 1 else 'arquivos'} {qual}: " + "; ".join(lista)
        for lista, qual in ((nomes, "em PDF, pela camada textual"), (de_texto, "do Word ou do LibreOffice, pelo texto do documento")) if lista)
    return secoes, descricao, None, pendentes


def anotar_anexo_pendente(registro):
    """Anota em estaduais/PR/_anexos_pendentes.jsonl o ato gravado sem algum anexo (uma linha por arquivo, por caminho)."""
    arq = os.path.join(RAIZ_ESTADUAIS, UF, ANEXOS_PENDENTES)
    with _PENDENTES_TRAVA:
        linhas = []
        if os.path.exists(arq):
            with open(arq, encoding="utf-8") as f:
                linhas = [l for l in f.read().splitlines() if l.strip() and json.loads(l)["path"] != registro["path"]]
        linhas.append(json.dumps(registro, ensure_ascii=False, sort_keys=True))
        with open(arq + ".tmp", "w", encoding="utf-8") as f:
            f.write("".join(l + "\n" for l in sorted(linhas, key=lambda l: json.loads(l)["path"])))
        os.replace(arq + ".tmp", arq)


def itens_avulsos(cods):
    """Itens de índice montados da página de cada ato, para os que nenhuma listagem entrega (junho de 1954).
    Devolve (itens, codAto sem ato): a fonte responde 200 com a página em branco para o codAto que não existe."""
    itens, sem_ato = [], []
    for cod in cods:
        resposta = pagina_do_ato(cod)
        if resposta is None:
            raise RuntimeError("fonte recusou acesso; coleta interrompida")
        st, bruto, ctype = resposta
        html = decodificar(bruto, ctype) if st == 200 else ""
        tipo = re.search(r'name="codTipoAto" value="(\d+)"', html)
        epigrafe = limpar((re.search(r"<h3>(.*?)</h3>", html, re.S) or ["", ""])[1])
        ano = re.search(r" de (\d{4})$", epigrafe)
        if not tipo or tipo.group(1) not in TIPOS or not ano:
            sem_ato.append(cod)
            continue
        ementa = re.search(r"S[úu]mula:</b>\s*<a[^>]*>(.*?)</a>", html, re.S)
        itens.append({"codAto": cod, "tipo": tipo.group(1), "ano": ano.group(1), "epigrafe": epigrafe,
                      "ementa": limpar(ementa.group(1)) if ementa else "", "publicacao": ""})
    return itens, sem_ato


def processar(it):
    pasta, nome, prefixo = TIPOS[it["tipo"]]
    url = f"{B}/exibirAto.do?action=iniciarProcesso&codAto={it['codAto']}"  # o mesmo endereço pedido em pagina_do_ato
    epi = it.get("epigrafe") or ""
    # dia 1º vem com ordinal; às vezes falta o "de" antes do ano ("Decreto 7092 - 16 de agosto 2024") ou o espaço depois
    # do dia ("Decreto 8884 - 29de Novembro de 2010"); o número vale mesmo quando a fonte perdeu um dígito do ano
    # ("Decreto 7381 - 19 de Abril de 201"), mas esse ano não nomeia pasta
    epi = consertar_mes(epi)
    num = NUMERO_EPIGRAFE.search(epi) or NUMERO_EPIGRAFE_ANO_TRUNCADO.search(epi)
    ano = it.get("ano") or (num.group(4) if num and len(num.group(4)) == 4 else "sem-ano")
    numero_impresso = num.group(1) if num else numero_de_reserva(epi)  # fora do padrão: ver NUMERO_DE_RESERVA
    numero = numero_impresso.replace(".", "") or "sn"
    slug = f"{prefixo}-{numero}-{ano}-id{it['codAto']}"
    md, fonte = caminhos(UF, pasta, ano, slug)
    if os.path.exists(md):
        return "pulado", None
    resposta = pagina_do_ato(it["codAto"])
    if resposta is None:
        return "bloqueado", None
    st, bruto, ctype = resposta
    if st != 200:
        return "sem_texto", {"codAto": it["codAto"], "http": st}
    html = decodificar(bruto, ctype)
    ini = html.find("<h3>")
    fim = html.find("</form>", ini)
    if ini < 0:
        return "sem_texto", {"codAto": it["codAto"], "motivo": "sem texto"}
    trecho = html[ini : fim if fim > 0 else None]
    titulo = limpar(re.search(r"<h3>(.*?)</h3>", trecho, re.S).group(1)) or epi
    do_titulo = ano_da_epigrafe(titulo)
    if it.get("ano") and do_titulo and do_titulo != it["ano"]:
        # A listagem deste ano traz um ato que a própria página data de outro: republicação, ou erro de digitação
        # na listagem (Lei 20941, de 2021, listada também em 2010). Se a fonte o lista no ano da página, é lá que
        # ele entra; se não, fica aqui, a menos que outro ano em que também apareça já o tenha gravado.
        if listado_em(it["tipo"], do_titulo, it["codAto"]):
            return "pulado", None
        if glob.glob(os.path.join(os.path.dirname(os.path.dirname(md)), "*", f"*-id{it['codAto']}.md")):
            return "pulado", None
    desmentida = epigrafe_desmentida(titulo, trecho)
    pelo_fecho = None if desmentida else data_pelo_fecho(titulo, trecho, it.get("ano"))
    if not desmentida and not pelo_fecho:
        desmentida = (epigrafe_de_ano_anterior_ao_fecho(titulo, trecho)
                      or epigrafe_de_ano_diferente_da_listagem(titulo, trecho, it.get("ano")))
    if desmentida:
        return "sem_texto", {"codAto": it["codAto"], **desmentida}
    if pelo_fecho and pelo_fecho[1] != ano:
        # O ato é do ano do fecho: muda de pasta e de nome. O lote do ano em que a fonte o lista o reconhece pelo codAto.
        ano = pelo_fecho[1]
        slug = f"{prefixo}-{numero}-{ano}-id{it['codAto']}"
        md, fonte = caminhos(UF, pasta, ano, slug)
        if os.path.exists(md):
            return "pulado", None
    secoes, anexos_transcritos, anexos_pendentes = [], "", []
    if "exibirAnexo(" in trecho:  # a lei remete a anexos em PDF (tabelas, mapas), que não estão no HTML do ato
        if not COM_ANEXOS:
            return "sem_texto", {"codAto": it["codAto"], "motivo": ANEXOS_NAO_COLETADOS}
        anexos = anexos_da_pagina(trecho)
        if anexos is None:
            return "sem_texto", {"codAto": it["codAto"], "motivo": "tabela de anexos da página não reconhecida"}
        transcritos = transcrever_anexos(anexos, ANEXO_PENDENTE)
        if transcritos is None:
            return "bloqueado", None
        secoes, anexos_transcritos, falha, anexos_pendentes = transcritos
        if falha:
            return "sem_texto", {"codAto": it["codAto"], **falha}
        trecho = trecho[: TABELA_DE_ANEXOS.search(trecho).start()]  # a tabela é da interface: o anexo entra transcrito
    corpo = html_para_md(trecho)
    if len(re.sub(r"\W", "", corpo)) < 40:
        return "sem_texto", {"codAto": it["codAto"], "motivo": "texto vazio"}
    if secoes:
        corpo = corpo.rstrip("\n") + "\n\n" + "\n\n".join(secoes) + "\n"
    data = data_da_epigrafe(titulo, trecho)
    meta = [
        ("titulo", titulo),
        ("uf", UF),
        ("tipo", nome),
        ("numero", numero_impresso),
        ("data", pelo_fecho[0] if pelo_fecho else data),
        ("ementa", it.get("ementa") or ""),
        ("versao_texto", "compilada (Casa Civil do Paraná)"),
        ("fonte", url),
    ]
    if pelo_fecho:  # a redação da fonte fica no título e no corpo; o cabeçalho diz qual data ela traz
        meta.insert(5, ("data_na_epigrafe_da_fonte", data))
    if anexos_transcritos:
        meta.insert(-1, ("anexos_transcritos", anexos_transcritos))
    if anexos_pendentes:
        n = len(anexos_pendentes)
        meta.insert(-1, ("anexos_nao_transcritos",
                         f"{n} {'arquivo anexo' if n == 1 else 'arquivos anexos'} sem transcrição neste arquivo: " + "; ".join(
                             f"{a['nome']} (sha256 {a['sha256']}; {a['razao']})" for a in anexos_pendentes)))
    gravar(md, fonte, trecho, meta, f"# {titulo}\n\n{corpo}")
    if anexos_pendentes:
        anotar_anexo_pendente({"path": "estaduais/" + os.path.relpath(md, RAIZ_ESTADUAIS).replace(os.sep, "/"),
                               "codAto": it["codAto"], "fonte": url, "sha256_html": hashlib.sha256(bruto).hexdigest(),
                               "anexos": [{k: v for k, v in a.items() if k != "razao"} for a in anexos_pendentes]})
    return "ok", None


def conferir(itens):
    """Fecha o recorte contra o índice, sem coletar: cada ato tem de ter markdown, linha de retenção em
    `_falhas.jsonl` ou pertencer a outro ano (ver `processar`). Devolve o relatório; `pendencias` diz se o lote
    ainda não fecha. Lê só o que já está em disco, salvo a listagem de outro ano que ainda não esteja no cache."""
    retidos, erros, repetidas = set(), [], 0
    falhas = os.path.join(RAIZ_ESTADUAIS, UF, "_falhas.jsonl")
    if os.path.exists(falhas):
        with open(falhas, encoding="utf-8") as f:
            for linha in f:
                reg = json.loads(linha) if linha.strip() else {}
                if reg.get("status") == "erro":  # falha de rede: some ao repetir a coleta, não é retenção
                    erros += re.findall(r"'codAto': '(\d+)'", reg.get("item", ""))
                elif reg.get("codAto"):
                    repetidas += reg["codAto"] in retidos
                    retidos.add(reg["codAto"])
    gravados = {}  # codTipoAto -> codAto com markdown, em qualquer ano
    for tipo in {i["tipo"] for i in itens}:
        nomes = glob.glob(os.path.join(RAIZ_ESTADUAIS, UF, TIPOS[tipo][0], "*", "*-id*.md"))
        gravados[tipo] = {n.rsplit("-id", 1)[1][:-3] for n in nomes}
    rel = {"indice": 0, "md": 0, "retidos": 0, "de_outro_ano": [], "faltando": []}
    for cod, tipo, ano in sorted({(i["codAto"], i["tipo"], i.get("ano")) for i in itens}, key=lambda t: int(t[0])):
        rel["indice"] += 1
        if cod in gravados[tipo]:
            rel["md"] += 1
        elif cod in retidos:
            rel["retidos"] += 1
        else:
            cache = os.path.join(RAIZ_ESTADUAIS, UF, "_indice", "documentos", cod + ".html.gz")
            do_titulo = None
            if ano and os.path.exists(cache):
                st, bruto, ctype = pagina_do_ato(cod)
                h3 = re.search(r"<h3>(.*?)</h3>", decodificar(bruto, ctype), re.S)
                do_titulo = ano_da_epigrafe(limpar(h3.group(1))) if h3 else None
            if do_titulo and do_titulo != ano and listado_em(tipo, do_titulo, cod):
                rel["de_outro_ano"].append(cod)
            else:
                rel["faltando"].append(cod)
    do_recorte = {i["codAto"] for i in itens}
    rel["erros_de_rede"] = sorted(set(erros) & do_recorte, key=int)
    rel["retencoes_repetidas"] = repetidas
    rel["pendencias"] = bool(rel["faltando"] or rel["erros_de_rede"])
    return rel


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=f"Coletor da legislação de {UF} (Casa Civil)")
    parser.add_argument("--refazer", action="store_true", help="Baixa de novo as páginas do índice")
    parser.add_argument("--tipo", type=str, help="Pasta ou codTipoAto, separados por vírgula, ex: leis-ordinarias ou 1,3")
    parser.add_argument("--anos", type=str, help="Ano ou intervalo, ex: 2024 ou 2020-2026")
    parser.add_argument("--rps", type=float, default=1.0, help="Requisições por segundo (padrão 1)")
    parser.add_argument("--workers", type=int, default=3, help="Textos em paralelo (padrão 3)")
    parser.add_argument("--so-indice", action="store_true", help="Só monta o índice do recorte, sem baixar os textos")
    parser.add_argument("--atos", type=str, help="codAto separados por vírgula, no lugar do índice: atos que a listagem não entrega")
    parser.add_argument("--conferir", action="store_true", help="Não coleta: confere o recorte contra markdown e _falhas.jsonl")
    parser.add_argument("--anexos", action="store_true",
                        help="Pede os arquivos anexos dos atos e transcreve a camada textual dos PDF, em vez de reter o ato")
    parser.add_argument("--anexo-pendente", action="store_true",
                        help="Com --anexos: grava o ato sem o anexo que não dá transcrição fiel e o anota como pendência, em vez de reter o ato")
    parser.add_argument("limite", nargs="?", type=int, default=None, help="Máximo de itens a processar")
    args = parser.parse_args(argv)
    if args.rps != 1.0:
        rede.limite = Limitador(args.rps)
    if args.anexo_pendente and not args.anexos:
        parser.error("--anexo-pendente só vale com --anexos")
    global COM_ANEXOS, ANEXO_PENDENTE
    COM_ANEXOS, ANEXO_PENDENTE = args.anexos, args.anexo_pendente
    try:
        tipos = codigos_de_tipo(args.tipo) if args.tipo else None
        anos = faixa_de_anos(args.anos) if args.anos else None
    except ValueError as e:
        sys.exit(f"[{UF}] {e}")
    sem_ato = []
    try:
        if args.atos:
            cods = [c.strip() for c in args.atos.split(",") if c.strip()]
            if not all(c.isdigit() for c in cods):
                sys.exit(f"[{UF}] --atos espera codAto numéricos separados por vírgula")
            itens, sem_ato = itens_avulsos(list(dict.fromkeys(cods)))
            itens = filtrar(itens, tipos, anos)
        else:
            itens = indice(refazer=args.refazer, tipos=tipos, anos=anos)
    except (RuntimeError, OSError) as e:  # OSError cobre a fonte fora do ar (HTTP 503, tempo esgotado, DNS)
        sys.exit(f"[{UF}] {e}. O índice guarda as páginas já baixadas: rode de novo mais tarde, com --rps menor.")
    itens.sort(key=lambda i: (i.get("ano") or "", int(i["codAto"])), reverse=True)
    print(f"[{UF}] {len(itens)} normas no recorte do índice", flush=True)
    sem_indice = ""
    if SEM_INDICE:
        sem_indice = (f"[{UF}] a fonte não entregou a listagem de: {recortes_sem_indice()}. Esses recortes ficaram fora do "
                      "índice e não foram guardados em _indice; rode de novo para pedi-los outra vez.")
        if not args.so_indice:
            print(sem_indice, flush=True)
    if args.conferir:
        rel = conferir(itens)
        print(f"[{UF}] conferência: {rel['indice']} atos no índice = {rel['md']} com markdown + {rel['retidos']} retidos em "
              f"_falhas.jsonl + {len(rel['de_outro_ano'])} de outro ano + {len(rel['faltando'])} faltando", flush=True)
        for rotulo, chave in (("faltando", "faltando"), ("de outro ano", "de_outro_ano"), ("com erro de rede em _falhas.jsonl", "erros_de_rede")):
            if rel[chave]:
                print(f"[{UF}] {rotulo}: {', '.join(rel[chave][:40])}{' ...' if len(rel[chave]) > 40 else ''}", flush=True)
        if rel["retencoes_repetidas"]:
            print(f"[{UF}] {rel['retencoes_repetidas']} linha(s) de retenção repetida(s) em _falhas.jsonl", flush=True)
        if rel["pendencias"]:
            sys.exit(f"[{UF}] o recorte não fecha: repita a coleta e tire de _falhas.jsonl as linhas com status 'erro'.")
    elif not args.so_indice:
        if args.limite:
            itens = itens[: args.limite]
        executar(UF, itens, processar, workers=args.workers)
        if RECUSADO.is_set():
            sys.exit(f"[{UF}] a fonte recusou o acesso (HTTP 401, 403 ou 429); coleta interrompida sem registrar falha nos itens "
                     "restantes. Rode de novo mais tarde, com --rps menor.")
    if sem_indice:
        sys.exit(sem_indice)
    if sem_ato:
        sys.exit(f"[{UF}] a fonte não tem ato nestes codAto: {', '.join(sem_ato)}")


if __name__ == "__main__":
    main()
