---
titulo: "Ato COTEPE/ICMS nº 9, de 14 de março de 2006"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "9"
data: 2006-03-14
ementa: "Dá nova redação ao Anexo II do Ato COTEPE/ICMS nº 25/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 16.03.06."
data_publicacao: "2006-03-16"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2006/ac009_06"
sha256_html_fonte: "cf9328ce06207aa6d00431ec898c9008f1e1b025e9915b85f92919c8ded6f364"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 9, de 14 de março de 2006

ATO COTEPE/ICMS N° 09, DE 14 DE MARÇO DE 2006.

· Publicado no DOU de 16.03.06.

Dá nova redação ao Anexo II do Ato COTEPE/ICMS nº 25/04, que dispõe sobre as especificações técnicas para geração do arquivo eletrônico a que se referem as cláusulas sexagésima nona, octogésima sexta e centésima quarta, do Convênio ICMS 85/01, de 28.09.01.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato informa que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS), na sua 124ª reunião ordinária realizada nos dias 7 a 9 de março de 2006, resolveu

**Art. 1º** O Anexo II do Ato COTEPE/ICMS 25/04 , de 8 de julho de 2004, passa a vigorar com a seguinte redação:

“ANEXO II

DADOS TÉCNICOS PARA GERAÇÃO DO ARQUIVO ELETRÔNICO A QUE SE REFERE AS CLÁUSULAS SEXAGÉSIMA NONA E CENTÉSIMA QUARTA DO CONVÊNIO ICMS 85/01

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

<table><tr><td>     <p>             Tipo de    Registro       </p><p></p>               </td>    <td>     <p>             Nome do    Registro       </p><p></p>               </td>    <td>     <p>             Denominação    dos Campos de Classificação       </p><p></p>               </td>    <td>     <p>             A/D*       </p><p></p>               </td>   </tr><tr><td>     <p>             F1       </p><p></p>               </td>    <td>     <p>             Identificação    do estabelecimento informante       </p><p></p>               </td>    <td>     <p>             1º    registro (único)       </p><p></p>               </td>    <td>     <p>             ------       </p><p></p>               </td>   </tr><tr><td>     <p>             F2       </p><p></p>               </td>    <td>     <p>             Relação    dos ECF movimentados       </p><p></p>               </td>    <td>     <p>             Tipo    de registro       </p><p></p>                <p>             UF       </p><p></p>                <p>             Código    de Identificação do ECF       </p><p></p>                <p>             Nº    de Fabricação       </p><p></p>               </td>    <td>     <p>             A       </p><p></p>                <p>             A       </p><p></p>                <p>             A       </p><p></p>                <p>             A       </p><p></p>               </td>   </tr><tr><td>     <p>             F9       </p><p></p>               </td>    <td>     <p>             Totalização    de Registros       </p><p></p>               </td>    <td>     <p>             Último    registro (único)       </p><p></p>               </td>    <td>     <p>             ------       </p><p></p>               </td>   </tr></table>

\* A indicação “A/D” significa ascendente/descendente

5.2 - REGISTRO TIPO F1 - IDENTIFICAÇÃO DO ESTABELECIMENTO INFORMANTE:

<table><tr><td>     <p>             Nº       </p><p></p>               </td>    <td>     <p>             Denominação    do Campo       </p><p></p>               </td>    <td>     <p>             Conteúdo       </p><p></p>               </td>    <td>     <p>             Tamanho       </p><p></p>               </td>    <td colspan="2">     <p>             Posição       </p><p></p>               </td>    <td>     <p>             Formato       </p><p></p>               </td>   </tr><tr><td>     <p>             01       </p><p></p>               </td>    <td>     <p>             Tipo    de registro       </p><p></p>               </td>    <td>     <p>             “F1”       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             02       </p><p></p>               </td>    <td>     <p>             Tipo    de informante       </p><p></p>               </td>    <td>     <p>             Código    do tipo de informante, conforme tabela abaixo       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             03       </p><p></p>               </td>    <td>     <p>             03       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             03       </p><p></p>               </td>    <td>     <p>             CNPJ       </p><p></p>               </td>    <td>     <p>             CNPJ    da empresa informante       </p><p></p>               </td>    <td>     <p>             14       </p><p></p>               </td>    <td>     <p>             04       </p><p></p>               </td>    <td>     <p>             17       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             04       </p><p></p>               </td>    <td>     <p>             Razão    Social       </p><p></p>               </td>    <td>     <p>             Razão    Social da empresa informante       </p><p></p>               </td>    <td>     <p>             50       </p><p></p>               </td>    <td>     <p>             18       </p><p></p>               </td>    <td>     <p>             67       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             05       </p><p></p>               </td>    <td>     <p>             Endereço       </p><p></p>               </td>    <td>     <p>             Endereço    do estabelecimento informante       </p><p></p>               </td>    <td>     <p>             50       </p><p></p>               </td>    <td>     <p>             68       </p><p></p>               </td>    <td>     <p>             117       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             06       </p><p></p>               </td>    <td>     <p>             UF       </p><p></p>               </td>    <td>     <p>             Sigla    da Unidade da Federação de domicílio do informante       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             118       </p><p></p>               </td>    <td>     <p>             119       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             07       </p><p></p>               </td>    <td>     <p>             Mês    de referência       </p><p></p>               </td>    <td>     <p>             Mês    a que se refere as informações prestadas, no formato MM       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             120       </p><p></p>               </td>    <td>     <p>             121       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             08       </p><p></p>               </td>    <td>     <p>             Ano    de referência       </p><p></p>               </td>    <td>     <p>             Ano    a que se refere as informações prestadas, no formato AAAA       </p><p></p>               </td>    <td>     <p>             04       </p><p></p>               </td>    <td>     <p>             122       </p><p></p>               </td>    <td>     <p>             125       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             09       </p><p></p>               </td>    <td>     <p>             Responsável    pelas informações       </p><p></p>               </td>    <td>     <p>             Nome    da pessoa responsável pelas informações prestadas       </p><p></p>               </td>    <td>     <p>             50       </p><p></p>               </td>    <td>     <p>             126       </p><p></p>               </td>    <td>     <p>             175       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             10       </p><p></p>               </td>    <td>     <p>             Código    de identificação da estrutura do arquivo       </p><p></p>               </td>    <td>     <p>             Código    de identificação da estrutura do arquivo conforme tabela abaixo       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             176       </p><p></p>               </td>    <td>     <p>             176       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr></table>

5.2.1 – Observações:

5.2.1.1 – Deve ser criado somente um registro tipo F1 para cada arquivo.

5.2.1.2 – Campo 02: Informar o código do tipo de informante conforme tabela abaixo:

Tabela de Tipos de Informante:

<table><tr><td>     <p>             Código       </p><p></p>               </td>    <td>     <p>             Tipo de    Informante       </p><p></p>               </td>   </tr><tr><td>     <p>             1       </p><p></p>               </td>    <td>     <p>             Estabelecimento    Fabricante ou Importador de ECF       </p><p></p>               </td>   </tr><tr><td>     <p>             2       </p><p></p>               </td>    <td>     <p>             Empresa    Interventora Credenciada       </p><p></p>               </td>   </tr><tr><td>     <p>             3       </p><p></p>               </td>    <td>     <p>             Contribuinte    Usuário ou Proprietário de ECF       </p><p></p>               </td>   </tr><tr><td>     <p>             4       </p><p></p>               </td>    <td>     <p>             Estabelecimento    Revendedor de ECF (não enquadrado no código 2)       </p><p></p>               </td>   </tr></table>

5.2.1.3 – Campo 10: Informar o código de identificação da estrutura do arquivo, conforme a tabela abaixo:

Tabela de Códigos de Identificação da Estrutura do Arquivo:

<table><tr><td>     <p>             Código       </p><p></p>               </td>    <td>     <p>             Descrição da    Identificação da Estrutura do Arquivo       </p><p></p>               </td>   </tr><tr><td>     <p>             1       </p><p></p>               </td>    <td>     <p>             Estrutura    conforme Anexo II do Ato COTEPE/ICMS 25/04, na versão original.       </p><p></p>               </td>   </tr><tr><td>     <p>             2       </p><p></p>               </td>    <td>     <p>             Estrutura    conforme Anexo II do Ato COTEPE/ICMS 25/04, na versão estabelecida pelo Ato    COTEPE/ICMS 09/06       </p><p></p>               </td>   </tr></table>

5.3 - REGISTRO TIPO F2 - RELAÇÃO DOS ECF MOVIMENTADOS:

<table><tr><td>     <p>             Nº       </p><p></p>               </td>    <td>     <p>             Denominação    do Campo       </p><p></p>               </td>    <td>     <p>             Conteúdo       </p><p></p>               </td>    <td>     <p>             Tamanho       </p><p></p>               </td>    <td colspan="2">     <p>             Posição       </p><p></p>               </td>    <td>     <p>             Formato       </p><p></p>               </td>   </tr><tr><td>     <p>             01       </p><p></p>               </td>    <td>     <p>             Tipo    de registro       </p><p></p>               </td>    <td>     <p>             “F2”       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             02       </p><p></p>               </td>    <td>     <p>             Código    Nacional de Identificação de Equipamento ECF       </p><p></p>               </td>    <td>     <p>             Código    de identificação do tipo, marca, modelo e versão do ECF       </p><p></p>               </td>    <td>     <p>             06       </p><p></p>               </td>    <td>     <p>             03       </p><p></p>               </td>    <td>     <p>             08       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             03       </p><p></p>               </td>    <td>     <p>             Número    de Fabricação       </p><p></p>               </td>    <td>     <p>             Número    de série de fabricação do ECF       </p><p></p>               </td>    <td>     <p>             20       </p><p></p>               </td>    <td>     <p>             09       </p><p></p>               </td>    <td>     <p>             28       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             04       </p><p></p>               </td>    <td>     <p>             Número    de Série da MFD       </p><p></p>               </td>    <td>     <p>             Número    de série da Memória de Fita Detalhe       </p><p></p>               </td>    <td>     <p>             20       </p><p></p>               </td>    <td>     <p>             29       </p><p></p>               </td>    <td>     <p>             48       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             05       </p><p></p>               </td>    <td>     <p>             Lacre    Externo (1)       </p><p></p>               </td>    <td>     <p>             Nº    do lacre aplicado (1)       </p><p></p>               </td>    <td>     <p>             12       </p><p></p>               </td>    <td>     <p>             49       </p><p></p>               </td>    <td>     <p>             60       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             06       </p><p></p>               </td>    <td>     <p>             Lacre    Externo (2)       </p><p></p>               </td>    <td>     <p>             Nº    do lacre aplicado (2)       </p><p></p>               </td>    <td>     <p>             12       </p><p></p>               </td>    <td>     <p>             61       </p><p></p>               </td>    <td>     <p>             72       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             07       </p><p></p>               </td>    <td>     <p>             Lacre    Externo (3)       </p><p></p>               </td>    <td>     <p>             Nº    do lacre aplicado (3)       </p><p></p>               </td>    <td>     <p>             12       </p><p></p>               </td>    <td>     <p>             73       </p><p></p>               </td>    <td>     <p>             84       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             08       </p><p></p>               </td>    <td>     <p>             Lacre    Externo (4)       </p><p></p>               </td>    <td>     <p>             Nº    do lacre aplicado (4)       </p><p></p>               </td>    <td>     <p>             12       </p><p></p>               </td>    <td>     <p>             85       </p><p></p>               </td>    <td>     <p>             96       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             09       </p><p></p>               </td>    <td>     <p>             Tipo    do Dispositivo de Proteção do SB       </p><p></p>               </td>    <td>     <p>             Código    do tipo do dispositivo de proteção do Software Básico do ECF, conforme tabela    abaixo       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             97       </p><p></p>               </td>    <td>     <p>             97       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             10       </p><p></p>               </td>    <td>     <p>             Número    do Dispositivo de Proteção do SB       </p><p></p>               </td>    <td>     <p>             Número    do Dispositivo de Proteção do Software Básico do ECF       </p><p></p>               </td>    <td>     <p>             07       </p><p></p>               </td>    <td>     <p>             98       </p><p></p>               </td>    <td>     <p>             104       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             11       </p><p></p>               </td>    <td>     <p>             Lacre    da MFD       </p><p></p>               </td>    <td>     <p>             Número    do lacre da Memória de Fita Detalhe       </p><p></p>               </td>    <td>     <p>             07       </p><p></p>               </td>    <td>     <p>             105       </p><p></p>               </td>    <td>     <p>             111       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             12       </p><p></p>               </td>    <td>     <p>             Razão    Social/Nome       </p><p></p>               </td>    <td>     <p>             Razão    Social/Nome do estabelecimento destinatário/adquirente do ECF       </p><p></p>               </td>    <td>     <p>             40       </p><p></p>               </td>    <td>     <p>             112       </p><p></p>               </td>    <td>     <p>             151       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             13       </p><p></p>               </td>    <td>     <p>             CNPJ/CPF       </p><p></p>               </td>    <td>     <p>             CNPJ    do estabelecimento destinatário do ECF, se pessoa jurídica, ou CPF do    adquirente, se pessoa física       </p><p></p>               </td>    <td>     <p>             14       </p><p></p>               </td>    <td>     <p>             152       </p><p></p>               </td>    <td>     <p>             165       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             14       </p><p></p>               </td>    <td>     <p>             Inscrição    Estadual       </p><p></p>               </td>    <td>     <p>             Inscrição    Estadual do estabelecimento destinatário do ECF       </p><p></p>               </td>    <td>     <p>             15       </p><p></p>               </td>    <td>     <p>             166       </p><p></p>               </td>    <td>     <p>             180       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             15       </p><p></p>               </td>    <td>     <p>             Inscrição    Municipal       </p><p></p>               </td>    <td>     <p>             Inscrição    Municipal do estabelecimento destinatário do ECF       </p><p></p>               </td>    <td>     <p>             15       </p><p></p>               </td>    <td>     <p>             181       </p><p></p>               </td>    <td>     <p>             195       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             16       </p><p></p>               </td>    <td>     <p>             Endereço       </p><p></p>               </td>    <td>     <p>             Endereço    do estabelecimento destinatário do ECF       </p><p></p>               </td>    <td>     <p>             48       </p><p></p>               </td>    <td>     <p>             196       </p><p></p>               </td>    <td>     <p>             243       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             17       </p><p></p>               </td>    <td>     <p>             UF       </p><p></p>               </td>    <td>     <p>             Sigla    da Unidade da Federação de domicílio do destinatário do ECF       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             244       </p><p></p>               </td>    <td>     <p>             245       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             18       </p><p></p>               </td>    <td>     <p>             Nº    da NF       </p><p></p>               </td>    <td>     <p>             Número    da Nota Fiscal que acobertou a operação       </p><p></p>               </td>    <td>     <p>             06       </p><p></p>               </td>    <td>     <p>             246       </p><p></p>               </td>    <td>     <p>             251       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             19       </p><p></p>               </td>    <td>     <p>             Data    da NF       </p><p></p>               </td>    <td>     <p>             Data    de emissão da Nota Fiscal, no formato AAAAMMDD       </p><p></p>               </td>    <td>     <p>             08       </p><p></p>               </td>    <td>     <p>             252       </p><p></p>               </td>    <td>     <p>             259       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             20       </p><p></p>               </td>    <td>     <p>             Finalidade       </p><p></p>               </td>    <td>     <p>             Código    da finalidade do ECF declarada pelo destinatário, conforme tabela abaixo       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             260       </p><p></p>               </td>    <td>     <p>             260       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             21       </p><p></p>               </td>    <td>     <p>             Intervenção    Técnica       </p><p></p>               </td>    <td>     <p>             Código    de realização de intervenção técnica, conforme tabela abaixo       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             261       </p><p></p>               </td>    <td>     <p>             261       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr></table>

5.3.1 – Observações:

5.3.1.1 – Deve ser criado um registro tipo F2 para cada ECF comercializado, contendo os dados do equipamento e de seu destinatário.

5.3.1.2 – Campo 02: Informar o Código Nacional de Identificação de Equipamento ECF relativo ao tipo, marca, modelo e versão do ECF em conformidade com o código constante em tabela publicada por meio de Despacho do Secretário Executivo do CONFAZ, ou com o código constante no Ato de Registro do ECF.

5.3.1.3 – Campo 04: Informar o número de série da Memória de Fita Detalhe instalada no ECF. Campo de preenchimento obrigatório para ECF com MFD registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.3.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.3.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.4 - Campos 05 a 08: Informar o número dos lacres aplicados no ECF. Campos de preenchimento obrigatório, de acordo com a quantidade de lacres externos previstos no sistema de lacração do ECF, nos seguintes casos:

5.3.1.4.1 – no caso de ECF registrado com base no Convênio ICMS 85/01 ou posterior, sendo o informante fabricante ou importador do ECF.

5.3.1.4.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.5 – Campo 09: Informar o tipo do Dispositivo de Proteção do Software Básico do ECF de acordo com a Tabela de Códigos abaixo. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.5.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.5.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

Tabela de Códigos de Tipo do Dispositivo de Proteção do Software Básico do ECF:

<table><tr><td>     <p>             CÓDIGO       </p><p></p>               </td>    <td>     <p>             TIPO DO    DISPOSITIVO       </p><p></p>               </td>   </tr><tr><td>     <p>             1       </p><p></p>               </td>    <td>     <p>             Etiqueta       </p><p></p>               </td>   </tr><tr><td>     <p>             2       </p><p></p>               </td>    <td>     <p>             Lacre       </p><p></p>               </td>   </tr></table>

5.3.1.6 – Campo 10: Informar o número do Dispositivo de Proteção do Software Básico do ECF, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório nos seguintes casos:

5.3.1.6.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.6.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.7 - Campo 11 – Informar o número do lacre aplicado no dispositivo da Memória de Fita Detalhe, com 7 dígitos. Ex.: “9999999”, “0999999”, “0099999”, “0009999”, “0000999”, “0000099” ou “0999999”. Campo de preenchimento obrigatório para ECF com MFD que utilize lacre, registrado com base no Convênio ICMS 85/01 ou posterior, nos seguintes casos:

5.3.1.7.1 – no caso do informante ser fabricante ou importador do ECF.

5.3.1.7.2 – no caso do informante ser empresa interventora credenciada, tendo sido realizada intervenção técnica no ECF, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo.

5.3.1.8 – Campo 13: Informar o CNPJ com 14 dígitos sem mascaras de edição ou o CPF com 11 dígitos e 3 brancos sem mascaras de edição alinhado à esquerda.

5.3.1.9 – Campo 18: Informar o número da Nota Fiscal com 6 dígitos. Ex.: “999999”, “099999”, “009999”, “000999”, “000099” ou “000009”.

5.3.1.10 – Campo 20: Informar a finalidade que será dada ao ECF pelo seu adquirente de acordo com a Tabela de Códigos abaixo:

Tabela de Códigos de Finalidade do ECF:

<table><tr><td>     <p>             CÓDIGO       </p><p></p>               </td>    <td>     <p>             FINALIDADE       </p><p></p>               </td>   </tr><tr><td>     <p>             1       </p><p></p>               </td>    <td>     <p>             COMERCIALIZAÇÃO       </p><p></p>               </td>   </tr><tr><td>     <p>             2       </p><p></p>               </td>    <td>     <p>             USO PRÓPRIO       </p><p></p>               </td>   </tr></table>

5.3.1.11 – Campo 21: No caso do informante ser empresa interventora credenciada, informar se houve ou não intervenção técnica no ECF conforme a Tabela de Códigos abaixo, considerando-se como intervenção técnica qualquer ato que requeira o rompimento do lacre externo:

Tabela de Códigos de Realização de Intervenção Técnica:

<table><tr><td>     <p>             CÓDIGO       </p><p></p>               </td>    <td>     <p>             INTERVENÇÃO       </p><p></p>               </td>   </tr><tr><td>     <p>             1       </p><p></p>               </td>    <td>     <p>             SIM       </p><p></p>               </td>   </tr><tr><td>     <p>             2       </p><p></p>               </td>    <td>     <p>             NÃO       </p><p></p>               </td>   </tr></table>

5.4. REGISTRO TIPO F9 - TOTALIZAÇÃO DO ARQUIVO

<table><tr><td>     <p>             Nº       </p><p></p>               </td>    <td>     <p>             Denominação    do campo       </p><p></p>               </td>    <td>     <p>             Conteúdo       </p><p></p>               </td>    <td>     <p>             Tamanho       </p><p></p>               </td>    <td colspan="2">     <p>             Posição       </p><p></p>               </td>    <td>     <p>             Formato       </p><p></p>               </td>   </tr><tr><td>     <p>             01       </p><p></p>               </td>    <td>     <p>             Tipo       </p><p></p>               </td>    <td>     <p>             “F9”       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             01       </p><p></p>               </td>    <td>     <p>             02       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             02       </p><p></p>               </td>    <td>     <p>             CNPJ       </p><p></p>               </td>    <td>     <p>             CNPJ    da empresa informante       </p><p></p>               </td>    <td>     <p>             14       </p><p></p>               </td>    <td>     <p>             03       </p><p></p>               </td>    <td>     <p>             16       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr><tr><td>     <p>             03       </p><p></p>               </td>    <td>     <p>             Indicador    de movimento       </p><p></p>               </td>    <td>     <p>             “SIM”    quando houver movimento ou “NÃO” quando não houver movimento       </p><p></p>               </td>    <td>     <p>             03       </p><p></p>               </td>    <td>     <p>             17       </p><p></p>               </td>    <td>     <p>             19       </p><p></p>               </td>    <td>     <p>             X       </p><p></p>               </td>   </tr><tr><td>     <p>             04       </p><p></p>               </td>    <td>     <p>             Total    de registros tipo F2       </p><p></p>               </td>    <td>     <p>             Quantidade    de registros tipo F2 informados no arquivo       </p><p></p>               </td>    <td>     <p>             06       </p><p></p>               </td>    <td>     <p>             20       </p><p></p>               </td>    <td>     <p>             25       </p><p></p>               </td>    <td>     <p>             N       </p><p></p>               </td>   </tr></table>

5.4.1 – OBSERVAÇÕES:

5.4.1.1 – Deve ser criado um único registro tipo F9 para informar o total de registros tipo F2 constantes do arquivo;

5.4.1.2 – Campo 03: Informar “SIM” quando houver movimento e registros tipo F2 no arquivo e “NÃO” quando não houver movimento e registros tipo F2;

5.4.1.3 – Campo 04: Informar a quantidade de registros tipo F2 constantes no arquivo. Caso não haja registros tipo F2, preencher com zeros.”

6 - ENTREGA:

6.1 - O arquivo eletrônico deverá ser validado pelo programa aplicativo “Validador ECF” disponibilizado pela Secretaria de Estado de Fazenda de Minas Gerais em seu endereço eletrônico na internet e transmitido pelo programa “TED – Transmissor Eletrônico de Documentos” disponibilizado pela Secretaria da Fazenda do Estado do Rio Grande do Sul em seu endereço eletrônico na internet.

6.2 - O Recibo de Entrega será emitido pelo programa transmissor TED – Transmissor Eletrônico de Documentos.

6.3 - O arquivo eletrônico será recebido condicionalmente e submetido a teste de consistência. Constatada a inobservância das especificações previstas neste Manual de Orientação, o arquivo eletrônico será devolvido ao informante para correção, sendo desconsiderada a entrega do mesmo, para os efeitos previstos na legislação vigente.”.

**Art. 2º** Este Ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de julho de 2006.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
