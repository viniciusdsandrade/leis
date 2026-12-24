---
titulo: "Ato Declaratório Executivo Cotec nº 1, de 18 de fevereiro de 2005"
orgao: "Coordenação-Geral de Tecnologia da Informação"
tipo: "Ato Declaratório Executivo"
numero: "1"
data: "2005-02-18"
revogada: false
evidencia_revogacao: "vigente:true"
vigente_fonte: true
versao_texto: "publicação original — visão original da fonte"
publicacao: "Publicado(a) no DOU de 22/02/2005, página 10"
data_publicacao: "2005-02-22"
fonte: "https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/3133/visao/original"
fonte_api: "https://normasinternet2.receita.fazenda.gov.br/api/consulta-externa/ato/3133/visao/original"
fonte_indice: "https://normas.receita.fazenda.gov.br/api/indexacao/ato/pesquisar"
id_rfb: "3133"
sha256_texto: "9c6337858f9a2eb6ecf5c14fbbe7ef2e176bf92d74792ddac2b4b77232fbdcfc"
baixado_em: "2026-10-21"
---
# Ato Declaratório Executivo Cotec nº 1, de 18 de fevereiro de 2005

"Define leiaute de campos reservados descritos nas instruções de importação no ajuda do programa DCTF Mensal versão 1.0."

O COORDENADOR-GERAL DE TECNOLOGIA E SEGURANÇA DA INFORMAÇÃO, no uso de suas atribuições e considerando o disposto na Instrução Normativa SRF nº 503, de 02 de fevereiro de 2005, declara:

**Art. 1º** Os campos Reservados de números 18 e 19, do registro Header da Declaração, descritos nas instruções de importação no ajuda do programa DCTF Mensal versão 1.0, seguirão o leiaute anexo neste ato declaratório;

VICTOR MARCOS ALMEIDA MACHADO

## ANEXO

DCTF Mensal 1.0 Header da Declaração Ordem Campo Início Fim Tamanho Formato 01 Sistema 1 5 5 X 02 Reservado 6 8 3 X 03 Reservado 9 12 4 Branco(s) 04 Ano de Competência da Declaração 13 16 4 N 05 Reservado 17 20 4 Zero(s) 06 Tipo de Declaração 21 21 1 N 07 CNPJ do Contribuinte 22 35 14 CNPJ 08 Reservado 36 36 1 Zero(s) 09 Versão 37 39 3 N 10 Nome Empresarial 40 99 60 X 11 UF Domicílio 100 101 2 X 12 Reservado 102 111 10 Zero(s) 13 Reservado 11 2 112 1 Zero(s) 14 Situação 11 3 114 2 N 15 Ano de Competência da Declaração 115 118 4 N 16 Mês de Competência da Declaração 119 120 2 N 17 Reservado 121 131 11 Zero(s) 18 Período Base Inicial 132 139 8 DATA 19 Período Base Final 140 147 8 DATA 20 Data de Ocorrência do Evento 148 155 8 DATA 21 Reservado 156 156 1 Zero(s) 22 Reservado 157 157 1 Zero(s) 23 Reservado 158 238 81 X 24 Reservado 239 248 10 Zero(s) 25 Delimitador de Registro 249 250 2 EOL Ordem Observações 01 Constante "DCTFM" 02 Preencher com brancos 04 AAAA, onde: AAAA - Ano do fato gerador 06 "0" - Original "1" - Retificadora 09 Constante preencher com "100" 10 Obrigatório Tamanho mínimo de 3 posições e não pode conter somente dígitos 11 Obrigatório e válido 14 " 00" - Normal " 01" - Extinção " 02" - Fusão " 03" - Incorporação/ Incorporada " 04" - Incorporação/ Incorporadora " 05" - Cisão Total " 06" - Cisão Parcial 15 AAAA, onde: AAAA - Ano do fato gerador 18 DDMMAAAA válida 19 DDMMAAAA válida 20 DDMMAAAA válida Se Situação = " 0" , preencher com zeros

<table>
<tr><td colspan="2"></td><td colspan="2"></td><td colspan="3">DCTF Mensal 1.0</td></tr>
<tr><td colspan="2">Header da Declaração</td><td colspan="2"></td><td colspan="3"></td></tr>
<tr><td>Ordem</td><td colspan="2">Campo</td><td>Início</td><td>Fim</td><td>Tamanho</td><td>Formato</td></tr>
<tr><td>01</td><td colspan="2">Sistema</td><td>1</td><td>5</td><td>5</td><td>X</td></tr>
<tr><td>02</td><td colspan="2">Reservado</td><td>6</td><td>8</td><td>3</td><td>X</td></tr>
<tr><td>03</td><td colspan="2">Reservado</td><td>9</td><td>12</td><td>4</td><td>Branco(s)</td></tr>
<tr><td>04</td><td colspan="2">Ano de Competência da Declaração</td><td>13</td><td>16</td><td>4</td><td>N</td></tr>
<tr><td>05</td><td colspan="2">Reservado</td><td>17</td><td>20</td><td>4</td><td>Zero(s)</td></tr>
<tr><td>06</td><td colspan="2">Tipo de Declaração</td><td>21</td><td>21</td><td>1</td><td>N</td></tr>
<tr><td>07</td><td colspan="2">CNPJ do Contribuinte</td><td>22</td><td>35</td><td>14</td><td>CNPJ</td></tr>
<tr><td>08</td><td colspan="2">Reservado</td><td>36</td><td>36</td><td>1</td><td>Zero(s)</td></tr>
<tr><td>09</td><td colspan="2">Versão</td><td>37</td><td>39</td><td>3</td><td>N</td></tr>
<tr><td>10</td><td colspan="2">Nome Empresarial</td><td>40</td><td>99</td><td>60</td><td>X</td></tr>
<tr><td>11</td><td colspan="2">UF Domicílio</td><td>100</td><td>101</td><td>2</td><td>X</td></tr>
<tr><td>12</td><td colspan="2">Reservado</td><td>102</td><td>111</td><td>10</td><td>Zero(s)</td></tr>
<tr><td>13</td><td colspan="2">Reservado</td><td>11 2</td><td>112</td><td>1</td><td>Zero(s)</td></tr>
<tr><td>14</td><td colspan="2">Situação</td><td>11 3</td><td>114</td><td>2</td><td>N</td></tr>
<tr><td>15</td><td colspan="2">Ano de Competência da Declaração</td><td>115</td><td>118</td><td>4</td><td>N</td></tr>
<tr><td>16</td><td colspan="2">Mês de Competência da Declaração</td><td>119</td><td>120</td><td>2</td><td>N</td></tr>
<tr><td>17</td><td colspan="2">Reservado</td><td>121</td><td>131</td><td>11</td><td>Zero(s)</td></tr>
<tr><td>18</td><td colspan="2">Período Base Inicial</td><td>132</td><td>139</td><td>8</td><td>DATA</td></tr>
<tr><td>19</td><td colspan="2">Período Base Final</td><td>140</td><td>147</td><td>8</td><td>DATA</td></tr>
<tr><td>20</td><td colspan="2">Data de Ocorrência do Evento</td><td>148</td><td>155</td><td>8</td><td>DATA</td></tr>
<tr><td>21</td><td colspan="2">Reservado</td><td>156</td><td>156</td><td>1</td><td>Zero(s)</td></tr>
<tr><td>22</td><td colspan="2">Reservado</td><td>157</td><td>157</td><td>1</td><td>Zero(s)</td></tr>
<tr><td>23</td><td colspan="2">Reservado</td><td>158</td><td>238</td><td>81</td><td>X</td></tr>
<tr><td>24</td><td colspan="2">Reservado</td><td>239</td><td>248</td><td>10</td><td>Zero(s)</td></tr>
<tr><td>25</td><td colspan="2">Delimitador de Registro</td><td>249</td><td>250</td><td>2</td><td>EOL</td></tr>
<tr><td>Ordem</td><td colspan="2">Observações</td><td></td><td></td><td></td><td></td></tr>
<tr><td>01</td><td colspan="2">Constante "DCTFM"</td><td></td><td></td><td></td><td></td></tr>
<tr><td>02</td><td colspan="2">Preencher com brancos</td><td></td><td></td><td></td><td></td></tr>
<tr><td>04</td><td colspan="2">AAAA, onde:</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">AAAA - Ano do fato gerador</td><td></td><td></td><td></td><td></td></tr>
<tr><td>06</td><td colspan="2">"0" - Original</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">"1" - Retificadora</td><td></td><td></td><td></td><td></td></tr>
<tr><td>09</td><td colspan="2">Constante preencher com "100"</td><td></td><td></td><td></td><td></td></tr>
<tr><td>10</td><td colspan="2">Obrigatório</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="6">Tamanho mínimo de 3 posições e não pode conter somente dígitos</td></tr>
<tr><td>11</td><td colspan="6">Obrigatório e válido</td></tr>
<tr><td>14</td><td colspan="6">" 00" - Normal</td></tr>
<tr><td></td><td colspan="6">" 01" - Extinção</td></tr>
<tr><td></td><td colspan="6">" 02" - Fusão</td></tr>
<tr><td></td><td colspan="6">" 03" - Incorporação/ Incorporada</td></tr>
<tr><td></td><td colspan="6">" 04" - Incorporação/ Incorporadora</td></tr>
<tr><td></td><td colspan="6">" 05" - Cisão Total</td></tr>
<tr><td></td><td colspan="6">" 06" - Cisão Parcial</td></tr>
<tr><td>15</td><td colspan="6">AAAA, onde:</td></tr>
<tr><td></td><td colspan="6">AAAA - Ano do fato gerador</td></tr>
<tr><td>18</td><td colspan="6">DDMMAAAA válida</td></tr>
<tr><td>19</td><td colspan="6">DDMMAAAA válida</td></tr>
<tr><td>20</td><td colspan="6">DDMMAAAA válida</td></tr>
<tr><td></td><td colspan="6">Se Situação = " 0" , preencher com zeros</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
