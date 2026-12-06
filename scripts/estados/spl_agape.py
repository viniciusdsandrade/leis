"""Sistema de legislação usado pela ALES (ES) e pela ALESE (SE): as mesmas páginas ASP.NET.

Índice: `consulta-tipo.aspx` diz quantas normas há de cada espécie e em que anos; `consulta-legislacao.aspx?tipo=T&ano=A`
as lista em cartões, cem por página (postback), com código, título, data, situação e ementa. Cada ano fica em
`estaduais/<UF>/_indice/listagem/`. A exportação em CSV, que este coletor usava, não escapa as aspas da ementa ('Altera o
"caput" do art. 62, da Lei...'): as colunas se deslocavam, o código saía errado e a página que perdia uma linha encerrava
a listagem do ano. Ano sem cartão, página incompleta no meio da lista e código repetido são listagem incompleta, que se
pede de novo.

Texto: o arquivo `/Arquivo/Documents/legislacao/html/...` que a página da norma (`norma.aspx?id=N`) liga; sem ligação
nenhuma, o nome pelo padrão `<prefixo><número><ano>.html`. É HTML do Word, com a redação anterior tachada. Os decretos
legislativos e as resoluções desde 2018 só têm o arquivo: PDF feito do Word e assinado digitalmente (`pdf_com_carimbo`), DOC
ou DOCX (`word_fiel`).

Travas, todas com o motivo em `estaduais/<UF>/_falhas.jsonl`: norma sem texto, caractere que a decodificação não reconhece,
recurso que o Markdown não representa (lista numerada, objeto), trecho oculto, epígrafe de outra norma, data fora do ano,
diferença entre o texto visível da fonte e o do Markdown (letras, números, sinais e pontuação) e diferença no alcance do
tachado. A imagem que não é brasão, logotipo nem selo não retém o ato: ele entra com o texto, e a imagem vai para
`_anexos_pendentes.jsonl` e para o registro de pendências de integralidade.

    python3 -I scripts/estados/spl_agape.py ES|SE --listar [--relistar]          # só o índice
    python3 -I scripts/estados/spl_agape.py ES|SE [--tipos 2,3,4] [--anos 1983-1990] [--max N] [--rps 1] [--so-cache]
"""
import argparse
import base64
import collections
import concurrent.futures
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

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import releitura  # noqa: E402
from comum import RAIZ_ESTADUAIS, Rede, cabecalho, caminhos, decodificar, gravar, html_para_md  # noqa: E402
from datas import data_do_texto  # noqa: E402
from pdf_com_carimbo import texto_sem_carimbo  # noqa: E402
from pdf_texto_fiel import estado_das_imagens, imagens_alem_de  # noqa: E402
from pe_fidelidade_visivel import texto_visivel_html  # noqa: E402
from tachado import marcado_na_fonte, so_letras, tachado_do_markdown, tachado_do_word, tachado_explicito, tachado_que_aparece  # noqa: E402
from word_fiel import NaoTranscrito, formato, html_fiel  # noqa: E402

AGENTE = "Mozilla/5.0 (compatible; coletor/1.0)"
LEI = r"LEI(?! COMPLEMENTAR| DELEGADA)"
EMENDA = r"EMENDA(?: À)? CONSTITU(?:CIONAL|IÇÃO)"
RESOLUCAO = r"RESOLU[CÇ][AÃ]O"
CONFIG = {  # tipo na fonte -> (pasta, nome, prefixos do nome do arquivo na fonte, começo da epígrafe)
    "ES": {
        "base": "https://www3.al.es.gov.br",
        "tipos": {
            "1": ("constituicao", "Constituição Estadual", ["CON", "CE"], ""),
            "2": ("emendas-constitucionais", "Emenda Constitucional", ["EMC", "EC"], EMENDA),
            "4": ("leis-complementares", "Lei Complementar", ["LEC", "LC"], "(?:LEI ?)?COMPLEMENTAR"),
            "3": ("leis-ordinarias", "Lei Ordinária", ["LEI"], LEI),
            "8": ("leis-delegadas", "Lei Delegada", ["LED", "LD"], "LEI DELEGADA"),
            "5": ("decretos-legislativos", "Decreto Legislativo", ["DEL", "DL"], "DECRETO[ -]LEGISLATIVO(?: ?[–-])?"),
            "7": ("resolucoes", "Resolução", ["RES", "R"], RESOLUCAO),
            # ficam de fora, de propósito: 10 (Ato Administrativo, interno da Casa), 18 (acórdão da Procuradoria) e os
            # decretos do Executivo (6, 9, 11 e 12), que a Casa só indexa: 28 de 28 conferidos não têm texto
        },
    },
    "SE": {
        "base": "https://aleselegis.al.se.leg.br",
        "tipos": {
            "1": ("constituicao", "Constituição Estadual", ["CE"], ""),
            "2": ("emendas-constitucionais", "Emenda Constitucional", ["EC", "E"], EMENDA),
            "3": ("leis-complementares", "Lei Complementar", ["C", "LC"], "LEI COMPLEMENTAR"),
            "4": ("leis-ordinarias", "Lei Ordinária", ["L", "LEI"], LEI),
            "7": ("decretos-lei", "Decreto-Lei", ["DL"], "DECRETO[ –-]LEI"),
            "8": ("leis-delegadas", "Lei Delegada", ["LD"], "LEI DELEGADA"),
            "6": ("resolucoes", "Resolução", ["RES", "R"], RESOLUCAO),
        },
    },
}
NOME_NO_TITULO = {("ES", "2"): "Emenda à Constituição Estadual"}  # como a listagem as chama
VERSAO_HTML = "HTML do sistema de legislação da Assembleia (compilado quando disponível)"
VERSAO_ARQUIVO = "arquivo ({}) do sistema de legislação da Assembleia (texto original)"
# Por UF e código, onde a listagem ou o texto da fonte erra, conferido com o texto, o nome do arquivo na fonte e as normas
# vizinhas. "numero", "ano" e "tipo": o certo, que a listagem erra; o arquivo já publicado muda de nome ou de pasta com eles.
# "epigrafe": como o texto a traz, com o erro de digitação; "sem_epigrafe": o texto começa sem ela. "ano_do_texto_errado": a
# epígrafe e o fecho da lei de janeiro trazem o ano anterior. "data": a certa, do fecho. "texto_em": o arquivo do texto, quando a
# página liga o de outra norma. "texto_de_outra": a norma de que é o texto da página, com a epígrafe no número desta. "do_word": ver
# tachado_do_word. "observacao": o que vai para o cabeçalho.
CONFERIDAS = {
    "ES": {
        "5602": {"data": "1953-08-11"},
        "11692": {"ano_do_texto_errado": True},
        "11693": {"ano_do_texto_errado": True},
        "12131": {"ano_do_texto_errado": True},
        "13288": {"ano_do_texto_errado": True},
        "36729": {"ano_do_texto_errado": True},
        "5153": {"numero": "280"},  # 254/1949, que é outra lei
        "7651": {"ano": "1972"},
        "7659": {"ano": "1972"},
        "7864": {"ano": "1974"},
        "8908": {"ano": "1987"},  # 1978
        "8978": {"numero": "4072"},  # 4072-1988
        "11453": {"ano": "2000"},
        "11642": {"ano": "1993"},  # 1983
        # Assinadas num ano e publicadas no seguinte: ficam no ano da listagem, como as outras 348. A primeira coleta as pôs no
        # ano da epígrafe, e a releitura só muda de pasta a norma que está aqui.
        "8129": {"ano": "1979"},  # 3.224, de 25/7/1978, publicada em 10/1/1979
        "8293": {"ano": "1981"},  # 3.396, de 18/12/1980, publicada em 26/6/1981
        "8532": {"ano": "1984"},  # 3.626, de 28/12/1983, publicada em 15/8/1984
        "8600": {"ano": "1985"},  # 3.694, de 3/12/1984, publicada em 1º/6/1985
        "8601": {"ano": "1985"},  # 3.695, de 11/12/1984, publicada em 5/6/1985
        "8602": {"ano": "1985"},  # 3.696, de 11/12/1984, publicada em 5/6/1985
        "9085": {"ano": "1989"},  # 4.179, de 22/11/1988, publicada em 16/5/1989
        "99294": {"tipo": "3", "numero": "3196", "observacao": "A listagem da fonte a dá como lei complementar sem número; a mesma lei está no código "
                  "8101, em compilação mais recente."},
        "6883": {"sem_epigrafe": True, "data": "1964-03-23", "observacao": "O texto da fonte começa sem a epígrafe."},
        "7294": {"epigrafe": "Nº 2.391, DE 20 DE JANEIRO DE 1969"},
        "8628": {"epigrafe": "LEI Nº 3.722, DE 20 DE MAIO DE 1985",
                 "observacao": "A epígrafe do texto diz “Lei nº 3.722”; a listagem da fonte, lei complementar."},
        "9158": {"epigrafe": "LEI COMPLEMENTAR Nº 4.252",
                 "observacao": "A epígrafe do texto diz “Lei Complementar nº 4.252”; a listagem da fonte, lei ordinária."},
        "39137": {"epigrafe": "Admite na Ordem do Mérito “RESOLUÇÃO Nº 6.145, de 27 de maio de 2019"},
        "81460": {"epigrafe": "LEI Nº 11.7774, de 3 de janeiro de 2023"},
        "113001": {"epigrafe": "LEI Nº 12.9523 DE 25 de setembro de 2026"},
        "40020": {"data": "2019-09-16", "observacao": "A epígrafe do texto traz o ano de 2015; o fecho e a publicação são de 2019."},
        # a data do texto não cabe entre as das normas vizinhas; a do fecho ou a da publicação, que o próprio texto cita, cabe
        "5877": {"data": "1955-12-20"},  # o fecho de 22 é o da sanção
        "6292": {"data": "1958-12-31"},
        "6513": {"data": "1961-10-17"},  # "DE 17DE OUTUBRO"
        "7762": {"data": "1974-01-07"},
        "7763": {"data": "1974-01-07"},
        "7764": {"data": "1974-01-07"},
        "7765": {"data": "1974-01-07"},
        "7766": {"data": "1974-01-07"},
        "7767": {"data": "1974-01-07"},
        "7768": {"data": "1974-01-07"},
        "7771": {"data": "1974-01-11", "ano": "1974"},
        "7772": {"data": "1974-01-11"},
        "7773": {"data": "1974-01-22"},
        "7789": {"data": "1974-05-28"},
        "9532": {"data": "1991-06-13", "ano": "1991"},
        "10350": {"data": "1997-01-23"},
        "10351": {"data": "1997-01-23"},
        "10352": {"data": "1997-01-20"},
        "10632": {"data": "1998-03-17"},
        "10721": {"data": "2000-01-05"},
        "11216": {"data": "1989-03-20"},
        "11710": {"data": "1995-04-04", "ano": "1995"},
        "11749": {"data": "1999-11-22", "ano": "1999", "observacao": "A epígrafe e o fecho do texto trazem a data 1995-05-18; o número da lei e a publicação, "
                  "em 23/11/99, são de 1999, e outros atos a citam com a data 22/11/1999."},
        "11753": {"data": "1999-07-15"},
        "11805": {"data": "1997-10-16", "ano": "1997"},
        "11806": {"data": "1997-11-21", "ano": "1997"},
        "11839": {"data": "1998-08-03"},
        "12900": {"data": "1973-06-05"},
        "12921": {"data": "1973-12-17", "observacao": "A epígrafe e o fecho do texto trazem a data 1973-03-15; o número da resolução é de dezembro: a data do "
                  "cabeçalho é a da listagem da fonte."},
        "12998": {"data": "1983-01-04", "ano": "1983"},
        "17249": {"data": "1991-12-31"},
        "17261": {"data": "1993-09-21"},
        "17262": {"data": "1993-09-21"},
        "17277": {"data": "1994-12-30"},
        "19862": {"data": "2004-01-05", "ano": "2004"},
        "30374": {"data": "2012-08-27"},  # publicada em 28/08, com a vizinha de 27
        "31694": {"data": "2013-10-25"},
        "31843": {"data": "2013-12-09"},
        "32559": {"data": "2014-11-28"},
        "34601": {"data": "2016-06-27", "ano": "2016"},  # a listagem dá 2017, e o texto, 2016
        "34602": {"data": "2016-06-27", "ano": "2016"},
        "34628": {"data": "2016-06-27", "ano": "2016"},
        "34718": {"data": "2017-06-06", "observacao": "O fecho do texto traz o ano de 2016; a publicação e os decretos vizinhos são de 2017."},
        "36669": {"data": "2018-06-27"},
        "38282": {"ano": "2018", "observacao": "A epígrafe do texto traz o ano “2012018”; o fecho e a listagem da fonte dão 2018-12-04."},
        "39616": {"data": "2018-06-27"},
        "39791": {"data": "2018-12-10"},
        "39935": {"data": "2019-08-20"},
        "39936": {"data": "2019-08-20"},
        "89208": {"data": "2021-10-19"},
        "89679": {"data": "2021-10-14"},
        "88897": {"data": "2021-11-12"},
        "102586": {"data": "2025-05-09"},  # o fecho é o da republicação
        "5716": {"data": "1954-12-17"},
        "8737": {"data": "1985-12-30"},
        "8738": {"data": "1985-12-30"},
        "9265": {"data": "1990-04-02"},
        "9449": {"data": "1991-07-23"},
        "9459": {"data": "1991-07-23"},
        "9686": {"observacao": "A epígrafe e o fecho do texto trazem a data 1993-01-11; a publicação é de 12/02/93, e as leis vizinhas, de 19/01 e 15/03/93."},
        "9727": {"data": "1993-08-27"},  # "27DE AGOSTO", como em 11581, 16336, 17196, 17197 e 23098
        "9894": {"data": "1994-12-26", "observacao": "A epígrafe e o fecho do texto trazem a data 1994-11-26; a publicação é de 27/12/94, e as leis vizinhas, de "
                 "dezembro. Outras leis a citam com a data 07/12/94."},
        "10262": {"data": "1994-06-30"},
        "10270": {"data": "1994-05-31"},
        "10271": {"data": "1994-05-26"},
        "10317": {"observacao": "A epígrafe e o fecho do texto trazem a data 1994-01-04; a publicação é de 31/01/94, e as leis vizinhas, de 19 e 26/01/94."},
        "10318": {"data": "1994-01-20"},
        "10325": {"observacao": "A epígrafe e o fecho do texto trazem a data 1994-01-04; a publicação é de 21/01/94, e leis vizinhas são de 19 e 20/01/94."},
        "10326": {"observacao": "A epígrafe e o fecho do texto trazem a data 1994-01-04; a publicação é de 21/01/94, e leis vizinhas são de 19 e 20/01/94."},
        "10327": {"data": "1994-01-19", "observacao": "A epígrafe e o fecho do texto trazem a data 1994-01-04; a Lei nº 5.318/1996 a cita com a data "
                  "19/01/1994, e a publicação é de 21/01/94."},
        "10329": {"data": "1994-01-19"},
        "10402": {"data": "1998-08-03"},
        "10770": {"data": "2000-03-22"},
        "11063": {"data": "1999-04-15"},
        "11070": {"data": "1999-04-15"},
        "11409": {"data": "2000-01-20"},
        "11494": {"observacao": "A epígrafe e o fecho do texto trazem a data 2000-06-23; a publicação é de 14/07/2000, e as leis vizinhas, de 11 e 26/07/2000."},
        "11581": {"data": "2000-06-29"},
        "11761": {"observacao": "A epígrafe do texto traz a data 2000-05-12; a lei, publicada em 31/03/2000, foi reproduzida em 15/05 e 13/06/2000, e as leis vizinhas "
                  "são de 29/03 e 03/04/2000."},
        "11824": {"data": "1998-01-12"},
        "12700": {"data": "2001-08-01"},
        "12728": {"data": "2001-09-05"},
        "13582": {"data": "2002-04-10"},
        "16336": {"data": "2002-10-11"},
        "16714": {"data": "2002-05-16"},
        "17196": {"data": "1983-12-05"},
        "17197": {"data": "1983-12-07"},
        "20735": {"data": "2005-03-31"},
        "23098": {"data": "2006-01-17"},
        "24873": {"data": "2007-09-25"},
        "36887": {"data": "2018-12-03"},
        "78573": {"data": "2021-06-09", "observacao": "O texto da página é o da republicação, de 22/07/2021; a lei é de 09/06/2021, segundo a listagem da fonte e as leis "
                  "vizinhas."},
        "99472": {"data": "2024-10-21"},
        "109108": {"observacao": "A epígrafe do texto traz o ano “20216”; o fecho e a listagem da fonte dão 2026-03-16."},
        # a data do texto fica, e a publicação ou as vizinhas dizem outra coisa
        "7324": {"observacao": "A epígrafe e o fecho do texto trazem a data 1969-06-02; a publicação é de 11/07/69, e as leis vizinhas, de 27/06 e 07/07/69."},
        "8334": {"observacao": "A epígrafe e o fecho do texto trazem a data 1981-11-23; a publicação que o texto cita é de 10/11/81, e as leis vizinhas são de "
                 "outubro e de 07/11/81."},
        "13252": {"texto_de_outra": "Lei nº 6.915/2001 (código 13251)"},
        "20396": {"texto_de_outra": "Lei nº 7.876/2004 (código 20397)"},
        "22053": {"texto_de_outra": "Resolução nº 2.228/2005 (código 22054)", "data": "2005-04-11"},
        "26486": {"texto_de_outra": "Lei nº 9.463/2010 (código 26702)", "data": "2010-02-26"},
        "26916": {"texto_de_outra": "Resolução nº 2.850/2010 (código 26953)"},
        "32770": {"texto_de_outra": "Resolução nº 3.987/2015 (código 32780)"},
        "38419": {"texto_de_outra": "Resolução nº 5.473/2018 (código 38420)"},
        "100110": {"texto_de_outra": "Resolução nº 10.865/2024 (código 100108)"},
        "107544": {"texto_de_outra": "Resolução nº 12.083/2025 (código 107543)"},
        "109879": {"texto_de_outra": "Resolução nº 12.357/2026 (código 109878)"},
        "112959": {"texto_de_outra": "Resolução nº 13.138/2026 (código 112884)"},
        "113413": {"texto_de_outra": "Resolução nº 13.203/2026 (código 113415); a listagem dá esse número às duas, e falta nela o 13.208"},
        # leis em vigor cujo estilo tachado o navegador estende à redação vigente
        "6677": {"do_word": True},
        "8206": {"do_word": True},
        "10565": {"do_word": True},
        "12044": {"do_word": True},
        "20234": {"do_word": True},
        "25551": {"do_word": True},
        "25552": {"do_word": True},
        "26544": {"do_word": True},
        "26700": {"do_word": True},
        "55534": {"texto_em": "/Arquivo/Documents/legislacao/image/RES56702018.pdf"},  # a página liga o HTML da Resolução 5.570/2018
    },
    "SE": {},
}
MOTIVOS = {"conteudo_visual_sem_transcricao":
           "Texto da fonte com imagem no corpo do ato (quadro, figura ou organograma): o arquivo traz o texto sem ela."}
DDL = "ctl00$ContentPlaceHolder1$ddl_ItensExibidos"
POR_PAGINA = 100
DIAS_ATE_PUBLICAR = 60
CARTAO = re.compile(r'<div class="kt-widget5__section[^"]*">(.*?)<div class="no-print btns-action-consulta">', re.S)
TITULO = re.compile(r'<a href="norma\.aspx\?id=(\d+)[^"]*" class="kt-widget5__title">(.*?)</a>', re.S)
DESCRICAO = re.compile(r'class="kt-widget5__desc">(.*?)</a>', re.S)
FALADA = re.compile(r"onclick=\"EscutarTexto\('(.*?)'\)\">", re.S)
CAMPO = re.compile(r"<span>\s*(Data|Situação):\s*</span>\s*<span[^>]*>(.*?)</span>", re.S)
NUMERO_E_ANO = re.compile(r"\bn[°º]\s*(\S*?)/(\d{4})$")
PROXIMA = re.compile(r'<a id="ContentPlaceHolder1_lbNext"[^>]*\bhref=')
LIGACAO = re.compile(r"""href=\s*['"](/Arquivo/Documents/legislacao/(html|image)/[^'"?]+)""", re.I)
# o brasão que abre o texto: imagens examinadas uma a uma, as de SE em 27/10/2026 (snapshots/se_html_recente)
BRASOES = {
    "480164abb70d2106aa105e34957d8e42d19c3eee97db55a91fae86ab1f0b3c97",  # ES (brasao.png e suas cópias)
    "239e864816d489f4616737e4c33273d56a2d4575618f8e2c99c37e73ca19c4e9",
    "a1f1d83ef457a34986455b9890cf214ec1c05ba5df2b522edef78eac1b50c10f",
    "09b932ca0257e736ea1c33701b7408c8c8ac944ee3af6fae35bcf718fd1eafcc",
    "04cd36b7f1bdead0a75bce14f9906fe56820353fc2e9dbb1c4c13e15fc11143b",
    "5587b423b3fb0901a95d0cfe8d1bba73e7e32fb9be904aa1fbaccacb600097ec",
    "391738753ec6d8f31e7a8ad21480d1a000c3b6045ef1a3275ecfc8ce20c00b77",
    "53f93e721314612fcd634e437a42f95cc194566e8b929f78ca9ba89b4ab76ebb",
    "b0d66a9e52b9fd3800bae06c1676749058af2767ce1af2461f1ebd584f607df5",
    "ff67c803d2e1aff156176127a2509f41c438b352f86b4a0cd6921f97ad7755dd",
    "6f4ed54204860add6112b7a3168294ebd43547cd2b22633c2d91692fc5d06efe",
    "f80fb1e879d822c6a50e7673b476cef097538456e18a9d8f2718925a0be18beb",
    "6ef8cb89590190a9b88c6dbffe134fda0087cb47402e4dbe528366d94da9d8b3",
    "fa21625c16542ac59028d4d29d2686d8afed4ebc09c674e40c4ecdff07ab86ef",
    "9822307e9ee703338a555ecfcf5ba02f9d1d0855fcaa227efcf709a02bb7bbb8",
    "5afd0ce60f8ba5d6371e42e36ab1a708340f0f618b13927d6a57f2d2476493d2",
    "37fba7f0e047a54a7673a82b4e7ceace8e391c11f07b04a3b9f8d0f1521619e2",
    "191bbab4f45a84aba5454fe1599cbf80c8c847f3382236df3ce43a38e2f69471",
    "a873de694e419a727c437e9915503e02db68905e7c2efb13687e496e38dee116",
    "00185aa4524827b35c2576f2dde08d4b7b189e6eb67cb44e7cc180755feaa342",
    "1f9064f7dc6e0691998d2c626be34b383f961dba497c74dfa5fd5fc22c219a0a",
    "e39b941ce4bcbd52e31aa9ce88fc10f7f67c789d5206148fa87647223cf86608",
    "4c2a747a1a266da7f7b9075b5a72b4945aaac501e802d5293e330e164989af8f",
    "c868d338a7df4b3ed71de7ed0cb2f116491802306547d68371397fdf30e95277",
    # ES: o brasão nas páginas das leis de 2000 a 2012, examinadas em 03/12/2026
    "8e1159f851feaba50931015376c7eb2a491374b075c791c6e3897a0413cc1b70",
    "6754aab01d118b765372be320fd4906992447b7396afd6c29f8d41277f5747e6",
    "68955a037f971c917c08391ee55e01a9b07d2df2031fcc6c67c4f18a02cf27be",
    "2e1abb495b4d33cff32af109ef16c86779b4f361157e99d34f4424ea3c95bcba",
    "3e08ffd0332bfddbf6eeb41585aeff4cb7d9010f719012e0e75565fb5ce47d79",
    "947d6fe0cf224e38501585875e63fcb3e7e46f58811bfa1541979d9fcd5eb7f7",
    "9a85223cea490c6172850c2a3a6e56ffa4f3e232e2ba0966f1c6e87b3a387578",
    "ee93ed04003c886ad49035a0d8474a5732a5e6e7c15659e6934d0e1417179885",
    "993c66acfb663628eaaa2b459912d2627503981cf1637ed85ecafe6dea3d4ab6",
    "6e328707e71155fef85aa0df4010216ec470448ae301548ea449bc62d1f54829",
    "c82f4fdc05028c3b2065e6457566eae336a37630b0b77f41da9a3b2f21db2cad",
    "a99b9c65e3d950c0ec87eefb8263761c294a8a4f64271737b98c4b9307a7cc4e",
    "730e2ecf0a020d1977aa80a578b009bd4b010b2a77f83fb56a34da920ea59abe",
    "6726f68744e7b82602b543975671ccf99ff758d0c04dce798dadc14c838e735c",
    "6cadc98650ba695ba21259fdddeb1e04c31cd6fe088ac782de4863383b44b257",
    "1fdbb4605b8367fb5f1d1f700404c0dc662db292336527f601a514eafc2074c1",
    "aa43ce769a48849f9698dc5310ad9c677968aae3ee7f4782c6e9520aa707c088",
    "9b763e70a6ee531178676c8fcfddc8b7e665c48a8b87d6a28c8aba22722701b5",
    "96f97d6ab278be3f76d2383609a2822b6d1d88d9df1012723beba5fadb13908c",
    "1c501d012258493d113ef0af90f27ee25ba41770eb4e8d4906827467857c9c0b",
    "592b895de11fd2037eb1c1ad4217c977ec7c64c953c08cbeb8e6a1cd88505124",
    "6bb33ba589a4d9d551f13a65305fdb1efad89370318191b432453f3fd148f577",
    "7f53f30e7ed4c4d5ceb2642a13ab9e3a85e5de1e636f4e58fc466aed9deb3574",
    "83824285b786bac75ac25aadd771bdabe3d0943e11c2d4627f45db4e3e01aa38",
    "1f730716b13d718727840b7c432948c22d3ec7651e7bd0b57b05a3e15be346b9",
    "e00683b7c50f350e2b8e1ae91ac5e158af76325fd7e82b5df6570e9b3c905803",
    "1aed7dff994720fd8726ce0310f3bbc3e28e3f918915baf63638bafa203b46d4",
    "67d86e40df6142cf5019c92eaff8a976c3380f53e2b3fcf9443e27275e828729",
    "06fca43731f5d39ca7a92001e269fde3c75f4fc51e2d8e2c114735044a29ea78",
    "37902669966d002700d85c64ac197569acc6bd577a1f5d7613ba91b8cb6d1a7d",
    "45cca9dd984a8957797d5d69e01e0526e50c98b3c553437a89b3d16926a3494e",
    "23d6c1f828aca7f230e35e29bce47a1fd50a5cfa5be87c13f4183cb475260909",
    "076ca034f7feb8df8639ead1e9ae924e466cc8e394501bcda824d852520da46a",
    "376114ae1a76b3fddf4d21161dba148316aee59f7caddf9871c05423016399e7",
    "8bb17d60e5a5de584df79d950552310d352ce64b94d066b4ea9cc210ec51e3e2",
    "8d6824f26011bb6dbc23fdd0e6ec952fe0064b42a7cfddbbbc1fc5e5a37c5f54",
    "402e5359de8ebdfe834e792be47ac595438c9a8b19679a4916a02db13ad6ab77",
    "ccbeb5996cc9832d5ad0662bc0219c3b4bb006f4b0dcccc39a2b645003aea7e4",
    "00b8c18725971e1f9e309b03e34f30560307be72ff86e9f8bc946c3d1d3eaa4c",
    "fc52b2c2cdf36cff4457b12e74c717e4111f8c5356b81b3a089faeb2369ccc35",
    "8c564610304c1c661139e887667422860303ed86540b5d813a99230a50322ce0",
    "cdc0a636bd56d0f7e0cb40d480297128ce79fe4f6c06c30366c87878467146f5",
    # ES: fios
    "b505b527fb714bb63db4cceb5d1cfaff798e933d2811d30b0884b0e5adca758c",
    "8b4f0e0090f2e740db21fe5c6f6e2664608c074e86ddc896a5ad841475109dce",
    # SE
    "0d527a9c62cf403eac6c8bf41d3375e5ed4885914b230705b094c39da7878272",
    "1fc50b2d464855b8e203432dbc746dc99a4ae7fb94c88f662e6d9612a435ab79",
    "21c18948a2cb9c626eed7064125f63cf6193935dd3967af69e13e8e3a7d5a337",
    "248763c6729f1f98e184972bbea3aa56eb348cdc323e8658310fc00b7c60ff6e",
    "31331045fb310ed78bcf3fabf5ae4b4ae0154b54ecc56cf26667a2d134c331e2",
    "3a4a0ab2a455c12192b77c806e788f3b16bc1387adb63121068d9d81561e1edf",
    "3b29a77760fddae215aa61466bbe637699e1f87eec3c4f406836c196a5e3e4b4",
    "4582394917ab173c66f07d9e3aca37ec4f128b708ddc343500da44e3bfbf7b0b",
    "471f37195a40015442424d1b38468bbf6302005765f4d56e97aae9fb6ce2ded6",
    "4b02f0dff709b8b5c1633a0968cb6cd7e249f87b8a785a5f9c7e2e963010c78d",
    "4bddc7e77b20294219ae7ac184c572ca7eedf45a80dd791b6528c7187376e1f2",
    "5342131bdbf967fb406cc109d1cc39ae6aed292b3fd9f5c5846a48ee1303d600",
    "6503c3fde229020563b454bb9bc1cf44483d4358b3ca802afbac677fdefdcb47",
    "6c714d4176d2571c868bade7b9483f7ff9d45df347d177a12eb5de7bdf756e67",
    "7c5d8f0bd8451cc9f130db9230fc75a7d7619312e1fe95ef2937b6f0ece94a69",
    "9a08f370b5f630eef5b324eb89b080cc212a769f05e7ce84083e44fd2a3a8508",
    "9cca16065d32c08180f491a16c013dd9b0039e2d892a24e90f9f6f39ad7517e8",
    "a47ecfbb705dafef42871b162db4c4623d53589d74379176896afb0c00507896",
    "b5861e6f0d85ba96ae4c45992d2a484fdc6b286ad0e6c006dfa6ea8587a081e0",
    "b7f59e45fb2c5b7b2d69df9412183595f531006317b264df15bf23578abfd3d6",
    "bbbca2319fb929bd525aa3c1cba7b5e2122b1a46ce03acb641a92504965019a5",
    "c43b9bfa3cd3485126c18ad91e69c210dabbcd716e3a76405d0f91f5aa7a0309",
    "ccc6d8d71dbde965ca0fd0934772d95e0e62b91362353286f0e3f88a55ead1a4",
    "d481a4ef41b4b44a8c02c3988571d8c709e8bbcea4f321d452dc8661c45bf7b2",
    "db3ac06a122099e834bb2be6cdc54fe611706db83e97b683e4c6fd1e24322407",
    "e28829cca5ca685d2f9462e54c508b5a2800f26803bab460ed7eb9e7f9eb826f",
    "e4b5674d0a2d53980a9cf99e4daafd3706c127a8c0ebc1ab6b64455405f8795b",
    "f0cf4525ed375c2d9f297f36f743a728445eb8a8c2924e768ed5d60cf20164ac",
    "f439cd73ac5864486b805e52ef0db632b8e3a9d80579d499d84b5ee9eb6acd26",
    "f6dd75fe77c5ded4dfa9cebd5eea16121e17a6a6280205f0289349b25d9dc4a8",
    "4524313f9999080f9307196b160c7030d670233e8def2a48dd10828796e48ba0",
    "8f171de3008caedcff5e09ef9cf06aa64c9e0f3d6e7dd53b22a6e66c679fd94a",
    "5c687a550d88af63272428b0d09145de904e221249416da05fcbef5825b745e1",
    "e1b2e09da9916eff8f5d8acedba4cd8f859a624a0c5c7109f0f35d38b4172833",  # retângulo em branco, de 4 por 19 pontos
    "242f99ed4ce5b09856455f31b42439bfbb32a1e36ab59c4563622dcf9a8905e5",
    "4aeeaa5652d28d3981630f8116ca919d9d9758ddd6d7222a12a4984bd14ca6b9",
    "4c18a265e40655d1fbcb0b2e1a98e97623e60ef504ac14fc97873e6cb4e9a9cd",
    "f8453433edc6ac5fecbd613a7cbe05be925c7f4989b058ae34fe122e5e5812e5",
    "fb267c3517dcc887206a9837040a1b1c8fdf8304eb10684fcc702165899c470e",
    "fd6f685e0a9109c45499fa9c3056ed61051f729e9dd939af7659cb58869f5a4b",
}
# SHA-256 das imagens dos PDF que não são conteúdo, examinadas uma a uma
IMAGENS_DE_PDF = {
    "11cd542ed96f8105c3cf1a627447fb7530b79a729b8d6cacc134b8059c889a4a",  # brasão da Resolução 5.670/2018
    "1b133d6693207aab071a29f55528ae7b06f4c402e063d7130fbe9f402343ced7",  # brasão do Estado, nas versões em que aparece
    "1e660b99dcd1c19fab49cef8a10376c9187c48780b681ea1bf052493d7567ba9",
    "3c236df0750612d605f0aa1ff148e89413ad7b89e7e0d179741d03c8136d9bb8",
    "3c37a4d077f48457fee2867af2317e478c64e36dc8d87d2ba517411bfb8b30d8",
    "4503e1679a10283d7e6244d0f801e3835452d483bd763413465ce6f12dc74a33",
    "5ad12776b4bc7f22ecd0c412980459dfca75d5f5e2b005338fa13ccbe6eaa15f",
    "604d76013b5e23bf0e09a5fec7015f4d93edb89515bdfde63040c0da5763aa80",  # máscara do brasão
    "66328caf652b42a276f7df1067ebc36c60fa3d5e43999df24d50c1b74ec4f343",
    "6d73e0cd5fdffa6fc9e26c17b53c0932bcbd5f59a9c13725a6606f35e8130459",
    "905d7b37c14d74a42e98fb07583d27e83069b4f27e87b0b0ffadbb8b13fc1afb",
    "b967ea22f26ae55d39425f9d42ca55ba40ac312ed7d5cefccfa860bca53e132d",
    "be136a3d60f7b0ebf2b782c20479d051e313a15ab271f8280974508a30f4791a",
    "c2a7dbcd8e07c97017213915b846999bfcf6c4368cdf27c8dbbd33b83f46104b",
    "dbfca1bade6e87d127ca366ac72adda3299f71f25271006148e8895a89ff8cf7",
    "fd1db3e4c4a11da9822330adff96c5a5933fde5bdd30463cced60c838bf4a4d6",
    "80d7bbd265bf324acbac0b54304bd31679cffb095911cad5356085da24a1e6e6",  # logotipo da Assembleia e a sua máscara
    "c3f17ac9649d2541e809131c78c69f5c4dca2bc3c165bbced4be05e11541481d",
    "de600423e31d81c50674692314a64d37bd897eecd67a5f816eddeb297a330f21",
    "d67037fa25d813d24c8f2e7ad2033ed5dd693e50a506a2bea782050bdb3c11f2",  # selo da ICP-Brasil
}
COMUNS = set("das dos que aos nas nos por para com uma sra srs senhor senhora dra ser seu sua pelo pela art lei outras providencias estado "
             "santo espirito titulo cidadao cidada cidadania santense concede conceder visa fica autoriza dispoe sobre altera denomina".split())
CONCEDE = re.compile(r"\b[cx]once(?:d|ss)", re.I)
NOTA = re.compile(r"\(.*\)[.;]?$|\((?:Norma|Lei|Revogad|Vide|Redação)", re.I)
AUTORIDADE = re.compile(r"(?:[AO] (?:MESA|GOVERNADOR|PRESIDENTE|ASSEMBL|VICE|COMISSÃO|POVO|INTERVENTOR|DESEMBARGADOR)|FAÇO SABER|Art[. ]|Artigo)", re.I)
FECHO = re.compile(r"(?:Pal[áa]cio|Plen[áa]rio|Sala das Sess[õo]es|Vit[óo]ria|Aracaju)\b.{0,80}?\b(\d{1,2})[º°o]? de ([a-zç]+) de (\d{4})", re.I)
NAO_REPRESENTADO = re.compile(r"<(ol|object|embed|iframe|svg|canvas|input|select|textarea|math)\b", re.I)
CONTROLE = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x80-\x9f\ufffd]")
COMENTARIO = re.compile(r"<!--.*?-->", re.S)
IMAGEM = re.compile(r"<img\b[^>]*>", re.I)
VML = re.compile(r"<v:imagedata\b[^>]*>", re.I)
DESENHO = re.compile(r"<!--\[if gte vml 1\]>(.*?)<!\[endif\]-->", re.S | re.I)  # o desenho do Word, que só o VML mostra
MARCA_VML = re.compile(r"""<(/?)v:(\w+)\b((?:[^>"']|"[^"]*"|'[^']*')*?)(/?)>""", re.I)
PONTO, BRASAO_GRANDE = 4, 200  # lado da imagem, em pontos da tela: os brasões e selos vão até 160
TABELA_INTERNA = re.compile(r"<table\b(?:(?!<table\b).)*?</table>", re.S | re.I)


MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


class Retida(Exception):
    """A norma não entra no acervo: o motivo vai para _falhas.jsonl."""


class ForaDoCache(Exception):
    """Com --so-cache, o que ainda não foi baixado."""


class ListagemIncompleta(RuntimeError):
    """A página da fonte veio sem o que devia trazer: pede-se de novo."""


# ------------------------------------------------------------------------------------------------------------- índice
def limpar(trecho):
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", trecho)).split())


def grupo(regex, trecho):
    m = regex.search(trecho)
    return m[1] if m else ""


def cartoes(pagina, tipo):
    """As normas de uma página de listagem."""
    itens = []
    for corpo in CARTAO.findall(pagina):
        m = TITULO.search(corpo)
        if not m:
            raise ListagemIncompleta("cartão sem título")
        titulo = limpar(m[2])
        campos = {k: limpar(v) for k, v in CAMPO.findall(corpo)}
        descricao = limpar(grupo(DESCRICAO, corpo))
        falada = " ".join(htmllib.unescape(grupo(FALADA, corpo)).split())
        num = NUMERO_E_ANO.search(titulo)
        itens.append({
            "cod": m[1], "tipo": tipo, "titulo": titulo,
            "numero": num[1].replace(".", "").lstrip("0") if num else "", "ano": num[2] if num else "",
            "data": campos.get("Data", ""), "situacao": campos.get("Situação", ""),
            # a descrição do ES sai toda em maiúsculas; o texto do botão de leitura é o mesmo, com as caixas certas
            "ementa": falada if falada.casefold() == descricao.casefold() else descricao,
        })
    if {i["cod"] for i in itens} != set(re.findall(r"norma\.aspx\?id=(\d+)", pagina)):
        raise ListagemIncompleta("há norma na página fora dos cartões lidos")
    return itens


def ocultos(pagina):
    return {n: htmllib.unescape(v)
            for n, v in re.findall(r'<input type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"', pagina)}


def ler_especies(pagina):
    """{tipo: (total que a fonte informa, anos)} de consulta-tipo.aspx."""
    saida = {}
    for cabeca, anos in re.findall(r"<div class='card'>(.*?)<div class='card-body'>(.*?)</div>", pagina, re.S):
        m = re.search(r"tipo=(\d+)&(?:amp;)?ano=", anos)
        total = re.search(r"\(([\d.]+)\)\s*$", limpar(cabeca))
        if m:
            saida[m[1]] = (int(total[1].replace(".", "")) if total else None, sorted(set(re.findall(r"ano=(\d{4})", anos)), reverse=True))
    if not saida:
        raise ListagemIncompleta("consulta-tipo.aspx sem as espécies: o leiaute mudou")
    return saida


class Fonte:
    """Acesso ao site de uma UF, com as listagens, páginas, textos e imagens guardados em `_indice/`."""

    def __init__(self, uf, rps=1.0, so_cache=False):
        self.uf, self.cfg, self.so_cache = uf, CONFIG[uf], so_cache
        self.base = self.cfg["base"]
        self.pasta = os.path.join(RAIZ_ESTADUAIS, uf, "_indice")
        self.rede = Rede(rps=rps, headers={"User-Agent": AGENTE})

    # --- listagem
    def abrir(self, navegador, url, campos=None):
        self.rede.limite.esperar()
        dados = urllib.parse.urlencode(campos).encode() if campos is not None else None
        cab = {"User-Agent": AGENTE, **({"Content-Type": "application/x-www-form-urlencoded"} if dados else {})}
        with navegador.open(urllib.request.Request(url, data=dados, headers=cab), timeout=180) as r:
            return r.read().decode("utf-8", "replace")

    def listar_ano(self, tipo, ano):
        navegador = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        url = f"{self.base}/legislacao/consulta-legislacao.aspx?tipo={tipo}&ano={ano}"
        pagina = self.abrir(navegador, url)
        if not cartoes(pagina, tipo):  # a fonte às vezes responde a página sem a lista, quando a consulta demora
            raise ListagemIncompleta("ano sem nenhuma norma")
        pagina = self.abrir(navegador, url, {**ocultos(pagina), "__EVENTTARGET": DDL, "__EVENTARGUMENT": "", DDL: str(POR_PAGINA)})
        itens = []
        for _ in range(300):
            lote = cartoes(pagina, tipo)
            itens += lote
            if not PROXIMA.search(pagina):
                break
            if len(lote) != POR_PAGINA:
                raise ListagemIncompleta(f"página com {len(lote)} normas no meio da lista")
            pagina = self.abrir(navegador, url, {**ocultos(pagina), DDL: str(POR_PAGINA), "__EVENTARGUMENT": "",
                                                 "__EVENTTARGET": "ctl00$ContentPlaceHolder1$lbNext"})
        if not itens or len({i["cod"] for i in itens}) != len(itens):
            raise ListagemIncompleta("lista vazia ou com código repetido")
        return itens

    def listar_com_insistencia(self, tipo, ano, tentativas=5):
        erro = None
        for n in range(tentativas):
            try:
                return self.listar_ano(tipo, ano), None
            except Exception as e:  # rede, tempo esgotado, página incompleta
                erro = e
                print(f"[{self.uf}] listagem tipo {tipo} ano {ano}: {str(e)[:120]} (tentativa {n + 1})", flush=True)
                time.sleep(10 * (n + 1))
        return None, str(erro)[:200]

    def especies(self, relistar=False):
        arq = os.path.join(self.pasta, "consulta-tipo.html")
        if relistar or not os.path.exists(arq):
            st, dados, _ = self.rede.get(f"{self.base}/legislacao/consulta-tipo.aspx", timeout=180)
            if st != 200:
                raise ListagemIncompleta(f"consulta-tipo.aspx: HTTP {st}")
            ler_especies(dados.decode("utf-8", "replace"))
            os.makedirs(self.pasta, exist_ok=True)
            with open(arq, "wb") as f:
                f.write(dados)
        with open(arq, encoding="utf-8", errors="replace") as f:
            return ler_especies(f.read())

    def indice(self, tipos, anos=None, relistar=False):
        """(normas, anos que não puderam ser listados)."""
        pasta = os.path.join(self.pasta, "listagem")
        os.makedirs(pasta, exist_ok=True)
        especies, itens, faltou = self.especies(relistar), {}, []
        for tipo in tipos:
            total, todos = especies.get(tipo, (None, []))
            do_tipo = {}
            for ano in (a for a in todos if not anos or a in anos):
                cache = os.path.join(pasta, f"{tipo}-{ano}.json")
                if os.path.exists(cache) and not relistar:
                    with open(cache, encoding="utf-8") as f:
                        linhas = json.load(f)
                else:
                    linhas, erro = (None, "fora do cache") if self.so_cache else self.listar_com_insistencia(tipo, ano)
                    if linhas is None:
                        faltou.append({"status": "indice", "tipo": tipo, "ano": ano, "erro": erro})
                        continue
                    with open(cache + ".tmp", "w", encoding="utf-8") as f:
                        json.dump(linhas, f, ensure_ascii=False, indent=0)
                    os.replace(cache + ".tmp", cache)
                do_tipo.update({i["cod"]: {**i, "ano_na_lista": ano} for i in linhas})
            itens.update(do_tipo)
            difere = "" if anos or total is None or total == len(do_tipo) else f"  <<< a fonte informa {total}"
            print(f"[{self.uf}] índice tipo {tipo}: {len(do_tipo)} normas{difere}", flush=True)
        certo = {cod: {k: v for k, v in c.items() if k in ("numero", "ano", "tipo")} for cod, c in CONFERIDAS[self.uf].items()}
        return [{**i, **certo.get(i["cod"], {})} for i in itens.values()], faltou

    # --- documentos
    def baixar(self, url, arquivo):
        """(status, bytes, content-type), com cache; a ausência (404) também fica guardada."""
        if os.path.exists(arquivo):
            with gzip.open(arquivo, "rb") as f:
                cab, _, dados = f.read().partition(b"\n")
            cab = json.loads(cab)
            return cab["http"], dados, cab["content_type"]
        if self.so_cache:
            raise ForaDoCache(url)
        st, dados, ctype = self.rede.get(url, timeout=180)
        os.makedirs(os.path.dirname(arquivo), exist_ok=True)
        tmp = f"{arquivo}.{threading.get_ident()}.tmp"
        with gzip.open(tmp, "wb") as f:
            f.write(json.dumps({"url": url, "http": st, "content_type": ctype, "bytes": len(dados)}).encode() + b"\n" + dados)
        os.replace(tmp, arquivo)
        return st, dados, ctype

    def texto(self, it, prefixos):
        """(url, bytes, content-type) do texto da norma: o HTML ou, se a página não o liga, o arquivo do texto original."""
        st, dados, ctype = self.baixar(f"{self.base}/legislacao/norma.aspx?id={it['cod']}",
                                       os.path.join(self.pasta, "paginas", it["cod"] + ".gz"))
        if st != 200:
            raise Retida(f"página da norma: HTTP {st}")
        ligacoes = [(htmllib.unescape(c), p.lower()) for c, p in LIGACAO.findall(decodificar(dados, ctype))]
        textos = list(dict.fromkeys(c for c, p in ligacoes if p == "html")) or list(dict.fromkeys(c for c, _ in ligacoes))
        if len(textos) > 1:
            raise Retida("a página liga mais de um texto: " + ", ".join(os.path.basename(c) for c in textos))
        if textos:
            if not textos[0].lower().endswith((".htm", ".html", ".pdf", ".doc", ".docx")):
                raise Retida("texto em formato que este coletor não lê: " + os.path.basename(textos[0]))
            url = self.base + urllib.parse.quote(textos[0], safe="/%")
            st, bruto, ctype = self.baixar(url, os.path.join(self.pasta, "textos", it["cod"] + ".gz"))
            if st == 200 and bruto:
                return url, bruto, ctype
        numero = re.sub(r"\D", "", it["numero"])
        for k, pre in enumerate(prefixos if numero else []):
            url = f"{self.base}/Arquivo/Documents/legislacao/html/{pre}{numero}{it['ano']}.html"
            st, bruto, ctype = self.baixar(url, os.path.join(self.pasta, "textos", f"{it['cod']}-{k}.gz"))
            if st == 200 and bruto:
                return url, bruto, ctype
        raise Retida("texto não encontrado")

    def sha_da_imagem(self, url):
        st, dados, _ = self.baixar(url, os.path.join(self.pasta, "imagens", hashlib.sha256(url.encode()).hexdigest() + ".gz"))
        return hashlib.sha256(dados).hexdigest() if st == 200 and dados else None


# -------------------------------------------------------------------------------------------------------------- texto
def desmontar_leiaute(html):
    """A tabela em que nenhuma linha tem mais de uma célula com texto é leiaute (timbre, recuo da ementa): vira parágrafos."""
    def trocar(m):
        partes = []
        for linha in re.findall(r"<tr\b.*?</tr>", m.group(0), re.S | re.I):
            celulas = [c for c in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", linha, re.S | re.I) if texto_visivel_html(c)]
            if len(celulas) > 1:
                return m.group(0)
            partes += celulas
        return "<div>" + "</div><div>".join(partes) + "</div>"
    return TABELA_INTERNA.sub(trocar, html)


def sha_dos_bytes(em_base64):
    try:
        return hashlib.sha256(base64.b64decode(em_base64, validate=False)).hexdigest()
    except ValueError:
        return ""


def lados(img):
    """Largura e altura com que a página mostra a imagem, em pontos da tela; só as que ela declara."""
    achados = re.findall(r"(?<![-\w])(?:width|height)\s*[=:]\s*[\"']?\s*([\d.]+)\s*(pt|px|cm|in|%)?", img, re.I)
    return [float(valor) * {"pt": 4 / 3, "cm": 37.8, "in": 96}.get(unidade.lower(), 1) for valor, unidade in achados
            if unidade != "%" and re.fullmatch(r"\d*\.?\d+", valor)]


def quadros_vml(corpo):
    """As imagens do Word que a página só traz em VML (`<v:imagedata>` fora de comentário, sem `<img>` ao lado), depois de algum texto."""
    for m in VML.finditer(corpo):
        depois = corpo[m.end() :]
        irma = IMAGEM.search(depois)
        if not (irma and not texto_visivel_html(depois[: irma.start()])) and texto_visivel_html(corpo[: m.start()]):
            yield m


def quadro_vml(atributos):
    """((esquerda, topo, largura, altura), tamanho e origem do sistema que o grupo dá aos seus elementos) de um elemento VML."""
    estilo = re.search(r"""\bstyle\s*=\s*(?:'([^']*)'|"([^"]*)")""", atributos, re.I)
    estilo = next((g for g in estilo.groups() if g is not None), "") if estilo else ""

    def medida(*nomes):
        return next((float(m[1]) for n in nomes if (m := re.search(rf"(?<![-\w]){n}\s*:\s*(-?[\d.]+)", estilo, re.I))), 0.0)

    def par(nome, padrao):
        m = re.search(rf"""\b{nome}\s*=\s*["']?\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)""", atributos, re.I)
        return (float(m[1]), float(m[2])) if m else padrao

    return ((medida("left", "margin-left"), medida("top", "margin-top"), medida("width"), medida("height")),
            par("coordsize", (1000.0, 1000.0)), par("coordorigin", (0.0, 0.0)))


def caixas_do_desenho(vml):
    """(topo, esquerda, altura, largura, texto) de cada caixa de texto de um desenho VML, no sistema do desenho inteiro."""
    abertos, caixas, depois = [], [], 0
    for m in MARCA_VML.finditer(vml):
        if m.start() < depois:
            continue
        fecha, nome, atributos, sozinha = m[1], m[2].lower(), m[3], m[4]
        if fecha:
            while abertos and abertos.pop()[0] != nome:
                pass
        elif nome == "textbox":
            fim = vml.lower().find("</v:textbox>", m.end())
            if fim < 0:
                break
            depois = fim + len("</v:textbox>")
            bloco = re.sub(r"<(?:br|/?(?:p|div|li|td|tr|table|h\d)\b)[^>]*>", " ", vml[m.end() : fim], flags=re.I)
            texto = " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", bloco)).split())
            if texto and abertos:
                (x, y, largura, altura), _, _ = abertos[-1][1]
                for dono, ((gx, gy, gl, ga), (cl, ca), (ox, oy)) in reversed(abertos[:-1]):
                    if dono == "group":
                        x, y = gx + (x - ox) * gl / (cl or 1), gy + (y - oy) * ga / (ca or 1)
                        largura, altura = largura * gl / (cl or 1), altura * ga / (ca or 1)
                caixas.append((y, x, altura, largura, texto))
        elif not sozinha:
            abertos.append((nome, quadro_vml(atributos)))
    return caixas


def texto_vertical(caixas):
    """Os índices das caixas de texto vertical, que o Word escreve uma letra por linha ou por caixa e que, lido em fileira, sai
    embaralhado: a caixa cheia de letras soltas; e a de letras soltas que não está encostada a uma palavra (a letra que é
    palavra, como "e" ou "à", está) e fica numa pilha de três ou mais, na mesma coluna e em linhas seguidas, ou na coluna de
    uma pilha dessas a até cinco alturas dela (a palavra curta do mesmo texto vertical, como "DE")."""
    def grupos(pares, indices):
        pai = {k: k for k in indices}

        def raiz(x):
            while pai[x] != x:
                pai[x] = pai[pai[x]]
                x = pai[x]
            return x
        for a, b in pares:
            pai[raiz(a)] = raiz(b)
        juntos = collections.defaultdict(set)
        for k in indices:
            juntos[raiz(k)].add(k)
        return list(juntos.values())

    def coluna(a, b):  # as duas caixas têm colunas em comum
        return min(a[1] + a[3], b[1] + b[3]) > max(a[1], b[1])

    def cheia(texto):
        partes = texto.split()
        return len(partes) >= 6 and sum(len(p) == 1 for p in partes) >= 0.7 * len(partes)

    def letras(texto):
        partes = texto.split()
        return 0 < len(partes) <= 5 and all(len(p) == 1 and p.isalpha() for p in partes)

    ordem = sorted(range(len(caixas)), key=lambda k: caixas[k][0])
    encostadas = []  # na mesma fileira e sem espaço entre elas, como fileiras() as junta numa célula
    for i, a in enumerate(ordem):
        for b in ordem[i + 1:]:
            x, y = caixas[a], caixas[b]
            if y[0] - x[0] > x[2] / 4:
                break
            if y[0] - x[0] <= min(x[2], y[2]) / 4 and max(x[1], y[1]) - min(x[1] + x[3], y[1] + y[3]) <= 0.3 * max(x[2], y[2]):
                encostadas.append((a, b))
    com_palavra = set()
    for g in grupos(encostadas, ordem):
        if any(len(p) > 1 for k in g for p in caixas[k][4].split()):
            com_palavra |= g
    soltas = [k for k in ordem if k not in com_palavra and letras(caixas[k][4])]
    alto = max((caixas[k][2] for k in soltas), default=0)
    seguidas = []
    for i, a in enumerate(soltas):
        for b in soltas[i + 1:]:
            x, y = caixas[a], caixas[b]
            if y[0] - x[0] > 1.6 * alto:
                break
            if y[0] - x[0] <= 1.6 * max(x[2], y[2]) and coluna(x, y):
                seguidas.append((a, b))
    pilhas = grupos(seguidas, soltas)
    longas = [g for g in pilhas if len(g) >= 3]
    fora = {k for k, c in enumerate(caixas) if cheia(c[4])}
    for g in pilhas:
        if len(g) >= 3 or any(coluna(caixas[a], caixas[b]) and abs(caixas[a][0] - caixas[b][0]) <= 5 * max(caixas[a][2], caixas[b][2])
                              for longa in longas for a in g for b in longa):
            fora |= g
    return fora


def fileiras(caixas):
    """As caixas por fileira, de cima para baixo, e cada fileira da esquerda para a direita. A caixa entra na fileira cujo topo
    está a até um quarto da sua altura (a caixa do Word sobra em volta do texto); na fileira, as caixas encostadas, que o Word
    faz de pedaços de uma linha, são uma célula só, e as células se separam por " | "."""
    linhas = []
    for topo, esquerda, altura, largura, texto in sorted(caixas):
        if linhas and topo - linhas[-1][0] <= min(linhas[-1][1], altura) / 4:
            linhas[-1][2].append((esquerda, largura, altura, texto))
        else:
            linhas.append((topo, altura, [(esquerda, largura, altura, texto)]))
    saida = []
    for _, _, caixas_da_linha in linhas:
        celulas, fim = [], None
        for esquerda, largura, altura, texto in sorted(caixas_da_linha):
            if fim is not None and esquerda - fim <= 0.3 * altura:
                junta = "" if re.match(r"[,.;:)\]]", texto) or celulas[-1].endswith(("(", "[")) else " "
                celulas[-1] += junta + texto
            else:
                celulas.append(texto)
            fim = max(fim or 0, esquerda + largura)
        saida.append(" | ".join(celulas))
    return saida


def desenhos_vml(html):
    """O desenho do Word que só o VML mostra (organograma, quadro feito de caixas) dá lugar ao texto das suas caixas, um parágrafo
    com uma linha por fileira; a imagem que a página põe no lugar dele continua a ser a imagem não transcrita, e o texto vertical
    fica fora. O desenho flutuante está ancorado num parágrafo que pode ser o seguinte (o título do anexo que vem depois dele) ou
    estar numa tabela: o texto vai antes desse parágrafo, ou da tabela."""
    poe, tira = collections.defaultdict(list), []
    for m in DESENHO.finditer(html):
        caixas = caixas_do_desenho(m[1])
        vertical = texto_vertical(caixas)
        linhas = fileiras(c for k, c in enumerate(caixas) if k not in vertical)
        if not linhas:
            continue
        antes = html[: m.start()]
        ancora = next((p.start() for p in reversed(list(re.finditer(r"<p\b[^>]*>", antes[-20000:], re.I)))), None)
        ancora = m.start() if ancora is None else len(antes) - len(antes[-20000:]) + ancora
        if re.search(r"</p\s*>", html[ancora : m.start()], re.I):
            ancora = m.start()
        abertas = []
        for t in re.finditer(r"<(/?)table\b", html[:ancora], re.I):
            if t[1]:
                if abertas:
                    abertas.pop()
            else:
                abertas.append(t.start())
        poe[abertas[0] if abertas else ancora].append("<p>" + "<br>".join(htmllib.escape(linha, quote=False) for linha in linhas) + "</p>")
        tira.append((m.start(), m.end()))
    if not tira:
        return html
    saida, cortes = [], sorted({0, len(html), *poe, *(a for a, _ in tira), *(b for _, b in tira)})
    for a, b in zip(cortes, cortes[1:]):
        saida += poe.get(a, [])
        if not any(x <= a and b <= y for x, y in tira):
            saida.append(html[a:b])
    return "".join(saida)


def imagens_do_ato(corpo, url, sha_da_imagem):
    """Endereços das imagens que não são o brasão. A imagem que o site não tem (ou que aponta para o disco de quem salvou a
    página) só é tomada por ele se tem o seu nome ou vem antes de todo o texto; o brasão grande depois do texto está no lugar
    da imagem de um anexo, que a fonte sobrescreveu."""
    saida = []
    for img in sorted([*IMAGEM.finditer(corpo), *quadros_vml(corpo)], key=lambda m: m.start()):
        if any(lado <= PONTO for lado in lados(img[0])):  # fio ou ponto
            continue
        src = re.search(r"""\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", img[0], re.I)
        endereco = urllib.parse.urljoin(url, htmllib.unescape(next((g for g in src.groups() if g), "")).strip()) if src else ""
        if embutida := re.match(r"data:image/[\w.+-]+;base64,", endereco):
            sha = sha_dos_bytes(endereco[embutida.end():])
            endereco = endereco[: embutida.end()] + "… sha256 " + sha
        elif endereco.startswith("http"):
            sha = sha_da_imagem(urllib.parse.quote(endereco, safe=":/%?&=#"))
        else:
            sha = None
        no_comeco = not texto_visivel_html(corpo[: img.start()])
        falta = sha is None and (endereco.endswith("/brasao.png") or no_comeco)
        if falta or sha in BRASOES and (no_comeco or max(lados(img[0]), default=0) < BRASAO_GRANDE):
            continue
        saida.append(endereco)
    return list(dict.fromkeys(saida))


def converter(html, url, sha_da_imagem, imagens=None, do_word=False):
    """HTML da fonte -> Markdown, com as travas do cabeçalho deste módulo. As imagens que não são o brasão vão para a lista
    `imagens`; sem ela, retêm a norma. `do_word`: ver tachado_do_word."""
    try:
        html = tachado_explicito(html)  # antes de tirar os comentários: a folha de estilo do Word vem dentro de um
    except ValueError as e:
        raise Retida(f"tachado por classe de CSS: {e}") from e
    html = re.sub(r"<(/?)pre\b", r"<\1div", COMENTARIO.sub("", desenhos_vml(html)), flags=re.I)  # o Word usa o <pre> como parágrafo
    if do_word:
        html = tachado_do_word(html)
    corpo = re.sub(r"<head\b.*?</head>", "", html, flags=re.S | re.I)
    if CONTROLE.search(corpo):
        raise Retida("a decodificação não reconheceu todos os caracteres")
    for endereco in imagens_do_ato(corpo, url, sha_da_imagem):
        if imagens is None:
            raise Retida("imagem no corpo que não é o brasão: " + endereco[:200])
        imagens.append(endereco)
    if m := NAO_REPRESENTADO.search(corpo):
        raise Retida(f"marcação que o Markdown não representa: {m[1].lower()}")
    tachado, oculto = marcado_na_fonte(html)
    if oculto:
        raise Retida("trecho oculto na página: " + oculto[:60])
    html = IMAGEM.sub("", html)
    for fragmento in releitura.tentativas(desmontar_leiaute(html)):
        try:
            md = releitura.desproteger(html_para_md(fragmento))
        except ValueError as e:
            raise Retida(f"conversão do corpo: {e}") from e
        if releitura.mesmo_texto(html, md):
            break
    else:
        raise Retida("conversão do corpo: o texto do Markdown difere do texto da página")
    if len(so_letras(md)) < 40:
        raise Retida("texto vazio")
    if tachado_do_markdown(md) != tachado:
        raise Retida("conversão do corpo: o alcance do tachado difere do da página")
    return tachado_que_aparece(md)


def texto_do_arquivo(bruto, imagens):
    """(Markdown, descrição da versão) do texto que a fonte só dá em PDF, DOC ou DOCX."""
    if bruto.startswith(b"%PDF"):
        try:
            md, texto = texto_sem_carimbo(bruto)
            achadas = imagens_alem_de(bruto, IMAGENS_DE_PDF)
        except (ValueError, OSError, subprocess.SubprocessError) as e:
            raise Retida(f"PDF: {e}") from e
        if estado_das_imagens(texto, achadas) == "pagina_em_imagem_sem_transcricao":
            raise Retida("PDF: página só em imagem")
        imagens += [f"página {n}, {dimensoes}" for n, dimensoes in achadas]
        return md, VERSAO_ARQUIVO.format("PDF")
    try:
        html, com_imagem = html_fiel(bruto)
        if com_imagem:
            imagens.append("imagem ou objeto dentro do arquivo")
        return converter(html, "", lambda _: None), VERSAO_ARQUIVO.format("Word")
    except NaoTranscrito as e:
        raise Retida(f"arquivo do Word: {e}") from e


def epigrafe_de(md, it, comeco, conferida=""):
    """A linha da epígrafe da norma; retém a que traz o texto de outra. `conferida`: a que tem erro de digitação, como o texto a traz."""
    if not comeco:
        return ""
    numero = "[. -]{0,2}".join(re.findall(r"[^\W_]", it["numero"]))  # "8.258", "8 258", "8. 258" e, com letra, "8.435-A"
    regex = re.compile(rf"{comeco}[ ,]*(?:ESTADUAL )?(?:N[º°ªo.\s]*)?0*{numero}(?![\d.]*\d)(?!-?[A-Z]\b)", re.I)
    for ln in [ln for ln in md.splitlines() if ln.strip()][:16]:
        ln = re.sub(r"^\( ?\) ?", "", " ".join(re.sub(r"[*\\#~\xad]", "", ln).split()))  # "(*) RESOLUÇÃO", a da republicação
        if conferida and ln == conferida or regex.match(ln):
            return ln
    raise Retida("epígrafe da norma não encontrada no texto")


def data_iso(valor):
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", valor or "")
    try:
        return dt.date(int(m[3]), int(m[2]), int(m[1])).isoformat() if m else ""
    except ValueError:
        return ""


def perto(a, b, dias=DIAS_ATE_PUBLICAR):
    return bool(a and b) and abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days) <= dias


def publicada_no_ano_seguinte(data, data_na_lista):
    """A norma assinada num ano que a listagem traz pela publicação, meses depois. O mesmo dia e mês em anos seguidos é erro
    de digitação, do texto ou da listagem."""
    return bool(data and data_na_lista) and int(data_na_lista[:4]) - int(data[:4]) == 1 and data[5:] != data_na_lista[5:]


def por_extenso(data):
    ano, mes, dia = data.split("-")
    return re.compile(rf"\b0?{int(dia)}[º°o]? de {MESES[int(mes) - 1]} de {ano}", re.I)


def data_do_fecho(corpo, perto_de):
    """Data do fecho ("Palácio Domingos Martins, em 29 de novembro de 1971"), para a epígrafe que só traz número e ano: a
    data da listagem costuma ser a da publicação. "Vitória, em 22 de janeiro de 1955", depois do fecho, é a da secretaria que a publicou."""
    achados = [m for linha in corpo.splitlines() if (m := FECHO.search(re.sub(r"[*\\~]", "", linha))) and m[2].lower() in MESES]
    achados = [m for m in achados if not re.match("Vit|Aracaju", m[0], re.I)] or achados
    achado = f"{achados[-1][3]}-{MESES.index(achados[-1][2].lower()) + 1:02d}-{int(achados[-1][1]):02d}" if achados else ""
    try:
        return achado if perto(achado, perto_de) else ""
    except ValueError:
        return ""


def chaves(texto):
    """Palavras e números que dizem de que trata um texto, sem acento; a quebra de linha não parte a palavra."""
    sem_acento = unicodedata.normalize("NFKD", re.sub(r"-\n\s*", "", texto).lower()).encode("ascii", "ignore").decode()
    return [w for w in re.findall(r"[a-z]{3,}|\d{2,}", sem_acento) if w not in COMUNS]


def ausentes(palavras, corpo):
    presentes = set(chaves(corpo)) | set(chaves(corpo.replace("-\n", " ")))
    corrido = re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", corpo.lower()).encode("ascii", "ignore").decode())
    return [w for w in palavras if w not in presentes and w not in corrido]


def semelhanca(ementa, corpo):
    """Parte das palavras da ementa que o texto traz (1 quando ela não tem palavra que distinga o ato)."""
    palavras = set(chaves(ementa))
    return 1 - len(ausentes(palavras, corpo)) / len(palavras) if palavras else 1.0


def ementa_de_outra(ementa, corpo):
    """Se a ementa da listagem é de outra norma: o texto não traz a metade das palavras dela, ou nenhuma do nome de quem ela homenageia."""
    nome = chaves(re.split(r"\b(?:ao|aos|à|às|a|as|o)\b", ementa)[-1]) if CONCEDE.search(ementa) else []
    return semelhanca(ementa, corpo) < 0.5 or (len(nome) > 1 and len(ausentes(nome, corpo)) == len(nome))


VERBO = re.compile(r"(?:Abre|Altera|Autoriza|Concede|Cria|Dá|Dispõe|Inclui|Institui|Prorroga|Revoga) [^*]+$")


def mais_especifica(ementa, propria):
    """Se a ementa da listagem diz tudo o que a do texto diz ("Abre crédito suplementar para o fim que especifica") e mais alguma
    coisa, e é mesmo ementa: a listagem às vezes traz a justificativa ("Indicação do Sr. …") ou uma anotação ("* Ver Decreto …")."""
    sem_praxe = re.sub(r"para os? fi(?:m|ns) que especifica|[, ]+d[eo] \d+\.\d+\.\d{4}|poder executivo a abrir|\babre\b", " ", propria, flags=re.I)
    return bool(VERBO.match(ementa)) and not ausentes(set(chaves(sem_praxe)), ementa)


def ementa_do_texto(corpo, epigrafe):
    """A ementa que o próprio texto traz, entre a epígrafe e a autoridade; "" quando ele não a traz assim."""
    partes, achou = [], False
    for linha in corpo.splitlines():
        ln = " ".join(re.sub(r"[*\\#~>]", "", linha).split())
        if not achou:
            achou = re.sub(r"^\( ?\) ?", "", ln) == epigrafe
        elif AUTORIDADE.match(ln):
            break
        elif ln and not NOTA.match(ln):  # a nota de alteração ou de revogação
            partes.append((ln, bool(re.fullmatch(r"(?:~~.*~~|[\W_])+", linha.strip()))))
    else:
        return ""
    if not all(tachada for _, tachada in partes):  # a redação anterior, se a vigente vem ao lado
        partes = [(ln, tachada) for ln, tachada in partes if not tachada]
    partes = [re.sub(r"\s*\((?:Redação|Ementa) dada [^()]*\)\.?$", "", ln) for ln, _ in partes]
    texto = ""
    for parte in partes:  # "Espírito-" + "Santense" fica com o hífen; "conce-" + "dendo", não
        juntar = texto.endswith("-") and parte[0].isalpha()
        texto = (texto[:-1] if juntar and parte[0].islower() else texto) + ("" if juntar or not texto else " ") + parte
    return texto if 15 < len(texto) < 900 and not re.match(r"(?:de )?\d|art\.", texto, re.I) else ""


def chave_da_norma(it):
    return it["tipo"], re.sub(r"\W", "", it["numero"]).lstrip("0").upper(), it["ano"]


def repetida(fonte, it, corpo, irmas):
    """Código da norma de mesma espécie, número e ano que, com o mesmo texto, fica no lugar desta: a de ementa mais parecida
    com ele ou, entre iguais, a de código menor."""
    def ordem(n):
        return -round(semelhanca(n["ementa"], corpo), 2), int(n["cod"])
    for outra in irmas:
        if outra["cod"] != it["cod"] and ordem(outra) < ordem(it) and not outra["situacao"].lower().startswith("não emitida"):
            try:
                if so_letras(ler(fonte, outra)[0]) == so_letras(corpo):
                    return outra["cod"]
            except Retida:
                continue
    return ""


def ler(fonte, it, url=""):
    """(Markdown, descrição da versão, endereço, bytes da fonte, imagens sem transcrição) do texto da norma; com `url`, do
    endereço já conhecido."""
    if outro := CONFERIDAS[fonte.uf].get(it["cod"], {}).get("texto_em"):
        url = fonte.base + outro
    if url:
        nome = it["cod"] + ("-original" if outro else "") + ".gz"
        st, bruto, ctype = fonte.baixar(url, os.path.join(fonte.pasta, "textos", nome))
        if st != 200 or not bruto:
            raise Retida(f"texto: HTTP {st}")
    else:
        url, bruto, ctype = fonte.texto(it, fonte.cfg["tipos"][it["tipo"]][2])
    imagens = []
    if formato(bruto) or bruto.startswith(b"%PDF"):
        corpo, versao = texto_do_arquivo(bruto, imagens)
    else:
        do_word = "do_word" in CONFERIDAS[fonte.uf].get(it["cod"], {})
        corpo, versao = converter(decodificar(bruto, ctype), url, fonte.sha_da_imagem, imagens, do_word), VERSAO_HTML
    return corpo, versao, url, bruto, imagens


def endereco_da_norma(fonte, it):
    return f"{fonte.base}/legislacao/norma.aspx?id={it['cod']}"


def montar(fonte, it, irmas=(), url=""):
    """(caminho do Markdown e o da fonte, bytes dela, cabeçalho, título, corpo, imagens) da norma; Retida quando ela não entra.

    `irmas`: as de mesma espécie, número e ano na listagem. `url`: o endereço do texto, quando já se sabe."""
    pasta, nome, prefixos, comeco = fonte.cfg["tipos"][it["tipo"]]
    if it["situacao"].lower().startswith("não emitida"):
        raise Retida("não emitida, segundo a fonte (" + it["situacao"] + ")")
    if not it["numero"]:
        raise Retida("título sem número na listagem: " + it["titulo"])
    corpo, versao, url, bruto, imagens = ler(fonte, it, url)
    data_na_lista = data_iso(it["data"])
    conferida = CONFERIDAS[fonte.uf].get(it["cod"], {})
    epigrafe = epigrafe_de(corpo, it, "" if "sem_epigrafe" in conferida else comeco, conferida.get("epigrafe", ""))
    if outra := repetida(fonte, it, corpo, irmas):
        raise Retida(f"repete o texto da norma de código {outra}, que tem a mesma espécie, número e ano")
    da_epigrafe, do_fecho = data_do_texto(epigrafe), data_do_fecho(corpo, data_na_lista)
    data = conferida.get("data") or da_epigrafe or do_fecho or data_na_lista
    ano, observacao = it["ano"], conferida.get("observacao", "")
    if "data" in conferida:
        if da_epigrafe and da_epigrafe != data and not observacao:
            observacao = f"A epígrafe do texto traz a data {da_epigrafe}; o número da norma, o fecho ou a publicação dão {data}."
    elif da_epigrafe and do_fecho and do_fecho == data_na_lista and da_epigrafe != do_fecho:  # as duas contra uma
        data, observacao = do_fecho, observacao or f"A epígrafe do texto traz a data {da_epigrafe}; o fecho e a listagem da fonte dão {do_fecho}."
    if "ano_do_texto_errado" in conferida:
        observacao = f"A epígrafe do texto traz a data {da_epigrafe}; o número da norma e a listagem da fonte dão {data_na_lista}."
        data = data_na_lista
    elif data[:4] != ano and not perto(data, data_na_lista) and not publicada_no_ano_seguinte(data, data_na_lista):
        # perto: assinada em dezembro, publicada em janeiro; o ano da listagem é o da publicação
        if not (data and por_extenso(data).search(corpo.split("\n\n", 1)[-1])):
            raise Retida(f"data da epígrafe ({data or 'ausente'}) fora do ano da norma ({ano})")
        ano = data[:4]  # o fecho do texto confirma a epígrafe: é a listagem que erra o ano
    numero = re.sub(r"\D", "", it["numero"])
    titulo = f"{NOME_NO_TITULO.get((fonte.uf, it['tipo']), nome)} nº {it['numero']}/{ano}"
    propria = ementa_do_texto(corpo, epigrafe) if ementa_de_outra(it["ementa"], corpo) else ""
    if propria and mais_especifica(it["ementa"], propria):
        propria = ""
    if "do_word" in conferida:
        observacao = "A página mostra tachado também o que o Word marca como não tachado, como a redação em vigor; o arquivo segue o Word."
    if "texto_de_outra" in conferida:
        propria, observacao = "", f"O texto da página, fora a epígrafe, é o da {conferida['texto_de_outra']}."
    meta = [
        ("titulo", titulo),
        ("uf", fonte.uf),
        ("tipo", nome),
        ("numero", it["numero"]),
        ("data", data),
        ("ementa", propria or it["ementa"]),
        ("situacao", it["situacao"]),
        ("revogada", it["situacao"].lower().startswith("revogad")),
        ("versao_texto", versao),
        ("fonte", endereco_da_norma(fonte, it)),
        ("arquivo", url),
    ]
    if propria:
        meta.append(("ementa_na_fonte", it["ementa"]))
    if data_na_lista and data != data_na_lista:
        meta.append(("data_na_fonte", data_na_lista))
    if observacao:
        meta.append(("observacao_fonte", observacao))
    if imagens:
        meta.append(("imagens_nao_transcritas", f"{len(imagens)}: " + "; ".join(imagens)))
    md, destino_da_fonte = caminhos(fonte.uf, pasta, ano, f"{prefixos[0].lower()}-{numero}-{ano}-id{it['cod']}")
    return md, destino_da_fonte, bruto, meta, titulo, corpo, imagens


def pendencia(fonte, it, md, bruto, imagens):
    """Linha do manifesto das normas com imagem sem transcrição."""
    return {"path": os.path.relpath(md, os.path.dirname(RAIZ_ESTADUAIS)), "estado": "conteudo_visual_sem_transcricao",
            "fonte": endereco_da_norma(fonte, it), "sha256_html": hashlib.sha256(bruto).hexdigest(), "imagens": imagens}


def processar(fonte, it, irmas=()):
    """Grava a norma; devolve a linha do manifesto quando ela tem imagem sem transcrição."""
    md, destino_da_fonte, bruto, meta, titulo, corpo, imagens = montar(fonte, it, irmas)
    gravar(md, destino_da_fonte, bruto, meta, f"# {titulo}\n\n{corpo}")
    return pendencia(fonte, it, md, bruto, imagens) if imagens else None


# ---------------------------------------------------------------------------------------------------------- releitura
def reler_norma(fonte, it, caminho, hoje):
    """(situação, caminho novo, texto novo do arquivo ou None, pendência) da releitura de uma norma publicada.

    Do cabeçalho gravado ficam o número que só difere nos zeros, o nome do arquivo, a descrição própria da versão e os campos que
    este coletor não grava. A norma que mudaria de pasta não muda, salvo a de CONFERIDAS."""
    with open(caminho, encoding="utf-8") as f:
        antigo = f.read()
    gravado, _, corpo_antigo = releitura.cabecalho_e_corpo(antigo)
    campos = dict(linha.split(": ", 1) for linha in gravado.split("\n"))
    try:
        md, _, bruto, meta, titulo, corpo, imagens = montar(fonte, it, url=json.loads(campos["arquivo"]))
    except Retida as e:
        return f"retida: {e}", caminho, None, None
    conferida = CONFERIDAS[fonte.uf].get(it["cod"], {})
    if not {"numero", "ano", "tipo"} & set(conferida):
        if os.path.dirname(md) != os.path.dirname(caminho):
            return f"muda de ano: {dict(meta)['data']}", caminho, None, None
        md = caminho
        if json.loads(campos["numero"]).lstrip("0") == dict(meta)["numero"].lstrip("0"):
            titulo = json.loads(campos["titulo"])
            meta = [(k, titulo if k == "titulo" else json.loads(campos["numero"]) if k == "numero" else v) for k, v in meta]
    if not campos["versao_texto"].startswith(('"HTML do sistema', '"PDF')):
        meta = [(k, json.loads(campos[k]) if k == "versao_texto" else v) for k, v in meta]
    falta = pendencia(fonte, it, md, bruto, imagens) if imagens else None
    situacao = releitura.comparar(corpo_antigo, corpo.strip())
    if situacao.startswith("a página"):
        if "texto_em" not in conferida:
            return situacao, caminho, None, None
        situacao = "com texto novo"
    sabidos = {k for k, _ in meta} | {"baixado_em", "data_na_fonte", "ementa_na_fonte", "imagens_nao_transcritas", "observacao_fonte"}
    linhas = cabecalho(meta) + [f"{k}: {v}" for k, v in campos.items() if k not in sabidos]
    if situacao in ("igual", "mesmo texto"):  # o corpo gravado fica
        corpo = corpo_antigo.rstrip("\n") + "\n"
        if md == caminho and sorted(linhas) == sorted(ln for ln in gravado.split("\n") if not ln.startswith("baixado_em: ")):
            return situacao, caminho, None, falta
        situacao = "só o cabeçalho"
    return situacao, md, "\n".join(["---", *linhas, f"baixado_em: {hoje}", "---", ""]) + f"# {titulo}\n\n{corpo}", falta


def reler(fonte, itens, hoje, aplicar):
    """Relê as normas publicadas até a véspera com as regras de hoje; o arquivo cujo texto a página não traz inteiro não muda."""
    publicadas = {m[1]: p for p in glob.glob(os.path.join(RAIZ_ESTADUAIS, fonte.uf, "*", "*", "*.md")) if (m := re.search(r"-id(\d+)\.md$", p))}
    conta, com_imagem, lidas = collections.Counter(), [], set()
    try:
        for it in sorted((i for i in itens if i["cod"] in publicadas), key=lambda i: int(i["cod"])):
            caminho = publicadas[it["cod"]]
            with open(caminho, encoding="utf-8") as f:
                if f"\nbaixado_em: {hoje}\n" in f.read(8000):
                    continue
            try:
                situacao, md, novo, falta = reler_norma(fonte, it, caminho, hoje)
            except ForaDoCache:
                situacao, md, novo, falta = "fora do cache", caminho, None, None
            conta[re.sub(r"não traz \d+ palavras", "não traz palavras", situacao)] += 1
            if situacao.startswith(("a página", "retida", "muda de ano")):
                print(f"[{fonte.uf}] {os.path.relpath(caminho, RAIZ_ESTADUAIS)}: {situacao}", flush=True)
            if not situacao.startswith(("a página", "retida", "muda de ano", "fora do cache")):
                lidas.add(endereco_da_norma(fonte, it))
            if falta:
                com_imagem.append(falta)
            if novo and aplicar:
                if md != caminho:
                    os.makedirs(os.path.dirname(md), exist_ok=True)
                    os.replace(caminho, md)
                with open(md + ".tmp", "w", encoding="utf-8") as f:
                    f.write(novo)
                os.replace(md + ".tmp", md)
    finally:  # a releitura interrompida também registra as imagens do que gravou
        if aplicar:
            registrar_imagens(fonte.uf, com_imagem, lidas)
    print(f"[{fonte.uf}]", dict(conta), len(com_imagem), "com imagem sem transcrição", flush=True)


# ------------------------------------------------------------------------------------------------------------- coleta
def faixa_de_anos(valor):
    anos = set()
    for parte in (valor or "").split(","):
        if m := re.fullmatch(r"(\d{4})-(\d{4})", parte):
            anos |= {str(a) for a in range(int(m[1]), int(m[2]) + 1)}
        elif parte:
            anos.add(parte)
    return anos


def codigos_no_acervo(uf):
    return {m[1] for p in glob.glob(os.path.join(RAIZ_ESTADUAIS, uf, "*", "*", "*.md")) if (m := re.search(r"-id(\d+)\.md$", p))}


def reconciliar(arquivo, vistos, registros):
    """Refaz o registro de falhas: o desta rodada e o das normas que ela não viu; a norma que entrou no acervo sai."""
    mantidos = {}
    if os.path.exists(arquivo):
        with open(arquivo, encoding="utf-8") as f:
            for linha in f:
                d = json.loads(linha)
                if re.fullmatch(r"\d+", str(d.get("cod") or "")) and d["cod"] not in vistos:
                    mantidos[d["cod"]] = d
    por_norma = {**mantidos, **{d["cod"]: d for d in registros if d.get("cod")}}
    linhas = [por_norma[c] for c in sorted(por_norma, key=int)] + [d for d in registros if not d.get("cod")]
    with open(arquivo + ".tmp", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in linhas)
    os.replace(arquivo + ".tmp", arquivo)


def registrar_imagens(uf, novas, lidas=()):
    """Junta as normas com imagem ao manifesto do Estado e ao registro de pendências de integralidade. `lidas`: as fontes das normas
    lidas agora, que saem deles se já não têm imagem."""
    arquivo = os.path.join(RAIZ_ESTADUAIS, uf, "_anexos_pendentes.jsonl")
    linhas = {}
    if os.path.exists(arquivo):
        with open(arquivo, encoding="utf-8") as f:
            linhas = {d["path"]: d for d in map(json.loads, f)}
    elif not novas:
        return
    lidas = {d["fonte"] for d in novas}.union(lidas)  # a que mudou de pasta deixa o caminho antigo
    linhas = {caminho: d for caminho, d in linhas.items() if d["fonte"] not in lidas}
    linhas.update({d["path"]: d for d in novas})
    releitura.registrar(list(linhas.values()), arquivo, MOTIVOS, "scripts/estados/spl_agape.py", dt.date.today().isoformat())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("uf", choices=sorted(CONFIG))
    p.add_argument("--tipos", help="códigos da fonte, separados por vírgula (padrão: todos os da configuração)")
    p.add_argument("--anos", help="2026, 2024-2026 ou 1975,1980")
    p.add_argument("--listar", action="store_true", help="só o índice")
    p.add_argument("--relistar", action="store_true", help="refaz a listagem que já está em cache")
    p.add_argument("--reler", action="store_true", help="relê as normas publicadas antes de hoje; sem --aplica, só mostra")
    p.add_argument("--aplica", action="store_true", help="com --reler, grava")
    p.add_argument("--so-cache", action="store_true", help="não baixa nada: só o que já está em cache")
    p.add_argument("--max", type=int, help="só as N primeiras que faltam")
    p.add_argument("--rps", type=float, default=1.0, help="requisições por segundo")
    p.add_argument("--linhas", type=int, default=3, help="normas processadas ao mesmo tempo")
    a = p.parse_args()
    fonte = Fonte(a.uf, a.rps, a.so_cache)
    tipos = a.tipos.split(",") if a.tipos else list(fonte.cfg["tipos"])
    itens, registros = fonte.indice(tipos, faixa_de_anos(a.anos), a.relistar)
    if a.listar:
        return
    if a.reler:
        reler(fonte, itens, dt.date.today().isoformat(), a.aplica)
        return
    ordem = list(fonte.cfg["tipos"])  # a norma cuja espécie a listagem erra pode não ser das espécies pedidas
    itens.sort(key=lambda i: (ordem.index(i["tipo"]), i["ano"], i["numero"].zfill(8), int(i["cod"])))
    no_acervo = codigos_no_acervo(a.uf)
    faltam = [i for i in itens if i["cod"] not in no_acervo][:a.max]
    print(f"[{a.uf}] {len(itens)} normas no índice, {len(faltam)} a coletar", flush=True)
    vistos, conta, inicio = {i["cod"] for i in itens if i["cod"] in no_acervo}, collections.Counter(), time.time()

    com_imagem, irmas = [], collections.defaultdict(list)
    for i in itens:
        irmas[chave_da_norma(i)].append(i)

    def tarefa(it):
        try:
            if pendencia := processar(fonte, it, irmas[chave_da_norma(it)]):
                com_imagem.append(pendencia)
            return it, "novo", ""
        except Retida as e:
            return it, "sem_texto", str(e)
        except ForaDoCache:
            return it, "fora do cache", ""
        except Exception as e:  # rede: fica para a próxima rodada
            return it, "erro", f"erro: {str(e)[:160]}"

    with concurrent.futures.ThreadPoolExecutor(a.linhas) as ex:
        for n, (it, estado, motivo) in enumerate(ex.map(tarefa, faltam), 1):
            conta[estado] += 1
            if estado != "fora do cache":
                vistos.add(it["cod"])
            if motivo:
                registros.append({"cod": it["cod"], "norma": it["titulo"], "motivo": motivo, "status": estado})
            if n % 100 == 0:
                resta = (time.time() - inicio) / n * (len(faltam) - n) / 60
                print(f"[{a.uf}] {n}/{len(faltam)} {dict(conta)} ~{resta:.0f} min restantes", flush=True)
    reconciliar(os.path.join(RAIZ_ESTADUAIS, a.uf, "_falhas.jsonl"), vistos, registros)
    registrar_imagens(a.uf, com_imagem)
    print(f"[{a.uf}] FIM {dict(conta)}", flush=True)


if __name__ == "__main__":
    main()
