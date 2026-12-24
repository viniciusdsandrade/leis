---
titulo: "Ato COTEPE/ICMS nº 48, de 24 de novembro de 2010"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "48"
data: 2010-11-24
ementa: "Altera o Ato COTEPE/ICMS 06/08 que dispõe sobre a análise de equipamento Emissor de Cupom Fiscal (ECF) e sobre a apuração de irregularidade no funcionamento de ECF."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 20.12.10."
data_publicacao: "2010-12-20"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2010/ac048_10"
sha256_html_fonte: "7ac6b0c4c47a55f3cf1d21f81bad0c14150a140c17fe2e7641f01dc6b77796ce"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 48, de 24 de novembro de 2010

ATO COTEPE/ICMS 48, DE 24 DE NOVEMBRO DE 2010

· Publicado no DOU de 20.12.10.

Altera o Ato COTEPE/ICMS 06/08 que dispõe sobre a análise de equipamento Emissor de Cupom Fiscal (ECF) e sobre a apuração de irregularidade no funcionamento de ECF.

O **Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, torna público que a Comissão, na sua 143ª reunião ordinária, realizada nos dias 23 a 25 de Novembro de 2010, em Brasília, DF, aprovou as seguintes alterações do Ato COTEPE/ICMS 06/08 , de 14 de abril de 2008:

**Art. 1º** O Ato COTEPE/ICMS 06/08 fica acrescido do Anexo X com a redação que se segue:

## ANEXO X — DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO TEXTO DE QUE TRATA O ALÍNEA D DO INCISO I DA CLÁUSULA NONA DO CONVÊNIO ICMS 15/08

(REQUISITO IX)

1 - LOCAL DE GRAVAÇÃO:

1.1 - O arquivo deverá ser gravado em disco rígido do computador do usuário, devendo o programa aplicativo informar o local da gravação.

2 - REGISTROS:

2.1 - Tipo: texto não delimitado;

2.2 - Tamanho: indeterminado, acrescido de CR/LF (Carriage return/Line feed) ao final de cada registro;

2.3 - Organização: seqüencial;

2.4 - Codificação: ASCII.

3 - FORMATO DOS CAMPOS:

3.1 - Numérico (N): sem sinal, não compactado, alinhado à direita, suprimidos a vírgula e os pontos decimais, com as posições não significativas zeradas;

3.2 - Alfanumérico (X): alinhado à esquerda, com as posições não significativas em branco;

3.3 - Data (D): somente os algarismos da data, no formato (AAAAMMDD);

3.4 - Hora (H): somente os algarismos da hora, no formato (HHMMSS).

4 - PREENCHIMENTOS DOS CAMPOS

4.1 - Numérico: na ausência de informação, os campos deverão ser preenchidos com zeros.

4.2 - Alfanumérico: na ausência de informação, os campos deverão ser preenchidos com brancos.

5 - ESTRUTURA DO ARQUIVO:

5.1 - O arquivo compõe-se do seguintes tipos de registros:

5.1.1 - Registro tipo N1 - Identificação do desenvovledor do PAF-ECF;

5.1.1 - Registro tipo N2 - Identificação do PAF-ECF;

5.1.2 - Registro tipo N3 - Relação dos arquivos executáveis e seus códigos de autenticação (MD5);

5.1.3 - Registro N9 - Totalização de Registros;

6 - MONTAGEM DO ARQUIVO ELETRÔNICO:

6.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, na seqüência indicada e classificados em ordem ascendente de acordo com o campo de classificação abaixo:

| Tipo de Registro | Nome do Registro | Denominação dos Campos de Classificação | A/D\* |
| --- | --- | --- | --- |
| N1 | Identificação do desenvolvedor do PAF-ECF | 1º registro (único) | ------ |
| N2 | Identificação do PAF-ECF | 2º registro (único) | ------ |
| N3 | Relação dos arquivos executáveis e seus códigos de autenticação (MD5) | Nome e extensão do arquivo executável<br>Código de autenticação (MD5) | A |
| N9 | Totalização de registros | Penúltimo registro (único) | ------ |

\* A indicação “A/D” significa ascendente/descendente

7 - ESTRUTURA DOS REGISTROS:

7.1 - REGISTRO TIPO N1 - IDENTIFICAÇÃO DO DESENVOLVEDOR DO PAF-ECF:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“N1”</td><td>02</td><td>1</td><td>2</td><td>X</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ do desenvolvedor do PAF-ECF</td><td>14</td><td>3</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Inscrição Estadual</td><td>Inscrição Estadual do desenvolvedor</td><td>14</td><td>17</td><td>30</td><td>X</td></tr>
<tr><td>04</td><td>Inscrição Municipal</td><td>Inscrição Municipal do desenvolvedor</td><td>14</td><td>31</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Razão Social</td><td>Razão Social do estabelecimento</td><td>50</td><td>45</td><td>94</td><td>X</td></tr>
</table>

7.1.1 - OBSERVAÇÕES:

7.1.1.1 - Deve ser criado somente um registro tipo N1 para cada arquivo;

7.1.1.2 - Campos 02 a 04: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.1.1.3 - Campos 03, 04 e 05 deve ser preenchido em maiúsculas e sem acentuação gráfica.

7.2 - REGISTRO TIPO N2 - IDENTIFICAÇÃO DO PAF-ECF:

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“N2”</td><td>02</td><td>1</td><td>2</td><td>X</td></tr>
<tr><td>02</td><td>Laudo do PAF-ECF</td><td>Número do Laudo de Análise Funcional</td><td>10</td><td>3</td><td>12</td><td>X</td></tr>
<tr><td>03</td><td>Nome do PAF-ECF</td><td>Nome do aplicativo indicado no Laudo de Análise Técnica</td><td>50</td><td>13</td><td>62</td><td>X</td></tr>
<tr><td>04</td><td>Versão do PAF-ECF</td><td>Versão atual do aplicativo indicado no Laudo de Análise Técnica</td><td>10</td><td>63</td><td>72</td><td>X</td></tr>
</table>

7.2.1 - OBSERVAÇÕES:

7.2.1.1 - Campos 02, 03 e 04 devem ser preenchidos em maiúsculas e sem acentuação gráfica.

7.3 - REGISTRO TIPO N3 - RELAÇÃO DOS EXECUTÁVEIS E SEUS CÓDIGOS DE AUTENTICAÇÃO (MD5):

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo de registro</td><td>“N3”</td><td>02</td><td>1</td><td>2</td><td>X</td></tr>
<tr><td>02</td><td>Nome do arquivo</td><td>Nome do arquivo executável</td><td>50</td><td>3</td><td>52</td><td>X</td></tr>
<tr><td>03</td><td>Código de autenticação (MD-5)</td><td>Código de autenticação (MD-5)</td><td>32</td><td>53</td><td>84</td><td>X</td></tr>
</table>

7.3.1 - OBSERVAÇÕES:

7.3.1.1 - Deve ser criado um registro tipo N3 para cada arquivo executável usado pelo PAF-ECF e identificado no seu Laudo de Análise Funcional;

7.3.1.2 - Campo 02: Informar o nome do arquivo executável e sua extensão separados por um ponto, sem incluir a pasta ou diretório onde ele está armazenado.

7.3.1.3 - Campos 02 e 03 devem ser preenchidos em maiúsculas e sem acentuação gráfica.

7.4. REGISTRO TIPO N9 - TOTALIZAÇÃO DO ARQUIVO

<table>
<tr><td>Nº</td><td>Denominação do campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“N9”</td><td>02</td><td>01</td><td>02</td><td>N</td></tr>
<tr><td>02</td><td>CNPJ/MF</td><td>CNPJ do desenvolvedor do PAF-ECF</td><td>14</td><td>03</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Inscrição Estadual</td><td>Inscrição Estadual do desenvolvedor do PAF-ECF</td><td>14</td><td>17</td><td>30</td><td>X</td></tr>
<tr><td>04</td><td>Total de registros tipo N3</td><td>Quantidade de registros tipo N3 informados no arquivo</td><td>06</td><td>31</td><td>36</td><td>N</td></tr>
</table>

7.4.1 - OBSERVAÇÕES:

7.4.1.2 - Campos 02 e 03: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.4.1.3 - Campo 03: deve ser preenchido em maiúsculas.

**Art. 2º** - Este Ato entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao da publicação.

MANUEL DOS ANJOS MARQUES TEIXEIRA
