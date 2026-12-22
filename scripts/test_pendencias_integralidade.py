import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from pendencias_integralidade import ANTIGO, CRITERIO, PASTA, carregar, fatia, gravar, ler


def entrada(caminho, motivo='anexo próprio ausente'):
    return {'path': caminho, 'sha256_md': hashlib.sha256(caminho.encode()).hexdigest(), 'motivo': motivo,
            'evidencia': 'fonte oficial e trecho preservados'}


class RegistroTest(unittest.TestCase):
    def test_cada_documento_fica_no_arquivo_da_sua_pasta(self):
        self.assertEqual(fatia('federal/decretos/1945/ato.md'), f'{PASTA}/federal/decretos.json')
        self.assertEqual(fatia('estaduais/GO/leis-ordinarias/2020/lei-1.md'), f'{PASTA}/estaduais/GO.json')
        self.assertEqual(fatia('municipais/SP/sao-paulo/decretos/2026/d.md'), f'{PASTA}/municipais/SP.json')
        self.assertEqual(fatia('federal/a.md'), f'{PASTA}/federal.json')

    def test_index_nao_le_registro_ainda_nao_publicado(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            subprocess.run(['git', 'init', '-q', tmp], check=True)
            item = entrada('federal/decretos/1945/ato.md')
            p = raiz / fatia(item['path'])
            p.parent.mkdir(parents=True)
            p.write_text(json.dumps({'pendentes': [item]}))
            self.assertEqual(carregar(raiz, True), {})
            subprocess.run(['git', 'add', '.'], cwd=raiz, check=True)
            p.write_text(json.dumps({'pendentes': []}))
            self.assertEqual(list(carregar(raiz, True)), [item['path']])
            self.assertEqual(carregar(raiz), {})

    def test_index_le_todos_os_arquivos_e_recusa_conflito(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            git = lambda *a: subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *a], cwd=raiz, check=True,
                                            stdout=subprocess.DEVNULL)
            git('init', '-q')
            go, pr = entrada('estaduais/GO/1/a.md'), entrada('estaduais/PR/1/b.md')
            gravar(raiz, [go, pr], '2026-12-04')
            git('add', '.')
            git('commit', '-q', '-m', 'base')
            # o arquivo do GO sai do disco, e o índice ainda tem os dois; os acentos não deslocam a leitura do segundo
            gravar(raiz, [pr], '2026-12-04')
            self.assertEqual(carregar(raiz, True), {go['path']: go, pr['path']: pr})
            git('checkout', '-q', '--', '.')
            git('checkout', '-q', '-b', 'outro')
            gravar(raiz, [{**go, 'motivo': 'um'}, pr], '2026-12-04')
            git('commit', '-q', '-am', 'um')
            git('checkout', '-q', '-')
            gravar(raiz, [{**go, 'motivo': 'dois'}, pr], '2026-12-04')
            git('commit', '-q', '-am', 'dois')
            mescla = subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'merge', '-q', 'outro'], cwd=raiz,
                                    capture_output=True)
            self.assertNotEqual(mescla.returncode, 0)
            with self.assertRaisesRegex(ValueError, 'estaduais/GO.json está em conflito'):
                carregar(raiz, True)

    def test_recusa_registro_ambiguo_ou_sem_evidencia(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / fatia('federal/a.md')
            p.parent.mkdir(parents=True)
            item = {'path': '../fora.md', 'sha256_md': 'a' * 64, 'motivo': 'pendente', 'evidencia': 'fonte'}
            for entradas in ([item], [{**item, 'path': 'federal/a.md', 'evidencia': ''}],
                             [{**item, 'path': 'federal/a.md'}] * 2, [{**item, 'path': 'federal/b.md', 'sha256_md': 'b'}]):
                p.write_text(json.dumps({'pendentes': entradas}))
                with self.subTest(entradas=entradas), self.assertRaises(ValueError):
                    carregar(Path(tmp))

    def test_recusa_pendencia_fora_do_arquivo_da_sua_pasta(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / fatia('estaduais/GO/2020/a.md')
            p.parent.mkdir(parents=True)
            p.write_text(json.dumps({'pendentes': [entrada('estaduais/PR/2020/b.md')]}, ensure_ascii=False, indent=2) + '\n')
            for ler_registro in (carregar, ler):
                with self.subTest(ler_registro.__name__), self.assertRaisesRegex(ValueError, 'estaduais/PR.json'):
                    ler_registro(Path(tmp))

    def test_recusa_o_registro_num_arquivo_so(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            subprocess.run(['git', 'init', '-q', tmp], check=True)
            (raiz / ANTIGO).parent.mkdir(parents=True)
            (raiz / ANTIGO).write_text(json.dumps({'pendentes': []}))
            with self.assertRaisesRegex(ValueError, 'voltou'):
                carregar(raiz)
            subprocess.run(['git', 'add', ANTIGO], cwd=raiz, check=True)
            (raiz / ANTIGO).unlink()
            self.assertEqual(carregar(raiz), {})
            with self.assertRaisesRegex(ValueError, 'voltou ao índice'):
                carregar(raiz, True)

    def test_gravar_reparte_e_so_reescreve_o_arquivo_que_muda(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            go1, pr1, go2 = entrada('estaduais/GO/1/a.md'), entrada('estaduais/PR/1/a.md'), entrada('estaduais/GO/2/b.md')
            gravar(raiz, [go1, pr1, go2], '2026-12-04')
            go, pr = raiz / fatia(go1['path']), raiz / fatia(pr1['path'])
            self.assertEqual(json.loads(pr.read_text(encoding='utf-8')),
                             {'data': '2026-12-04', 'criterio': CRITERIO, 'pendentes': [pr1]})
            self.assertEqual(ler(raiz), [go1, go2, pr1])
            # refeita uma entrada do GO, o arquivo do PR fica como estava e o do GO guarda a sua data
            os.utime(pr, ns=(0, 0))
            go2b = {**go2, 'motivo': 'outro motivo'}
            gravar(raiz, [go1, go2b, pr1], '2026-12-05')
            self.assertEqual(pr.stat().st_mtime_ns, 0)
            self.assertEqual(json.loads(go.read_text(encoding='utf-8'))['data'], '2026-12-04')
            self.assertEqual(ler(raiz), [go1, go2b, pr1])
            # o arquivo que fica sem entrada sai
            gravar(raiz, [go1, go2b], '2026-12-05')
            self.assertFalse(pr.exists())
            self.assertEqual(carregar(raiz), {go1['path']: go1, go2b['path']: go2b})
            with self.assertRaisesRegex(ValueError, 'duplicada'):
                gravar(raiz, [go1, go1], '2026-12-05')
            vazio = raiz / fatia('estaduais/DF/x/a.md')  # o que já estava vazio fica como está
            vazio.write_text(json.dumps({'data': '2026-12-03', 'pendentes': []}, indent=2) + '\n')
            antes = vazio.read_bytes()
            gravar(raiz, [go1], '2026-12-06')
            self.assertEqual(vazio.read_bytes(), antes)

    def test_ler_recusa_arquivo_fora_da_formatacao(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            gravar(raiz, [entrada('estaduais/GO/1/a.md')], '2026-12-04')
            p = raiz / fatia('estaduais/GO/1/a.md')
            p.write_text(json.dumps(json.loads(p.read_text(encoding='utf-8'))), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'formatação'):
                ler(raiz)


if __name__ == '__main__':
    unittest.main()
