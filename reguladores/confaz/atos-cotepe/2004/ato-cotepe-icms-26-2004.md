---
titulo: "Ato COTEPE/ICMS nº 26, de 8 de junho de 2004"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "26"
data: 2004-06-08
ementa: "Altera o Anexo I do Ato COTEPE 35 / 02, que aprova o Regimento do Sistema Integrado de Informações sobre Operações Interestaduais com Mercadorias e Serviços – SINTEGRA."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "DOU 11.06.04"
data_publicacao: "2004-06-11"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2004/ac026_04"
sha256_html_fonte: "7686b31b103022076e1fed2729376f253d5223990b5bebf6086b0e96cad42a20"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 26, de 8 de junho de 2004

**ATO COTEPE/ICMS Nº 26/04 DE 8 DE JUNHO 2004**

(DOU 11.06.04)

Altera o Anexo I do Ato COTEPE 35 / 02, que aprova o Regimento do Sistema Integrado de Informações sobre Operações Interestaduais com Mercadorias e Serviços – SINTEGRA.

**O Secretário Executivo do CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, torna público que a Comissão Técnica Permanente do ICMS – COTEPE/ICMS, na 117ª reunião ordinária, realizada nos dias 1º a 3 de junho de 2004, em conformidade com o disposto na cláusula terceira do Convênio ICMS 20/00, de 24 de março de 2000 e na cláusula quarta do Convênio ICMS 144/02, de 13 de dezembro de 2002, resolveu:

**Art. 1º** O § 3º do artigo 14 do anexo I do Ato COTEPE 35 / 02 passa a vigorar com a seguinte redação:

“§ 3º As unidades federadas deverão disponibilizar arquivos conforme os leiautes a seguir:

I - referente ao universo de contribuintes existentes em seus cadastros:

| CAMPO | TAMANHO | TIPO | OBSERVAÇÃO |
| --- | --- | --- | --- |
| CNPJ | 14 | Alfanumérico |  |
| INSCRIÇÃO ESTADUAL | 14 | Alfanumérico |  |
| UF | 2 | Alfabético |  |
| REGIÃO FISCAL | 10 | Alfanumérico |  |
| REGIME DE APURAÇÃO | 1 | Numérico | 0 = Documento fiscal emitido por esta inscrição não gera crédito ao destinatário<br>1 = Gera crédito |
| CNAE FISCAL | 8 | Numérico |  |
| DATA INÍCIO ATIVIDADE | 8 | Data | Padrão aaaammdd |
| DATA FIM DE HABILITAÇÃO | 8 | Data | Padrão aaaammdd; deve ser preenchido com zeros quando estiver em atividade (habilitado) |
| DATA INÍCIO DE CONTROLE | 8 | Data | Padrão aaaammdd; deve ser preenchido com zeros quando não estiver obrigado à entrega dos arquivos digitais Sintegra |
| DATA FIM DE CONTROLE | 8 | Data | Padrão aaaammdd; a data final deve ser informada somente se o contribuinte obrigado a entregar arquivos for desobrigado posteriormente. Deve ser preenchida com zeros nas hipóteses do contribuinte nunca ter sido obrigado (data início controle zerada) ou encontrar-se com a obrigação em curso |

**II – referente aos contribuintes** omissos na entrega de seus arquivos magnéticos:

<table>
<tr><td>Nº</td><td>NOME DO CAMPO</td><td>TAMANHO</td><td colspan="2">POSIÇÃO</td><td>FORMATO</td></tr>
<tr><td>01</td><td>UF do Contribuinte</td><td>2</td><td>1</td><td>2</td><td>X</td></tr>
<tr><td>02</td><td>CNPJ do Contribuinte</td><td>14</td><td>3</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>IE do Contribuinte</td><td>14</td><td>17</td><td>30</td><td>X</td></tr>
<tr><td>04</td><td>Nome do Contribuinte</td><td>35</td><td>31</td><td>65</td><td>X</td></tr>
<tr><td>05</td><td>Mês da Omissão</td><td>2</td><td>66</td><td>67</td><td>N</td></tr>
<tr><td>06</td><td>Ano da Omissão</td><td>4</td><td>68</td><td>71</td><td>N</td></tr>
</table>

”.

**Art. 2º** Este Ato entra em vigor na data de sua publicação no Diário Oficial da União.

Brasília, DF, 8 de junho de 2004.

Manuel dos Anjos Marques Teixeira

Secretário Executivo do CONFAZ
