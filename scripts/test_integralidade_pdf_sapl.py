"""Confronto independente conserva números de tabelas e exige margens comprovadas."""
import unittest
from auditar_integralidade_pdf_sapl import confrontar


def bbox(paginas):
    return '<html><doc>'+''.join('<page height="1000">'+''.join('<line yMin="%s" yMax="%s">%s</line>'%(y,y+10,''.join('<word>'+w+'</word>' for w in txt.split())) for y,txt in linhas)+'</page>' for linhas in paginas)+'</doc></html>'


class IntegralidadePDFTest(unittest.TestCase):
    def test_numero_interno_perdido_retem(self):
        layout='1\nArt. 1 Texto\n26\nValor 455,83\f'
        xml=bbox([[(20,'1'),(200,'Art. 1 Texto'),(450,'26'),(470,'Valor 455,83')]])
        d=confrontar(layout,xml,'Art. 1 Texto\nValor 455,83')
        self.assertFalse(d['tokens_em_ordem_identicos'])
        self.assertEqual(d['numeros_sem_prova_de_folio'][0]['linha'],'26')
        self.assertEqual([x['linha'] for x in d['margens_excluidas']],['1'])

    def test_cabecalho_repetido_e_folio_com_coordenadas(self):
        layout='1\nCAMARA MUNICIPAL\nArt. 1 Texto\f2\nCAMARA MUNICIPAL\nArt. 2 Texto\f'
        xml=bbox([[(20,'1'),(40,'CAMARA MUNICIPAL'),(200,'Art. 1 Texto')],[(20,'2'),(40,'CAMARA MUNICIPAL'),(200,'Art. 2 Texto')]])
        d=confrontar(layout,xml,'**Art. 1** Texto\n\n**Art. 2** Texto')
        self.assertTrue(d['tokens_em_ordem_identicos'])
        self.assertFalse(d['numeros_sem_prova_de_folio'])
        self.assertEqual(len(d['margens_excluidas']),4)

    def test_numero_sem_coordenadas_nao_e_confirmado(self):
        d=confrontar('1\nArt. 1 Texto\f',bbox([[(200,'Art. 1 Texto')]]),'Art. 1 Texto')
        self.assertEqual(d['numeros_sem_prova_de_folio'][0]['linha'],'1')


def bbox_xy(paginas,largura=595,altura=842):
    """Páginas com linhas (xMin, yMin, xMax, yMax, texto), como o pdftotext -bbox-layout."""
    linha='<line xMin="%s" yMin="%s" xMax="%s" yMax="%s">%s</line>'
    return '<html><doc>'+''.join('<page width="%s" height="%s">'%(largura,altura)+''.join(linha%(x0,y0,x1,y1,''.join('<word>'+w+'</word>' for w in txt.split())) for x0,y0,x1,y1,txt in linhas)+'</page>' for linhas in paginas)+'</doc></html>'


ASSINADO='Assinado por 1 pessoa: FULANA DE TAL'
VERIFICAR='Para verificar a validade das assinaturas, acesse https://jarinu.1doc.com.br/verificacao/BDDF-3F3B-468E-82E3'
CORPO=[(70,100,500,112,'LEI Nº 10 de 2 de maio de 2023'),(70,130,500,142,'Art. 1º Fica criado o programa.')]


class Carimbo1DocTest(unittest.TestCase):
    def test_carimbo_vertical_na_margem_direita_sai(self):
        xml=bbox_xy([CORPO+[(556,557,563,794,ASSINADO),(567,277,573,794,VERIFICAR)]])
        layout='LEI Nº 10 de 2 de maio de 2023\n'+' '*90+ASSINADO+'\nArt. 1º Fica criado o programa.\n'+' '*90+VERIFICAR+'\f'
        d=confrontar(layout,xml,'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.')
        self.assertTrue(d['tokens_em_ordem_identicos'])
        self.assertEqual({x['criterio'] for x in d['margens_excluidas']},{'carimbo de assinatura 1Doc, na vertical na margem direita'})
        self.assertEqual(len(d['margens_excluidas']),2)

    def test_modelo_do_carimbo_sem_preencher_tambem_sai(self):
        modelo='ASSINADO POR $ASSINANTE$ - $DATAHORAASSINATURA$ - 9H40-G377-5G58-8342'
        xml=bbox_xy([CORPO+[(563,261,570,581,modelo)]])
        d=confrontar('LEI Nº 10 de 2 de maio de 2023\nArt. 1º Fica criado o programa.\n'+modelo+'\f',xml,
                     'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.')
        self.assertTrue(d['tokens_em_ordem_identicos'])

    def test_texto_vertical_que_nao_e_o_do_carimbo_fica(self):
        xml=bbox_xy([CORPO+[(556,557,563,794,'Anexo único da lei')]])
        d=confrontar('LEI Nº 10 de 2 de maio de 2023\nArt. 1º Fica criado o programa.\nAnexo único da lei\f',xml,
                     'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.')
        self.assertFalse(d['tokens_em_ordem_identicos'])
        self.assertFalse(d['margens_excluidas'])

    def test_texto_do_carimbo_no_corpo_fica(self):
        # deitado, no meio da página: não é a faixa vertical da margem
        xml=bbox_xy([CORPO+[(70,160,500,172,ASSINADO)]])
        d=confrontar('LEI Nº 10 de 2 de maio de 2023\nArt. 1º Fica criado o programa.\n'+ASSINADO+'\f',xml,
                     'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.')
        self.assertFalse(d['tokens_em_ordem_identicos'])

    def test_numero_solto_na_faixa_do_carimbo_sai_sem_reter(self):
        xml=bbox_xy([CORPO+[(556,557,563,794,ASSINADO),(558,300,562,306,'2')]])
        d=confrontar('LEI Nº 10 de 2 de maio de 2023\nArt. 1º Fica criado o programa.\n'+ASSINADO+'\n2\f',xml,
                     'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.')
        self.assertTrue(d['tokens_em_ordem_identicos'])
        self.assertFalse(d['numeros_sem_prova_de_folio'])

    def test_mesmo_texto_fora_da_faixa_nao_sai(self):
        xml=bbox_xy([CORPO+[(556,557,563,794,ASSINADO),(70,200,80,212,'2')]])
        d=confrontar('LEI Nº 10 de 2 de maio de 2023\nArt. 1º Fica criado o programa.\n'+ASSINADO+'\n2\f',xml,
                     'LEI Nº 10 de 2 de maio de 2023\n\nArt. 1º Fica criado o programa.\n\n2')
        self.assertEqual(d['numeros_sem_prova_de_folio'][0]['linha'],'2')


class TituloLetraALetraTest(unittest.TestCase):
    def test_timbre_repetido_casa_com_as_coordenadas_letra_a_letra(self):
        timbre=(169,22,519,35,'P R E F E I T U R A M U N I C I P A L')
        xml=bbox_xy([[timbre,(70,130,500,142,'Art. 1º Texto')],[timbre,(70,130,500,142,'Art. 2º Texto')]])
        d=confrontar('PREFEITURA MUNICIPAL\nArt. 1º Texto\fPREFEITURA MUNICIPAL\nArt. 2º Texto\f',xml,'Art. 1º Texto\n\nArt. 2º Texto')
        self.assertTrue(d['tokens_em_ordem_identicos'])
        self.assertEqual([x['criterio'] for x in d['margens_excluidas']],['linha repetida em mais de metade das páginas, situada na margem']*2)


if __name__=='__main__':unittest.main()
