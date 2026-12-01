---
titulo: "Ato COTEPE/ICMS nº 25, de 8 de junho de 2004"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "25"
data: 2004-06-08
ementa: "Dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01."
revogada: true
situacao_fonte: "Revogado pelo Conv. ICMS 09/09, efeitos a partir de 01.05.09."
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 15.06.04."
data_publicacao: "2004-06-15"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2004/ac025_04"
sha256_html_fonte: "a14ca88c7800030f8a7f4bcc9273c9aabb747d838fa3b3e0ea80c0c13ad68fda"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 25, de 8 de junho de 2004

ATO COTEPE/ICMS N° 25, DE 8 DE JUNHO DE 2004

· Publicado no DOU de 15.06.04.

· Alterado pelos Atos COTEPE/ICMS 3 4 / 0 4 , 09/06 , 06/08 .

· Ver o Despacho 13/06 .

· Revogado pelo Conv. ICMS 09/09 , efeitos a partir de 01.05.09.

Dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, informa que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS), na sua 117ª reunião ordinária realizada nos dias 1º a 3 de junho de 2004, aprovou as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01.

**Art. 1º** Ficam aprovados os Anexos I e II contendo as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01.

**Art. 2º** Este Ato entra em vigor na data de sua publicação no Diário Oficial da União.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ

Revogado o Anexo I pelo Ato COTEPE/ICMS 06/08, efeitos a partir de 01.07.08.

Redação original, efeitos até 30.06.08.

## ANEXO I — DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE O INCISO X DA CLÁUSULA OCTAGÉSIMA SEXTA DO CONVÊNIO ICMS 85/01

1 - LOCAL DE GRAVAÇÃO:

1.1 - O arquivo deverá ser gravado em disco rígido do computador, ou disco flexível do usuário, devendo o programa aplicativo informar o local da gravação.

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

5.1 - O arquivo compõe-se dos seguintes tipos de registros:

5.1.1 - Registro tipo P1 - Identificação do estabelecimento usuário do ECF;

5.1.2 - Registro tipo P2 - Relação das mercadorias e serviços.

6 - MONTAGEM DO ARQUIVO ELETRÔNICO:

6.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, na seqüência indicada e classificados em ordem ascendente de acordo com o campo de classificação abaixo:

<table><tr><td>     <p>      Tipo de Registro     </p>    </td>    <td>     <p>      Nome do Registro     </p>    </td>    <td>     <p>      Denominação dos Campos de Classificação     </p>    </td>    <td>     <p>      A/D*     </p>    </td>   </tr><tr><td>     <p>      P1     </p>    </td>    <td>     <p>      Identificação do estabelecimento usuário do ECF     </p>    </td>    <td>     <p>      1º registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr><tr><td>     <p>      P2     </p>    </td>    <td>     <p>      Relação das mercadorias e serviços     </p>    </td>    <td>     <p>      Tipo de registro     </p>     <p>      Código da mercadoria ou serviço     </p>    </td>    <td>     <p>      A     </p>     <p>      A     </p>    </td>   </tr><tr><td>     <p>      P9     </p>    </td>    <td>     <p>      Totalização de registros     </p>    </td>    <td>     <p>      Último registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr></table>

\* A indicação “A/D” significa ascendente/descendente

7 - ESTRUTURA DOS REGISTROS:

7.1 - REGISTRO TIPO P1 - IDENTIFICAÇÃO DO ESTABELECIMENTO USUÁRIO DO ECF:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “P1”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ do estabelecimento usuário do ECF     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Inscrição Estadual     </p>    </td>    <td>     <p>      Inscrição Estadual do estabelecimento     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Inscrição Municipal     </p>    </td>    <td>     <p>      Inscrição Municipal do estabelecimento     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      31     </p>    </td>    <td>     <p>      44     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Razão Social     </p>    </td>    <td>     <p>      Razão Social do estabelecimento     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      45     </p>    </td>    <td>     <p>      94     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

7.1.1 - OBSERVAÇÕES:

7.1.1.1 - Deve ser criado somente um registro tipo P1 para cada arquivo;

7.1.1.2 - Campos 02 a 04: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.2 - REGISTRO TIPO P2 - RELAÇÃO DE MERCADORIAS E SERVIÇOS:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “P2”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ do estabelecimento usuário do ECF     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Código     </p>    </td>    <td>     <p>      Código da mercadoria ou serviço     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Descrição     </p>    </td>    <td>     <p>      Descrição da mercadoria ou serviço     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      31     </p>    </td>    <td>     <p>      80     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Unidade     </p>    </td>    <td>     <p>      Unidade de medida     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      81     </p>    </td>    <td>     <p>      86     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      Situação Tributária     </p>    </td>    <td>     <p>      Código da Situação Tributaria conforme tabela    abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      87     </p>    </td>    <td>     <p>      87     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      Alíquota     </p>    </td>    <td>     <p>      Alíquota     </p>    </td>    <td>     <p>      04     </p>    </td>    <td>     <p>      88     </p>    </td>    <td>     <p>      91     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      Valor unitário     </p>    </td>    <td>     <p>      Valor unitário com duas casas decimais     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      92     </p>    </td>    <td>     <p>      103     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr></table>

7.2.1 - OBSERVAÇÕES:

7.2.1.1 - Deve ser criado um registro tipo P2 para cada mercadoria ou serviço cadastrado na tabela;

7.2.1.2 - Campo 02: Informar somente os caracteres relativos aos dígitos do número, sem máscaras de edição.

7.2.1.3 - Campo 06: Tabela de Situações Tributárias:

<table><tr><td>     <p>      Código     </p>    </td>    <td>     <p>      Situação Tributária     </p>    </td>   </tr><tr><td>     <p>      I     </p>    </td>    <td>     <p>      Isento     </p>    </td>   </tr><tr><td>     <p>      N     </p>    </td>    <td>     <p>      Não Tributado     </p>    </td>   </tr><tr><td>     <p>      F     </p>    </td>    <td>     <p>      Substituição Tributária     </p>    </td>   </tr><tr><td>     <p>      T     </p>    </td>    <td>     <p>      Tributado pelo ICMS     </p>    </td>   </tr><tr><td>     <p>      S     </p>    </td>    <td>     <p>      Tributado pelo ISSQN     </p>    </td>   </tr></table>

7.2.1.4 - Campo 07 - Alíquota: Informar somente no caso de Situação Tributária igual a “T” ou “S” (Tributado). Nos demais casos, preencher com zeros. Este campo deve indicar a alíquota praticada, como campo numérico com duas casas decimais. Como exemplos, alíquota de:

8,4% deve ser informado - à ”0840”;

18% deve ser informado - à ”1800”;

7.3. REGISTRO TIPO P9 - TOTALIZAÇÃO DO ARQUIVO

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo     </p>    </td>    <td>     <p>      “P9”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ/MF     </p>    </td>    <td>     <p>      CNPJ do estabelecimento usuário do ECF     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Inscrição Estadual     </p>    </td>    <td>     <p>      Inscrição Estadual do estabelecimento     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Total de registros tipo P2     </p>    </td>    <td>     <p>      Quantidade de registros tipo P2 informados no    arquivo     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      31     </p>    </td>    <td>     <p>      36     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr></table>

Nova redação dada ao Anexo II pelo Ato COTEPE/ICMS 09/06, efeitos a partir de 01.07.06.

## ANEXO II — DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE AS CLÁUSULAS SEXAGÉSIMA NONA E CENTÉSIMA QUARTA DO CONVÊNIO ICMS 85/01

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

<table><tr><td>     <p>      Tipo de Registro     </p>    </td>    <td>     <p>      Nome do Registro     </p>    </td>    <td>     <p>      Denominação dos Campos de Classificação     </p>    </td>    <td>     <p>      A/D*     </p>    </td>   </tr><tr><td>     <p>      F1     </p>    </td>    <td>     <p>      Identificação do estabelecimento informante     </p>    </td>    <td>     <p>      1º registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr><tr><td>     <p>      F2     </p>    </td>    <td>     <p>      Relação dos ECF movimentados     </p>    </td>    <td>     <p>      Tipo de registro     </p>     <p>      UF     </p>     <p>      Código de Identificação do ECF     </p>     <p>      Nº de Fabricação     </p>    </td>    <td>     <p>      A     </p>     <p>      A     </p>     <p>      A     </p>     <p>      A     </p>    </td>   </tr><tr><td>     <p>      F9     </p>    </td>    <td>     <p>      Totalização de Registros     </p>    </td>    <td>     <p>      Último registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr></table>

\* A indicação “A/D” significa ascendente/descendente

5.2 - REGISTRO TIPO F1 - IDENTIFICAÇÃO DO ESTABELECIMENTO INFORMANTE:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “F1”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      Tipo de informante     </p>    </td>    <td>     <p>      Código do tipo de informante, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ da empresa informante     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      04     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Razão Social     </p>    </td>    <td>     <p>      Razão Social da empresa informante     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      18     </p>    </td>    <td>     <p>      67     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Endereço     </p>    </td>    <td>     <p>      Endereço do estabelecimento informante     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      68     </p>    </td>    <td>     <p>      117     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      UF     </p>    </td>    <td>     <p>      Sigla da Unidade da Federação de domicílio do    informante     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      118     </p>    </td>    <td>     <p>      119     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      Mês de referência     </p>    </td>    <td>     <p>      Mês a que se refere as informações prestadas, no    formato MM     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      120     </p>    </td>    <td>     <p>      121     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      Ano de referência     </p>    </td>    <td>     <p>      Ano a que se refere as informações prestadas, no    formato AAAA     </p>    </td>    <td>     <p>      04     </p>    </td>    <td>     <p>      122     </p>    </td>    <td>     <p>      125     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      09     </p>    </td>    <td>     <p>      Responsável pelas informações     </p>    </td>    <td>     <p>      Nome da pessoa responsável pelas informações    prestadas     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      126     </p>    </td>    <td>     <p>      175     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      10     </p>    </td>    <td>     <p>      Código de identificação da estrutura do arquivo     </p>    </td>    <td>     <p>      Código de identificação da estrutura do arquivo    conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      176     </p>    </td>    <td>     <p>      176     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr></table>

5.2.1 - Observações:

5.2.1.1 - Deve ser criado somente um registro tipo F1 para cada arquivo.

5.2.1.2 - Campo 02: Informar o código do tipo de informante conforme tabela abaixo:

Tabela de Tipos de Informante:

<table><tr><td>     <p>      Código     </p>    </td>    <td>     <p>      Tipo de Informante     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Estabelecimento Fabricante ou Importador de ECF     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      Empresa Interventora Credenciada     </p>    </td>   </tr><tr><td>     <p>      3     </p>    </td>    <td>     <p>      Contribuinte Usuário ou Proprietário de ECF     </p>    </td>   </tr><tr><td>     <p>      4     </p>    </td>    <td>     <p>      Estabelecimento Revendedor de ECF (não enquadrado    no código 2)     </p>    </td>   </tr></table>

5.2.1.3 - Campo 10: Informar o código de identificação da estrutura do arquivo, conforme a tabela abaixo:

Tabela de Códigos de Identificação da Estrutura do Arquivo:

<table><tr><td>     <p>      Código     </p>    </td>    <td>     <p>      Descrição da Identificação da Estrutura do Arquivo     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Estrutura conforme Anexo II do Ato COTEPE/ICMS    25/04, na versão original.     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      Estrutura conforme Anexo II do Ato COTEPE/ICMS    25/04, na versão estabelecida pelo Ato COTEPE/ICMS 09/06     </p>    </td>   </tr></table>

5.3 - REGISTRO TIPO F2 - RELAÇÃO DOS ECF MOVIMENTADOS:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “F2”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      Código Nacional de Identificação de Equipamento ECF     </p>    </td>    <td>     <p>      Código de identificação do tipo, marca, modelo e    versão do ECF     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      08     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Número de Fabricação     </p>    </td>    <td>     <p>      Número de série de fabricação do ECF     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      09     </p>    </td>    <td>     <p>      28     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Número de Série da MFD     </p>    </td>    <td>     <p>      Número de série da Memória de Fita Detalhe     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      29     </p>    </td>    <td>     <p>      48     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Lacre Externo (1)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (1)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      49     </p>    </td>    <td>     <p>      60     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      Lacre Externo (2)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (2)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      61     </p>    </td>    <td>     <p>      72     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      Lacre Externo (3)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (3)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      73     </p>    </td>    <td>     <p>      84     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      Lacre Externo (4)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (4)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      85     </p>    </td>    <td>     <p>      96     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      09     </p>    </td>    <td>     <p>      Tipo do Dispositivo de Proteção do SB     </p>    </td>    <td>     <p>      Código do tipo do dispositivo de proteção do Software    Básico do ECF, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      97     </p>    </td>    <td>     <p>      97     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      10     </p>    </td>    <td>     <p>      Número do Dispositivo de Proteção do SB     </p>    </td>    <td>     <p>      Número do Dispositivo de Proteção do Software Básico    do ECF     </p>    </td>    <td>     <p>      07     </p>    </td>    <td>     <p>      98     </p>    </td>    <td>     <p>      104     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      11     </p>    </td>    <td>     <p>      Lacre da MFD     </p>    </td>    <td>     <p>      Número do lacre da Memória de Fita Detalhe     </p>    </td>    <td>     <p>      07     </p>    </td>    <td>     <p>      105     </p>    </td>    <td>     <p>      111     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      12     </p>    </td>    <td>     <p>      Razão Social/Nome     </p>    </td>    <td>     <p>      Razão Social/Nome do estabelecimento destinatário/adquirente    do ECF     </p>    </td>    <td>     <p>      40     </p>    </td>    <td>     <p>      112     </p>    </td>    <td>     <p>      151     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      13     </p>    </td>    <td>     <p>      CNPJ/CPF     </p>    </td>    <td>     <p>      CNPJ do estabelecimento destinatário do ECF, se    pessoa jurídica, ou CPF do adquirente, se pessoa física     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      152     </p>    </td>    <td>     <p>      165     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      14     </p>    </td>    <td>     <p>      Inscrição Estadual     </p>    </td>    <td>     <p>      Inscrição Estadual do estabelecimento destinatário do    ECF     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      166     </p>    </td>    <td>     <p>      180     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      15     </p>    </td>    <td>     <p>      Inscrição Municipal     </p>    </td>    <td>     <p>      Inscrição Municipal do estabelecimento destinatário    do ECF     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      181     </p>    </td>    <td>     <p>      195     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      16     </p>    </td>    <td>     <p>      Endereço     </p>    </td>    <td>     <p>      Endereço do estabelecimento destinatário do ECF     </p>    </td>    <td>     <p>      48     </p>    </td>    <td>     <p>      196     </p>    </td>    <td>     <p>      243     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      17     </p>    </td>    <td>     <p>      UF     </p>    </td>    <td>     <p>      Sigla da Unidade da Federação de domicílio do    destinatário do ECF     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      244     </p>    </td>    <td>     <p>      245     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      18     </p>    </td>    <td>     <p>      Nº da NF     </p>    </td>    <td>     <p>      Número da Nota Fiscal que acobertou a operação     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      246     </p>    </td>    <td>     <p>      251     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      19     </p>    </td>    <td>     <p>      Data da NF     </p>    </td>    <td>     <p>      Data de emissão da Nota Fiscal, no formato AAAAMMDD     </p>    </td>    <td>     <p>      08     </p>    </td>    <td>     <p>      252     </p>    </td>    <td>     <p>      259     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      20     </p>    </td>    <td>     <p>      Finalidade     </p>    </td>    <td>     <p>      Código da finalidade do ECF declarada pelo    destinatário, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      260     </p>    </td>    <td>     <p>      260     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      21     </p>    </td>    <td>     <p>      Intervenção Técnica     </p>    </td>    <td>     <p>      Código de realização de intervenção técnica, conforme    tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      261     </p>    </td>    <td>     <p>      261     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

5.3.1 - Observações:

5.3.1.1 - Deve ser criado um registro tipo F2 para cada ECF comercializado, contendo os dados do equipamento e de seu destinatário.

5.3.1.2 - Campo 02: Informar o Código Nacional de Identificação de Equipamento ECF relativo ao tipo, marca, modelo e versão do ECF em conformidade com o código constante em tabela publicada por meio de Despacho do Secretário Executivo do CONFAZ, ou com o código constante no Ato de Registro do ECF.

5.3.1.3 - Campo 04: Informar o número de série da Memória de Fita Detalhe instalada no ECF. Campo de preenchimento obrigatório para ECF com MFD registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.3.1 - no caso do informante ser fabricante ou importador do ECF.

5.3.1.3.2 - no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.4 - Campos 05 a 08: Informar o número dos lacres aplicados no ECF. Campos de preenchimento obrigatório, de acordo com a quantidade de lacres externos previstos no sistema de lacração do ECF, nos seguintes casos:

5.3.1.4.1 - no caso de ECF registrado com base no Convênio ICMS 85/01 ou posterior, sendo o informante fabricante ou importador do ECF.

5.3.1.4.2 - no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.5 - Campo 09: Informar o tipo do Dispositivo de Proteção do Software Básico do ECF de acordo com a Tabela de Códigos abaixo. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.5.1 - no caso do informante ser fabricante ou importador do ECF.

5.3.1.5.2 - no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

Tabela de Códigos de Tipo do Dispositivo de Proteção do Software Básico do ECF:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      TIPO DO DISPOSITIVO     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Etiqueta     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      Lacre     </p>    </td>   </tr></table>

5.3.1.6 - Campo 10: Informar o número do Dispositivo de Proteção do Software Básico do ECF, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.6.1 - no caso do informante ser fabricante ou importador do ECF.

5.3.1.6.2 - no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.7 - Campo 11 - Informar o número do lacre aplicado no dispositivo da Memória de Fita Detalhe, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório para ECF com MFD que utilize lacre, registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.7.1 - no caso do informante ser fabricante ou importador do ECF.

5.3.1.7.2 - no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.8 - Campo 13: Informar o CNPJ com 14 dígitos sem mascaras de edição ou o CPF com 11 dígitos e 3 brancos sem mascaras de edição alinhado à esquerda.

5.3.1.9 - Campo 18: Informar o número da Nota Fiscal com 6 dígitos. Ex.: “999999”, “099999”, “009999”, “000999”, “000099” ou “000009”.

5.3.1.10 - Campo 20: Informar a finalidade que será dada ao ECF pelo seu adquirente de acordo com a Tabela de Códigos abaixo:

Tabela de Códigos de Finalidade do ECF:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      FINALIDADE     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      COMERCIALIZAÇÃO     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      USO PRÓPRIO     </p>    </td>   </tr></table>

5.3.1.11 - Campo 21: No caso do informante ser empresa interventora credenciada, informar se houve ou não intervenção técnica no ECF conforme a Tabela de Códigos abaixo, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo:

Tabela de Códigos de Realização de Intervenção Técnica:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      INTERVENÇÃO     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      SIM     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      NÃO     </p>    </td>   </tr></table>

5.4. REGISTRO TIPO F9 - TOTALIZAÇÃO DO ARQUIVO

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo     </p>    </td>    <td>     <p>      “F9”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ da empresa informante     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Indicador de movimento     </p>    </td>    <td>     <p>      “SIM” quando houver movimento ou “NÃO” quando não    houver movimento     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      19     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Total de registros tipo F2     </p>    </td>    <td>     <p>      Quantidade de registros tipo F2 informados no    arquivo     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      25     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr></table>

5.4.1 - OBSERVAÇÕES:

5.4.1.1 - Deve ser criado um único registro tipo F9 para informar o total de registros tipo F2 constantes do arquivo;

5.4.1.2 - Campo 03: Informar “SIM” quando houver movimento e registros tipo F2 no arquivo e “NÃO” quando não houver movimento e registros tipo F2;

5.4.1.3 - Campo 04: Informar a quantidade de registros tipo F2 constantes no arquivo. Caso não haja registros tipo F2, preencher com zeros.

6 - ENTREGA:

6.1 - O arquivo eletrônico deverá ser validado pelo programa aplicativo “Validador ECF” disponibilizado pela Secretaria de Estado de Fazenda de Minas Gerais em seu endereço eletrônico na internet e transmitido pelo programa “TED - Transmissor Eletrônico de Documentos” disponibilizado pela Secretaria da Fazenda do Estado do Rio Grande do Sul em seu endereço eletrônico na internet.

6.2 - O Recibo de Entrega será emitido pelo programa transmissor TED - Transmissor Eletrônico de Documentos.

6.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.

Redação original, efeitos até 30.06.06.

## ANEXO II — DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE AS CLÁUSULAS SEXAGÉSIMA NONA E CENTÉSIMA QUARTA DO CONVÊNIO ICMS 85/01

1 - MIDIA:

1.1 - disco flexível de 3 1/2" ou CD-R 650 MB;

1.2 - face de gravação: dupla;

1.3 - densidade de gravação: alta;

1.4 - formatação: compatível com o MS-DOS;

1.5 - a critério da unidade federada receptora, os dados poderão ser entregues utilizando outras mídias ou formas de transmissão;

2 - ARQUIVO:

2.1 - tipo: texto não delimitado;

2.2 - codificação: ASCII;

2.3 - organização: seqüencial;

2.4 - tamanho do registro: indeterminado, acrescido de CR/LF (Carriage return/Line feed) ao final de cada registro;

3 - FORMATO DOS CAMPOS:

3.1 - Numérico (N): sem sinal, não compactado, alinhado à direita, suprimidos a vírgula e os pontos decimais, com as posições não significativas zeradas;

3.2 - Alfanumérico (X): alinhado à esquerda, com as posições não significativas em branco;

3.3 - Data (D): somente os algarismos da data, no formato (AAAAMMDD);

4 - PREENCHIMENTO DOS CAMPOS:

4.1 - sem máscaras de edição;

4.2 - tratando-se de informação de data, deve ser expressa no formato ano, mês e dia (AAAAMMDD);

4.3 - numérico: na ausência de informação, os campos deverão ser preenchidos com zeros;

4.4 - alfanumérico: na ausência de informação, os campos deverão ser preenchidos com brancos;

5 - ETIQUETA DE IDENTIFICAÇÃO DO ARQUIVO:

5.1 - Os arquivos deverão estar acondicionados de maneira adequada de modo a preservar seu conteúdo. Cada mídia deverá ser identificada através de etiqueta, contendo as seguintes informações:

5.1.1 - CNPJ da empresa informante no formato 99.999.999/9999-99;

5.1.2 - Razão Social/Denominação da empresa informante;

5.1.3 - qualificação da empresa informante: Fabricante, Importador, Interventor, Revendedor ou Usuário;

5.1.4 - a expressão: "Movimentação de ECF - CV 85/01”;

5.1.5 - a indicação do número da mídia no formato “AA/BB”, onde BB significa a quantidade total de mídias entregues e AA a seqüência da numeração na relação de mídias;

5.1.6 - a abrangência das informações - datas, inicial e final, que delimitam o período a que se refere o arquivo;

6 - ESTRUTURA DO ARQUIVO ELETRÔNICO:

O arquivo eletrônico compõe-se dos seguintes tipos de registros:

6.1 - tipo F1 - registro destinado à identificação do estabelecimento informante;

6.2 - tipo F2 - registro destinado à identificação dos ECF movimentados.

7 - MONTAGEM DO ARQUIVO ELETRÔNICO:

7.1 - O arquivo deverá ser composto pelos seguintes conjuntos de registros, classificados na ordem abaixo:

<table><tr><td>     <p>      Tipo de Registro     </p>    </td>    <td>     <p>      Nome do Registro     </p>    </td>    <td>     <p>      Denominação dos Campos de Classificação     </p>    </td>    <td>     <p>      A/D*     </p>    </td>   </tr><tr><td>     <p>      F1     </p>    </td>    <td>     <p>      Identificação do estabelecimento informante     </p>    </td>    <td>     <p>      1º registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr><tr><td>     <p>      F2     </p>    </td>    <td>     <p>      Relação dos ECF movimentados     </p>    </td>    <td>     <p>      Tipo de registro     </p>     <p>      UF de destino     </p>     <p>      Nº do Ato COTEPE/ICMS     </p>     <p>      Nº de Fabricação     </p>    </td>    <td>     <p>      A     </p>     <p>      A     </p>     <p>      A     </p>     <p>      A     </p>    </td>   </tr><tr><td>     <p>      F9     </p>    </td>    <td>     <p>      Totalização de Registros     </p>    </td>    <td>     <p>      Último registro (único)     </p>    </td>    <td>     <p>      ------     </p>    </td>   </tr></table>

\* A indicação “A/D” significa ascendente/descendente

7.2 - REGISTRO TIPO F1 - IDENTIFICAÇÃO DO ESTABELECIMENTO INFORMANTE:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “F1”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      Tipo de informante     </p>    </td>    <td>     <p>      Código do tipo de informante, conforme tabela    abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ da empresa informante     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      04     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Razão Social     </p>    </td>    <td>     <p>      Razão Social da empresa informante     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      18     </p>    </td>    <td>     <p>      67     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Endereço     </p>    </td>    <td>     <p>      Endereço do estabelecimento informante     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      68     </p>    </td>    <td>     <p>      117     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      UF     </p>    </td>    <td>     <p>      Sigla da Unidade da Federação de domicílio do    informante     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      118     </p>    </td>    <td>     <p>      119     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      Mês de referência     </p>    </td>    <td>     <p>      Mês a que se refere as informações prestadas,    no formato MM     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      120     </p>    </td>    <td>     <p>      121     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      Ano de referência     </p>    </td>    <td>     <p>      Ano a que se refere as informações prestadas,    no formato AAAA     </p>    </td>    <td>     <p>      04     </p>    </td>    <td>     <p>      122     </p>    </td>    <td>     <p>      125     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      09     </p>    </td>    <td>     <p>      Responsável pelas informações     </p>    </td>    <td>     <p>      Nome do responsável pelas informações    prestadas     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      126     </p>    </td>    <td>     <p>      175     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

7.2.1 - Observações:

7.2.1.1 - Campo 02: Tabela de Tipos de Informante

<table><tr><td>     <p>      Código     </p>    </td>    <td>     <p>      Tipo de Informante     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Estabelecimento Fabricante ou Importador de    ECF     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      Empresa Interventora Credenciada     </p>    </td>   </tr><tr><td>     <p>      3     </p>    </td>    <td>     <p>      Contribuinte Usuário ou Proprietário de ECF     </p>    </td>   </tr><tr><td>     <p>      4     </p>    </td>    <td>     <p>      Estabelecimento Revendedor de ECF (não    enquadrado no código 2)     </p>    </td>   </tr></table>

7.2.1.2 - Deve ser criado somente um registro tipo F1 para cada arquivo.

7.3 - REGISTRO TIPO F2 - RELAÇÃO DOS ECF MOVIMENTADOS:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do Campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td>     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo de registro     </p>    </td>    <td>     <p>      “F2”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      Número do ato de homologação ou de registro    do ECF     </p>    </td>    <td>     <p>      Número do ato de homologação ou de registro    do ECF no formato AANNN     </p>    </td>    <td>     <p>      05     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      07     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Sigla da unidade emitente do ato     </p>    </td>    <td>     <p>      BR, no caso de Ato COTEPE/ICMS ou, quando não    houver, a sigla da unidade federada que homologou     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      08     </p>    </td>    <td>     <p>      09     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Tipo do ECF     </p>    </td>    <td>     <p>      Código do tipo de ECF, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      10     </p>    </td>    <td>     <p>      10     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Marca     </p>    </td>    <td>     <p>      Marca do ECF,     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      11     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      Modelo     </p>    </td>    <td>     <p>      Modelo do ECF     </p>    </td>    <td>     <p>      25     </p>    </td>    <td>     <p>      31     </p>    </td>    <td>     <p>      55     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      Versão do SB     </p>    </td>    <td>     <p>      Versão do Software Básico do ECF     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      56     </p>    </td>    <td>     <p>      67     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      Número de Fabricação     </p>    </td>    <td>     <p>      Número de série de fabricação do ECF     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      68     </p>    </td>    <td>     <p>      87     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      09     </p>    </td>    <td>     <p>      Lacre (1)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (1)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      88     </p>    </td>    <td>     <p>      99     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      10     </p>    </td>    <td>     <p>      Lacre (2)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (2)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      100     </p>    </td>    <td>     <p>      111     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      11     </p>    </td>    <td>     <p>      Lacre (3)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (3)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      112     </p>    </td>    <td>     <p>      123     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      12     </p>    </td>    <td>     <p>      Lacre (4)     </p>    </td>    <td>     <p>      Nº do lacre aplicado (4)     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      124     </p>    </td>    <td>     <p>      135     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      13     </p>    </td>    <td>     <p>      Tipo do Dispositivo de Proteção do SB     </p>    </td>    <td>     <p>      Código do tipo do dispositivo de proteção do    Software Básico do ECF, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      136     </p>    </td>    <td>     <p>      136     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      14     </p>    </td>    <td>     <p>      Número do Dispositivo de Proteção do SB     </p>    </td>    <td>     <p>      Número do Dispositivo de Proteção do Software    Básico do ECF     </p>    </td>    <td>     <p>      07     </p>    </td>    <td>     <p>      137     </p>    </td>    <td>     <p>      143     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td colspan="7">     <p>      Nova redação dada ao item 15 pelo Ato Cotepe ICMS 34/04,    efeitos a partir de 22.09.04.     </p>    </td>   </tr><tr><td>     <p>      15     </p>    </td>    <td>     <p>      Razão Social/Nome     </p>    </td>    <td>     <p>      Razão Social/Nome do estabelecimento    destinatário/adquirente do ECF     </p>    </td>    <td>     <p>      40     </p>    </td>    <td>     <p>      144     </p>    </td>    <td>     <p>      183     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td colspan="7">     <p>      Redação original, efeitos até 21.09.04.     </p>    </td>   </tr><tr><td>     <p>      15     </p>    </td>    <td>     <p>      Razão Social     </p>    </td>    <td>     <p>      Razão Social do estabelecimento destinatário do    ECF     </p>    </td>    <td>     <p>      40     </p>    </td>    <td>     <p>      144     </p>    </td>    <td>     <p>      183     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td colspan="7">     <p>      Nova redação dada ao item 16 pelo Ato Cotepe ICMS 34/04,    efeitos a partir de 22.09.04.     </p>    </td>   </tr><tr><td>     <p>      16     </p>    </td>    <td>     <p>      CNPJ/CPF     </p>    </td>    <td>     <p>      CNPJ do estabelecimento destinatário do ECF, se    pessoa jurídica, ou CPF do adquirente, se pessoa física.     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      184     </p>    </td>    <td>     <p>      197     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td colspan="7">     <p>      Redação original, efeitos até 21.09.04.     </p>    </td>   </tr><tr><td>     <p>      16     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ do estabelecimento destinatário do ECF     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      184     </p>    </td>    <td>     <p>      197     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      17     </p>    </td>    <td>     <p>      Inscrição Estadual     </p>    </td>    <td>     <p>      Inscrição Estadual do estabelecimento    destinatário do ECF     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      198     </p>    </td>    <td>     <p>      212     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      18     </p>    </td>    <td>     <p>      Inscrição Municipal     </p>    </td>    <td>     <p>      Inscrição Municipal do estabelecimento    destinatário do ECF     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      213     </p>    </td>    <td>     <p>      227     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      19     </p>    </td>    <td>     <p>      Endereço     </p>    </td>    <td>     <p>      Endereço do estabelecimento destinatário do ECF     </p>    </td>    <td>     <p>      48     </p>    </td>    <td>     <p>      228     </p>    </td>    <td>     <p>      275     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      20     </p>    </td>    <td>     <p>      UF     </p>    </td>    <td>     <p>      Sigla da Unidade da Federação de domicílio do    destinatário do ECF     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      276     </p>    </td>    <td>     <p>      277     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      21     </p>    </td>    <td>     <p>      Nº da NF     </p>    </td>    <td>     <p>      Número da Nota Fiscal que acobertou a operação     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      278     </p>    </td>    <td>     <p>      283     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      22     </p>    </td>    <td>     <p>      Data da NF     </p>    </td>    <td>     <p>      Data de emissão da Nota Fiscal, no formato    AAAAMMDD     </p>    </td>    <td>     <p>      08     </p>    </td>    <td>     <p>      284     </p>    </td>    <td>     <p>      291     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      23     </p>    </td>    <td>     <p>      Finalidade     </p>    </td>    <td>     <p>      Código da finalidade do ECF declarada pelo    destinatário, conforme tabela abaixo     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      292     </p>    </td>    <td>     <p>      292     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

7.3.1 - Observações:

7.3.1.1 - Deve ser criado um registro tipo F2 para cada ECF comercializado, contendo os dados de identificação do equipamento e de seu destinatário.

7.3.1.2 - Campo 02: Informar o número do Ato COTEPE/ICMS de homologação ou de registro do ECF no formato AANNN, onde AA corresponde ao ano do ato e NNN corresponde ao número do ato. Quando não houver Ato COTEPE/ICMS de homologação ou de registro do ECF, informar o número do Ato da Unidade da Federação que homologou, registrou ou aprovou o equipamento.

7.3.1.3 - Campos 04: Tabela de Códigos de Tipo do ECF:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      TIPO DO ECF     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      ECF-IF     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      ECF-MR     </p>    </td>   </tr><tr><td>     <p>      3     </p>    </td>    <td>     <p>      ECF-PDV     </p>    </td>   </tr></table>

7.3.1.4 - Campos 09 a 12: Informar o número dos lacres aplicados no ECF, se for o caso.

7.3.1.5 - Campo 13: Tabela de Códigos de Tipo do Dispositivo de Proteção do Software Básico do ECF:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      TIPO DO DISPOSITIVO     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Etiqueta     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      Lacre     </p>    </td>   </tr></table>

7.3.1.6 - Campo 23: Informar a finalidade que será dada ao ECF pelo seu adquirente, conforme a tabela abaixo:

<table><tr><td>     <p>      CÓDIGO     </p>    </td>    <td>     <p>      FINALIDADE     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      COMERCIALIZAÇÃO     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      USO PRÓPRIO     </p>    </td>   </tr></table>

7.4. REGISTRO TIPO F9 - TOTALIZAÇÃO DO ARQUIVO

<table><tr><td colspan="7">     <p>      Redação anterior dada ao item 7.4 pelo Ato Cotepe ICMS    34/04, efeitos a partir de 22.09.04.     </p>    </td>    <td>     <p>            </p>    </td>   </tr><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td colspan="2">     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo     </p>    </td>    <td>     <p>      “F9”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      CNPJ da empresa informante     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      16     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Indicador de movimento     </p>    </td>    <td>     <p>      “SIM”quando houver movimento ou “NÃO”quando não    houver movimento     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      19     </p>    </td>    <td colspan="2">     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Total de registros tipo F2     </p>    </td>    <td>     <p>      Quantidade de registros tipo F2 informados no    arquivo     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      25     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td colspan="8">     <p>      Redação original, efeitos até 21.09.04.     </p>    </td>   </tr><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      Denominação do campo     </p>    </td>    <td>     <p>      Conteúdo     </p>    </td>    <td>     <p>      Tamanho     </p>    </td>    <td colspan="2">     <p>      Posição     </p>    </td>    <td colspan="2">     <p>      Formato     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo     </p>    </td>    <td>     <p>      “F9”     </p>    </td>    <td>     <p>      02     </p>    </td>    <td>     <p>      01     </p>    </td>    <td>     <p>      02     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      CNPJ/MF     </p>    </td>    <td>     <p>      CNPJ do estabelecimento usuário do ECF     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      03     </p>    </td>    <td>     <p>      16     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Inscrição Estadual     </p>    </td>    <td>     <p>      Inscrição Estadual do estabelecimento     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      17     </p>    </td>    <td>     <p>      30     </p>    </td>    <td colspan="2">     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Total de registros tipo F2     </p>    </td>    <td>     <p>      Quantidade de registros tipo F2 informados no    arquivo     </p>    </td>    <td>     <p>      06     </p>    </td>    <td>     <p>      31     </p>    </td>    <td>     <p>      36     </p>    </td>    <td colspan="2">     <p>      N     </p>    </td>   </tr><tr><td>     <p>                    </p><p></p>               </td>    <td>     <p>                    </p><p></p>               </td>    <td>     <p>                    </p><p></p>               </td>    <td>     <p>                    </p><p></p>               </td>    <td>     <p>                    </p><p></p>               </td>    <td>     <p>                    </p><p></p>               </td>    <td colspan="2">     <p>                    </p><p></p>               </td>   </tr><tr><td>    </td>    <td>    </td>    <td>    </td>    <td>    </td>    <td>    </td>    <td>    </td>    <td>    </td>    <td>    </td>   </tr></table>

8 - ENTREGA:

8.1 - O arquivo eletrônico deverá ser entregue em local definido pelas Secretarias de Fazenda da unidade federada, acompanhado de Recibo de Entrega, preenchido em 2 (duas) vias

8.2 - O Recibo de Entrega deverá ser emitido pelo estabelecimento informante e conter no mínimo as seguintes indicações:

8.2.1 - identificação do estabelecimento informante, com razão social, números de Inscrição Estadual e CNPJ;

8.2.2 - quantidade de mídias entregues;

8.2.3 - período a que se refere as informações contidas no arquivo eletrônico;

8.2.4 - data, nome, telefone e assinatura do responsável pelas informações;

8.2.5 - campo para identificação e assinatura do funcionário responsável pelo recebimento.

8.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.
