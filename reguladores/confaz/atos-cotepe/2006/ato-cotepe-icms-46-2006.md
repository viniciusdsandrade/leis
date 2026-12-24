---
titulo: "Ato COTEPE/ICMS nº 46, de 28 de junho de 2006"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "46"
data: 2006-06-28
ementa: "Altera as disposições sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o Ato COTEPE/ICMS 17/04 ."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 30.06.06"
data_publicacao: "2006-06-30"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2006/ac046_06"
sha256_html_fonte: "1344d466f121161f21bb504e4f60c169c4544d58498e5d2aae0759f27ec70fcb"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 46, de 28 de junho de 2006

ATO COTEPE/ICMS N° 46/06, DE 28 DE JUNHO DE 2006

· Publicado no DOU de 30.06.06

Altera as disposições sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o Ato COTEPE/ICMS 17/04 .

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, informa que a Comissão Técnica Permanente do ICMS - COTEPE/ICM, na sua 125ª reunião ordinária, realizada nos dias 19 a 21 de junho de 2006, aprovou as alterações das especificações técnicas para geração do arquivo eletrônico a que se refere o Ato COTEPE/ICMS N° 17/04.

Art 1 o Os itens abaixo indicados do Ato COTEPE/ICMS 17/04 , de 29 de março de 2004, passam a vigorar com a seguinte redação:

“3 - PREENCHIMENTOS DOS CAMPOS

3.1 – Numérico: na ausência de informação, os campos deverão ser preenchidos com zeros;

3.2 – Alfanumérico: na ausência de informação, os campos deverão ser preenchidos com brancos;

3.3 – Origem do dado: Memória Fiscal (MF), Memória de Fita-detalhe (MFD), Memória de Trabalho (MT), Redução Z (imagem de dados codificados impressa de acordo com o disposto na alínea “d” do inciso II da cláusula terceira do Convênio ICMS 85/01 de 28 de setembro de 2001);

3.4. – Data: na ausência de informação, os campos deverão ser preenchidos com brancos;

3.5 - Hora: na ausência de informação, os campos deverão ser preenchidos com brancos.”;

“7.1 - REGISTRO TIPO E01 – IDENTIFICAÇÃO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo do registro</td><td>"E01"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Tipo do ECF</td><td>Tipo do ECF</td><td>07</td><td>25</td><td>31</td><td>X</td></tr>
<tr><td>05</td><td>Marca</td><td>Marca do ECF</td><td>20</td><td>32</td><td>51</td><td>X</td></tr>
<tr><td>06</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>52</td><td>71</td><td>X</td></tr>
<tr><td>07</td><td>Versão do SB</td><td>Versão atual do Software Básico do ECF gravada na MF</td><td>10</td><td>72</td><td>81</td><td>X</td></tr>
<tr><td>08</td><td>Data da gravação do SB</td><td>Data da gravação na MF da versão do SB a que se refere o campo 07</td><td>08</td><td>82</td><td>89</td><td>D</td></tr>
<tr><td>09</td><td>Hora da gravação do SB</td><td>Hora da gravação na MF da versão do SB a que se refere o campo 07</td><td>06</td><td>90</td><td>95</td><td>H</td></tr>
<tr><td>10</td><td>Número Seqüencial do ECF</td><td>Nº de ordem seqüencial do ECF no estabelecimento usuário</td><td>03</td><td>96</td><td>98</td><td>N</td></tr>
<tr><td>11</td><td>CNPJ do usuário</td><td>CNPJ do estabelecimento usuário do ECF</td><td>14</td><td>99</td><td>112</td><td>N</td></tr>
<tr><td>12</td><td>Casas decimais da quantidade</td><td>Parâmetro de número de casas decimais da quantidade</td><td>01</td><td>113</td><td>113</td><td>N</td></tr>
<tr><td>13</td><td>Casas decimais de valor unitário</td><td>Parâmetro de número de casas decimais de valor unitário</td><td>01</td><td>114</td><td>114</td><td>N</td></tr>
<tr><td>14</td><td>Comando de geração</td><td>Código do comando utilizado para gerar o arquivo, conforme tabela abaixo</td><td>03</td><td>115</td><td>117</td><td>X</td></tr>
<tr><td>15</td><td>CRZ inicial</td><td>Contador de Reduções Z do início do período a ser capturado</td><td>06</td><td>118</td><td>123</td><td>N</td></tr>
<tr><td>16</td><td>CRZ final</td><td>Contador de Reduções Z do final do período a ser capturado</td><td>06</td><td>124</td><td>129</td><td>N</td></tr>
<tr><td>17</td><td>Data Inicial</td><td>Data do Início do período da ser capturado</td><td>08</td><td>130</td><td>137</td><td>D</td></tr>
<tr><td>18</td><td>Data final</td><td>Data do fim do período da ser capturado</td><td>08</td><td>138</td><td>145</td><td>D</td></tr>
</table>

7.1.1 – OBSERVAÇÕES:

7.1.1.1 – Deve ser criado somente um registro tipo E01 para cada arquivo;

7.1.1.2 – Campo 11: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.1.1.3 – Campo 12: Informar o parâmetro para o número de casas decimais da quantidade comercializada ou cancelada;

7.1.1.4 – Campo 13: Informar o parâmetro para o número de casas decimais do valor unitário do produto ou serviço.

7.1.1.5 – Campo 14: Informar o código do comando a partir do qual o programa aplicativo gerou o arquivo, conforme a tabela abaixo:

| Função/Comando | Código |
| --- | --- |
| Leitura dos dados gravados na Memória Fiscal (correspondente ao item 5.1.1 deste ato) | MF |
| Leitura dos dados gravados na Memória de Fita Detalhe (correspondente ao item 5.1.2 deste ato) | MFD |
| Leitura de qualquer dado gravado nos dispositivos de memória do ECF (correspondente ao item 5.1.3 deste ato) | TDM |
| Recuperação dos dados impressos na Redução Z (correspondente ao item 5.1.4 deste ato) | RZ |

7.1.1.6 – Campo 15 ao Campo 18: Deverão ser informados valores gravados nas memórias, dentro do intervalo mencionado.”;

“7.7 - REGISTRO TIPO E07 – RELAÇÃO DAS ALTERAÇÕES DE VERSÃO DO SOFTWARE BÁSICO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E07"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Versão do SB</td><td>Identificação da versão do <em>Software</em> Básico, gravada na MF no momento de sua primeira execução.</td><td>10</td><td>45</td><td>54</td><td>X</td></tr>
<tr><td>06</td><td>Data da gravação</td><td>Data da gravação a que se refere o campo 05</td><td>08</td><td>55</td><td>62</td><td>D</td></tr>
</table>

7.7.1 – OBSERVAÇÕES:

7.7.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.7.1.2 – Este registro deve ser criado somente no caso de ECF que contenha registro de mais de uma versão do *Software* Básico instalada no equipamento;

7.7.1.3 – Deve ser criado um registro tipo E07 para cada versão do Software Básico registrada no ECF, observado o subitem anterior.”;

“7.11 - REGISTRO TIPO E11 – POSIÇÃO ATUAL DOS CONTADORES E TOTALIZADORES

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E11"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CRZ</td><td>Valor acumulado no Contador de Redução Z</td><td>06</td><td>45</td><td>50</td><td>N</td></tr>
<tr><td>06</td><td>CRO</td><td>Valor acumulado no Contador de Reinício de Operação</td><td>06</td><td>51</td><td>56</td><td>N</td></tr>
<tr><td>07</td><td>COO</td><td>Valor acumulado no Contador de Ordem de Operação</td><td>06</td><td>57</td><td>62</td><td>N</td></tr>
<tr><td>08</td><td>GNF</td><td>Valor acumulado no Contador Geral de Operação Não Fiscal</td><td>06</td><td>63</td><td>68</td><td>N</td></tr>
<tr><td>09</td><td>CCF</td><td>Valor acumulado no Contador de Cupom Fiscal</td><td>06</td><td>69</td><td>74</td><td>N</td></tr>
<tr><td>10</td><td>CVC</td><td>Valor acumulado no Contador de Nota Fiscal de Venda a Consumidor</td><td>06</td><td>75</td><td>80</td><td>N</td></tr>
<tr><td>11</td><td>CBP</td><td>Valor acumulado no Contador de Bilhete de Passagem</td><td>06</td><td>81</td><td>86</td><td>N</td></tr>
<tr><td>12</td><td>GRG</td><td>Valor acumulado no Contador Geral de Relatório Gerencial</td><td>06</td><td>87</td><td>92</td><td>N</td></tr>
<tr><td>13</td><td>CMV</td><td>Valor acumulado no Contador de Mapa Resumo de Viagem</td><td>06</td><td>93</td><td>98</td><td>N</td></tr>
<tr><td>14</td><td>CFD</td><td>Valor acumulado no Contador de Fita-detalhe</td><td>06</td><td>99</td><td>104</td><td>N</td></tr>
<tr><td>15</td><td>GT</td><td>Valor acumulado no Totalizador Geral, com duas casas decimais.</td><td>18</td><td>105</td><td>122</td><td>N</td></tr>
<tr><td>16</td><td>Data da captura</td><td>Data em que foi gerado o arquivo</td><td>08</td><td>123</td><td>130</td><td>D</td></tr>
<tr><td>17</td><td>Hora da captura</td><td>Hora em que foi gerado o arquivo</td><td>06</td><td>131</td><td>136</td><td>H</td></tr>
</table>

7.11.1 – OBSERVAÇÕES:

7.11.1.1 – Deve ser criado somente um registro tipo E11 para cada arquivo;

7.11.1.2 – Os valores informados devem se referir à sua respectiva posição no momento da geração do arquivo;

7.11.1.3 – No caso de ECF que não registre algum dos contadores relativos aos campos 08 a 14, o campo deverá ser preenchido com zeros.

7.12 - REGISTRO TIPO E12 – RELAÇÃO DE REDUÇÕES Z

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E12"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF relativo à respectiva Redução Z</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>COO</td><td>Nº do Contador de Ordem de Operação relativo à respectiva Redução Z</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>CRO</td><td>Nº do Contador de Reinício de Operação relativo à respectiva Redução Z</td><td>06</td><td>59</td><td>64</td><td>N</td></tr>
<tr><td>09</td><td>Data do movimento</td><td>Data das operações relativas à respectiva Redução Z</td><td>08</td><td>65</td><td>72</td><td>D</td></tr>
<tr><td>10</td><td>Data de emissão</td><td>Data de emissão da Redução Z</td><td>08</td><td>73</td><td>80</td><td>D</td></tr>
<tr><td>11</td><td>Hora de emissão</td><td>Hora de emissão da Redução Z</td><td>06</td><td>81</td><td>86</td><td>H</td></tr>
<tr><td>12</td><td>Venda Bruta Diária</td><td>Valor acumulado neste totalizador relativo à respectiva Redução Z, com duas casas decimais.</td><td>14</td><td>87</td><td>100</td><td>N</td></tr>
<tr><td>13</td><td>Incidência de Desconto ISSQN</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não,a parametrização para o desconto em ISSQN</td><td>01</td><td>101</td><td>101</td><td>X</td></tr>
</table>

7.12.1 – OBSERVAÇÕES:

7.12.1.1 – Deve ser criado um registro tipo E12 para cada Redução Z emitida pelo ECF;

7.12.1.2 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;

7.12.1.3 – CAMPO 07: informar somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01; nos demais casos, preencher com zeros;

7.12.1.4 – Campo 08: o CRO informado deve refletir a posição deste contador no momento da emissão da respectiva Redução Z.

7.12.1.5 – Campo 13: Deverá ser preenchido com “S”, no caso de incidir desconto no totalizador de ISSQN ou “N”, no caso se não incidir.”;

“7.14 - REGISTRO TIPO E14 – CUPOM FISCAL, NOTA FISCAL DE VENDA A CONSUMIDOR E BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E14"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>COO (Contador de Ordem de Operação)</td><td>Nº do COO relativo ao respectivo documento</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Data de início da emissão</td><td>Data de início da emissão do documento</td><td>08</td><td>59</td><td>66</td><td>D</td></tr>
<tr><td>09</td><td>Subtotal do Documento</td><td>Valor total do documento, com duas casas decimais.</td><td>14</td><td>67</td><td>80</td><td>N</td></tr>
<tr><td>10</td><td>Desconto sobre subtotal</td><td>Valor do desconto aplicado sobre o valor do subtotal do documento, com duas casas decimais</td><td>13</td><td>81</td><td>93</td><td>N</td></tr>
<tr><td>11</td><td>Acréscimo sobre subtotal</td><td>Valor do acréscimo aplicado sobre o valor do subtotal do documento, com duas casas decimais</td><td>13</td><td>94</td><td>106</td><td>N</td></tr>
<tr><td>12</td><td>Valor Total Líquido</td><td>Valor total do Cupom Fiscal após desconto/acréscimo, com duas casas decimais.</td><td>14</td><td>107</td><td>120</td><td>N</td></tr>
<tr><td>13</td><td>Indicador de Cancelamento</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não, o cancelamento do documento.</td><td>01</td><td>121</td><td>121</td><td>X</td></tr>
<tr><td>14</td><td>Cancelamento de Acréscimo no Subtotal</td><td>Valor do cancelamento de acréscimo no subtotal</td><td>13</td><td>122</td><td>134</td><td>N</td></tr>
</table>

7.14.1 – OBSERVAÇÕES:

7.14.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.14.1.2 – Deve ser criado um registro tipo E14 para cada Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem emitido pelo ECF; não deve ser criado registro relativo a documento para cancelamento de documento anterior (vide item 7.14.1.4);

7.14.1.3 – Campo 05: no caso de ECF que contenha registro de mais de um usuário do equipamento, o nº de ordem seqüencial do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo Cupom Fiscal;

7.14.1.4 – Campo 13: caso tenha ocorrido o cancelamento do documento durante sua emissão ou imediatamente após por meio da emissão de documento para cancelamento de documento anterior, informar “S”, caso contrário, informar “N”.

7.15 - REGISTRO TIPO E15 – DETALHE DO CUPOM FISCAL, DA NOTA FISCAL DE VENDA A CONSUMIDOR OU DO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E15”</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Número de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Número do COO relativo ao respectivo documento</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Número do contador do respectivo documento emitido</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Número do item</td><td>Número do item registrado no documento</td><td>03</td><td>59</td><td>61</td><td>N</td></tr>
<tr><td>09</td><td>Código do Produto ou Serviço</td><td>Código do produto ou serviço registrado no documento.</td><td>14</td><td>62</td><td>75</td><td>X</td></tr>
<tr><td>10</td><td>Descrição</td><td>Descrição do produto ou serviço constante no Cupom Fiscal</td><td>100</td><td>76</td><td>175</td><td>X</td></tr>
<tr><td>11</td><td>Quantidade</td><td>Quantidade comercializada, sem a separação das casas decimais.</td><td>07</td><td>176</td><td>182</td><td>N</td></tr>
<tr><td>12</td><td>Unidade</td><td>Unidade de medida</td><td>03</td><td>183</td><td>185</td><td>X</td></tr>
<tr><td>13</td><td>Valor unitário</td><td>Valor unitário do produto ou serviço, sem a separação das casas decimais.</td><td>08</td><td>186</td><td>193</td><td>N</td></tr>
<tr><td>14</td><td>Desconto sobre item</td><td>Valor do desconto incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>194</td><td>201</td><td>N</td></tr>
<tr><td>15</td><td>Acréscimo sobre item</td><td>Valor do acréscimo incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>202</td><td>209</td><td>N</td></tr>
<tr><td>16</td><td>Valor total líquido</td><td>Valor total líquido do item, com duas casas decimais.</td><td>14</td><td>210</td><td>223</td><td>N</td></tr>
<tr><td>17</td><td>Totalizador parcial</td><td>Código do Totalizador relativo ao produto ou serviço conforme tabela abaixo.</td><td>05</td><td>224</td><td>228</td><td>X</td></tr>
<tr><td>18</td><td>Indicador de Cancelamento</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não, o cancelamento total do item no documento. Informar “P” quando ocorrer o cancelamento parcial do item.</td><td>01</td><td>229</td><td>229</td><td>X</td></tr>
<tr><td>19</td><td>Quantidade cancelada</td><td>Quantidade cancelada, no caso de cancelamento parcial de item, sem a separação das casas decimais.</td><td>07</td><td>230</td><td>236</td><td>N</td></tr>
<tr><td>20</td><td>Valor cancelado</td><td>Valor cancelado, no caso de cancelamento parcial de item.</td><td>13</td><td>237</td><td>249</td><td>N</td></tr>
<tr><td>21</td><td>Cancelamento de Acréscimo no Item</td><td>Valor do cancelamento de acréscimo no item</td><td>13</td><td>250</td><td>262</td><td>N</td></tr>
</table>

7.15.1 – OBSERVAÇÕES:

7.15.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.15.1.2 – Deve ser criado um registro tipo E16 para cada item (produto ou serviço) registrado no documento emitido pelo ECF;

7.15.1.3 – Campo 05 - no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento;

7.15.1.4 - Campo 10 - Deve conter os primeiros cem caracteres da descrição do produto ou serviço constante no documento;

7.15.1.5 – Campo 17 - vide tabela do subitem 7.13.1.3;

7.15.1.6 – Campo 19 - Informar a quantidade cancelada somente quando ocorrer o cancelamento parcial do item;

7.15.1.7 – Campo 20 - Informar o valor cancelado somente quando ocorrer o cancelamento parcial do item.”.

**Art. 2º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
