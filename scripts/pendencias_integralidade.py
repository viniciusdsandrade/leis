"""Registro explícito de documentos preservados mas ainda sem íntegra validada.

O registro fica em PASTA, um arquivo por pasta do acervo: a pendência do documento federal/decretos/1999/x.md fica em
PASTA/federal/decretos.json, a de estaduais/GO/leis-ordinarias/2020/y.md em PASTA/estaduais/GO.json (os dois primeiros
níveis do caminho). Cada arquivo traz {"data", "criterio", "pendentes": [{path, sha256_md, estado, motivo, evidencia}]},
em JSON com indent=2, sem escapar acentos e com quebra de linha no fim. Até dezembro de 2026 o registro inteiro ficava num
arquivo só (ANTIGO), que chegou a 54 MiB; o GitHub recusa arquivo acima de 100 MiB.
"""
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

PASTA = 'scripts/dados/pendencias-integralidade-publicadas'
ANTIGO = PASTA + '.json'
CRITERIO = ('Textos preservados; integralidade não validada. Pendências não contam para progresso até revisão com fonte '
            'complementar. Estado conservador não afirma ausência definitiva.')
ESFERAS = {'federal', 'estaduais', 'reguladores', 'jurisprudencia', 'tratados', 'municipais'}


def fatia(caminho):
    """Arquivo do registro, relativo à raiz, em que fica a pendência do documento `caminho`."""
    return f'{PASTA}/{"/".join(PurePosixPath(caminho).parts[:-1][:2])}.json'


def formatar(dados):
    return json.dumps(dados, ensure_ascii=False, indent=2) + '\n'


def _do_indice(raiz):
    """{arquivo do registro: conteúdo} no índice do Git, em ordem de nome.

    Um processo lista os arquivos e outro lê todos eles: um `git show` por arquivo carregaria de novo, a cada arquivo, o
    índice inteiro, que no acervo passa de 240 MB."""
    objetos = {}
    listagem = subprocess.check_output(['git', 'ls-files', '-s', '-z', '--', PASTA + '/', ANTIGO], cwd=raiz)
    for linha in listagem.decode().split('\0'):
        if not linha:
            continue
        meta, nome = linha.split('\t', 1)  # "<modo> <objeto> <estágio>\t<arquivo>"
        if nome == ANTIGO:
            raise ValueError(f'{ANTIGO} voltou ao índice: o registro fica em {PASTA}/')
        _, objeto, estagio = meta.split(' ')
        if estagio != '0':
            raise ValueError(f'{nome} está em conflito no índice')
        if nome.endswith('.json'):
            objetos[nome] = objeto
    nomes = sorted(objetos)
    if not nomes:
        return {}
    saida = subprocess.check_output(['git', 'cat-file', '--batch'], cwd=raiz,
                                    input=''.join(objetos[n] + '\n' for n in nomes).encode())
    conteudos, pos = {}, 0
    for nome in nomes:
        # cada objeto vem como "<objeto> blob <tamanho em bytes>\n<conteúdo>\n"
        fim = saida.index(b'\n', pos)
        cabecalho = saida[pos:fim].decode().split(' ')
        if cabecalho[1:2] != ['blob']:
            raise ValueError(f'{nome}: o Git não tem o objeto {objetos[nome]}')
        pos = fim + 1 + int(cabecalho[2])
        conteudos[nome] = saida[fim + 1:pos]
        pos += 1
    return conteudos


def _arquivos(raiz, git_index):
    """{arquivo do registro relativo à raiz: conteúdo}, em ordem de nome, lidos do disco ou do índice do Git."""
    if git_index:
        return _do_indice(raiz)
    base = Path(raiz)
    if (base / ANTIGO).exists():
        raise ValueError(f'{ANTIGO} voltou: o registro fica em {PASTA}/')
    return {n: p.read_bytes() for n, p in sorted((p.relative_to(base).as_posix(), p) for p in (base / PASTA).rglob('*.json'))}


def _conferir(nome, dados, vistos, completo):
    """Confere as entradas do arquivo `nome` e acrescenta os caminhos a `vistos`; `completo` confere também o conteúdo."""
    if not isinstance(dados, dict) or not isinstance(dados.get('pendentes'), list):
        raise ValueError('registro de integralidade sem lista de pendentes: ' + nome)
    for item in dados['pendentes']:
        caminho = item['path']
        p = PurePosixPath(caminho)
        if completo and (p.is_absolute() or '..' in p.parts or p.suffix != '.md' or p.parts[0] not in ESFERAS
                         or any(x.startswith(('_', '.')) for x in p.parts)):
            raise ValueError('caminho inválido no registro de integralidade: ' + caminho)
        if caminho in vistos:
            raise ValueError('pendência duplicada: ' + caminho)
        if completo and (not item.get('motivo') or not item.get('evidencia')):
            raise ValueError('pendência sem motivo ou evidência: ' + caminho)
        if completo and not re.fullmatch('[a-f0-9]{64}', item.get('sha256_md', '')):
            raise ValueError('pendência sem hash do documento auditado: ' + caminho)
        if fatia(caminho) != nome:
            raise ValueError(f'pendência de {caminho} em {nome}, e não em {fatia(caminho)}')
        vistos.add(caminho)


def carregar(raiz, git_index=False):
    """{caminho do documento: entrada} de todo o registro; com git_index, o que está no índice do Git."""
    saida = {}
    for nome, bruto in _arquivos(raiz, git_index).items():
        dados = json.loads(bruto)
        _conferir(nome, dados, set(saida), True)
        saida.update((item['path'], item) for item in dados['pendentes'])
    return saida


def ler(raiz):
    """As entradas do registro no disco, arquivo por arquivo, para quem o refaz com `gravar`."""
    pendentes, vistos = [], set()
    for nome, bruto in _arquivos(raiz, False).items():
        dados = json.loads(bruto)
        if formatar(dados).encode('utf-8') != bruto:
            raise ValueError(f'{nome} não tem a formatação do registro (indent=2, ensure_ascii=False, quebra no fim)')
        _conferir(nome, dados, vistos, False)
        pendentes += dados['pendentes']
    return pendentes


def gravar(raiz, pendentes, data):
    """Grava `pendentes`, o registro inteiro, cada entrada no arquivo da sua pasta e na ordem em que vem na lista.

    Só reescreve o arquivo cujas entradas mudam, e ele guarda a data e o critério; apaga o que fica sem entrada, deixa como
    está o que já estava vazio e cria o que falta com a data `data`."""
    por_arquivo, vistos = {}, set()
    for item in pendentes:
        if item['path'] in vistos:
            raise ValueError('pendência duplicada: ' + item['path'])
        vistos.add(item['path'])
        por_arquivo.setdefault(fatia(item['path']), []).append(item)
    base = Path(raiz)
    existentes = _arquivos(raiz, False)
    for nome, itens in por_arquivo.items():
        if nome in existentes:
            dados = json.loads(existentes[nome])
            if dados['pendentes'] == itens:
                continue
            dados['pendentes'] = itens
        else:
            dados = {'data': str(data), 'criterio': CRITERIO, 'pendentes': itens}
        destino = base / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        provisorio = destino.with_name(destino.name + '.tmp')
        provisorio.write_text(formatar(dados), encoding='utf-8')
        os.replace(provisorio, destino)
    for nome in sorted(existentes.keys() - por_arquivo.keys()):
        if json.loads(existentes[nome])['pendentes']:
            (base / nome).unlink()
