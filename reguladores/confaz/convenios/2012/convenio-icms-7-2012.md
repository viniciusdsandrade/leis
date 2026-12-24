---
titulo: "Convênio ICMS nº 7, de 13 de março de 2012"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "7"
data: 2012-03-13
ementa: "Altera o Anexo Único do Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 15.03.12, pelo Despacho 37/12 ."
data_publicacao: "2012-03-15"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2012/CV007_12"
sha256_html_fonte: "24bf7e50d920115310e57777eb821cfc77aebeb8d7312165386851d2948cd718"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 7, de 13 de março de 2012

CONVÊNIO ICMS 7, DE 13 DE MARÇO DE 2012

Publicado no DOU de 15.03.12, pelo Despacho 37/12 .

Altera o Anexo Único do Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica.

**O Conselho Nacional de Política Fazendária - CONFAZ,** na sua 172ª reunião extraordinária, realizada em Brasília, DF, no dia 13 de março de 2012, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte

C O N V Ê N I O

**Cláusula primeira** Os dispositivos adiante indicados do Anexo Único do Convênio ICMS 115/03 , de 12 de dezembro de 2003, passam a vigorar com a seguinte redação:

I - o item 4.1.3:

“4.1.3. Tamanho do registro: 258 bytes para os arquivos MESTRE DE DOCUMENTO FISCAL e DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL, 254 bytes para o arquivo ITEM DE DOCUMENTO FISCAL e 797 bytes para o arquivo CONTROLE E IDENTIFICAÇÃO, acrescidos de CR/LF (Carriage Return/Line Feed) ao final de cada registro;”

II - o item 5.1:

“5.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, classificadas pelo número do documento fiscal, em ordem crescente:

<table>
<tr><td rowspan="2">Nº</td><td rowspan="2">Conteúdo</td><td rowspan="2">Tam.</td><td colspan="2">Posição</td><td rowspan="2">Formato</td></tr>
<tr><td>Inicial</td><td>Final</td></tr>
<tr><td>1</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>2</td><td>IE</td><td>14</td><td>15</td><td>28</td><td>X</td></tr>
<tr><td>3</td><td>Razão Social</td><td>35</td><td>29</td><td>63</td><td>X</td></tr>
<tr><td>4</td><td>UF</td><td>2</td><td>64</td><td>65</td><td>X</td></tr>
<tr><td>5</td><td>Classe de Consumo ou Tipo de Assinante</td><td>1</td><td>66</td><td>66</td><td>N</td></tr>
<tr><td>6</td><td>Fase ou Tipo de Utilização</td><td>1</td><td>67</td><td>67</td><td>N</td></tr>
<tr><td>7</td><td>Grupo de Tensão</td><td>2</td><td>68</td><td>69</td><td>N</td></tr>
<tr><td>8</td><td>Código de Identificação do consumidor ou assinante</td><td>12</td><td>70</td><td>81</td><td>X</td></tr>
<tr><td>9</td><td>Data de emissão</td><td>8</td><td>82</td><td>89</td><td>N</td></tr>
<tr><td>10</td><td>Modelo</td><td>2</td><td>90</td><td>91</td><td>N</td></tr>
<tr><td>11</td><td>Série</td><td>3</td><td>92</td><td>94</td><td>X</td></tr>
<tr><td>12</td><td>Número</td><td>9</td><td>95</td><td>103</td><td>N</td></tr>
<tr><td>13</td><td>Código de Autenticação Digital documento fiscal</td><td>32</td><td>104</td><td>135</td><td>X</td></tr>
<tr><td>14</td><td>Valor Total (com 2 decimais)</td><td>12</td><td>136</td><td>147</td><td>N</td></tr>
<tr><td>15</td><td>BC ICMS (com 2 decimais)</td><td>12</td><td>148</td><td>159</td><td>N</td></tr>
<tr><td>16</td><td>ICMS destacado (com 2 decimais)</td><td>12</td><td>160</td><td>171</td><td>N</td></tr>
<tr><td>17</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>12</td><td>172</td><td>183</td><td>N</td></tr>
<tr><td>18</td><td>Outros valores (com 2 decimais)</td><td>12</td><td>184</td><td>195</td><td>N</td></tr>
<tr><td>19</td><td>Situação do documento</td><td>1</td><td>196</td><td>196</td><td>X</td></tr>
<tr><td>20</td><td>Ano e Mês de referência de apuração</td><td>4</td><td>197</td><td>200</td><td>N</td></tr>
<tr><td>21</td><td>Referência ao item da NF</td><td>9</td><td>201</td><td>209</td><td>N</td></tr>
<tr><td>22</td><td>Número do terminal telefônico ou Número da conta de consumo</td><td>12</td><td>210</td><td>221</td><td>X</td></tr>
<tr><td>23</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>222</td><td>226</td><td>X</td></tr>
<tr><td>24</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>227</td><td>258</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>258</td><td></td><td></td><td></td></tr>
</table>

III - o item 5.2.4.4:

“5.2.4.4. Campo 22 - Informar a localidade de registro e o número do terminal/aparelho telefônico no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN”, o número de identificação do terminal/aparelho telefônico. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”. Quando se tratar de Nota Fiscal/Conta de Energia Elétrica, informar o número da conta de consumo e nos demais casos deixar em branco;”

IV - o item 7.1:

“7.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, devendo ser apresentado um registro para cada documento fiscal contido no Arquivo MESTRE DE DOCUMENTO FISCAL:

<table>
<tr><td rowspan="2">Nº</td><td rowspan="2">Conteúdo</td><td rowspan="2">Tam.</td><td colspan="2">Posição</td><td rowspan="2">Formato</td></tr>
<tr><td>Inicial</td><td>Final</td></tr>
<tr><td>1</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>2</td><td>IE</td><td>14</td><td>15</td><td>28</td><td>X</td></tr>
<tr><td>3</td><td>Razão Social</td><td>35</td><td>29</td><td>63</td><td>X</td></tr>
<tr><td>4</td><td>Logradouro</td><td>45</td><td>64</td><td>108</td><td>X</td></tr>
<tr><td>5</td><td>Número</td><td>5</td><td>109</td><td>113</td><td>N</td></tr>
<tr><td>6</td><td>Complemento</td><td>15</td><td>114</td><td>128</td><td>X</td></tr>
<tr><td>7</td><td>CEP</td><td>8</td><td>129</td><td>136</td><td>N</td></tr>
<tr><td>8</td><td>Bairro</td><td>15</td><td>137</td><td>151</td><td>X</td></tr>
<tr><td>9</td><td>Município</td><td>30</td><td>152</td><td>181</td><td>X</td></tr>
<tr><td>10</td><td>UF</td><td>2</td><td>182</td><td>183</td><td>X</td></tr>
<tr><td>11</td><td>Telefone de contato</td><td>12</td><td>184</td><td>195</td><td>N</td></tr>
<tr><td>12</td><td>Código de Identificação do consumidor ou assinante</td><td>12</td><td>196</td><td>207</td><td>X</td></tr>
<tr><td>13</td><td>Número do terminal telefônico ou Número da conta de consumo</td><td>12</td><td>208</td><td>219</td><td>X</td></tr>
<tr><td>14</td><td>UF de habilitação do terminal telefônico</td><td>2</td><td>220</td><td>221</td><td>X</td></tr>
<tr><td>15</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>222</td><td>226</td><td>X</td></tr>
<tr><td>16</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>227</td><td>258</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>258</td><td></td><td></td><td></td></tr>
</table>

V - o item 7.2.1.11:

“7.2.1.11. Campo 11 - Informar a localidade de registro e o número do telefone de contato no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN” o número de identificação do terminal/aparelho telefônico. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”;“

VI - o item 7.2.1.13:

“7.2.1.13. Campo 13 - Informar a localidade de registro e o número do terminal/aparelho telefônico no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN” o número de identificação do terminal/aparelho telefônico. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”. Quando se tratar de Nota Fiscal/Conta de Energia Elétrica, informar o número da conta de consumo, nos demais casos deixar em branco;”

**Cláusula segunda** Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do mês de julho de 2012.
