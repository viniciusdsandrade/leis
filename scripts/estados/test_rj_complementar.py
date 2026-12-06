import unittest

try:
    from auditar_rj_complementar import complementar, dispensar_interface, IMAGENS_INTERFACE, BASE_ICONE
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


if __name__ == '__main__':
    unittest.main()
