"""Relações entre normas federais: a montagem do arquivo versionado."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relacoes_federais as r  # noqa: E402


class Exportacao(unittest.TestCase):
    CAMINHOS = {"federal:lei:1991-07-24;8213": "leis-ordinarias/1991/lei-8213-1991-07-24", "federal:lei:1999-11-26;9876": "leis-ordinarias/1999/lei-9876-1999-11-26",
                "federal:decreto:1999-05-06;3048": "decretos/1999/dec-3048-1999-05-06", "federal:lei:1999-12-01;9999": "leis-ordinarias/1999/lei-9999-1999-12-01"}

    def test_uma_linha_por_norma_que_age(self):
        linhas = [
            {"norma": "LEI-9876-1999-11-26", "urn": "federal:lei:1999-11-26;9876", "assuntos": ["Previdência Social"],
             "de": {"altera": [["federal:lei:1991-07-24;8213", "Art. 29, § 5"], ["federal:lei:1991-07-24;8213", "Art. 29, § 5"], ["federal:lei:1991-07-24;8213", "Art. 55"]],
                    "revoga": [["federal:lei:1900-01-01;1", None]], "legislationForeseesChangedBy": [["senado.federal:pec:2024;43", None]]}},
            {"norma": "LEI-8213-1991-07-24", "urn": "federal:lei:1991-07-24;8213", "forca": ["NotInForce"], "para": {"regulamenta": [["federal:decreto:1999-05-06;3048", None]]}},
            {"norma": "X", "urn": "federal:lei:2090-01-01;1"},
            {"norma": "LEI-9999-1999-12-01", "urn": "federal:lei:1999-12-01;9999", "de": {
                "revoga": [["federal:lei:1999-11-26;9876", "Art. 2"], ["federal:lei:1999-11-26;9876", None], ["federal:lei:1991-07-24;8213", None]],
                "altera": [["federal:lei:1991-07-24;8213", None], ["federal:lei:1991-07-24;8213", "Art. 1"]]}}]
        with tempfile.TemporaryDirectory() as tmp:
            brutos, destino = Path(tmp) / "brutos", Path(tmp) / "relacoes"
            brutos.mkdir()
            (brutos / "LEI-n.jsonl").write_text("".join(json.dumps(x) + "\n" for x in linhas), encoding="utf-8")
            (brutos / "_falhas.jsonl").write_text('{"norma": "Y"}\n', encoding="utf-8")
            lidas, _normas, fora, arquivos = r.exportar(brutos, destino, self.CAMINHOS)
            self.assertEqual((lidas, arquivos, sum(fora.values())), (4, 2, 3))
            leis = [json.loads(l) for l in (destino / "leis-ordinarias/1990.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(leis, [{"norma": "leis-ordinarias/1991/lei-8213-1991-07-24", "sem_vigor": True},
                                    {"norma": "leis-ordinarias/1999/lei-9876-1999-11-26",
                                     "altera": {"leis-ordinarias/1991/lei-8213-1991-07-24": ["Art. 29, § 5", "Art. 55"]}, "assuntos": ["Previdência Social"]},
                                    # só na revogação importa saber que a base dá também a relação com a norma inteira
                                    {"norma": "leis-ordinarias/1999/lei-9999-1999-12-01",
                                     "revoga": {"leis-ordinarias/1991/lei-8213-1991-07-24": [], "leis-ordinarias/1999/lei-9876-1999-11-26": ["", "Art. 2"]},
                                     "altera": {"leis-ordinarias/1991/lei-8213-1991-07-24": ["Art. 1"]}}])
            # o decreto ainda não foi lido: a relação veio do registro da lei
            self.assertEqual(json.loads((destino / "decretos/1990.jsonl").read_text(encoding="utf-8")),
                             {"norma": "decretos/1999/dec-3048-1999-05-06", "regulamenta": {"leis-ordinarias/1991/lei-8213-1991-07-24": []}})

    def test_a_medida_provisoria_que_virou_lei(self):
        def lei(n, data):
            return f"leis-ordinarias/{data[:4]}/lei-{n}-{data}"

        def mp(n, data):
            return f"medidas-provisorias/{data[:4]}/mpv-{n}-{data}"
        mps = [mp("1209", "2024-03-12"), mp("344", "2007-01-05"), mp("346", "2007-01-22"), mp("2229-43", "2001-09-06"), mp("1384", "2026-08-12"), mp("1", "1990-01-01")]
        promulgada = "Faço saber que o **Presidente da República** adotou a Medida Provisória nº 344, de 2007, que o Congresso"
        textos = {lei("11468", "2007-04-17"): promulgada, lei("11469", "2007-04-17"): promulgada, lei("11470", "2007-04-17"): promulgada,
                  lei("15568", "2026-12-04"): "adotou a Medida Provisória nº 1.384, de 2026, que"}
        normas = {lei("14922", "2024-07-11"): {"altera": {mps[0]: [], lei("8112", "1990-12-11"): ["Art. 9"]}},  # veio com emendas
                  lei("11468", "2007-04-17"): {"altera": {mps[1]: []}},
                  lei("11469", "2007-04-17"): {"altera": {mps[2]: []}},          # copiou o número da 11.468; a base dá a medida certa
                  lei("11470", "2007-04-17"): {"assuntos": ["x"]},               # diz uma medida que já virou outra lei
                  lei("15568", "2026-12-04"): {"revoga": {"x": []}},             # a base não dá nenhuma
                  lei("10302", "2001-10-31"): {"altera": {mps[3]: []}},          # medida que ficou em vigor pela EC 32
                  lei("13000", "2024-05-01"): {"altera": {mps[0]: ["Art. 1"]}},  # mudou um artigo dela
                  lei("8000", "1995-01-01"): {"altera": {mps[5]: []}}}           # cinco anos depois
        self.assertEqual(r.conversoes(normas, mps, textos.get), 4)
        self.assertEqual({k.split("lei-")[1].split("-")[0]: v for k, v in normas.items()}, {
            "14922": {"altera": {lei("8112", "1990-12-11"): ["Art. 9"]}, "converte": {mps[0]: []}}, "11468": {"converte": {mps[1]: []}},
            "11469": {"converte": {mps[2]: []}}, "11470": {"assuntos": ["x"]},
            "15568": {"revoga": {"x": []}, "converte": {mps[4]: []}}, "10302": {"altera": {mps[3]: []}},
            "13000": {"altera": {mps[0]: ["Art. 1"]}}, "8000": {"altera": {mps[5]: []}}})


if __name__ == "__main__":
    unittest.main()
