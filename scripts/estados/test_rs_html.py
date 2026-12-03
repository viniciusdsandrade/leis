import json
import os
import sys
import tempfile
import unittest
import urllib.error
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rs  # noqa: E402
from rs import corpo_html_legis  # noqa: E402


def pagina(corpo):
    return ('<html><div class="form-mais-info"><table><tr><td><img src="logo.png"></td></tr>'
            '<tr><td valign="TOP" colspan="2">RSM: 759</td></tr>'
            '<tr><td VALIGN="TOP" colspan="2">' + corpo + '</td></tr></table></div></html>')


class CampoNormativoRS(unittest.TestCase):
    def test_exclui_controles_preserva_norma_e_anexos(self):
        corpo = '<p>Art. 1º Texto.</p><table><tr><td rowspan="2">Anexo</td><td>1</td></tr></table>'
        self.assertEqual(corpo_html_legis(pagina(corpo)), corpo)
        self.assertNotIn('logo.png', corpo_html_legis(pagina(corpo)))

    def test_imagem_normativa_nao_e_descartada(self):
        corpo = '<p>Art. 1º Texto.</p><img src="anexo-oficial.png">'
        self.assertEqual(corpo_html_legis(pagina(corpo)), corpo)

    def test_fecho_ausente_rejeitado(self):
        incompleto = '<div class="form-mais-info"><table><tr><td valign="TOP" colspan="2">RSM</td></tr><tr><td valign="TOP" colspan="2"><p>Art. 1º Texto.</p>'
        self.assertIsNone(corpo_html_legis(incompleto))

    def test_tabela_sem_fecho_de_celula_nem_de_linha(self):
        corpo = '<p>Art. 1º Texto.</p><table><tr><td>Anexo<td>1<tr><td colspan="2" valign="top">Nota</table><p>Fim.</p>'
        self.assertEqual(corpo_html_legis(pagina(corpo)), corpo)
        sem_fim = pagina(corpo).replace('Fim.</p></td></tr></table>', 'Fim.</p></table><table><tr><td>rodapé</td></tr></table>')
        self.assertIsNone(corpo_html_legis(sem_fim))

    def test_template_desconhecido_rejeitado(self):
        self.assertIsNone(corpo_html_legis('<table><td valign="top" colspan="2">Art. 1º</td></table>'))


def linha(id_, ementa='X'):
    return (f'<input name="Hid_NumeroNorma1" value="{id_}"><input name="Hid_IdNorma1" value="{id_}">'
            f'<td class="TextoMenor2"> 05/03/1990 </td> <td class="TextoMenor2">{ementa}</td>')


def resultados(de, quantos, total):
    return ''.join(linha(i) for i in range(de, de + quantos)) + f'<b>Documentos: {de} a {de + quantos - 1} de {total}</b>'


class IndiceRS(unittest.TestCase):
    def listar(self, paginas):
        pedidos, fila = [], list(paginas)

        def abrir(op, caminho):
            pedidos.append(caminho)
            return fila.pop(0)
        with mock.patch.object(rs, 'pesquisar', lambda tipo: None), mock.patch.object(rs, 'abrir', abrir):
            return rs.listar('20'), pedidos

    def test_retoma_da_pagina_que_falta(self):
        with tempfile.TemporaryDirectory() as pasta, mock.patch.object(rs, 'RAIZ_ESTADUAIS', pasta):
            with self.assertRaises(RuntimeError):  # a segunda página veio sem uma das linhas
                self.listar([resultados(1, 50, 102), resultados(51, 49, 102)])
            itens, pedidos = self.listar([resultados(51, 50, 102), resultados(101, 2, 102)])
            self.assertEqual((len(itens), len(pedidos)), (102, 2))
            self.assertEqual(itens[0], {'id': '1', 'tipo': '20', 'numero': '1', 'data': '05/03/1990', 'ementa': 'X'})

    def test_pagina_se_le_em_windows_1252(self):
        resposta = mock.Mock(read=lambda: 'O DIA 20 – “ZUMBI”'.encode('cp1252'))
        self.assertEqual(rs.abrir(mock.Mock(open=lambda *a, **k: resposta), 'x'), 'O DIA 20 – “ZUMBI”')

    def test_erro_do_servidor_se_repete_e_o_redirecionamento_nao(self):
        def opener(codigo):
            def abrir(*a, **k):
                chamadas.append(codigo)
                raise urllib.error.HTTPError('u', codigo, 'm', {}, None)
            return mock.Mock(open=abrir)
        for codigo, vezes in ((500, 3), (302, 1)):
            chamadas = []
            with mock.patch.object(rs.time, 'sleep'), self.assertRaises(urllib.error.HTTPError):
                rs.abrir(opener(codigo), 'x', tentativas=3)
            self.assertEqual(len(chamadas), vezes)

    def test_endereco_com_espaco_acento_e_ordinal(self):
        self.assertEqual(rs.endereco('https://h/repLegis/arquivos/Lei nº 8.850 retificação.pdf'.encode('cp1252')),
                         'https://h/repLegis/arquivos/Lei%20n%C2%BA%208.850%20retifica%C3%A7%C3%A3o.pdf')
        self.assertEqual(rs.endereco(b'https://h/a%20b.pdf?x=1&amp;y=2'), 'https://h/a%20b.pdf?x=1&y=2')

    def test_novas_deixam_de_fora_so_o_que_a_fonte_nao_tem(self):
        with tempfile.TemporaryDirectory() as pasta:
            arq = os.path.join(pasta, '_falhas.jsonl')
            self.assertEqual(rs.ja_sem_texto(arq), set())
            with open(arq, 'w', encoding='utf-8') as f:
                f.write('{"id": "7", "status": "sem_texto"}\n{"item": "{\'id\': \'8\'}", "status": "erro"}\n')
            self.assertEqual(rs.ja_sem_texto(arq), {'7'})


class Pendencias(unittest.TestCase):
    ITEM = {"id": "9", "tipo": "3", "numero": "7000", "data": "05/03/1990", "ementa": "Dispõe sobre a rede."}

    def processar(self, corpo, item=None):
        gravados = []
        with tempfile.TemporaryDirectory() as pasta, \
                mock.patch.object(rs, "caminhos", lambda *a: (os.path.join(pasta, "a.md"), os.path.join(pasta, "a"))), \
                mock.patch.object(rs.rede, "get", lambda *a, **k: (200, pagina(corpo).encode("cp1252"), "text/html; charset=windows-1252")), \
                mock.patch.object(rs, "gravar", lambda *a: gravados.append(a)), mock.patch.object(rs, "PENDENCIAS", []) as pendencias:
            return rs.processar(item or self.ITEM), gravados, list(pendencias)

    def test_imagem_do_corpo_vira_pendencia(self):
        texto = "<p>DECRETO Nº 7.000, DE 5 DE MARÇO DE 1990.</p><p>Art. 1º Fica aprovado o desenho do símbolo anexo a este Decreto.</p>"
        (estado, _), gravados, pendencias = self.processar(texto + '<img src="simbolo.jpg">')
        self.assertEqual((estado, len(gravados), len(pendencias)), ("ok", 1, 1))
        meta = dict(gravados[0][3])
        self.assertEqual(meta["imagens_nao_transcritas"], '1: <img src="simbolo.jpg">')
        self.assertEqual((pendencias[0]["estado"], pendencias[0]["imagens"]), ("conteudo_visual_sem_transcricao", ['<img src="simbolo.jpg">']))
        (estado, _), gravados, pendencias = self.processar(texto)
        self.assertEqual((estado, "imagens_nao_transcritas" in dict(gravados[0][3]), pendencias), ("ok", False, []))

    def test_pagina_sem_texto(self):
        (estado, falha), gravados, _ = self.processar("<p>&nbsp;NORMA SEM TEXTO</p>")
        self.assertEqual((estado, falha["motivo"], gravados), ("sem_texto", "documento vazio", []))

    def test_reconciliar(self):
        linhas = [{"id": "1", "status": "sem_texto", "motivo": "difere"}, {"id": "2", "status": "sem_texto", "motivo": "documento vazio"},
                  {"item": "{'id': '3', 'tipo': '10'}", "erro": "tempo esgotado", "status": "erro"}, {"item": "{'id': '2'}", "erro": "x", "status": "erro"},
                  {"id": "4", "status": "sem_texto", "motivo": "imagem"}, {"id": "1", "status": "sem_texto", "motivo": "documento vazio"}]
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = os.path.join(pasta, "_falhas.jsonl")
            with open(arquivo, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(x) + "\n" for x in linhas)
            rs.reconciliar(arquivo, {"4"})
            self.assertEqual([(d["id"], d["status"], d.get("motivo") or d.get("erro")) for d in rs.falhas(arquivo)],
                             [("1", "sem_texto", "documento vazio"), ("2", "sem_texto", "documento vazio"), ("3", "erro", "tempo esgotado")])
            self.assertEqual(rs.ja_sem_texto(arquivo, so_vazios=True), {"1", "2"})


class TextoDeOutroAto(unittest.TestCase):
    ATOS = {("decreto", "34229"): [{"id": "2", "tipo": "3", "numero": "34229", "data": "12/03/1992", "ementa": "EXTINGUE ESTABELECIMENTO DE ENSINO."}],
            ("decreto", "47714"): [{"id": "4", "tipo": "3", "numero": "47714", "data": "28/12/2010", "ementa": "DISPÕE SOBRE O REBATE DE SEMENTES."}],
            ("resolucao de mesa", "548"): [{"id": "6", "tipo": "5", "numero": "548", "data": "20/09/2003", "ementa": "LICENÇA AO DEPUTADO PEDRO."}]}

    def ver(self, id_, tipo, numero, data, ementa, corpo):
        return rs.de_outro_ato({"id": id_, "tipo": tipo, "numero": numero, "data": data, "ementa": ementa}, corpo, self.ATOS)

    def test_epigrafe(self):
        self.assertEqual(rs.epigrafe("**DECRETO Nº 43. 784, DE 1º DE MARÇO DE 2005.**\n\nArt. 1º")[:3], ("decreto", "43784", "2005-03-01"))
        self.assertEqual(rs.epigrafe("DECRETO-LEI Nº 1.163, DE 31 DE AGOSTO DE 1946")[:3], ("decreto lei", "1163", "1946-08-31"))
        self.assertEqual(rs.epigrafe("RESOLUÇÃO DE MESA Nº 548/2003.\n")[:3], ("resolucao de mesa", "548", "2003"))
        self.assertEqual(rs.epigrafe("```text\n   ASSEMBLEIA\n   DECRET0 Nº 43.037, DE 22 DE ABRIL DE 2004\n")[:3], ("decreto", "43037", "2004-04-22"))
        self.assertIsNone(rs.epigrafe("Art. 1º - É alterado o Decreto nº 5, de 3 de maio de 1950."))

    def test_texto_de_outro_ato(self):
        corpo = "DECRETO Nº 34.229, DE 12 DE MARÇO DE 1992.\n\nExtingue estabelecimento de ensino."
        self.assertIn("34.229", self.ver("1", "3", "34228", "12/03/1992", "EXTINGUE ESTABELECIMENTO DE ENSINO.", corpo))
        self.assertIn("548", self.ver("5", "5", "549", "25/09/2003", "LICENÇA AO DEPUTADO PAULO.", "RESOLUÇÃO DE MESA Nº 548/2003\nLicença ao Deputado Pedro."))

    def test_texto_de_outro_ano_que_nao_esta_no_indice(self):
        self.assertTrue(self.ver("9", "20", "6688", "05/06/1974", "AUTORIZA A DOAÇÃO DE IMÓVEL EM URUGUAIANA.", "LEI Nº 6.488, DE 20 DE DEZEMBRO DE 1972\nOrça a receita."))

    def test_numero_errado_na_epigrafe_do_proprio_texto(self):
        corpo = "DECRETO Nº 47.714, DE 28 DE DEZEMBRO DE 2010.\n\nHomologa Situação de Emergência em Jaboticaba."
        self.assertIsNone(self.ver("3", "3", "47788", "04/01/2011", "HOMOLOGA SITUAÇÃO DE EMERGÊNCIA EM JABOTICABA.", corpo))
        self.assertIsNone(self.ver("7", "3", "34727", "13/05/1993", "HOMOLOGA EMERGÊNCIA.", "DECRETO Nº 37.727, DE 13 DE MAIO DE 1993\nHomologa emergência."))
        self.assertIsNone(self.ver("55171", "3", "34228", "12/03/1992", "EXTINGUE.", "DECRETO Nº 34.229, DE 12 DE MARÇO DE 1992"))

    def test_o_proprio_ato(self):
        self.assertIsNone(self.ver("2", "3", " 34229", "12/03/1992", "X", "DECRETO Nº 34.229, DE 12 DE MARÇO DE 1992"))


if __name__ == '__main__':
    unittest.main()
