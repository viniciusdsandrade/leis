#!/usr/bin/env python3
"""Escreve no cabeçalho das normas federais a situação que a base do Senado dá, lida por coletar_relacoes_federais.py.

As normas coletadas até outubro de 2026 não têm `forca_legal_fonte`, e nelas `revogada: false` queria dizer só que a coleta não tinha visto
revogação. Aqui cada uma ganha os três campos que baixar_federal.py grava hoje (`forca_legal_fonte`, `fonte_metadados` e
`sha256_metadados_fonte`), e o `false` que a fonte não afirma passa a `null`. A norma que já tem o campo e o `revogada: true` ficam como estão.
O registro de integralidade acompanha o SHA-256 dos arquivos mudados.

    python3 -I scripts/situacao_federal.py --brutos federal/_fonte/relacoes [--gravar]
"""
import argparse
import collections
import glob
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar_federal as federal  # noqa: E402
import juntar_letras  # noqa: E402

REVOGADA = re.compile(r"\nrevogada: ([^\n]*)")


def com_a_situacao(texto, forca, urn, sha256):
    """O arquivo com a situação da base no cabeçalho, ou None, se ele já a tem ou não tem o cabeçalho esperado."""
    fim = texto.find("\n---\n", 4)
    if not texto.startswith("---\n") or fim < 0 or "\nforca_legal_fonte:" in texto[:fim]:
        return None
    m = REVOGADA.search(texto, 0, fim)
    if not m:
        return None
    revogada = m[1] if m[1] != "false" or forca == ["InForce"] else "null"
    campos = (f"\nrevogada: {revogada}\nforca_legal_fonte: {federal.yaml_str(json.dumps(forca, ensure_ascii=False))}"
              f"\nfonte_metadados: {federal.yaml_str(federal.API_NORMA.format(urn))}\nsha256_metadados_fonte: {federal.yaml_str(sha256)}")
    return texto[:m.start()] + campos + texto[m.end():]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--brutos", default=os.path.join(federal.RAIZ, "_fonte", "relacoes"), help="saída de coletar_relacoes_federais.py")
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()
    arquivo_de = {}
    for d in federal.carregar_indice(set()):
        info = federal.montar(d)
        arquivo_de[info["urn"]] = Path(info["md"])
    conta, mudadas = collections.Counter(), {}
    for bruto in sorted(glob.glob(os.path.join(a.brutos, "[A-Z]*.jsonl"))):
        with open(bruto, encoding="utf-8") as f:
            for linha in f:
                x = json.loads(linha)
                urn = "urn:lex:br:" + x["urn"]
                arq = arquivo_de.get(urn)
                if not arq or not arq.exists():
                    conta["fora do acervo"] += 1
                    continue
                velho = arq.read_bytes()
                novo = com_a_situacao(velho.decode("utf-8"), x.get("forca") or [], urn, x["sha256"])
                if novo is None:
                    conta["já tinha"] += 1
                    continue
                conta["sem vigor" if "NotInForce" in (x.get("forca") or ()) else "a base não diz"] += 1
                if a.gravar:
                    arq.write_bytes(novo.encode("utf-8"))
                    mudadas[hashlib.sha256(velho).hexdigest()] = hashlib.sha256(novo.encode("utf-8")).hexdigest()
    print(dict(conta), "gravadas" if a.gravar else "sem gravar")
    if mudadas:
        print("registro de integralidade:", juntar_letras.atualizar_integridade(Path(federal.RAIZ).parent, mudadas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
