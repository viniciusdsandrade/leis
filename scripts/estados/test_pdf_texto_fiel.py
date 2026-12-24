import unittest
import hashlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from pdf_texto_fiel import (
    conferir_visuais_pdf, estado_das_imagens, extrair_camada_textual, formatar_camada_textual, imagens_alem_de, validar_inventario_imagens,
)


def extrator(inventario, imagens):
    """(substituto do subprocess.run em que o pdfimages extrai a página pedida, lista das páginas pedidas)."""
    pedidas, paginas = [], [linha.split()[0] for linha in inventario.decode().splitlines()[2:]]

    def executar(argumentos, **kwargs):
        if argumentos[1] == '-png':
            pagina = argumentos[argumentos.index('-f') + 1]
            pedidas.append(int(pagina))
            for n, imagem in enumerate(im for im, p in zip(imagens, paginas) if p == pagina):
                Path(f'{argumentos[-1]}-{n:03}.png').write_bytes(imagem)
        return SimpleNamespace(returncode=0, stdout=inventario, stderr=b'')
    return executar, pedidas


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

    def test_imagens_alem_das_conhecidas(self):
        inventario = b'header\n---\n1 0 image 46 64 index 1 4 image no 1 0 71 71 5B 9%\n2 1 image 300 200 rgb 3 8 jpeg no 2 0 71 71 5B 9%\n'

        executar, _ = extrator(inventario, (b'brasao', b'mapa'))
        with patch('pdf_texto_fiel.subprocess.run', side_effect=executar):
            self.assertEqual(imagens_alem_de(b'%PDF', {hashlib.sha256(b'brasao').hexdigest()}), [(2, '300x200')])
        with patch('pdf_texto_fiel.subprocess.run', return_value=SimpleNamespace(returncode=0, stdout=inventario, stderr=b'')):
            with self.assertRaisesRegex(ValueError, 'inconclusivo'):  # nenhuma imagem extraída
                imagens_alem_de(b'%PDF', set())

    def test_imagem_repetida_so_e_lida_uma_vez(self):
        inventario = b'header\n---\n' + b''.join(b'%d %d image 46 64 rgb 3 8 jpeg no %d 0 71 71 5B 9%%\n' % (p, p, 9 if p == 40 else 7) for p in range(1, 60))
        executar, pedidas = extrator(inventario, [b'mapa' if p == 40 else b'brasao' for p in range(1, 60)])
        with patch('pdf_texto_fiel.subprocess.run', side_effect=executar):
            self.assertEqual(imagens_alem_de(b'%PDF', {hashlib.sha256(b'brasao').hexdigest()}), [(40, '46x64')])
        self.assertEqual(pedidas, [1, 40])

    def test_mascara_da_imagem_nao_conta_duas_vezes(self):
        inventario = (b'header\n---\n1 0 image 300 200 rgb 3 8 jpeg no 1 0 71 71 5B 9%\n1 1 smask 300 200 gray 1 8 image no 1 0 71 71 5B 9%\n'
                      b'2 2 image 46 64 rgb 3 8 jpeg no 2 0 71 71 5B 9%\n2 3 smask 46 64 gray 1 8 image no 2 0 71 71 5B 9%\n')

        executar, _ = extrator(inventario, (b'mapa', b'recorte', b'fundo', b'desenho'))
        with patch('pdf_texto_fiel.subprocess.run', side_effect=executar):  # a máscara nova de uma imagem conhecida conta
            self.assertEqual(imagens_alem_de(b'%PDF', {hashlib.sha256(b'fundo').hexdigest()}), [(1, '300x200'), (2, '46x64')])

    def test_estado_das_imagens(self):
        texto = 'x' * 90 + '\f \f'
        self.assertEqual(estado_das_imagens(texto, [(1, '9x9')]), 'conteudo_visual_sem_transcricao')
        self.assertEqual(estado_das_imagens(texto, [(1, '9x9'), (2, '9x9')]), 'pagina_em_imagem_sem_transcricao')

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
