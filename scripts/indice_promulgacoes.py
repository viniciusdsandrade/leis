"""Índice dos decretos federais do acervo que promulgam ou mandam executar atos internacionais.

Os decretos de promulgação de tratados já estão no acervo, em federal/decretos, com o texto do Senado e do Planalto;
este índice os aponta da pasta de tratados, sem copiar nenhum arquivo. Grava tratados/decretos-de-promulgacao.json, uma
entrada por decreto, em ordem de data, com o caminho, o número, a data, a ementa e a regra que o reconheceu.

A regra é a da ementa, que começa pelo verbo de promulgar ou executar ("Promulga a Convenção...", "Manda executar o
Tratado...", "Dispõe sobre a execução do Acordo de Complementação Econômica nº 69...") e:
- nomeia um instrumento (acordo, convenção, tratado, protocolo, ajuste, emenda, ata, estatuto, memorando, troca de notas)
  e traz uma marca internacional (governo, república, reino, organização, internacional, "entre o Brasil e", "firmado
  em"); ou
- tem o instrumento logo depois do verbo ("Promulga o Acordo de Migração Brasil-Espanha", "Promulga a Convenção Única
  sobre Entorpecentes"), sem marca de ato interno (nacional, municipal, estadual, do Exército, da Armada).
Ficam de fora o decreto que promulga lei, código ou regulamento interno ("Promulga o Código Penal", "Manda executar o
regulamento para os foguistas da Armada"). É uma leitura da ementa: o índice não afirma que o tratado está transcrito
no decreto (218 decretos do acervo o trazem só "apenso por cópia", e estão no registro de pendências de integralidade).

    python3 -I scripts/indice_promulgacoes.py            # na raiz de um clone com federal/decretos
"""
import json
import os
import re
import sys
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "tratados", "decretos-de-promulgacao.json")


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


VERBO = re.compile(r"^(?:promulga|manda executar|mandou executar|dispoe sobre a execucao d[oa]s?|executa|da execucao|"
                   r"manda que se execute|faz executar)\b")
INSTRUMENTO = re.compile(r"\b(?:acordos?|convencao|convencoes|convecao|tratados?|protocolos?|convenios?|ajustes?|emendas?|"
                         r"atas?|declaracao|carta|estatutos?|memorandos?|troca de notas|notas reversais|constituicao|pacto|"
                         r"regulamentos?|codigos?|arranjos?|entendimento|compromisso|concordata|modus vivendi)\b")
INTERNACIONAL = re.compile(r"\b(?:governos?|republica|reino|estados unidos|imperio|principado|confederacao|santa se|"
                           r"internaciona(?:l|is)|organizacao|nacoes unidas|onu|oit|oea|unesco|mercosul|aladi|alalc|"
                           r"multilateral|bilateral|paises|estados partes|estados membros|entre o brasil|brasil e|"
                           r"e o brasil|celebrad[oa] entre|assinad[oa]s? em|firmad[oa]s? em|concluid[oa]s? em|"
                           r"adotad[oa]s? em)\b")
TRATADO_NO_COMECO = re.compile(
    r"^(?:promulga|manda executar|dispoe sobre a execucao d[oa]s?)\s+(?:(?:o|a|os|as|um|uma)\s+)?(?:\w+\s+){0,3}?"
    r"(?:acordos?|convencao|convencoes|convecao|tratados?|protocolos?|ajustes?|convenios?|pacto|concordata|memorando|"
    r"troca de notas|ata|declaracao|carta|estatutos?|emendas?)\b")
INTERNO = re.compile(r"\b(?:nacionais|nacional de|municipa(?:l|is)|estadua(?:l|is)|do exercito|da armada|da marinha|"
                     r"federal|do distrito|da uniao|ministerio|reparticao|secretaria)\b")


def regra(ementa):
    """A regra que reconhece a promulgação de ato internacional pela ementa, ou "" quando não é."""
    em = re.sub(r"\s+", " ", sem_acento(ementa).lower()).strip()
    if not VERBO.match(em) or not INSTRUMENTO.search(em):
        return ""
    if INTERNACIONAL.search(em):
        return "instrumento e marca internacional na ementa"
    if TRATADO_NO_COMECO.match(em) and not INTERNO.search(em):
        return "instrumento logo depois do verbo, sem marca de ato interno"
    return ""


def campo(cab, nome):
    m = re.search(rf'^{nome}: (?:"(.*)"|(.*))$', cab, re.M)
    return ((m.group(1) if m.group(1) is not None else m.group(2)) or "").strip() if m else ""


def main():
    base = os.path.join(RAIZ, "federal", "decretos")
    if not os.path.isdir(base):
        sys.exit("federal/decretos não está neste clone (checkout esparso?): rode num clone com a pasta")
    entradas = []
    for ano in sorted(os.listdir(base)):
        pasta = os.path.join(base, ano)
        if not os.path.isdir(pasta) or ano.startswith(("_", ".")):
            continue
        for nome in sorted(os.listdir(pasta)):
            if not nome.endswith(".md"):
                continue
            with open(os.path.join(pasta, nome), encoding="utf-8") as f:
                cab = f.read(8000).split("\n---\n", 1)[0]
            ementa = campo(cab, "ementa").replace('\\"', '"')
            r = regra(ementa)
            if r:
                entradas.append({"path": f"federal/decretos/{ano}/{nome}", "numero": campo(cab, "numero"),
                                 "data": campo(cab, "data"), "ementa": ementa, "regra": r})
    entradas.sort(key=lambda e: (e["data"], e["path"]))
    dados = {"descricao": "Decretos federais do acervo que promulgam ou mandam executar atos internacionais, pela ementa "
                          "(scripts/indice_promulgacoes.py). Os arquivos ficam em federal/decretos; nada é copiado.",
             "total": len(entradas), "decretos": entradas}
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False, indent=1) + "\n")
    por_regra = {}
    for e in entradas:
        por_regra[e["regra"]] = por_regra.get(e["regra"], 0) + 1
    print(f"{len(entradas)} decretos de promulgação em {os.path.relpath(SAIDA, RAIZ)}: {por_regra}")


if __name__ == "__main__":
    main()
