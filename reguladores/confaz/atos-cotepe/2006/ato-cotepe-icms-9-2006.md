---
titulo: "Ato COTEPE/ICMS nº 9, de 14 de março de 2006"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "9"
data: 2006-03-14
ementa: "Dá nova redação ao Anexo II do Ato COTEPE/ICMS nº 25/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 16.03.06."
data_publicacao: "2006-03-16"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2006/ac009_06"
sha256_html_fonte: "cf9328ce06207aa6d00431ec898c9008f1e1b025e9915b85f92919c8ded6f364"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 9, de 14 de março de 2006

ATO COTEPE/ICMS N° 09, DE 14 DE MARÇO DE 2006.

· Publicado no DOU de 16.03.06.

Dá nova redação ao Anexo II do Ato COTEPE/ICMS nº 25/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato informa que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS), na sua 124ª reunião ordinária realizada nos dias 7 a 9 de março de 2006, resolveu

**Art. 1º** O Anexo II do Ato COTEPE/ICMS 25/04 , de 8 de julho de 2004, passa a vigorar com a seguinte redação:

“ANEXO II

DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE AS CLÁUSULAS SEXAGÉSIMA NONA E CENTÉSIMA QUARTA DO CONVÊNIO ICMS 85/01

1 - ARQUIVO:

1.1 - tipo: texto não delimitado;

1.2 - codificação: ASCII;

1.3 - organização: seqüencial;

1.4 - tamanho do registro: indeterminado, acrescido de CR/LF (Carriage return/Line feed) ao final de cada registro;

2 - FORMATO DOS CAMPOS:

2.1 - Numérico (N): sem sinal, não compactado e suprimido a vírgula e os pontos decimais;

2.2 - Alfanumérico (X): alinhado à esquerda, com as posições não significativas em branco;

3 - PREENCHIMENTO DOS CAMPOS:

3.1 - sem máscaras de edição;

3.2 - tratando-se de informação de data, deve ser expressa no formato ano, mês e dia (AAAAMMDD);

3.3 - numérico: na ausência de informação, os campos deverão ser preenchidos com zeros;

3.4 - alfanumérico: na ausência de informação, os campos deverão ser preenchidos com brancos;

4 - ESTRUTURA DO ARQUIVO ELETRÔNICO:

O arquivo eletrônico compõe-se dos seguintes tipos de registros:

4.1 - tipo F1 - registro destinado à identificação do estabelecimento informante;

4.2 - tipo F2 - registro destinado à identificação dos ECF movimentados.

4.3 - tipo F9 - registro destinado à totalização da quantidade de registros existentes no arquivo.

5 - MONTAGEM DO ARQUIVO ELETRÔNICO:

5.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, classificados na ordem abaixo:

| Tipo de Registro | Nome do Registro | Denominação dos Campos de Classificação | A/D\* |
| --- | --- | --- | --- |
| F1 | Identificação do estabelecimento informante | 1º registro (único) | ------ |
| F2 | Relação dos ECF movimentados | Tipo de registro<br>UF<br>Código de Identificação do ECF<br>Nº de Fabricação | A<br>A<br>A<br>A |
| F9 | Totalização de Registros | Último registro (único) | ------ |

\* A indicação “A/D” significa ascendente/descendente

5.2 - REGISTRO TIPO F1 - IDENTIFICAÇÃO DO ESTABELECIMENTO INFORMANTE:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“F1”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
<tr><td>02</td><td>Tipo de informante</td><td>Código do tipo de informante, conforme tabela abaixo</td><td>01</td><td>03</td><td>03</td><td>N</td></tr>
<tr><td>03</td><td>CNPJ</td><td>CNPJ da empresa informante</td><td>14</td><td>04</td><td>17</td><td>N</td></tr>
<tr><td>04</td><td>Razão Social</td><td>Razão Social da empresa informante</td><td>50</td><td>18</td><td>67</td><td>X</td></tr>
<tr><td>05</td><td>Endereço</td><td>Endereço do estabelecimento informante</td><td>50</td><td>68</td><td>117</td><td>X</td></tr>
<tr><td>06</td><td>UF</td><td>Sigla da Unidade da Federação de domicílio do informante</td><td>02</td><td>118</td><td>119</td><td>X</td></tr>
<tr><td>07</td><td>Mês de referência</td><td>Mês a que se refere as informações prestadas, no formato MM</td><td>02</td><td>120</td><td>121</td><td>N</td></tr>
<tr><td>08</td><td>Ano de referência</td><td>Ano a que se refere as informações prestadas, no formato AAAA</td><td>04</td><td>122</td><td>125</td><td>N</td></tr>
<tr><td>09</td><td>Responsável pelas informações</td><td>Nome da pessoa responsável pelas informações prestadas</td><td>50</td><td>126</td><td>175</td><td>X</td></tr>
<tr><td>10</td><td>Código de identificação da estrutura do arquivo</td><td>Código de identificação da estrutura do arquivo conforme tabela abaixo</td><td>01</td><td>176</td><td>176</td><td>N</td></tr>
</table>

5.2.1 – Observações:

5.2.1.1 – Deve ser criado somente um registro tipo F1 para cada arquivo.

5.2.1.2 – Campo 02: Informar o código do tipo de informante conforme tabela abaixo:

Tabela de Tipos de Informante:

| Código | Tipo de Informante |
| --- | --- |
| 1 | Estabelecimento Fabricante ou Importador de ECF |
| 2 | Empresa Interventora Credenciada |
| 3 | Contribuinte Usuário ou Proprietário de ECF |
| 4 | Estabelecimento Revendedor de ECF (não enquadrado no código 2) |

5.2.1.3 – Campo 10: Informar o código de identificação da estrutura do arquivo, conforme a tabela abaixo:

Tabela de Códigos de Identificação da Estrutura do Arquivo:

| Código | Descrição da Identificação da Estrutura do Arquivo |
| --- | --- |
| 1 | Estrutura conforme Anexo II do Ato COTEPE/ICMS 25/04, na versão original. |
| 2 | Estrutura conforme Anexo II do Ato COTEPE/ICMS 25/04, na versão estabelecida pelo Ato COTEPE/ICMS 09/06 |

5.3 - REGISTRO TIPO F2 - RELAÇÃO DOS ECF MOVIMENTADOS:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“F2”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
<tr><td>02</td><td>Código Nacional de Identificação de Equipamento ECF</td><td>Código de identificação do tipo, marca, modelo e versão do ECF</td><td>06</td><td>03</td><td>08</td><td>X</td></tr>
<tr><td>03</td><td>Número de Fabricação</td><td>Número de série de fabricação do ECF</td><td>20</td><td>09</td><td>28</td><td>X</td></tr>
<tr><td>04</td><td>Número de Série da MFD</td><td>Número de série da Memória de Fita Detalhe</td><td>20</td><td>29</td><td>48</td><td>X</td></tr>
<tr><td>05</td><td>Lacre Externo (1)</td><td>Nº do lacre aplicado (1)</td><td>12</td><td>49</td><td>60</td><td>X</td></tr>
<tr><td>06</td><td>Lacre Externo (2)</td><td>Nº do lacre aplicado (2)</td><td>12</td><td>61</td><td>72</td><td>X</td></tr>
<tr><td>07</td><td>Lacre Externo (3)</td><td>Nº do lacre aplicado (3)</td><td>12</td><td>73</td><td>84</td><td>X</td></tr>
<tr><td>08</td><td>Lacre Externo (4)</td><td>Nº do lacre aplicado (4)</td><td>12</td><td>85</td><td>96</td><td>X</td></tr>
<tr><td>09</td><td>Tipo do Dispositivo de Proteção do SB</td><td>Código do tipo do dispositivo de proteção do Software Básico do ECF, conforme tabela abaixo</td><td>01</td><td>97</td><td>97</td><td>X</td></tr>
<tr><td>10</td><td>Número do Dispositivo de Proteção do SB</td><td>Número do Dispositivo de Proteção do Software Básico do ECF</td><td>07</td><td>98</td><td>104</td><td>X</td></tr>
<tr><td>11</td><td>Lacre da MFD</td><td>Número do lacre da Memória de Fita Detalhe</td><td>07</td><td>105</td><td>111</td><td>X</td></tr>
<tr><td>12</td><td>Razão Social/Nome</td><td>Razão Social/Nome do estabelecimento destinatário/adquirente do ECF</td><td>40</td><td>112</td><td>151</td><td>X</td></tr>
<tr><td>13</td><td>CNPJ/CPF</td><td>CNPJ do estabelecimento destinatário do ECF, se pessoa jurídica, ou CPF do adquirente, se pessoa física</td><td>14</td><td>152</td><td>165</td><td>N</td></tr>
<tr><td>14</td><td>Inscrição Estadual</td><td>Inscrição Estadual do estabelecimento destinatário do ECF</td><td>15</td><td>166</td><td>180</td><td>X</td></tr>
<tr><td>15</td><td>Inscrição Municipal</td><td>Inscrição Municipal do estabelecimento destinatário do ECF</td><td>15</td><td>181</td><td>195</td><td>X</td></tr>
<tr><td>16</td><td>Endereço</td><td>Endereço do estabelecimento destinatário do ECF</td><td>48</td><td>196</td><td>243</td><td>X</td></tr>
<tr><td>17</td><td>UF</td><td>Sigla da Unidade da Federação de domicílio do destinatário do ECF</td><td>02</td><td>244</td><td>245</td><td>X</td></tr>
<tr><td>18</td><td>Nº da NF</td><td>Número da Nota Fiscal que acobertou a operação</td><td>06</td><td>246</td><td>251</td><td>N</td></tr>
<tr><td>19</td><td>Data da NF</td><td>Data de emissão da Nota Fiscal, no formato AAAAMMDD</td><td>08</td><td>252</td><td>259</td><td>X</td></tr>
<tr><td>20</td><td>Finalidade</td><td>Código da finalidade do ECF declarada pelo destinatário, conforme tabela abaixo</td><td>01</td><td>260</td><td>260</td><td>X</td></tr>
<tr><td>21</td><td>Intervenção Técnica</td><td>Código de realização de intervenção técnica, conforme tabela abaixo</td><td>01</td><td>261</td><td>261</td><td>X</td></tr>
</table>

5.3.1 – Observações:

5.3.1.1 – Deve ser criado um registro tipo F2 para cada ECF comercializado, contendo os dados do equipamento e de seu destinatário.

5.3.1.2 – Campo 02: Informar o Código Nacional de Identificação de Equipamento ECF relativo ao tipo, marca, modelo e versão do ECF em conformidade com o código constante em tabela publicada por meio de Despacho do Secretário Executivo do CONFAZ, ou com o código constante no Ato de Registro do ECF.

5.3.1.3 – Campo 04: Informar o número de série da Memória de Fita Detalhe instalada no ECF. Campo de preenchimento obrigatório para ECF com MFD registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.3.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.3.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.4 - Campos 05 a 08: Informar o número dos lacres aplicados no ECF. Campos de preenchimento obrigatório, de acordo com a quantidade de lacres externos previstos no sistema de lacração do ECF, nos seguintes casos:

5.3.1.4.1 – no caso de ECF registrado com base no Convênio ICMS 85/01 ou posterior, sendo o informante fabricante ou importador do ECF.

5.3.1.4.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.5 – Campo 09: Informar o tipo do Dispositivo de Proteção do Software Básico do ECF de acordo com a Tabela de Códigos abaixo. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.5.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.5.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

Tabela de Códigos de Tipo do Dispositivo de Proteção do Software Básico do ECF:

| CÓDIGO | TIPO DO DISPOSITIVO |
| --- | --- |
| 1 | Etiqueta |
| 2 | Lacre |

5.3.1.6 – Campo 10: Informar o número do Dispositivo de Proteção do Software Básico do ECF, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.6.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.6.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.7 - Campo 11 – Informar o número do lacre aplicado no dispositivo da Memória de Fita Detalhe, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório para ECF com MFD que utilize lacre, registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.7.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.7.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.8 – Campo 13: Informar o CNPJ com 14 dígitos sem mascaras de edição ou o CPF com 11 dígitos e 3 brancos sem mascaras de edição alinhado à esquerda.

5.3.1.9 – Campo 18: Informar o número da Nota Fiscal com 6 dígitos. Ex.: “999999”, “099999”, “009999”, “000999”, “000099” ou “000009”.

5.3.1.10 – Campo 20: Informar a finalidade que será dada ao ECF pelo seu adquirente de acordo com a Tabela de Códigos abaixo:

Tabela de Códigos de Finalidade do ECF:

| CÓDIGO | FINALIDADE |
| --- | --- |
| 1 | COMERCIALIZAÇÃO |
| 2 | USO PRÓPRIO |

5.3.1.11 – Campo 21: No caso do informante ser empresa interventora credenciada, informar se houve ou não intervenção técnica no ECF conforme a Tabela de Códigos abaixo, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo:

Tabela de Códigos de Realização de Intervenção Técnica:

| CÓDIGO | INTERVENÇÃO |
| --- | --- |
| 1 | SIM |
| 2 | NÃO |

5.4. REGISTRO TIPO F9 - TOTALIZAÇÃO DO ARQUIVO

<table>
<tr><td>Nº</td><td>Denominação do campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“F9”</td><td>02</td><td>01</td><td>02</td><td>N</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ da empresa informante</td><td>14</td><td>03</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Indicador de movimento</td><td>“SIM” quando houver movimento ou “NÃO” quando não houver movimento</td><td>03</td><td>17</td><td>19</td><td>X</td></tr>
<tr><td>04</td><td>Total de registros tipo F2</td><td>Quantidade de registros tipo F2 informados no arquivo</td><td>06</td><td>20</td><td>25</td><td>N</td></tr>
</table>

5.4.1 – OBSERVAÇÕES:

5.4.1.1 – Deve ser criado um único registro tipo F9 para informar o total de registros tipo F2 constantes do arquivo;

5.4.1.2 – Campo 03: Informar “SIM” quando houver movimento e registros tipo F2 no arquivo e “NÃO” quando não houver movimento e registros tipo F2;

5.4.1.3 – Campo 04: Informar a quantidade de registros tipo F2 constantes no arquivo. Caso não haja registros tipo F2, preencher com zeros.”

6 - ENTREGA:

6.1 - O arquivo eletrônico deverá ser validado pelo programa aplicativo “Validador ECF” disponibilizado pela Secretaria de Estado de Fazenda de Minas Gerais em seu endereço eletrônico na internet e transmitido pelo programa “TED – Transmissor Eletrônico de Documentos” disponibilizado pela Secretaria da Fazenda do Estado do Rio Grande do Sul em seu endereço eletrônico na internet.

6.2 - O Recibo de Entrega será emitido pelo programa transmissor TED – Transmissor Eletrônico de Documentos.

6.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.”.

**Art. 2º** Este Ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de julho de 2006.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
