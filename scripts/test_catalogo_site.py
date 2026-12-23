"""Regressões do gerador do site de consulta (catalogo_site.py)."""
import base64
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import threading
import unittest
from xml.etree import ElementTree
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogo_site  # noqa: E402

APP_JS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "app.js")
GIT = ["git", "-c", "user.name=Teste", "-c", "user.email=teste@exemplo.invalid", "-c", "commit.gpgsign=false",
       "-c", "core.hooksPath=/dev/null", "-c", "init.defaultBranch=main"]

# consultas e títulos com as armadilhas de normalização: datas, milhar, ordinais, acentos, zeros
AMOSTRAS = [
    "Lei nº 8.078, de 11 de setembro de 1990",
    "Decreto-Lei 5.452/1943",
    "LEI COMPLEMENTAR Nº 101, DE 4 DE MAIO DE 2000",
    "Lei 8078/90",
    "portaria 0045 de 1º de janeiro de 2020",
    "1o de abril de 2021 e 1° de maio de 2022",
    "Resolução CONAMA nº 357/2005",
    "R$ 1.234.567,89 e 3.5 e 10.000.000",
    "03/02/2021, 3-2-2021 e 3.2.2021",
    "CNPJ 12.345.678/0001-90",
    "art. 5º, inciso XI",
    "AÇÃO CIVIL PÚBLICA — São Paulo/SP",
    "  espaços\tvários\n e não-separável ",
    "Lei 14.133/2021 (Lei de Licitações e Contratos Administrativos)",
    "x y z 0 00 000 007",
    "Ementa:Dispõe sobre a ÇÃO",
    "licitações, contratações e pregões",
]


def cabecalho(**campos):
    linhas = ["---"]
    for k, v in campos.items():
        linhas.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False)))
    return "\n".join(linhas + ["---", ""])


ACERVO = {
    "constituicao.md": "# Constituição da República Federativa do Brasil de 1988\n\n"
                       "Nós, representantes do povo brasileiro, reunidos em Assembleia Nacional Constituinte...\n\n"
                       "Art. 1º A República Federativa do Brasil...\n",
    "federal/leis-ordinarias/1990/lei-8078-1990-09-11.md":
        cabecalho(titulo="Lei nº 8.078 de 11/09/1990", tipo="Lei Ordinária", numero="8078", data="1990-09-11",
                  ementa="Dispõe sobre a proteção do consumidor e dá outras providências.",
                  fonte="https://normas.leg.br/?urn=urn:lex:br:federal:lei:1990-09-11;8078")
        + "# Lei nº 8.078\n\nArt. 1º O presente código estabelece normas de proteção e defesa do consumidor.\n",
    "federal/leis-ordinarias/1990/lei-8079-1990-09-13.md":
        cabecalho(titulo="Lei nº 8.079 de 13/09/1990", tipo="Lei Ordinária", numero="8079", data="1990-09-13",
                  ementa="Altera a Lei nº 8.078, de 11 de setembro de 1990.", revogada=True)
        + "# Lei nº 8.079\n\nArt. 1º ...\n",
    "federal/decretos/2026/dec-13135-2026-10-09.md":
        cabecalho(titulo="Decreto nº 13.135 de 09/10/2026", tipo="Decreto", numero="13135", data="2026-10-09")
        + "# Decreto nº 13.135\n\nO PRESIDENTE DA REPÚBLICA, no uso da atribuição que lhe confere o art. 84,\n\n"
          "DECRETA:\n\nArt. 1º Fica regulamentado o serviço de atendimento ao consumidor.\n",
    "federal/leis/l-1.md": cabecalho(titulo="Lei solta na pasta", tipo="Lei", numero="1", data="2001-01-01",
                                     ementa="Teste de pasta com normas e subpastas."),
    "federal/leis/2020/l-2.md": cabecalho(titulo="Lei 2", tipo="Lei", numero="2", data="2020-01-01", ementa="Subpasta."),
    "federal/leis-x/l-3.md": cabecalho(titulo="Lei 3", tipo="Lei", numero="3", data="2020-01-01", ementa="Irmã."),
    "municipais/SP/campinas/leis-ordinarias/2020/lei-16000-2020.md":
        cabecalho(titulo="Lei nº 16.000 de 02/01/2020", tipo="Lei Ordinária", numero="16000", data="2020-01-02",
                  municipio="Campinas", uf="SP", ementa="Institui o plano diretor.", versao_texto="original (OCR)")
        + "# Lei\n\nTexto.\n",
    "estaduais/DF/portarias/2020/port-N° 322-2020-09-16.md":
        cabecalho(titulo="Portaria nº 322, de 16/09/2020", tipo="Portaria", numero="322", data="2020-09-16",
                  ementa="Altera a Portaria nº 297."),
    "reguladores/anvisa/resolucoes/2020/rdc-1-2020.md":
        cabecalho(titulo="RDC nº 1", tipo="Resolução", numero="1", data="2020-01-01", ementa="Boas práticas."),
    "jurisprudencia/stf/controle-concentrado/adi-1.md":
        cabecalho(titulo="ADI nº 1 do STF", tribunal="STF", tipo="ADI", numero="1")
        + "# ADI nº 1 do STF\n\n## Registro original do CNJ\n\n```json\n"
        + json.dumps({"decisao": "MERITO", "textoDecisao": "O Tribunal decidiu. " * 1000, "textoEmenta": "EMENTA: Amianto."},
                     ensure_ascii=False, indent=2) + "\n```\n",
    # fora do catálogo: pastas de trabalho, ocultas, arquivos soltos e o que não é .md
    "federal/_trabalho/rascunho.md": "# rascunho\n",
    "federal/leis-ordinarias/.oculto/x.md": "# oculto\n",
    "README.md": "# Leia-me\n",
    "federal/leis-ordinarias/1990/anexo.txt": "anexo\n",
    "scripts/dados/pendencias-integralidade-publicadas/2026/lote.json": json.dumps({
        "data": "2026-12-01", "criterio": "teste",
        "pendentes": [{"path": "federal/leis-ordinarias/1990/lei-8079-1990-09-13.md", "motivo": "falta o anexo I"}]}),
    # o que uma norma fez com as outras; a última não está no acervo
    "federal/_relacoes/leis-ordinarias/1990.jsonl": "".join(json.dumps(r) + "\n" for r in (
        {"norma": "leis-ordinarias/1990/lei-8079-1990-09-13", "altera": {"leis-ordinarias/1990/lei-8078-1990-09-11": ["Art. 6, caput, Inciso 3", "§ 1º do Art. 7º"]},
         "revoga": {"leis-ordinarias/1990/lei-8078-1990-09-11": []}, "regulamenta": {"leis-ordinarias/1950/lei-1-1950-01-01": []}},
        {"norma": "leis-ordinarias/1950/lei-1-1950-01-01", "altera": {"leis-ordinarias/1990/lei-8078-1990-09-11": []}})),
    "federal/_relacoes/decretos/2020.jsonl": json.dumps(
        {"norma": "decretos/2026/dec-13135-2026-10-09", "regulamenta": {"leis-ordinarias/1990/lei-8078-1990-09-11": []},
         "revoga": {"leis-ordinarias/1990/lei-8079-1990-09-13": ["", "Art. 2"]}, "assuntos": ["Consumidor"]}) + "\n",
    "estaduais/_relacoes/MG.jsonl": json.dumps(
        {"norma": "MG/leis-ordinarias/1950/lei-2-1950", "altera": {"MG/leis-ordinarias/1949/lei-9-1949": ["Art. 5, § 2"]}, "revoga": {"MG/leis-ordinarias/1949/lei-1-1949": [""]}}) + "\n",
}
INCLUIDAS = [c for c in ACERVO if c.endswith(".md") and not c.startswith(("federal/_", "estaduais/_", "README")) and "/." not in c]


def criar_repo(raiz, arquivos):
    for caminho, conteudo in arquivos.items():
        destino = os.path.join(raiz, caminho)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "w", encoding="utf-8") as f:
            f.write(conteudo)
    subprocess.run(GIT + ["init", "-q", raiz], check=True)
    subprocess.run(GIT + ["-C", raiz, "add", "-A"], check=True)
    subprocess.run(GIT + ["-C", raiz, "commit", "-q", "-m", "acervo"], check=True)
    return subprocess.run(["git", "-C", raiz, "rev-parse", "HEAD"], check=True, stdout=subprocess.PIPE).stdout.decode().strip()


def gerar(repo, saida, *extra):
    with open(os.devnull, "w") as nulo, patch("sys.stderr", new=nulo):
        return catalogo_site.gerar(catalogo_site_args(repo, saida, *extra))


def catalogo_site_args(repo, saida, *extra):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida")
    ap.add_argument("--repo")
    ap.add_argument("--commit", default="HEAD")
    ap.add_argument("--estatico")
    ap.add_argument("--cache")
    ap.add_argument("--buscar-ausentes", action="store_true")
    ap.add_argument("--lote", type=int, default=50000)
    ap.add_argument("--escopo")
    ap.add_argument("--repo-github", default="dono/acervo")
    return ap.parse_args(["--saida", saida, "--repo", repo, *extra])


def ler_json(*partes):
    caminho = os.path.join(*partes)
    with (gzip.open if caminho.endswith(".gz") else open)(caminho, "rt", encoding="utf-8") as f:
        return json.load(f)


class Termos(unittest.TestCase):
    def test_numero_com_milhar_e_data_viram_um_termo_cada(self):
        self.assertEqual(catalogo_site.termos("Lei nº 8.078, de 11 de setembro de 1990"), ["lei", "8078", "1990"])
        self.assertEqual(catalogo_site.termos("Decreto 4.599 de 22/04/1975"), ["decreto", "4599", "1975"])

    def test_zeros_a_esquerda_caixa_e_acentos_nao_contam(self):
        self.assertEqual(catalogo_site.termos("PORTARIA 0045 — Licitações e CONTRATAÇÕES"),
                         ["portaria", "45", "licitacoes", "contratacoes"])
        self.assertEqual(catalogo_site.termos("0 00"), ["0", "0"])

    def test_palavras_comuns_e_de_uma_letra_ficam_fora(self):
        self.assertEqual(catalogo_site.termos("Dispõe sobre a criação do art. 5º e dá outras providências"),
                         ["criacao", "5"])

    def test_decimal_nao_e_milhar(self):
        self.assertEqual(catalogo_site.termos("3.5 e 1.234.567"), ["3", "5", "1234567"])


class Extracao(unittest.TestCase):
    def setUp(self):  # aqui importa que trecho do texto é o resumo; a caixa dele está em EmCaixaNormal
        sem_tabela = patch.object(catalogo_site, "grafia", lambda: ())
        sem_tabela.start()
        self.addCleanup(sem_tabela.stop)

    def test_registro_vem_do_cabecalho(self):
        reg = catalogo_site.extrair(ACERVO["federal/leis-ordinarias/1990/lei-8079-1990-09-13.md"], "lei-8079-1990-09-13.md")
        titulo, resumo, data, numero, tipo, marcas, municipio = reg
        self.assertEqual((titulo, data, numero, tipo, municipio),
                         ("Lei nº 8.079 de 13/09/1990", "1990-09-13", "8079", "Lei Ordinária", ""))
        self.assertEqual(resumo, "Altera a Lei nº 8.078, de 11 de setembro de 1990.")
        self.assertEqual(marcas, catalogo_site.SEM_VIGOR)

    def test_sem_ementa_o_resumo_e_o_comeco_do_texto_depois_do_preambulo(self):
        reg = catalogo_site.extrair(ACERVO["federal/decretos/2026/dec-13135-2026-10-09.md"], "dec-13135-2026-10-09.md")
        self.assertEqual(reg[1], "Art. 1º Fica regulamentado o serviço de atendimento ao consumidor.")
        self.assertTrue(reg[5] & catalogo_site.INICIO_DO_TEXTO)

    def resumo(self, titulo, *paragrafos):
        reg = catalogo_site.extrair(cabecalho(titulo=titulo) + f"# {titulo}\n\n" + "\n\n".join(paragrafos) + "\n", "x.md")
        self.assertEqual(bool(reg[5] & catalogo_site.INICIO_DO_TEXTO), bool(reg[1]))
        return reg[1]

    def test_a_ementa_que_esta_no_texto(self):
        prefeito = "O PREFEITO MUNICIPAL DE CAMPINAS, no uso das atribuições de seu cargo, sanciona a seguinte lei:"
        rua = "**Artigo 1º** - Fica denominada RUA ANA DE SOUZA a Rua 9 do Jardim Bassoli."
        casos = [
            # em caixa alta, depois do expediente; curta, leva o artigo 1º
            (("Lei nº 15.006, de 15 de maio de 2015", "Publicação DOM 16/05/2015 p.1", "LEI Nº 15.006 DE 15 DE MAIO DE 2015", "DENOMINA VIA PÚBLICA", prefeito, rua),
             "DENOMINA VIA PÚBLICA. Fica denominada RUA ANA DE SOUZA a Rua 9 do Jardim Bassoli."),
            # o artigo 1º que só repete a ementa não vai junto
            (("Portaria nº 9, de 1º de março de 2024", "Revoga a Portaria nº 5, de 2 de fevereiro de 2020.", "Art. 1º Revogar a Portaria nº 5, de 2 de fevereiro de 2020, publicada na Seção 1."),
             "Revoga a Portaria nº 5, de 2 de fevereiro de 2020."),
            # epígrafe, ementa e cláusula no mesmo parágrafo
            (("Decreto nº 31425, de 4 de setembro de 2019", "DECRETO Nº 31.425 de 04 de setembro de 2019 Altera o Quadro de Detalhamento da Despesa e dá outras providências. "
              "O PREFEITO MUNICIPAL DO SALVADOR, CAPITAL DO ESTADO DA BAHIA, no uso de suas atribuições, DECRETA:", "Art. 1º Fica alterado o quadro da Secretaria da Saúde."),
             "Altera o Quadro de Detalhamento da Despesa e dá outras providências. Fica alterado o quadro da Secretaria da Saúde."),
            (("Lei nº 2615", "LEI N° 2615 AUTORIZA O PREFEITO MUNICIPAL A CELEBRAR CONVÊNIO COM O GOVERNADOR DO ESTADO PARA OBRAS E DÁ OUTRAS PROVIDÊNCIAS. "
              "MARCIO MANETTI PORTO, Prefeito Municipal de Piratini, faz saber que a Câmara aprovou:"),
             "AUTORIZA O PREFEITO MUNICIPAL A CELEBRAR CONVÊNIO COM O GOVERNADOR DO ESTADO PARA OBRAS E DÁ OUTRAS PROVIDÊNCIAS."),
            (("Lei Ordinária nº 1.228, de 24 de novembro de 2011", "MUNICÍPIO DE JOAQUIM TÁVORA - PR CNPJ nº 76.966.845/0001-06 Rua Miguel Dias, nº 226 Fone: (43) 3559-1122",
              "LEI 1.228/2011 Autoriza a realização de parcelamento junto ao Instituto Nacional do Seguro Social e dá outras providências."),
             "Autoriza a realização de parcelamento junto ao Instituto Nacional do Seguro Social e dá outras providências."),
            # "Procedência:" e revogação antes; o número de outra norma não é epígrafe
            (("LEI Nº 9.454, de 8 de janeiro de 1994", "Procedência: Dep. Fulano de Tal", "Natureza: PL 12/93 DO: 14.850 de 10/01/94 Fonte: ALESC/Div. Documentação",
              "Revogada e Consolidada pela Lei nº 16.733/2015", "Alterada parcialmente pelas Leis: 11.030/99; 12.595/03", "Regulamentação Decreto: 4166-(30/03/06)", "Declara de utilidade pública.", "Fica declarado de utilidade pública o Hospital de Caridade."),
             "Declara de utilidade pública. Fica declarado de utilidade pública o Hospital de Caridade."),
            # epígrafe repetida, com "/2.026"; "Art. 1º." sozinho na linha
            (("LEI Nº 2.555 DE 09 DE JANEIRO DE 2026", "LEI Nº 2.555 DE 09 DE JANEIRO DE 2026\nLEI Nº 2.555 DE 09 DE JANEIRO DE 2026\nCONCEDE REVISÃO GERAL ANUAL AOS\nSERVIDORES PÚBLICOS MUNICIPAIS DO PODER EXECUTIVO, APOSENTADOS E PENSIONISTAS."),
             "CONCEDE REVISÃO GERAL ANUAL AOS SERVIDORES PÚBLICOS MUNICIPAIS DO PODER EXECUTIVO, APOSENTADOS E PENSIONISTAS."),
            (("DECRETO Nº 10.021/2.026", "DECRETO Nº 10.021/2.026 DENOMINA VIA PÚBLICA", "A Mesa da Câmara Municipal, no uso de suas atribuições legais, DECRETA:", "Art. 1º.", "Passa a denominar-se Rua José Maria a Rua S."),
             "DENOMINA VIA PÚBLICA. Passa a denominar-se Rua José Maria a Rua S."),
            # norma citada com data no começo da ementa não é lugar e data
            (("PORTARIA Nº 6.684, DE 27 DE JULHO DE 2022", "Altera os Anexos da Portaria STN nº 481, 18 de agosto de 2014 e revoga a Portaria STN/ME nº 5.780, de 28 de junho de 2022."),
             "Altera os Anexos da Portaria STN nº 481, 18 de agosto de 2014 e revoga a Portaria STN/ME nº 5.780, de 28 de junho de 2022."),
            (("Instrução Normativa nº 6, de 20 de agosto de 2018", "Altera a Instrução Normativa nº 6, de 29 de junho de 2012, do Ministério da Pesca, que trata do registro de pescador profissional."),
             "Altera a Instrução Normativa nº 6, de 29 de junho de 2012, do Ministério da Pesca, que trata do registro de pescador profissional."),
            (("Ato COTEPE/ICMS nº 2, de 2 de janeiro de 2026", "Altera o Ato COTEPE/ICMS n° 2, de 3 de janeiro de 2020, que divulga relação de contribuintes que operam por meio do gasoduto."),
             "Altera o Ato COTEPE/ICMS n° 2, de 3 de janeiro de 2020, que divulga relação de contribuintes que operam por meio do gasoduto."),
            # rótulo no meio da linha e ementa quebrada em dois parágrafos
            (("LEI Nº 290/2010", "LEI Nº 290/2010 Autoria: Vereador Fulano EMENTA: Dispõe sobre alteração de valores na", "Lei de Diretrizes Orçamentárias do Município de Tomazina, Estado do Paraná, para o período de 2010."),
             "Dispõe sobre alteração de valores na Lei de Diretrizes Orçamentárias do Município de Tomazina, Estado do Paraná, para o período de 2010."),
        ]
        for (titulo, *paragrafos), esperado in casos:
            self.assertEqual(self.resumo(titulo, *paragrafos), esperado)

    def test_sem_ementa_vale_o_que_a_norma_manda(self):
        casos = [
            # considerandos e preâmbulo em mais de um parágrafo
            (("Portaria nº 1.230", "O PROCURADOR-GERAL, no uso das atribuições que lhe confere", "a Lei nº 12.846, de 1º de agosto de 2013, resolve:", "Art. 1º Prorrogar o prazo da Comissão."),
             "Art. 1º Prorrogar o prazo da Comissão."),
            (("Portaria nº 311", "O DIRETOR DE METROLOGIA LEGAL, no exercício da delegação de competência;", "Considerando o constante do Processo 0052600/2026;",
              "De acordo com o Regulamento Técnico Metrológico; resolve:", "Aprovar a família de modelos ULTRAMAG de medidores de volume de água."),
             "Aprovar a família de modelos ULTRAMAG de medidores de volume de água."),
            (("PORTARIA nº 71", "O Procurador do Trabalho, no uso das atribuições legais que lhe são conferidas, considerando,", "com base em denúncia apresentada em face da empresa;",
              "que a prática denunciada pode violar as disposições da Constituição;", "a necessidade de prosseguir a investigação, resolve:", "I - Instaurar INQUÉRITO CIVIL em face da empresa, a fim de apurar os fatos."),
             "I - Instaurar INQUÉRITO CIVIL em face da empresa, a fim de apurar os fatos."),
            # "R E S O L V E", e o que vem depois da ordem no mesmo parágrafo
            (("Portaria nº 23", "O SECRETÁRIO DA CASA CIVIL, no uso de suas atribuições,", "R E S O L V E", "designar FULANA DE TAL para substituir o diretor.", "GABINETE DO SECRETÁRIO, em 29 de junho de 2018."),
             "Designar FULANA DE TAL para substituir o diretor."),
            (("Portaria nº 246426", "O Secretário de Estado, no uso de suas atribuições, resolve nomear FULANO DE TAL para o cargo de Assistente IV."), "Nomear FULANO DE TAL para o cargo de Assistente IV."),
            (("Portaria nº 109", "O DIRETOR EXECUTIVO DE CONTRATAÇÕES, no exercício da competência estabelecida no Regulamento, aplica à empresa TAL LTDA. a penalidade de multa de R$ 100,00 por atraso.", "Fulano da Silva"),
             "Aplica à empresa TAL LTDA. a penalidade de multa de R$ 100,00 por atraso."),
            (("Ato COTEPE/ICMS nº 7", "PUBLICAÇÃO DOU de 31.3.99", "A Comissão Técnica Permanente do ICMS, na 96ª reunião, com base no Convênio ICMS 72/97, decide aprovar a homologação do equipamento emissor de cupom fiscal.",
              "Brasília – DF, 25 de março de 1999"), "Aprovar a homologação do equipamento emissor de cupom fiscal."),
            (("DELIBERAÇÃO Nº 797", "Os Membros da Comissão Nacional de Segurança Pública nos Portos, presentes na 125ª Reunião Ordinária, após apreciação do Processo, deliberaram:",
              "a) Conceder, por cinco anos, a declaração de cumprimento do terminal.", "b) Determinar a publicação deste ato."), "A) Conceder, por cinco anos, a declaração de cumprimento do terminal."),
            (("PORTARIA Nº 4", "O BANCO DO BRASIL torna pública a prorrogação, por mais 180 (cento e oitenta) dias, do prazo dos trabalhos da Comissão."),
             "Torna pública a prorrogação, por mais 180 (cento e oitenta) dias, do prazo dos trabalhos da Comissão."),
            # o objeto do processo vem antes do interessado
            (("RESOLUÇÃO AUTORIZATIVA Nº 16.180", "Processo nº: 48500.003254/2025-31. Interessado: Companhia Jaguari de Energia. Objeto: Declarar de utilidade pública a área de terra da subestação."),
             "Declarar de utilidade pública a área de terra da subestação. Interessado: Companhia Jaguari de Energia."),
            # "Aprovar:" e o que se aprova; o pontilhado some
            (("Portaria nº 17.960", "Art. 1º Aprovar:", "I - a Instrução Suplementar nº 65-001, Revisão F.", "Art. 2º Entra em vigor hoje."), "Art. 1º Aprovar: I - a Instrução Suplementar nº 65-001, Revisão F."),
            (("Portaria nº 438", "Art. 1º A Portaria nº 5 passa a vigorar com a seguinte redação:", '"Art. 2º ........................... (NR)'),
             'Art. 1º A Portaria nº 5 passa a vigorar com a seguinte redação: "Art. 2º … (NR)'),
            # retificação: o que estava escrito e o que passa a valer
            (("Ato Declaratório Executivo SRRF05 nº 2, de 30 de janeiro de 2025", "Retificação", "No art. 2º do Ato Declaratório Executivo SRRF05 Nº 2, de 30 de janeiro de 2025, publicado no DOU nº 22,",
              "Onde se lê:", '"26/01/2026"', "Leia-se:", '"27/01/2026"'),
             'No art. 2º do Ato Declaratório Executivo SRRF05 Nº 2, de 30 de janeiro de 2025, publicado no DOU nº 22, Onde se lê: "26/01/2026" Leia-se: "27/01/2026"'),
            # norma inteira num bloco de texto corrido
            (("LEI Nº 2.102, DE 14 DE JULHO DE 2009", "Página 1 da camada textual do PDF:", "```text\nLEI Nº 2.102, DE 14 DE JULHO DE 2009.\nPublicado no Diário Oficial nº 2.942\n\n\n          Reconhece como bem cultural\n"
              "          a Festa do Rosário.\n\n     Faço saber que a Assembleia aprovou:\n\n     Art. 1º É reconhecida como bem cultural a Festa de Nossa Senhora do Rosário.\n```"),
             "Reconhece como bem cultural a Festa do Rosário."),
        ]
        for (titulo, *paragrafos), esperado in casos:
            self.assertEqual(self.resumo(titulo, *paragrafos), esperado)

    def test_no_recorte_de_diario_a_ementa_ganha_do_pedaco_de_outro_ato(self):
        self.assertEqual(self.resumo("LEI Nº 1.830", "LEI Nº 1.830 Art. 129. É proibido a qualquer aluno sair da sala.", "www.diariomunicipal.com.br/famurs",
                                     "ALTERA A LEI 1.095/2010, QUE ESTABELECE O PLANO DE CARREIRA DOS SERVIDORES MUNICIPAIS, E DÁ OUTRAS PROVIDÊNCIAS. JONAS TIBOLA, Prefeito Municipal"),
                         "ALTERA A LEI 1.095/2010, QUE ESTABELECE O PLANO DE CARREIRA DOS SERVIDORES MUNICIPAIS, E DÁ OUTRAS PROVIDÊNCIAS.")

    def test_texto_malformado_nao_trava_a_extracao(self):
        inicio = time.perf_counter()
        for cauda in ("DEDISPOESOBREACRIACAODOFUNDOMUNICIPALDEHABITACAODEINTERESSESOCIALEDAOUTRASPROVIDENCIAS" * 4, "." * 9000, "A " * 4000, "Nº " * 3000, "Ana de " * 2000,
                      "- " * 4000, "1.2/3-" * 2000, "Processo " + "1 " * 4000, "da nova " * 1500):
            self.resumo("LEI Nº 63", "LEI Nº 63 " + cauda, cauda, "O PREFEITO " + cauda)
        self.assertLess(time.perf_counter() - inicio, 5)

    def test_melhor_sem_resumo_do_que_com_o_nome_de_quem_assinou(self):
        for paragrafos in (("Publicado por:\nFulana de Tal",), ("Registre-se e publique-se.", "FULANO DE TAL\nPrefeito Municipal"), ("Secretaria Executiva",),
                           ("Palácio dos Jequitibás, aos 10 de julho de 1990", "Fulano de Tal Neto")):
            self.assertEqual(self.resumo("DECRETO Nº 27/26", "DECRETO Nº 27/26", *paragrafos), "")

    def test_ocr_e_municipio(self):
        reg = catalogo_site.extrair(ACERVO["municipais/SP/campinas/leis-ordinarias/2020/lei-16000-2020.md"], "lei-16000-2020.md")
        self.assertTrue(reg[5] & catalogo_site.OCR)
        self.assertEqual(reg[6], "Campinas")

    def test_sem_cabecalho_o_titulo_vem_do_primeiro_titulo_markdown(self):
        reg = catalogo_site.extrair(ACERVO["constituicao.md"], "constituicao.md")
        self.assertEqual(reg[0], "Constituição da República Federativa do Brasil de 1988")

    def test_assunto_do_julgado(self):
        def json_do_cnj(*registros):
            return "\n\n".join("## Registro\n\n```json\n" + json.dumps(r, ensure_ascii=False, indent=2) + "\n```" for r in registros)

        casos = [
            # ação do STF: a ementa do mérito, ainda que os embargos venham antes
            (json_do_cnj({"decisao": "EMBARGOS_DE_DECLARACAO", "textoEmenta": "EMENTA: Embargos rejeitados."},
                         {"decisao": "MERITO", "textoEmenta": "E M E N T A: - Amianto. Lei 9.055/1995."}), "Amianto. Lei 9.055/1995."),
            # tema de repercussão geral: a questão e a tese; "não informado" não é tese
            ("## Questão\n\nBase de cálculo do PIS.\n\n## Tese\n\nÉ inconstitucional.\n\n" + json_do_cnj({"tese": "x"}),
             "Base de cálculo do PIS. Tese: É inconstitucional."),
            ("## Questão\n\nCabe à União legislar.\n\n## Tese\n\nnão informado\n\n## Situação\n\nAPROVADO\n", "Cabe à União legislar."),
            # STJ e TCU: um campo por título
            ("## Registro 263\n\n### tipoPrecedente\n\nTema\n\n### situacao\n\nTrânsito em Julgado\n\n### questaoSubmetidaAJulgamento\n\n"
             "Substituição do polo ativo.\n\n### teseFirmada\n\nDispensa o consentimento.\n", "Substituição do polo ativo. Tese: Dispensa o consentimento."),
            ("## Registro SUMULA-LEGADA-5\n\n### NUMERO\n\n1\n\n### ENUNCIADO\n\nSÚMULA TCU 1: Não se compreendem como vencimento.\n",
             "Não se compreendem como vencimento."),
            # o STJ firmou a tese sem pergunta: é ela o assunto
            ("## Registro 4782\n\n### numeroPrecedente\n\n1476\n\n### teseFirmada\n\nÉ de direito local a controvérsia.\n", "É de direito local a controvérsia."),
            # cadernos do STF e do STJ e súmulas do CNJ: o enunciado, ainda que em caixa alta; os outros, sem o cabeçalho do PDF
            ("## Enunciado\n\nO FORO DO DOMICILIO DO ALIMENTANDO.\n\n## Assunto\n\nDIREITO CIVIL\n", "O FORO DO DOMICILIO DO ALIMENTANDO."),
            ("PODER JUDICIÁRIO\nSUPERIOR TRIBUNAL MILITAR\n\nSÚMULA Nº 18 (DJe Nº 140, de 22.08.2022)\n\n“O art. 28-A do CPP não se aplica”.\n",
             "“O art. 28-A do CPP não se aplica”."),
            # livro do TST: o assunto e o que está em vigor do enunciado, sem publicação, tese que o reafirma nem histórico
            ("**SUM-6 EQUIPARAÇÃO SALARIAL. ART. 461 DA CLT (item II cancelado pela Lei 13.467/2017) – Res. 225/2025, DEJT 02.07.2025**\n\n"
             "I - Mesma função.\n\n~~II - Tempo de serviço. (item cancelado)~~\n\n**IRR-1 TEMA (RR-1, Tribunal Pleno)**\n\nTese.\n\n"
             "## Histórico\n\n*Nº 6 Quadro de carreira.*\n", "EQUIPARAÇÃO SALARIAL. ART. 461 DA CLT. I - Mesma função."),
            ("**OJ-TP/OE-1 PRECATÓRIO (PEQUENO VALOR). EC Nº 37/2002 – (DJ 09.12.2003)**\n\nHá dispensa.\n",
             "PRECATÓRIO (PEQUENO VALOR). EC Nº 37/2002. Há dispensa."),
        ]
        for corpo, assunto in casos:
            reg = catalogo_site.extrair(cabecalho(titulo="Julgado nº 1", tribunal="STF") + "# Julgado nº 1\n\n" + corpo, "j-1.md")
            self.assertEqual(reg[1], assunto)
            self.assertTrue(reg[5] & catalogo_site.INICIO_DO_TEXTO)
        regimento = cabecalho(titulo="Regimento Interno do STF", tribunal="STF") + "# Regimento\n\nsupremo tribunal federal\n"
        self.assertEqual(catalogo_site.extrair(regimento, "regimento-stf.md")[1], "")

    def test_termos_que_identificam_a_norma_ganham_marca(self):
        reg = catalogo_site.extrair(ACERVO["federal/decretos/2026/dec-13135-2026-10-09.md"], "dec-13135-2026-10-09.md")
        t = catalogo_site.termos_da_norma("federal/decretos/2026/dec-13135-2026-10-09.md", reg)
        self.assertEqual((t["decreto"], t["13135"], t["2026"], t["consumidor"]), (1, 1, 1, 0))
        reg = catalogo_site.extrair(ACERVO["reguladores/anvisa/resolucoes/2020/rdc-1-2020.md"], "rdc-1-2020.md")
        self.assertEqual(catalogo_site.termos_da_norma("reguladores/anvisa/resolucoes/2020/rdc-1-2020.md", reg)["anvisa"], 1)


@unittest.skipUnless(os.path.exists(catalogo_site.GRAFIA), "sem site/grafia.tsv")
class EmCaixaNormal(unittest.TestCase):
    def test_a_ementa_em_maiusculas(self):
        for fonte, legivel in (
                ("ALTERA O ART. 2º-A DA LEI Nº 5.645, DE 6 DE JANEIRO DE 2010, E DÁ OUTRAS PROVIDÊNCIAS.",
                 "Altera o art. 2º-A da Lei nº 5.645, de 6 de janeiro de 2010, e dá outras providências."),
                ("CONCEDE LICENÇA AO DEPUTADO PARA AUSENTAR-SE DO PAÍS", "Concede licença ao Deputado para ausentar-se do País"),
                # sigla, rodovia, algarismo romano, letra solta e plural entre parênteses
                ("ABRE CRÉDITO À FUNDAÇÃO UNIVERSIDADE DO ESTADO DO RIO DE JANEIRO – UERJ", "Abre crédito à Fundação Universidade do Estado do Rio de Janeiro – UERJ"),
                ("DENOMINA RODOVIA JOÃO CÂNDIDO A RS-403", "Denomina Rodovia João Cândido a RS-403"),
                ("ALTERA O ANEXO XIV DA LEI Nº 5, QUE AUTORIZA CONVÊNIO COM A PETROBRAS S/A", "Altera o Anexo XIV da Lei nº 5, que autoriza convênio com a Petrobras S/A"),
                ("AUTORIZA O(S) MUNICÍPIO(S) DE LAGARTO-SE A CELEBRAR CONVÊNIO", "Autoriza o(s) município(s) de Lagarto-SE a celebrar convênio")):
            with self.subTest(fonte):
                self.assertEqual(catalogo_site.resumo_legivel(fonte), legivel)

    def test_volta_o_acento_que_a_fonte_nao_usou(self):
        self.assertEqual(catalogo_site.resumo_legivel("ABRE AO MINISTERIO DA EDUCAÇÃO O CREDITO ESPECIAL PARA A REGIÃO, E DA OUTRAS PROVIDENCIAS."),
                         "Abre ao Ministério da Educação o crédito especial para a Região, e dá outras providências.")

    def test_vale_a_grafia_do_texto_da_norma(self):
        ementa = "OUTORGA PERMISSÃO À KYNO FILMES LTDA. PARA EXPLORAR SERVIÇO DE RADIODIFUSÃO EM CONCEIÇÃO DO PARÁ, PELO FUNDOVIX."
        self.assertEqual(catalogo_site.resumo_legivel(ementa, "Outorga permissão à kyno filmes ltda. para explorar serviço.\n\nArt. 1º É outorgada permissão à Kyno Filmes Ltda. "
                                                      "para explorar serviço de radiodifusão, pelo FUNDOVIX, em Conceição do Pará.\n"),
                         "Outorga permissão à Kyno Filmes Ltda. para explorar serviço de radiodifusão em Conceição do Pará, pelo FUNDOVIX.")

    def test_so_a_frase_em_maiusculas_muda(self):
        self.assertEqual(catalogo_site.resumo_legivel("DENOMINA VIA PÚBLICA DO MUNICÍPIO. Fica denominada RUA ANA DE SOUZA a Rua 9."),
                         "Denomina via pública do Município. Fica denominada RUA ANA DE SOUZA a Rua 9.")
        for resumo in ("Nomeia ANA DE SOUZA para o cargo de Assistente da Secretaria.", "Institui o Programa ABC.", "", "Aprova o Regimento do IBGE e do INSS."):
            self.assertEqual(catalogo_site.resumo_legivel(resumo), resumo)
            self.assertFalse(catalogo_site.em_maiusculas(resumo))
        # a palavra que a fonte já escreveu em minúsculas fica como está
        self.assertEqual(catalogo_site.resumo_legivel("DISPÕE SOBRE ABERTURA DE CRÉDITO ADICIONAL SUPLEMENTAR, NO VALOR DE R$ 2.500,00 (Dois mil e quinhentos reais)"),
                         "Dispõe sobre abertura de crédito adicional suplementar, no valor de R$ 2.500,00 (Dois mil e quinhentos reais)")

    def test_a_busca_acha_as_mesmas_palavras(self):
        for texto in AMOSTRAS + [t.upper() for t in AMOSTRAS] + ["INSTITUI O PÓLO DE INFORMÁTICA NA REGIÃO DO TRIÂNGULO, E DA OUTRAS PROVIDENCIAS."]:
            self.assertEqual(catalogo_site.termos(catalogo_site.em_caixa_normal(texto)), catalogo_site.termos(texto), texto)

    def test_epigrafe_em_maiusculas(self):
        for fonte, legivel in (
                ("PORTARIA GM/MS Nº 11.208, DE 1º DE MARÇO DE 2026", "Portaria GM/MS nº 11.208, de 1º de março de 2026"),
                ("RESOLUÇÃO-RE nº 1.975, DE 23 DE Maio DE 2025", "Resolução-RE nº 1.975, de 23 de maio de 2025"),
                ("Portaria SERES/MEC Nº 951, DE 19 DE DEZEMBRO DE 2025", "Portaria SERES/MEC nº 951, de 19 de dezembro de 2025"),
                ("PORTARIA Nº 294/SUROD, DE 13 DE AGOSTO DE 2021", "Portaria nº 294/SUROD, de 13 de agosto de 2021"),
                ("LEI N.º 15.943, DE 29.12.15 (D.O. 30.12.15)", "Lei n.º 15.943, de 29.12.15 (D.O. 30.12.15)"),
                ("INSTRUÇÃO NORMATIVA CGU Nº 5, DE 2 DE JUNHO DE 2024", "Instrução Normativa CGU nº 5, de 2 de junho de 2024"),
                # o que vem depois da epígrafe é ementa
                ("LEI Nº 2.047/2026 - DISPÕE SOBRE A CRIAÇÃO DO CONSELHO", "Lei nº 2.047/2026 - Dispõe sobre a criação do Conselho"),
                ("LEI Nº 15 REVOGA A LEI Nº 9.503, DE 23 DE SETEMBRO DE 1997", "Lei nº 15 Revoga a Lei nº 9.503, de 23 de setembro de 1997")):
            with self.subTest(fonte):
                self.assertEqual(catalogo_site.titulo_legivel(fonte), legivel)
        for titulo in ("Lei nº 8.078 de 11/09/1990", "Portaria GM/MS nº 5", "PAUTA DE JULGAMENTO", "ADI 5.543", ""):
            self.assertEqual(catalogo_site.titulo_legivel(titulo), titulo)
        self.assertEqual(catalogo_site.titulo_legivel("Decreto de 02/10/1998 ( seq-sf: 1 )"), "Decreto de 02/10/1998")

    def test_no_catalogo(self):
        longa = "AUTORIZA O PODER EXECUTIVO A ABRIR CRÉDITO SUPLEMENTAR " + "E A CELEBRAR CONVÊNIO COM O MUNICÍPIO " * 12
        repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, repo)
        pasta = "estaduais/MG/leis-ordinarias/2020"
        commit = criar_repo(os.path.join(repo, "acervo"), {
            f"{pasta}/lei-1.md": cabecalho(titulo="LEI Nº 1, DE 2 DE JANEIRO DE 2020", ementa="DECLARA DE UTILIDADE PÚBLICA A ASSOCIAÇÃO DOS MORADORES."),
            f"{pasta}/lei-2.md": cabecalho(titulo="Lei nº 2", ementa=longa.strip()),
            f"{pasta}/lei-3.md": cabecalho(titulo="Lei nº 3", ementa="Dispõe sobre o IPVA.")})
        cache, lidos, original = os.path.join(repo, "cache.jsonl.gz"), [], catalogo_site.extrair
        estatico = os.path.join(repo, "site")
        os.mkdir(estatico)
        shutil.copy(catalogo_site.GRAFIA, estatico)
        with open(os.path.join(estatico, "index.html"), "w", encoding="utf-8") as f:
            f.write("<html></html>")

        def gerado(nome):
            lidos.clear()
            with patch.object(catalogo_site, "extrair", lambda texto, arquivo: lidos.append(arquivo) or original(texto, arquivo)):
                gerar(os.path.join(repo, "acervo"), os.path.join(repo, nome), "--cache", cache, "--estatico", estatico)
            return ler_json(repo, nome, "dados", commit[:12], "p", "estaduais", "MG", "leis-ordinarias", "2020.json.gz")
        dados = gerado("um")
        self.assertEqual([d[1] for d in dados["docs"]], ["Lei nº 1, de 2 de janeiro de 2020", "Lei nº 2", "Lei nº 3"])
        self.assertEqual([d[6] for d in dados["docs"]], [catalogo_site.EM_MAIUSCULAS, catalogo_site.EM_MAIUSCULAS, 0])
        self.assertEqual(dados["docs"][0][2], "Declara de utilidade pública a Associação dos Moradores.")
        # a lista corta a ementa longa, e o leitor recebe a inteira
        self.assertTrue(dados["docs"][1][2].endswith("…"))
        self.assertEqual((list(dados["inteiras"]), dados["inteiras"]["1"].upper()), (["1"], longa.strip()))
        self.assertFalse(os.path.exists(os.path.join(repo, "um", "grafia.tsv")))
        # de outra versão da grafia, só elas são lidas de novo
        self.assertEqual(gerado("dois"), dados)
        self.assertEqual(lidos, [])
        with patch.object(catalogo_site, "VERSAO_DA_GRAFIA", "outra"):
            self.assertEqual(gerado("tres"), dados)
        self.assertEqual(lidos, ["lei-1.md", "lei-2.md"])


class NomeDoMunicipio(unittest.TestCase):
    def test_maiusculas_viram_o_nome_como_se_escreve(self):
        for bruto, nome in (("PORTO REAL DO COLÉGIO", "Porto Real do Colégio"), ("TANQUE D'ARCA", "Tanque d'Arca"),
                            ("XIQUE-XIQUE", "Xique-Xique"), ("Conquista D'Oeste", "Conquista D'Oeste"), ("", "")):
            self.assertEqual(catalogo_site.nome_do_municipio(bruto), nome)


class Geracao(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.repo = os.path.join(cls.tmp, "repo")
        cls.commit = criar_repo(cls.repo, ACERVO)
        cls.cache = os.path.join(cls.tmp, "cache.jsonl.gz")
        cls.estado = gerar(cls.repo, os.path.join(cls.tmp, "saida"), "--cache", cls.cache)
        cls.base = os.path.join(cls.tmp, "saida", "dados", cls.commit[:12])
        cls.arvore = ler_json(cls.base, "arvore.json")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def no(self, pasta):
        no = self.arvore
        for parte in [p for p in pasta.split("/") if p]:
            no = next(f for f in no["s"] if f["n"] == parte)
        return no

    def test_ano_e_vigencia_na_ordem_dos_ids(self):
        datas = ler_json(self.base, "datas.json")
        anos, sem = ([v for v, n in zip(s[::2], s[1::2]) for _ in range(n)] for s in (datas["anos"], datas["sem_vigor"]))
        self.assertEqual((len(anos), len(sem)), (self.estado["total"],) * 2)
        def conferir(no, pasta):
            if no.get("q"):
                for k, doc in enumerate(ler_json(self.base, catalogo_site.arquivo_pasta(pasta))["docs"]):
                    esperado = int(doc[3][:4]) if doc[3] else 0, doc[6] & catalogo_site.SEM_VIGOR
                    self.assertEqual((anos[no["i"] + k], sem[no["i"] + k]), esperado, pasta + "/" + doc[0])
            for filho in no.get("s", []):
                conferir(filho, pasta + "/" + filho["n"] if pasta else filho["n"])

        conferir(self.arvore, "")
        self.assertGreater(sum(sem), 0)

    def id_de(self, caminho):
        pasta, _, nome = caminho.rpartition("/")
        docs = ler_json(self.base, catalogo_site.arquivo_pasta(pasta))["docs"]
        return self.no(pasta)["i"] + [d[0] for d in docs].index(nome[:-3])

    def lista(self, termo):
        balde = ler_json(self.base, "b", termo[:catalogo_site.PREFIXO] + ".json.gz")
        valor = balde[termo]
        if isinstance(valor, int):
            valor = ler_json(self.base, "t", termo + ".json.gz")
        soma, saida = 0, {}
        for d in valor:
            soma += d
            saida[soma >> 1] = soma & 1
        return saida

    def test_normas_recentes(self):
        doc = lambda nome, data, numero="1": [nome, "Título & " + nome, "Ementa <b>", data, numero, 0, 0]
        docs = {"federal/decretos/2026": [doc("dec-2", "2026-12-03", "2"), doc("dec-futuro", "2062-01-01")],
                "federal/leis-ordinarias/2026": [doc("lei-9", "2026-12-03", "9"), doc("lei-10", "2026-12-03", "10"), doc("lei-sd", "")],
                "federal/resolucoes-senado/2026": [doc("rsf-1", "2026-12-04")]}
        recentes = catalogo_site.normas_recentes(docs, "2026-12-22")
        self.assertEqual([d[0] for _p, d in recentes], ["lei-10", "lei-9", "dec-2"])
        raiz = ElementTree.fromstring(catalogo_site.feed(recentes, "https://exemplo.org/leis/", "2026-12-22T10:00:00-03:00"))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        self.assertEqual(raiz.find("a:entry/a:title", ns).text, "Título & lei-10")
        self.assertEqual(raiz.find("a:entry/a:link", ns).get("href"), "https://exemplo.org/leis/#/d/federal/leis-ordinarias/2026/lei-10.md")

    def test_versao_e_total(self):
        self.assertEqual(ler_json(self.tmp, "saida", "dados", "atual.json")["versao"], self.commit[:12])
        self.assertEqual(self.estado["total"], len(INCLUIDAS))
        self.assertEqual(self.estado["repo"], "dono/acervo")

    def test_cada_subarvore_e_um_intervalo_continuo_de_ids(self):
        def conferir(no):
            proximo = no["i"] + no.get("q", 0)
            for filho in no.get("s", []):
                self.assertEqual(filho["i"], proximo, filho["n"])
                conferir(filho)
                proximo += filho["t"]
            self.assertEqual(no["i"] + no["t"], proximo, no["n"])
        conferir(self.arvore)
        self.assertEqual(self.arvore["t"], len(INCLUIDAS))
        ids = sorted(self.id_de(c) for c in INCLUIDAS)
        self.assertEqual(ids, list(range(len(INCLUIDAS))))

    def test_pastas_de_trabalho_ocultas_e_soltas_ficam_fora(self):
        self.assertNotIn("_trabalho", [f["n"] for f in self.no("federal")["s"]])
        self.assertNotIn(".oculto", [f["n"] for f in self.no("federal/leis-ordinarias")["s"]])
        raiz = ler_json(self.base, "p", "_raiz.json.gz")["docs"]
        self.assertEqual([d[0] for d in raiz], ["constituicao"])

    def test_rotulos_e_caminho_com_caractere_especial(self):
        self.assertEqual(self.no("estaduais/DF")["r"], "Distrito Federal")
        self.assertEqual(self.no("municipais/SP/campinas")["r"], "Campinas")
        docs = ler_json(self.base, "p", "estaduais", "DF", "portarias", "2020.json.gz")["docs"]
        self.assertEqual(docs[0][0], "port-N° 322-2020-09-16")

    def test_lista_da_pasta_com_marcas_e_pendencia(self):
        dados = ler_json(self.base, "p", "federal", "leis-ordinarias", "1990.json.gz")
        self.assertEqual([d[0] for d in dados["docs"]], ["lei-8078-1990-09-11", "lei-8079-1990-09-13"])
        lei = dados["docs"][1]
        self.assertEqual(dados["tipos"][lei[5]], "Lei Ordinária")
        self.assertEqual(lei[6], catalogo_site.SEM_VIGOR | catalogo_site.PENDENTE)
        self.assertEqual(dados["pend"], {"1": "falta o anexo I"})

    def test_relacoes_da_pasta(self):
        leis = ler_json(self.base, "r", "federal", "leis-ordinarias", "1990.json.gz")
        decreto, cdc, altera = ("decretos/2026/dec-13135-2026-10-09", "leis-ordinarias/1990/lei-8078-1990-09-11", "leis-ordinarias/1990/lei-8079-1990-09-13")

        def lado(lista):
            return [(leis["n"][i][0], atos) for i, atos in lista]
        sofre, faz, quantas = leis["r"]["lei-8078-1990-09-11"]
        # da mais recente para a mais antiga; a revogação sem dispositivo de uma lei em vigor não é a da lei inteira
        self.assertEqual(lado(sofre), [(decreto, {"g": ""}), (altera, {"a": "art. 6º, III; art. 7º, § 1º", "r": "?"})])
        self.assertEqual((faz, quantas), ([], [2, 0]))
        sofre, faz, quantas = leis["r"]["lei-8079-1990-09-13"]
        self.assertEqual(lado(sofre), [(decreto, {"r": ""})])  # está sem vigor: foi revogada inteira
        self.assertEqual((lado(faz), quantas), ([(cdc, {"a": "art. 6º, III; art. 7º, § 1º", "r": "?"})], [1, 1]))
        self.assertIn([decreto, "Decreto nº 13.135 de 09/10/2026", "2026-10-09"], leis["n"])
        # a árvore diz onde há relações, para o site não pedir o que não existe
        self.assertEqual((self.no("federal/leis-ordinarias/1990").get("x"), self.no("federal/decretos/2026").get("x"), self.no("federal/leis").get("x")), (1, 1, None))
        self.assertFalse(os.path.exists(os.path.join(self.base, "r", "federal", "leis.json.gz")))

    def test_relacoes_estaduais(self):
        normas = {"MG/leis/a": ("Lei A", "1949-01-01", False), "MG/leis/b": ("Lei B", "1950-01-01", False)}
        with patch.object(catalogo_site, "ler_blobs", return_value=[("", json.dumps({"norma": "MG/leis/b", "revoga": {"MG/leis/a": [""], "MG/leis/fora": [""]}}).encode())]):
            sofre, faz = catalogo_site.ler_relacoes(None, [("estaduais/_relacoes/MG.jsonl", "blob")], normas)
        # a revogação está escrita na Lei B: vale para a norma inteira, ainda que a fonte da Lei A não a mostre
        self.assertEqual((dict(sofre), dict(faz)), ({"MG/leis/a": {"MG/leis/b": {"r": ""}}}, {"MG/leis/b": {"MG/leis/a": {"r": ""}}}))
        self.assertEqual(catalogo_site.relacoes_da_pasta("estaduais/MG/leis", ["a"], sofre, faz, normas), {"n": [["MG/leis/b", "Lei B", "1950-01-01"]], "r": {"a": [[[0, {"r": ""}]], [], [1, 0]]}})

    def test_lista_de_relacoes_tem_limite_e_diz_quantas_sao(self):
        normas = {"d/r": ("Decreto R", "1991-02-15", False), **{"d/%d" % i: ("Decreto %d" % i, "19%02d-01-01" % i, True) for i in range(10, 50)}}
        faz = {"d/r": {"d/%d" % i: {"r": ""} for i in range(10, 50)}}
        with patch.object(catalogo_site, "LIMITE_RELACOES", 3):
            dados = catalogo_site.relacoes_da_pasta("federal/d", ["r", "x"], {}, faz, normas)
        self.assertEqual(dados, {"n": [["d/%d" % i, "Decreto %d" % i, "19%d-01-01" % i] for i in (49, 48, 47)],
                                 "r": {"r": [[], [[0, {"r": ""}], [1, {"r": ""}], [2, {"r": ""}]], [0, 40]]}})
        self.assertIsNone(catalogo_site.relacoes_da_pasta("federal/d", ["x"], {}, faz, normas))
        with patch.object(catalogo_site, "LIMITE_RELACOES", 3):  # as que mudaram a norma vão todas: é por elas que se sabe o que falta no texto
            self.assertEqual(len(catalogo_site.relacoes_da_pasta("federal/d", ["r"], faz, {}, normas)["r"]["r"][0]), 40)

    def test_indice_marca_quem_identifica_a_norma(self):
        cdc = self.id_de("federal/leis-ordinarias/1990/lei-8078-1990-09-11.md")
        altera = self.id_de("federal/leis-ordinarias/1990/lei-8079-1990-09-13.md")
        self.assertEqual(self.lista("8078"), {cdc: 1, altera: 0})
        self.assertEqual(self.lista("consumidor"), {cdc: 0, self.id_de("federal/decretos/2026/dec-13135-2026-10-09.md"): 0})
        self.assertEqual(self.lista("campinas"),
                         {self.id_de("municipais/SP/campinas/leis-ordinarias/2020/lei-16000-2020.md"): 1})

    def test_cache_evita_reler_os_blobs_e_da_a_mesma_saida(self):
        pedidos, original = [], catalogo_site.ler_blobs

        def espiao(repo, blobs, *args, **kw):
            blobs = list(blobs)
            pedidos.extend(blobs)
            return original(repo, blobs, *args, **kw)

        saida2 = os.path.join(self.tmp, "saida2")
        with patch.object(catalogo_site, "ler_blobs", espiao):
            gerar(self.repo, saida2, "--cache", self.cache)
        dados = subprocess.run(["git", "-C", self.repo, "rev-parse"] + ["HEAD:" + c for c in ACERVO if c.endswith((".json", ".jsonl"))],
                               check=True, stdout=subprocess.PIPE).stdout.decode().split()
        self.assertEqual(sorted(pedidos), sorted(dados))  # só o registro de pendências e as relações, e nenhuma norma
        base2 = os.path.join(saida2, "dados", self.commit[:12])
        for raiz, _dirs, arquivos in os.walk(self.base):
            for nome in arquivos:
                rel = os.path.relpath(os.path.join(raiz, nome), self.base)
                a, b = ler_json(self.base, rel), ler_json(base2, rel)
                if rel == "estado.json":
                    a.pop("gerado_em"), b.pop("gerado_em")
                self.assertEqual(a, b, rel)
        with gzip.open(self.cache, "rt", encoding="utf-8") as f:
            self.assertEqual(f.readline().strip(), f"{catalogo_site.VERSAO_CACHE}\t{catalogo_site.VERSAO_DA_GRAFIA}")

    def test_a_ementa_do_acordao_entra_mesmo_depois_do_limite_de_leitura(self):
        docs = ler_json(self.base, "p", "jurisprudencia", "stf", "controle-concentrado.json.gz")["docs"]
        self.assertEqual([d[2] for d in docs], ["Amianto."])
        self.assertIn(self.id_de("jurisprudencia/stf/controle-concentrado/adi-1.md"), self.lista("amianto"))

    def test_o_julgado_guardado_por_versao_anterior_e_lido_de_novo_e_so_ele(self):
        antigo = os.path.join(self.tmp, "antigo.jsonl.gz")
        with gzip.open(self.cache, "rt", encoding="utf-8") as f, gzip.open(antigo, "wt", encoding="utf-8") as g:
            g.write(f.read().replace(":" + catalogo_site.VERSAO_JULGADO + "\t", "\t"))
        estado = gerar(self.repo, os.path.join(self.tmp, "saida3"), "--cache", antigo)
        self.assertEqual(estado["total"], len(INCLUIDAS))
        with gzip.open(antigo, "rt", encoding="utf-8") as f, gzip.open(self.cache, "rt", encoding="utf-8") as g:
            self.assertEqual(f.read(), g.read())

    def test_a_norma_federal_guardada_por_versao_anterior_e_lida_de_novo_e_so_ela(self):
        lidos, original = [], catalogo_site.extrair
        antigo = os.path.join(self.tmp, "antigo-federal.jsonl.gz")
        with gzip.open(self.cache, "rt", encoding="utf-8") as f, gzip.open(antigo, "wt", encoding="utf-8") as g:
            g.write(f.read().replace(":f" + catalogo_site.VERSAO_FEDERAL, ""))
        with patch.object(catalogo_site, "extrair", lambda texto, nome: lidos.append(nome) or original(texto, nome)):
            gerar(self.repo, os.path.join(self.tmp, "saida4"), "--cache", antigo)
        self.assertEqual(sorted(lidos), sorted(c.rsplit("/", 1)[1] for c in INCLUIDAS if c.startswith("federal/")))

    def test_o_resumo_tirado_do_texto_por_versao_anterior_e_lido_de_novo_e_so_ele(self):
        lidos, original = [], catalogo_site.extrair
        antigo = os.path.join(self.tmp, "antigo-inicio.jsonl.gz")
        with gzip.open(self.cache, "rt", encoding="utf-8") as f, gzip.open(antigo, "wt", encoding="utf-8") as g:
            g.write(f.read().replace("|" + catalogo_site.VERSAO_DO_INICIO + "\t", "\t"))
        with patch.object(catalogo_site, "extrair", lambda texto, nome: lidos.append(nome) or original(texto, nome)):
            gerar(self.repo, os.path.join(self.tmp, "saida5"), "--cache", antigo)
        self.assertIn("dec-13135-2026-10-09.md", lidos)
        nome = {c: c.rsplit("/", 1)[-1] for c in INCLUIDAS if not c.startswith("jurisprudencia/")}
        regs = {c: original(ACERVO[c], nome[c]) for c in nome}
        self.assertEqual(sorted(lidos), sorted(nome[c] for c, r in regs.items() if r[5] & catalogo_site.INICIO_DO_TEXTO or not r[1]))
        with gzip.open(antigo, "rt", encoding="utf-8") as f, gzip.open(self.cache, "rt", encoding="utf-8") as g:
            self.assertEqual(f.read(), g.read())

    def test_a_mesma_norma_em_duas_esferas_nao_desalinha_a_leitura(self):
        repo, texto = os.path.join(self.tmp, "repetida"), ACERVO["federal/leis/l-1.md"]
        criar_repo(repo, {"federal/leis/l-1.md": texto, "federal/leis/l-2.md": texto, "tratados/l-1.md": texto, "tratados/z.md": texto + "x"})
        self.assertEqual(gerar(repo, os.path.join(self.tmp, "saida-repetida"))["total"], 4)

    def test_sem_vigor_pela_situacao_na_base_do_senado(self):
        def marca(**campos):
            return bool(catalogo_site.extrair(cabecalho(titulo="Decreto nº 1", **campos) + "Art. 1º", "x.md")[5] & catalogo_site.SEM_VIGOR)
        self.assertTrue(marca(revogada=None, forca_legal_fonte='["NotInForce"]'))
        self.assertFalse(marca(revogada=None, forca_legal_fonte="[]"))
        self.assertFalse(marca(revogada=False, forca_legal_fonte='["NotInForce"]'))  # exceção conferida à mão
        self.assertTrue(marca(revogada=True))
        self.assertTrue(marca(situacao="Declarada inconstitucional na ADI nº 0803621-42.2020.8.20.0000"))
        self.assertFalse(marca(situacao="Declarada parcialmente inconstitucional na ADI nº 1"))

    def test_escopo_e_saida_ocupada(self):
        estado = gerar(self.repo, os.path.join(self.tmp, "escopo"), "--escopo", "federal/leis-ordinarias/")
        self.assertEqual(estado["total"], 2)
        with self.assertRaises(SystemExit):
            gerar(self.repo, os.path.join(self.tmp, "saida"))

    def test_estatico_vai_junto_com_versao_nos_js_e_css(self):
        site = os.path.join(self.tmp, "site")
        os.makedirs(os.path.join(site, "vendor"))
        arquivos = {"index.html": '<link rel="stylesheet" href="estilo.css"><a href="#/p/x.css">x</a>\n'
                                  '<script src="vendor/x.js"></script><script src="https://exemplo.invalid/y.js"></script>',
                    "estilo.css": "body{}", os.path.join("vendor", "x.js"): "var x;"}
        for nome, conteudo in arquivos.items():
            with open(os.path.join(site, nome), "w") as f:
                f.write(conteudo)
        saida = os.path.join(self.tmp, "com-site")
        gerar(self.repo, saida, "--estatico", site, "--escopo", "constituicao.md")
        self.assertTrue(os.path.exists(os.path.join(saida, "vendor", "x.js")))
        self.assertTrue(os.path.exists(os.path.join(saida, ".nojekyll")))
        with open(os.path.join(saida, "index.html"), encoding="utf-8") as f:
            html = f.read()
        v = hashlib.sha256(b"var x;").hexdigest()[:10]
        self.assertIn('<script src="vendor/x.js?v=%s"></script>' % v, html)
        self.assertIn('href="estilo.css?v=%s"' % hashlib.sha256(b"body{}").hexdigest()[:10], html)
        self.assertIn('<a href="#/p/x.css">', html)  # rota do site, não arquivo
        self.assertIn('src="https://exemplo.invalid/y.js"', html)
        with open(os.path.join(site, "index.html"), encoding="utf-8") as f:
            self.assertNotIn("?v=", f.read())  # o original fica como estava


class LeituraDeBlobs(unittest.TestCase):
    def test_parar_no_meio_nao_trava(self):
        """Com o consumidor parado, git cat-file e a thread que escreve os pedidos param nos pipes."""
        with tempfile.TemporaryDirectory() as repo:
            subprocess.run(GIT + ["init", "-q", repo], check=True)
            fluxo, ids = [], []
            for n in range(12000):
                conteudo = ("blob de teste %06d\n" % n * 12).encode()
                ids.append(hashlib.sha1(b"blob %d\0" % len(conteudo) + conteudo).hexdigest())
                fluxo.append(b"blob\ndata %d\n%s\n" % (len(conteudo), conteudo))
            subprocess.run(GIT + ["-C", repo, "fast-import", "--quiet"], input=b"".join(fluxo), check=True)
            lidos = []

            def ler():
                gerador = catalogo_site.ler_blobs(repo, ids)
                lidos.append(next(gerador))
                gerador.close()
                lidos.append("fechado")

            t = threading.Thread(target=ler, daemon=True)
            t.start()
            t.join(60)
            self.assertFalse(t.is_alive(), "ler_blobs travou ao parar no meio")
            self.assertEqual(lidos[0][0], ids[0])
            self.assertEqual(lidos[1], "fechado")


# o job "Testes dos scripts" baixa só scripts/; com site/ presente, estes testes rodam no job "Catálogo do site"
com_o_site = unittest.skipUnless(shutil.which("node") and os.path.exists(APP_JS), "sem node ou sem site/app.js")


def no_site(secoes, programa, entrada):
    """Roda `programa` no node com as seções pedidas do app.js, que é um arquivo só; `entrada` chega em JSON."""
    with open(APP_JS, encoding="utf-8") as f:
        fonte = f.read()
    marca = "// ---------------------------------------------------------------- "
    partes = [fonte[fonte.index("var UFS = {"):].split("};", 1)[0] + "};", "var stop = new Set(), SEM_VIGOR = 1, INICIO_DO_TEXTO = 2, OCR = 4, PENDENTE = 8;",
              "function numeroBR(n) { return Number(n).toLocaleString('pt-BR'); }", "function semMarcas(s) { return s; }",
              "function caminhoDe(pasta, arquivo) { return pasta ? pasta + '/' + arquivo : arquivo; }"]
    for secao in secoes:
        inicio = fonte.index(marca + secao)
        partes.append(fonte[inicio:fonte.index(marca, inicio + 1)])
    partes += ["var entrada = JSON.parse(require('fs').readFileSync(0, 'utf8'));", programa]
    r = subprocess.run(["node", "-e", "\n".join(partes)], input=json.dumps(entrada).encode(), stdout=subprocess.PIPE, check=True)
    return json.loads(r.stdout)


class MotivoDaPendencia(unittest.TestCase):
    def test_o_jargao_da_revisao_vira_frase_e_o_resto_fica_como_esta(self):
        for motivo, inicio in (("Suplemento próprio referido pelo decreto ausente da transcrição: somente fecho, assinaturas, nota", "O ato remete a um anexo que a página"),
                               ("Comando proprio remete a anexo deste decreto; a transcricao termina em assinaturas", "O ato remete a um anexo que a página"),
                               ("Ponteiro bibliográfico isolado substitui ou remete a suplemento", "No lugar de um anexo, a fonte traz só a indicação"),
                               ("Objeto próprio aprovado: representação integral ainda não comprovada; suspeita", "O ato aprova ou cita um anexo que não foi achado"),
                               ("Objeto próprio aprovado: aviso explícito de omissão na fonte textual", "A fonte avisa que uma parte do ato"),
                               ("A Assembleia só publica a ficha do decreto no catálogo.", "A Assembleia só publica a ficha do decreto no catálogo."),
                               ("falta o anexo I", "falta o anexo I")):
            with self.subTest(motivo):
                self.assertTrue(catalogo_site.motivo_legivel(motivo).startswith(inicio), catalogo_site.motivo_legivel(motivo))


@com_o_site
class Situacao(unittest.TestCase):
    def test_a_pagina_da_norma_segue_a_mesma_regra(self):
        casos = [dict(revogada=None, forca_legal_fonte='["NotInForce"]'), dict(revogada=None, forca_legal_fonte="[]"),
                 dict(revogada=False, forca_legal_fonte='["NotInForce"]'), dict(revogada=True), dict(vigente_fonte=False), {}]
        textos = [cabecalho(titulo="Decreto nº 1", **c) + "Art. 1º" for c in casos]
        saida = no_site(["CPF", "documento"], "process.stdout.write(JSON.stringify(entrada.map(function (t) {"
                                       " var c = lerCabecalho(t).campos; return [semVigorNoCabecalho(c), c.forca_legal_fonte"
                                       " ? valorFicha('forca_legal_fonte', c.forca_legal_fonte) : null]; })));", textos)
        self.assertEqual([s for s, _ in saida],
                         [bool(catalogo_site.extrair(t, "x.md")[5] & catalogo_site.SEM_VIGOR) for t in textos])
        self.assertEqual([s for s, _ in saida], [True, False, False, True, True, False])
        self.assertEqual(saida[0][1], "sem vigor")


@com_o_site
class RelacoesNaPagina(unittest.TestCase):
    def rodar(self, programa, entrada=None):
        saida = no_site(["relações"], "process.stdout.write(JSON.stringify((function () { %s })()));" % programa, entrada)
        return json.loads(json.dumps(saida).replace("\\u00a0", " "))

    def test_dispositivos_por_extenso(self):
        for texto, novos, esperado in (
                ("art. 5º", False, "o art. 5º"), ("art. 29, § 5º; art. 11, III; art. 29, § 6º", False, "os arts. 11 (III) e 29 (§ 5º; § 6º)"),
                ("; ".join("art. %s" % n for n in ("1º", "2º", "2º-A", "3º", "4º", "9º")), False, "os arts. 1º a 4º e 9º"),
                ("art. 30, § 1º; art. 30, § 1º, caput; art. 30, § 1º, II", False, "o art. 30 (§ 1º)"),  # a parte inteira dispensa o que há nela
                ("art. 73-A, caput; art. 73-A, § 1º; art. 8º, § 2º, caput", True, "os arts. 8º (§ 2º) e 73-A"),  # no que é novo, o caput é o todo
                ("art. 73-A, caput; art. 73-A, § 1º", False, "o art. 73-A (caput; § 1º)"),
                ("Ementa; Anexo V; art. 1.042, § 1º, II, a", False, "o art. 1.042 (§ 1º, II, a), a ementa e o Anexo V"),
                ("; ".join("art. %d, I" % n for n in range(10, 40)), False, "os arts. " + ", ".join("%d (I)" % n for n in range(10, 22)) + " e outros"),
                ("; ".join("art. 5º, %d" % n for n in range(1, 9)), False, "o art. 5º (1; 2; 3; 4; 5; 6 e outros)")):
            with self.subTest(texto):
                self.assertEqual(self.rodar("return dispositivosPorExtenso(entrada[0], entrada[1]);", [texto, novos]), esperado)

    def test_o_que_uma_norma_fez_com_a_outra(self):
        for atos, titulo, ativa, passiva in (
                ({"a": "art. 5º", "c": "art. 5º-A; art. 6º, II"}, "Lei nº 1", "alterou o art. 5º; acrescentou os arts. 5º-A e 6º (II)", "teve alterado o art. 5º; teve acrescentados os arts. 5º-A e 6º (II)"),
                ({"a": "", "c": "art. 5º-A"}, "Lei nº 1", "acrescentou o art. 5º-A", "teve acrescentado o art. 5º-A"),
                ({"a": "Ementa"}, "Lei nº 1", "alterou a ementa", "teve alterada a ementa"), ({"a": "Anexo I; Anexo II"}, "Lei nº 1", "alterou o Anexo I e o Anexo II", "teve alterados o Anexo I e o Anexo II"),
                ({"r": "; ".join("art. 5º, %d" % n for n in range(1, 9))}, "Lei nº 1", "revogou o art. 5º (1; 2; 3; 4; 5; 6 e outros)", "teve revogado o art. 5º (1; 2; 3; 4; 5; 6 e outros)"),
                ({"c": "Capítulo V-A"}, "Lei nº 1", "acrescentou o Capítulo V-A", "teve acrescentado o Capítulo V-A"), ({"c": "Seção II do Capítulo V"}, "Lei nº 1", "acrescentou a Seção II do Capítulo V", "teve acrescentada a Seção II do Capítulo V"),
                ({"a": ""}, "Decreto nº 1", "alterou", "foi alterado"), ({"r": ""}, "Lei nº 1", "revogou por inteiro", "foi revogada por inteiro"),
                ({"r": "?"}, "Decreto nº 1", "consta como revogador, mas esta norma segue em vigor", "consta como revogado, mas segue em vigor")):
            with self.subTest(atos):
                self.assertEqual(self.rodar("return [descreverAtos(entrada[0], false, entrada[1]), descreverAtos(entrada[0], true, entrada[1])];", [atos, titulo]), [ativa, passiva])

    def test_quem_tirou_a_norma_de_vigor(self):
        def n(titulo, data, **atos):
            return {"titulo": titulo, "data": data, "atos": atos}
        lei, mp1, mp2 = n("Lei nº 10.183", "2001-02-12", r=""), n("Medida Provisória nº 2.090-18", "2001-01-25", r=""), n("Medida Provisória nº 1.921", "1999-09-30", r="")
        depois = n("Decreto s/nº", "2010-01-01", r="")
        for sofre, esperado in (([depois, lei, mp1, mp2], "Lei nº 10.183"), ([mp1, mp2], "Medida Provisória nº 2.090-18"), ([n("Lei nº 9", "2020-01-01", r="art. 1º")], None)):
            with self.subTest(esperado):
                self.assertEqual(self.rodar("var q = quemRevogou({ sofre: entrada }); return q && q.titulo;", sofre), esperado)
        # as medidas provisórias seguidas com o mesmo efeito ficam numa linha só
        self.assertEqual(self.rodar("return juntarEdicoes(entrada).map(function (l) { return [l.norma.titulo, l.outras.length]; });", [lei, mp1, mp2]),
                         [["Lei nº 10.183", 0], ["Medida Provisória nº 2.090-18", 1]])

    def test_quem_revogou_segundo_o_planalto(self):
        frase = "Revogado pela Lei nº 11.101, de 2005"
        for revogada, observacao, esperado in ((True, frase + ". O Planalto risca o texto inteiro.", frase + ". "), (True, "Revogado pelo Decreto nº 1.234, de 1º.5.1994. X", "Revogado pelo Decreto nº 1.234, de 1º.5.1994. "),
                                               (None, frase + ". X", None), (True, "Ficou sem efeito", None), (True, None, None)):
            with self.subTest(observacao):
                self.assertEqual(self.rodar("return revogadaPor(entrada);", {"revogada": revogada, "observacao_fonte": observacao}), esperado)

    def test_medida_provisoria_convertida_em_lei(self):
        lei = {"titulo": "Lei nº 14.042", "data": "2020-08-19"}
        dados = {"n": [["l/lei", lei["titulo"], lei["data"]]], "r": {"mp": [[[0, {"v": ""}]], [], [1, 0]], "x": [[[0, {"a": ""}]], [], [1, 0]]}}
        programa = "return ['mp', 'x'].map(function (s) { var r = lerRelacoes(entrada, s, 'federal'); return [mudancasDaNorma(r).length, comAto(r.sofre, 'v').map(function (n) { return n.titulo; })]; });"
        self.assertEqual(self.rodar(programa, dados), [[0, ["Lei nº 14.042"]], [1, []]])  # a conversão não é uma mudança que falte no texto

    def test_mudancas_que_o_texto_nao_traz(self):
        dados = {"n": [["l/c", "Lei C", "2026-12-15"], ["l/b", "Lei B", "2020-01-01"], ["l/d", "Decreto D", "2019-01-01"], ["l/e", "Lei E", "2018-01-01"]],
                 "r": {"x": [[[0, {"r": "art. 2º, § 1º", "c": "art. 2º-A; art. 3º, IV"}], [1, {"a": "art. 2º"}], [2, {"g": ""}], [3, {"r": ""}]], [], [4, 0]]}}
        saida = self.rodar("var r = lerRelacoes(entrada, 'x', 'estaduais'), nomes = function (l) { return l.map(function (x) { return x.titulo; }); };"
                           " var porArtigo = {}; mudancasPorArtigo(mudancasDaNorma(r)).forEach(function (l, id) { porArtigo[id] = l.map(function (m) { return [m.norma.titulo, m.letra, m.partes]; }); });"
                           " return [nomes(mudancasDaNorma(r)), nomes(mudancasDaNorma(r, '2026-10-13')), porArtigo, lerRelacoes(entrada, 'y'),"
                           " ['original', 'publicação original', 'republicação/retificação', 'compilada (texto vigente)', null].map(semAsMudancas)];", dados)
        self.assertEqual(self.rodar("var r = lerRelacoes(entrada, 'x', 'estaduais'); return [r.area, r.sofre[0].caminho, !!SEGUNDO[r.area]];", dados), ["estaduais", "estaduais/l/c", True])
        # regulamentar não muda o texto, nem revogar a norma inteira; o artigo novo não ganha nota, porque não está no texto
        self.assertEqual(saida, [["Lei C", "Lei B"], ["Lei C"], {"3": [["Lei C", "c", ["IV"]]], "2": [["Lei C", "r", ["§ 1º"]], ["Lei B", "a", []]]}, None,
                                 [True, True, True, False, False]])


class Dispositivo(unittest.TestCase):
    """O dispositivo das relações, da grafia da base do Senado para a citação usual."""

    def test_da_grafia_da_base_para_a_usual(self):
        for texto, esperado in (
                ("Art. 9", ("9", "art. 9º")), ("Art. 1030", ("1030", "art. 1.030")), ("Art. 24-B, caput", ("24-b", "art. 24-B, caput")),
                ("Art. 11, caput, Inciso 3 ", ("11", "art. 11, III")), ("Art. 94, § 12", ("94", "art. 94, § 12")), ("Art. 143, § 2-A", ("143", "art. 143, § 2º-A")),
                ("Art. 60, caput, Inciso 1, Alínea a", ("60", "art. 60, I, a")), ("Art. 16, Parágrafo Único", ("16", "art. 16, parágrafo único")),
                ("Art. 92, § 2, apenas o Caput", ("92", "art. 92, § 2º, caput")), ("Art. 31, caput, Pena/Penalidade", ("31", "art. 31, pena")),
                ("Art. 18, caput, Inciso 2, Alínea a, Item 5", ("18", "art. 18, II, a, item 5")),
                ("Inciso IX do Caput do Art. 7º", ("7", "art. 7º, IX")), ("Alínea a do Inciso II do § 1º do Art. 1.042", ("1042", "art. 1.042, § 1º, II, a")),
                ("Anexo 5", ("", "Anexo V")), ("Anexo 1-D", ("", "Anexo I-D")), ("Anexo 6 Art. 6, Parágrafo Único, Inciso 1", ("", "Anexo VI, art. 6º, parágrafo único, I")),
                ("Anexo 2 , Inciso 38", ("", "Anexo II, XXXVIII")), ("Ementa", ("", "Ementa"))):
            with self.subTest(texto):
                self.assertEqual(catalogo_site.ler_dispositivo(texto), esperado)

    def test_o_lugar_da_norma_que_criou_o_dispositivo_nao_entra(self):
        for texto, esperado in (("§ 6º do Art. 206 na Alteração 1 no Caput do Art. 1º", ("206", "art. 206, § 6º")),
                                ("Art. 184-A na Alteração 1 no Caput do Art. 1º", ("184-a", "art. 184-A")),
                                ("§ 1º-B do Art. 31 da Seção IV do CAPÍTULO III na Alteração 1 no Caput do Art. 7º", ("31", "art. 31, § 1º-B")),
                                ("Art. 26-A da Seção IV-A do CAPÍTULO II na Alteração 1 no Caput do Art. 1º", ("26-a", "art. 26-A")),
                                ("CAPÍTULO III do TÍTULO IV na Alteração 1 no Caput do Art. 116", ("", "Capítulo III do Título IV"))):
            with self.subTest(texto):
                self.assertEqual(catalogo_site.ler_dispositivo(texto), esperado)


@com_o_site
class RedacaoAntiga(unittest.TestCase):
    """O texto compilado traz a redação antiga riscada: só o que deu lugar a outro pode sair da tela."""

    def classes(self, *linhas):
        blocos = [[l.replace("~", ""), re.sub("~.*?~", "", l) if "~" in l else None] for l in linhas]
        saida = no_site(["termos", "estrutura do texto"], "process.stdout.write(JSON.stringify(classesDosRiscos(entrada)));", blocos)
        return ["".join(p[0] for p in c.split()) for c in saida]  # "rt": riscado e trocado; "r": só riscado

    def test_o_que_tem_redacao_nova(self):
        for linhas, esperado in (
                (["~Art. 1º A.~", "~Art. 1º B. (Redação dada pela Lei nº 2, de 2001)~", "Art. 1º C. (Redação dada pela Lei nº 3, de 2002)"], ["rt", "rt", ""]),
                # as redações antigas em bloco, antes das novas; o que estava dentro do dispositivo trocado sai com ele
                (["~I - a;~", "~II - b.~", "I - c;", "II - d."], ["rt", "rt", "", ""]),
                (["~Art. 5º Caput:~", "~I - a;~", "~a) b;~", "Art. 5º Novo caput."], ["rt", "rt", "rt", ""]),
                (["~Parágrafo único. A.~", "§ 1º A.", "§ 2º B."], ["rt", "", ""]),
                (["~Pena - multa.~", "Pena - detenção."], ["rt", ""]),
                (["~TABELA I~", "Art. 9º X."], ["r", ""]), (["~ANEXO I~", "~Em R$~", "ANEXO I", "Em R$"], ["rt", "rt", "", ""])):
            with self.subTest(linhas):
                self.assertEqual(self.classes(*linhas), esperado)

    def test_o_que_foi_revogado_continua_a_vista(self):
        for linhas, esperado in (
                (["~Art. 2º A.~ (Revogado pela Lei nº 9, de 2009)", "Art. 3º B."], ["r", ""]), (["~Art. 2º A. (Revogado pela Lei nº 9, de 2009)~", "Art. 2º-A B."], ["r", ""]),
                (["~III - sem nota;~", "IV - b."], ["r", ""]), (["~I - a;~", "§ 2º B.", "I - c;"], ["r", "", ""]),  # o inciso I que vem depois é do § 2º
                (["~Art. 30. A.~", "Art. 30 - O Ministério."], ["rt", ""]), (["~Art. 30. A.~", "Art. 30-A. O Ministério."], ["r", ""]),
                (["~Art. 11A. A.~", "Art. 11-A. B."], ["rt", ""]), (["~Art. 11. A.~", "Art. 11A. B."], ["r", ""]),
                (["~“Art. 7º A.~", "Art. 7º B."], ["r", ""]),  # o artigo citado de outra lei não é o desta
                (["~§ 1º A~ (Revogado pela Lei nº 9.455, de 7.4.1997:"], ["r"])):
            with self.subTest(linhas):
                self.assertEqual(self.classes(*linhas), esperado)

    def test_rotulo_do_artigo(self):
        casos = {"Art. 5º A lei": ["5", None], "Art. 5º-A. A lei": ["5", "A"], "Art. 6ºA. As": ["6", "A"], "Art. 7ºA - As": ["7", "A"], "Art. 373A. Ressalvadas": ["373", "A"],
                 "Art. 3°O presente": ["3", None], "Art. 1o. Fica": ["1", None], "Art. 1.040. A": ["1.040", None], "Artigo 12 - A União": ["12", None]}
        saida = no_site(["termos", "estrutura do texto"], "process.stdout.write(JSON.stringify(entrada.map(function (t) { var m = ARTIGO.exec(t); return [m[1], m[2] || null]; })));", list(casos))
        self.assertEqual(dict(zip(casos, saida)), casos)

    def test_a_mudanca_que_caducou_e_o_risco_em_parte(self):
        for linhas, esperado in (
                (["~§ 4º A.~ (Revogado pela Medida Provisória nº 1.189, de 2023) Vigência encerrada", "§ 4º A."], ["rt", ""]),
                (["~Art. 1º-C B. (Incluído pela Medida Provisória nº 1, de 2024)~ Vigência encerrada", "Art. 2º C."], ["rt", ""]),
                (["~Art. 8º A recuperação~ de créditos. (Redação dada pela Medida Provisória nº 1, de 2025) Vigência encerrada"], ["rt"]),
                (["Art. 24. A perda do ~pátrio poder~ poder familiar"], [""]), (["Art. 1º A lei. ~(Vide Medida Provisória nº 1, de 2025)~ Vigência encerrada"], [""])):
            with self.subTest(linhas):
                self.assertEqual(self.classes(*linhas), esperado)


@com_o_site
class Citacoes(unittest.TestCase):
    """As citações que viram link na página de uma norma: os casos vieram de textos do acervo."""

    # pasta -> normas (arquivo, título, resumo, data, número), como em p/<pasta>.json.gz
    CATALOGO = {
        "federal/leis-ordinarias/1949": [["lei-605", "Lei nº 605", "", "1949-01-05", "605", 0, 0]],
        "federal/leis-ordinarias/1964": [["lei-4380", "Lei nº 4.380", "", "1964-08-21", "4380", 0, 0]],
        "federal/leis-ordinarias/1990": [["lei-8036", "Lei nº 8.036", "", "1990-05-11", "8036", 0, 0]],
        "federal/leis-ordinarias/1993": [["lei-8666", "Lei nº 8.666", "", "1993-06-21", "8666", 0, 0]],
        "federal/leis-ordinarias/1995": [["lei-9164", "Lei nº 9.164", "", "1995-12-15", "9164", 0, 0]],
        "federal/leis-complementares/2000": [["lcp-101", "LC nº 101", "", "2000-05-04", "101", 0, 0]],
        "federal/decretos/1999": [["dec-3048", "Decreto nº 3.048", "", "1999-05-06", "3048", 0, 0]],
        "federal/regulamentos/1999": [["rps", "Regulamento da Previdência", "", "1999-05-06", "3048", 0, 0]],
        "federal/medidas-provisorias/2001": [["mpv-2158-34", "MP nº 2.158-34", "", "2001-07-27", "2158-34", 0, 0],
                                             ["mpv-2158-35", "MP nº 2.158-35", "", "2001-08-24", "2158-35", 0, 0]],
        "federal/atos-institucionais/1968": [["ait-5", "Ato Institucional nº 5", "", "1968-12-13", "5", 0, 0]],
        "federal/atos-complementares/1968": [["acp-38", "Ato Complementar nº 38", "", "1968-12-13", "38", 0, 0]],
        "estaduais/SP/leis-ordinarias/1995": [["lei-9001", "Lei nº 9.001", "", "1995-01-02", "9001", 0, 0],
                                              ["lei-9500", "Lei nº 9.500", "", "1995-12-28", "9500", 0, 0]],
        "estaduais/SP/leis-ordinarias/2004": [["lei-13707", "Lei nº 13.707", "", "2004-01-02", "13707", 0, 0]],
        "estaduais/MS/leis-ordinarias/1997": [["lei-1798", "Lei nº 1.798", "", "1997-12-10", "1798", 0, 0]],
        "estaduais/MG/leis-ordinarias/1993": [["lei-11001", "Lei nº 11.001", "", "1993-01-05", "11001", 0, 0],
                                              ["lei-11300", "Lei nº 11.300", "", "1993-12-20", "11300", 0, 0]],
        "estaduais/MG/constituicao/1989": [["constituicao-mg", "Constituição de Minas Gerais", "", "1989-09-21", "", 0, 0]],
        "municipais/MG/belo-horizonte/leis-ordinarias/1993": [["lei-6200", "Lei nº 6.200", "", "1993-01-07", "6200", 0, 0],
                                                              ["lei-6500", "Lei nº 6.500", "", "1993-12-29", "6500", 0, 0]],
        "municipais/MG/belo-horizonte/lei-organica/1990": [["lei-organica", "Lei Orgânica", "", "1990-03-21", "", 0, 0]],
        "federal/constituicoes-historicas/1969": [["constituicao-1967-emenda-1-1969", "Emenda nº 1", "", "1969-10-17", "1", 0, 0]],
        "federal/constituicoes-historicas/1946": [["constituicao-1946", "Constituição de 1946", "", "1946-09-18", "", 0, 0]],
        "": [["constituicao", "Constituição de 1988", "", "", "", 0, 0]],
    }
    # pasta de jurisprudencia/ -> arquivos
    PRECEDENTES = {
        "stf/sumulas": ["sumula-213", "sumula-282", "sumula-346", "sumula-356", "sumula-473"], "stf/sumulas-vinculantes": ["sumula-vinculante-10"],
        "stf/repercussao-geral": ["tema-69", "tema-930", "tema-1046", "tema-1130"],
        "stf/controle-concentrado": ["adi-7", "adi-1946", "adi-4357", "adi-4425", "adc-16", "ado-26", "adpf-528"],
        "stj/sumulas": ["sumula-3", "sumula-7", "sumula-83", "sumula-98"], "stj/repetitivos": ["tema-531", "tema-905", "tema-1009"], "stj/relevancia": ["tema-1475"],
        "tst/sumulas": ["sumula-267", "sumula-331", "sumula-343"], "tst/orientacoes-jurisprudenciais": ["oj-sdi1-42", "oj-sdi1t-72", "oj-sdi2-32", "oj-sdi2-33", "oj-sdc-5"],
        "tnu/uniformizacao": ["puil-134", "puil-159"], "trf4/irdr": ["irdr-12"], "tjsp/irdr": ["irdr-4"], "tjrn/assuncao-de-competencia": ["iac-1"],
        "outros-tribunais/tcu": ["sumula-10", "sumula-11", "sumula-222"],
    }
    CATALOGO.update({"jurisprudencia/" + p: [[a, a, "", "", "", 0, 0] for a in arquivos] for p, arquivos in PRECEDENTES.items()})
    PROGRAMA = """
        function docsDaPasta(pasta) { return Promise.resolve(entrada.catalogo[pasta] || []); }
        function anosDaPasta(pasta) {
          return Object.keys(entrada.catalogo).filter(function (p) { return p.indexOf(pasta + '/') === 0; })
            .map(function (p) { return p.slice(pasta.length + 1); }).filter(function (a) { return /^[0-9]{4}$/.test(a); });
        }
        Promise.all(entrada.textos.map(function (t) {
          var quem = quemCita(t[0], t[1], t[2]);
          var citacoes = completarDatas(lerCitacoes(t[2])).concat(lerConstituicoes(t[2]), lerADCT(t[2], quem), lerPrecedentes(t[2], quem)).sort(function (a, b) { return a.ini - b.ini; });
          return Promise.all(citacoes.map(function (c) {
            return acharCitada(c, quem).then(function (n) {
              return [t[2].slice(c.ini, c.fim), n && n.caminho.replace(/[.]md$/, '') + (c.artigo ? '?art=' + c.artigo : '')];
            });
          }));
        })).then(function (r) { process.stdout.write(JSON.stringify(r)); });
    """

    FEDERAL = ("federal/leis-ordinarias/2020/lei-1.md", "2020-01-02")
    MUNICIPAL = ("municipais/MG/belo-horizonte/leis-ordinarias/2001/lei-1.md", "2001-01-02")
    ACAO = ("jurisprudencia/stf/controle-concentrado/adi-1.md", "")

    def conferir(self, *casos):
        """Cada caso: (de quem é o texto, o texto, [(trecho citado, norma aberta pelo link ou None)])."""
        saida = no_site(["termos", "citações"], self.PROGRAMA,
                        {"catalogo": self.CATALOGO, "textos": [list(quem) + [texto] for quem, texto, _ in casos]})
        for (_quem, texto, esperado), links in zip(casos, saida):
            self.assertEqual([tuple(x) for x in links], esperado, texto)

    def test_numero_e_data(self):
        self.conferir(
            (self.FEDERAL, "nos termos do art. 5º, § 1º, inciso II, da Lei nº 8.036, de 11 de maio de 1990, e do Decreto",
             [("Lei nº 8.036, de 11 de maio de 1990", "federal/leis-ordinarias/1990/lei-8036?art=5")]),
            (self.FEDERAL, "as Leis nºs 4.380, de 21 de agosto de 1964, e 8.036, de 11 de maio de 1990.",
             [("Leis nºs 4.380, de 21 de agosto de 1964", "federal/leis-ordinarias/1964/lei-4380"),
              ("8.036, de 11 de maio de 1990", "federal/leis-ordinarias/1990/lei-8036")]),
            (self.FEDERAL, "a LC 101/2000, art. 8º, e a Lei Complementar nº 101",
             [("LC 101/2000", "federal/leis-complementares/2000/lcp-101?art=8"), ("Lei Complementar nº 101", "federal/leis-complementares/2000/lcp-101")]),
            # um erro só, no dia ou no mês, é comum em quem cita; um ano errado, não
            (self.FEDERAL, "Lei nº 605, de 9-1-49, e Lei nº 8.036, de 11 de maio de 1995",
             [("Lei nº 605, de 9-1-49", "federal/leis-ordinarias/1949/lei-605"), ("Lei nº 8.036, de 11 de maio de 1995", None)]))

    def test_o_que_nao_e_a_norma_fica_sem_link(self):
        self.conferir(
            (self.FEDERAL, "o Projeto de Lei nº 8.036, de 1990, e a mp 2.158/2001", []),
            # os artigos são da lei que vem depois deles, e não do decreto que os antecede
            (self.FEDERAL, "Decreto nº 3.048, de 6 de maio de 1999, arts. 35 e 37 da Lei nº 8.036/90",
             [("Decreto nº 3.048, de 6 de maio de 1999", "federal/regulamentos/1999/rps"),
              ("Lei nº 8.036/90", "federal/leis-ordinarias/1990/lei-8036?art=35")]))

    def test_atos_do_regime_militar(self):
        self.conferir(
            (self.MUNICIPAL, "o § 1º do art. 2º do Ato Institucional nº 5, de 13 de dezembro de 1968, e o Ato Complementar nº 38, da mesma data",
             [("Ato Institucional nº 5, de 13 de dezembro de 1968", "federal/atos-institucionais/1968/ait-5?art=2"), ("Ato Complementar nº 38", None)]),
            (self.FEDERAL, "Ato Complementar nº 38, de 13 de dezembro de 1968; o ato complementar da União",
             [("Ato Complementar nº 38, de 13 de dezembro de 1968", "federal/atos-complementares/1968/acp-38")]))

    def test_medida_provisoria_reeditada(self):
        self.conferir((self.FEDERAL, "MP 2.158/2001 e Medida Provisória nº 2.158-34, de 27 de julho de 2001",
                       [("MP 2.158/2001", "federal/medidas-provisorias/2001/mpv-2158-35"),
                        ("Medida Provisória nº 2.158-34, de 27 de julho de 2001", "federal/medidas-provisorias/2001/mpv-2158-34")]))

    def test_de_que_jurisdicao_e_a_norma(self):
        self.conferir(
            # o número não cabe na série do município nem na do estado: é a federal
            (self.MUNICIPAL, "Lei nº 8.666/93", [("Lei nº 8.666/93", "federal/leis-ordinarias/1993/lei-8666")]),
            (self.MUNICIPAL, "Lei nº 6.200/93", [("Lei nº 6.200/93", "municipais/MG/belo-horizonte/leis-ordinarias/1993/lei-6200")]),
            (self.MUNICIPAL, "Lei nº 6.300/93", [("Lei nº 6.300/93", None)]),
            # na ação sobre lei paulista, a "Lei nº 9.164/95" pode ser uma lei de São Paulo que o acervo não tem
            (self.ACAO, "Lei nº 9.164/95, do Estado de São Paulo. Lei federal nº 9.164/95.",
             [("Lei nº 9.164/95", None), ("Lei federal nº 9.164/95", "federal/leis-ordinarias/1995/lei-9164")]),
            (self.ACAO, "Lei nº 1.798/1997 do Estado de Mato Grosso do Sul",
             [("Lei nº 1.798/1997", "estaduais/MS/leis-ordinarias/1997/lei-1798")]),
            (self.ACAO, "Lei nº 13.707/2004 (municipal, SP), e não a Lei nº 13.707/2004 do Estado de São Paulo",
             [("Lei nº 13.707/2004", None), ("Lei nº 13.707/2004", "estaduais/SP/leis-ordinarias/2004/lei-13707")]))

    def test_constituicao_e_lei_organica(self):
        antiga = "federal/constituicoes-historicas/1969/constituicao-1967-emenda-1-1969?art="
        self.conferir(
            (self.FEDERAL, "art. 5º, XI, da Constituição Federal; CF, art. 37; a Constituição protege a família",
             [("Constituição Federal", "constituicao?art=5"), ("CF", "constituicao?art=37")]),
            (self.FEDERAL, "art. 19 da Constituição da Organização Internacional do Trabalho", []),
            (self.FEDERAL, "art. 153 da Constituição de 1967, com a redação da Emenda Constitucional nº 1/1969",
             [("Constituição de 1967", antiga + "153"), ("Emenda Constitucional nº 1/1969", None)]),
            # sem o ano, é a que valia na data de quem cita
            (("federal/decretos/1980/dec-1.md", "1980-03-04"), "art. 81, item III, da Constituição,", [("Constituição", antiga + "81")]),
            (self.MUNICIPAL, "art. 108 da Lei Orgânica do Município, art. 7º da Lei Orgânica da Saúde, art. 170 da Constituição do Estado, "
                             "art. 30 da Constituição",
             [("Lei Orgânica do Município", "municipais/MG/belo-horizonte/lei-organica/1990/lei-organica?art=108"),
              ("Constituição do Estado", "estaduais/MG/constituicao/1989/constituicao-mg?art=170"), ("Constituição", None)]),
            # um item de lista que é só o nome
            (self.ACAO, "Constituição Federal de 1988", [("Constituição Federal de 1988", "constituicao")]))

    def test_disposicoes_transitorias(self):
        ato = "Ato das Disposições Constitucionais Transitórias"
        self.conferir(
            (self.FEDERAL, "art. 97 do " + ato + "; ADCT, art. 107-A; o ADCT passa a vigorar",
             [(ato, "constituicao?art=adct-97"), ("ADCT", "constituicao?art=adct-107-a")]),
            # os outros artigos da lista são do corpo da Constituição
            (self.FEDERAL, "arts. 5º, caput, inciso XXIV, e 216, § 1º, da Constituição, e 68 do ADCT", [("Constituição", "constituicao?art=5"), ("ADCT", "constituicao?art=adct-68")]),
            (self.FEDERAL, "arts. 80, §§ 1º e 2º, do ADCT", [("ADCT", "constituicao?art=adct-80")]),
            (self.FEDERAL, "Vide art. 96 - ADCT; art. 19 do ADCT da Constituição Federal; art. 5º do ADCT, de 1946",
             [("ADCT", "constituicao?art=adct-96"), ("ADCT da Constituição Federal", "constituicao?art=adct-19"),
              ("ADCT, de 1946", "federal/constituicoes-historicas/1946/constituicao-1946?art=adct-5")]),
            # sem o ano, é o da constituição que valia na data de quem cita, se ela tinha um
            (("federal/decretos/1951/dec-1.md", "1951-07-25"), "artigo 29 do " + ato, [(ato, "federal/constituicoes-historicas/1946/constituicao-1946?art=adct-29")]),
            (("federal/decretos/1970/dec-1.md", "1970-07-25"), "artigo 29 do " + ato, []),
            # o estado e o município também têm um
            (self.MUNICIPAL, "art. 76-B do ADCT, art. 19 do ADCT da Constituição Federal e art. 7º do ADCT da Constituição do Estado",
             [("ADCT da Constituição Federal", "constituicao?art=adct-19"),
              ("ADCT da Constituição do Estado", "estaduais/MG/constituicao/1989/constituicao-mg?art=adct-7")]))

    def test_sumulas_temas_e_acoes(self):
        stj, tst, tnu = [("jurisprudencia/" + p + "/x.md", "") for p in ("stj/repetitivos", "tst/sumulas", "tnu/uniformizacao")]

        def j(*links):
            return [(trecho, "jurisprudencia/" + destino) for trecho, destino in links]

        self.conferir(
            (self.FEDERAL, "Súmulas nos 346 e 473 do Supremo Tribunal Federal; Súmula 331, IV, do TST; Súmula Vinculante nº 10; Súmula 7 do Col. STJ",
             j(("Súmulas nos 346", "stf/sumulas/sumula-346"), ("473 do Supremo Tribunal Federal", "stf/sumulas/sumula-473"), ("Súmula 331, IV, do TST", "tst/sumulas/sumula-331"),
               ("Súmula Vinculante nº 10", "stf/sumulas-vinculantes/sumula-vinculante-10"), ("Súmula 7 do Col. STJ", "stj/sumulas/sumula-7"))),
            (self.FEDERAL, "Súmulas n. 282 e 356-STF e 98-STJ, Súmulas TCU nºs 10 e 11, de 1973, e Enunciado 213 da Súmula da Jurisprudência Predominante do STF",
             j(("Súmulas n. 282", "stf/sumulas/sumula-282"), ("356-STF", "stf/sumulas/sumula-356"), ("98-STJ", "stj/sumulas/sumula-98"),
               ("Súmulas TCU nºs 10", "outros-tribunais/tcu/sumula-10"), ("11", "outros-tribunais/tcu/sumula-11"),
               ("Enunciado 213 da Súmula da Jurisprudência Predominante do STF", "stf/sumulas/sumula-213"))),
            (self.FEDERAL, "Tema 1.046 da Tabela de Temas de Repercussão Geral do STF, Tema RG nº 1.130, RE 574.706/PR (Tema 69), Tema 905 dos recursos especiais "
                           "repetitivos, Temas repetitivos nº 531 e nº 1.009, Tema 1475/STJ e Tema 159/TNU",
             j(("Tema 1.046 da Tabela de Temas de Repercussão Geral do STF", "stf/repercussao-geral/tema-1046"), ("Tema RG nº 1.130", "stf/repercussao-geral/tema-1130"),
               ("Tema 69", "stf/repercussao-geral/tema-69"), ("Tema 905 dos recursos especiais repetitivos", "stj/repetitivos/tema-905"),
               ("Temas repetitivos nº 531", "stj/repetitivos/tema-531"), ("1.009", "stj/repetitivos/tema-1009"), ("Tema 1475/STJ", "stj/relevancia/tema-1475"),
               ("Tema 159/TNU", "tnu/uniformizacao/puil-159"))),
            (self.FEDERAL, "ADI nº 1.946-5/DF, ADIs 4357 e 4425, ação direta de inconstitucionalidade por omissão nº 26, ADPF nº 528/2017 e ADC 16/DF",
             j(("ADI nº 1.946-5/DF", "stf/controle-concentrado/adi-1946"), ("ADIs 4357", "stf/controle-concentrado/adi-4357"), ("4425", "stf/controle-concentrado/adi-4425"),
               ("ação direta de inconstitucionalidade por omissão nº 26", "stf/controle-concentrado/ado-26"), ("ADPF nº 528/2017", "stf/controle-concentrado/adpf-528"),
               ("ADC 16/DF", "stf/controle-concentrado/adc-16"))),
            (stj, "Vide IAC 1/TJRN.Vide Súmula 7/STJ. REsp em IRDR 0023203-35.2016.8.26.0000/SP (TEMA 04/TJSP), IRDR n. 12 do TRF da 4ª Região, Súmula 83 desta Corte",
             j(("IAC 1/TJRN", "tjrn/assuncao-de-competencia/iac-1"), ("Súmula 7/STJ", "stj/sumulas/sumula-7"), ("TEMA 04/TJSP", "tjsp/irdr/irdr-4"),
               ("IRDR n. 12 do TRF da 4ª Região", "trf4/irdr/irdr-12"), ("Súmula 83 desta Corte", "stj/sumulas/sumula-83"))),
            (tst, "Revista pela Súmula nº 343 - Res. 48/1995. Revisão do Enunciado nº 267. Ex-Ojs nºs 32 e 33 da SBDI-II, OJ nº 42, II, da SBDI-1, "
                  "Orientação Jurisprudencial Transitória nº 72 da SBDI-I, OJ 5 da SDC",
             j(("Súmula nº 343", "tst/sumulas/sumula-343"), ("Enunciado nº 267", "tst/sumulas/sumula-267"), ("Ojs nºs 32", "tst/orientacoes-jurisprudenciais/oj-sdi2-32"),
               ("33 da SBDI-II", "tst/orientacoes-jurisprudenciais/oj-sdi2-33"), ("OJ nº 42, II, da SBDI-1", "tst/orientacoes-jurisprudenciais/oj-sdi1-42"),
               ("Orientação Jurisprudencial Transitória nº 72 da SBDI-I", "tst/orientacoes-jurisprudenciais/oj-sdi1t-72"), ("OJ 5 da SDC", "tst/orientacoes-jurisprudenciais/oj-sdc-5"))),
            (("jurisprudencia/stf/sumulas/sumula-1.md", ""), "Veja Súmula 213 e Súmula 346.", j(("Súmula 213", "stf/sumulas/sumula-213"), ("Súmula 346", "stf/sumulas/sumula-346"))),
            (tnu, "Vide Tema 134. Vide Tema 905 do STJ", j(("Tema 134", "tnu/uniformizacao/puil-134"), ("Tema 905 do STJ", "stj/repetitivos/tema-905"))))

    def test_precedente_de_tribunal_incerto_fica_sem_link(self):
        self.conferir(
            (self.FEDERAL, "Súmula 7; Súmula 7 do CARF; Tema 69; Tema 69 (AC 5); adi 7; ADC 16 bits; ADI nº 1.0000.20.510935-8/000; ADI 7 do Tribunal de Justiça; "
                           "Enunciado 7 da I Jornada; Súmula 83/STJ, 7 de maio", [("Súmula 83/STJ", "jurisprudencia/stj/sumulas/sumula-83")]),
            # o "Enunciado nº 3 do STJ" costuma ser o administrativo, e não a Súmula 3
            (self.FEDERAL, "Enunciado nº 3 do STJ e Súmula 3 do STJ", [("Súmula 3 do STJ", "jurisprudencia/stj/sumulas/sumula-3")]),
            # no município, a ação direta pode ser a do Tribunal de Justiça
            (self.MUNICIPAL, "ADIN nº 7", []),
            (self.MUNICIPAL, "ADI nº 7, julgada pelo STF", [("ADI nº 7", "jurisprudencia/stf/controle-concentrado/adi-7")]))


@com_o_site
class Julgados(unittest.TestCase):
    """Os registros dos tribunais, que a página mostra em forma de texto."""

    def legivel(self, corpo):
        return no_site(["julgados"], "process.stdout.write(JSON.stringify(julgadoLegivel(entrada)));", corpo)

    def test_registro_do_cnj(self):
        def bloco(titulo, **registro):
            return "## " + titulo + "\n\n```json\n" + json.dumps(registro, ensure_ascii=False, indent=2) + "\n```\n\n"

        original = bloco("Registro original do CNJ", decisao="EMBARGOS_DE_DECLARACAO", textoEmenta="Embargos *rejeitados*.") + bloco(
            "Outra versão oficial capturada pelo CNJ", decisao="MERITO", linkDecisao="https://redir.stf.jus.br/x?a=1&b=2",
            textoEmenta="EMENTA: DIREITO. I. CASO EM EXAME 1. Lei, art. 2. da CF. 2. Pedido. II. Dispositivo 3. Procedente.",
            textoDecisao="Decisão: Após o voto, pediu vista o Ministro. Plenário, 1.2.2020. Decisão: O Tribunal julgou procedente.",
            textoAtoImpugnado="LEG-FED CF ANO-1988 ART-00005 INC-00012 PAR-ÚNICO ART-0103A \"CAPUT\" LET-B CF-1988 CONSTITUIÇÃO FEDERAL "
                              "LEG-EST LEI-002210 ANO-2001 LEI ORDINÁRIA, MS LEG-FED SUV-000010 SÚMULA VINCULANTE LEG-FED LEI-002210 ANO-2001")
        texto = self.legivel("## Tese\n\nnão informado\n\n" + original)
        self.assertEqual(texto.split("\n\n## Registro original do CNJ")[0], "\n\n".join([
            "## Julgamento de mérito", "### Ementa", "DIREITO.", "I. CASO EM EXAME", "1\\. Lei, art. 2. da CF.", "2\\. Pedido.",
            "II. Dispositivo", "3\\. Procedente.", "### Decisão", "Após o voto, pediu vista o Ministro. Plenário, 1.2.2020.",
            "Decisão: O Tribunal julgou procedente.", "[Inteiro teor no STF](https://redir.stf.jus.br/x?a=1&b=2)", "### Legislação citada",
            "- Constituição Federal de 1988, arts. 5º, XII, parágrafo único; 103-A, caput, \"b\"\n"
            "- Lei nº 2.210/2001 do Estado de Mato Grosso do Sul\n- Súmula Vinculante nº 10\n- Lei federal nº 2.210/2001",
            "## Embargos de declaração", "### Ementa", "Embargos \\*rejeitados\\*."]))
        self.assertTrue(texto.endswith(original.strip() + "\n"), "o registro da fonte continua inteiro, no fim")

    def test_registro_em_campos(self):
        texto = self.legivel("## Registro 263\n\n### sequencialPrecedente\n\n263\n\n### situacao\n\nTrânsito em Julgado\n\n"
                             "### questaoSubmetidaAJulgamento\n\nQuestão.\n\n### teseFirmada\n\nTese.\n\n### orgaoJulgador\n\nS1\n\n"
                             "### dataJulgamento\n\n2010-11-24\n\n### numeroRepercussaoGeralSTF\n\n13\n\n### campoNovo\n\nx_y\n")
        self.assertEqual(texto, "## Questão submetida a julgamento\n\nQuestão.\n\n## Tese firmada\n\nTese.\n\n## Dados do registro\n\n"
                                "- **Situação:** Trânsito em Julgado\n- **Órgão julgador:** Primeira Seção\n- **Julgamento:** 24/11/2010\n"
                                "- **Repercussão geral no STF:** [Tema 13](../../stf/repercussao-geral/tema-13.md)\n- **campoNovo:** x_y\n")

    def test_tema_ligado_a_dois_do_stf(self):
        campos = "".join(f"### {k}\n\n{v}\n\n" for k, v in (("numeroRepercussaoGeralSTF", "852"), ("descricaoRepercussaoGeral", "Primeiro."),
                                                          ("numeroRepercussaoGeralSTF", "1209"), ("descricaoRepercussaoGeral", "Segundo.")))
        self.assertEqual(self.legivel("## Registro 1\n\n" + campos), "## Dados do registro\n\n"
                         "- **Repercussão geral no STF:** [Tema 852](../../stf/repercussao-geral/tema-852.md). Primeiro.\n"
                         "- **Repercussão geral no STF:** [Tema 1209](../../stf/repercussao-geral/tema-1209.md). Segundo.\n")

    def test_verbete_do_caderno_do_stj(self):
        def secoes(*pares):
            return "".join(f"## {nome}\n\n{texto}\n\n" for nome, texto in pares)

        self.assertEqual(self.legivel(secoes(
            ("Enunciado", "Enunciado."), ("Observação", "Alterada."), ("Assunto", "DIREITO CIVIL"), ("Órgão julgador", "SEGUNDA SEÇÃO"),
            ("Data da decisão", "11/05/2005"), ("Fonte", "DJ DATA:23/05/2005 PG:00371  \nRLTR VOL.:00012 DEZEMBRO/1996 PG:01635"),
            ("Referências legislativas",
             "LEG:FED LEI:005869 ANO:1973  \n***** CPC-73 CÓDIGO DE PROCESSO CIVIL DE 1973  \nART:00100 INC:00002\n\n"
             "LEG:FED CFD:****** ANO:1988  \n***** CF-88 CONSTITUIÇÃO FEDERAL  \nART:00005 INC:00024\n\n"
             "LEG:FED CFB:****** ANO:1988  \n***** ADCT-88 ATO DAS DISPOSIÇÕES CONSTITUCIONAIS TRANSITORIAS  \nART:00008\n\n"
             "LEG:FED SUM:******  \n***** SUM(STJ) SÚMULA DO SUPERIOR TRIBUNAL DE JUSTIÇA  \nSUM:000024 SUM:000030\n\n"
             "LEG:FED ACO:******  \n***** GATT ACORDO GERAL"),
            ("Precedentes", "REsp 676678 RS 2004/0086677-0 Decisão:18/11/2004  \nDJ DATA:06/12/2004 PG:00338  \nRSSTJ VOL.:00026 PG:00364\n\nCC 1 SP"))),
            "## Enunciado\n\nEnunciado.\n\n## Observação\n\nAlterada.\n\n## Dados do verbete\n\n"
            "- **Assunto:** DIREITO CIVIL\n- **Órgão julgador:** SEGUNDA SEÇÃO\n- **Decisão:** 11/05/2005\n"
            "- **Publicação:** DJ de 23/05/2005, p. 371; RLTR, vol. 12, dezembro/1996, p. 1635\n\n## Referências legislativas\n\n"
            "- Lei federal nº 5.869/1973, art. 100, II (CPC-73 CÓDIGO DE PROCESSO CIVIL DE 1973)\n"
            "- Constituição Federal de 1988, art. 5º, XXIV\n- Ato das Disposições Constitucionais Transitórias, art. 8º\n"
            "- Súmulas nº 24, 30 do STJ\n- FED ACO: GATT ACORDO GERAL\n\n"
            "## Precedentes\n\n- REsp 676678 RS (2004/0086677-0), julgado em 18/11/2004: DJ de 06/12/2004, p. 338; RSSTJ, vol. 26, p. 364\n- CC 1 SP\n")

    def test_verbete_do_caderno_do_stf_mantem_as_linhas_dos_precedentes(self):
        precedentes = "## Precedentes\n\nHC 1 RE 2  \nPublicação: DJ de 09/07/1964\n"
        self.assertEqual(self.legivel("## Enunciado\n\nEnunciado.\n\n## Data de aprovação\n\nSessão Plenária de 13/12/1963\n\n" + precedentes),
                         "## Enunciado\n\nEnunciado.\n\n## Dados do verbete\n\n- **Aprovação:** Sessão Plenária de 13/12/1963\n\n" + precedentes)

    def test_texto_corrido_nao_muda(self):
        sumula = "SÚMULA 1\nÉ vedada a expulsão.\n\n## Precedentes\n\n- HC 38969\n"
        self.assertEqual(self.legivel(sumula), sumula)

    def test_ordem_das_decisoes_e_a_do_catalogo(self):
        ordem = no_site(["julgados"], "process.stdout.write(JSON.stringify(Object.keys(DECISOES)));", None)
        self.assertEqual(tuple(ordem), catalogo_site.DECISOES)


@com_o_site
class Pastas(unittest.TestCase):
    def test_a_norma_seguinte_e_a_do_numero_seguinte(self):
        # a ordem do catálogo é a do nome do arquivo; as duas sem número vêm depois das numeradas
        docs = [["lei-1", "", "", "", "1"], ["lei-10", "", "", "", "10"], ["lei-1000", "", "", "", "1.000"], ["lei-2", "", "", "", "2"],
                ["lei-2-a", "", "", "", "2-A"], ["lei-sn-a", "", "", "2001-01-01", ""], ["lei-sn-b", "", "", "2001-02-01", ""]]
        programa = """process.stdout.write(JSON.stringify(entrada.map(function (d, k) {
          return vizinhasPeloNumero(entrada, k, entrada[k][0].indexOf('ad') === 0).map(function (v) { return v && v[0]; });
        })));"""
        ordem = ["lei-1", "lei-2", "lei-2-a", "lei-10", "lei-1000", "lei-sn-a", "lei-sn-b"]
        vizinhas = {d[0]: v for d, v in zip(docs, no_site(["pastas"], programa, docs))}
        self.assertEqual([vizinhas[n] for n in ordem], [[a, b] for a, b in zip([None] + ordem[:-1], ordem[1:] + [None])])
        acoes = [["adc-9", "", "", "", "9"], ["adi-10", "", "", "", "10"], ["adi-9", "", "", "", "9"], ["adpf-10", "", "", "", "10"]]
        self.assertEqual(no_site(["pastas"], programa, acoes), [[None, None], ["adi-9", None], [None, "adi-10"], [None, None]])


@com_o_site
class FiltroDaBusca(unittest.TestCase):
    DATAS = {"anos": catalogo_site.sequencias([1990, 1990, 0, 2001, 2010]), "sem_vigor": catalogo_site.sequencias([0, 1, 0, 0, 1])}

    def filtrar(self, endereco):
        return no_site(["filtro da busca"], """
            function tem(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
            var folhas = [['', 0], ['federal/leis-ordinarias/1990', 1], ['estaduais/SP/decretos/2001', 3]].map(function (p) {
              return { i: p[1], classe: classeDaPasta({ caminho: p[0] }) }; });
            var f = lerFiltro(new URLSearchParams(entrada.endereco));
            var datas = { anos: expandir(entrada.datas.anos, new Uint16Array(5)), semVigor: expandir(entrada.datas.sem_vigor, new Uint8Array(5)) };
            var r = filtrar({ ids: Int32Array.from([0, 1, 2, 3, 4]), pontos: Uint8Array.from([5, 6, 7, 8, 9]) }, f, datas);
            console.log(JSON.stringify([Array.from(r.ids), Array.from(r.pontos), r.semData, textoDoFiltro(f)]));""",
                       {"endereco": endereco, "datas": self.DATAS})

    def test_periodo(self):
        self.assertEqual(self.filtrar("de=1990&ate=2001"), [[0, 1, 3], [5, 6, 8], 1, "&de=1990&ate=2001"])
        self.assertEqual(self.filtrar("de=2001"), [[3, 4], [8, 9], 1, "&de=2001"])

    def test_periodo_ao_contrario_e_ano_torto(self):
        self.assertEqual(self.filtrar("de=2001&ate=1990")[3], "&de=1990&ate=2001")
        self.assertEqual(self.filtrar("de=90&ate=abcd"), [[0, 1, 2, 3, 4], [5, 6, 7, 8, 9], 0, ""])

    def test_sem_as_que_perderam_o_vigor(self):
        self.assertEqual(self.filtrar("vigor=1"), [[0, 2, 3], [5, 7, 8], 0, "&vigor=1"])

    def test_tipo(self):
        self.assertEqual(self.filtrar("tipo=constituicao"), [[0], [5], 0, "&tipo=constituicao"])
        self.assertEqual(self.filtrar("tipo=leis&vigor=1"), [[2], [7], 0, "&vigor=1&tipo=leis"])
        self.assertEqual(self.filtrar("tipo=decretos&de=2005"), [[4], [9], 0, "&de=2005&tipo=decretos"])
        self.assertEqual(self.filtrar("tipo=tratados")[0], [])
        self.assertEqual(self.filtrar("tipo=toString")[3], "")

    def test_classe_da_pasta(self):
        classes = {"": "constituicao", "federal/atos-institucionais/1968": "constituicao", "federal/atos-complementares/1968": "leis",
                   "federal/alvaras-e-cartas/1808": "leis", "reguladores/rfb/atos-declaratorios": "atos",
                   "federal/emendas-constitucionais": "constituicao", "federal/leis-constitucionais": "constituicao",
                   "estaduais/BA/constituicao": "constituicao", "municipais/SP/campinas/lei-organica/1990": "constituicao",
                   "federal/leis-ordinarias/1990": "leis", "federal/decretos-lei/1940": "leis", "estaduais/PE/decretos-lei-complementares": "leis",
                   "municipais/RJ/rio-de-janeiro/plano-diretor": "leis", "municipais/SP/campinas/codigo-tributario/1969": "leis",
                   "federal/medidas-provisorias/2020": "leis", "federal/decretos/1990": "decretos", "federal/decretos-nao-numerados/1991": "decretos",
                   "federal/regulamentos": "decretos", "federal/decretos-legislativos/1990": "atos", "federal/resolucoes-senado": "atos",
                   "estaduais/DF/portarias/2020": "atos", "reguladores/bcb/resolucoes": "atos", "jurisprudencia/stf/sumulas": "jurisprudencia",
                   "tratados/bilaterais": "tratados"}
        self.assertEqual(no_site(["filtro da busca"], "console.log(JSON.stringify(entrada.map(function (c) { return classeDaPasta({ caminho: c }); })));",
                                 list(classes)), list(classes.values()))


@com_o_site
class QuemCita(unittest.TestCase):
    def test_a_consulta_e_o_lugar(self):
        casos = [({"numero": "8078", "data": "1990-09-11", "tipo": "Lei"}, "federal/leis-ordinarias/1990"),
                 ({"numero": "5.872", "data": "1991-03-14", "tipo": "Lei ordinária"}, "municipais/MG/belo-horizonte/leis-ordinarias/1991"),
                 ({"numero": "12", "data": "1991-03-14", "tipo": "Decreto"}, "estaduais/SP/decretos/1991"),
                 ({"numero": "", "data": "1991-03-14", "tipo": "Decreto"}, "estaduais/SP/decretos/1991"),
                 ({"numero": "1", "data": "1974-01-01", "tipo": "Resolução"}, "estaduais/SE/resolucoes/1974"),
                 ({"numero": "2", "data": "1990-04-06", "tipo": "Lei Orgânica"}, "municipais/AL/japaratinga/lei-organica/1990"),
                 ({"numero": "231", "data": "1999-10-13", "tipo": "Súmula"}, "jurisprudencia/stj/sumulas")]
        achado = no_site(["termos", "quem cita"], "console.log(JSON.stringify(entrada.map(function (x) { return buscaDeCitacoes(x[0], x[1]); })));", casos)
        self.assertEqual(achado, [{"q": "8.078/1990", "em": ""}, {"q": "lei 5.872", "em": "municipais/MG/belo-horizonte"},
                                  {"q": "decreto 12/1991", "em": "estaduais/SP"}, None, {"q": "resolução 1/1974", "em": "estaduais/SE"}, None, None])


@com_o_site
class ParidadeComOSite(unittest.TestCase):
    def test_a_consulta_vira_os_mesmos_termos_que_o_indice(self):
        """O site normaliza a consulta com o trecho "termos" do app.js; tem de dar os termos do índice."""
        with open(APP_JS, encoding="utf-8") as f:
            fonte = f.read()
        ini = fonte.index("// ---------------------------------------------------------------- termos")
        fim = fonte.index("// ---------------------------------------------------------------- árvore")
        programa = ("var stop = new Set(%s);\n%s\n"
                    "var entrada = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
                    "process.stdout.write(JSON.stringify(entrada.map(function (s) {\n"
                    "  return analisarConsulta(s).map(function (it) { return it.termo; }); })));\n"
                    % (json.dumps(sorted(catalogo_site.STOP)), fonte[ini:fim]))
        r = subprocess.run(["node", "-e", programa], input=json.dumps(AMOSTRAS).encode(),
                           stdout=subprocess.PIPE, check=True)
        for amostra, do_site in zip(AMOSTRAS, json.loads(r.stdout)):
            self.assertEqual(do_site, list(dict.fromkeys(catalogo_site.termos(amostra))), amostra)

    def test_versao_dos_termos_e_a_mesma(self):
        with open(APP_JS, encoding="utf-8") as f:
            self.assertIn("var VERSAO_TERMOS = %d;" % catalogo_site.VERSAO_TERMOS, f.read())


@com_o_site
class Inflar(unittest.TestCase):
    def test_abre_o_mesmo_que_o_gzip(self):
        """site/inflar.js, para os navegadores sem DecompressionStream: blocos sem compressão, de códigos fixos e de códigos próprios."""
        repetido = json.dumps(["Lei nº %d, de 11 de setembro de 1990" % (n * n) for n in range(4000)], ensure_ascii=False).encode()
        casos = [b"", b"a", b"ab" * 40, "ação".encode(), bytes(range(256)) * 300, hashlib.sha256(b"x").digest() * 3, repetido]
        pacotes = [gzip.compress(c, nivel) for c in casos for nivel in (0, 1, 9)]
        com_nome = io.BytesIO()
        with gzip.GzipFile("nome.json", "wb", fileobj=com_nome) as f:  # o cabeçalho que o comando gzip escreve
            f.write(repetido)
        pacotes.append(com_nome.getvalue())
        codigo = ("global.window = {}; require(process.argv[1]); var e = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
                  "process.stdout.write(JSON.stringify(e.map(function (x) { return Buffer.from(window.inflar(new Uint8Array(Buffer.from(x, 'base64')))).toString('base64'); })));")
        saida = subprocess.run(["node", "-e", codigo, os.path.join(os.path.dirname(APP_JS), "inflar.js")], input=json.dumps([base64.b64encode(p).decode() for p in pacotes]).encode(),
                               stdout=subprocess.PIPE, check=True).stdout
        self.assertEqual([base64.b64decode(x) for x in json.loads(saida)], [c for c in casos for _nivel in range(3)] + [repetido])


if __name__ == "__main__":
    unittest.main()
