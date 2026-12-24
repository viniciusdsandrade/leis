import gzip
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import mg


class RetomadaMG(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        self.md = self.raiz / 'decreto.md'
        self.original = '---\ntitulo: "Decreto 1"\n---\n# Decreto 1\n\n\n'
        self.md.write_text(self.original)
        self.r = {'Tipo': 'DEC', 'Numero': '1', 'Ano': '2026', 'Complemento': '', 'DataLegislacao': '01/01/2026', 'Ementa': 'Teste', 'Situacao': 'Vigente', 'LinkTextoAtualizado': '', 'LinkTextoOriginal': 'https://dadosabertos.almg.gov.br/api/v2/documento-original'}
        self.patches = [patch.object(mg, 'RAIZ_ESTADUAIS', str(self.raiz)), patch.object(mg, 'caminhos', return_value=(str(self.md), str(self.raiz / 'fonte.html.gz')))]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)
        mg.bloqueado.clear()

    def test_md_vazio_retoma_apos_paragrafo_xml_vazio(self):
        xml = b'<root><conteudo><![CDATA[<p></p>]]></conteudo></root>'
        pagina = b'<html><span class="textNorma"><p>O Governador decreta:</p><p>Art. 1 Fica criado o programa de teste.</p></span></html>'
        with patch.object(mg.rede, 'get', side_effect=[(200, xml, 'application/xml'), (200, pagina, 'text/html')]) as get, patch.object(mg, 'gravar') as gravar:
            self.assertEqual(mg.processar(self.r), ('ok', None))
        self.assertEqual(get.call_count, 2)
        self.assertIn('Art. 1', gravar.call_args.args[4])
        self.assertEqual(dict(gravar.call_args.args[3])['versao_texto'], 'original')
        backup = self.raiz / 'MG/_fonte/auditorias/reparos-vazios/dec-1-2026.md.gz'
        self.assertEqual(gzip.decompress(backup.read_bytes()).decode(), self.original)

    def test_texto_atualizado_nao_e_substituido_pelo_original(self):
        self.r['LinkTextoAtualizado'] = 'https://dadosabertos.almg.gov.br/api/v2/documento-atualizado'
        xml = b'<root><conteudo><![CDATA[<p></p>]]></conteudo></root>'
        with patch.object(mg.rede, 'get', return_value=(200, xml, 'application/xml')) as get, patch.object(mg, 'gravar') as gravar:
            status, _ = mg.processar(self.r)
        self.assertEqual(status, 'sem_texto')
        self.assertEqual(get.call_count, 1)
        gravar.assert_not_called()
        self.assertEqual(self.md.read_text(), self.original)

    def test_corpo_existente_integro_nao_e_sobrescrito(self):
        self.md.write_text(self.original + 'Art. 1 Texto já conferido.')
        with patch.object(mg.rede, 'get') as get:
            self.assertEqual(mg.processar(self.r), ('pulado', None))
        get.assert_not_called()

    def test_a_pagina_do_site_devolve_a_tabela_e_o_risco_que_a_api_perde(self):
        self.md.unlink()
        xml = '<root><conteudo><![CDATA[<p>Art. 1º Fica criado o cargo de teste.</p><p>Art. 2º Revogado.</p>Cargo Padrão Técnico AL-39]]></conteudo></root>'.encode()
        corpo = ('<p>Art. 1º Fica criado o cargo de teste.</p><p><strike>Art. 2º Revogado.</strike></p>'
                 '<table><col><col><tr><td><p> Cargo </p></td><td><p>Padrão</p></td></tr><tr><td>Técnico</td><td>AL-39</td></tr></table>')
        for corpo_do_site, tem in ((corpo, True), (corpo.replace('AL-39', 'AL-40'), False)):
            pagina = f'<html><span class="textNorma">{corpo_do_site}</span></html>'.encode()
            with patch.object(mg.rede, 'get', side_effect=[(200, xml, 'application/xml'), (200, pagina, 'text/html')]), patch.object(mg, 'gravar') as gravar:
                self.assertEqual(mg.processar(self.r), ('ok', None))
            texto, fonte = gravar.call_args.args[4], dict(gravar.call_args.args[3])['fonte']
            self.assertEqual('| Cargo | Padrão |\n| --- | --- |\n| Técnico | AL-39 |' in texto, tem)  # letras diferentes: vale a API
            self.assertEqual(('~~' in texto, 'www.almg.gov.br' in fonte), (tem, tem))
            for arquivo in (self.raiz / 'MG/_indice/documentos').iterdir():
                arquivo.unlink()

    def test_tabela_com_mescla_moldura_e_marcas(self):
        mescla = '<table>  <col>  <tr> <td colspan="2"><p> <strong>TOTAL </strong></p> <p>GERAL</p></td> </tr> <tr><td>a_b</td><td><del>1</del></td></tr></table>'
        self.assertEqual(mg.tabelas_enxutas(mescla), '<table>\n<tr><td colspan="2"><strong>TOTAL</strong><br>GERAL</td></tr>\n<tr><td>a_b</td><td><del>1</del></td></tr>\n</table>')
        self.assertEqual(mg.tabelas_enxutas('<table><tr><td><p>Um</p><p>Dois</p></td></tr></table>'), 'Um\n\nDois')
        self.assertEqual(mg.tabelas_enxutas('<table><tr><td>a_b</td><td><del>x </del>y|z</td></tr></table>'), '| a\\_b | ~~x~~ y\\|z |\n| --- | --- |')


if __name__ == '__main__':
    unittest.main()
