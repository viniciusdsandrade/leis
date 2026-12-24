---
titulo: "Ato COTEPE/ICMS nº 54, de 11 de novembro de 2014"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "54"
data: 2014-11-11
ementa: "Altera o Ato COTEPE/ICMS 17/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o item 20, da alínea “b”, do inciso III da cláusula sétima do Protocolo ICMS 41/06, e institui a versão 02.00.00 do leiaute do arquivo eletrônico."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 18.11.14."
data_publicacao: "2014-11-18"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2014/ac054_14"
sha256_html_fonte: "a1fc8279f54a76d42299df44fe857de94eedd34afc0a995765f052f4e1814155"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 54, de 11 de novembro de 2014

ATO COTEPE/ICMS 54, DE 11 DE NOVEMBRO DE 2014

Publicado no DOU de 18.11.14.

Retificação no DOU de 26.11.14.

Retificação no DOU de 08.07.15.

Altera o Ato COTEPE/ICMS 17/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o item 20, da alínea “b”, do inciso III da cláusula sétima do Protocolo ICMS 41/06, e institui a versão 02.00.00 do leiaute do arquivo eletrônico.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso de suas atribuições que lhe confere o artigo 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, torna público que a Comissão, na sua 158ª reunião ordinária, realizada nos dias 10 a 13 de novembro de 2014, em Brasília, DF, decidiu:

**Art. 1º** Ficam alterados os seguintes dispositivos do Ato COTEPE/ICMS 17/04, de 29 de março de 2004 que passam a vigorar com a seguinte redação:

I - a ementa:

"Dispõe sobre as especificações técnicas para a geração de arquivo eletrônico extraído de equipamento Emissor de Cupom Fiscal-ECF e institui a versão 02.00.00 do leiaute do arquivo eletrônico";

II - o item 5.1.2.1.2:

“5.1.2.1.2 - deve gerar arquivo texto conforme os itens 6 e 7 deste ato contendo os seguintes tipos de registro: E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13 e E22, observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato e gravá-lo com o nome “MFxxxxxx\_aaaammdd\_hhmmss.TXT”, onde “xxxxxx” representa o número de fabricação do ECF, “aaaammdd” representa a data de geração do arquivo e “hhmmss” representa o horário de geração do arquivo, na pasta “Arquivos TXT Formatados” existente no diretório do respectivo fabricante do ECF;”

III - o item 5.1.2.3.2:

“5.1.2.3.2 - deve gerar arquivo texto conforme os itens 6 e 7 deste ato contendo os seguintes tipos de registro: E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21 e E22, observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato e gravá-lo com o nome “TDMxxxxxx\_aaaammdd\_hhmmss.TXT”, onde “xxxxxx” representa o número de fabricação do ECF, “aaaammdd” representa a data de geração do arquivo e “hhmmss” representa o horário de geração do arquivo, na pasta “Arquivos TXT Formatados” existente no diretório do respectivo fabricante do ECF;”

IV - o item 6.1:

“6.1 - Observado o disposto no item 5, o conjunto de registros que compõem o arquivo obedecerá a ordem indicada no campo “Tipo de Registro” da tabela abaixo, e serão classificados de acordo com o campo “Classificação” da referida tabela.

<table>
<tr><td rowspan="2">Tipo de Registro</td><td rowspan="2">Nome do Registro</td><td colspan="2">Classificação</td></tr>
<tr><td>Denominação dos Campos de Classificação</td><td>A/D *</td></tr>
<tr><td>E01</td><td>Identificação do ECF</td><td>1º registro (único)</td><td>----------</td></tr>
<tr><td>E02</td><td>Identificação do atual contribuinte usuário do ECF</td><td>2º registro (único)</td><td>----------</td></tr>
<tr><td>E03</td><td>Identificação dos prestadores de serviço cadastrados no ECF</td><td>Nº de fabricação<br>Modelo<br>Nº do prestador</td><td>A<br>A<br>A</td></tr>
<tr><td>E04</td><td>Relação dos usuários anteriores do ECF</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário</td><td>A<br>A<br>A</td></tr>
<tr><td>E05</td><td>Relação das codificações de GT</td><td>Nº de fabricação<br>Modelo<br>CNPJ<br>Data de gravação<br>Hora de gravação</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E06</td><td>Relação dos símbolos da moeda</td><td>Nº de fabricação<br>Modelo<br>CNPJ<br>Data de gravação<br>Hora de gravação</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E07</td><td>Relação das alterações de versão do Software Básico do ECF</td><td>Nº de fabricação<br>Modelo<br>Versão do SB</td><td>A<br>A<br>A</td></tr>
<tr><td>E08</td><td>Relação dos dispositivos de MFD utilizados</td><td>Nº de fabricação<br>Modelo<br>Nº de série da MFD</td><td>A<br>A<br>A</td></tr>
<tr><td>E09</td><td>Relação de intervenções técnicas</td><td>Nº de fabricação<br>Modelo<br>CRO</td><td>A<br>A<br>A</td></tr>
<tr><td>E10</td><td>Relação de Fitas-detalhe emitidas</td><td>Nº de fabricação<br>Modelo<br>CFD</td><td>A<br>A<br>A</td></tr>
<tr><td>E11</td><td>Posição atual dos contadores e totalizadores</td><td>(registro único)</td><td>----------</td></tr>
<tr><td>E12</td><td>Relação de Reduções Z</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>CRO</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E13</td><td>Detalhe da Redução Z - Totalizadores Parciais</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Totalizador</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E14</td><td>Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF, CVC ou CBP</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E15</td><td>Detalhe do Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF, CVC ou CBP<br>Nº do item</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E16</td><td>Demais documentos emitidos pelo ECF</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>COO</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E17</td><td>Detalhe da Redução Z - Totalizadores Não Fiscais</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Totalizador Não Fiscal</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E18</td><td>Detalhe da Redução Z - Meios de Pagamento</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Descrição</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E19</td><td>Documento Não Fiscal</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>GNF</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E20</td><td>Detalhe do Documento Não Fiscal</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>GNF<br>Nº do item</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E21</td><td>Detalhe do Cupom Fiscal e do Documento Não Fiscal - Meio de Pagamento</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>COO<br>Meio de Pagamento</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E22</td><td>Relação das Tentativas Mal Sucedidas da Substituição do Software Básico</td><td>Nº de fabricação<br>Contador CTM</td><td>A<br>A</td></tr>
</table>

\* A indicação “A/D” significa ascendente/descendente

“

V - o item 7.9:

“7.9 - REGISTRO TIPO E09 - RELAÇÃO DE INTERVENÇÕES TÉCNICAS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E09"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo à intervenção técnica respectiva</td><td>06</td><td>45</td><td>50</td><td>N</td></tr>
<tr><td>06</td><td>Data da gravação</td><td>Data da gravação na MF do CRO a que se refere o campo 04</td><td>08</td><td>51</td><td>58</td><td>D</td></tr>
<tr><td>07</td><td>Hora da gravação</td><td>Hora da gravação na MF do CRO a que se refere o campo 04</td><td>06</td><td>59</td><td>64</td><td>H</td></tr>
<tr><td>08</td><td>Indicador de perda de dados da MT</td><td>Informar S ou N, conforme tenha ocorrido ou não, perda de dados gravados na Memória de Trabalho durante a intervenção técnica.</td><td>01</td><td>65</td><td>65</td><td>X</td></tr>
<tr><td>09</td><td>Tipo de intervenção</td><td>Informar L (intervenção lógica) ou F(intervenção física )</td><td>01</td><td>66</td><td>66</td><td>X</td></tr>
<tr><td>10</td><td>CRZ</td><td>Valor do CRZ na entrada em intervenção</td><td>04</td><td>67</td><td>70</td><td>N</td></tr>
<tr><td>11</td><td>COO</td><td>Valor do COO de entrada em intervenção</td><td>09</td><td>71</td><td>79</td><td>N</td></tr>
</table>

7.9.1 - OBSERVAÇÕES:

7.9.1.1 - Deve ser criado um registro tipo E09 para cada incremento do Contador de Reinício de Operação (CRO);

7.9.1.2 - Campo 08: Deve ser informado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.9.1.3 - Campos 09, 10 e 11: Devem ser informados somente no caso de ECF desenvolvido nos termos do Convênio ICMS 09/09;

”.

VI - o item 7.14:

“7.14 - REGISTRO TIPO E14 - CUPOM FISCAL, NOTA FISCAL DE VENDA A CONSUMIDOR E BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E14"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Nº do contador do respectivo documento emitido</td><td>09</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>COO (Contador de Ordem de Operação)</td><td>Nº do COO relativo ao respectivo documento</td><td>09</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Data de início da emissão</td><td>Data de início da emissão do documento</td><td>08</td><td>59</td><td>66</td><td>D</td></tr>
<tr><td>09</td><td>Subtotal do documento</td><td>Valor total do documento, com duas casas decimais.</td><td>14</td><td>67</td><td>80</td><td>N</td></tr>
<tr><td>10</td><td>Desconto sobre subtotal</td><td>Valor do desconto ou percentual aplicado sobre o valor do subtotal do documento, com duas casas decimais.</td><td>13</td><td>81</td><td>93</td><td>N</td></tr>
<tr><td>11</td><td>Indicador do tipo de desconto sobre subtotal</td><td>Informar “V” para valor monetário ou “P” para percentual</td><td>1</td><td>94</td><td>94</td><td>X</td></tr>
<tr><td>12</td><td>Acréscimo sobre subtotal</td><td>Valor do acréscimo ou percentual aplicado sobre o valor do subtotal do documento, com duas casas decimais.</td><td>13</td><td>95</td><td>107</td><td>N</td></tr>
<tr><td>13</td><td>Indicador do tipo de acréscimo sobre subtotal</td><td>Informar “V” para valor monetário ou “P” para percentual</td><td>1</td><td>108</td><td>108</td><td>X</td></tr>
<tr><td>14</td><td>Valor total líquido</td><td>Valor total do Cupom Fiscal após desconto/acréscimo, com duas casas decimais.</td><td>14</td><td>109</td><td>122</td><td>N</td></tr>
<tr><td>15</td><td>Indicador de cancelamento</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, o cancelamento do documento.</td><td>01</td><td>123</td><td>123</td><td>X</td></tr>
<tr><td>16</td><td>Cancelamento de acréscimo no subtotal</td><td>Valor do cancelamento de acréscimo no subtotal</td><td>13</td><td>124</td><td>136</td><td>N</td></tr>
<tr><td>17</td><td>Ordem de aplicação de desconto e acréscimo</td><td>Indicador de ordem de aplicação de desconto e acréscimo em subtotal, sendo ‘D’ ou ‘A’ conforme tenha ocorrido primeiro desconto ou acréscimo, respectivamente</td><td>01</td><td>137</td><td>137</td><td>X</td></tr>
<tr><td>18</td><td>Nome do adquirente</td><td>Nome do adquirente das mercadorias ou serviços (consumidor)</td><td>40</td><td>138</td><td>177</td><td>X</td></tr>
<tr><td>19</td><td>CPF/CNPJ do adquirente</td><td>CPF ou CNPJ do adquirente das mercadorias ou serviços (consumidor) (somente números)</td><td>14</td><td>178</td><td>191</td><td>N</td></tr>
<tr><td>20</td><td>Informações Suplementares</td><td>Informar o conteúdo impresso no campo Informações Suplementares do Cupom Fiscal</td><td>560</td><td>192</td><td>751</td><td>X</td></tr>
<tr><td>21</td><td>Informações Complementares</td><td>Informar o conteúdo impresso no campo Informações Complementares do Cupom Fiscal</td><td>84</td><td>752</td><td>835</td><td>X</td></tr>
<tr><td>22</td><td>Assinatura digital base 64</td><td>Informar a assinatura digital de validação do documento</td><td>44</td><td>836</td><td>879</td><td>X</td></tr>
</table>

7.14.1 - OBSERVAÇÕES:

7.14.1.1 - Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.14.1.2 - Deve ser criado um registro tipo E14 para cada Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem emitido pelo ECF. Não deve ser criado registro relativo a documento para cancelamento de documento anterior (vide item 7.14.1.6);

7.14.1.3 - Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o nº de ordem seqüencial do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo Cupom Fiscal;

7.14.1.4 - Campo 09: Não informar este campo caso ocorra o cancelamento do Cupom Fiscal em emissão antes da impressão da totalização do documento;

7.14.1.5 - Campo 14: Não informar este campo caso ocorra o cancelamento do Cupom Fiscal em emissão antes da impressão da totalização do documento;

7.14.1.6 - Campo 15: Caso tenha ocorrido o cancelamento do documento durante sua emissão ou imediatamente após por meio da emissão de documento para cancelamento de documento anterior, informar "S", caso contrário, informar "N";

7.14.1.7 - Campo 22: Deve ser informado somente no caso de ECF desenvolvido nos termos do Convênio ICMS 09/09;

".

**Art. 2º** Ficam acrescidos os seguintes dispositivos ao Ato COTEPE/ICMS 17/04:

I - o item 4.1.22:

“4.1.22 - Registro tipo E22 - Relação das Tentativas Mal Sucedidas da Substituição do Software Básico.”

II - o item 7.22:

“7.22 - REGISTRO TIPO E22 - RELAÇÃO DAS TENTATIVAS MAL SUCEDIDAS DA SUBSTITUIÇÃO DO SOFTWARE BÁSICO

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E22"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>24</td><td>43</td><td>X</td></tr>
<tr><td>04</td><td>Contador CTM</td><td>Indica a quantidade de tentativas mal sucedidas de substituição do SB até o momento</td><td>04</td><td>44</td><td>47</td><td>N</td></tr>
<tr><td>05</td><td>Data da gravação</td><td>Data da gravação a que se refere o campo 05</td><td>08</td><td>48</td><td>55</td><td>D</td></tr>
</table>

7.22.1 - OBSERVAÇÕES:

7.22.1.1 - Este registro deverá ser criado somente no caso de ECF desenvolvido nos termos do Convênio ICMS 09/09.

”.

**Art. 3º** Os arquivos gerados conforme as alterações previstas neste ato deverão conter como informação prevista no item 7.1.1.8 do Ato COTEPE/ICMS, a identificação; “AC1704 02.00.00”.

**Art. 4º** Os fabricantes de equipamentos ECF deverão apresentar às Unidades Federadas e à COTEPE/ICMS até o dia 31 de março de 2015, arquivo DLL (Dynamic Link Library) que atenda às implementações previstas neste ato, ficando as Unidades Federadas autorizadas a suspender novas autorizações de uso de equipamento ECF produzido por fabricante que não apresentar o arquivo no prazo estabelecido.

**Art. 5º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao da publicação.

MANUEL DOS ANJOS MARQUES TEIXEIRA

**RETIFICAÇÃO**

Publicada no DOU de 26.11.14.

No art. 3º do Ato COTEPE/ICMS Nº 54/14, de 11 de novembro de 2014, publicado no DOU de 18 de novembro de 2014, seção 1, página 32:

**onde se lê:** “... Ato COTEPE/ICMS, a identificação; “AC17/04”.”

**leia-se:** “... Ato COTEPE/ICMS, a identificação; “AC1704”.”

MANUEL DOS ANJOS MARQUES TEIXEIRA

**RETIFICAÇÃO**

Publicado no DOU de 08.07.15

No inciso VI, do art. 1º, nos itens 6 e 7, do Ato COTEPE/ICMS 54/14, de 11 de novembro de 2014, publicado no DOU de 18 de novembro de 2014, Seção 1, página 33, no campo “tamanho”em referência aos itens “06 e 07”,**onde se lê** “06 e 06” **leia-se respectivamente** “09 e 09”

MANUEL DOS ANJOS MARQUES TEIXEIRA
