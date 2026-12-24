---
titulo: "Ato COTEPE/ICMS nº 10, de 9 de maio de 2003"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "10"
data: 2003-05-09
ementa: "Dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere a alínea “e” do inciso V da cláusula quinta do Convênio ICMS 16/03, de 04.04.03"
revogada: true
situacao_fonte: "Revogado pelo Ato COTEPE/ICMS 17/04, efeitos a partir de 30/03/04."
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 12/05/03"
data_publicacao: "2003-05-12"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2003/ac010_03"
sha256_html_fonte: "80d26d14bf28fbebeb72345e8d8af0598ff91a115f9a507655074b9b2e10ec63"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 10, de 9 de maio de 2003

ATO COTEPE/ICMS N° 10/03, DE 9 DE MAIO DE 2003.

· Publicado no DOU de 12/05/03

· Revogado pelo Ato COTEPE/ICMS 17/04 , efeitos a partir de 30/03/04.

Dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere a alínea “e” do inciso V da cláusula quinta do Convênio ICMS 16/03, de 04.04.03

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONF** AZ, por este ato, informa que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS), na sua 111ª reunião ordinária realizada nos dias 3 a 5 de dezembro de 2002, aprovou as especificações técnicas para geração do arquivo eletrônico a que se refere a alínea “e” do inciso V da cláusula quinta do Convênio ICMS 16/03 , de 04.04.03.

1 - MIDIA:

1.1 - Disco flexível 3 1/2";

1.2 - Face de gravação: dupla;

1.3 - Densidade de gravação: dupla ou alta;

1.4 - Formatação: compatível com o MS-DOS;

2 – REGISTROS:

2.1 – Tipo: texto não delimitado;

2.2 - Tamanho: 126 bytes, acrescidos de CR/LF (Carriage Return/Line feed) ao final de cada registro;

2.3 - Organização: seqüencial;

2.4 - Codificação: ASCII.

3 - FORMATO DOS CAMPOS:

3.1 - Numérico (N): sem sinal, não compactado, alinhado à direita, suprimidos a vírgula e os pontos decimais, com as posições não significativas zeradas;

3.2 - Alfanumérico (X): alinhado à esquerda, com as posições não significativas em branco;

3.3 - Data (D): somente os algarismos da data, no formato (AAAAMMDD);

3.4 - Hora (H): somente os algarismos da hora, no formato (HHMMSS);

4 - PREENCHIMENTOS DOS CAMPOS

4.1 – numérico: na ausência de informação, os campos deverão ser preenchidos com zeros;

4.2 – alfanumérico: na ausência de informação, os campos deverão ser preenchidos com brancos;

4.3 – origem do dado: Memória Fiscal (MF), Memória de Fita-detalhe (MFD), Memória de Trabalho (MT);

5 - ESTRUTURA DO ARQUIVO:

5.1 - O arquivo compõe-se dos seguintes tipos de registros:

5.1.1 - Registro tipo E01 – Identificação do ECF;

5.1.2 - Registro tipo E02 – Identificação do atual contribuinte usuário do ECF;

5.1.3 - Registro tipo E03 – Dados complementares do atual contribuinte usuário do ECF;

5.1.4 - Registro tipo E04 – Identificação dos prestadores de serviço cadastrados no ECF;

5.1.5 - Registro tipo E05 – Relação dos usuários anteriores do ECF;

5.1.6 - Registro tipo E06 – Relação das codificações de GT;

5.1.7 - Registro tipo E07 – Relação dos símbolos da moeda;

5.1.8 - Registro tipo E08 – Relação das alterações de versão do Software Básico do ECF;

5.1.9 - Registro tipo E09 – Relação dos dispositivos de MFD utilizados;

5.1.10 - Registro tipo E10 – Relação de intervenções técnicas;

5.1.11 - Registro tipo E11 – Relação de Fitas-detalhe emitidas;

5.1.12 - Registro tipo E12 – Posição atual dos contadores e totalizadores;

5.1.13 - Registro tipo E13 – Relação de Reduções Z;

5.1.14 - Registro tipo E14 – Detalhe da Redução Z;

5.1.15 - Registro tipo E15 – Cupom Fiscal;

5.1.16 - Registro tipo E16 – Detalhe do Cupom Fiscal;

5.1.17 - Registro tipo E17 – Cancelamento parcial de item no Cupom Fiscal;

5.1.18 - Registro tipo E18 – Descrição dos produtos e serviços no Cupom Fiscal;

6 - MONTAGEM DO ARQUIVO:

6.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, na seqüência indicada e classificados em ordem ascendente de acordo com o campo de classificação abaixo:

| Tipo de Registro | Nome do Registro | Denominação dos Campos de Classificação | Classificação<br>A/D \* |
| --- | --- | --- | --- |
| E01 | Identificação do ECF | 1º registro (único) | ---------- |
| E02 | Identificação do atual contribuinte usuário do ECF | 2º registro (único) | ---------- |
| E03 | Dados complementares do atual contribuinte usuário do ECF | 3º registro (único) | ---------- |
| E04 | Identificação dos prestadores de serviço cadastrados no ECF | Nº de fabricação<br>Modelo<br>Nº do prestador | A<br>A<br>A |
| E05 | Relação dos usuários anteriores do ECF | Nº de fabricação<br>Modelo<br>Nº do usuário | A<br>A<br>A |
| E06 | Relação das codificações de GT | Nº de fabricação<br>Modelo<br>CNPJ<br>Data de gravação<br>Hora de gravação | A<br>A<br>A<br>A<br>A |
| E07 | Relação dos símbolos da moeda | Nº de fabricação<br>Modelo<br>CNPJ<br>Data de gravação<br>Hora de gravação | A<br>A<br>A<br>A<br>A |
| E08 | Relação das alterações de versão do Software Básico do ECF | Nº de fabricação<br>Modelo<br>Versão do SB | A<br>A<br>A |
| E09 | Relação dos dispositivos de MFD utilizados | Nº de fabricação<br>Modelo<br>Nº de série da MFD | A<br>A<br>A |
| E10 | Relação de intervenções técnicas | Nº de fabricação<br>Modelo<br>CRO | A<br>A<br>A |
| E11 | Relação de Fitas-detalhe emitidas | Nº de fabricação<br>Modelo<br>CFD | A<br>A<br>A |
| E12 | Posição atual dos contadores e totalizadores | (registro único) | ---------- |
| E13 | Relação de Reduções Z | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>CRO | A<br>A<br>A<br>A<br>A |
| E14 | Detalhe da Redução Z | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Totalizador | A<br>A<br>A<br>A<br>A |
| E15 | Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF | A<br>A<br>A<br>A |
| E16 | Detalhe do Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF<br>Nº do item | A<br>A<br>A<br>A<br>A |
| E17 | Cancelamento Parcial de Item no Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF<br>Nº do item | A<br>A<br>A<br>A<br>A |
| E18 | Descrição dos Produtos e Serviços no Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem | Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF<br>Nº do item | A<br>A<br>A<br>A<br>A |

\* A indicação “A/D” significa ascendente/descendente

**7 - ESTRUTURA DOS REGISTROS:**

7.1 - REGISTRO TIPO E01 – IDENTIFICAÇÃO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo do registro</td><td>"E01"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Tipo do ECF</td><td>Tipo do ECF</td><td>07</td><td>25</td><td>31</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Marca</td><td>Marca do ECF</td><td>20</td><td>32</td><td>51</td><td>X</td><td>MF</td></tr>
<tr><td>06</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>52</td><td>71</td><td>X</td><td>MF</td></tr>
<tr><td>07</td><td>Versão do SB</td><td>Versão atual do Software Básico do ECF gravada na MF</td><td>10</td><td>72</td><td>81</td><td>X</td><td>MF</td></tr>
<tr><td>08</td><td>Data da gravação do SB</td><td>Data da gravação na MF da versão do SB a que se refere o campo 06</td><td>08</td><td>82</td><td>89</td><td>D</td><td>MF</td></tr>
<tr><td>09</td><td>Hora da gravação do SB</td><td>Hora da gravação na MF da versão do SB a que se refere o campo 06</td><td>06</td><td>90</td><td>95</td><td>H</td><td>MF</td></tr>
<tr><td>10</td><td>Nº Seqüencial do ECF</td><td>Nº de ordem seqüencial do ECF no estabelecimento usuário</td><td>03</td><td>96</td><td>98</td><td>N</td><td>MT</td></tr>
<tr><td>11</td><td>CNPJ do usuário</td><td>CNPJ do estabelecimento usuário do ECF</td><td>14</td><td>99</td><td>112</td><td>N</td><td>MF</td></tr>
<tr><td>12</td><td>Casas decimais da quantidade</td><td>Parâmetro de número de casas decimais da quantidade</td><td>01</td><td>113</td><td>113</td><td>N</td><td>MF</td></tr>
<tr><td>13</td><td>Casas decimais de valor unitário</td><td>Parâmetro de número de casas decimais de valor unitário</td><td>01</td><td>114</td><td>114</td><td>N</td><td>MF</td></tr>
<tr><td>14</td><td>Brancos</td><td>Preencher com brancos</td><td>12</td><td>115</td><td>126</td><td>X</td><td></td></tr>
</table>

7.1.1 – OBSERVAÇÕES:

7.1.1.1 – Deve ser criado somente um registro tipo E01 para cada arquivo;

7.1.1.2 – Campo 11: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.1.1.3 – Campo 12: Informar o parâmetro para o número de casas decimais da quantidade comercializada ou cancelada;

7.1.1.4 – Campo 13: Informar o parâmetro para o número de casas decimais do valor unitário do produto ou serviço.

7.2 - REGISTRO TIPO E02 – IDENTIFICAÇÃO DO ATUAL CONTRIBUINTE USUÁRIO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E02"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do estabelecimento usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Inscrição Estadual</td><td>Inscrição Estadual do estabelecimento usuário</td><td>14</td><td>59</td><td>72</td><td>X</td><td>MF</td></tr>
<tr><td>07</td><td>Data do cadastro</td><td>Data do cadastro do usuário no ECF</td><td>08</td><td>73</td><td>80</td><td>D</td><td>MF</td></tr>
<tr><td>08</td><td>Hora do cadastro</td><td>Hora do cadastro do usuário no ECF</td><td>06</td><td>81</td><td>86</td><td>H</td><td>MF</td></tr>
<tr><td>09</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo ao cadastro do usuário no ECF</td><td>06</td><td>87</td><td>92</td><td>N</td><td>MF</td></tr>
<tr><td>10</td><td>GT (Totalizador Geral)</td><td>Valor acumulado no GT, com duas casas decimais.</td><td>18</td><td>93</td><td>110</td><td>N</td><td>MF</td></tr>
<tr><td>11</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>111</td><td>112</td><td>N</td><td></td></tr>
<tr><td>12</td><td>Brancos</td><td>Preencher com brancos</td><td>14</td><td>113</td><td>126</td><td>X</td><td></td></tr>
</table>

7.2.1 – OBSERVAÇÕES:

7.2.1.1 – Deve ser criado somente um registro tipo E02 para cada arquivo, contendo os dados relativos ao atual estabelecimento usuário do ECF;

7.2.1.2 – Campos 05 e 06: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.2.1.3 – Campo 11: O número do usuário deverá ser iniciado por 01 para o primeiro usuário cadastrado na MF, incrementado de uma unidade para os demais usuários, se for o caso.

7.3 - REGISTRO TIPO E03 – DADOS COMPLEMENTARES DO ATUAL CONTRIBUINTE USUÁRIO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E03"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ do estabelecimento usuário do ECF</td><td>14</td><td>4</td><td>17</td><td>N</td><td>MF</td></tr>
<tr><td>03</td><td>Nome do Contribuinte</td><td>Nome comercial (razão social / denominação) do contribuinte usuário do ECF</td><td>40</td><td>18</td><td>57</td><td>X</td><td>MT</td></tr>
<tr><td>04</td><td>Endereço</td><td>Endereço do estabelecimento usuário do ECF</td><td>69</td><td>58</td><td>126</td><td>X</td><td>MT</td></tr>
</table>

7.3.1 – OBSERVAÇÕES:

7.3.1.1 – Deve ser criado somente um registro tipo E03 para cada arquivo, contendo os dados relativos ao atual estabelecimento usuário do ECF;

7.3.1.2 – Campo 02: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.4 - REGISTRO TIPO E04 – IDENTIFICAÇÃO DOS PRESTADORES DE SERVIÇO CADASTRADOS NO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E04"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do prestador</td><td>Nº de ordem do prestador de serviço</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>Data do cadastro</td><td>Data do cadastro do prestador no ECF</td><td>08</td><td>47</td><td>54</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Hora do cadastro</td><td>Hora do cadastro do prestador no ECF</td><td>06</td><td>55</td><td>60</td><td>H</td><td>MF</td></tr>
<tr><td>08</td><td>CNPJ</td><td>CNPJ do prestador de serviço</td><td>14</td><td>61</td><td>74</td><td>N</td><td>MF</td></tr>
<tr><td>09</td><td>Inscrição Estadual</td><td>Inscrição Estadual do prestador de serviço</td><td>14</td><td>75</td><td>88</td><td>X</td><td>MF</td></tr>
<tr><td>10</td><td>Somatório de Venda Bruta Diária</td><td>Soma dos valores gravados na MF a título de Venda Bruta Diária referentes ao respectivo prestador de serviço de transporte, com duas casas decimais.</td><td>18</td><td>89</td><td>106</td><td>N</td><td>MF</td></tr>
<tr><td>11</td><td>Brancos</td><td>Preencher com brancos</td><td>20</td><td>107</td><td>126</td><td>X</td><td></td></tr>
</table>

7.4.1 – OBSERVAÇÕES:

7.4.1.1 – Este registro deve ser criado somente no caso de ECF que emita documento fiscal para acobertar a prestação de serviço de transporte de passageiros, homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.4.1.2 – Deve ser criado um registro tipo E04 para cada prestador de serviço de transporte cadastrado no ECF;

7.4.1.3. – Campo 05: O número do prestador deverá ser iniciado por 01 para o primeiro prestador cadastrado na MF, incrementado de uma unidade para os demais prestadores, se for o caso;

7.4.1.4 – Campos 08 e 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.5 - REGISTRO TIPO E05 – RELAÇÃO DOS USUÁRIOS ANTERIORES DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E05"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>Data do cadastro</td><td>Data do cadastro do usuário no ECF</td><td>08</td><td>47</td><td>54</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Hora do cadastro</td><td>Hora do cadastro do usuário no ECF</td><td>06</td><td>55</td><td>60</td><td>H</td><td>MF</td></tr>
<tr><td>08</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>61</td><td>74</td><td>N</td><td>MF</td></tr>
<tr><td>09</td><td>Inscrição Estadual</td><td>Inscrição Estadual do usuário do ECF</td><td>14</td><td>75</td><td>88</td><td>X</td><td>MF</td></tr>
<tr><td>10</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo ao cadastro do usuário no ECF</td><td>06</td><td>89</td><td>94</td><td>N</td><td>MF</td></tr>
<tr><td>11</td><td>GT (Totalizador Geral)</td><td>Valor do GT relativo aos registros realizados pelo respectivo usuário do ECF, com duas casas decimais.</td><td>18</td><td>95</td><td>112</td><td>N</td><td>MF</td></tr>
<tr><td>12</td><td>Brancos</td><td>Preencher com brancos</td><td>14</td><td>113</td><td>126</td><td>X</td><td></td></tr>
</table>

7.5.1 – OBSERVAÇÕES:

7.5.1.1 – Este registro deve ser criado somente no caso de ECF que contenha registro de mais de um usuário no equipamento; 7.5.1.2 – Deve ser criado um registro tipo E05 para cada usuário cadastrado no ECF, observado o subitem anterior;

7.5.1.3 – Campos 08 e 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.6 - REGISTRO TIPO E06 – RELAÇÃO DAS CODIFICAÇÕES DE GT

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E06"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Data de gravação</td><td>Data de gravação da codificação do GT</td><td>08</td><td>59</td><td>66</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Hora de gravação</td><td>Hora de gravação da codificação do GT</td><td>06</td><td>67</td><td>72</td><td>H</td><td>MF</td></tr>
<tr><td>08</td><td>C0</td><td>codificador para o dígito 0 (zero)</td><td>01</td><td>73</td><td>73</td><td>X</td><td>MF</td></tr>
<tr><td>09</td><td>C1</td><td>codificador para o dígito 1 (um)</td><td>01</td><td>74</td><td>74</td><td>X</td><td>MF</td></tr>
<tr><td>10</td><td>C2</td><td>codificador para o dígito 2 (dois)</td><td>01</td><td>75</td><td>75</td><td>X</td><td>MF</td></tr>
<tr><td>11</td><td>C3</td><td>codificador para o dígito 3 (três)</td><td>01</td><td>76</td><td>76</td><td>X</td><td>MF</td></tr>
<tr><td>12</td><td>C4</td><td>codificador para o dígito 4 (quatro)</td><td>01</td><td>77</td><td>77</td><td>X</td><td>MF</td></tr>
<tr><td>13</td><td>C5</td><td>codificador para o dígito 5 (cinco)</td><td>01</td><td>78</td><td>78</td><td>X</td><td>MF</td></tr>
<tr><td>14</td><td>C6</td><td>codificador para o dígito 6 (seis)</td><td>01</td><td>79</td><td>79</td><td>X</td><td>MF</td></tr>
<tr><td>15</td><td>C7</td><td>codificador para o dígito 7 (sete)</td><td>01</td><td>80</td><td>80</td><td>X</td><td>MF</td></tr>
<tr><td>16</td><td>C8</td><td>codificador para o dígito 8 (oito)</td><td>01</td><td>81</td><td>81</td><td>X</td><td>MF</td></tr>
<tr><td>17</td><td>C9</td><td>codificador para o dígito 9 (nove)</td><td>01</td><td>82</td><td>82</td><td>X</td><td>MF</td></tr>
<tr><td>18</td><td>Brancos</td><td>Preencher com brancos</td><td>44</td><td>83</td><td>126</td><td>X</td><td></td></tr>
</table>

7.6.1 – OBSERVAÇÕES:

7.6.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.6.1.2 – Deve ser criado um registro tipo E06 para cada usuário do ECF e para cada codificação de GT utilizada pelo respectivo usuário;

7.6.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.7 - REGISTRO TIPO E07 – RELAÇÃO DOS SÍMBOLOS DA MOEDA

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E07"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Data de gravação</td><td>Data de gravação do símbolo da moeda</td><td>08</td><td>59</td><td>66</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Hora de gravação</td><td>Hora de gravação do símbolo da moeda</td><td>06</td><td>67</td><td>72</td><td>H</td><td>MF</td></tr>
<tr><td>08</td><td>Símbolo da moeda</td><td>Símbolo da moeda impresso nos documentos emitidos pelo ECF</td><td>04</td><td>73</td><td>76</td><td>X</td><td>MF</td></tr>
<tr><td>09</td><td>Brancos</td><td>Preencher com brancos</td><td>50</td><td>77</td><td>126</td><td>X</td><td></td></tr>
</table>

7.7.1 – OBSERVAÇÕES:

7.7.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base no Convênio ICMS 85/01;

7.7.1.2 – Deve ser criado um registro tipo E07 para cada usuário do ECF e para cada símbolo da moeda utilizado pelo respectivo usuário;

7.7.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.8 - REGISTRO TIPO E08 – RELAÇÃO DAS ALTERAÇÕES DE VERSÃO DO SOFTWARE BÁSICO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E08"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Versão do SB</td><td>Identificação da versão do <em>Software</em> Básico, gravada na MF no momento de sua primeira execução.</td><td>10</td><td>45</td><td>54</td><td>X</td><td>MF</td></tr>
<tr><td>06</td><td>Data da gravação</td><td>Data da gravação a que se refere o campo 04</td><td>08</td><td>55</td><td>62</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Brancos</td><td>Preencher com brancos</td><td>64</td><td>63</td><td>126</td><td>X</td><td></td></tr>
</table>

7.8.1 – OBSERVAÇÕES:

7.8.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.8.1.2 – Este registro deve ser criado somente no caso de ECF que contenha registro de mais de uma versão do *Software* Básico instalada no equipamento;

7.8.1.3 – Deve ser criado um registro tipo E08 para cada versão do Software Básico registrada no ECF, observado o subitem anterior.

7.9 - REGISTRO TIPO E09 – RELAÇÃO DOS DISPOSITIVOS DE MFD UTILIZADOS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E09"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CNPJ do usuário</td><td>Número do CNPJ do usuário</td><td>14</td><td>45</td><td>58</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Nº de série da MFD</td><td>Nº de série do dispositivo de armazenamento da Memória de Fita-detalhe utilizado no ECF</td><td>20</td><td>59</td><td>78</td><td>X</td><td>MF</td></tr>
<tr><td>07</td><td>Brancos</td><td>Preencher com brancos</td><td>48</td><td>79</td><td>126</td><td>X</td><td></td></tr>
</table>

7.9.1 – OBSERVAÇÕES:

7.9.1.1 – Este registro deve ser criado somente no caso de ECF dotado de dispositivo de armazenamento da Memória de Fita-detalhe;

7.9.1.2 – Deve ser criado um registro tipo E09 para cada dispositivo utilizado no ECF;

7.9.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.10 - REGISTRO TIPO E10 – RELAÇÃO DE INTERVENÇÕES TÉCNICAS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E10"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo à intervenção técnica respectiva</td><td>06</td><td>45</td><td>50</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Data da gravação</td><td>Data da gravação na MF do CRO a que se refere o campo 04</td><td>08</td><td>51</td><td>58</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>Hora da gravação</td><td>Hora da gravação na MF do CRO a que se refere o campo 04</td><td>06</td><td>59</td><td>64</td><td>H</td><td>MF</td></tr>
<tr><td>08</td><td>Indicador de Perda de Dados da MT</td><td>Informar S ou N, conforme tenha ocorrido ou não, perda de dados gravados na Memória de Trabalho durante a intervenção técnica.</td><td>01</td><td>65</td><td>65</td><td>X</td><td>MF</td></tr>
<tr><td>09</td><td>Brancos</td><td>Preencher com brancos</td><td>61</td><td>66</td><td>126</td><td>X</td><td></td></tr>
</table>

7.10.1 – OBSERVAÇÕES:

7.10.1.1 – Deve ser criado um registro tipo E10 para cada incremento do Contador de Reinício de Operação (CRO);

7.10.1.2 – Campo 08: Deve ser informado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01.

7.11 - REGISTRO TIPO E11 – RELAÇÃO DE FITAS-DETALHE EMITIDAS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E11"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CFD (Contador de Fita Detalhe)</td><td>Valor do CFD relativo à emissão da Fita-detalhe</td><td>06</td><td>45</td><td>50</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>Data da emissão</td><td>Data da emissão da Fita-detalhe</td><td>08</td><td>51</td><td>58</td><td>D</td><td>MF</td></tr>
<tr><td>07</td><td>COO inicial</td><td>Valor do Contador de Ordem de Operação relativo ao primeiro documento impresso na Fita-detalhe</td><td>06</td><td>59</td><td>64</td><td>N</td><td>MF</td></tr>
<tr><td>08</td><td>COO final</td><td>Valor do Contador de Ordem de Operação relativo ao último documento impresso na Fita-detalhe</td><td>06</td><td>65</td><td>70</td><td>N</td><td>MF</td></tr>
<tr><td>09</td><td>CNPJ do usuário</td><td>Número do CNPJ do usuário</td><td>14</td><td>71</td><td>84</td><td>N</td><td>MF</td></tr>
<tr><td>10</td><td>Brancos</td><td>Preencher com brancos</td><td>42</td><td>85</td><td>126</td><td>X</td><td></td></tr>
</table>

7.11.1 – OBSERVAÇÕES:

7.11.1.1 – Este registro deve ser criado somente no caso de ECF dotado de dispositivo de armazenamento da Memória de Fita-detalhe;

7.11.1.2 – Deve ser criado um registro tipo E11 para cada emissão de Fita-detalhe registrada no ECF;

7.11.1.3 – Campo 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.12 - REGISTRO TIPO E12 – POSIÇÃO ATUAL DOS CONTADORES E TOTALIZADORES

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E11"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>CRZ</td><td>Valor acumulado no Contador de Redução Z</td><td>06</td><td>45</td><td>50</td><td>N</td><td>MF</td></tr>
<tr><td>06</td><td>CRO</td><td>Valor acumulado no Contador de Reinício de Operação</td><td>06</td><td>51</td><td>56</td><td>N</td><td>MF</td></tr>
<tr><td>07</td><td>COO</td><td>Valor acumulado no Contador de Ordem de Operação</td><td>06</td><td>57</td><td>62</td><td>N</td><td>MT</td></tr>
<tr><td>08</td><td>GNF</td><td>Valor acumulado no Contador Geral de Operação Não Fiscal</td><td>06</td><td>63</td><td>68</td><td>N</td><td>MT</td></tr>
<tr><td>09</td><td>CCF</td><td>Valor acumulado no Contador de Cupom Fiscal</td><td>06</td><td>69</td><td>74</td><td>N</td><td>MT</td></tr>
<tr><td>10</td><td>CVC</td><td>Valor acumulado no Contador de Nota Fiscal de Venda a Consumidor</td><td>06</td><td>75</td><td>80</td><td>N</td><td>MT</td></tr>
<tr><td>11</td><td>CBP</td><td>Valor acumulado no Contador de Bilhete de Passagem</td><td>06</td><td>81</td><td>86</td><td>N</td><td>MT</td></tr>
<tr><td>12</td><td>GRG</td><td>Valor acumulado no Contador Geral de Relatório Gerencial</td><td>06</td><td>87</td><td>92</td><td>N</td><td>MT</td></tr>
<tr><td>13</td><td>CMV</td><td>Valor acumulado no Contador de Mapa Resumo de Viagem</td><td>06</td><td>93</td><td>98</td><td>N</td><td>MT</td></tr>
<tr><td>14</td><td>CFD</td><td>Valor acumulado no Contador de Fita-detalhe</td><td>06</td><td>99</td><td>104</td><td>N</td><td>MF</td></tr>
<tr><td>15</td><td>GT</td><td>Valor acumulado no Totalizador Geral, com duas casas decimais.</td><td>18</td><td>105</td><td>122</td><td>N</td><td>MF e MT</td></tr>
<tr><td>16</td><td>Brancos</td><td>Preencher com brancos</td><td>04</td><td>123</td><td>126</td><td>X</td><td></td></tr>
</table>

7.12.1 – OBSERVAÇÕES:

7.12.1.1 – Deve ser criado somente um registro tipo E12 para cada arquivo;

7.12.1.2 – Os valores informados devem se referir à sua respectiva posição no momento da geração do arquivo;

7.12.1.3 – No caso de ECF que não registre algum dos contadores relativos aos campos 08 a 14, o campo deverá ser preenchido com zeros.

7.13 - REGISTRO TIPO E13 – RELAÇÃO DE REDUÇÕES Z

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E13"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF relativo à respectiva Redução Z</td><td>03</td><td>45</td><td>47</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>48</td><td>53</td><td>N</td><td>MF</td></tr>
<tr><td>07</td><td>COO</td><td>Nº do Contador de Ordem de Operação relativo à respectiva Redução Z</td><td>06</td><td>54</td><td>59</td><td>N</td><td>MF</td></tr>
<tr><td>08</td><td>CRO</td><td>Nº do Contador de Reinício de Operação relativo à respectiva Redução Z</td><td>06</td><td>60</td><td>65</td><td>N</td><td>MF</td></tr>
<tr><td>09</td><td>Data do movimento</td><td>Data das operações relativas à respectiva Redução Z</td><td>08</td><td>66</td><td>73</td><td>D</td><td></td></tr>
<tr><td>10</td><td>Data de emissão</td><td>Data de emissão da Redução Z</td><td>08</td><td>74</td><td>81</td><td>D</td><td>MF</td></tr>
<tr><td>11</td><td>Hora de emissão</td><td>Hora de emissão da Redução Z</td><td>06</td><td>82</td><td>87</td><td>H</td><td>MF</td></tr>
<tr><td>12</td><td>Venda Bruta Diária</td><td>Valor acumulado neste totalizador relativo à respectiva Redução Z, com duas casas decimais.</td><td>14</td><td>88</td><td>101</td><td>N</td><td>MF</td></tr>
<tr><td>13</td><td>Brancos</td><td>Preencher com brancos</td><td>25</td><td>102</td><td>126</td><td>X</td><td></td></tr>
</table>

7.13.1 – OBSERVAÇÕES:

7.13.1.1 – Deve ser criado um registro tipo E13 para cada Redução Z emitida pelo ECF;

7.13.1.2 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere a respectiva Redução Z;

7.13.1.3 – CAMPO 07: informar somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01; nos demais casos, preencher com zeros;

7.13.1.4 – Campo 08: o CRO informado deve refletir a posição deste contador no momento da emissão da respectiva Redução Z.

7.14 - REGISTRO TIPO E14 – DETALHE DA REDUÇÃO Z

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E14"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>47</td><td>52</td><td>N</td><td>MF</td></tr>
<tr><td>07</td><td>Totalizador Parcial</td><td>Código do totalizador conforme tabela abaixo</td><td>05</td><td>53</td><td>57</td><td>X</td><td></td></tr>
<tr><td>08</td><td>Valor acumulado</td><td>Valor acumulado no totalizador, relativo à respectiva Redução Z, com duas casas decimais.</td><td>13</td><td>58</td><td>70</td><td>N</td><td>MF</td></tr>
<tr><td>09</td><td>Brancos</td><td>Preencher com brancos</td><td>56</td><td>71</td><td>126</td><td>X</td><td></td></tr>
</table>

7.14.1 – OBSERVAÇÕES:

7.14.1.1 – Deve ser criado um registro tipo E14 para cada totalizador parcial identificado na tabela abaixo e constante na Redução Z emitida pelo ECF;

7.14.1.2 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere a respectiva Redução Z;

7.14.1.3 – Campo 07: Tabela de Códigos dos Totalizadores Parciais:

| Código | Nome do Totalizador | Conteúdo do Totalizador |
| --- | --- | --- |
| T *nnnn* | Tributado ICMS | Valores de operações tributadas pelo ICMS, onde “ *nnnn”* representa a alíquota efetiva do imposto com duas casas decimais. Exemplo: T1800 (alíquota = 18,00%) |
| S *nnnn* | Tributado ISSQN | Valores de operações tributadas pelo ISSQN, onde “ *nnnn”* representa a alíquota efetiva do imposto com duas casas decimais. Exemplo: T0500 (alíquota = 5,00%) |
| F *n* | Substituição Tributária – ICMS | Valores de operações sujeitas ao ICMS, tributadas por Substituição Tributária, onde “ *n”* representa o número do totalizador. |
| I *n* | Isento – ICMS | Valores de operações Isentas do ICMS, onde “ *n”* representa o número do totalizador. |
| N *n* | Não-incidência – ICMS | Valores de operações com Não Incidência do ICMS, onde “ *n”* representa o número do totalizador. |
| FS *n* | Substituição Tributária – ISSQN | Valores de operações sujeitas ao ISSQN, tributadas por Substituição Tributária, onde “ *n”* representa o número do totalizador. |
| Is *n* | Isento – ISSQN | Valores de operações Isentas do ISSQN, onde “ *n”* representa o número do totalizador. |
| NS *n* | Não-incidência – ISSQN | Valores de operações com Não Incidência do ISSQN, onde “ *n”* representa o número do totalizador. |
| OPNF | Operações Não Fiscais | Somatório dos valores acumulados nos totalizadores relativos às Operações Não Fiscais registradas no ECF. |
| DT | Desconto – ICMS | Valores relativos a descontos incidentes sobre operações sujeitas ao ICMS |
| DS | Desconto – ISSQN | Valores relativos a descontos incidentes sobre operações sujeitas ao ISSQN |
| DO | Desconto – Operações Não Fiscais | Valores relativos a descontos incidentes sobre Operações Não Fiscais |
| AT | Acréscimo – ICMS | Valores relativos a acréscimos incidentes sobre operações sujeitas ao ICMS |
| AS | Acréscimo – ISSQN | Valores relativos a acréscimos incidentes sobre operações sujeitas ao ISSQN |
| AO | Acréscimo – Operações Não Fiscais | Valores relativos a acréscimos incidentes sobre Operações Não Fiscais |
| Can-T | Cancelamento – ICMS | Valores das operações sujeitas ao ICMS, canceladas. |
| Can-S | Cancelamento – ISSQN | Valores das operações sujeitas ao ISSQN, canceladas. |
| Can-O | Cancelamento – Operações Não Fiscais | Valores relativos a Operações Não Fiscais, canceladas. |
| IOF | Imposto sobre Operações Financeiras | Valores relativos ao Imposto sobre Operações Financeiras, acrescido ao valor das operações. |

7.15 - REGISTRO TIPO E15 – CUPOM FISCAL, NOTA FISCAL DE VENDA A CONSUMIDOR E BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E15"</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>47</td><td>52</td><td>N</td><td>MFD</td></tr>
<tr><td>07</td><td>COO (Contador de Ordem de Operação)</td><td>Nº do COO relativo ao respectivo documento</td><td>06</td><td>53</td><td>58</td><td>N</td><td>MFD</td></tr>
<tr><td>08</td><td>Data de início da emissão</td><td>Data de início da emissão do documento</td><td>08</td><td>59</td><td>66</td><td>D</td><td>MFD</td></tr>
<tr><td>09</td><td>Valor Total Bruto</td><td>Valor total do documento, com duas casas decimais.</td><td>14</td><td>67</td><td>80</td><td>N</td><td>MFD</td></tr>
<tr><td>10</td><td>Desconto sobre subtotal</td><td>Valor do desconto aplicado sobre o valor do subtotal do documento, com duas casas decimais</td><td>13</td><td>81</td><td>93</td><td>N</td><td>MFD</td></tr>
<tr><td>11</td><td>Acréscimo sobre subtotal</td><td>Valor do acréscimo aplicado sobre o valor do subtotal do documento, com duas casas decimais</td><td>13</td><td>94</td><td>106</td><td>N</td><td>MFD</td></tr>
<tr><td>12</td><td>Valor Total Líquido</td><td>Valor total do Cupom Fiscal após desconto/acréscimo, com duas casas decimais.</td><td>14</td><td>107</td><td>120</td><td>N</td><td>MFD</td></tr>
<tr><td>13</td><td>Indicador de Cancelamento</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não, o cancelamento do documento.</td><td>01</td><td>121</td><td>121</td><td>X</td><td></td></tr>
<tr><td>14</td><td>Brancos</td><td>Preencher com brancos</td><td>05</td><td>122</td><td>126</td><td>X</td><td></td></tr>
</table>

7.15.1 – OBSERVAÇÕES:

7.15.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.15.1.2 – Deve ser criado um registro tipo E15 para cada Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem emitido pelo ECF; não deve ser criado registro relativo a documento para cancelamento de documento anterior (vide item 7.15.1.4);

7.15.1.3 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o nº de ordem seqüencial do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo Cupom Fiscal;

7.15.1.4 – Campo 13: caso tenha ocorrido o cancelamento do documento durante sua emissão ou imediatamente após por meio da emissão de documento para cancelamento de documento anterior, informar “S”, caso contrário, informar “N”.

7.16 - REGISTRO TIPO E16 – DETALHE DO CUPOM FISCAL, DA NOTA FISCAL DE VENDA A CONSUMIDOR OU DO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E16”</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>47</td><td>52</td><td>N</td><td>MFD</td></tr>
<tr><td>07</td><td>Nº do item</td><td>Nº do item registrado no documento</td><td>03</td><td>53</td><td>55</td><td>N</td><td>MFD</td></tr>
<tr><td>08</td><td>Código do Produto ou Serviço</td><td>Código do produto ou serviço registrado no documento.</td><td>14</td><td>56</td><td>69</td><td>X</td><td>MFD</td></tr>
<tr><td>09</td><td>Quantidade</td><td>Quantidade comercializada, sem a separação das casas decimais.</td><td>07</td><td>70</td><td>76</td><td>N</td><td>MFD</td></tr>
<tr><td>10</td><td>Unidade</td><td>Unidade de medida</td><td>03</td><td>77</td><td>79</td><td>X</td><td>MFD</td></tr>
<tr><td>11</td><td>Valor unitário</td><td>Valor unitário do produto ou serviço, sem a separação das casas decimais.</td><td>08</td><td>80</td><td>87</td><td>N</td><td>MFD</td></tr>
<tr><td>12</td><td>Desconto sobre item</td><td>Valor do desconto incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>88</td><td>95</td><td>N</td><td>MFD</td></tr>
<tr><td>13</td><td>Acréscimo sobre item</td><td>Valor do acréscimo incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>96</td><td>103</td><td>N</td><td>MFD</td></tr>
<tr><td>15</td><td>Valor total líquido</td><td>Valor total líquido do item, com duas casas decimais.</td><td>14</td><td>104</td><td>117</td><td>N</td><td>MFD</td></tr>
<tr><td>14</td><td>Totalizador parcial</td><td>Código do Totalizador relativo ao produto ou serviço conforme tabela abaixo.</td><td>05</td><td>118</td><td>122</td><td>X</td><td></td></tr>
<tr><td>15</td><td>Indicador de Cancelamento</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não, o cancelamento total do item no documento. Informar “P” quando ocorrer o cancelamento parcial do item.</td><td>01</td><td>123</td><td>123</td><td>X</td><td></td></tr>
<tr><td>16</td><td>Brancos</td><td>Preencher com brancos</td><td>03</td><td>124</td><td>126</td><td>X</td><td></td></tr>
</table>

7.16.1 – OBSERVAÇÕES:

7.16.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.16.1.2 – Deve ser criado um registro tipo E16 para cada item (produto ou serviço) registrado no documento emitido pelo ECF;

7.16.1.3 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo documento;

7.16.1.4 – Campo 14: vide tabela do subitem 7.14.1.3;

7.16.1.5 – Campo 15: informar o registro tipo E17, quando houver indicação “P”.

7.17 - REGISTRO TIPO E17 – CANCELAMENTO PARCIAL DE ITEM NO CUPOM FISCAL, NA NOTA FISCAL DE VENDA A CONSUMIDOR OU NO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E17”</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>47</td><td>52</td><td>N</td><td>MFD</td></tr>
<tr><td>07</td><td>Nº do item</td><td>Nº do item registrado no documento</td><td>03</td><td>53</td><td>55</td><td>N</td><td>MFD</td></tr>
<tr><td>08</td><td>Código do Produto ou Serviço</td><td>Código do produto ou serviço registrado no documento.</td><td>14</td><td>56</td><td>69</td><td>X</td><td>MFD</td></tr>
<tr><td>09</td><td>Quantidade cancelada</td><td>Quantidade cancelada, sem a separação das casas decimais.</td><td>07</td><td>70</td><td>76</td><td>N</td><td>MFD</td></tr>
<tr><td>10</td><td>Brancos</td><td>Preencher com brancos</td><td>50</td><td>77</td><td>126</td><td>X</td><td></td></tr>
</table>

7.17.1 – OBSERVAÇÕES:

7.17.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.17.1.2 – Deve ser criado um registro tipo E17 para cada item parcialmente cancelado no documento emitido pelo ECF;

7.17.1.3 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo documento.

7.18 - REGISTRO TIPO E18 – DESCRIÇÃO DE PRODUTOS E SERVIÇOS NO CUPOM FISCAL, NA NOTA FISCAL DE VENDA A CONSUMIDOR OU NO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td><td>Origem</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E18”</td><td>03</td><td>1</td><td>3</td><td>X</td><td></td></tr>
<tr><td>02</td><td>Nº de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td><td>MF</td></tr>
<tr><td>03</td><td>Id. Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td><td>MF</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td><td>MF</td></tr>
<tr><td>05</td><td>Nº do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td><td></td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>47</td><td>52</td><td>N</td><td>MFD</td></tr>
<tr><td>07</td><td>Nº do item</td><td>Nº do item registrado no documento</td><td>03</td><td>53</td><td>55</td><td>N</td><td>MFD</td></tr>
<tr><td>08</td><td>Descrição</td><td>Descrição do produto ou serviço constante no Cupom Fiscal</td><td>71</td><td>56</td><td>126</td><td>X</td><td>MFD</td></tr>
</table>

7.18.1 – OBSERVAÇÕES:

7.18.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.18.1.2 – Deve ser criado um registro tipo E18 para cada item (produto ou serviço) registrado no documento emitido pelo ECF;

7.18.1.3 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo documento;

7.18.1.4 – Campo 08: Deve conter os primeiros setenta e um caracteres da descrição do produto ou serviço constante no documento.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
