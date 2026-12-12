import unittest

import uso_privado


def desloca(texto):
    """O texto como sai de um PDF com a fonte embutida sem mapa Unicode."""
    return "".join(chr(0xF000 + c.encode("cp1252")[0]) for c in texto)


class UsoPrivadoTest(unittest.TestCase):
    def test_trecho_de_letras(self):
        self.assertEqual(uso_privado.ler(desloca("CRÉDITO ADICIONAL") + " x " + desloca("R$ 1.431,02 – 2ª")),
                         "CRÉDITO ADICIONAL x R$ 1.431,02 – 2ª")

    def test_trecho_de_letras_com_espacos_comuns(self):
        self.assertEqual(uso_privado.ler(" ".join(map(desloca, ("Ano", "Base:", "2019")))), "Ano Base: 2019")

    def test_marcadores_de_lista(self):
        self.assertEqual(uso_privado.ler("\uf0b7\uf020Secretário\n\uf02d Diretor\n\uf0a7 Curso"),
                         "• Secretário\n- Diretor\n▪ Curso")

    def test_marcadores_seguidos_nao_sao_letras(self):
        self.assertEqual(uso_privado.ler("\uf0b7 \uf0d8 \uf0a7 \uf0fc \uf0e8"), "• ➢ ▪ ✓ ➔")

    def test_grau_no_lugar_do_ordinal(self):
        self.assertEqual(uso_privado.ler("Artigo 1\uf0b0 - Fica"), "Artigo 1° - Fica")

    def test_formula(self):
        self.assertEqual(uso_privado.ler("K \uf03d 0V \uf02b 1V \uf0b4 k"), "K = 0V + 1V × k")

    def test_espaco_no_fim_da_linha_sai(self):
        self.assertEqual(uso_privado.ler("autorização. \uf020\nfim  \n"), "autorização.\nfim  \n")

    def test_codigo_desconhecido_fica(self):
        self.assertEqual(uso_privado.ler("AÇAILANDIA \uf0ff \uf0b7"), "AÇAILANDIA \uf0ff •")

    def test_numero_de_glifo_nao_e_lido(self):
        texto = "\uf001\uf002\uf041\uf042\uf043 \uf0b7"
        self.assertEqual(uso_privado.ler(texto), texto)

    def test_codigo_proprio_do_documento(self):
        self.assertEqual(uso_privado.ler("bene\uf001ciada", {0xF001: "fi"}), "beneficiada")

    def test_cerquilha_no_comeco_da_linha_nao_vira_titulo(self):
        self.assertEqual(uso_privado.ler("\uf023 \uf023", {0xF023: "#"}), "\\# #")

    def test_titulo_com_simbolo_continua_titulo(self):
        self.assertEqual(uso_privado.ler("# LEI N\uf0b0 763/2026"), "# LEI N° 763/2026")

    def test_paragrafo_e_marcador(self):
        self.assertEqual(uso_privado.ler("\uf0a7 1º O número"), "§ 1º O número")
        self.assertEqual(uso_privado.ler("\uf0a7 2\uf0b0 O número"), "§ 2° O número")
        self.assertEqual(uso_privado.ler("\uf0a7 10 mudas"), "▪ 10 mudas")
        self.assertEqual(uso_privado.ler("\uf0a7 10 ovos"), "▪ 10 ovos")

    def test_caixas_de_marcar(self):
        self.assertEqual(uso_privado.ler("<p><strong>\x7f </strong>Sim</p><p>\x7f Não</p>"), "<p><strong>☐ </strong>Sim</p><p>☐ Não</p>")
        self.assertEqual(uso_privado.ler("Em período: \x7fPARCIAL\x7fTOTAL"), "Em período: ☐PARCIAL☐TOTAL")

    def test_controle_solto_nao_e_caixa(self):
        for texto in ("JÂNIO\x7f QUADROS", "Odontologia de\x7f Piracicaba. Odontologia de\x7f Piracicaba", "com x \x7f 1.540,800"):
            self.assertEqual(uso_privado.ler(texto), texto)

    def test_fonte_sem_mapa_nao_tem_caixa(self):
        texto = "{|}~\x7f\x80 \x7f \x7f\x8a"
        self.assertEqual(uso_privado.ler(texto), texto)

    def test_texto_comum_fica_igual(self):
        self.assertEqual(uso_privado.ler("# Lei\n\nArt. 1º  \n"), "# Lei\n\nArt. 1º  \n")


if __name__ == "__main__":
    unittest.main()
