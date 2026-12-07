import unittest

try:
    from auditar_rj_complementar import (complementar, conferir_tachado, dispensar_interface, dispensar_tachado,
                                         IMAGENS_INTERFACE, BASE_ICONE)
    from snapshots.auditar_rj_cache_20261206_003 import EP, EP_DECRETO, PROXIMA_SECAO
    from snapshots import auditar_rj_cache_20261206_002 as snapshot_002
except ModuleNotFoundError as e:
    if e.name != 'markdown_it':
        raise
    complementar = None


@unittest.skipIf(complementar is None, 'requer markdown-it-py==4.0.0')
class RJComplementarTests(unittest.TestCase):
    def test_anexo_proprio_nao_e_comprovado_por_tabela_generica(self):
        field = '<p>Conforme Anexo Único desta Lei.</p><table><tr><td>Assunto</td></tr><tr><td>Valor</td></tr></table>'
        issues, _ = complementar(field, field, field, [])
        self.assertTrue(any('anexo' in s for s in issues))

    def test_objeto_aprovado_sem_nome_nao_e_comprovado_por_tabela(self):
        s = '<p>Fica aprovado o documento de referência.</p><table><tr><td>A</td></tr><tr><td>B</td></tr></table>'
        issues, _ = complementar(s, s, s, [])
        self.assertTrue(any('objeto aprovado' in s for s in issues))

    def test_tabela_preserva_decimal_negativo_percentual_e_ordem(self):
        s = '<table><tr><td>Valor</td><td>Taxa</td></tr><tr><td>-100,50</td><td>0,5%</td></tr></table>'
        self.assertFalse(complementar(s, s, s, [])[0])
        for errado in (s.replace('-100,50', '10050'), s.replace('0,5%', '05')):
            self.assertIn('matrizes multilinhas divergem', complementar(s, s, errado, [])[0])

    def test_identidade_de_imagem_exige_todos_os_atributos(self):
        self.assertFalse(complementar('<p>Texto</p>', '', 'Texto', [IMAGENS_INTERFACE[0]])[0])
        errada = dict(IMAGENS_INTERFACE[0], width='800')
        self.assertTrue(complementar('<p>Texto</p>', '', 'Texto', [errada])[0])

    def test_css_local_oculto_ou_tachado_exige_contexto(self):
        for regra in ('opacity:0.0', 'font-size:0px', 'display:none', 'text-decoration:line-through'):
            issues, _ = complementar('<p>Texto</p>', '<style>.classe {'+regra+'}</style>', 'Texto', [])
            self.assertTrue(any('CSS' in s for s in issues), regra)

    def test_anexo_de_outra_norma_na_citacao_nao_e_mascarado_automaticamente(self):
        # O helper conserva o sinal para revisão. A decisão humana contextual
        # documentada em overlay é que readmite citações, nunca uma máscara.
        s = '<p>O art. 22 da Lei nº 2.657 passa a vigorar: “Anexo Único desta Lei”.</p>'
        issues, _ = complementar(s, s, s, [])
        self.assertTrue(issues)

    LINK = dict(src=BASE_ICONE+'doclink.gif', border='0', alt="Database 'Constituição Estadual', View 'Índice'")
    SECAO = dict(width='16', height='16', src=BASE_ICONE+'collapse.gif', border='0',
                 alt='Hide details for Texto da Lei Complementar   [ Revogado ]')

    def test_icones_do_notes_com_identidade_exata(self):
        campo = '<p>Texto</p><a href="#" data-role="/x"><img src="'+BASE_ICONE+'doclink.gif" border="0" alt="x"></a>'
        self.assertFalse(complementar(campo, '', 'Texto', [self.LINK, self.SECAO])[0])
        for errada in (dict(self.LINK, width='40'), dict(self.LINK, alt=''),
                       dict(self.SECAO, alt='Hide details for Texto da Lei   [ Trabalhando o texto ]')):
            self.assertIn('imagem sem identidade exata de interface comprovada',
                          complementar(campo, '', 'Texto', [errada])[0])

    def test_icone_de_link_fora_de_um_link_exige_revisao(self):
        campo = '<p>Texto <img src="'+BASE_ICONE+'doclink.gif" border="0" alt="x"> solto</p>'
        self.assertIn('ícone de link fora de um link só com ele exige revisão',
                      complementar(campo, '', 'Texto solto', [self.LINK])[0])

    def test_dispensa_do_snapshot_so_com_todas_as_imagens_de_interface(self):
        problema = 'imagem no campo sem representação normativa ou identidade de interface comprovada'
        r = dict(problemas=[problema, 'outro'], evidencias=dict(imagens_nao_comprovadas=[self.LINK, self.SECAO]))
        self.assertEqual(dispensar_interface(r), [self.LINK, self.SECAO])
        self.assertEqual(r['problemas'], ['outro'])
        figura = dict(src='http://alerjln1.alerj.rj.gov.br/contlei.nsf/a/b/TextoL/0.80B4?OpenElement', width='262')
        r = dict(problemas=[problema], evidencias=dict(imagens_nao_comprovadas=[self.LINK, figura]))
        self.assertEqual(dispensar_interface(r), [])
        self.assertEqual(r['problemas'], [problema])

    TACHADO = 'tachado no campo requer separar redação histórica/compilada'
    VISIVEL = 'texto visível CommonMark diverge da fonte'
    CAMPO = '<p>Art. 1º <s>O prazo é de 10 dias.</s> O prazo é de 30 dias.</p>'

    def test_tachado_conferido_tira_so_os_problemas_que_ele_causa(self):
        r = dict(problemas=[self.TACHADO, self.VISIVEL, 'outro'])
        prova = dispensar_tachado(r, self.CAMPO, 'Art. 1º ~~O prazo é de 10 dias.~~ O prazo é de 30 dias.')
        self.assertTrue(prova['valida'])
        self.assertEqual(r['problemas'], ['outro'])

    def test_tachado_de_outro_alcance_perdido_ou_com_texto_oculto_fica_retido(self):
        oculto = self.CAMPO + '<span style="display:none">Art. 2º Oculto.</span>'
        for campo, corpo in ((self.CAMPO, 'Art. 1º ~~O prazo~~ é de 10 dias. O prazo é de 30 dias.'),
                             (self.CAMPO, 'Art. 1º O prazo é de 10 dias. O prazo é de 30 dias.'),
                             (oculto, 'Art. 1º ~~O prazo é de 10 dias.~~ O prazo é de 30 dias. Art. 2º Oculto.')):
            r = dict(problemas=[self.TACHADO, self.VISIVEL])
            self.assertFalse(dispensar_tachado(r, campo, corpo)['valida'], corpo)
            self.assertEqual(r['problemas'], [self.TACHADO, self.VISIVEL])

    def test_par_de_til_que_o_leitor_nao_reconhece_nao_passa(self):
        campo = '<p>Inciso d<s>) Auditoria</s> interna.</p>'
        self.assertFalse(conferir_tachado(campo, 'Inciso d~~) Auditoria~~ interna.')['valida'])
        self.assertTrue(conferir_tachado(campo, 'Inciso d<del>) Auditoria</del> interna.')['valida'])

    def test_sem_tachado_acusado_nada_muda(self):
        r = dict(problemas=[self.VISIVEL])
        self.assertIsNone(dispensar_tachado(r, '<p>Texto</p>', 'Texto'))
        self.assertEqual(r['problemas'], [self.VISIVEL])

    def test_seta_da_secao_do_decreto_e_interface(self):
        secao = dict(self.SECAO, alt='Hide details for Texto do Decreto Estadual   [ Em Vigor ]')
        self.assertFalse(complementar('<p>Texto</p>', '', 'Texto', [secao])[0])
        errada = dict(secao, alt='Hide details for Texto do Decreto Estadual   [ Trabalhando o texto ]')
        self.assertIn('imagem sem identidade exata de interface comprovada', complementar('<p>Texto</p>', '', 'Texto', [errada])[0])

    def test_epigrafe_do_decreto_so_nos_decretos(self):
        pl = ('Decretos Estaduais Decreto nº: 35398 / 2004 Data do Decreto: 10/05/2004 Texto do Decreto Estadual [ Em Vigor ] '
              'DECRETO Nº 35398, DE 10 DE MAIO DE 2004.')
        ep = EP_DECRETO.search(pl)
        self.assertEqual(ep.groups(), ('DECRETO', '35398', '10', 'MAIO', '2004'))
        self.assertIsNone(EP.search(pl))
        self.assertEqual(PROXIMA_SECAO['Decreto'], PROXIMA_SECAO['Lei Complementar'])


    def test_epigrafe_do_decreto_com_erro_de_grafia_da_fonte(self):
        casos = {
            'DECRETOS N.º 24.312 DE 26 DE MAIO DE 1998.': ('DECRETO', '24.312', '26', 'MAIO', '1998'),
            'DECRETO 20.491 DE 08 DE SETEMBRO DE 1994': ('DECRETO', '20.491', '08', 'SETEMBRO', '1994'),
            'DECRETO Nº 26.518;DE 15 DE JUNHO DE 2000': ('DECRETO', '26.518', '15', 'JUNHO', '2000'),
            'DECRETO Nº 65 EM 30 DE ABRIL DE 1975': ('DECRETO', '65', '30', 'ABRIL', '1975'),
            'DECRETO Nº 20.498 08 DE SETEMBRO DE 1994': ('DECRETO', '20.498', '08', 'SETEMBRO', '1994'),
            'DECRETO Nº 32. 978 DE 03 DE ABRIL DE 2003': ('DECRETO', '32. 978', '03', 'ABRIL', '2003'),
            'DECRETO Nº 25 220 DE 23 DE MARÇO DE 1999': ('DECRETO', '25 220', '23', 'MARÇO', '1999'),
            'DECRETO Nº 34.902, 27 DE FEVEREIRO DE 2004': ('DECRETO', '34.902', '27', 'FEVEREIRO', '2004'),
        }
        for texto, grupos in casos.items():
            with self.subTest(texto=texto):
                self.assertEqual(EP_DECRETO.search(texto).groups(), grupos)
                self.assertIsNone(snapshot_002.EP_DECRETO.search(texto))

    def test_epigrafe_tolerante_le_tudo_o_que_a_002_lia(self):
        for texto in ('DECRETO Nº 35398, DE 10 DE MAIO DE 2004.', 'DECRETO Nº 20.462. DE 02 DE SETEMBRO DE 1994',
                      'Decreto n° 22.968, de 21 de fevereiro de 1997'):
            with self.subTest(texto=texto):
                self.assertEqual(EP_DECRETO.search(texto).groups(), snapshot_002.EP_DECRETO.search(texto).groups())
        self.assertEqual(EP.pattern, snapshot_002.EP.pattern)

    def test_decreto_lei_e_ficha_nao_sao_epigrafe_de_decreto(self):
        for texto in ('DECRETO-LEI Nº 215 DE 18 DE JULHO DE 1975',
                      'Decretos Estaduais Decreto nº: 24312/1998 Data do Decreto: 26/05/1998 Texto do Decreto Estadual'):
            with self.subTest(texto=texto):
                self.assertIsNone(EP_DECRETO.search(texto))


if __name__ == '__main__':
    unittest.main()
