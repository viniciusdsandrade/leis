#!/usr/bin/env python3
"""Tira do texto das normas o rodapé que o portal da fonte põe na página ou em cada folha do PDF.

A página de leis da Bahia termina com o endereço e o horário da Casa Civil. O PDF da Assembleia gaúcha traz "http://www.al.rs.gov.br/legis 3" no pé de
cada folha, muitas vezes no meio de uma frase, e "FIM DO DOCUMENTO" na última. O da Assembleia de Mato Grosso traz "Redação Original Página 1 de 1
Horário de compilação: 12/03/2025 20:31". Nada disso é da norma. O carimbo de Mato Grosso diz ainda se o texto é o publicado ou o compilado, e isso
vai para `versao_texto`, que o site mostra na ficha da norma.

Nos PDFs das Assembleias de Alagoas, Amazonas, Piauí, Rondônia e Roraima saem o timbre de cada folha, o endereço do pé e o que o SEI acrescenta: o código de
verificação, a referência do processo e "LEI 9156 (0027971116) SEI 00010.012059/2026-79 / pg. 1". Quem assinou e quando ("Documento assinado
eletronicamente por...") e o número do Diário Oficial ficam.

    git -c core.quotepath=off ls-files 'estaduais/RS/*.md' | python3 -I scripts/rodape_do_portal.py [--versoes carimbos.json] [--gravar]

O coletor já passa por aqui (comum.gravar). `--versoes` é um JSON {caminho: carimbo} para as normas de Mato Grosso cujo texto já perdeu o carimbo.
"""
import argparse
import collections
import functools
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hifen_de_linha import unir

BAHIA = re.compile(r"(?:\s*\*\*| — )Casa Civil \| Estado da Bahia(?:\*\*)?\n\n3ª Avenida, nº 390, Centro Administrativo da Bahia[^\n]*\n[\s\S]{0,400}?"
                   r"Todo o conteúdo desse site está publicado sob a licença\s+Creative Commons Atribuição-SemDerivações 3\.0 Brasil\.\s*\Z")
BAHIA_HTML = re.compile(r'\s*(?:&lt;|<)div class="field\s*\Z')
LEGIS = re.compile(r"http://www\.al\.rs\.gov\.br/legis(?:comp)?(?:[ \t]*(\d{1,4})(?![\d.,/:]))?")
FIM_DO_DOCUMENTO = re.compile(r"\s*\bFIM DO DOCUMENTO\.?(?=\s*(?:Legislação revisada pelo Gabinete de Consultoria Legislativa\.)?\s*\Z)")
ALMT = re.compile(r"Redação Original|Texto Compilado - Atualizado até a data (\d\d/\d\d/\d{4})")
ALMT_FOLHA = re.compile(r"(?:(?:Redação Original|Texto Compilado - Atualizado até a data \d\d/\d\d/\d{4}) )?P[áa]gina \d+ de \d+ Hor[áa]rio de compila[çc][ãa]o: \d\d/\d\d/\d{4} \d\d:\d\d")
ALMT_SOLTO = re.compile(r"Texto Compilado - Atualizado até a data \d\d/\d\d/\d{4}|\bRedação Original\b(?: PTJ$)?", re.M)
VERSAO_MT = "redação atual (PDF gerado pela ALMT)"
PAGINA = re.compile(r"\bPágina (\d{1,4}) de (\d{1,4})\b")
MARCA = "\0"


# o que o SEI acrescenta ao documento; em parte dos PDFs de Rondônia as letras "ti" e "tt" se perderam ("auten cidade", "h p://")
SEI_CONFERENCIA = re.compile(r"A auten\S{0,2} ?cidade d\w{3,5}\s+documento pode ser conferida no site [^\n]{0,300}?informando o(?=\s+c[óo]digo\b)|"
                             r"(?:c[óo]digo )?verificador \d{5,12} e o c[óo]digo CRC\s+[0-9A-FO]{8}\b\.?|"
                             r"A auten\S{0,2} ?cidade d\w{3,5}\s+documento pode ser conferida no site [^\n]{0,300}?informando o c[óo]digo$", re.M)
SEI_REFERENCIA = re.compile(r"Refer[êe]ncia: (?:Caso responda est\S{1,5} [^\n]{3,60}?, indicar expressamente o )?Processo n[º°] ?(?:[\d./-]{12,}[ \n]+)?SEI n[º°] ?\d{5,}(?: [\d./-]{12,})?|"
                            r"(?m:^SEI n[º°] ?\d{6,}(?: \d{5}\.\d{6}/\d{4}-\d\d)?$)")
SEI_FOLHA = re.compile(r"(?m)^[^\n;]{0,90}\(\d{5,12}\) SEI [\d./-]{12,} / pg\. \d+$|^[^\n;]{0,70} \d{5,12} SE[Il] [\d./-]{12,} / pg\. \d+$")
SEI_IMPRESSAO = re.compile(r"(?m)^\d\d/\d\d/\d{4}(?:,? \d\d:\d\d)? SEI/[A-Z]+ - \d+ - Lei(?: Complementar)?(?= Di[áa]rio Oficial|$)|"
                           r"https?://sei\.\S+/controlador\.php\?acao=documento\\?_(?:imprimir|visualizar)\S*(?: ?\d{1,3}/\d{1,3}$)?")
# o SEI de Roraima: "Lei Ordinária CASA CIVIL/DATL/LEGISLATIVO 123 SEI 13101.0003449/2026.26 / pg. 1" e a conferência num endereço, que o OCR lê de muitos jeitos
SEI_RORAIMA = re.compile(r"(?mi)^[^\n;]{0,110}\bSE[IL:] ?(?:\d{1,12} ?)?\d{3,5}\.\d{6,7}/\d{4}[.-]\d\d[^\n]{0,40}pg\. ?\d+[^\w\n]?(?: Raz[ãa]o: Eu sou o autor[^\n]{0,130})?$|"
                         r"(?:^[^\w\n]{1,3}|(?<= )[^\w\n] )?A autenticidade d\w documento pode ser conferida no endere[çc]o [^\n]{0,260}?(?:c[óo]digo\s+CRC\s+[0-9A-Z]{6,8}\b\.?|informando o(?: c[óo]d\w*)?(?: verificador)?$)|"
                         r"^[^\w\n]{0,3}\d{5}\.\d{6,7}/\d{4}[.-]\d\d \d{5,12}v\d+$|^\(assinatura eletr[ôo]nica\)$")
SEI = (SEI_CONFERENCIA, SEI_REFERENCIA, SEI_FOLHA, SEI_IMPRESSAO)
# a marca d'água de um portal de legislação cai em cima do rodapé do SEI nas leis de Rondônia de 2026: "Lei N°do PortalDE de16 Legislação do Governo de
# Sergipe - LegisOn https://legislacao.se.gov.br/ 6.597, DE DEZEMBRO DE 2026. (79852908) SEI 0030.007627/2026-81 / pg. 1"
LEGISON = re.compile(r"(?m)^Lei[^\n]{0,20} N[º°] ?do[^\n]{0,70}LegisOn https://legislacao\.se\.gov\.br/[^\n]{0,130}? / pg\. \d+$|^Lei N[º°]\s?do ?(?:Portal ?(?:DE|de) ?\d{0,2}|\d{1,2}\.\d{3},)(?=\s|$)")
_SEDE_AM = r"(?:PODER LEGISLATIVO )?(?:ASSEMBLEIA LEGISLATIVA DO ESTADO DO AMAZONAS )?Av\. M[áa]rio Ypiranga Monteiro[^\n]{0,220}"
SEDE_AM_NO_FIM = re.compile(r"(?m) (?:ASSEMBLEIA LEGISLATIVA DO ESTADO DO AMAZONAS )?Av\. M[áa]rio Ypiranga Monteiro(?: \(antiga Recife\))?,?(?: -)?(?: n\.?[º°]?)? ?3\.?950\b[^\n]{0,160}$")
ENDERECO = re.compile(r"\bCEP\b|\bF(?:ax|one)\b|\bPABX\b|\bCasa Civi?l?\b.{0,12}$")
LEMA_RR = r"[^\w\n]{0,3}Amaz\S{2,6}[^\w\n]{1,3}patrim\S{4} dos brasi\S{5,8}[^\w\n]{0,3}"
# o parágrafo inteiro, onde estiver: a folha seguinte traz o timbre e o endereço de novo
FOLHA = {
    "AL": r"(?:E )?ESTADO DE ALAGOAS (?:(?:PODER LEGISLATIVO|ASSEMBL[EÉ]IA LEGISLATIVA(?: ESTADUAL)?)(?: GABINETE DA PRESID[ÊE]NCIA)?|GABINETE DO GOVERNADOR)",
    "AM": r"PODER LEGISLATIVO ASSEMBL[EÉ]IA LEGISLATIVA DO ESTADO DO AMAZONAS|" + _SEDE_AM,
    "PI": r"GOVERNO DO ESTADO DO PIAU[ÍI] SECRETARIA DE GOVERNO DO ESTADO DO PIAU[ÍI] - SEGOV-PI [^\n]{0,240}www\.pi\.gov\.br/?|"
          r"(?:PROPOSI[ÇC][ÃA]O|EXPEDIENTE) (?:N[º°] )?\d+/SEGOV-PI/\S+ Teresina/PI, \d{1,2}[º°]? de(?:\s+[a-zç]{4,9} de)?(?:\s+\d{4})?\.?",
    "RO": r"(?:GOVERNO DO ESTADO DE ROND[ÔO]NIA )?GOVERNADORIA(?: - CASA CIVIL)?|Assembleia Legislativa do Estado de Rond[ôo]nia ?-? ?ALE/RO|"
          r"Av\. Farquar, 2562[^\n]{0,90}www\.al\.ro\.leg\.br",
    "RR": rf"(?i:[^\w\n]{{0,2}}(?:GOVERNO ?(?:D[OE])? ?)?(?:ESTADO DE ?)?(?:RORA[I\]]MA )?(?:Casa Civil do Estado de Roraima )?{LEMA_RR}|"
          r"(?=[^\n]*(?:Boa Vista|CEP|Telefax))(?:GABINETE DO GOVERNADOR |GOVERNO DO ESTADO DE RORAIMA |ESTADO DE RORAIMA |- )*"
          r"(?:Pal[áa]cio (?:Senador ?)?(?:H[ée]lio ?Campos|Ant[ôo]nio[^\n-]{0,20}Martins) ?-? ?)?Pra[çc]a do Centro ?C\S{3,6}[^\n]{0,260}|"
          r"Boa Vista - Roraima - Brasil - ALE na Internet: www\.al\.rr\.leg\.br)",
}
# estes só saem antes da epígrafe, porque no meio do ato podem ser do texto
TIMBRE = {
    "AL": r"\**(?:E )?ESTADO DE ALAGOAS\**|\**GABINETE DO GOVERNADOR\**|\**ASSEMBL[EÉ]IA LEGISLATIVA(?: ESTADUAL)?\**",
    "AM": r"PODER LEGISLATIVO|ASSEMBL[EÉ]IA LEGISLATIVA(?: DO ESTADO DO AMAZONAS)?|Poder Legislativo Assembl[eé]ia Legislativa do Estado do Amazonas",
    "PI": r"ESTADO DO PIAU[ÍI](?: ASSEMBL[EÉ]IA LEGISLATIVA)?|ASSEMBL[EÉ]IA LEGISLATIVA",
    "RO": r"(?:GOVERNO DO )?ESTADO DE ROND[ÔO]NIA(?: ASSEMBL[EÉ]IA LEGISLATIVA)?|ASSEMBL[EÉ]IA LEGISLATIVA|Assembl[eé]ia Legislativa do Estado de Rond[ôo]nia\.?",
    "RR": rf"(?i:(?:GOVERNO D[OE] )?(?:ESTADO DE )?RORAIMA(?: Casa Civil do Estado de Roraima)?(?: {LEMA_RR})?|"
          rf"(?:RORAIMA )?ASSEMBL[EÉ]IA LEGISLATIVA(?: DO ESTADO DE RORAIMA)?(?: {LEMA_RR})?|A For[çc]a do Povo|GABINETE DO GOVERNADOR|-)",
}
EPIGRAFE = re.compile(r"\W*(?:Texto (?:compilado|original) )?(?:LEI|DECRETO|EMENDA|RESOLU[ÇC][ÃA]O|ATO|CONSTITUI[ÇC][ÃA]O)\b", re.I)
DIARIO_RO = re.compile(r"Di[áa]rio Oficial do Estado de Rond[ôo]nia n[º°] ?[\d.]+ Disponibiliza[çc][ãa]o: \d\d/\d\d/\d{4} Publica[çc][ãa]o: \d\d/\d\d/\d{4}")


def _continua(anterior, bloco):
    """A frase que a folha cortou: a de cima não fechou e a de baixo começa em minúscula."""
    ultima = anterior.rsplit("\n", 1)[-1]
    return bool(re.search(r"[^\W\d_]{2}-?$|[\w%°ºª)],$", ultima) and re.match(r"[a-zà-ú]+[\s,]|[a-zà-ú]{4,}[.;:]", bloco) and not re.match(r"[#|<>`]", ultima))


def _sem_marcas(corpo):
    """Tira as marcas deixadas no lugar do rodapé. O parágrafo que era só rodapé some, e a frase que a folha cortou volta a ser uma só."""
    saida, cortou = [], False
    for bloco in corpo.split("\n\n"):
        cortou = cortou or bloco.lstrip().startswith(MARCA)
        corta = bloco.rstrip().endswith(MARCA)
        if MARCA in bloco:
            linhas = [(linha, re.sub(rf" *{MARCA} *", " ", linha).strip() if MARCA in linha else linha) for linha in bloco.split("\n")]
            bloco = "\n".join(nova for velha, nova in linhas if nova or MARCA not in velha)
            if not bloco.strip():
                cortou = True
                continue
        # o endereço que o OCR deixou irreconhecível fica, e a frase não se junta a ele
        if cortou and saida and _continua(saida[-1].rstrip(), bloco) and not ENDERECO.search(saida[-1][-200:]):
            saida[-1] = unir(saida[-1].rstrip(), bloco)
        else:
            saida.append(bloco)
        cortou = corta
    return "\n\n".join(saida)


def _rio_grande(corpo):
    if "```text" in corpo:  # a transcrição que preserva a disposição das linhas diz no aviso que a paginação ficou
        return corpo
    partes, fim, vez = [], 0, 0
    for m in LEGIS.finditer(corpo):
        vez += 1
        inicio, resto = corpo.rfind("\n", 0, m.start()) + 1, corpo[m.end():].split("\n", 1)[0]
        sozinha = not corpo[inicio:m.start()].strip() and not resto.strip()
        # no meio da linha, o número só é o da folha se segue a contagem; senão pode ser do texto
        ate = m.end() if m[1] is None or sozinha or int(m[1]) in (vez, vez + 1) else m.start(1)
        partes += [corpo[fim:m.start()], MARCA]
        fim = ate
    if not partes:
        return corpo
    corpo = _sem_marcas("".join(partes) + corpo[fim:])
    return FIM_DO_DOCUMENTO.sub("", corpo).rstrip("\n") + "\n"


def _mato_grosso(corpo):
    folhas = [tuple(map(int, m.groups())) for m in PAGINA.finditer(corpo)]
    # sem o carimbo, "Página 3 de 12" só é o pé da folha se todas contam até o mesmo total e em ordem
    contadas = len(folhas) > 1 and len({total for _, total in folhas}) == 1 and all(a[0] < b[0] for a, b in zip(folhas, folhas[1:])) and folhas[-1][0] <= folhas[-1][1]
    if not ALMT_FOLHA.search(corpo) and not contadas:
        return corpo
    corpo = ALMT_SOLTO.sub(MARCA, ALMT_FOLHA.sub(MARCA, corpo))
    return _sem_marcas(PAGINA.sub(MARCA, corpo) if contadas else corpo).rstrip("\n") + "\n"


def _bahia(corpo):
    novo = BAHIA_HTML.sub("", BAHIA.sub("", corpo))
    return corpo if novo == corpo else novo.rstrip("\n") + "\n"


def _assembleia(uf, corpo):
    """O texto do PDF da Assembleia sem o timbre, o endereço do pé e o que o SEI acrescenta a cada folha."""
    if "```text" in corpo:
        return corpo
    novo = corpo
    for padrao in (SEI_RORAIMA, *SEI) if uf == "RR" else SEI:
        novo = padrao.sub(MARCA, novo)
    novo = re.sub(rf"(?m)^(?:{FOLHA[uf]})$", MARCA, novo)
    if uf == "AM":
        novo = SEDE_AM_NO_FIM.sub(MARCA, novo)
    if uf == "RO":  # o carimbo do Diário Oficial vem em toda folha; o primeiro diz onde a norma saiu
        vistos = set()
        novo = LEGISON.sub(MARCA, novo)
        novo = DIARIO_RO.sub(lambda m: MARCA if m[0] in vistos else vistos.add(m[0]) or m[0], novo)
    blocos, timbre = novo.split("\n\n"), re.compile(TIMBRE[uf])
    for k, bloco in enumerate(blocos[:9]):
        linha = bloco.strip()
        if not linha.startswith("# ") and EPIGRAFE.match(linha):
            break
        if timbre.fullmatch(linha):
            blocos[k] = MARCA
    novo = "\n\n".join(blocos)
    return corpo if novo == corpo else _sem_marcas(novo).rstrip("\n") + "\n"


POR_UF = {"BA": _bahia, "MT": _mato_grosso, "RS": _rio_grande, **{uf: functools.partial(_assembleia, uf) for uf in FOLHA}}


def limpar(uf, corpo):
    """O corpo da norma sem o rodapé do portal da UF."""
    return POR_UF[uf](corpo) if uf in POR_UF else corpo


def versao_da_almt(texto):
    """O `versao_texto` que o carimbo da Assembleia de Mato Grosso prova, ou None."""
    m = ALMT.search(texto)
    if not m:
        return None
    return f"compilada, atualizada até {m[1]} (PDF gerado pela ALMT)" if m[1] else "original (PDF gerado pela ALMT)"


def arquivo_limpo(texto, carimbo=""):
    """O arquivo .md sem o rodapé do portal, ou None, se não há o que mudar."""
    fim = texto.find("\n---\n", 4)
    uf = re.search(r'(?m)^uf: "?([A-Z]{2})', texto[:fim]) if fim > 0 else None
    if not uf or uf[1] not in POR_UF:
        return None
    cabecalho, corpo = texto[:fim], texto[fim + 5:]
    novo = limpar(uf[1], corpo)
    if uf[1] == "MT" and (versao := versao_da_almt(carimbo or (corpo if ALMT_FOLHA.search(corpo) else ""))):
        cabecalho = cabecalho.replace(f'versao_texto: "{VERSAO_MT}"', f'versao_texto: "{versao}"', 1)
    saida = cabecalho + "\n---\n" + novo
    return None if saida == texto else saida


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--gravar", action="store_true", help="grava; sem isso, só conta")
    ap.add_argument("--versoes", help="JSON {caminho: carimbo da ALMT}")
    args = ap.parse_args(argv)
    versoes = json.loads(Path(args.versoes).read_text(encoding="utf-8")) if args.versoes else {}
    conta, hashes = collections.Counter(), {}
    for caminho in filter(None, map(str.strip, sys.stdin)):
        if "/_" in caminho:  # as pastas de evidência e de índice guardam o que a fonte deu
            continue
        arquivo = Path(caminho)
        texto = arquivo.read_text(encoding="utf-8")
        novo = arquivo_limpo(texto, versoes.get(caminho, ""))
        if novo is None:
            continue
        conta["/".join(caminho.split("/")[:2])] += 1
        if args.gravar:
            hashes[hashlib.sha256(texto.encode()).hexdigest()] = hashlib.sha256(novo.encode()).hexdigest()
            arquivo.write_text(novo, encoding="utf-8")
    print(sum(conta.values()), "normas", dict(conta))
    if args.gravar:
        from juntar_letras import atualizar_integridade
        print(atualizar_integridade(Path("."), hashes), "registros de integralidade atualizados")


if __name__ == "__main__":
    main()
