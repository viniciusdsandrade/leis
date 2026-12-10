"""Regressões do gerador do site de consulta (catalogo_site.py)."""
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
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
    # fora do catálogo: pastas de trabalho, ocultas, arquivos soltos e o que não é .md
    "federal/_trabalho/rascunho.md": "# rascunho\n",
    "federal/leis-ordinarias/.oculto/x.md": "# oculto\n",
    "README.md": "# Leia-me\n",
    "federal/leis-ordinarias/1990/anexo.txt": "anexo\n",
    "scripts/dados/pendencias-integralidade-publicadas/2026/lote.json": json.dumps({
        "data": "2026-12-01", "criterio": "teste",
        "pendentes": [{"path": "federal/leis-ordinarias/1990/lei-8079-1990-09-13.md", "motivo": "falta o anexo I"}]}),
}
INCLUIDAS = [c for c in ACERVO if c.endswith(".md") and not c.startswith(("federal/_", "README")) and "/." not in c]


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
    with open(os.path.join(*partes), encoding="utf-8") as f:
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

    def test_ocr_e_municipio(self):
        reg = catalogo_site.extrair(ACERVO["municipais/SP/campinas/leis-ordinarias/2020/lei-16000-2020.md"], "lei-16000-2020.md")
        self.assertTrue(reg[5] & catalogo_site.OCR)
        self.assertEqual(reg[6], "Campinas")

    def test_sem_cabecalho_o_titulo_vem_do_primeiro_titulo_markdown(self):
        reg = catalogo_site.extrair(ACERVO["constituicao.md"], "constituicao.md")
        self.assertEqual(reg[0], "Constituição da República Federativa do Brasil de 1988")

    def test_termos_que_identificam_a_norma_ganham_marca(self):
        reg = catalogo_site.extrair(ACERVO["federal/decretos/2026/dec-13135-2026-10-09.md"], "dec-13135-2026-10-09.md")
        t = catalogo_site.termos_da_norma("federal/decretos/2026/dec-13135-2026-10-09.md", reg)
        self.assertEqual((t["decreto"], t["13135"], t["2026"], t["consumidor"]), (1, 1, 1, 0))
        reg = catalogo_site.extrair(ACERVO["reguladores/anvisa/resolucoes/2020/rdc-1-2020.md"], "rdc-1-2020.md")
        self.assertEqual(catalogo_site.termos_da_norma("reguladores/anvisa/resolucoes/2020/rdc-1-2020.md", reg)["anvisa"], 1)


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

    def id_de(self, caminho):
        pasta, _, nome = caminho.rpartition("/")
        docs = ler_json(self.base, catalogo_site.arquivo_pasta(pasta))["docs"]
        return self.no(pasta)["i"] + [d[0] for d in docs].index(nome[:-3])

    def lista(self, termo):
        balde = ler_json(self.base, "b", termo[:catalogo_site.PREFIXO] + ".json")
        valor = balde[termo]
        if isinstance(valor, int):
            valor = ler_json(self.base, "t", termo + ".json")
        soma, saida = 0, {}
        for d in valor:
            soma += d
            saida[soma >> 1] = soma & 1
        return saida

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
        raiz = ler_json(self.base, "p", "_raiz.json")["docs"]
        self.assertEqual([d[0] for d in raiz], ["constituicao"])

    def test_rotulos_e_caminho_com_caractere_especial(self):
        self.assertEqual(self.no("estaduais/DF")["r"], "Distrito Federal")
        self.assertEqual(self.no("municipais/SP/campinas")["r"], "Campinas")
        docs = ler_json(self.base, "p", "estaduais", "DF", "portarias", "2020.json")["docs"]
        self.assertEqual(docs[0][0], "port-N° 322-2020-09-16")

    def test_lista_da_pasta_com_marcas_e_pendencia(self):
        dados = ler_json(self.base, "p", "federal", "leis-ordinarias", "1990.json")
        self.assertEqual([d[0] for d in dados["docs"]], ["lei-8078-1990-09-11", "lei-8079-1990-09-13"])
        lei = dados["docs"][1]
        self.assertEqual(dados["tipos"][lei[5]], "Lei Ordinária")
        self.assertEqual(lei[6], catalogo_site.SEM_VIGOR | catalogo_site.PENDENTE)
        self.assertEqual(dados["pend"], {"1": "falta o anexo I"})

    def test_indice_marca_quem_identifica_a_norma(self):
        cdc = self.id_de("federal/leis-ordinarias/1990/lei-8078-1990-09-11.md")
        altera = self.id_de("federal/leis-ordinarias/1990/lei-8079-1990-09-13.md")
        self.assertEqual(self.lista("8078"), {cdc: 1, altera: 0})
        self.assertEqual(self.lista("consumidor"), {cdc: 0, self.id_de("federal/decretos/2026/dec-13135-2026-10-09.md"): 0})
        self.assertEqual(self.lista("campinas"),
                         {self.id_de("municipais/SP/campinas/leis-ordinarias/2020/lei-16000-2020.md"): 1})

    def test_cache_evita_reler_os_blobs_e_da_a_mesma_saida(self):
        pedidos, original = [], catalogo_site.ler_blobs

        def espiao(repo, blobs, limite=catalogo_site.LIMITE_CABECALHO):
            blobs = list(blobs)
            pedidos.extend(blobs)
            return original(repo, blobs, limite)

        saida2 = os.path.join(self.tmp, "saida2")
        with patch.object(catalogo_site, "ler_blobs", espiao):
            gerar(self.repo, saida2, "--cache", self.cache)
        pendencias = subprocess.run(["git", "-C", self.repo, "rev-parse",
                                     "HEAD:scripts/dados/pendencias-integralidade-publicadas/2026/lote.json"],
                                    check=True, stdout=subprocess.PIPE).stdout.decode().strip()
        self.assertEqual(pedidos, [pendencias])
        base2 = os.path.join(saida2, "dados", self.commit[:12])
        for raiz, _dirs, arquivos in os.walk(self.base):
            for nome in arquivos:
                rel = os.path.relpath(os.path.join(raiz, nome), self.base)
                a, b = ler_json(self.base, rel), ler_json(base2, rel)
                if rel == "estado.json":
                    a.pop("gerado_em"), b.pop("gerado_em")
                self.assertEqual(a, b, rel)
        with gzip.open(self.cache, "rt", encoding="utf-8") as f:
            self.assertEqual(f.readline().strip(), catalogo_site.VERSAO_CACHE)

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


@unittest.skipUnless(shutil.which("node") and os.path.exists(APP_JS), "sem node ou sem site/app.js")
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


if __name__ == "__main__":
    unittest.main()
