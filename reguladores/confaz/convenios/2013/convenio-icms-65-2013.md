---
titulo: "Convênio ICMS nº 65, de 26 de julho de 2013"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "65"
data: 2013-07-26
ementa: "Altera o Convênio ICMS 09/09, que estabelece normas relativas ao equipamento Emissor de Cupom Fiscal (ECF) e ao Programa Aplicativo Fiscal - ECF (PAF-ECF) aplicáveis ao fabricante ou importador de ECF, ao contribuinte usuário de ECF, às empresas interventoras e às empresas desenvolvedoras de PAF-ECF."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 30.07.13, pelo Despacho 153/13 ."
data_publicacao: "2013-07-30"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2013/CV065_13"
sha256_html_fonte: "49def4bbbf761ad1686f759ca08443499bd83c71c0a6140ba11280747a987b5e"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 65, de 26 de julho de 2013

CONVÊNIO ICMS 65, DE 26 DE JULHO DE 2013

Publicado no DOU de 30.07.13, pelo Despacho 153/13 .

Altera o Convênio ICMS 09/09, que estabelece normas relativas ao equipamento Emissor de Cupom Fiscal (ECF) e ao Programa Aplicativo Fiscal - ECF (PAF-ECF) aplicáveis ao fabricante ou importador de ECF, ao contribuinte usuário de ECF, às empresas interventoras e às empresas desenvolvedoras de PAF-ECF.

**O Conselho Nacional de Política Fazendária - CONFAZ,** na sua 150ª reunião ordinária, realizada em Natal, RN, no dia 26 de julho de 2013, tendo em vista o disposto no artigo 199 do Código Tributário Nacional (Lei Federal nº 5.172/66), resolve celebrar o seguinte:

CONVÊNIO

**Cláusula primeira** Fica acrescido o § 5º à cláusula trigésima quinta do Convênio ICMS 09/09 , de 3 de abril de 2009, com a seguinte redação:

“§ 5º No procedimento de instalação do PAF-ECF a empresa desenvolvedora deverá configurá-lo com o Perfil de Requisitos, exigido ou aceito pela unidade federada do domicilio do estabelecimento usuário, definido na Especificação de Requisitos (ER-PAF-ECF) estabelecida em Ato COTEPE/ICMS.”

**Cláusula segunda** O Anexo II do Convênio ICMS 09/09 , de 3 de abril de 2009, passa a vigorar com a seguinte redação:

“ANEXO II

DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE O INCISO IV DA CLÁUSULA DÉCIMA PRIMEIRA

ARQUIVO ELETRÔNICO DE SENHAS DE INCIALIZAÇÃO GERADAS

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

4.1 - tipo S1 - registro destinado à identificação do estabelecimento fabricante de ECF informante;

4.2 - tipo S2 - registro destinado à identificação dos equipamentos ECF e respectivo usuário para os quais foram geradas senhas de inicialização

4.3 - tipo S9 - registro destinado à totalização da quantidade de registros existentes no arquivo.

5 - MONTAGEM DO ARQUIVO ELETRÔNICO:

5.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, classificados na ordem abaixo:

| Tipo de Registro | Nome do Registro | Denominação dos Campos de Classificação | A/D\* |
| --- | --- | --- | --- |
| S1 | Identificação do fabricante de ECF informante | 1º registro (único) | ------ |
| S2 | Relação dos Equipamentos ECF para os quais foram geradas Senhas de Inicialização | Tipo de registro<br>Código Nacional de Identificação do ECF<br>Nº de Fabricação | A<br>A<br>A |
| S9 | Totalização de Registros | Último registro (único) | ------ |

\* A indicação “A/D” significa ascendente/descendente

5.2 - REGISTRO TIPO S1 - IDENTIFICAÇÃO DO ESTABELECIMENTO FABRICANTE DE ECF INFORMANTE:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“S1”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ da empresa informante</td><td>14</td><td>03</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Razão Social</td><td>Razão Social da empresa informante</td><td>50</td><td>17</td><td>66</td><td>X</td></tr>
<tr><td>04</td><td>Endereço</td><td>Endereço do estabelecimento informante</td><td>50</td><td>67</td><td>116</td><td>X</td></tr>
<tr><td>05</td><td>UF</td><td>Sigla da Unidade da Federação de domicílio do informante</td><td>02</td><td>117</td><td>118</td><td>X</td></tr>
<tr><td>06</td><td>Mês de referência</td><td>Mês a que se refere as informações prestadas, no formato MM</td><td>02</td><td>119</td><td>120</td><td>N</td></tr>
<tr><td>07</td><td>Ano de referência</td><td>Ano a que se refere as informações prestadas, no formato AAAA</td><td>04</td><td>121</td><td>124</td><td>N</td></tr>
<tr><td>08</td><td>Responsável pelas informações</td><td>Nome da pessoa responsável pelas informações prestadas</td><td>50</td><td>125</td><td>174</td><td>X</td></tr>
<tr><td>09</td><td>Código de identificação da estrutura do arquivo</td><td>Código de identificação da estrutura do arquivo conforme tabela abaixo</td><td>01</td><td>175</td><td>175</td><td>N</td></tr>
</table>

5.2.1 - Observações:

5.2.1.1 - Deve ser criado somente um registro tipo S1 para cada arquivo.

5.2.1.2 - Campo 09: Informar o código de identificação da estrutura do arquivo, conforme a tabela abaixo:

Tabela de Códigos de Identificação da Estrutura do Arquivo:

| Código | Descrição da Identificação da Estrutura do Arquivo |
| --- | --- |
| 1 | Estrutura conforme Anexo II deste Convênio na versão original. |
| ... | ... |

5.3 - REGISTRO TIPO S2 - RELAÇÃO DOS EQUIPAMENTOS PARA OS QUAIS FORAM GERADAS SENHAS DE INICIALIZAÇÃO:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“S2”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
<tr><td>02</td><td>Código Nacional de Identificação de Equipamento ECF</td><td>Código de identificação do tipo, marca, modelo e versão do ECF</td><td>06</td><td>03</td><td>08</td><td>X</td></tr>
<tr><td>03</td><td>Número de Fabricação</td><td>Número de série de fabricação do ECF</td><td>20</td><td>09</td><td>28</td><td>X</td></tr>
<tr><td>04</td><td>CNPJ do estabelecimento usuário</td><td>CNPJ do estabelecimento usuário do ECF para o qual foi gerada a senha de inicialização</td><td>14</td><td>29</td><td>42</td><td>N</td></tr>
<tr><td>05</td><td>IE do estabelecimento usuário</td><td>Inscrição Estadual do estabelecimento usuário do ECF para o qual foi gerada a senha de inicialização</td><td>15</td><td>43</td><td>57</td><td>X</td></tr>
<tr><td>06</td><td>IM do estabelecimento usuário</td><td>Inscrição Municipal do estabelecimento usuário do ECF para o qual foi gerada a senha de inicialização</td><td>15</td><td>58</td><td>72</td><td>X</td></tr>
<tr><td>07</td><td>CNPJ da empresa interventora</td><td>CNPJ da empresa interventora para a qual a senha foi inofrmada</td><td>14</td><td>73</td><td>86</td><td>N</td></tr>
<tr><td>08</td><td>IE da empresa interventora</td><td>Inscrição Estadual da empresa interventora para a qual a senha foi informada</td><td>15</td><td>87</td><td>101</td><td>X</td></tr>
<tr><td>09</td><td>Razão Social/Nome</td><td>Razão Social/Nome da empresa interventora para a qual a senha foi informada</td><td>40</td><td>102</td><td>141</td><td>X</td></tr>
<tr><td>10</td><td>UF do estabelecimento usuário</td><td>Unidade federada onde se localiza o estabelecimento usuário do ECF</td><td>02</td><td>142</td><td>143</td><td>X</td></tr>
</table>

5.3.1 - Observações:

5.3.1.1 - Deve ser criado um registro tipo S2 para cada ECF cuja senha de inicialização tenha sido gerada.

5.3.1.2 - Campo 02: Informar o Código Nacional de Identificação de Equipamento ECF relativo ao tipo, marca, modelo e versão do ECF em conformidade com o código constante em tabela publicada por meio de Despacho do Secretário Executivo do CONFAZ, ou com o código constante no Ato de Registro do ECF.

5.3.1.3 - Campos 04 e 07: Informar o CNPJ com 14 dígitos sem mascaras de edição.

5.4. REGISTRO TIPO S9 - TOTALIZAÇÃO DO ARQUIVO

<table>
<tr><td>Nº</td><td>Denominação do campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“S9”</td><td>02</td><td>01</td><td>02</td><td>N</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ da empresa informante</td><td>14</td><td>03</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Indicador de movimento</td><td>“SIM” quando houver movimento ou “NÃO” quando não houver movimento</td><td>03</td><td>17</td><td>19</td><td>X</td></tr>
<tr><td>04</td><td>Total de registros tipo S2</td><td>Quantidade de registros tipo S2 informados no arquivo</td><td>06</td><td>20</td><td>25</td><td>N</td></tr>
</table>

5.4.1 - OBSERVAÇÕES:

5.4.1.1 - Deve ser criado um único registro tipo S9 para informar o total de registros tipo S2 constantes do arquivo;

5.4.1.2 - Campo 03: Informar “SIM” quando houver senhas geradas no período e registros tipo S2 no arquivo e “NÃO” quando não houver senhas geradas no período e registros tipo S2;

5.4.1.3 - Campo 04: Informar a quantidade de registros tipo S2 constantes no arquivo. Caso não haja registros tipo S2, preencher com zeros.”

6 - ENTREGA:

6.1 - O arquivo eletrônico deverá ser validado pelo programa aplicativo “Validador ECF” disponibilizado pela Secretaria de Estado de Fazenda de Minas Gerais em seu endereço eletrônico na internet e transmitido pelo programa “TED - Transmissor Eletrônico de Documentos” disponibilizado pela Secretaria da Fazenda do Estado do Rio Grande do Sul em seu endereço eletrônico na internet, ou por meio de outro recurso de transmissão definido pela unidade federada.

6.2 - O Recibo de Entrega será emitido pelo programa transmissor TED - Transmissor Eletrônico de Documentos, quando o arquivo for por ele transmitido.

6.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.”

**Cláusula terceira** O Anexo V do Convênio ICMS 09/09 , de 3 de abril de 2009, passa a vigorar com a seguinte redação:

“ANEXO V

DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFEREM INCISO II DA CLÁUSULA DÉCIMA SEGUNDA, A CLÁUSULA VIGÉSIMA QUARTA E A CLÁUSULA TRIGÉSIMA PRIMEIRA

ARQUIVO ELETRÔNICO DE INICIALIZAÇÃO DE ECF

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

4.1 - tipo I1 - registro destinado à identificação do estabelecimento fabricante de ECF ou empresa interventora informante;

4.2 - tipo I2 - registro destinado à identificação dos equipamentos ECF inicializados no período e respectivo usuário;

4.3 - tipo I9 - registro destinado à totalização da quantidade de registros existentes no arquivo.

5 - MONTAGEM DO ARQUIVO ELETRÔNICO:

5.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, classificados na ordem abaixo:

| Tipo de Registro | Nome do Registro | Denominação dos Campos de Classificação | A/D\* |
| --- | --- | --- | --- |
| I1 | Identificação do fabricante ou interventora informante | 1º registro (único) | ------ |
| I2 | Relação dos Equipamentos ECF inicializados | Tipo de registro<br>Código Nacional de Identificação do ECF<br>Nº de Fabricação | A<br>A<br>A |
| I9 | Totalização de Registros | Último registro (único) | ------ |

\* A indicação “A/D” significa ascendente/descendente

5.2 - REGISTRO TIPO I1 - IDENTIFICAÇÃO DO ESTABELECIMENTO FABRICANTE DE ECF OU EMPRESA INTERVENTORA INFORMANTE:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“I1”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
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

5.2.1 - Observações:

5.2.1.1 - Deve ser criado somente um registro tipo I1 para cada arquivo.

5.2.1.2 - Campo 02: Informar o código do tipo de informante conforme tabela abaixo:

Tabela de Tipos de Informante:

| Código | Tipo de Informante |
| --- | --- |
| 1 | Estabelecimento Fabricante de ECF |
| 2 | Empresa Interventora Credenciada |

5.2.1.3 - Campo 10: Informar o código de identificação da estrutura do arquivo, conforme a tabela abaixo:

Tabela de Códigos de Identificação da Estrutura do Arquivo:

| Código | Descrição da Identificação da Estrutura do Arquivo |
| --- | --- |
| 1 | Estrutura conforme Anexo V deste Convênio na versão original. |
| ... | ... |

5.3 - REGISTRO TIPO I2 - RELAÇÃO DOS EQUIPAMENTOS ECF INICIALIZADOS:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“I2”</td><td>02</td><td>01</td><td>02</td><td>X</td></tr>
<tr><td>02</td><td>Código Nacional de Identificação de Equipamento ECF</td><td>Código de identificação do tipo, marca, modelo e versão do ECF</td><td>06</td><td>03</td><td>08</td><td>X</td></tr>
<tr><td>03</td><td>Número de Fabricação</td><td>Número de série de fabricação do ECF</td><td>20</td><td>09</td><td>28</td><td>X</td></tr>
<tr><td>04</td><td>CNPJ do estabelecimento usuário</td><td>CNPJ do estabelecimento usuário do ECF para o qual foi inicializado</td><td>14</td><td>29</td><td>42</td><td>N</td></tr>
<tr><td>05</td><td>IE do estabelecimento usuário</td><td>Inscrição Estadual do estabelecimento usuário do ECF para o qual foi inicializado</td><td>15</td><td>43</td><td>57</td><td>X</td></tr>
<tr><td>06</td><td>IM do estabelecimento usuário</td><td>Inscrição Municipal do estabelecimento usuário do ECF para o qual foi inicializado</td><td>15</td><td>58</td><td>72</td><td>X</td></tr>
<tr><td>07</td><td>Chave Pública da Assinatura Digital de documentos emitidos</td><td>Chave Pública da Assinatura Digital de documentos emitidos pelo ECF inicializado</td><td>256</td><td>73</td><td>328</td><td>X</td></tr>
<tr><td>08</td><td>Chave Pública da Assinatura Digital de Arquivos Eletrônicos</td><td>Chave Pública da Assinatura Digital de arquivos eletrônicos gerados pelo ECF inicializado</td><td>256</td><td>329</td><td>584</td><td>X</td></tr>
<tr><td>09</td><td>UF do estabelecimento usuário</td><td>Unidade federada onde se localiza o estabelecimento usuário do ECF</td><td>02</td><td>585</td><td>586</td><td>X</td></tr>
</table>

5.3.1 - Observações:

5.3.1.1 - Deve ser criado um registro tipo I2 para cada ECF inicializado no período.

5.3.1.2 - Campo 02: Informar o Código Nacional de Identificação de Equipamento ECF relativo ao tipo, marca, modelo e versão do ECF em conformidade com o código constante em tabela publicada por meio de Despacho do Secretário Executivo do CONFAZ, ou com o código constante no Ato de Registro do ECF.

5.3.1.3 - Campo 04: Informar o CNPJ com 14 dígitos sem mascaras de edição.

5.3.1.4 - Campos 07 e 08 (Chave Pública da Assinatura Digital) No caso de ECF sem Módulo Fiscal Blindado, deixar este campo em branco, caso o mesmo não contenha recurso de assinatura digital. No caso de ECF com Módulo Fiscal Blindado este campo deve ser obrigatoriamente informado.

5.4. REGISTRO TIPO I9 - TOTALIZAÇÃO DO ARQUIVO

<table>
<tr><td>Nº</td><td>Denominação do campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“I9”</td><td>02</td><td>01</td><td>02</td><td>N</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ da empresa informante</td><td>14</td><td>03</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Indicador de movimento</td><td>“SIM” quando houver movimento ou “NÃO” quando não houver movimento</td><td>03</td><td>17</td><td>19</td><td>X</td></tr>
<tr><td>04</td><td>Total de registros tipo I2</td><td>Quantidade de registros tipo I2 informados no arquivo</td><td>06</td><td>20</td><td>25</td><td>N</td></tr>
</table>

5.4.1 - OBSERVAÇÕES:

5.4.1.1 - Deve ser criado um único registro tipo I9 para informar o total de registros tipo I2 constantes do arquivo;

5.4.1.2 - Campo 03: Informar “SIM” quando houver senhas geradas no período e registros tipo I2 no arquivo e “NÃO” quando não houver senhas geradas no período e registros tipo I2;

5.4.1.3 - Campo 04: Informar a quantidade de registros tipo I2 constantes no arquivo. Caso não haja registros tipo I2, preencher com zeros.”

6 - ENTREGA:

6.1 - O arquivo eletrônico deverá ser validado pelo programa aplicativo “Validador ECF” disponibilizado pela Secretaria de Estado de Fazenda de Minas Gerais em seu endereço eletrônico na internet e transmitido pelo programa “TED - Transmissor Eletrônico de Documentos” disponibilizado pela Secretaria da Fazenda do Estado do Rio Grande do Sul em seu endereço eletrônico na internet, ou por meio de outro recurso de transmissão definido pela unidade federada.

6.2 - O Recibo de Entrega será emitido pelo programa transmissor TED - Transmissor Eletrônico de Documentos, quando o arquivo for por ele transmitido.

6.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.

**Cláusula quarta** Este convênio entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao da publicação.
