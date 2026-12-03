import unittest
import hashlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from pdf_texto_fiel import conferir_visuais_pdf, extrair_camada_textual, formatar_camada_textual, validar_inventario_imagens


class CamadaTextualFiel(unittest.TestCase):
    def test_preserva_valores_e_repeticoes(self):
        original = 'Art. 1º Tabela\n  Índice  Valor\n  0       001\n0\n123\nCabeçalho repetido\n\fCabeçalho repetido\n0\n'
        corpo = formatar_camada_textual(original)
        self.assertIn('  0       001\n0\n123\n', corpo)
        self.assertEqual(corpo.count('Cabeçalho repetido'), 2)
        self.assertIn('Página 2 da camada textual', corpo)

    def test_recurso_visual_exige_comprovacao(self):
        registro = 'cabeçalho\n---\n 1 0 image 46 64 index 1 4 image no [inline] 71 71 572B 39%\n'
        with self.assertRaises(ValueError):
            validar_inventario_imagens(registro)
        validar_inventario_imagens(registro, {(46, 64)})
        with self.assertRaises(ValueError):
            validar_inventario_imagens(registro.replace('46 64', '80 90'), {(46, 64)})

    def test_mesmas_dimensoes_hash_desconhecido_retido(self):
        imagem = b'imagem normativa diferente do brasao'
        inventario = b'header\n---\n1 0 image 46 64 index 1 4 image no 1 0 71 71 572B 39%\n'

        def executar(argumentos, **kwargs):
            if argumentos[1] == '-png':
                Path(argumentos[-1] + '-000.png').write_bytes(imagem)
            return SimpleNamespace(returncode=0, stdout=inventario, stderr=b'')

        with patch('pdf_texto_fiel.subprocess.run', side_effect=executar):
            with self.assertRaisesRegex(ValueError, 'hash visual'):
                conferir_visuais_pdf(b'%PDF', {(46, 64)}, {'hash-do-brasao'})
            conferir_visuais_pdf(b'%PDF', {(46, 64)}, {hashlib.sha256(imagem).hexdigest()})

    def extrair(self, saida):
        with patch('pdf_texto_fiel.subprocess.run', return_value=SimpleNamespace(returncode=0, stdout=saida.encode(), stderr=b'')):
            return extrair_camada_textual(b'%PDF')[1]

    def test_fonte_sem_mapa_de_caracteres_retem(self):
        texto = 'Art. 1º Fica aberto ao Orçamento Fiscal do Estado o crédito suplementar de que trata o anexo, no valor de R$ 450.000,00, para o Fundo.\n\f'
        self.assertEqual(self.extrair(texto), texto)
        for trecho in ('$1(;2\x03,', 'valor\x96entre', '\x08', 'P\ufffdgina', 'x \ufffd\ufffd\ufffd\ufffd\ufffd\ufffd y'):
            with self.assertRaisesRegex(ValueError, 'sem mapa de caracteres'):
                self.extrair(texto + trecho)

    def test_pontilhado_do_sumario_vira_pontos(self):
        texto = 'Apresentação do manual de redação oficial, com os padrões de ofícios, memorandos e circulares do Estado.\n'
        self.assertEqual(self.extrair(texto + '1. Redação \x08' + '\ufffd' * 12 + ' 8\n'), texto + '1. Redação ............ 8\n')

    def test_cerca_nao_interrompe_fonte(self):
        self.assertIn('````text\n```\n', formatar_camada_textual('```\n'))


if __name__ == '__main__':
    unittest.main()
