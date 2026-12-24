---
titulo: "Ato COTEPE/ICMS nº 8, de 28 de junho de 2007"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "8"
data: 2007-06-28
ementa: "Altera o Ato COTEPE/ICMS 17/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o item 20, da alínea “b”, do inciso III da cláusula sétima do Protocolo ICMS 41/06, e institui a versão 01.00.00 para fins de geração do arquivo eletrônico."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 29.06.2007."
data_publicacao: "2007-06-29"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2007/ac008_07"
sha256_html_fonte: "f28c8981c3aa09801f1f83a77419b9ea4232aa77920f9014c33090a337cf111e"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 8, de 28 de junho de 2007

ATO COTEPE/ICMS N° 08/07, DE 28 DE JUNHO DE 2007

· Publicado no DOU de 29.06.2007.

Altera o Ato COTEPE/ICMS 17/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se refere o item 20, da alínea “b”, do inciso III da cláusula sétima do Protocolo ICMS 41/06, e institui a versão 01.00.00 para fins de geração do arquivo eletrônico.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 129ª reunião ordinária, realizada nos dias 18 a 20 de junho de 2007, em Brasília, DF, aprovou as alterações do Ato COTEPE/ICMS 17/04, de 29 de março de 2004, referentes às especificações técnicas para geração do arquivo eletrônico a que se refere o item 20 , da alínea “b”, do inciso III da cláusula sétima do Protocolo ICMS 41/06, de 15 de dezembro de 2006.

**Art. 1º** Os itens 4, 5, 6, e 7 do Ato COTEPE/ICMS 17/04 , de 29 de março de 2004, passam a vigorar com a redação que se segue:

“4 - ESTRUTURA DO ARQUIVO:

4.1 - O arquivo compõe-se dos seguintes tipos de registros:

4.1.1 - Registro tipo E01 – Identificação do ECF;

4.1.2 - Registro tipo E02 – Identificação do atual contribuinte usuário do ECF;

4.1.3 - Registro tipo E03 – Identificação dos prestadores de serviço cadastrados no ECF;

4.1.4 - Registro tipo E04 – Relação dos usuários anteriores do ECF;

4.1.5 - Registro tipo E05 – Relação das codificações de GT;

4.1.6 - Registro tipo E06 – Relação dos símbolos da moeda;

4.1.7 - Registro tipo E07 – Relação das alterações de versão do *Software* Básico do ECF;

4.1.8 - Registro tipo E08 – Relação dos dispositivos de MFD utilizados;

4.1.9 - Registro tipo E09 – Relação de intervenções técnicas;

4.1.10 - Registro tipo E10 – Relação de Fitas-detalhe emitidas;

4.1.11 - Registro tipo E11 – Posição atual dos contadores e totalizadores;

4.1.12 - Registro tipo E12 – Relação de Reduções Z;

4.1.13 - Registro tipo E13 – Detalhe da Redução Z – Totalizadores Parciais;

4.1.14 - Registro tipo E14 – Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem;

4.1.15 - Registro tipo E15 – Detalhe do Cupom Fiscal, da Nota Fiscal de Venda a Consumidor ou do Bilhete de Passagem;

4.1.16 – Registro tipo E16 – Demais documentos emitidos pelo ECF;

4.1.17 – Registro tipo E17 – Detalhe da Redução Z – Totalizadores Não Fiscais;

4.1.18 – Registro tipo E18 – Detalhe da Redução Z – Meios de Pagamento e Troco;

4.1.10 – Registro tipo E19 – Documento Não Fiscal;

4.1.20 – Registro tipo E20 – Detalhe do Documento Não Fiscal;

4.1.21 – Registro tipo E21 – Detalhe do Cupom Fiscal e do Documento Não Fiscal – Meio de Pagamento.”;

“5 – GERAÇÃO DO ARQUIVO:

5.1 – O arquivo deverá ser gerado pela DLL (Dynamic Link Library) desenvolvida pelo fabricante do ECF que contenha as seguintes funcionalidades, devendo cada função possuir comando único e exclusivo, para interface do fisco:

5.1.1 – Leitura dos dados gravados na Memória Fiscal, em conformidade com o disposto na cláusula oitava do Convênio ICMS 85/01, de 28 de setembro de 2001 ou no § 2º da cláusula vigésima terceira do Convênio ICMS 156/94, de 7 de dezembro de 1994, conforme o caso, e no item 20.1 da alínea “b”, do inciso III , da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006, hipótese em que o arquivo conterá os seguintes tipos de registro: E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato;

5.1.2 – Leitura dos dados gravados na Memória de Fita Detalhe, em conformidade com o disposto no inciso III da cláusula décima segunda do Convênio ICMS 85/01, de 28 de setembro de 2001, e no item 20.2.1 da alínea “b”, do inciso III, da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006, hipótese em que o arquivo conterá os seguintes tipos de registro: E01, E02, E14, E15, E16, E17, E18, E19, E20 e E21 observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato;

5.1.3 – Leitura de qualquer dado gravado nos dispositivos de memória do ECF, em conformidade com o item 20.3 da alínea “b”, do inciso III, da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006, hipótese em que o arquivo conterá os seguintes tipos de registro: E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20 e E21, observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato;

5.1.4 – Recuperação dos dados constantes na Redução Z, em conformidade com o disposto nos incisos V e VI da cláusula décima segunda do Convênio ICMS 85/01, de 28 de setembro de 2001, e no item 20.2.3 da alínea “b”, do inciso III, da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006, hipótese em que o arquivo conterá os seguintes tipos de registro: E01, E02, E14, E15 e E16, observado o disposto nos itens 3.1, 3.2 e 5.2 deste ato;

5.1.5 – Impressão de Fita Detalhe, em conformidade com o disposto no inciso IV da cláusula décima segunda do Convênio ICMS 85/01, de 28 de setembro de 2001, e no item 20.2.2 da alínea “b”, do inciso III, da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006;

5.1.6 – Leitura do Software Básico do ECF, em conformidade com o disposto no inciso IX da cláusula vigésima sétima do Convênio ICMS 85/01, de 28 de setembro de 2001, e no item 20.4 da alínea “b”, do inciso III, da cláusula sétima, do Protocolo ICMS 41/06, de 15 de dezembro de 2006;

5.2 – Quando não houver informação relativa ao tipo de registro que deve ser gerado de acordo com o disposto no item anterior, deverá ser gerado apenas um registro do respectivo tipo devendo:

5.2.1 – conter a informação dos quatro primeiros campos do registro, de modo a identificar o ECF;

5.2.2 – observar o disposto nos itens 3.1 e 3.2 para os demais campos do registro;”;

“6 - MONTAGEM DO ARQUIVO:

6.1 – Observado o disposto no item 5, o conjunto de registros que compõem o arquivo obedecerá a ordem indicada no campo “Tipo de Registro” da tabela abaixo, e serão classificados de acordo com o campo “Classificação” da referida tabela.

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
<tr><td>E13</td><td>Detalhe da Redução Z – Totalizadores Parciais</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Totalizador</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E14</td><td>Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF, CVC ou CBP</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E15</td><td>Detalhe do Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CCF, CVC ou CBP<br>Nº do item</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E16</td><td>Demais documentos emitidos pelo ECF</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>COO</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E17</td><td>Detalhe da Redução Z – Totalizadores Não Fiscais</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Totalizador Não Fiscal</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E18</td><td>Detalhe da Redução Z – Meios de Pagamento</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>CRZ<br>Descrição</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E19</td><td>Documento Não Fiscal</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>GNF</td><td>A<br>A<br>A<br>A</td></tr>
<tr><td>E20</td><td>Detalhe do Documento Não Fiscal</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>GNF<br>Nº do item</td><td>A<br>A<br>A<br>A<br>A</td></tr>
<tr><td>E21</td><td>Detalhe do Cupom Fiscal e do Documento Não Fiscal – Meio de Pagamento</td><td>Nº de fabricação<br>Modelo<br>Nº do usuário<br>COO<br>Meio de Pagamento</td><td>A<br>A<br>A<br>A<br>A</td></tr>
</table>

\* A indicação “A/D” significa ascendente/descendente”;

“7 - ESTRUTURA DOS REGISTROS:

7.1 - REGISTRO TIPO E01 – IDENTIFICAÇÃO DO ECF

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
<tr><td>12</td><td>Comando de geração</td><td>Código do comando utilizado para gerar o arquivo, conforme tabela abaixo</td><td>03</td><td>113</td><td>115</td><td>X</td></tr>
<tr><td>13</td><td>CRZ inicial</td><td>Contador de Reduções Z do início do período a ser capturado</td><td>06</td><td>116</td><td>121</td><td>N</td></tr>
<tr><td>14</td><td>CRZ final</td><td>Contador de Reduções Z do final do período a ser capturado</td><td>06</td><td>122</td><td>127</td><td>N</td></tr>
<tr><td>15</td><td>Data Inicial</td><td>Data do Início do período a ser capturado</td><td>08</td><td>128</td><td>135</td><td>D</td></tr>
<tr><td>16</td><td>Data final</td><td>Data do fim do período a ser capturado</td><td>08</td><td>136</td><td>143</td><td>D</td></tr>
<tr><td>17</td><td>Versão da biblioteca</td><td>Versão da biblioteca do fabricante do ECF geradora deste arquivo</td><td>08</td><td>144</td><td>151</td><td>X</td></tr>
<tr><td>18</td><td>Versão do Ato/COTEPE</td><td>Versão do Ato/COTEPE</td><td>15</td><td>152</td><td>166</td><td>X</td></tr>
</table>

7.1.1 – OBSERVAÇÕES:

7.1.1.1 – Deve ser criado somente um registro tipo E01 para cada arquivo;

7.1.1.2 – Campo 11: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.1.1.5 – Campo 12: Informar o código do comando a partir do qual o programa aplicativo gerou o arquivo, conforme a tabela abaixo:

| Função/Comando | Código |
| --- | --- |
| Leitura dos dados gravados na Memória Fiscal (correspondente ao item 5.1.1 deste ato) | MF |
| Leitura dos dados gravados na Memória de Fita Detalhe (correspondente ao item 5.1.2 deste ato) | MFD |
| Leitura de qualquer dado gravado nos dispositivos de memória do ECF (correspondente ao item 5.1.3 deste ato) | TDM |
| Recuperação dos dados impressos na Redução Z (correspondente ao item 5.1.4 deste ato) | RZ |

7.1.1.6 – Campo 13 ao Campo 16: Deverão ser informados valores gravados nas memórias, dentro do intervalo mencionado;

7.1.1.7 – Campo 17: Deve ser preenchido com o formato NN.NN.NN, sendo:

a) o primeiro e o segundo dígitos devem ser incrementados de uma unidade, a partir do valor inicial 01 (zero um), sempre que houver atualização da versão por motivo de mudança na legislação;

b) o terceiro e o quarto dígitos devem ser incrementados de uma unidade, a partir do valor inicial 00 (zero zero), sempre que houver atualização da versão por motivo de correção de defeito;

c) os dois últimos dígitos podem ser utilizados livremente, a partir do valor inicial 00 (zero zero), excluídas as situações previstas nas alíneas anteriores;

7.1.1.8 – Campo 18: Deve ser preenchido com o formato AC1704 NN.NN.NN, onde NN.NN.NN é o número indicado no ATO/COTEPE de alteração do ATO/COTEPE 17/04, em razão de:

a) o primeiro e o segundo dígitos devem ser incrementados de uma unidade, a partir do valor inicial 01 (zero um), sempre que houver atualização da versão por motivo de mudança na legislação;

b) o terceiro e o quarto dígitos devem ser incrementados de uma unidade, a partir do valor inicial 00 (zero zero), sempre que houver atualização da versão por motivo de correção de defeito;

c) os dois últimos dígitos podem ser utilizados livremente, a partir do valor inicial 00 (zero zero), excluídas as situações previstas nas alíneas anteriores;

7.2 - REGISTRO TIPO E02 – IDENTIFICAÇÃO DO ATUAL CONTRIBUINTE USUÁRIO DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E02"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do estabelecimento usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td></tr>
<tr><td>06</td><td>Inscrição Estadual</td><td>Inscrição Estadual do estabelecimento usuário</td><td>14</td><td>59</td><td>72</td><td>X</td></tr>
<tr><td>07</td><td>Nome do contribuinte</td><td>Nome comercial (razão social / denominação) do contribuinte usuário do ECF</td><td>40</td><td>73</td><td>112</td><td>X</td></tr>
<tr><td>08</td><td>Endereço</td><td>Endereço do estabelecimento usuário do ECF</td><td>120</td><td>113</td><td>232</td><td>X</td></tr>
<tr><td>09</td><td>Data do cadastro</td><td>Data do cadastro do usuário no ECF</td><td>08</td><td>233</td><td>240</td><td>D</td></tr>
<tr><td>10</td><td>Hora do cadastro</td><td>Hora do cadastro do usuário no ECF</td><td>06</td><td>241</td><td>246</td><td>H</td></tr>
<tr><td>11</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo ao cadastro do usuário no ECF</td><td>06</td><td>247</td><td>252</td><td>N</td></tr>
<tr><td>12</td><td>GT (Totalizador Geral)</td><td>Valor acumulado no GT, com duas casas decimais.</td><td>18</td><td>253</td><td>270</td><td>N</td></tr>
<tr><td>13</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>271</td><td>272</td><td>N</td></tr>
</table>

7.2.1 – OBSERVAÇÕES:

7.2.1.1 – Deve ser criado somente um registro tipo E02 para cada arquivo, contendo os dados relativos ao atual estabelecimento usuário do ECF;

7.2.1.2 - Campos 05 e 06: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.2.1.3 - Campo 07: Deverá conter os primeiros 40 (quarenta) caracteres do nome do contribuinte usuário do ECF;

7.2.1.4 – Campo 08: Deverá conter os primeiros 120 (cento e vinte) caracteres do endereço do estabelecimento usuário do ECF;

7.2.1.6 – Campo 13: O número do usuário deverá ser iniciado por 01 para o primeiro usuário cadastrado na MF, incrementado de uma unidade para os demais usuários, se for o caso;

7.3 - REGISTRO TIPO E03 – IDENTIFICAÇÃO DOS PRESTADORES DE SERVIÇO CADASTRADOS NO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E03"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do prestador</td><td>Nº de ordem do prestador de serviço</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>Data do cadastro</td><td>Data do cadastro do prestador no ECF</td><td>08</td><td>47</td><td>54</td><td>D</td></tr>
<tr><td>07</td><td>Hora do cadastro</td><td>Hora do cadastro do prestador no ECF</td><td>06</td><td>55</td><td>60</td><td>H</td></tr>
<tr><td>08</td><td>CNPJ</td><td>CNPJ do prestador de serviço</td><td>14</td><td>61</td><td>74</td><td>N</td></tr>
<tr><td>09</td><td>Inscrição Estadual</td><td>Inscrição Estadual do prestador de serviço</td><td>14</td><td>75</td><td>88</td><td>X</td></tr>
<tr><td>10</td><td>Somatório de Venda Bruta Diária</td><td>Soma dos valores gravados na MF a título de Venda Bruta Diária referentes ao respectivo prestador de serviço de transporte, com duas casas decimais.</td><td>18</td><td>89</td><td>106</td><td>N</td></tr>
</table>

7.3.1 – OBSERVAÇÕES:

7.3.1.1 – Este registro deve ser criado somente no caso de ECF que emita documento fiscal para acobertar a prestação de serviço de transporte de passageiros, homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.3.1.2 – Deve ser criado um registro tipo E03 para cada prestador de serviço de transporte cadastrado no ECF;

7.3.1.3. – Campo 05: O número do prestador deverá ser iniciado por 01 para o primeiro prestador cadastrado na MF, incrementado de uma unidade para os demais prestadores, se for o caso;

7.3.1.4 – Campos 08 e 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.4 - REGISTRO TIPO E04 – RELAÇÃO DOS USUÁRIOS ANTERIORES DO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E04"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>Data do cadastro</td><td>Data do cadastro do usuário no ECF</td><td>08</td><td>47</td><td>54</td><td>D</td></tr>
<tr><td>07</td><td>Hora do cadastro</td><td>Hora do cadastro do usuário no ECF</td><td>06</td><td>55</td><td>60</td><td>H</td></tr>
<tr><td>08</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>61</td><td>74</td><td>N</td></tr>
<tr><td>09</td><td>Inscrição Estadual</td><td>Inscrição Estadual do usuário do ECF</td><td>14</td><td>75</td><td>88</td><td>X</td></tr>
<tr><td>10</td><td>CRO (Contador de Reinício de Operação)</td><td>Valor do CRO relativo ao cadastro do usuário no ECF</td><td>06</td><td>89</td><td>94</td><td>N</td></tr>
<tr><td>11</td><td>GT (Totalizador Geral)</td><td>Valor do GT relativo aos registros realizados pelo respectivo usuário do ECF, com duas casas decimais.</td><td>18</td><td>95</td><td>112</td><td>N</td></tr>
</table>

7.4.1 – OBSERVAÇÕES:

7.4.1.1 – Este registro deve ser criado somente no caso de ECF que contenha registro de mais de um usuário no equipamento;

7.4.1.2 – Deve ser criado um registro tipo E04 para cada usuário cadastrado no ECF, observado o subitem anterior;

7.4.1.3 – Campos 08 e 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.5 - REGISTRO TIPO E05 – RELAÇÃO DAS CODIFICAÇÕES DE GT

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E05"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td></tr>
<tr><td>06</td><td>Data de gravação</td><td>Data de gravação da codificação do GT</td><td>08</td><td>59</td><td>66</td><td>D</td></tr>
<tr><td>07</td><td>Hora de gravação</td><td>Hora de gravação da codificação do GT</td><td>06</td><td>67</td><td>72</td><td>H</td></tr>
<tr><td>08</td><td>C0</td><td>codificador para o dígito 0 (zero)</td><td>01</td><td>73</td><td>73</td><td>X</td></tr>
<tr><td>09</td><td>C1</td><td>codificador para o dígito 1 (um)</td><td>01</td><td>74</td><td>74</td><td>X</td></tr>
<tr><td>10</td><td>C2</td><td>codificador para o dígito 2 (dois)</td><td>01</td><td>75</td><td>75</td><td>X</td></tr>
<tr><td>11</td><td>C3</td><td>codificador para o dígito 3 (três)</td><td>01</td><td>76</td><td>76</td><td>X</td></tr>
<tr><td>12</td><td>C4</td><td>codificador para o dígito 4 (quatro)</td><td>01</td><td>77</td><td>77</td><td>X</td></tr>
<tr><td>13</td><td>C5</td><td>codificador para o dígito 5 (cinco)</td><td>01</td><td>78</td><td>78</td><td>X</td></tr>
<tr><td>14</td><td>C6</td><td>codificador para o dígito 6 (seis)</td><td>01</td><td>79</td><td>79</td><td>X</td></tr>
<tr><td>15</td><td>C7</td><td>codificador para o dígito 7 (sete)</td><td>01</td><td>80</td><td>80</td><td>X</td></tr>
<tr><td>16</td><td>C8</td><td>codificador para o dígito 8 (oito)</td><td>01</td><td>81</td><td>81</td><td>X</td></tr>
<tr><td>17</td><td>C9</td><td>codificador para o dígito 9 (nove)</td><td>01</td><td>82</td><td>82</td><td>X</td></tr>
</table>

7.5.1 – OBSERVAÇÕES:

7.5.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.5.1.2 – Deve ser criado um registro tipo E05 para cada usuário do ECF e para cada codificação de GT utilizada pelo respectivo usuário;

7.5.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.6 - REGISTRO TIPO E06 – RELAÇÃO DOS SÍMBOLOS DA MOEDA

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E06"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CNPJ</td><td>CNPJ do usuário do ECF</td><td>14</td><td>45</td><td>58</td><td>N</td></tr>
<tr><td>06</td><td>Data de gravação</td><td>Data de gravação do símbolo da moeda</td><td>08</td><td>59</td><td>66</td><td>D</td></tr>
<tr><td>07</td><td>Hora de gravação</td><td>Hora de gravação do símbolo da moeda</td><td>06</td><td>67</td><td>72</td><td>H</td></tr>
<tr><td>08</td><td>Símbolo da moeda</td><td>Símbolo da moeda impresso nos documentos emitidos pelo ECF</td><td>04</td><td>73</td><td>76</td><td>X</td></tr>
</table>

7.6.1 – OBSERVAÇÕES:

7.6.1.1 – Este registro deve ser criado somente no caso de ECF homologado ou registrado com base no Convênio ICMS 85/01;

7.6.1.2 – Deve ser criado um registro tipo E06 para cada usuário do ECF e para cada símbolo da moeda utilizado pelo respectivo usuário;

7.6.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.7 - REGISTRO TIPO E07 – RELAÇÃO DAS ALTERAÇÕES DE VERSÃO DO SOFTWARE BÁSICO DO ECF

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

7.7.1.3 – Deve ser criado um registro tipo E07 para cada versão do Software Básico registrada no ECF, observado o subitem anterior;

7.8 - REGISTRO TIPO E08 – RELAÇÃO DOS DISPOSITIVOS DE MFD UTILIZADOS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E08"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CNPJ do usuário</td><td>Número do CNPJ do usuário</td><td>14</td><td>45</td><td>58</td><td>N</td></tr>
<tr><td>06</td><td>Número de série da MFD</td><td>Número de série do dispositivo de armazenamento da Memória de Fita-detalhe utilizado no ECF</td><td>20</td><td>59</td><td>78</td><td>X</td></tr>
</table>

7.8.1 – OBSERVAÇÕES:

7.8.1.1 – Este registro deve ser criado somente no caso de ECF dotado de dispositivo de armazenamento da Memória de Fita-detalhe;

7.8.1.2 – Deve ser criado um registro tipo E08 para cada dispositivo utilizado no ECF;

7.8.1.3 – Campo 05: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.9 - REGISTRO TIPO E09 – RELAÇÃO DE INTERVENÇÕES TÉCNICAS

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
</table>

7.9.1 – OBSERVAÇÕES:

7.9.1.1 – Deve ser criado um registro tipo E09 para cada incremento do Contador de Reinício de Operação (CRO);

7.9.1.2 – Campo 08: Deve ser informado somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01;

7.10 - REGISTRO TIPO E10 – RELAÇÃO DE FITAS-DETALHE EMITIDAS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E10"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>CFD (Contador de Fita Detalhe)</td><td>Valor do CFD relativo à emissão da Fita-detalhe</td><td>06</td><td>45</td><td>50</td><td>N</td></tr>
<tr><td>06</td><td>Data da emissão</td><td>Data da emissão da Fita-detalhe</td><td>08</td><td>51</td><td>58</td><td>D</td></tr>
<tr><td>07</td><td>COO inicial</td><td>Valor do Contador de Ordem de Operação relativo ao primeiro documento impresso na Fita-detalhe</td><td>06</td><td>59</td><td>64</td><td>N</td></tr>
<tr><td>08</td><td>COO final</td><td>Valor do Contador de Ordem de Operação relativo ao último documento impresso na Fita-detalhe</td><td>06</td><td>65</td><td>70</td><td>N</td></tr>
<tr><td>09</td><td>CNPJ do usuário</td><td>Número do CNPJ do usuário</td><td>14</td><td>71</td><td>84</td><td>N</td></tr>
</table>

7.10.1 – OBSERVAÇÕES:

7.10.1.1 – Este registro deve ser criado somente no caso de ECF dotado de dispositivo de armazenamento da Memória de Fita-detalhe;

7.10.1.2 – Deve ser criado um registro tipo E10 para cada emissão de Fita-detalhe registrada no ECF;

7.10.1.3 – Campo 09: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.11 - REGISTRO TIPO E11 – POSIÇÃO ATUAL DOS CONTADORES E TOTALIZADORES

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

7.11.1.3 – No caso de ECF que não registre algum dos contadores relativos aos campos 08 a 14, o campo deverá ser preenchido com zeros;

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
<tr><td>13</td><td>Incidência de desconto ISSQN</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, a parametrização para o desconto em ISSQN</td><td>01</td><td>101</td><td>101</td><td>X</td></tr>
</table>

7.12.1 – OBSERVAÇÕES:

7.12.1.1 – Deve ser criado um registro tipo E12 para cada Redução Z emitida pelo ECF;

7.12.1.2 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;

7.12.1.3 – CAMPO 07: Informar somente no caso de ECF homologado ou registrado com base nos Convênios ICMS 50/00 ou 85/01; nos demais casos, preencher com zeros;

7.12.1.4 – Campo 08: O CRO informado deve refletir a posição deste contador no momento da emissão da respectiva Redução Z;

7.12.1.5 – Campo 13: Deverá ser preenchido com "S", no caso de incidir desconto no totalizador de ISSQN ou "N", no caso se não incidir;

7.13 - REGISTRO TIPO E13 – DETALHE DA REDUÇÃO Z – TOTALIZADORES PARCIAIS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E13"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>Totalizador parcial</td><td>Código do totalizador conforme tabela abaixo</td><td>07</td><td>53</td><td>59</td><td>X</td></tr>
<tr><td>08</td><td>Valor acumulado</td><td>Valor acumulado no totalizador, relativo à respectiva Redução Z, com duas casas decimais.</td><td>13</td><td>60</td><td>72</td><td>N</td></tr>
</table>

7.13.1 – OBSERVAÇÕES:

7.13.1.1 – Deve ser criado um registro tipo E13 para cada totalizador parcial identificado na tabela abaixo e constante na Redução Z emitida pelo ECF;

7.13.1.2 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;

7.13.1.3 – Campo 07: Tabela de Códigos dos Totalizadores Parciais:

| Código | Nome do Totalizador | Conteúdo do Totalizador |
| --- | --- | --- |
| xxT *nnnn* | Tributado ICMS | Valores de operações tributadas pelo ICMS, onde “xx” representa o número seqüencial do totalizador cadastrado no ECF e “ *nnnn”* representa a alíquota efetiva do imposto com duas casas decimais. Exemplo: 01T1800 (totalizador 01 com alíquota de18,00% de ICMS) |
| xxS *nnnn* | Tributado ISSQN | Valores de operações tributadas pelo ISSQN, onde “xx” representa o número seqüencial do totalizador cadastrado no ECF e “ *nnnn”* representa a alíquota efetiva do imposto com duas casas decimais. Exemplo: 02S0500 (totalizador 02 com alíquota de 5,00% de ISSQN) |
| F *n* | Substituição Tributária – ICMS | Valores de operações sujeitas ao ICMS, tributadas por Substituição Tributária, onde “ *n”* representa o número do totalizador. |
| I *n* | Isento – ICMS | Valores de operações Isentas do ICMS, onde “ *n”* representa o número do totalizador. |
| N *n* | Não-incidência – ICMS | Valores de operações com Não Incidência do ICMS, onde “ *n”* representa o número do totalizador. |
| FS *n* | Substituição Tributária – ISSQN | Valores de operações sujeitas ao ISSQN, tributadas por Substituição Tributária, onde “ *n”* representa o número do totalizador. |
| IS *n* | Isento – ISSQN | Valores de operações Isentas do ISSQN, onde “ *n”* representa o número do totalizador. |
| NS *n* | Não-incidência – ISSQN | Valores de operações com Não Incidência do ISSQN, onde “ *n”* representa o número do totalizador. |
| OPNF | Operações Não Fiscais | Somatório dos valores acumulados nos totalizadores relativos às Operações Não Fiscais registradas no ECF. |
| DT | Desconto – ICMS | Valores relativos a descontos incidentes sobre operações sujeitas ao ICMS |
| DS | Desconto – ISSQN | Valores relativos a descontos incidentes sobre operações sujeitas ao ISSQN |
| AT | Acréscimo – ICMS | Valores relativos a acréscimos incidentes sobre operações sujeitas ao ICMS |
| AS | Acréscimo – ISSQN | Valores relativos a acréscimos incidentes sobre operações sujeitas ao ISSQN |
| Can-T | Cancelamento – ICMS | Valores das operações sujeitas ao ICMS, canceladas. |
| Can-S | Cancelamento – ISSQN | Valores das operações sujeitas ao ISSQN, canceladas. |

7.14 - REGISTRO TIPO E14 – CUPOM FISCAL, NOTA FISCAL DE VENDA A CONSUMIDOR E BILHETE DE PASSAGEM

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
</table>

7.14.1 – OBSERVAÇÕES:

7.14.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.14.1.2 – Deve ser criado um registro tipo E14 para cada Cupom Fiscal, Nota Fiscal de Venda a Consumidor ou Bilhete de Passagem emitido pelo ECF. Não deve ser criado registro relativo a documento para cancelamento de documento anterior (vide item 7.14.1.6);

7.14.1.3 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o nº de ordem seqüencial do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E05, a que se refere o respectivo Cupom Fiscal;

7.14.1.4 – Campo 09: Não informar este campo caso ocorra o cancelamento do Cupom Fiscal em emissão antes da impressão da totalização do documento;

7.14.1.5 – Campo 14: Não informar este campo caso ocorra o cancelamento do Cupom Fiscal em emissão antes da impressão da totalização do documento;

7.14.1.6 – Campo 15: Caso tenha ocorrido o cancelamento do documento durante sua emissão ou imediatamente após por meio da emissão de documento para cancelamento de documento anterior, informar "S", caso contrário, informar "N";

7.15 - REGISTRO TIPO E15 – DETALHE DO CUPOM FISCAL, DA NOTA FISCAL DE VENDA A CONSUMIDOR OU DO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E15"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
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
<tr><td>17</td><td>Totalizador parcial</td><td>Código do totalizador relativo ao produto ou serviço conforme tabela abaixo.</td><td>07</td><td>224</td><td>230</td><td>X</td></tr>
<tr><td>18</td><td>Indicador de cancelamento</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, o cancelamento total do item no documento. Informar "P" quando ocorrer o cancelamento parcial do item.</td><td>01</td><td>231</td><td>231</td><td>X</td></tr>
<tr><td>19</td><td>Quantidade cancelada</td><td>Quantidade cancelada, no caso de cancelamento parcial de item, sem a separação das casas decimais.</td><td>07</td><td>232</td><td>238</td><td>N</td></tr>
<tr><td>20</td><td>Valor cancelado</td><td>Valor cancelado, no caso de cancelamento parcial de item.</td><td>13</td><td>239</td><td>251</td><td>N</td></tr>
<tr><td>21</td><td>Cancelamento de acréscimo no item</td><td>Valor do cancelamento de acréscimo no item</td><td>13</td><td>252</td><td>264</td><td>N</td></tr>
<tr><td>22</td><td>Indicador de Arredondamento ou Truncamento (IAT)</td><td>Indicador de Arredondamento ou Truncamento relativo à regra de cálculo do valor total líquido do item, sendo‘T’ para truncamento ou ‘A’ para arredondamento.</td><td>01</td><td>265</td><td>265</td><td>X</td></tr>
<tr><td>23</td><td>Casas decimais da quantidade</td><td>Parâmetro de número de casas decimais da quantidade</td><td>01</td><td>266</td><td>266</td><td>N</td></tr>
<tr><td>24</td><td>Casas decimais de valor unitário</td><td>Parâmetro de número de casas decimais de valor unitário</td><td>01</td><td>267</td><td>267</td><td>N</td></tr>
</table>

7.15.1 – OBSERVAÇÕES:

7.15.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.15.1.2 – Deve ser criado um registro tipo E15 para cada item (produto ou serviço) registrado no documento emitido pelo ECF;

7.15.1.3 – Campo 05 - No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento;

7.15.1.4 - Campo 10 - Deve conter os primeiros cem caracteres da descrição do produto ou serviço constante no documento;

7.15.1.5 – Campo 17 - Vide tabela do subitem 7.13.1.3;

7.15.1.6 – Campo 19 - Informar a quantidade cancelada somente quando ocorrer o cancelamento parcial do item;

7.15.1.7 – Campo 20 - Informar o valor cancelado somente quando ocorrer o cancelamento parcial do item;

7.15.1.8 – Campo 23: Informar o número de casas decimais da quantidade comercializada;

7.15.1.9 – Campo 24: Informar o número de casas decimais do valor unitário do produto ou serviço;

7.16 – REGISTRO TIPO E16 – DEMAIS DOCUMENTOS EMITIDOS PELO ECF

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E16”</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF Adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Número de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Número do COO relativo ao respectivo documento</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>GNF (Contador Geral de Operação Não Fiscal)</td><td>Número do GNF relativo ao respectivo documento, quando houver</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>GRG (Contador Geral de Relatório Gerencial)</td><td>Número do GRG relativo ao respectivo documento (vide item 7.16.1.4)</td><td>06</td><td>59</td><td>64</td><td>N</td></tr>
<tr><td>09</td><td>CDC (Contador de Comprovante de Crédito ou Débito)</td><td>Número do CDC relativo ao respectivo documento (vide item 7.16.1.5)</td><td>04</td><td>65</td><td>68</td><td>N</td></tr>
<tr><td>10</td><td>CRZ (Contador de Redução Z)</td><td>Número do CRZ relativo ao respectivo documento (vide item 7.16.1.6)</td><td>06</td><td>69</td><td>74</td><td>N</td></tr>
<tr><td>11</td><td>Denominação</td><td>Símbolo referente à denominação do documento fiscal, conforme tabela abaixo</td><td>02</td><td>75</td><td>76</td><td>X</td></tr>
<tr><td>12</td><td>Data final de emissão</td><td>Data final de emissão</td><td>08</td><td>77</td><td>84</td><td>D</td></tr>
<tr><td>13</td><td>Hora final de emissão</td><td>Hora final de emissão</td><td>06</td><td>85</td><td>90</td><td>H</td></tr>
</table>

7.16.1 – OBSERVAÇÕES:

7.16.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.16.1.2 – Deve ser criado um registro tipo E16 para cada documento emitido, exceto para os documentos fiscais informados no registro tipo E14;

7.16.1.3 – Campo 05 - No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento;

7.16.1.4 – Campo 08 - Informar apenas no caso de Relatório Gerencial;

7.16.1.5 – Campo 09 - Informar apenas no caso de Comprovante Crédito ou Débito;

7.16.1.6 – Campo 10 - Informar apenas no caso de Redução Z;

7.16.1.7 – Campo 11 - Tabela de símbolos dos demais documentos emitidos pelo ECF:

| Documento | Símbolo |
| --- | --- |
| Leitura da Memória Fiscal | MF |
| Redução Z | RZ |
| Leitura X | LX |
| Conferência de Mesa | CM |
| Registro de Venda | RV |
| Comprovante de Crédito ou Débito | CC |
| Comprovante Não-Fiscal | CN |
| Comprovante Não-Fiscal Cancelamento | NC |
| Relatório Gerencial | RG |

7.17 - REGISTRO TIPO E17 – DETALHE DA REDUÇÃO Z – TOTALIZADORES NÃO FISCAIS

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E17"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>Totalizador não fiscal</td><td>Descrição do totalizador não fiscal</td><td>15</td><td>53</td><td>67</td><td>X</td></tr>
<tr><td>08</td><td>Valor acumulado</td><td>Valor acumulado no totalizador, relativo à respectiva Redução Z, com duas casas decimais.</td><td>13</td><td>68</td><td>80</td><td>N</td></tr>
</table>

7.17.1 – OBSERVAÇÕES:

7.17.1.1 – Deve ser criado um registro tipo E17 para cada totalizador não fiscal constante na Redução Z emitida pelo ECF;

7.17.1.2 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;

7.18 - REGISTRO TIPO E18 – DETALHE DA REDUÇÃO Z – MEIOS DE PAGAMENTO E TROCO

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E18"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>CRZ</td><td>Nº do Contador de Redução Z relativo à respectiva redução</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>Descrição</td><td>Descrição do totalizador de meio de pagamento ou troco.</td><td>15</td><td>53</td><td>67</td><td>X</td></tr>
<tr><td>08</td><td>Valor acumulado</td><td>Valor acumulado no totalizador, relativo à respectiva Redução Z, com duas casas decimais</td><td>13</td><td>68</td><td>80</td><td>N</td></tr>
</table>

7.18.1 – OBSERVAÇÕES:

7.18.1.1 – Deve ser criado um registro tipo E18 para cada totalizador de meio de pagamento constante na Redução Z emitida pelo ECF;

7.18.1.2 – Deve ser criado um registro tipo E18 para o totalizador de troco cuja descrição constante no campo 07 será “TROCO”;

7.18.1.3 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;

7.19 - REGISTRO TIPO E19 – DOCUMENTO NÃO FISCAL

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E19"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Nº de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Nº de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Nº do COO relativo ao respectivo documento</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>GNF (Geral Não Fiscal)</td><td>Nº do contador do respectivo documento emitido</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Data de início da emissão</td><td>Data de início da emissão do documento</td><td>08</td><td>59</td><td>66</td><td>D</td></tr>
<tr><td>09</td><td>Subtotal do Documento</td><td>Valor total do documento, com duas casas decimais.</td><td>14</td><td>67</td><td>80</td><td>N</td></tr>
<tr><td>10</td><td>Desconto sobre subtotal</td><td>Valor do desconto ou percentual aplicado sobre o valor do subtotal do documento, com duas casas decimais.</td><td>13</td><td>81</td><td>93</td><td>N</td></tr>
<tr><td>11</td><td>Indicador do tipo de desconto sobre subtotal</td><td>Informar “V” para valor monetário ou “P” para percentual</td><td>1</td><td>94</td><td>94</td><td>X</td></tr>
<tr><td>12</td><td>Acréscimo sobre subtotal</td><td>Valor do acréscimo ou percentual aplicado sobre o valor do subtotal do documento, com duas casas decimais.</td><td>13</td><td>95</td><td>107</td><td>N</td></tr>
<tr><td>13</td><td>Indicador do tipo de acréscimo sobre subtotal</td><td>Informar “V” para valor monetário ou “P” para percentual</td><td>1</td><td>108</td><td>108</td><td>X</td></tr>
<tr><td>14</td><td>Valor total líquido</td><td>Valor total do documento após desconto/acréscimo, com duas casas decimais</td><td>14</td><td>109</td><td>122</td><td>N</td></tr>
<tr><td>15</td><td>Indicador de cancelamento</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, o cancelamento do documento</td><td>01</td><td>123</td><td>123</td><td>X</td></tr>
<tr><td>16</td><td>Cancelamento de acréscimo no subtotal</td><td>Valor do cancelamento de acréscimo no subtotal</td><td>13</td><td>124</td><td>136</td><td>N</td></tr>
<tr><td>17</td><td>Ordem de aplicação de desconto e acréscimo</td><td>Indicador de ordem de aplicação de desconto e acréscimo em subtotal, sendo ‘D’ ou ‘A’ conforme tenha ocorrido primeiro desconto ou acréscimo, respectivamente</td><td>01</td><td>137</td><td>137</td><td>X</td></tr>
<tr><td>18</td><td>Nome do adquirente</td><td>Nome do adquirente das mercadorias ou serviços (consumidor)</td><td>40</td><td>138</td><td>177</td><td>X</td></tr>
<tr><td>19</td><td>CPF/CNPJ do adquirente</td><td>CPF ou CNPJ do adquirente das mercadorias ou serviços (consumidor) (somente números)</td><td>14</td><td>178</td><td>191</td><td>N</td></tr>
</table>

7.19.1 – OBSERVAÇÕES:

7.19.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.19.1.2 – Deve ser criado um registro tipo E19 para cada Comprovante Não Fiscal emitido pelo ECF. Não deve ser criado registro relativo a documento para cancelamento de documento anterior (vide item 7.19.1.6);

7.19.1.3 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento não fiscal;

7.19.1.4 – Campo 09: Não informar este campo caso ocorra o cancelamento do Comprovante Não Fiscal em emissão antes da impressão da totalização do documento;

7.19.1.5 – Campo 14: Não informar este campo caso ocorra o cancelamento do Comprovante Não Fiscal em emissão antes da impressão da totalização do documento;

7.19.1.6 – Campo 15: Caso tenha ocorrido o cancelamento do documento durante sua emissão ou imediatamente após por meio da emissão de documento para cancelamento de documento anterior, informar "S", caso contrário, informar "N";

7.20 - REGISTRO TIPO E20 – DETALHE DO DOCUMENTO NÃO FISCAL

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E20"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Número de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Número do COO relativo ao respectivo documento</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>GNF (Geral Não Fiscal)</td><td>Número do contador do respectivo documento emitido</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Número do item</td><td>Número do item registrado no documento</td><td>03</td><td>59</td><td>61</td><td>N</td></tr>
<tr><td>09</td><td>Denominação da operação</td><td>Denominação da operação não fiscal realizada</td><td>15</td><td>62</td><td>76</td><td>X</td></tr>
<tr><td>10</td><td>Valor da operação</td><td>Valor da operação não fiscal realizada, com duas casas decimais</td><td>13</td><td>77</td><td>89</td><td>N</td></tr>
<tr><td>11</td><td>Desconto sobre item</td><td>Valor do desconto incidente sobre o valor do item, com duas casas decimais</td><td>13</td><td>90</td><td>102</td><td>N</td></tr>
<tr><td>12</td><td>Acréscimo sobre item</td><td>Valor do acréscimo incidente sobre o valor do item, com duas casas decimais</td><td>13</td><td>103</td><td>115</td><td>N</td></tr>
<tr><td>13</td><td>Valor total líquido</td><td>Valor total líquido do item, com duas casas decimais</td><td>13</td><td>116</td><td>128</td><td>N</td></tr>
<tr><td>14</td><td>Indicador de cancelamento</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, o cancelamento</td><td>01</td><td>129</td><td>129</td><td>X</td></tr>
<tr><td>15</td><td>Cancelamento de acréscimo no item</td><td>Valor do cancelamento de acréscimo no item</td><td>13</td><td>130</td><td>142</td><td>N</td></tr>
</table>

7.20.1 – OBSERVAÇÕES:

7.20.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.20.1.2 – Deve ser criado um registro tipo E20 para cada item (operação não fiscal) registrado no documento emitido pelo ECF;

7.20.1.3 – Campo 05 - No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento;

7.21 - REGISTRO TIPO E21 – DETALHE DO CUPOM FISCAL E DO DOCUMENTO NÃO FISCAL – MEIO DE PAGAMENTO

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"E21"</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Número de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Número do COO relativo ao respectivo Cupom Fiscal ou Comprovante Não Fiscal</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>CCF</td><td>Número do Contador de Cupom Fiscal relativo ao respectivo Cupom Fiscal emitido</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>GNF</td><td>Número do Contador Geral Não Fiscal relativo ao respectivo Comprovante Não Fiscal emitido</td><td>06</td><td>59</td><td>64</td><td>N</td></tr>
<tr><td>09</td><td>Meio de pagamento</td><td>Descrição do totalizador parcial de meio de pagamento</td><td>15</td><td>65</td><td>79</td><td>X</td></tr>
<tr><td>10</td><td>Valor pago</td><td>Valor do pagamento efetuado, com duas casas decimais</td><td>13</td><td>80</td><td>92</td><td>N</td></tr>
<tr><td>11</td><td>Indicador de estorno</td><td>Informar "S" ou "N", conforme tenha ocorrido ou não, o estorno do pagamento, ou “P” para estorno parcial do pagamento</td><td>01</td><td>93</td><td>93</td><td>X</td></tr>
<tr><td>12</td><td>Valor estornado</td><td>Valor do estorno efetuado, com duas casas decimais</td><td>13</td><td>94</td><td>106</td><td>N</td></tr>
</table>

7.21.1 – OBSERVAÇÕES:

7.21.1.1 – Deve ser criado um registro tipo E21 para cada pagamento efetuado no respectivo Cupom Fiscal ou Comprovante Não Fiscal, inclusive quando houver posterior estorno do mesmo, podendo resultar em novo registro E21 com o meio de pagamento efetivado em substituição;

7.21.1.2 – Campo 05: No caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere a respectiva Redução Z;”.

**Art. 2º** Este ato institui a versão 01.00.00, para fins de geração do arquivo, do Ato COTEPE 17/04.

**Art. 3º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União.

MANUEL DOS ANJOS MARQUES TEIXEIRA
