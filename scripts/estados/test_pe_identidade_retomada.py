import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import pe
from pe_identidade import identidade_do_texto


class RetomadaTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.raiz = Path(self.temp.name)
        self.item = dict(id='123', tipo='4', nome='Resolução n° 321', textos=['TEXTOORIGINAL'],
                         publicacao='DOE 03/01/2000', ementa='Institui procedimento.')
        self.html = ('<html><head><meta charset="windows-1252"></head><div id="divTexto">'
                     '<p>RESOLUÇÃO Nº 321, DE 2 DE JANEIRO DE 2000.</p>'
                     '<p>Art. 1º A execução da ação fica instituída.</p></div></html>').encode('utf8')
        def paths(uf, pasta, ano, slug):
            return str(self.raiz/uf/pasta/ano/(slug+'.md')), str(self.raiz/uf/'_fonte'/pasta/ano/(slug+'.html.gz'))
        self.patches = [patch.object(pe,'RAIZ_ESTADUAIS',str(self.raiz)),patch.object(pe,'caminhos',paths),
                        patch.object(pe.rede,'get',return_value=(200,self.html,'text/html; charset=utf-8'))]
        for p in self.patches:p.start()
        self.get = pe.rede.get

    def tearDown(self):
        for p in reversed(self.patches):p.stop()
        self.temp.cleanup()

    def md(self):return self.raiz/'PE/resolucoes/2000/res-321-2000-id123.md'

    def test_indice_sem_ano_usa_so_epigrafe_e_preserva_utf8_real(self):
        self.assertEqual(pe.processar(self.item),('ok',None));t=self.md().read_text()
        self.assertIn('ano: "2000"',t);self.assertIn('execução da ação',t)
        self.assertFalse((self.raiz/'PE/resolucoes/sem-ano').exists())
        self.assertEqual(pe.processar(self.item)[0],'pulado');self.assertEqual(self.get.call_count,1)

    def test_numero_cortado_no_indice_das_portarias(self):
        for texto, numero in (('60 - CT', '60-CT'), ('60-C', '60-C')):
            html = self.html.replace('RESOLUÇÃO Nº 321'.encode(), f'PORTARIA Nº {texto}'.encode())
            with patch.object(pe.rede, 'get', return_value=(200, html, 'text/html; charset=utf-8')), patch.object(pe, 'RAIZ_ESTADUAIS', str(self.raiz / numero)):
                pe._ID_RAIZ = None
                item = dict(self.item, id='9' + numero[-1:].replace('T', '1').replace('C', '2'), tipo='8', nome='Portaria Administrativa da Alepe n° 60-C')
                self.assertEqual(pe.processar(item), ('ok', None))
            nome = self.raiz / 'PE/portarias/2000' / f"port-{numero}-2000-id{item['id']}.md"
            self.assertIn(f'numero: "{numero}"', nome.read_text(encoding='utf-8'))

    def test_ano_da_publicacao_nao_vence_epigrafe(self):
        item=dict(self.item,ano='2001',publicacao='DOE 03/01/2001')
        self.assertEqual(pe.processar(item),('ok',None));t=self.md().read_text()
        self.assertIn('ano_indice: "2001"',t);self.assertIn('data: 2000-01-02',t)

    def test_slug_distinto_mesmo_id_nao_baixa_nem_duplica(self):
        pe.processar(self.item);alias=self.md().with_name('res-outro-slug-id123.md');self.md().rename(alias);pe._ID_RAIZ=None
        status,detail=pe.processar(self.item);self.assertEqual(status,'pulado');self.assertIn(str(alias),detail['paths'])
        self.assertEqual(self.get.call_count,1);self.assertFalse(self.md().exists())

    def test_fonte_divergente_e_tipo_divergente_retidos_sem_abortar(self):
        pe.processar(self.item);p=self.md();p.write_text(p.read_text().replace('id=123&','id=999&'));pe._ID_RAIZ=None
        status,detail=pe.processar(dict(self.item,tipo='8'));self.assertEqual(status,'pulado')
        self.assertTrue(any('fonte' in x for x in detail['divergencias']));self.assertTrue(any('tipo' in x for x in detail['divergencias']))
        self.assertEqual(self.get.call_count,1)

    def test_edicao_e_publicacao_mudadas_sao_diagnostico_sem_novo_download(self):
        pe.processar(self.item)
        status,detail=pe.processar(dict(self.item,textos=['TEXTOORIGINAL','TEXTOATUALIZADO'],publicacao='DOE 04/01/2000'))
        self.assertEqual(status,'pulado');self.assertEqual(self.get.call_count,1)
        self.assertTrue(any('edição' in x for x in detail['divergencias']))
        self.assertTrue(any('publicação' in x for x in detail['divergencias']))

    def test_outro_id_mesma_chave_nao_funde_nem_cria_segunda_norma(self):
        pe.processar(self.item);status,detail=pe.processar(dict(self.item,id='124'))
        self.assertEqual(status,'sem_texto');self.assertIn('ID diferente',detail['motivo']);self.assertEqual(self.get.call_count,2)
        self.assertFalse(self.md().with_name('res-321-2000-id124.md').exists())

    def test_outro_id_outro_numero_e_norma_distinta(self):
        pe.processar(self.item);self.get.return_value=(200,self.html.replace(b'321,',b'322,'),'text/html; charset=utf-8')
        self.assertEqual(pe.processar(dict(self.item,id='124',nome='Resolução n° 322')),('ok',None))
        self.assertEqual(self.get.call_count,2)

    def test_sem_epigrafe_propria_preserva_resposta_sem_md(self):
        self.get.return_value=(200,b'<div id="divTexto">Aviso de indisponibilidade do texto desta norma. Consulte o Diario Oficial.</div>','text/html; charset=utf-8')
        status,detail=pe.processar(self.item);self.assertEqual(status,'sem_texto');self.assertTrue(Path(detail['captura']).exists());self.assertFalse(self.md().exists())

    def test_tipo_citado_e_ano_futuro_nao_definem_identidade(self):
        for body in ['Art. 1º Altera a Resolução Nº321, de2 de janeiro de2000.', 'RESOLUÇÃO Nº321, DE2 DEJANEIRO DE2099.']:
            with self.subTest(body=body),self.assertRaises(ValueError):identidade_do_texto(self.item,body)
        self.assertEqual(identidade_do_texto(dict(self.item,nome='Resolução n° 00321'),'# RESOLUÇÃO Nº321, DE 2 DE JANEIRO DE 2000.')[1],'2000-01-02')

    def test_data_com_o_de_colado_ou_o_negrito_no_meio(self):
        item = dict(self.item, tipo='6', nome='Decreto do Executivo n° 48.988')
        for resto, data in [('DE30DEABRILDE 2020.', '2020-04-30'), ('DE 5.DE OUTUBRODE 2017', '2017-10-05'), ('DE1ºDE JULHO DE 2020', '2020-07-01'),
                            ('DE** 12 **DE SETEMBRO DE 2012.**', '2012-09-12'), ('DE 1**º **DE NOVEMBRO DE 2012.**', '2012-11-01'),
                            ('DE 07, DE OUTUBRO DE 2011.', '2011-10-07')]:
            with self.subTest(resto=resto):
                self.assertEqual(identidade_do_texto(item, f'**DECRETO Nº48.988, {resto}')[1], data)
        for corpo in ['DECRETO Nº 48.988', 'DECRETO Nº 48.988, que altera o Decreto nº 1, DE30DEABRILDE 2020', 'DECRETO Nº 48.988, DE31DEABRILDE 2020']:
            with self.subTest(corpo=corpo), self.assertRaises(ValueError):
                identidade_do_texto(item, corpo)

    def test_numero_errado_so_no_texto_fica_o_da_ficha(self):
        item = dict(self.item, id='10977', tipo='6', nome='Decreto do Executivo n° 41.850')
        self.assertEqual(identidade_do_texto(item, 'DECRETO Nº 41.580, DE 23 DE JUNHO DE 2015.')[:2], ('41850', '2015-06-23'))
        with self.assertRaises(ValueError):
            identidade_do_texto(dict(item, id='1'), 'DECRETO Nº 41.580, DE 23 DE JUNHO DE 2015.')

    def test_fio_de_tabela_sai_e_figura_deixa_marca(self):
        trecho = ('<table><tr><td>Valor<img width=1 height=1 src="a.png"></td><td><img\nborder=0 width=566 height=354 src="b.jpg" alt="a > b"></td></tr></table>'
                  '<img width=228 height=2 src="c.png">')
        novo, quantas = pe.imagens(trecho)
        self.assertEqual((quantas, '<img' in novo, novo.count('[imagem não transcrita]')), (1, False, 1))
        self.assertIn('imagem não transcrita', pe.html_para_md(novo))


class DataDaAssinatura(unittest.TestCase):
    def data(self, nome, tipo, publicacao, corpo):
        return identidade_do_texto(dict(id='1', nome=nome, tipo=tipo, publicacao=publicacao), corpo)[1]

    def test_epigrafe_com_o_numero_e_sem_a_data_usa_a_assinatura(self):
        fim = '\n\nArt. 1º Fica aberto o crédito de 21 de março de 1998.\n\nPalácio do Campo das Princesas, em %s.'
        for nome, epigrafe, assinado, diario, data in (
                ('Decreto do Executivo n° 20.660', '**DECRETO Nº 20.660, DE JUNHO DE 1998.**', '10 de junho de 1998', '11/06/1998', '1998-06-10'),
                ('Decreto do Executivo n° 24.010', 'DECRETO Nº 24.010, DE 01 DE FEVEREIRO DE 002.', '01 de fevereiro de 2002', '02/02/2002', '2002-02-01'),
                ('Decreto do Executivo n° 30.469', 'DECRETO 30.469, DE MAIO DE 2007.', '28 de maio de 2007', '29/05/2007', '2007-05-28'),
                ('Decreto do Executivo n° 29.714', 'DECRETO º 29.714, DE OUTUBRO.', '02 de outubro de 2006', '03/10/2006', '2006-10-02')):
            self.assertEqual(self.data(nome, '6', 'Publicada no DOE ' + diario, epigrafe + fim % assinado), data)
        self.assertEqual(self.data('Resolução da Alepe n° 812', '4', 'Publicada no DOE 04/04/2007',
                                   'Resolução 866\n\nRESOLUÇÃO Nº 812\n\nConcede licença.\n\nSala Torres Galvão, em 03 de abril de 2007.'), '2007-04-03')

    def test_assinatura_longe_do_diario_ou_numero_de_outro_nao_prova(self):
        for epigrafe, assinado in (('DECRETO Nº 20.660, DE JUNHO DE 1998.', '10 de junho de 1997'), ('DECRETO Nº 20.661, DE JUNHO DE 1998.', '10 de junho de 1998')):
            with self.assertRaises(ValueError):
                self.data('Decreto do Executivo n° 20.660', '6', 'Publicada no DOE 11/06/1998', epigrafe + '\n\nRecife, em ' + assinado + '.')


if __name__=='__main__':unittest.main()
