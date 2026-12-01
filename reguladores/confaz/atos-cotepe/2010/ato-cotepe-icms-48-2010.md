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

<table><tr><td>      <p>       Tipo de Registro      </p>     </td>     <td>      <p>       Nome do Registro      </p>     </td>     <td>      <p>       Denominação dos Campos de Classificação      </p>     </td>     <td>      <p>       A/D*      </p>     </td>    </tr><tr><td>      <p>       N1      </p>     </td>     <td>      <p>       Identificação do desenvolvedor do PAF-ECF      </p>     </td>     <td>      <p>       1º registro (único)      </p>     </td>     <td>      <p>       ------      </p>     </td>    </tr><tr><td>      <p>       N2      </p>     </td>     <td>      <p>       Identificação do PAF-ECF      </p>     </td>     <td>      <p>       2º registro (único)      </p>     </td>     <td>      <p>       ------      </p>     </td>    </tr><tr><td>      <p>       N3      </p>     </td>     <td>      <p>       Relação dos arquivos executáveis e seus códigos de    autenticação (MD5)      </p>     </td>     <td>      <p>       Nome e extensão do arquivo executável      </p>      <p>       Código de autenticação (MD5)      </p>     </td>     <td>      <p>       A      </p>     </td>    </tr><tr><td>      <p>       N9      </p>     </td>     <td>      <p>       Totalização de registros      </p>     </td>     <td>      <p>       Penúltimo registro (único)      </p>     </td>     <td>      <p>       ------      </p>     </td>    </tr></table>

\* A indicação “A/D” significa ascendente/descendente

7 - ESTRUTURA DOS REGISTROS:

7.1 - REGISTRO TIPO N1 - IDENTIFICAÇÃO DO DESENVOLVEDOR DO PAF-ECF:

<table><tr><td>      <p>       Nº      </p>     </td>     <td>      <p>       Denominação do Campo      </p>     </td>     <td>      <p>       Conteúdo      </p>     </td>     <td>      <p>       Tamanho      </p>     </td>     <td colspan="2">      <p>       Posição      </p>     </td>     <td>      <p>       Formato      </p>     </td>    </tr><tr><td>      <p>       01      </p>     </td>     <td>      <p>       Tipo de registro      </p>     </td>     <td>      <p>       “N1”      </p>     </td>     <td>      <p>       02      </p>     </td>     <td>      <p>       1      </p>     </td>     <td>      <p>       2      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       02      </p>     </td>     <td>      <p>       CNPJ      </p>     </td>     <td>      <p>       CNPJ do desenvolvedor do PAF-ECF      </p>     </td>     <td>      <p>       14      </p>     </td>     <td>      <p>       3      </p>     </td>     <td>      <p>       16      </p>     </td>     <td>      <p>       N      </p>     </td>    </tr><tr><td>      <p>       03      </p>     </td>     <td>      <p>       Inscrição Estadual      </p>     </td>     <td>      <p>       Inscrição Estadual do desenvolvedor      </p>     </td>     <td>      <p>       14      </p>     </td>     <td>      <p>       17      </p>     </td>     <td>      <p>       30      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       04      </p>     </td>     <td>      <p>       Inscrição Municipal      </p>     </td>     <td>      <p>       Inscrição Municipal do desenvolvedor      </p>     </td>     <td>      <p>       14      </p>     </td>     <td>      <p>       31      </p>     </td>     <td>      <p>       44      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       05      </p>     </td>     <td>      <p>       Razão Social      </p>     </td>     <td>      <p>       Razão Social do estabelecimento      </p>     </td>     <td>      <p>       50      </p>     </td>     <td>      <p>       45      </p>     </td>     <td>      <p>       94      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr></table>

7.1.1 - OBSERVAÇÕES:

7.1.1.1 - Deve ser criado somente um registro tipo N1 para cada arquivo;

7.1.1.2 - Campos 02 a 04: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição;

7.1.1.3 - Campos 03, 04 e 05 deve ser preenchido em maiúsculas e sem acentuação gráfica.

7.2 - REGISTRO TIPO N2 - IDENTIFICAÇÃO DO PAF-ECF:

<table><tr><td>      <p>       Nº      </p>     </td>     <td>      <p>       Denominação do Campo      </p>     </td>     <td>      <p>       Conteúdo      </p>     </td>     <td>      <p>       Tamanho      </p>     </td>     <td colspan="2">      <p>       Posição      </p>     </td>     <td>      <p>       Formato      </p>     </td>    </tr><tr><td>      <p>       01      </p>     </td>     <td>      <p>       Tipo de registro      </p>     </td>     <td>      <p>       “N2”      </p>     </td>     <td>      <p>       02      </p>     </td>     <td>      <p>       1      </p>     </td>     <td>      <p>       2      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       02      </p>     </td>     <td>      <p>       Laudo do PAF-ECF      </p>     </td>     <td>      <p>       Número do Laudo de Análise Funcional      </p>     </td>     <td>      <p>       10      </p>     </td>     <td>      <p>       3      </p>     </td>     <td>      <p>       12      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       03      </p>     </td>     <td>      <p>       Nome do PAF-ECF      </p>     </td>     <td>      <p>       Nome do aplicativo indicado no Laudo de Análise    Técnica      </p>     </td>     <td>      <p>       50      </p>     </td>     <td>      <p>       13      </p>     </td>     <td>      <p>       62      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       04      </p>     </td>     <td>      <p>       Versão do PAF-ECF      </p>     </td>     <td>      <p>       Versão atual do aplicativo indicado no Laudo de    Análise Técnica      </p>     </td>     <td>      <p>       10      </p>     </td>     <td>      <p>       63      </p>     </td>     <td>      <p>       72      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr></table>

7.2.1 - OBSERVAÇÕES:

7.2.1.1 - Campos 02, 03 e 04 devem ser preenchidos em maiúsculas e sem acentuação gráfica.

7.3 - REGISTRO TIPO N3 - RELAÇÃO DOS EXECUTÁVEIS E SEUS CÓDIGOS DE AUTENTICAÇÃO (MD5):

<table><tr><td>      <p>       Nº      </p>     </td>     <td>      <p>       Denominação do Campo      </p>     </td>     <td>      <p>       Conteúdo      </p>     </td>     <td>      <p>       Tamanho      </p>     </td>     <td colspan="2">      <p>       Posição      </p>     </td>     <td>      <p>       Formato      </p>     </td>    </tr><tr><td>      <p>       01      </p>     </td>     <td>      <p>       Tipo de registro      </p>     </td>     <td>      <p>       “N3”      </p>     </td>     <td>      <p>       02      </p>     </td>     <td>      <p>       1      </p>     </td>     <td>      <p>       2      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       02      </p>     </td>     <td>      <p>       Nome do arquivo      </p>     </td>     <td>      <p>       Nome do arquivo executável      </p>     </td>     <td>      <p>       50      </p>     </td>     <td>      <p>       3      </p>     </td>     <td>      <p>       52      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       03      </p>     </td>     <td>      <p>       Código de autenticação (MD-5)      </p>     </td>     <td>      <p>       Código de autenticação (MD-5)      </p>     </td>     <td>      <p>       32      </p>     </td>     <td>      <p>       53      </p>     </td>     <td>      <p>       84      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr></table>

7.3.1 - OBSERVAÇÕES:

7.3.1.1 - Deve ser criado um registro tipo N3 para cada arquivo executável usado pelo PAF-ECF e identificado no seu Laudo de Análise Funcional;

7.3.1.2 - Campo 02: Informar o nome do arquivo executável e sua extensão separados por um ponto, sem incluir a pasta ou diretório onde ele está armazenado.

7.3.1.3 - Campos 02 e 03 devem ser preenchidos em maiúsculas e sem acentuação gráfica.

7.4. REGISTRO TIPO N9 - TOTALIZAÇÃO DO ARQUIVO

<table><tr><td>      <p>       Nº      </p>     </td>     <td>      <p>       Denominação do campo      </p>     </td>     <td>      <p>       Conteúdo      </p>     </td>     <td>      <p>       Tamanho      </p>     </td>     <td colspan="2">      <p>       Posição      </p>     </td>     <td>      <p>       Formato      </p>     </td>    </tr><tr><td>      <p>       01      </p>     </td>     <td>      <p>       Tipo      </p>     </td>     <td>      <p>       “N9”      </p>     </td>     <td>      <p>       02      </p>     </td>     <td>      <p>       01      </p>     </td>     <td>      <p>       02      </p>     </td>     <td>      <p>       N      </p>     </td>    </tr><tr><td>      <p>       02      </p>     </td>     <td>      <p>       CNPJ/MF      </p>     </td>     <td>      <p>       CNPJ do desenvolvedor do PAF-ECF      </p>     </td>     <td>      <p>       14      </p>     </td>     <td>      <p>       03      </p>     </td>     <td>      <p>       16      </p>     </td>     <td>      <p>       N      </p>     </td>    </tr><tr><td>      <p>       03      </p>     </td>     <td>      <p>       Inscrição Estadual      </p>     </td>     <td>      <p>       Inscrição Estadual do desenvolvedor do PAF-ECF      </p>     </td>     <td>      <p>       14      </p>     </td>     <td>      <p>       17      </p>     </td>     <td>      <p>       30      </p>     </td>     <td>      <p>       X      </p>     </td>    </tr><tr><td>      <p>       04      </p>     </td>     <td>      <p>       Total de registros tipo N3      </p>     </td>     <td>      <p>       Quantidade de registros tipo N3 informados no arquivo      </p>     </td>     <td>      <p>       06      </p>     </td>     <td>      <p>       31      </p>     </td>     <td>      <p>       36      </p>     </td>     <td>      <p>       N      </p>     </td>    </tr></table>

7.4.1 - OBSERVAÇÕES:

7.4.1.2 - Campos 02 e 03: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.4.1.3 - Campo 03: deve ser preenchido em maiúsculas.

**Art. 2º** - Este Ato entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao da publicação.

MANUEL DOS ANJOS MARQUES TEIXEIRA
