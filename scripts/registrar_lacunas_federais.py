"""Leva para o registro de integralidade (pendencias_integralidade.py) as normas federais gravadas com uma lacuna.

Os coletores (baixar_federal.py e baixar_decretos_planalto.py) anotam em `federal/_anexo_pendente.jsonl` o decreto cuja página não
traz o anexo e em `federal/_conteudo_visual_pendente.jsonl` o que tem imagem na página. Aqui a anotação de cada decreto que está no
acervo entra no registro, ou é atualizada nele, com o SHA-256 do arquivo; a de um decreto já registrado por outro motivo não entra; e
a que os dois arquivos deixaram de ter, porque o texto foi completado, sai do registro.

Entra também a norma cuja transcrição termina no marcador que a fonte pôs no lugar do anexo ("<<ANEXOS>>", "<<Tabela>>"). Só conta o marcador
com quase nada depois dele, porque em muitas normas o anexo vem transcrito logo abaixo, e o que remete à página da Coleção das Leis do Brasil.

    python3 scripts/registrar_lacunas_federais.py
"""
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pendencias_integralidade  # noqa: E402

REGRAS = {
    "federal/_anexo_pendente.jsonl": (
        "suplemento_ausente_na_transcricao",
        "O decreto remete a um anexo que a página da fonte não traz, ou que está num arquivo sem texto legível: o arquivo traz o decreto sem ele.",
        "--anexo-pendente"),
    "federal/_conteudo_visual_pendente.jsonl": (
        "conteudo_visual_sem_transcricao",
        "Página da fonte com imagem (traço ou chave de tabela, figura ou quadro escaneado): o arquivo traz o texto sem ela.",
        "--visual-pendente"),
}

MARCADOR = re.compile(r"(?i)(?:&lt;|<){2,3}\s*((?:A ?N ?N? ?E ?X ?O|TABELA|QUADRO)[^<>&\n]{0,250}?)\s*>{2,3}(\W{0,3}CLBR)?")
DEPOIS_DO_MARCADOR = 200  # caracteres: cabe a nota "Os anexos estão publicados no DO de 29.12.1992, págs. 18229/18232."
REGRA_DO_MARCADOR = "marcador no texto da fonte"


def marcadores_sem_anexo(texto):
    """Os marcadores de anexo do texto que termina num deles ou que remete à página da Coleção das Leis (CLBR) em que o anexo está."""
    achados = list(MARCADOR.finditer(texto))
    falta = achados and (len(texto) - achados[-1].end() < DEPOIS_DO_MARCADOR or any(m[2] or "CLBR" in m[1] for m in achados))
    return [m[1] for m in achados] if falta else []


def atualizar(raiz, data):
    """(entradas novas, entradas retiradas) no registro da árvore `raiz`."""
    raiz = Path(raiz)
    pendentes = pendencias_integralidade.ler(raiz)
    anotados = {}
    for manifesto, (estado, motivo, opcao) in REGRAS.items():
        arquivo = raiz / manifesto
        bruto = arquivo.read_bytes() if arquivo.exists() else b""
        for linha in bruto.decode("utf-8").splitlines():
            r = json.loads(linha)
            md = raiz / r["path"]
            if r["path"] in anotados or not md.exists():
                continue
            evidencia = {"manifesto": manifesto, "sha256_manifesto": hashlib.sha256(bruto).hexdigest(), "fonte": r["url"],
                         "sha256_fonte": r["sha256_html"], "regra": opcao,
                         "trecho": {k: r[k] for k in ("anexos", "remissao", "imagens", "maior_imagem_bytes") if r.get(k) is not None}}
            anotados[r["path"]] = {"path": r["path"], "sha256_md": hashlib.sha256(md.read_bytes()).hexdigest(),
                                   "estado": r.get("estado") or estado, "motivo": r.get("motivo") or motivo, "evidencia": evidencia}
    for md in sorted((raiz / "federal").glob("[!_]*/*/*.md")):
        caminho, bruto = md.relative_to(raiz).as_posix(), md.read_bytes()
        texto = bruto.decode("utf-8") if caminho not in anotados and b">>" in bruto else ""
        marcadores = marcadores_sem_anexo(texto)
        if marcadores:
            fonte = re.search(r'(?m)^fonte: "([^"]*)"', texto)
            anotados[caminho] = {"path": caminho, "sha256_md": hashlib.sha256(bruto).hexdigest(), "estado": "anexo_ausente_na_fonte_textual",
                                 "motivo": "A transcrição da fonte põe um marcador no lugar do anexo ou da tabela e não traz o conteúdo dele.",
                                 "evidencia": {"fonte": fonte and fonte[1], "regra": REGRA_DO_MARCADOR, "trecho": {"marcadores": marcadores}}}
    daqui = {x["path"] for x in pendentes if x["evidencia"].get("manifesto") in REGRAS or x["evidencia"].get("regra") == REGRA_DO_MARCADOR}
    ficam = [x for x in pendentes if x["path"] not in daqui or x["path"] in anotados]
    for x in ficam:  # o arquivo pode ter sido gravado de novo depois de entrar no registro
        if x["path"] in daqui:
            x["sha256_md"] = anotados[x["path"]]["sha256_md"]
            if "sha256_fonte" in anotados[x["path"]]["evidencia"]:
                x["evidencia"]["sha256_fonte"] = anotados[x["path"]]["evidencia"]["sha256_fonte"]
    registrados = {x["path"] for x in ficam}
    novos = [anotados[p] for p in sorted(anotados) if p not in registrados]
    pendencias_integralidade.gravar(raiz, ficam + novos, data)
    return novos, sorted(daqui - set(anotados))


if __name__ == "__main__":
    novos, retirados = atualizar(Path(__file__).resolve().parent.parent, dt.date.today())
    print(f"{len(novos)} normas novas no registro de integralidade; {len(retirados)} saíram dele")
