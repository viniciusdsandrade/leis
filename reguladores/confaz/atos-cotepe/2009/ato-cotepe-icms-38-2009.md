---
titulo: "Ato COTEPE/ICMS nº 38, de 10 de setembro de 2009"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "38"
data: 2009-09-10
ementa: "Altera o Anexo Único - Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD do Ato COTEPE/ICMS 09/08"
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 24.09.09."
data_publicacao: "2009-09-24"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2009/AC038_09"
sha256_html_fonte: "cf33c4bfff05e7f186e943985efd2d7f455b83472859538d76193e2aa73a5b60"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 38, de 10 de setembro de 2009

ATO COTEPE/ICMS Nº 38, DE 10 DE SETEMBRO DE 2009

Publicado no DOU de 24.09.09.

Altera o Anexo Único - Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD do Ato COTEPE/ICMS 09/08

**O Secretário-Executivo do Conselho Nacional de Política Fazendária - CONFAZ**, no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 138ª reunião ordinária, realizada nos dias 08 a 10 de setembro de 2009, em Brasília, DF, decidiu:

**Art. 1º** O Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD constante do Anexo Único a que se refere o art. 1º do Ato COTEPE/ICMS 09, de 18 de abril de 2008, passa a vigorar com a redação do Anexo Único deste ato.

**Art. 2º** As informações referentes ao Inventário deverão ser prestadas no leiaute vigente no período da entrega da EFD.

**Art. 3º** Este ato entra em vigor na data de sua publicação, produzindo efeitos para as escriturações referentes aos períodos a partir de 1º de janeiro de 2010, exceto quanto ao Bloco G e registros pertinentes ao Livro de Controle de Crédito de ICMS do Ativo Permanente cujos efeitos serão a partir de 1º de julho de 2010.

MANUEL DOS ANJOS MARQUES TEIXEIRA

ANEXO ÚNICO  
  
Manual De Orientação Do Leiaute da Escrituração Fiscal Digital - EFD

APRESENTAÇÃO

Este manual visa a orientar a geração em arquivo digital dos dados concernentes à Escrituração Fiscal Digital e outras informações fiscais pelo contribuinte pessoa física ou jurídica inscrito no cadastro de contribuintes do respectivo órgão fiscal.

O leiaute EFD está organizado em blocos de informações dispostos por tipo de documento, que, por sua vez, estão organizados em registros que contém dados.

O arquivo digital será gerado na seguinte forma:

Registro 0000 - abertura do arquivo

Bloco 0 - Identificação e referências (registros de tabelas)

Blocos de C, D, E, H - Informações fiscais (registros de dados)

Bloco 1 - Informações especiais (registros de dados)

Bloco 9 – Controle e encerramento do arquivo (registros de dados)

Registro 9999 - encerramento do arquivo

ou ainda:

Registro 0000 - abertura do arquivo

Registro 0001 - abre o Bloco 0

Registros 0005 a 0460: informa os dados

Registro 0990 - encerra o Bloco 0

...

Registro 9001 - abre o Bloco 9

Registro 9900: informa os dados

Registro 9990 - encerra o Bloco 9

Registro 9999 - encerramento do arquivo

Os registros de dados contidos nos blocos de informações do leiaute EFD estão organizados na forma hierárquica (PAI-FILHO).

Registro 0000 - abertura do arquivo

Registro 0001 - abre o Bloco 0

Registros 0005 a 0460: informa os dados (tabelas de referência)

Registro 0990 - encerra o Bloco 0

...

Registro C001 - abre o Bloco C

Registros C100 - dados do documento 001 (Registro PAI)

Registros C110 – informação complementar do documento 001 (Registro FILHO)

Registros C111 – processo referenciado na informação complementar do documento 001 (Registro FILHO do FILHO)

Registros C170- itens do documento 001 (Registro FILHO)

...

Registros C100 - dados do documento 00N (Registro PAI)

Registros C170- itens do documento 00N (Registro FILHO)

Registros C170- itens do documento 00N (Registro FILHO)

...

Registro C990 - encerra o Bloco C

...

Registro D001 - abre o Bloco D

Registros D100 a D800: informa os dados

Registro D990 - encerra o Bloco D

...

Registro 9001 - abre o Bloco 9

Registro 9900: informa os dados

Registro 9990 - encerra o Bloco 9

Registro 9999 - encerramento do arquivo

APÊNDICE A - DAS INFORMAÇÕES DE REFERÊNCIA

1- INFORMAÇÕES GERAIS

1.1- GERAÇÃO

O contribuinte, de acordo com a legislação pertinente, está sujeito a escriturar e prestar informações fiscais referentes à totalidade das operações de entradas e de saídas, das aquisições e das prestações, dos lançamentos realizados nos exercícios fiscais de apuração e de outros documentos de informação correlatos, em arquivo digital de acordo com as especificações indicadas neste manual. Os documentos que serviram de base para extração dessas informações e o arquivo da EFD deverão ser armazenados pelos prazos previstos na legislação do imposto do qual é sujeito passivo.

1.2- FORMA, LOCAL E PRAZO DE ENTREGA

O contribuinte sujeito à Escrituração Fiscal Digital está obrigado a prestar informações fiscais em meio digital de acordo com as especificações deste manual.

1.2.1 – O arquivo será obrigatoriamente submetido ao programa disponibilizado pelos fiscos das unidades federadas e fisco federal, para validação de conteúdo, assinatura digital e transmissão.

1.2.2 - O arquivo digital conterá as informações dos períodos de apuração do imposto e será transmitido dentro do prazo estabelecido pela legislação de cada unidade federada e RFB.

1.2.2.1 Excepcionalmente, os arquivos da EFD, referentes aos meses de janeiro a agosto de 2009, poderão ser entregues até o dia 30 de setembro de 2009.

1.2.3 – O contribuinte poderá efetuar a remessa de arquivo em substituição ao arquivo anteriormente remetido, observando-se a permissão, as regras e prazos estabelecidos pela legislação de cada unidade federada e da Secretaria da Receita Federal, em suas respectivas áreas de competência.

1.2.4 -. A substituição de arquivos entregue deverá ser feita na sua íntegra, não se aceitando arquivos complementares para o mesmo período informado.

1.2.5 – A assinatura digital será verificada quanto a sua existência, prazo e validade para o contribuinte identificado na EFD, no início do processo de transmissão do arquivo para os fiscos.

2 - REFERÊNCIAS PARA O PREENCHIMENTO DO ARQUIVO

2.1 - DADOS TÉCNICOS DE GERAÇÃO DO ARQUIVO

2.1.1 - Características do arquivo digital:

a) Arquivo no formato texto, codificado em ASCII - ISO 8859-1 (Latin-1), não sendo aceitos campos compactados (packed decimal), zonados, binários, ponto flutuante (float point), etc., ou quaisquer outras codificações de texto, tais como EBCDIC;

b) Arquivo com organização hierárquica, assim definida pela citação do nível hierárquico ao qual pertence cada registro;

c) Os registros são sempre iniciados na primeira coluna (posição 1) e têm tamanho variável;

d) A linha do arquivo digital deve conter os campos na exata ordem em que estão listados nos respectivos registros;

e) Ao início do registro e ao final de cada campo deve ser inserido o caractere delimitador "|” (Pipe ou Barra Vertical: caractere 124 da Tabela ASCII);

f) O caractere delimitador "|" (Pipe) não deve ser incluído como parte integrante do conteúdo de quaisquer campos numéricos ou alfanuméricos;

g) Todos os registros devem conter no final de cada linha do arquivo digital, após o caractere delimitador Pipe acima mencionado, os caracteres "CR" (Carriage Return) e "LF" (Line Feed) correspondentes a "retorno do carro" e "salto de linha" (CR e LF: caracteres 13 e 10, respectivamente, da Tabela ASCII).

Exemplo (campos do registro):

1º 2º 3º 4º

REG; NOME; CNPJ; IE

|1550|José Silva & Irmãos Ltda|60001556000257|01238578455|CRLF

|1550|Maurício Portugal S.A||2121450|CRLF

|1550|Armando Silva ME|99222333000150||CRLF

h) Na ausência de informação, o campo vazio (campo sem conteúdo; nulo; null) deverá ser imediatamente encerrado com o caractere "|" delimitador de campo.

Exemplos (conteúdo do campo)

Campo alfanumérico: José da Silva & Irmãos Ltda -> |José da Silva & Irmãos Ltda|

Campo numérico: 1234,56 -> |1234,56|

Campo numérico ou alfanumérico vazio -> ||

Exemplo (campo vazio no meio da linha)

|123,00||123654788000354|

Exemplo (campo vazio em fim de linha)

||CRLF

2.2 - REGRAS GERAIS DE PREENCHIMENTO

Esta seção apresenta as regras que devem ser respeitadas em todos os registros gerados, quando não excepcionadas por regra específica referente a um dado registro.

2.2.1 - As informações referentes aos documentos deverão ser prestadas sob o enfoque do informante do arquivo, tanto no que se refere às operações de entradas ou aquisições quanto no que se refere às operações de saída ou prestações.

Exemplos (operação sob o ponto de vista do informante do arquivo):

Código do item -> registrar com códigos próprios os itens das operações de entradas ou aquisições, bem como das operações de saída ou prestações;

Código da Situação Tributária - CST -> registrar, nas operações de entradas ou aquisições, os códigos de tributação indicando a modalidade de tributação própria do informante;

Código Fiscal de Operação e Prestação – CFOP -> registrar, nas operações de entradas ou aquisições, os códigos de operação que correspondam ao tratamento tributário relativo a destinação do item. Os valores informados devem seguir o desdobramento do código, se houver.

2.2.1.1- O conteúdo do arquivo deve obedecer às regras deste manual e respeitar as normas tributárias dos estados, Distrito Federal e da Secretaria da Receita Federal, aplicável aos documentos e informações fiscais de que trata a EFD.

2.2.2- Formato dos campos:

a) ALFANUMÉRICO: representados por "C" - todos os caracteres das posições da Tabela ASCII, excetuados os caracteres "|" (Pipe ou Barra Vertical: caractere 124 da Tabela ASCII) e os não-imprimíveis (caracteres 00 a 31 da Tabela ASCII);

b) NUMÉRICO: representados por "N" - algarismos das posições de 48 a 57 da Tabela ASCII.

2.2.3- Regras de preenchimento dos campos com conteúdo alfanumérico (C):

Todos os campos alfanuméricos terão tamanho máximo de 255 caracteres, exceto se houver indicação distinta.

Exemplo:

<table><tbody><tr><td> <p>COD_INF</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>TXT</p> </td> <td> <p>C</p> </td> <td> <p>65536</p> </td> </tr></tbody></table>

2.2.4- Regras de preenchimento dos campos com conteúdo numérico nos quais há indicação de casas decimais:

a) Deverão ser preenchidos sem os separadores de milhar, sinais ou quaisquer outros caracteres (tais como: "." "-" "%"), devendo a vírgula ser utilizada como separador decimal (Vírgula: caractere 44 da Tabela ASCII);

b) Não há limite de caracteres para os campos numéricos;

c) Observar a quantidade máxima de casas decimais que constar no respectivo campo;

d) Preencher os valores percentuais desprezando-se o símbolo (%), sem nenhuma convenção matemática.

Exemplo (valores monetários, quantidades, percentuais, etc):

$ 1.129.998,99 è |1129998,99|

1.255,42 è |1255,42|

234,567 è |234,567|

10.000 è |10000|

10.000,00 è |10000| ou |10000,00|

17,00 % è |17,00| ou |17|

18,50 % è |18,5| ou |18,50|

30 è |30|

1.123,456 Kg è |1123,456|

0,010 litros è |0,010|

0,00 è |0| ou |0,00|

0 è |0|

campo vazio è ||

2.2.5- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa data:

Devem ser informados conforme o padrão "diamêsano" (ddmmaaaa), excluindo-se quaisquer caracteres de separação (tais como: ".", "/", "-", etc);

Exemplos (data):

01 de Janeiro de 2005 è |01012005|

11.11.1911 è |11111911|

21-03-1999 è |21031999|

09/08/04 è |09082004|

campo vazio è ||

2.2.6- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa período:

Devem ser informados conforme o padrão "mêsano" (mmaaaa), excluindo-se quaisquer caracteres de separação (tais como: ".", "/", "-", etc);

Exemplos (período):

Janeiro de 2005 è |012005|

11.1911 è |111911|

03-1999 è |031999|

08/04 è |082004|

campo vazio è ||

2.2.7- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa exercício:

Devem ser informados conforme o padrão "ano" (aaaa);

Exemplos (ano/exercício):

2005 è |2005|

911 è |1911|

99 è |1999|

04 è |2004|

campo vazio è ||

2.2.8- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa hora:

a) Devem ser informados conforme o padrão "horaminutosegundo" (hhmmss), formato 24 horas, excluindo-se quaisquer caracteres de separação (tais como: ".", ":", "-" " ", etc);

Exemplos (hora):

09:13:17 è |091317|

21:13:17 è |211317|

00:00:00 è |000000|

00:00:01 è |000001|

campo vazio è ||

2.3- NÚMEROS, CARACTERES OU CÓDIGOS DE IDENTIFICAÇÃO.

2.3.1- Os campos com conteúdo numérico nos quais se faz necessário registrar números ou códigos de identificação (CNPJ, CPF, CEP, dentre outros) deverão seguir a regra de formação definida pelo respectivo órgão regulador. Estes campos deverão ser informados com todos os dígitos, inclusive os zeros (0) à esquerda. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos numéricos com tamanho definido e com “\*” (asterisco) deverão conter exatamente a quantidade de caracteres indicada.”“.

Exemplo (campos numéricos com indicação de tamanho):

<table><tbody><tr><td> <p>CNPJ</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> </tr><tr><td> <p>CPF</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> </tr><tr><td> <p>COD_MUN</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> </tr><tr><td> <p>CEP</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> </tr></tbody></table>

Exemplo (campos numéricos com indicação de tamanho):

CNPJ: 23.456.789/0001-10 è |23456789000110|

CNPJ: 00.456.789/0001-10 è |00456789000110|

CPF: 882.440.449-40 è |88244044940|

CPF: 002.333.449-40 è |00233344940|

campo vazio è ||

2.3.2- Os campos com conteúdo alfanumérico nos quais se faz necessário registrar números ou códigos de identificação (IE, IM, dentre outros) deverão seguir a regra de formação definida pelo respectivo órgão regulador. Estes campos deverão ser informados com todos os dígitos, incluindo os zeros (0) à esquerda, quando exigido pelo órgão. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos que contiverem informações sobre números ou códigos de identificação com conteúdo alfanumérico devem obedecer à quantidade de caracteres estabelecida pelo respectivo órgão regulador.

Exemplo (números ou códigos de identificação com conteúdo alfanumérico):

<table><tbody><tr><td> <p>IE</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>IM</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Exemplos (números ou códigos de identificação com conteúdo alfanumérico):

IE: 129.876.543.215-77 è |12987654321577|

IE: 04.123.123-7 è |041231237|

IM: 876.543.219-21 è |00087654321921|

campo vazio è ||

2.3.3- Os campos nos quais se faz necessário registrar algarismos ou caracteres que identifiquem ou façam parte da identificação de documento ou equipamento fiscal (SER, SUB, ECF\_FAB, etc) deverão ser informados com todos os dígitos válidos. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos que contiverem informações com algarismos ou caracteres que façam parte da identificação de documento ou equipamento fiscal devem ter o mesmo tamanho em todos os registros que se refiram a documento ou equipamento, em todos os blocos de dados e em todos os arquivos do contribuinte, conforme dispõe a legislação específica.

Exemplo (algarismos ou caracteres de identificação):

<table><tbody><tr><td> <p>SER</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>SUB</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>ECF_FAB</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>ECF_CX</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Exemplos (algarismos ou caracteres de identificação):

Série (C): 01 è |01|

Série: 2 è |2|

Série: C è |C|

Série: U è |U|

Série: BU è |BU|

Série: EU è |EU|

Série: U-2 è |U2|

Subsérie (N): 1 è |1|

Série/Subsérie (C)/(N): D-1 è |D|1|

Série/Subsérie: D/ è |D||

Número de série do ECF (C): ZZD-8501/2004.01234 è |ZZD8501200401234|

Número do caixa do ECF (N): 003 è |3|

campo vazio è ||

2.3.4- Os campos nos quais se faz necessário registrar algarismos ou caracteres que identifiquem ou façam parte da identificação de objeto documento (NUM\_DA, NUM\_PROC, etc), excetuados os citados no item anterior, deverão seguir a regra de formação definida pelo respectivo órgão regulador, se houver. Estes campos deverão ser informados com todos os dígitos válidos, aí incluídos os caracteres especiais de formatação (tais como: ".", "/", "-", etc).

a) Os campos que contiverem informações com algarismos ou caracteres que identifiquem um documento devem ter a exata quantidade de caracteres indicada no objeto original.

Exemplo (algarismos ou caracteres de identificação):

<table><tbody><tr><td> <p>NUM_DA</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>NUM_PROC</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Exemplos (algarismos ou caracteres de identificação):

Documento de arrecadação: 98.765-43 è |98.765-43|

Documento de arrecadação: A1B2C-34 è |A1B2C-34|

Autenticação do documento de arrecadação -> 001-1234/02120512345 è |001-1234/02120512345|

Número do processo: 2002/123456-78 è |2002/123456-78|

campo vazio è ||

2.4- CÓDIGOSEM OPERAÇÕES E LANÇAMENTOS

2.4.1- As operações e os lançamentos constantes no arquivo serão identificados através de códigos associados a tabelas externas oficiais previamente publicadas, a tabelas internas, a tabelas intrínsecas ao campo do registro informado e a tabelas elaboradas pelo informante.

2.4.1.1- As tabelas externas criadas e mantidas por outros atos normativos e cujos códigos sejam necessários à elaboração do arquivo digital deverão seguir a codificação definida pelo respectivo órgão regulador.

Exemplo (tabelas externas):

Tabela de Código Fiscal da Operação e Prestação - CFOP;

Tabela de Nomenclatura Comum do Mercosul - NCM;

Tabela de Municípios do Instituto Brasileiro de Geografia e Estatística - IBGE.

2.4.1.2- As tabelas internas necessárias à elaboração do arquivo estão relacionadas nos itens três , quatro e cinco deste manual.

a) As referências a estas tabelas seguirão a codificação definida no respectivo item.

Exemplo (tabelas internas):

Tabela Documentos Fiscais do ICMS

Tabela Classe de Consumo de Energia Elétrica

2.4.1.3- As tabelas intrínsecas ao campo do registro informado constam no leiaute e são o seu domínio (conteúdos válidos para o campo).

a) As referências a estas tabelas seguirão a codificação definida no respectivo campo.

Exemplo:

<table><tbody><tr><td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> </tr><tr><td> <p>TP_PROD</p> </td> <td> <p>Tipo de produto:</p> <p>0- Similar;</p> <p>1- Genérico;</p> <p>2- Ético ou de marca.</p> </td> </tr></tbody></table>

2.4.2- São tabelas elaboradas pelo informante:

2.4.2.1- Tabela de Cadastro de Participantes: O código referente ao cadastro do participante da operação será o mesmo em qualquer lançamento efetuado, observando-se que:

a) Deverá ser informado com as informações utilizadas na última ocorrência do período, sendo que, as alterações do cadastro ou de seu complemento deverão ser informados em registro dependente com sua respectiva data de alteração e suas alterações;

b) O código a ser utilizado é de livre atribuição pelo contribuinte e tem validade apenas para o arquivo informado;

c) Não pode ser duplicado, atribuído a participantes diferentes;

d) A discriminação do código deve indicar precisamente o participante, sendo vedadas discriminações diferentes para o mesmo participante ou genéricas, a exemplo de "fornecedores", "clientes" e "consumidores";

e) A identificação da pessoa física ou jurídica participante da operação será informada nos documentos que possam suportar esta informação.

Exemplo de registro de código do participante e alteração no período:

|0150|001|FORNECEDOR15|1058|11111111000191||199929299| 3550308||Rua Alfa|359||Santana|CRLF

|0175|21012007|10|Rua Timbiras|CRLF

|0175|21012007|11|100|CRLF

2.4.2.2- Tabela de Identificação do Item (Produtos e Serviços) - A identificação do item (produto ou serviço) deverá receber o mesmo código em qualquer documento, lançamento efetuado ou arquivo informado observando-se que:

a) O código utilizado não pode ser duplicado ou atribuído a itens (produto ou serviço) diferentes. Os produtos e serviços que sofrerem alterações em suas características básicas deverão ser identificados com códigos diferentes. Em caso de alteração de codificação, deverão ser informados o código e a descrição anteriores e as datas de validade inicial e final;

b) Não é permitida a reutilização de código que tenha sido atribuído para qualquer produto anteriormente.

c) O código de item/produto a ser informado no Inventário deverá ser aquele utilizado no mês inventariado.

d) A discriminação do item deve indicar precisamente o mesmo, sendo vedadas discriminações diferentes para o mesmo item ou discriminações genéricas (a exemplo de "diversas entradas", "diversas saídas", "mercadorias para revenda", etc), ressalvadas as operações abaixo, desde que não destinada à posterior circulação ou apropriação na produção:

1- de aquisição de "materiais para uso/consumo" que não gerem direitos a créditos;

2- que discriminem por gênero a aquisição de bens para o "ativo fixo" (e sua baixa);

3- que contenham os registros consolidados relativos aos contribuintes com atividades econômicas de fornecimento de energia elétrica, de fornecimento de água canalizada, de fornecimento de gás canalizado, e de prestação de serviço de comunicação e telecomunicação que poderão, a critério do Fisco, utilizar registros consolidados por classe de consumo para representar suas saídas ou prestações.

Exemplo (discriminações permitidas para os itens):

<table><tbody><tr><td> <p>Operação</p> </td> <td> <p>Discriminação do item</p> </td> </tr><tr><td> <p>entradas/aquisições ou saídas/prestações de itens de mercadoria ou serviço</p> </td> <td> <p>§ Liquidificador Turbo;</p> <p>§ Refresco Bom 300 ml</p> </td> </tr><tr><td> <p>aquisição de vários itens de suprimentos diversos e de material para escritório em um mesmo documento fiscal</p> </td> <td> <p>§ Materiais para uso/consumo</p> </td> </tr><tr><td> <p>aquisição de vários componentes que componham um único item de ativo fixo</p> </td> <td> <p>§ Ar-condicionado central Alfa 3000;</p> <p>§ Computador Martus 800 MHz;</p> <p>§ Escada rolante</p> </td> </tr><tr><td> <p>registro consolidado</p> </td> <td> <p>§ 01 registro consolidando os documentos de consumo residencial até R$ 50,00</p> </td> </tr><tr><td> <p>compra de energia elétrica</p> </td> <td> <p>§ Energia elétrica</p> </td> </tr><tr><td> <p>compra de serviço de telecomunicação</p> </td> <td> <p>§ Serviço de telecomunicação</p> </td> </tr><tr><td> <p>transferência de valor</p> </td> <td> <p>§ Ressarcimento de ICMS-ST</p> </td> </tr></tbody></table>

a) É permitida a modificação da discriminação, desde que não implique em descaracterização do item;

b) O registro dos itens em cada documento deve ser individualizado, não sendo permitido englobar itens, ressalvadas as situações e documentos para os quais houver previsão neste manual.

Exemplo (código do item com alteração de descrição):

|0200|Código11|Cerveja gelada garrafa 600 ml||Código11|Cx|00|||||CRLF

|0205|Cerveja gelada|01012005|15012008|CRLF

|0200|Código5|Silencioso para veículo XX||Código5|Un|00|||||CRLF

|0205|Silencioso para veículo|01102007|15112007|CRLF

2.4.2.2.1- O termo "item" é aplicado às operações fiscais que envolvam mercadorias, serviços, produtos ou quaisquer outros itens concernentes às transações fiscais (Exemplo: nota fiscal complementar) suportadas pelo documento.

2.4.2.2.2- Para efeito deste manual, os vocábulos "mercadoria" e "produto" referem-se indistintamente às operações que envolvam atividades do comércio atacadista, atividades do comércio varejista, atividades industriais ou de produtores (Convênio Sinief s/nº de 1970: "O vocábulo ‘mercadorias’, constante da Codificação de Entradas e Saídas de Mercadorias, compreende também os produtos acabados ou semi-acabados, matérias-primas, produtos intermediários, material de embalagem e de uso e consumo, inclusive os bens a serem integrados no ativo fixo, salvo se expressamente excepcionados").

2.4.2.3- Tabela de Natureza da Operação/Prestação - Utilizada para codificar os textos das diferentes naturezas da operação/prestação discriminadas nos documentos fiscais.

2.4.2.4- Tabela de Informação Complementar do Documento Fiscal - Destina-se a consolidar as indicações da legislação pertinente, a descrição das situações específicas correspondentes a tratamentos tributários diferenciados, locais de entrega quando diverso do endereço do destinatário e outras situações exigidas na legislação para preenchimento no campo Informações Complementares na emissão de documento fiscal.

Deverão ser informadas todas as Informações Complementares existentes nos documentos fiscais emitidos e nos documentos fiscais de entradas nos casos em que houver referência a um documento fiscal.

2.4.2.5 – Tabela de Observações do Lançamento Fiscal – será usada para consolidar anotações variadas determinadas pela legislação pertinente nos lançamentos fiscais, tais como: ajustes efetuados por diferimento parcial de imposto, antecipações, diferencial de alíquota etc.

2.4.2.6 – Tabela de Identificação das Unidades de Medidas – tem o objetivo de descrever as unidades de medidas utilizadas no arquivo digital.

2.4.2.7 – Tabela Fatores de Conversão de Medidas – será usada para informar os fatores de conversão dos itens discriminados na Tabela de Identificação do Item (Produtos e Serviços) para a unidade utilizada na elaboração do inventário.

2.4.2.8 – Tabela Cadastro de Bens ou Componentes do Ativo Imobilizado – 0300: a tabela será elaborada observando-se o seguinte:

a) deverá ser utilizado código individualizado atribuído pelo contribuinte em seu controle patrimonial;

b) o código não pode ser duplicado ou atribuído a bens ou componentes diferentes;

c) não é permitida a reutilização de código que tenha sido atribuído a qualquer bem ou componente anteriormente;

d) a discriminação do item deve indicar precisamente o mesmo, sendo vedadas discriminações diferentes para o mesmo item no mesmo período ou discriminações genéricas;

2.4.3- Os códigos constantes das tabelas elaboradas pelo informante deverão ser referenciados em pelo menos um dos registros do arquivo.

2.4.4- Para cada código utilizado em um dos registros do arquivo deve existir um correspondente na tabela elaborada pelo informante.

2.4.5- Regras de preenchimento de campos alfanuméricos (C) cujo conteúdo representa código:

a) Informar o código próprio utilizado no sistema do contribuinte;

b) Eventuais caracteres de formatação serão tratados como parte integrante do código que representam.

Exemplo (código):

código "3322CBA991" è |3322CBA991|

código "998877665544" è |998877665544|

código "1234 ABC/001" è |1234 ABC/001|

código "Paraf 1234-010" è |Paraf 1234-010|

código "Anel Borr 11.00-010" è |Anel Borr 11.00-010|

código "Fornecedor 1234-10" è |Fornecedor 1234-10|

2.5- BLOCOS DO ARQUIVO

Entre o registro inicial e o registro final, o arquivo digital é constituído de blocos, referindo-se cada um deles a um agrupamento de documentos e outras informações.

2.5.1- Tabela Blocos

<table><tbody><tr><td> <p>bloco</p> </td> <td> <p>descrição</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Abertura, Identificação e Referências</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Documentos Fiscais I  – Mercadorias (ICMS/IPI)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos Fiscais II – Serviços (ICMS)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS e do IPI</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Controle do Crédito de ICMS do Ativo Permanente – CIAP – modelos “C” e “D”</p> </td> </tr><tr><td> <p>H</p> </td> <td> <p>Inventário Físico</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Outras Informações</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Controle e Encerramento do Arquivo Digital</p> </td> </tr></tbody></table>

2.5.2- Observações:

a) O arquivo digital é composto por blocos de informação, cada qual com um registro de abertura, com registros de dados e com um registro de encerramento;

b) Após o Bloco 0, inicial, a ordem de apresentação dos demais blocos é a seqüência constante na Tabela Blocos acima;

c) Salvo quando houver especificação em contrário, todos os blocos são obrigatórios e o respectivo registro de abertura indicará a presença ou a ausência de dados informados.

*2.6- REGISTROS DOS BLOCOS*

O arquivo digital pode ser composto com os registros abaixo descritos:

2.6.1- Tabela Registros e de obrigatoriedade de apresentação.

2.6.1.1 – Abertura do arquivo digital e Bloco 0

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos os contribuintes)</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Abertura do Arquivo Digital e Identificação da entidade</p> </td> <td> <p>0000</p> </td> <td> <p>0</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Abertura do Bloco 0</p> </td> <td> <p>0001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Dados Complementares da entidade</p> </td> <td> <p>0005</p> </td> <td> <p>2</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Dados do Contribuinte Substituto</p> </td> <td> <p>0015</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Dados do Contabilista</p> </td> <td> <p>0100</p> </td> <td> <p>2</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Tabela de Cadastro do Participante</p> </td> <td> <p>0150</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Alteração da Tabela de Cadastro de Participante</p> </td> <td> <p>0175</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Identificação das unidades de medida</p> </td> <td> <p>0190</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Tabela de Identificação do Item (Produtos e Serviços)</p> </td> <td> <p>0200</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Alteração do Item</p> </td> <td> <p>0205</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Código de produto conforme Tabela ANP (Combustíveis)</p> </td> <td> <p>0206</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Fatores de Conversão de Unidades</p> </td> <td> <p>0220</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Cadastro de bens ou componentes do Ativo Imobilizado</p> </td> <td> <p>0300</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Informação sobre a Utilização do Bem</p> </td> <td> <p>0305</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Tabela de Natureza da Operação/ Prestação</p> </td> <td> <p>0400</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Tabela de Informação Complementar do documento fiscal</p> </td> <td> <p>0450</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Tabela de Observações do Lançamento Fiscal</p> </td> <td> <p>0460</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Plano de contas contábeis</p> </td> <td> <p>0500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> O (se existir 0300 ou 0305 ou C170 ou C300 ou C350 ou C510 ou C610 ou D100 ou D300 ou D400 ou D500 ou D510 ou D610 ou H010 ou 1510)</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Centro de custos</p> </td> <td> <p>0600</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>O (se existir 0305</p> </td> </tr><tr><td> <p>0</p> </td> <td> <p>Encerramento do Bloco 0</p> </td> <td> <p>0990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.2 – Bloco C

<table><tbody><tr><td colspan="5" rowspan="2"> <p> </p> </td> <td> <p> </p> </td> <td colspan="4"> <p>Obrigatoriedade do registro</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>Perfil A</p> </td> <td colspan="2"> <p>Perfil B</p> </td> </tr><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>1.1.1.1.1.1.1     Registro</p> </td> <td> <p>1.1.1.1.1.1.2     Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p> </p> </td> <td> <p>Entradas</p> </td> <td> <p>Saídas</p> </td> <td> <p>Entradas</p> </td> <td> <p>Saídas</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.3     C</p> </td> <td> <p>Abertura do Bloco C</p> </td> <td> <p>C001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e Nota Fiscal Eletrônica (código 55)</p> </td> <td> <p>C100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>1.1.1.1.1.1.4     OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</p> </td> <td> <p>C110</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Processo referenciado</p> </td> <td> <p>C111</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Documento de Arrecadação Referenciado</p> </td> <td> <p>C112</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Documento Fiscal Referenciado</p> </td> <td> <p>C113</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Cupom Fiscal Referenciado</p> </td> <td> <p>C114</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Local de coleta e/ou entrega (CÓDIGOS 01, 1B e 04)</p> </td> <td> <p>C115</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Operações de Importação (código 01)</p> </td> <td> <p>C120</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – ISSQN, IRRF e Previdência Social</p> </td> <td> <p>C130</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Fatura (código 01)</p> </td> <td> <p>C140</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Vencimento da Fatura (código 01)</p> </td> <td> <p>C141</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir C140)</p> </td> <td> <p>O(Se existir C140)</p> </td> <td> <p>O(Se existir C140)</p> </td> <td> <p>O(Se existir C140)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Volumes Transportados (código 01 e 04) Exceto Combustíveis</p> </td> <td> <p>C160</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.5     C</p> </td> <td> <p>Complemento de Documento – Operações com combustíveis (código 01,55)</p> </td> <td> <p>C165</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Documento – Itens do Documento (código 01, 1B, 04 e 55)</p> </td> <td> <p>C170</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Armazenamento de Combustíveis (código 01,55)</p> </td> <td> <p>C171</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com ISSQN (código 01)</p> </td> <td> <p>C172</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com Medicamentos (código 01,55)</p> </td> <td> <p>C173</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com Armas de Fogo (código 01)</p> </td> <td> <p>C174</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com Veículos Novos (código 01,55)</p> </td> <td> <p>C175</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item –Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55)</p> </td> <td> <p>C176</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com Produtos Sujeitos a Selo de Controle IPI (código 01)</p> </td> <td> <p>C177</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Operações com Produtos Sujeitos a Tributação de IPI por Unidade ou Quantidade de produto</p> </td> <td> <p>C178</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento de Item – Informações Complementares ST (código 01)</p> </td> <td> <p>C179</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico do Documento (código 01, 1B, 04 e 55)</p> </td> <td> <p>C190</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> <td> <p>O(Se existir C100)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Complemento do Registro Analítico - Observações do Lançamento Fiscal (código 01, 1B e 55)</p> </td> <td> <p>C195</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Outras Obrigações Tributárias, Ajustes e Informações provenientes de Documento Fiscal</p> </td> <td> <p>C197</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Documento - Resumo Diário das Notas Fiscais de Venda a Consumidor (código 02)</p> </td> <td> <p>C300</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Documentos Cancelados de Nota Fiscal de Venda a Consumidor (código 02)</p> </td> <td> <p>C310</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</p> </td> <td> <p>C320</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C300 e VL_DOC(C300) &gt; 0)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Itens dos Resumos Diários dos Documentos (código 02)</p> </td> <td> <p>C321</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C320 e VL_DOC(C300) &gt; 0)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Nota Fiscal de venda a consumidor (código 02)</p> </td> <td> <p>C350</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Itens do documento (código 02)</p> </td> <td> <p>C370</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C350)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</p> </td> <td> <p>C390</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C350)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Equipamento ECF (código 02 e 2D)</p> </td> <td> <p>C400</p> </td> <td> <p>2</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Redução Z (código 02 e 2D)</p> </td> <td> <p>C405</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>PIS e COFINS Totalizados no Dia (código 02 e 2D)</p> </td> <td> <p>C410</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro dos Totalizadores Parciais da Redução Z (código 02 e 2D)</p> </td> <td> <p>C420</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.6     C</p> </td> <td> <p>Resumo de itens do movimento diário (código 02 e 2D)</p> </td> <td> <p>C425</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(se existir C420 e não existir C495 e COD_TOT_PAR(C420)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Documento Fiscal Emitido por ECF (código 02 e 2D)</p> </td> <td> <p>C460</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400 e não existir C495)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Itens do Documento Fiscal Emitido por ECF (código 02 e 2D)</p> </td> <td> <p>C470</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir  C460)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico do movimento diário (código 02 e 2D)</p> </td> <td> <p>C490</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C400)</p> </td> </tr><tr><td rowspan="2"> <p>C</p> </td> <td rowspan="2"> <p>Resumo Mensal de Itens do ECF por Estabelecimento (código 02 e 2D e 2E)</p> </td> <td rowspan="2"> <p>C495</p> </td> <td rowspan="2"> <p>2</p> </td> <td rowspan="2"> <p>V</p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p>N</p> </td> <td> <p>O(Se informante for BA( UF(0000)=BA) e não for informado C460</p> </td> <td> <p>N</p> </td> <td> <p>O(Se informante for BA( UF(0000)=BA)  e não existir C425)</p> </td> </tr><tr><td> <p>N – demais UF´s</p> </td> <td> <p> </p> </td> <td> <p>N – demais UF´s</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.7     C</p> </td> <td> <p>Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Consumo Fornecimento de Gás (Código 28)</p> </td> <td> <p>C500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Itens do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</p> </td> <td> <p>C510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C500)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</p> </td> <td> <p>C590</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir C500)</p> </td> <td> <p>O(Se existir C500)</p> </td> <td> <p>O(Se existir C500)</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</p> </td> <td> <p>C600</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.8     C</p> </td> <td> <p>Documentos cancelados – Consolidação diária de notas fiscais/conta de energia elétrica (Código 06), nota fiscal/conta de fornecimento de água (código 29) e nota fiscal/conta de fornecimento de gás (código 28)</p> </td> <td> <p>C601</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Itens do Documento Consolidado - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</p> </td> <td> <p>C610</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C600)</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.9     C</p> </td> <td> <p>Registro Analítico dos Documentos - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)</p> </td> <td> <p>C690</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C600)</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas ao Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)</p> </td> <td> <p>C700</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Registro Analítico dos Documentos - Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única</p> </td> <td> <p>C790</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C700)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir C700)</p> </td> </tr><tr><td> <p>1.1.1.1.1.1.10  C</p> </td> <td> <p>Registro de Informações de ICMS ST por UF</p> </td> <td> <p>C791</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>C</p> </td> <td> <p>Encerramento do Bloco C</p> </td> <td> <p>C990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.3 – Bloco D

<table><tbody><tr><td colspan="5" rowspan="2"> <p> </p> </td> <td> <p> </p> </td> <td colspan="4"> <p>Obrigatoriedade do registro</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>Perfil A</p> </td> <td colspan="2"> <p>Perfil B</p> </td> </tr><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>1.1.1.1.1.1.11  Registro</p> </td> <td> <p>1.1.1.1.1.1.12  Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p> </p> </td> <td> <p>Entradas</p> </td> <td> <p>Saídas</p> </td> <td> <p>Entradas</p> </td> <td> <p>Saídas</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Abertura do Bloco D</p> </td> <td> <p>D001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Nota Fiscal de Serviço de Transporte (código 07) e Conhecimentos de Transporte Rodoviário de Cargas (código 08), Conhecimento de Transporte de Cargas Avulso (Código 8B), Aquaviário de Cargas (código 09), Aéreo (código 10), Ferroviário de Cargas (código 11) e Multimodal de Cargas (código 26) e Nota Fiscal de Transporte Ferroviário de Cargas(código 27), .</p> </td> <td> <p>D100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>1.1.1.1.1.1.13  OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do documento – Nota Fiscal de Serviços de Transporte (código 07)</p> </td> <td> <p>D110</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento da Nota Fiscal de Serviços de Transporte (código 07)</p> </td> <td> <p>D120</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Rodoviário de Cargas (código 08) e Conhecimento de Transporte de Cargas Avulso (Código 8B)</p> </td> <td> <p>D130</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> <p> </p> <p> </p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Aquaviário de Cargas (código 09)</p> </td> <td> <p>D140</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Aéreo de Cargas (código 10)</p> </td> <td> <p>D150</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Carga Transportada  (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)</p> </td> <td> <p>D160</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</p> </td> <td> <p>N</p> </td> <td> <p>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Local de Coleta e Entrega (códigos 08, 8B, 09, 10, 11 e 26)</p> </td> <td> <p>D161</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Identificação dos documentos fiscais (código 08,8B, 09,10,11,26 e 27)</p> </td> <td> <p>D162</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Multimodal de Cargas (código 26)</p> </td> <td> <p>D170</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Modais (código 26)</p> </td> <td> <p>D180</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26 e 27)</p> </td> <td> <p>D190</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> <p> </p> <p> </p> </td> <td> <p> </p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos bilhetes consolidados de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</p> </td> <td> <p>D300</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos cancelados dos Bilhetes de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</p> </td> <td> <p>D301</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos Bilhetes (código 13, código 14, código 15 e código 16)</p> </td> <td> <p>D310</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D300)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D300)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Equipamento ECF (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D350</p> </td> <td> <p>2</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Redução Z (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D355</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>PIS E COFINS totalizados no dia (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D360</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro dos Totalizadores Parciais da Redução Z (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D365</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos documentos informados (Códigos 13, 14, 15, 16 E 2E)</p> </td> <td> <p>D370</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350 e COD_TOT_PAR(D365)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro analítico do movimento diário (Códigos 13, 14, 15, 16 E 2E)</p> </td> <td> <p>D390</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Resumo do Movimento Diário (código 18)</p> </td> <td> <p>D400</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D410</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D411</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D420</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do Documento – Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D500)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Terminal Faturado</p> </td> <td> <p>D530</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico do Documento (códigos 21 e 22)</p> </td> <td> <p>D590</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Consolidação da Prestação de Serviços – Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D600</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do Documento Consolidado (códigos 21 e 22)</p> </td> <td> <p>D610</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D600)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (códigos 21 e 22)</p> </td> <td> <p>D690</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D600)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Consolidação da Prestação de Serviços – Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D695</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (códigos 21 e 22)</p> </td> <td> <p>D696</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D695)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D695)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro de Informações de ICMS ST POR UF</p> </td> <td> <p>D697</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Encerramento do Bloco D</p> </td> <td> <p>D990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.4 – Bloco E

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos contribuintes)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Abertura do Bloco E</p> </td> <td> <p>E001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do ICMS</p> </td> <td> <p>E100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS – Operações Próprias</p> </td> <td> <p>E110</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajuste/Benefício/Incentivo da Apuração do ICMS</p> </td> <td> <p>E111</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS</p> </td> <td> <p>E112</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS – Identificação dos documentos fiscais</p> </td> <td> <p>E113</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais da Apuração do ICMS – Valores Declaratórios</p> </td> <td> <p>E115</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Obrigações do ICMS a Recolher – Obrigações Próprias</p> </td> <td> <p>E116</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do ICMS – Substituição Tributária</p> </td> <td> <p>E200</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS – Substituição Tributária</p> </td> <td> <p>E210</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O(Se existir E200)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajuste/Benefício/Incentivo da Apuração do ICMS – Substituição Tributária</p> </td> <td> <p>E220</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS Substituição Tributária</p> </td> <td> <p>E230</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS Substituição Tributária – Identificação dos documentos fiscais</p> </td> <td> <p>E240</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Obrigações do ICMS a Recolher – Substituição Tributária</p> </td> <td> <p>E250</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do IPI</p> </td> <td> <p>E500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Consolidação dos Valores de IPI</p> </td> <td> <p>E510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do IPI</p> </td> <td> <p>E520</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O(Se existir E500)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajustes da Apuração do IPI</p> </td> <td> <p>E530</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Encerramento do Bloco E</p> </td> <td> <p>E990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.5 – Bloco G

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos contribuintes)</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Abertura do Bloco G</p> </td> <td> <p>G001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>ICMS – Ativo Permanente – CIAP</p> </td> <td> <p>G110</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Movimentação de bem ou componente  do Ativo Imobilizado</p> </td> <td> <p>G125</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>O(se existir G110)</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Identificação do documento fiscal</p> </td> <td> <p>G130</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>O(se existir G125)</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Identificação do item do documento fiscal</p> </td> <td> <p>G140</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>O(se existir G130)</p> </td> </tr><tr><td> <p>G</p> </td> <td> <p>Encerramento do Bloco G</p> </td> <td> <p>G990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.6 – Bloco H

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos contribuintes)</p> </td> </tr><tr><td> <p>H</p> </td> <td> <p>Abertura do Bloco H</p> </td> <td> <p>H001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>H</p> </td> <td> <p>Totais do Inventário</p> </td> <td> <p>H005</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>H</p> </td> <td> <p>Inventário</p> </td> <td> <p>H010</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>H</p> </td> <td> <p>Encerramento do Bloco H</p> </td> <td> <p>H990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.7 – Bloco 1

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos contribuintes)</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Abertura do Bloco 1</p> </td> <td> <p>1001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Registro de Informações sobre Exportação</p> </td> <td> <p>1100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Documentos Fiscais de Exportação</p> </td> <td> <p>1105</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Operações de Exportação Indireta – Produtos não Industrializados pelo Estabelecimento Emitente</p> </td> <td> <p>1110</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Controle de Créditos Fiscais - ICMS</p> </td> <td> <p>1200</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Utilização de Créditos Fiscais - ICMS</p> </td> <td> <p>1210</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Movimentação diária de combustíveis</p> </td> <td> <p>1300</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Movimentação diária de combustíveis por tanque</p> </td> <td> <p>1310</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Volume de vendas</p> </td> <td> <p>1320</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Bombas</p> </td> <td> <p>1350</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Lacres das bombas</p> </td> <td> <p>1360</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Bicos da bomba</p> </td> <td> <p>1370</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Informação sobre Valor Agregado</p> </td> <td> <p>1400</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Nota fiscal/Conta de energia elétrica (código 06) – Operações Interestaduais</p> </td> <td> <p>1500</p> </td> <td> <p>2</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Itens do documento Nota fiscal/Conta de energia elétrica (código 06)</p> </td> <td> <p>1510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Total das operações com cartão de crédito e/ou débito</p> </td> <td> <p>1600</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Documentos fiscais utilizados</p> </td> <td> <p>1700</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Documentos fiscais cancelados/inutilizados</p> </td> <td> <p>1710</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>DCTA – Demonstrativo de crédito do ICMS sobre transporte aéreo</p> </td> <td> <p>1800</p> </td> <td> <p>2</p> </td> <td> <p>1:1</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>Encerramento do Bloco 1</p> </td> <td> <p>1990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

2.6.1.8 – Bloco 9 e Encerramento do arquivo digital

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (Todos contribuintes)</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Abertura do Bloco 9</p> </td> <td> <p>9001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Registros do Arquivo</p> </td> <td> <p>9900</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Encerramento do Bloco 9</p> </td> <td> <p>9990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Encerramento do Arquivo Digital</p> </td> <td> <p>9999</p> </td> <td> <p>0</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nas tabelas constam as seguintes notações:

<table><tbody><tr><td> <p>OBRIGATORIEDADE DO REGISTRO</p> </td> </tr><tr><td> <p>O = O registro é sempre obrigatório.</p> </td> </tr><tr><td> <p>OC = O registro é obrigatório, se houver informação a ser prestada. Ex. Registro C100 – só deverá ser apresentado se houver movimentação ou operações utilizando os documentos de códigos 01, 1B, 04 ou 55.</p> </td> </tr><tr><td> <p>O(...) = O registro é obrigatório se atendida a condição. Ex. Registro D590 - O(Se existir D500) – O registro é obrigatório sempre que houver o registro D500.</p> </td> </tr><tr><td> <p>N = O registro não deve ser informado. Ex. Registro D110 – em operações de aquisição de serviços não deve ser apresentado.</p> </td> </tr></tbody></table>

Ex. Registros de aberturas e de encerramentos de blocos são sempre obrigatórios e estão grafados na tabela acima como “**O**”.

Ex. Registros E100 e registro E110 (Obrigatoriedade = “**O**” – são sempre obrigatórios e o registro E111 (Obrigatoriedade = “**OC**”) será obrigatório se houver ajuste na apuração do ICMS.

2.6.2- Observações:

a) A ordem de apresentação dos registros é seqüencial e ascendente;

b) São obrigatórios os registros de abertura e de encerramento do arquivo e os registros de abertura e encerramento de cada um dos blocos que compuserem o arquivo digital, relacionado na Tabela Blocos;

c) Também são exigidos os registros que trazem a indicação "Registro obrigatório";

d) Os registros que contiverem a indicação "Ocorrência - um (por arquivo)" devem figurar uma única vez no arquivo digital;

e) Os registros que contiverem itens de tabelas, totalizações, documentos (dentre outros) podem ocorrer uma ou mais vezes no arquivo por determinado tipo de situação. Estes registros trazem a indicação "Ocorrência - vários (por arquivo)", "Ocorrência - um (por período)", "Ocorrência - vários (por período), etc.".

f) Um registro "Registro Pai" pode ocorrer mais de uma vez no arquivo e traz a indicação "Ocorrência - vários por arquivo";

g) Um registro dependente ("Registro Filho") detalha o registro principal e traz a indicação:

 "Ocorrência - 1:1", significando que somente deverá haver um único registro Filho para o respectivo registro Pai;

 "Ocorrência - 1:N" significa que poderá haver vários registros Filhos para o respectivo registro Pai.

h) A geração do arquivo requer a existência de pelo menos um "Registro Pai" quando houver um "Registro Filho".

Exemplo (dependência):

<table><tbody><tr><td> <p>Dependência Pai-Filho</p> </td> <td> <p>ocorrência</p> </td> <td> <p>nível</p> </td> <td colspan="3"> <p>Registro</p> </td> </tr><tr><td> <p>Principal: um por documento (registro PAI)</p> </td> <td> <p>1</p> </td> <td> <p>2</p> </td> <td colspan="3"> <p>nota fiscal/nota fiscal de produtor</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Operações de importação</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:1</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>ISSQN</p> </td> </tr><tr><td> <p>FILHO - vários por registro PAI</p> </td> <td> <p>1:1</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Fatura</p> </td> </tr><tr><td> <p>FILHO - vários por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>vencimento da fatura</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:1</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>volumes transportados</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:1</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>complemento do documento</p> </td> </tr><tr><td> <p>FILHO - vários por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>3</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>itens do documento</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:1</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Operações com ISSQN</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>operações com medicamentos</p> </td> </tr><tr><td> <p>FILHO - um por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>operações com armas de fogo</p> </td> </tr><tr><td> <p>FILHO - vários por registro PAI</p> </td> <td> <p>1:N</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>operações com veículos novos</p> </td> </tr></tbody></table>

i) São mutuamente excludentes os registros referentes à representação do documento, na íntegra (e os respectivos registros dependentes), e os registros referentes a resumos do mesmo documento. Ou seja, somente uma das ocorrências será aceita, de acordo com o perfil de apresentação da EFD.

Exemplo (registros de resumo de documentos): Se for exigido o registro " CONSOLIDAÇÃO DIÁRIA DE NOTAS FISCAIS/CONTAS DE ENERGIA ELÉTRICA (CÓDIGO 06" não deve ser informado o registro " NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06), exceto para informação de operações interestaduais.

j) O enquadramento das empresas em determinado perfil de apresentação da EFD será conforme dispuser a legislação estadual. Não havendo o enquadramento do estabelecimento em um determinado perfil, deverão ser apresentados os registros referentes ao Perfil A.

2.7- CAMPOS DOS REGISTROS

2.7.1- Tabela Campos

<table><tbody><tr><td> <p>Item</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>Nº</p> </td> <td> <p>Indica o número do campo em um dado registro</p> </td> </tr><tr><td> <p>Campo</p> </td> <td> <p>Indica o mnemônico do campo.</p> </td> </tr><tr><td> <p>Descrição</p> </td> <td> <p>Indica a descrição da informação requerida no campo respectivo.</p> <p>§ Deve-se atentar para as observações relativas ao preenchimento de cada campo, quando houver.</p> </td> </tr><tr><td> <p>Tipo</p> </td> <td> <p>Indica o tipo de caractere com que o campo será preenchido, de acordo com as regras gerais já descritas.</p> <p>§ N - Numérico;</p> <p>§ C - Alfanumérico.</p> </td> </tr><tr><td> <p>Tam</p> </td> <td> <p>Indica a quantidade de caracteres com que cada campo deve ser preenchido.</p> <p>§ A indicação de um algarismo após um campo (N) representa o seu tamanho máximo;</p> <p>§ A indicação "-" após um campo (N) significa que não há um número máximo de caracteres;</p> <p>§ A indicação de um algarismo após um campo (C) representa o seu tamanho máximo, no caso geral;</p> <p>§ A indicação "-" após um campo (C) representa que seu tamanho máximo é 255 caracteres, no caso geral;</p> <p>§ A indicação "65536" após um campo (C) representa que seu tamanho máximo é 65.536 caracteres, excepcionalmente.</p> <p>§ O caractere “*” (asterisco) no tamanho de campo indica que o campo deverá ser preenchido exatamente com o número de caracteres informado.</p> <p> </p> </td> </tr><tr><td> <p>Dec</p> </td> <td> <p>Indica a quantidade de caracteres que devem constar como casas decimais, quando necessárias.</p> <p>§ A indicação de um algarismo representa a quantidade máxima de decimais do campo (N);</p> <p>§ A indicação "-" após um campo (N) significa que não deve haver representação de casas decimais.</p> </td> </tr></tbody></table>

3- REFERÊNCIAS PARA O ARQUIVO DIGITAL

3.1- VERSÃO DO LEIAUTE DA EFD.

3.1.1- Tabela Versão do Leiaute

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Versão</p> </td> <td> <p>leiaute instituído por</p> </td> <td> <p>Obrigatoriedade (Início)</p> </td> </tr><tr><td> <p>001</p> </td> <td> <p>100</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2008</p> </td> </tr><tr><td> <p>002</p> </td> <td> <p>101</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2009</p> </td> </tr><tr><td> <p>003</p> </td> <td> <p>102</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2010</p> </td> </tr></tbody></table>

*3.2- TABELAS EXTERNAS*

3.2.1- Órgãos mantenedores e endereços eletrônicos das tabelas externas.

<table><tbody><tr><td> <p>§ IBGE</p> </td> <td> <p>www.ibge.gov.br</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Tabela de Municípios</p> </td> </tr><tr><td> <p>§ Banco Central do Brasil</p> </td> <td> <p>www.bcb.gov.br</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Tabela de Países</p> </td> </tr><tr><td> <p>§ Confaz</p> </td> <td> <p>www.fazenda.gov.br/confaz</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Código da Situação Tributária</p> </td> </tr><tr><td> <p>§ Secretaria da Receita Federal</p> </td> <td> <p>www.receita.fazenda.gov.br</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Nomenclatura Comum do Mercosul</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Campo EX_IPI – Tabela TIPI</p> </td> </tr><tr><td> <p>§ ECT - Correios</p> </td> <td> <p>http://www.correios.com.br</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Código de Endereçamento Postal</p> </td> </tr><tr><td> <p>§ Presidência da República</p> </td> <td> <p>http://legislacao.planalto.gov.br</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Lista de Serviços - Anexo I da Lei Complementar Federal nº 116/03</p> </td> </tr><tr><td> <p>§ Aeroportos</p> </td> <td> <p>http://www.aircraft-charter-world.com/airports</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Código IATA de Cidades/Aeroportos</p> </td> </tr><tr><td> <p>§ ANP</p> </td> <td> <p>http://www.anp.gov.br/simp/index.htm</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>Tabela de Produtos para Combustíveis / Solvente (Tabela 12  de códigos de produtos para o Sistema de Informações de Movimentação de Produtos (SIMP))</p> </td> </tr></tbody></table>

4- REFERÊNCIAS PARA OS DOCUMENTOS FISCAIS

4.1- CODIFICAÇÃO DOS DOCUMENTOS

4.1.1- Tabela Documentos Fiscais do ICMS

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Descrição</p> </td> <td> <p>modelo</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>Nota Fiscal</p> </td> <td> <p>1/1A</p> </td> </tr><tr><td> <p>1B</p> </td> <td> <p>Nota Fiscal Avulsa</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>Nota Fiscal de Venda a Consumidor</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>2D</p> </td> <td> <p>Cupom Fiscal</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>2E</p> </td> <td> <p>Cupom Fiscal Bilhete de Passagem</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>Nota Fiscal de Produtor</p> </td> <td> <p>4</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>Nota Fiscal/Conta de Energia Elétrica</p> </td> <td> <p>6</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>Nota Fiscal de Serviço de Transporte</p> </td> <td> <p>7</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>Conhecimento de Transporte Rodoviário de Cargas</p> </td> <td> <p>8</p> </td> </tr><tr><td> <p>8B</p> </td> <td> <p>Conhecimento de Transporte de Cargas Avulso</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>Conhecimento de Transporte Aquaviário de Cargas</p> </td> <td> <p>9</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>Conhecimento Aéreo</p> </td> <td> <p>10</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>Conhecimento de Transporte Ferroviário de Cargas</p> </td> <td> <p>11</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>Bilhete de Passagem Rodoviário</p> </td> <td> <p>13</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>Bilhete de Passagem Aquaviário</p> </td> <td> <p>14</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>Bilhete de Passagem e Nota de Bagagem</p> </td> <td> <p>15</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>Despacho de Transporte</p> </td> <td> <p>17</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>Bilhete de Passagem Ferroviário</p> </td> <td> <p>16</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>Resumo de Movimento Diário</p> </td> <td> <p>18</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>Ordem de Coleta de Cargas</p> </td> <td> <p>20</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>Nota Fiscal de Serviço de Comunicação</p> </td> <td> <p>21</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>Nota Fiscal de Serviço de Telecomunicação</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>GNRE</p> </td> <td> <p>23</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>Autorização de Carregamento e Transporte</p> </td> <td> <p>24</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>Manifesto de Carga</p> </td> <td> <p>25</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>Conhecimento de Transporte Multimodal de Cargas</p> </td> <td> <p>26</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>Nota Fiscal De Transporte Ferroviário De Carga</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>Nota Fiscal/Conta de Fornecimento de Gás Canalizado</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>Nota Fiscal/Conta De Fornecimento D'água Canalizada</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>55</p> </td> <td> <p>Nota Fiscal Eletrônica</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>57</p> </td> <td> <p>Conhecimento de Transporte Eletrônico – CT-e</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

4.1.2- Tabela Situação do Documento

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>Documento regular</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>Escrituração extemporânea de documento regular</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>Documento cancelado</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>Escrituração extemporânea de documento cancelado</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NF-e ou CT-e - denegado</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NF-e ou CT-e - Numeração inutilizada</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>Documento Fiscal Complementar</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>Escrituração extemporânea de documento complementar</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>Documento Fiscal emitido com baseem Regime Especialou Norma Específica</p> </td> </tr></tbody></table>

4.2- CODIFICAÇÃO DO GÊNERO DO ITEM E DA OPERAÇÃO

4.2.1- Tabela Gênero do Item de Mercadoria/Serviço

A tabela "Gênero do Item de Mercadoria/Serviço" corresponde à tabela de "Capítulos da NCM" acrescida do código "00 - Serviço".

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>Serviço</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>Animais vivos</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>Carnes e miudezas, comestíveis</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>Peixes e crustáceos, moluscos e os outros invertebrados aquáticos</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>Leite e laticínios; ovos de aves; mel natural; produtos comestíveis de origem animal, não especificados nem compreendidosem outros Capítulosda TIPI</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>Outros produtos de origem animal, não especificados nem compreendidosem outros Capítulosda TIPI</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>Plantas vivas e produtos de floricultura</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>Produtos hortícolas, plantas, raízes e tubérculos, comestíveis</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>Frutas; cascas de cítricos e de melões</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>Café, chá, mate e especiarias</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>Cereais</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>Produtos da indústria de moagem; malte; amidos e féculas; inulina; glúten de trigo</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>Sementes e frutos oleaginosos; grãos, sementes e frutos diversos; plantas industriais ou medicinais; palha e forragem</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>Gomas, resinas e outros sucos e extratos vegetais</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>Matérias para entrançar e outros produtos de origem vegetal, não especificadas nem compreendidasem outros Capítulosda NCM</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>Gorduras e óleos animais ou vegetais; produtos da sua dissociação; gorduras alimentares elaboradas; ceras de origem animal ou vegetal</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>Preparações de carne, de peixes ou de crustáceos, de moluscos ou de outros invertebrados aquáticos</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>Açúcares e produtos de confeitaria</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>Cacau e suas preparações</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>Preparações à base de cereais, farinhas, amidos, féculas ou de leite; produtos de pastelaria</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>Preparações de produtos hortícolas, de frutas ou de outras partes de plantas</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>Preparações alimentícias diversas</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>Bebidas, líquidos alcoólicos e vinagres</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>Resíduos e desperdícios das indústrias alimentares; alimentos preparados para animais</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>Fumo (tabaco) e seus sucedâneos, manufaturados</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>Sal; enxofre; terras e pedras; gesso, cal e cimento</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>Minérios, escórias e cinzas</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>Combustíveis minerais, óleos minerais e produtos de sua destilação; matérias betuminosas; ceras minerais</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>Produtos químicos inorgânicos; compostos inorgânicos ou orgânicos de metais preciosos, de elementos radioativos, de metais das terras raras ou de isótopos</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>Produtos químicos orgânicos</p> </td> </tr><tr><td> <p>30</p> </td> <td> <p>Produtos farmacêuticos</p> </td> </tr><tr><td> <p>31</p> </td> <td> <p>Adubos ou fertilizantes</p> </td> </tr><tr><td> <p>32</p> </td> <td> <p>Extratos tanantes e tintoriais; taninos e seus derivados; pigmentos e outras matérias corantes, tintas e vernizes, mástiques; tintas de escrever</p> </td> </tr><tr><td> <p>33</p> </td> <td> <p>Óleos essenciais e resinóides; produtos de perfumaria ou de toucador preparados e preparações cosméticas</p> </td> </tr><tr><td> <p>34</p> </td> <td> <p>Sabões, agentes orgânicos de superfície, preparações para lavagem, preparações lubrificantes, ceras artificiais, ceras preparadas, produtos de conservação e limpeza, velas e artigos semelhantes, massas ou pastas para modelar, "ceras para dentistas" e composições para dentistas à base de gesso</p> </td> </tr><tr><td> <p>35</p> </td> <td> <p>Matérias albuminóides; produtos à base de amidos ou de féculas modificados; colas; enzimas</p> </td> </tr><tr><td> <p>36</p> </td> <td> <p>Pólvoras e explosivos; artigos de pirotecnia; fósforos; ligas pirofóricas; matérias inflamáveis</p> </td> </tr><tr><td> <p>37</p> </td> <td> <p>Produtos para fotografia e cinematografia</p> </td> </tr><tr><td> <p>38</p> </td> <td> <p>Produtos diversos das indústrias químicas</p> </td> </tr><tr><td> <p>39</p> </td> <td> <p>Plásticos e suas obras</p> </td> </tr><tr><td> <p>40</p> </td> <td> <p>Borracha e suas obras</p> </td> </tr><tr><td> <p>41</p> </td> <td> <p>Peles, exceto a peleteria (peles com pêlo*), e couros</p> </td> </tr><tr><td> <p>42</p> </td> <td> <p>Obras de couro; artigos de correeiro ou de seleiro; artigos de viagem, bolsas e artefatos semelhantes; obras de tripa</p> </td> </tr><tr><td> <p>43</p> </td> <td> <p>Peleteria (peles com pêlo*) e suas obras; peleteria (peles com pêlo*) artificial</p> </td> </tr><tr><td> <p>44</p> </td> <td> <p>Madeira, carvão vegetal e obras de madeira</p> </td> </tr><tr><td> <p>45</p> </td> <td> <p>Cortiça e suas obras</p> </td> </tr><tr><td> <p>46</p> </td> <td> <p>Obras de espartaria ou de cestaria</p> </td> </tr><tr><td> <p>47</p> </td> <td> <p>Pastas de madeira ou de outras matérias fibrosas celulósicas; papel ou cartão de reciclar (desperdícios e aparas)</p> </td> </tr><tr><td> <p>48</p> </td> <td> <p>Papel e cartão; obras de pasta de celulose, de papel ou de cartão</p> </td> </tr><tr><td> <p>49</p> </td> <td> <p>Livros, jornais, gravuras e outros produtos das indústrias gráficas; textos manuscritos ou datilografados, planos e plantas</p> </td> </tr><tr><td> <p>50</p> </td> <td> <p>Seda</p> </td> </tr><tr><td> <p>51</p> </td> <td> <p>Lã e pêlos finos ou grosseiros; fios e tecidos de crina</p> </td> </tr><tr><td> <p>52</p> </td> <td> <p>Algodão</p> </td> </tr><tr><td> <p>53</p> </td> <td> <p>Outras fibras têxteis vegetais; fios de papel e tecido de fios de papel</p> </td> </tr><tr><td> <p>54</p> </td> <td> <p>Filamentos sintéticos ou artificiais</p> </td> </tr><tr><td> <p>55</p> </td> <td> <p>Fibras sintéticas ou artificiais, descontínuas</p> </td> </tr><tr><td> <p>56</p> </td> <td> <p>Pastas ("ouates"), feltros e falsos tecidos; fios especiais; cordéis, cordas e cabos; artigos de cordoaria</p> </td> </tr><tr><td> <p>57</p> </td> <td> <p>Tapetes e outros revestimentos para pavimentos, de matérias têxteis</p> </td> </tr><tr><td> <p>58</p> </td> <td> <p>Tecidos especiais; tecidos tufados; rendas; tapeçarias; passamanarias; bordados</p> </td> </tr><tr><td> <p>59</p> </td> <td> <p>Tecidos impregnados, revestidos, recobertos ou estratificados; artigos para usos técnicos de matérias têxteis</p> </td> </tr><tr><td> <p>60</p> </td> <td> <p>Tecidos de malha</p> </td> </tr><tr><td> <p>61</p> </td> <td> <p>Vestuário e seus acessórios, de malha</p> </td> </tr><tr><td> <p>62</p> </td> <td> <p>Vestuário e seus acessórios, exceto de malha</p> </td> </tr><tr><td> <p>63</p> </td> <td> <p>Outros artefatos têxteis confeccionados; sortidos; artefatos de matérias têxteis, calçados, chapéus e artefatos de uso semelhante, usados; trapos</p> </td> </tr><tr><td> <p>64</p> </td> <td> <p>Calçados, polainas e artefatos semelhantes, e suas partes</p> </td> </tr><tr><td> <p>65</p> </td> <td> <p>Chapéus e artefatos de uso semelhante, e suas partes</p> </td> </tr><tr><td> <p>66</p> </td> <td> <p>Guarda-chuvas, sombrinhas, guarda-sóis, bengalas, bengalas-assentos, chicotes, e suas partes</p> </td> </tr><tr><td> <p>67</p> </td> <td> <p>Penas e penugem preparadas, e suas obras; flores artificiais; obras de cabelo</p> </td> </tr><tr><td> <p>68</p> </td> <td> <p>Obras de pedra, gesso, cimento, amianto, mica ou de matérias semelhantes</p> </td> </tr><tr><td> <p>69</p> </td> <td> <p>Produtos cerâmicos</p> </td> </tr><tr><td> <p>70</p> </td> <td> <p>Vidro e suas obras</p> </td> </tr><tr><td> <p>71</p> </td> <td> <p>Pérolas naturais ou cultivadas, pedras preciosas ou semipreciosas e semelhantes, metais preciosos, metais folheados ou chapeados de metais preciosos, e suas obras; bijuterias; moedas</p> </td> </tr><tr><td> <p>72</p> </td> <td> <p>Ferro fundido, ferro e aço</p> </td> </tr><tr><td> <p>73</p> </td> <td> <p>Obras de ferro fundido, ferro ou aço</p> </td> </tr><tr><td> <p>74</p> </td> <td> <p>Cobre e suas obras</p> </td> </tr><tr><td> <p>75</p> </td> <td> <p>Níquel e suas obras</p> </td> </tr><tr><td> <p>76</p> </td> <td> <p>Alumínio e suas obras</p> </td> </tr><tr><td> <p>77</p> </td> <td> <p>(Reservado para uma eventual utilização futura no SH)</p> </td> </tr><tr><td> <p>78</p> </td> <td> <p>Chumbo e suas obras</p> </td> </tr><tr><td> <p>79</p> </td> <td> <p>Zinco e suas obras</p> </td> </tr><tr><td> <p>80</p> </td> <td> <p>Estanho e suas obras</p> </td> </tr><tr><td> <p>81</p> </td> <td> <p>Outros metais comuns; ceramais ("cermets"); obras dessas matérias</p> </td> </tr><tr><td> <p>82</p> </td> <td> <p>Ferramentas, artefatos de cutelaria e talheres, e suas partes, de metais comuns</p> </td> </tr><tr><td> <p>83</p> </td> <td> <p>Obras diversas de metais comuns</p> </td> </tr><tr><td> <p>84</p> </td> <td> <p>Reatores nucleares, caldeiras, máquinas, aparelhos e instrumentos mecânicos, e suas partes</p> </td> </tr><tr><td> <p>85</p> </td> <td> <p>Máquinas, aparelhos e materiais elétricos, e suas partes; aparelhos de gravação ou de reprodução de som, aparelhos de gravação ou de reprodução de imagens e de som em televisão, e suas partes e acessórios</p> </td> </tr><tr><td> <p>86</p> </td> <td> <p>Veículos e material para vias férreas ou semelhantes, e suas partes; aparelhos mecânicos (incluídos os eletromecânicos) de sinalização para vias de comunicação</p> </td> </tr><tr><td> <p>87</p> </td> <td> <p>Veículos automóveis, tratores, ciclos e outros veículos terrestres, suas partes e acessórios</p> </td> </tr><tr><td> <p>88</p> </td> <td> <p>Aeronaves e aparelhos espaciais, e suas partes</p> </td> </tr><tr><td> <p>89</p> </td> <td> <p>Embarcações e estruturas flutuantes</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>Instrumentos e aparelhos de óptica, fotografia ou cinematografia, medida, controle ou de precisão; instrumentos e aparelhos médico-cirúrgicos; suas partes e acessórios</p> </td> </tr><tr><td> <p>91</p> </td> <td> <p>Aparelhos de relojoaria e suas partes</p> </td> </tr><tr><td> <p>92</p> </td> <td> <p>Instrumentos musicais, suas partes e acessórios</p> </td> </tr><tr><td> <p>93</p> </td> <td> <p>Armas e munições; suas partes e acessórios</p> </td> </tr><tr><td> <p>94</p> </td> <td> <p>Móveis, mobiliário médico-cirúrgico; colchões; iluminação e construção pré-fabricadas</p> </td> </tr><tr><td> <p>95</p> </td> <td> <p>Brinquedos, jogos, artigos para divertimento ou para esporte; suas partes e acessórios</p> </td> </tr><tr><td> <p>96</p> </td> <td> <p>Obras diversas</p> </td> </tr><tr><td> <p>97</p> </td> <td> <p>Objetos de arte, de coleção e antiguidades</p> </td> </tr><tr><td> <p>98</p> </td> <td> <p>(Reservado para usos especiais pelas Partes Contratantes)</p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>Operações especiais (utilizado exclusivamente pelo Brasil para classificar operações especiais na exportação)</p> </td> </tr></tbody></table>

4.2.2- Tabela Código Fiscal de Operação e Prestação - CFOP (ICMS): ver Item 3.2.1

4.3- CODIFICAÇÃO DA SITUAÇÃO TRIBUTÁRIA

4.3.1 - Tabela Código da Situação Tributária - CST (ICMS): ver Item 3.2.1

4.3.2 - Tabela Código de Tributação do IPI – CST\_IPI: Tabela externa publicada pela RFB.

4.3.3- Tabela Código de Situação Tributária do PIS – Tabela externa publicada pela RFB.

4.3.4 - Tabela Código de Situação Tributária da COFINS – Tabela externa publicada pela RFB.

4.4- CODIFICAÇÃO DO CONSUMO DE MERCADORIAS/SERVIÇOS DE FORNECIMENTO CONTÍNUO

4.4.1- Tabela Classificação de Itens de Energia Elétrica, Serviços de Comunicação e Telecomunicação.

Os itens das saídas de energia elétrica e os itens de serviço de comunicação ou de telecomunicação deverão ser classificados atendendo à codificação abaixo:

<table><tbody><tr><td> <p>Grupo</p> </td> <td> <p>Código</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>01. Assinatura</p> </td> <td> <p>0101</p> </td> <td> <p>Assinatura de serviços de telefonia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0102</p> </td> <td> <p>Assinatura de serviços de comunicação de dados</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0103</p> </td> <td> <p>Assinatura de serviços de TV por Assinatura</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0104</p> </td> <td> <p>Assinatura de serviços de provimento à internet</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0105</p> </td> <td> <p>Assinatura de outros serviços de multimídia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0199</p> </td> <td> <p>Assinatura de outros serviços</p> </td> </tr><tr><td> <p>02. Habilitação</p> </td> <td> <p>0201</p> </td> <td> <p>Habilitação de serviços de telefonia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0202</p> </td> <td> <p>Habilitação de serviços de comunicação de dados</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0203</p> </td> <td> <p>Habilitação de TV por Assinatura</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0204</p> </td> <td> <p>Habilitação de serviços de provimento à internet</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0205</p> </td> <td> <p>Habilitação de outros serviços multimídia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0299</p> </td> <td> <p>Habilitação de outros serviços</p> </td> </tr><tr><td rowspan="16"> <p>03. Serviço Medido</p> </td> <td> <p>0301</p> </td> <td> <p>Serviço Medido - chamadas locais</p> </td> </tr><tr><td> <p>0302</p> </td> <td> <p>Serviço Medido - chamadas interurbanas no Estado</p> </td> </tr><tr><td> <p>0303</p> </td> <td> <p>Serviço Medido - chamadas interurbanas para fora do Estado</p> </td> </tr><tr><td> <p>0304</p> </td> <td> <p>Serviço Medido - chamadas internacionais</p> </td> </tr><tr><td> <p>0305</p> </td> <td> <p>Serviço Medido - Números Especiais (0300/0500/0600/0800/etc.)</p> </td> </tr><tr><td> <p>0306</p> </td> <td> <p>Serviço Medido - comunicação de dados</p> </td> </tr><tr><td> <p>0307</p> </td> <td> <p>Serviço Medido - chamadas originadas em Roaming</p> </td> </tr><tr><td> <p>0308</p> </td> <td> <p>Serviço Medido - chamadas recebidas em Roaming</p> </td> </tr><tr><td> <p>0309</p> </td> <td> <p>Serviço Medido - adicional de chamada</p> </td> </tr><tr><td> <p>0310</p> </td> <td> <p>Serviço Medido - provimento de acesso à Internet</p> </td> </tr><tr><td> <p>0311</p> </td> <td> <p>Serviço Medido - pay-per-view (programação TV)</p> </td> </tr><tr><td> <p>0312</p> </td> <td> <p>Serviço Medido - Mensagem SMS</p> </td> </tr><tr><td> <p>0313</p> </td> <td> <p>Serviço Medido - Mensagem MMS</p> </td> </tr><tr><td> <p>0314</p> </td> <td> <p>Serviço Medido - outros mensagens</p> </td> </tr><tr><td> <p>0315</p> </td> <td> <p>Serviço Medido - serviço multimídia</p> </td> </tr><tr><td> <p>0399</p> </td> <td> <p>Serviço Medido - outros serviços</p> </td> </tr><tr><td rowspan="8"> <p>04. Serviço pré-pago</p> </td> <td> <p>0401</p> </td> <td> <p>Cartão Telefônico - Telefonia Fixa</p> </td> </tr><tr><td> <p>0402</p> </td> <td> <p>Cartão Telefônico - Telefonia Móvel</p> </td> </tr><tr><td> <p>0403</p> </td> <td> <p>Cartão de Provimento de acesso à internet</p> </td> </tr><tr><td> <p>0404</p> </td> <td> <p>Ficha Telefônica</p> </td> </tr><tr><td> <p>0405</p> </td> <td> <p>Recarga de Créditos - Telefonia Fixa</p> </td> </tr><tr><td> <p>0406</p> </td> <td> <p>Recarga de Créditos - Telefonia Móvel</p> </td> </tr><tr><td> <p>0407</p> </td> <td> <p>Recarga de Créditos - Provimento de acesso à Internet</p> </td> </tr><tr><td> <p>0499</p> </td> <td> <p>Outras cobranças realizadas de assinantes de plano serviço pré-pago</p> </td> </tr><tr><td> <p>05. Outros Serviços</p> </td> <td> <p>0501</p> </td> <td> <p>Serviço Adicional (substituição de número, troca de aparelho, emissão de 2ª via de conta, conta detalhada, etc.)</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0502</p> </td> <td> <p>Serviço Facilidades (identificador de chamadas, caixa postal, transferência temporária, não-perturbe, etc.)</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0599</p> </td> <td> <p>Outros Serviços</p> </td> </tr><tr><td rowspan="11"> <p>06. Energia Elétrica</p> </td> <td> <p>0601</p> </td> <td> <p>Energia Elétrica - Consumo</p> </td> </tr><tr><td> <p>0602</p> </td> <td> <p>Energia Elétrica - Demanda</p> </td> </tr><tr><td> <p>0603</p> </td> <td> <p>Energia Elétrica - Serviços (Vistoria de unidade consumidora, Aferição de Medidor, Ligação, Religação, Troca de medidor, etc.)</p> </td> </tr><tr><td> <p>0604</p> </td> <td> <p>Energia Elétrica - Encargos Emergenciais</p> </td> </tr><tr><td> <p>0605</p> </td> <td> <p>Tarifa de Uso dos Sistemas de Distribuição de Energia Elétrica - TUSD - Consumidor Cativo</p> </td> </tr><tr><td> <p>0606</p> </td> <td> <p>Tarifa de Uso dos Sistemas de Distribuição de Energia Elétrica - TUSD - Consumidor Livre</p> </td> </tr><tr><td> <p>0607</p> </td> <td> <p>Encargos de Conexão</p> </td> </tr><tr><td> <p>0608</p> </td> <td> <p>Tarifa de Uso dos Sistemas de Transmissão de Energia Elétrica - TUST - Consumidor Cativo</p> </td> </tr><tr><td> <p>0609</p> </td> <td> <p>Tarifa de Uso dos Sistemas de Transmissão de Energia Elétrica - TUST - Consumidor Livre</p> </td> </tr><tr><td> <p>0610</p> </td> <td> <p>Subvenção econômica para consumidores da subclasse “baixa renda”</p> </td> </tr><tr><td> <p>0699</p> </td> <td> <p>Energia Elétrica - Outros</p> </td> </tr><tr><td rowspan="10"> <p>07. Disponibilização de meios ou equipamentos</p> </td> <td> <p>0701</p> </td> <td> <p>de Aparelho Telefônico</p> </td> </tr><tr><td> <p>0702</p> </td> <td> <p>de Aparelho Identificador de chamadas</p> </td> </tr><tr><td> <p>0703</p> </td> <td> <p>de Modem</p> </td> </tr><tr><td> <p>0704</p> </td> <td> <p>de Rack</p> </td> </tr><tr><td> <p>0705</p> </td> <td> <p>de Sala/Recinto</p> </td> </tr><tr><td> <p>0706</p> </td> <td> <p>de Roteador</p> </td> </tr><tr><td> <p>0707</p> </td> <td> <p>de Servidor</p> </td> </tr><tr><td> <p>0708</p> </td> <td> <p>de Multiplexador</p> </td> </tr><tr><td> <p>0709</p> </td> <td> <p>de Decodificador/Conversor</p> </td> </tr><tr><td> <p>0799</p> </td> <td> <p>Outras disponibilizações</p> </td> </tr><tr><td> <p>08. Cobranças</p> </td> <td> <p>0801</p> </td> <td> <p>Cobrança de Serviços de Terceiros</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0802</p> </td> <td> <p>Cobrança de Seguros</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0803</p> </td> <td> <p>Cobrança de Financiamento de Aparelho/Serviços</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0804</p> </td> <td> <p>Cobrança de Juros de Mora</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0805</p> </td> <td> <p>Cobrança de Multa de Mora</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0806</p> </td> <td> <p>Cobrança de Conta de meses anteriores</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0807</p> </td> <td> <p>Cobrança de Taxa Iluminação Pública</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0808</p> </td> <td> <p>Retenção de ICMS-ST</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0899</p> </td> <td> <p>Outras Cobranças</p> </td> </tr><tr><td> <p>09. Deduções</p> </td> <td> <p>0901</p> </td> <td> <p>Dedução relativa a impugnação de serviços</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0902</p> </td> <td> <p>Dedução referente ajuste de conta</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0903</p> </td> <td> <p>Redutor – Energia Elétrica - In Nº 306/2003</p> <p>(PIS/COFINS/IRPJ/CSLL)</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0904</p> </td> <td> <p>Dedução relativa à multa pela interrupção de fornecimento</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0905</p> </td> <td> <p>Dedução relativa à distribuição de dividendos Eletrobrás</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0906</p> </td> <td> <p>Dedução relativa à subvenção econômica para consumidores da subclasse “baixa renda”</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>0999</p> </td> <td> <p>Outras deduções</p> </td> </tr><tr><td> <p>10. Serviço não medido</p> </td> <td> <p>1001</p> </td> <td> <p>Serviço não medido de serviços de telefonia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1002</p> </td> <td> <p>Serviço não medido de serviços de comunicação de dados</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1003</p> </td> <td> <p>Serviço não medido de serviços de TV por Assinatura</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1004</p> </td> <td> <p>Serviço não medido de serviços de provimento à internet</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1005</p> </td> <td> <p>Serviço não medido de outros serviços de multimídia</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1099</p> </td> <td> <p>Serviço não medido de outros serviços”</p> </td> </tr><tr><td> <p>11. Cessão de Meios de Rede</p> </td> <td> <p>1101</p> </td> <td> <p>Interconexão: Detraf, SMS, MMS</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1102</p> </td> <td> <p>Detrat, Transmissão</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1103</p> </td> <td> <p>Roaming</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1104</p> </td> <td> <p>Exploração Industrial de Linha Dedicada - EILD</p> </td> </tr><tr><td> <p> </p> </td> <td> <p>1199</p> </td> <td> <p>Outras Cessões de Meios de Rede</p> </td> </tr></tbody></table>

4.4.2- Tabela Classes de Consumo de Água Canalizada

Os registros das saídas de água canalizada serão consolidados segundo as classificações abaixo especificadas:

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial até R$ 50,00</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 500,01 a R$ 1000,00</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial até R$ 50,00</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 500,01 a R$ 1.000,00</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>01 registro por documento fiscal de consumo comercial/industrial acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>80</p> </td> <td> <p>01 registro consolidando os documentos de consumo de órgão público</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo até R$ 50,00</p> </td> </tr><tr><td> <p>91</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>92</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>93</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>94</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>95</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>96</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 500,01 a R$ 1.000,00</p> </td> </tr><tr><td> <p>97</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>01 registro por documento fiscal emitido</p> </td> </tr></tbody></table>

4.4.3- Tabela Classes de Consumo de Gás Canalizado

Os registros das saídas de gás canalizado serão consolidados segundo as classificações abaixo especificadas:

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial até R$ 50,00</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial de R$ 500,01 a R$ 1000,00</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial até R$ 50,00</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 500,01 a R$ 1.000,00</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>01 registro por documento fiscal de consumo comercial/industrial acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>80</p> </td> <td> <p>01 registro consolidando os documentos de consumo de órgão público</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo até R$ 50,00</p> </td> </tr><tr><td> <p>91</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 50,01 a R$ 100,00</p> </td> </tr><tr><td> <p>92</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 100,01 a R$ 200,00</p> </td> </tr><tr><td> <p>93</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 200,01 a R$ 300,00</p> </td> </tr><tr><td> <p>94</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 300,01 a R$ 400,00</p> </td> </tr><tr><td> <p>95</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 400,01 a R$ 500,00</p> </td> </tr><tr><td> <p>96</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 500,01 a R$ 1.000,00</p> </td> </tr><tr><td> <p>97</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo acima de R$ 1.000,01</p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>01 registro por documento fiscal emitido</p> </td> </tr></tbody></table>

4.4.4- Tabela Classes de Consumo dos Serviços de Comunicação e Telecomunicação

Os registros dos serviços de comunicação e de telecomunicação serão consolidados, quando permitidos, segundo as classificações abaixo especificadas:

<table><tbody><tr><td> <p>código</p> </td> <td> <p>descrição</p> </td> <td colspan="2"> <p>modelo</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física até R$ 50,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 50,01 a R$ 100,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 100,01 a R$ 200,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 200,01 a R$ 300,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 300,01 a R$ 400,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 400,01 a R$ 500,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>01 registro consolidando os documentos de consumo residencial/pessoa física de R$ 500,01 a R$ 1000,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>01 registro por documento fiscal de consumo residencial/pessoa física acima de R$ 1.000,01</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial até R$ 50,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 50,01 a R$ 100,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 100,01 a R$ 200,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 200,01 a R$ 300,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 300,01 a R$ 400,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 400,01 a R$ 500,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>01 registro consolidando os documentos de consumo comercial/industrial de R$ 500,01 a R$ 1.000,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>01 registro por documento fiscal de consumo comercial/industrial acima de R$ 1.000,01</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>70</p> </td> <td> <p>01 registro consolidando os documentos de consumo do poder público até R$ 50,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>71</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 50,01 a R$ 100,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>72</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 100,01 a R$ 200,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>73</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 200,01 a R$ 300,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>74</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 300,01 a R$ 400,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>75</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 400,01 a R$ 500,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>76</p> </td> <td> <p>01 registro consolidando os documentos de consumo poder público de R$ 500,01 a R$ 1.000,00</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>77</p> </td> <td> <p>01 registro por documento fiscal de consumo poder público acima de R$ 1.000,01</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>78</p> </td> <td> <p>01 registro por documento fiscal de consumo de órgão público isento do ICMS</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>79</p> </td> <td> <p>01 registro por documento fiscal de consumo de órgãos semipúblicos</p> </td> <td> <p>-</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo até R$ 50,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>91</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 50,01 a R$ 100,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>92</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 100,01 a R$ 200,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>93</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 200,01 a R$ 300,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>94</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 300,01 a R$ 400,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>95</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 400,01 a R$ 500,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>96</p> </td> <td> <p>01 registro consolidando os documentos de outros tipos de consumo de R$ 500,01 a R$ 1.000,00</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>97</p> </td> <td> <p>01 registro por documento fiscal de outros tipos de consumo acima de R$ 1.000,01</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>01 registro por documento fiscal emitido</p> </td> <td> <p>21</p> </td> <td> <p>22</p> </td> </tr></tbody></table>

4.4.5 Tabela – Faixa de Consumo de Energia Elétrica

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>descrição</p> </td> </tr><tr><td> <p>00</p> </td> <td> <p>01 registro consolidando o consumo residencial até 100 kWh</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>01 registro consolidando o consumo residencial de 101 a 300 kWh</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>01 registro consolidando o consumo residencial de 301 a 500 kWh</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>01 registro consolidando o consumo residencial de 501 a 1000 kWh</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>01 registro consolidando o consumo residencial acima de 1000 kWh</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>01 registro consolidando o consumo industrial até 20.000 kWh</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>01 registro por documento fiscal emitido para consumo industrial acima de 20.000 kWh</p> </td> </tr><tr><td> <p>40</p> </td> <td> <p>01 registro consolidando o consumo de comércio e/ou serviços até 2.000 kWh</p> </td> </tr><tr><td> <p>41</p> </td> <td> <p>01 registro por documento fiscal emitido para consumo de comércio e/ou serviços acima de 2.000 kWh</p> </td> </tr><tr><td> <p>60</p> </td> <td> <p>01 registro consolidando o consumo rural até 2.000 kWh</p> </td> </tr><tr><td> <p>61</p> </td> <td> <p>01 registro por documento fiscal emitido para consumo rural acima de 2.000 kWh</p> </td> </tr><tr><td> <p>70</p> </td> <td> <p>01 registro consolidando todo o consumo do poder público</p> </td> </tr><tr><td> <p>71</p> </td> <td> <p>01 registro consolidando todo o consumo de iluminação pública</p> </td> </tr><tr><td> <p>72</p> </td> <td> <p>01 registro consolidando todo o consumo do serviço público</p> </td> </tr><tr><td> <p>80</p> </td> <td> <p>01 registro consolidando todo o consumo próprio</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>01 registro por documento fiscal emitido para outras unidades da federação</p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>01 registro por documento fiscal emitido</p> </td> </tr></tbody></table>

4.4.6- Tabela de Códigos dos Totalizadores Parciais da REDUÇÃO Z

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Nome do Totalizador</p> </td> <td> <p>Conteúdo do Totalizador</p> </td> </tr><tr><td> <p>T<em>nnnn</em></p> </td> <td> <p>Tributado ICMS</p> </td> <td> <p>Valores de operações tributadas pelo ICMS, onde "<em>nnnn"</em> representa a carga tributária efetiva do imposto com duas casas decimais. Exemplo: T1800 (carga tributária efetiva = 18,00%)</p> </td> </tr><tr><td> <p>XxT<em>nnnn</em></p> </td> <td> <p>Tributado ICMS</p> </td> <td> <p>Valores de operações tributadas pelo ICMS, onde “xx” representa o nº do totalizador, podendo variar de 01 a 30 e "<em>nnnn"</em> representa a carga tributária efetiva do imposto com duas casas decimais. Exemplo: 02T1800 (carga tributária efetiva = 18,00%)</p> </td> </tr><tr><td> <p>S<em>nnnn</em></p> </td> <td> <p>Tributado ISSQN</p> </td> <td> <p>Valores de operações tributadas pelo ISSQN, onde "<em>nnnn"</em> representa a carga tributária efetiva do imposto com duas casas decimais. Exemplo: S0500 (carga tributária efetiva = 5,00%)</p> </td> </tr><tr><td> <p>XxS<em>nnnn</em></p> </td> <td> <p>Tributado ISSQN</p> </td> <td> <p>Valores de operações tributadas pelo ISSQN, onde “xx” representa o nº do totalizador, podendo variar de 01 a 30 e "<em>nnnn"</em> representa a carga tributária efetiva do imposto com duas casas decimais. Exemplo: 02S1800 (carga tributária efetiva = 18,00%)</p> </td> </tr><tr><td> <p>F<em>n</em></p> </td> <td> <p>Substituição Tributária – ICMS</p> </td> <td> <p>Valores de operações sujeitas ao ICMS, tributadas por Substituição Tributária, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>I<em>n</em></p> </td> <td> <p>Isento – ICMS</p> </td> <td> <p>Valores de operações Isentas do ICMS, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>N<em>n</em></p> </td> <td> <p>Não-incidência – ICMS</p> </td> <td> <p>Valores de operações com Não Incidência do ICMS, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>FS<em>n</em></p> </td> <td> <p>Substituição Tributária – ISSQN</p> </td> <td> <p>Valores de operações sujeitas ao ISSQN, tributadas por Substituição Tributária, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>IS<em>n</em></p> </td> <td> <p>Isento – ISSQN</p> </td> <td> <p>Valores de operações Isentas do ISSQN, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>NS<em>n</em></p> </td> <td> <p>Não-incidência – ISSQN</p> </td> <td> <p>Valores de operações com Não Incidência do ISSQN, onde "<em>n"</em> representa o número do totalizador.</p> </td> </tr><tr><td> <p>OPNF</p> </td> <td> <p>Operações Não Fiscais</p> </td> <td> <p>Somatório dos valores acumulados nos totalizadores relativos às Operações Não Fiscais registradas no ECF.</p> </td> </tr><tr><td> <p>DT</p> </td> <td> <p>Desconto – ICMS</p> </td> <td> <p>Valores relativos a descontos incidentes sobre operações sujeitas ao ICMS</p> </td> </tr><tr><td> <p>DS</p> </td> <td> <p>Desconto – ISSQN</p> </td> <td> <p>Valores relativos a descontos incidentes sobre operações sujeitas ao ISSQN</p> </td> </tr><tr><td> <p>DO</p> </td> <td> <p>Desconto – Operações Não Fiscais</p> </td> <td> <p>Valores relativos a descontos incidentes sobre Operações Não Fiscais</p> </td> </tr><tr><td> <p>AT</p> </td> <td> <p>Acréscimo – ICMS</p> </td> <td> <p>Valores relativos a acréscimos incidentes sobre operações sujeitas ao ICMS</p> </td> </tr><tr><td> <p>AS</p> </td> <td> <p>Acréscimo – ISSQN</p> </td> <td> <p>Valores relativos a acréscimos incidentes sobre operações sujeitas ao ISSQN</p> </td> </tr><tr><td> <p>AO</p> </td> <td> <p>Acréscimo – Operações Não Fiscais</p> </td> <td> <p>Valores relativos a acréscimos incidentes sobre Operações Não Fiscais</p> </td> </tr><tr><td> <p>Can-T</p> </td> <td> <p>Cancelamento – ICMS</p> </td> <td> <p>Valores das operações sujeitas ao ICMS, canceladas.</p> </td> </tr><tr><td> <p>Can-S</p> </td> <td> <p>Cancelamento – ISSQN</p> </td> <td> <p>Valores das operações sujeitas ao ISSQN, canceladas.</p> </td> </tr><tr><td> <p>Can-O</p> </td> <td> <p>Cancelamento – Operações Não Fiscais</p> </td> <td> <p>Valores relativos a Operações Não Fiscais, canceladas.</p> </td> </tr><tr><td> <p>IOF</p> </td> <td> <p>Imposto sobre Operações Financeiras</p> </td> <td> <p>Valores relativos ao Imposto sobre Operações Financeiras, acrescido ao valor das operações.</p> </td> </tr></tbody></table>

4.5- Tabelas da RFB

4.5.1- Tabela de Códigos da Classe de Enquadramento do IPI - Tabela publicada pela RFB.

4.5.2- Tabela de Código de Selo de Controle - Tabela publicada pela RFB.

4.5.3 - Tabela Código de Enquadramento Legal do IPI – Tabela externa publicada pela RFB.

4.5.4 - Tabela Código de Ajuste da Apuração do IPI – Tabela externa publicada pela RFB.

5\. – TABELAS DE AJUSTES DO LANÇAMENTO E APURAÇÃO

5.1- AJUSTES DOS SALDOS DA APURAÇÃO DO ICMS

5.1.1- Tabela de Códigos de Ajustes da Apuração do ICMS – Tabela de códigos de ajustes da apuração que será disponibilizada pelas administrações tributárias, conforme regras abaixo especificadas:

Regras de formação do Código de Ajuste da Apuração do ICMS:

O Código do Ajuste da Apuração (Oito caracteres) identificará a unidade da federação criadora do código, a identificação do campo a ser ajustado na apuração do ICMS e código da descrição da ocorrência, e obedecerá a seguinte estrutura:

1\. Os dois primeiros caracteres (UF) referem-se à unidade da federação do estabelecimento;

2\. O caractere seguinte refere-se à apuração própria ou da substituição tributária, onde:

0 – ICMS e

1 – ICMS ST.

3\. O quarto caractere refere-se à UTILIZAÇÃO e identificará o campo a ser ajustado:

0 – Outros débitos;

1 – Estorno de créditos;

2 – Outros créditos;

3 – Estorno de débitos;

4 – Deduções do imposto apurado.

5 – Débito especial.

4\. Os quatro caracteres seguintes, SEQÜÊNCIA, iniciando-se por 0001 deverá ser referente a identificação do tipo de ajuste deixando sempre um código genérico para a possibilidade de outras ocorrências não previstas.

UF Apuração Utilização Seqüência

AC 0 0 – Outros Débitos 0001

AC 1 1 – Estorno de crédito 0001

AC 0 2 – Outros créditos 0001 (motivo a)

AC 0 2 – Outros créditos 0002 (motivo b) apuração da Substituição Tributária

AC 1 2 – Outros créditos 0001 (motivo c)

AC 1 3 – Estorno de débito 0001

AC 0 4 – Deduções 0001

MG 0 5 – Débito especial 0001

Ex.: Código SC110001– Código criado pelo estado de Santa Catarina e refere-se a apuração da Substituição Tributária, Estorno de créditos, e descrição de ajuste 0001.

Obs.: Caso a UF não disponibilize a Tabela de Ajuste referida acima, o contribuinte poderá utilizar a tabela abaixo, substituindo o XX pela sigla do estado, o terceiro e quarto caractere conforme indicação acima (itens 2 e 3) e inserindo como campo SEQUÊNCIA a expressão 9999, para efetuar os ajustes necessários à apuração do tributo, utilizando obrigatoriamente o campo descrição complementar do ajuste para descrever o motivo do ajuste.

Código Descrição

XX009999 - Outros débitos para ajuste de apuração ICMS para a UF XX;

XX109999 - Outros débitos para ajuste de apuração ICMS ST para a UF XX;

XX019999 - Estorno de créditos para ajuste de apuração ICMS para a UF XX;

XX119999 - Estorno de créditos para ajuste de apuração ICMS ST para a UF XX;

XX029999 - Outros créditos para ajuste de apuração ICMS para a UF XX;

XX129999 - Outros créditos para ajuste de apuração ICMS ST para a UF XX;

XX039999 - Estorno de débitos para ajuste de apuração ICMS para a UF XX;

XX139999 - Estorno de débitos para ajuste de apuração ICMS ST para a UF XX;

XX049999 - Deduções do imposto apurado na apuração ICMS para a UF XX;

XX149999 - Deduções do imposto apurado na apuração ICMS ST para a UF XX.

XX059999 – Débito especial de ICMS para a UF XX;

XX159999 - Débito especial de ICMS ST para a UF XX.

5.2 – TABELA DE INFORMAÇÕES ADICIONAIS DA APURAÇÃO – VALORES DECLARATÓRIOS

Tabela a ser disponibilizada pelas administrações tributárias com a seguinte estrutura: dois campos, sendo a primeira parte do campo com a sigla da unidade federada com dois caracteres alfa e a segunda parte do campo com seis caracteres com conteúdo numérico, e, o segundo campo, a descrição.

Os valores da tabela 5.2 não influenciam na apuração do imposto.

5.3 – TABELA DE AJUSTES E INFORMAÇÕES DE VALORES PROVENIENTES DE DOCUMENTO FISCAL

Tabela a ser disponibilizada pelas administrações tributárias, conforme regras de formação abaixo:

<table><tbody><tr><td colspan="14"> <p>CÓDIGO DE OCORRÊNCIA DE AJUSTE DE ICMS</p> </td> </tr><tr><td colspan="12"> <p>Itens Padrões a Todos os Estados</p> </td> <td colspan="2"> <p>Item Variável</p> </td> </tr><tr><td> <p>UF</p> </td> <td colspan="3"> <p>Reflexo na Apuração ICMS</p> </td> <td colspan="2"> <p>Tipo de Apuração</p> </td> <td colspan="2"> <p>Responsabilidade</p> </td> <td colspan="2"> <p>Influência no Recolhimento</p> </td> <td colspan="2"> <p>Origem da Tributação</p> </td> <td colspan="2"> <p>Ajuste de ICMS</p> </td> </tr><tr><td> <p>Cód.</p> </td> <td colspan="2"> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> <td> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> <td> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> <td> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> <td> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> <td> <p>Cód.</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>0</p> </td> <td> <p>C - Crédito por Entrada</p> </td> <td> <p>0</p> </td> <td> <p>Operação Própria</p> </td> <td> <p>0</p> </td> <td> <p>Própria</p> </td> <td> <p>0</p> </td> <td> <p>A apurar</p> </td> <td> <p>0</p> </td> <td> <p>Mercadoria</p> </td> <td> <p>000</p> </td> <td> <p>Operação Normal</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>C - Outros Créditos</p> </td> <td> <p>1</p> </td> <td> <p>Operação por ST</p> </td> <td> <p>1</p> </td> <td> <p>Solidária</p> </td> <td> <p>1</p> </td> <td> <p>Recolhimento espontâneo</p> </td> <td> <p>1</p> </td> <td> <p>Transporte</p> </td> <td> <p>001</p> </td> <td> <p>Dif. de Alíquota</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>2</p> </td> <td> <p>C - Estorno de Débito</p> </td> <td> <p>2</p> </td> <td> <p>Outras Apurações</p> </td> <td> <p>9</p> </td> <td> <p>Informativo</p> </td> <td> <p>2</p> </td> <td> <p>Recolhimento por autuação</p> </td> <td> <p>2</p> </td> <td> <p>Comunicação</p> </td> <td> <p>002</p> </td> <td> <p>Transf. de Crédito</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>3</p> </td> <td> <p>D - Débito por Saída</p> </td> <td> <p>9</p> </td> <td> <p>Informativo</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>9</p> </td> <td> <p>Informativo</p> </td> <td> <p>3</p> </td> <td> <p>Energia Elétrica</p> </td> <td> <p>003</p> </td> <td> <p>Compensação de Saldo</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>4</p> </td> <td> <p>D - Outros Débitos</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>9</p> </td> <td> <p>Outras</p> </td> <td> <p>004</p> </td> <td> <p>Antecipação Tributária</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>5</p> </td> <td> <p>D - Estorno de Crédito</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>005</p> </td> <td> <p>ST - Dif. de Alíquota</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>6</p> </td> <td> <p>Dedução</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>006</p> </td> <td> <p>Reembolso Comercial</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>7</p> </td> <td> <p>Débitos especiais</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>007</p> </td> <td> <p>Desconto pelo ICMS</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p>9</p> </td> <td> <p>Informativo</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>008</p> </td> <td> <p>Ativo Permanente</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>009</p> </td> <td> <p>Crédito Presumido</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>010</p> </td> <td> <p>Lançamento Extemporâneo</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>011</p> </td> <td> <p>Restituição de ICMS/ST - ressarcimento</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>012</p> </td> <td> <p>Restituição de ICMS/ST - Abatimento</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>013</p> </td> <td> <p>Restituição de ICMS/ST - creditamento</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>014</p> </td> <td> <p>ST - Transporte</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>015</p> </td> <td> <p>Origem em Autuações</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>016</p> </td> <td> <p>ICMS – Importação (combustíveis)</p> </td> </tr><tr><td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>017</p> </td> <td> <p>Importação</p> </td> </tr><tr><td> <p> </p> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>999</p> </td> <td> <p>Outros Ajustes</p> </td> </tr><tr><td colspan="12"> <p>Estrutura do Código: AABCDDEFG</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td colspan="2"> <p>AA</p> </td> <td colspan="10"> <p>identifica a unidade da federação;</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td colspan="2"> <p>B</p> </td> <td colspan="12"> <p>informa se há reflexo na apuração de ICMS; ou se há reflexo após a apuração; ou se não tem nenhum reflexo - informativo;</p> </td> </tr><tr><td colspan="2"> <p>C</p> </td> <td colspan="12"> <p>informa o tipo de apuração de ICMS ou se é informativo;</p> </td> </tr><tr><td colspan="2"> <p>D</p> </td> <td colspan="12"> <p>informa a responsabilidade - própria ou solidária ou se é informativo;</p> </td> </tr><tr><td colspan="2"> <p>E</p> </td> <td colspan="12"> <p>informa se o ICMS foi recolhido antecipadamente ou se ainda será recolhido ou se é informativo;</p> </td> </tr><tr><td colspan="2"> <p>F</p> </td> <td colspan="12"> <p>informa a origem da tributação.</p> </td> </tr><tr><td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr></tbody></table>

5.4- TABELA DE CÓDIGOS DAS OBRIGAÇÕES DE ICMS A RECOLHER

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>descrição</p> </td> </tr><tr><td> <p>000</p> </td> <td> <p>ICMS a recolher</p> </td> </tr><tr><td> <p>001</p> </td> <td> <p>ICMS da substituição tributária pelas entradas</p> </td> </tr><tr><td> <p>002</p> </td> <td> <p>ICMS da substituição tributária pelas saídas para o Estado</p> </td> </tr><tr><td> <p>003</p> </td> <td> <p>Antecipação do diferencial de alíquotas do ICMS</p> </td> </tr><tr><td> <p>004</p> </td> <td> <p>Antecipação do ICMS da importação</p> </td> </tr><tr><td> <p>005</p> </td> <td> <p>Antecipação tributária</p> </td> </tr><tr><td> <p>006</p> </td> <td> <p>ICMS resultante da alíquota adicional dos itens incluídos no Fundo de Combate à Pobreza</p> </td> </tr><tr><td> <p>090</p> </td> <td> <p>Outras obrigações do ICMS</p> </td> </tr><tr><td> <p>999</p> </td> <td> <p>ICMS da substituição tributária pelas saídas para outro Estado</p> </td> </tr></tbody></table>

5.5- TABELA DE TIPOS DE UTILIZAÇÃO DOS CRÉDITOS FISCAIS - ICMS.

Tabela de código a ser disponibilizada pelas administrações tributárias com a seguinte estrutura: dois campos, sendo a primeira parte do primeiro campo com a sigla da unidade da federação (dois caracteres alfa) e a segunda parte do campo com o tipo de utilização dos créditos fiscais (dois caracteres numéricos) e outro campo com a respectiva descrição.

Obs.: Caso a UF não disponibilize a Tabela de tipo de utilização de créditos fiscais, o contribuinte poderá utilizar a tabela abaixo, substituindo o XX pela sigla do estado e os dois caracteres seguintes:

XX01 – Dedução;

XX21 – Compensação;

XX41 – Transferência;

XX61 – Restituição;

XX81 – Estorno;

XX99 – Outros.

APÊNDICE B – LEIAUTE DA ESCRITURAÇÃO FISCAL DIGITAL

DOS BLOCOS E REGISTROS DO LEIAUTE DA EFD

BLOCO 0: ABERTURA, IDENTIFICAÇÃO E REFERÊNCIAS

**REGISTRO 0000**: ABERTURA DO ARQUIVO DIGITAL E IDENTIFICAÇÃO DA ENTIDADE

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0000”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_VER</p> </td> <td> <p>Código da versão do leiaute conforme a tabela indicada no Ato Cotepe .</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_FIN</p> </td> <td> <p>Código da finalidade do arquivo:</p> <p>0 - Remessa do arquivo original;</p> <p>1 - Remessa do arquivo substituto.</p> </td> <td> <p>N</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial das informações contidas no arquivo.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_FIN</p> </td> <td> <p>Data final das informações contidas no arquivo.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NOME</p> </td> <td> <p>Nome empresarial da entidade.</p> </td> <td> <p>C</p> </td> <td> <p>100</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CNPJ</p> </td> <td> <p>Número de inscrição da entidade no CNPJ.</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CPF</p> </td> <td> <p>Número de inscrição da entidade no CPF.</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>UF</p> </td> <td> <p>Sigla da unidade da federação da entidade.</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>IE</p> </td> <td> <p>Inscrição Estadual da entidade.</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_MUN</p> </td> <td> <p>Código do município do domicílio fiscal da entidade, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>IM</p> </td> <td> <p>Inscrição Municipal da entidade.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>SUFRAMA</p> </td> <td> <p>Inscrição da entidade na Suframa</p> </td> <td> <p>C</p> </td> <td> <p>009*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>IND_PERFIL</p> </td> <td> <p> Perfil de apresentação do arquivo fiscal;</p> <p>A – Perfil A;</p> <p>B – Perfil B.;</p> <p>C – Perfil C.</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>IND_ATIV</p> </td> <td> <p>Indicador de tipo de atividade:</p> <p>0 – Industrial ou equiparado a industrial;</p> <p>1 – Outros.</p> </td> <td> <p>N</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 0

Ocorrência - um (por arquivo)

**REGISTRO 0001**: ABERTURA DO BLOCO 0

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0001”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados.</p> </td> <td> <p>N</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO 0005**: DADOS COMPLEMENTARES DA ENTIDADE

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0005”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>FANTASIA</p> </td> <td> <p>Nome de fantasia associado ao nome empresarial.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CEP</p> </td> <td> <p>Código de Endereçamento Postal.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>END</p> </td> <td> <p>Logradouro e endereço do imóvel.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM</p> </td> <td> <p>Número do imóvel.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COMPL</p> </td> <td> <p>Dados complementares do endereço.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>BAIRRO</p> </td> <td> <p>Bairro em que o imóvel está situado.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>FONE</p> </td> <td> <p>Número do telefone.</p> </td> <td> <p>C</p> </td> <td> <p>10*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>FAX</p> </td> <td> <p>Número do fax.</p> </td> <td> <p>C</p> </td> <td> <p>10*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>EMAIL</p> </td> <td> <p>Endereço do correio eletrônico.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 2

Ocorrência - um (por arquivo)

**REGISTRO 0015**: DADOS DO CONTRIBUINTE SUBSTITUTO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0015"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UF_ST</p> </td> <td> <p>Sigla da unidade da federação do contribuinte substituído</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IE_ST</p> </td> <td> <p>Inscrição Estadual de contribuinte substituto na unidade da federação do contribuinte substituído</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 0100**: DADOS DO CONTABILISTA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0100”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NOME</p> </td> <td> <p>Nome do contabilista.</p> </td> <td> <p>C</p> </td> <td> <p>100</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CPF</p> </td> <td> <p>Número de inscrição do contabilista no CPF.</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CRC</p> </td> <td> <p>Número de inscrição do contabilista no Conselho Regional de Contabilidade.</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CNPJ</p> </td> <td> <p>Número de inscrição do escritório de contabilidade no CNPJ, se houver.</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CEP</p> </td> <td> <p>Código de Endereçamento Postal.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>END</p> </td> <td> <p>Logradouro e endereço do imóvel.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NUM</p> </td> <td> <p>Número do imóvel.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COMPL</p> </td> <td> <p>Dados complementares do endereço.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>BAIRRO</p> </td> <td> <p>Bairro em que o imóvel está situado.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>FONE</p> </td> <td> <p>Número do telefone.</p> </td> <td> <p>C</p> </td> <td> <p>10*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>FAX</p> </td> <td> <p>Número do fax.</p> </td> <td> <p>C</p> </td> <td> <p>10*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>EMAIL</p> </td> <td> <p>Endereço do correio eletrônico.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>COD_MUN</p> </td> <td> <p>Código do município, conforme tabela IBGE.</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 2

Ocorrência - um (por arquivo)

**REGISTRO 0150**: TABELA DE CADASTRO DO PARTICIPANTE

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0150”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código de identificação do participante no arquivo.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NOME</p> </td> <td> <p>Nome pessoal ou empresarial do participante.</p> </td> <td> <p>C</p> </td> <td> <p>100</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PAIS</p> </td> <td> <p>Código do país do participante, conforme a tabela indicada no item 3.2.1</p> </td> <td> <p>N</p> </td> <td> <p> </p> <p>005</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CNPJ</p> </td> <td> <p>CNPJ do participante.</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CPF</p> </td> <td> <p>CPF do participante.</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IE</p> </td> <td> <p>Inscrição Estadual do participante.</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_MUN</p> </td> <td> <p>Código do município, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>SUFRAMA</p> </td> <td> <p>Número de inscrição do participante na Suframa.</p> </td> <td> <p>C</p> </td> <td> <p>009*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>END</p> </td> <td> <p>Logradouro e endereço do imóvel</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>NUM</p> </td> <td> <p>Número do imóvel</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>COMPL</p> </td> <td> <p>Dados complementares do endereço</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>BAIRRO</p> </td> <td> <p>Bairro em que o imóvel está situado</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

REGISTRO **0175**: Alteração da Tabela de Cadastro de Participante

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0175”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_ALT</p> </td> <td> <p>Data de alteração do cadastro</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NR_CAMPO</p> </td> <td> <p>Número do campo alterado (Somente campos 03 a 13)</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CONT_ANT</p> </td> <td> <p>Conteúdo anterior do campo</p> </td> <td> <p>C</p> </td> <td> <p>100</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Os dados informados neste registro serão válidos até as 24:00 horas do dia anterior à data de alteração.

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO 0190**: IDENTIFICAÇÃO DAS UNIDADES DE MEDIDA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0190"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UNID</p> </td> <td> <p>Código da unidade de medida</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR</p> </td> <td> <p>Descrição da unidade de medida</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico: 2

Ocorrência: Vários por arquivo

**REGISTRO 0200**: TABELA DE IDENTIFICAÇÃO DO ITEM (PRODUTO E SERVIÇOS)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0200"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR_ITEM</p> </td> <td> <p>Descrição do item</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_BARRA</p> </td> <td> <p>Representação alfanumérico do código de barra do produto, se houver</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_ANT_ITEM</p> </td> <td> <p>Código anterior do item com relação à última informação apresentada.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID_INV</p> </td> <td> <p>Unidade de medida utilizada na quantificação de estoques. </p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>TIPO_ITEM</p> </td> <td> <p>Tipo do item – Atividades Industriais, Comerciais e Serviços:</p> <p>00 – Mercadoria para Revenda;</p> <p>01 – Matéria-Prima;</p> <p>02 – Embalagem;</p> <p>03 – Produto em Processo;</p> <p>04 – Produto Acabado;</p> <p>05 – Subproduto;</p> <p>06 – Produto Intermediário;</p> <p>07 – Material de Uso e Consumo;</p> <p>08 – Ativo Imobilizado;</p> <p>09 – Serviços;</p> <p>10 – Outros insumos;</p> <p>99 – Outras</p> </td> <td> <p>N</p> </td> <td> <p>2</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_NCM</p> </td> <td> <p>Código da Nomenclatura Comum do Mercosul</p> </td> <td> <p>C</p> </td> <td> <p>008</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>EX_IPI</p> </td> <td> <p>Código EX, conforme a TIPI</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>COD_GEN</p> </td> <td> <p>Código do gênero do item, conforme a Tabela 4.2.1</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_LST</p> </td> <td> <p>Código do serviço conforme lista do Anexo I da Lei Complementar Federal nº 116/03.</p> </td> <td> <p>N</p> </td> <td> <p>004</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota de ICMS aplicável ao item nas operações internas</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações:

1\. O Código do Item deverá ser preenchido com as informações utilizadas na última ocorrência do período.

2\. O campo COD\_NCM é obrigatório:

2.1) para empresas industriais e equiparadas a industrial, referente aos itens correspondentes à atividade fim, ou quando gerarem créditos e débitos de IPI;

2.2) para contribuintes de ICMS que sejam substitutos tributários;

2.3) para empresas que realizarem operações de exportação ou importação.”

3\. O campo COD\_GEN é obrigatório a todos os contribuintes somente na aquisição de produtos primários.

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 0205**: ALTERAÇÃO DO ITEM

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0205"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DESCR_ANT_ITEM</p> </td> <td> <p>Descrição anterior do item</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial de utilização da descrição do item</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_FIM</p> </td> <td> <p>Data final de utilização da descrição do item</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_ANT_ITEM</p> </td> <td> <p>Código anterior do item com relação à última informação apresentada.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO 0206**: CÓDIGO DE PRODUTO CONFORME TABELA ANP (COMBUSTÍVEIS)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0206"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_COMB</p> </td> <td> <p>Código do combustível, conforme tabela publicada pela ANP</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO 0220**: fatores de conversão de unidades

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0220"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UNID_CONV</p> </td> <td> <p>Unidade comercial a ser convertida na unidade de estoque, referida no registro 0200.</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>FAT_CONV</p> </td> <td> <p>Fator de conversão: fator utilizado para converter (multiplicar) a unidade a ser convertida na unidade adotada no inventário.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>06</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

REGISTRO 0300: CADASTRO DE BENS OU COMPONENTES DO ATIVO IMOBILIZADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>tipo</p> </td> <td> <p>tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <strong>1.1.1.1.2 REG</strong> </td> <td> <p>Texto fixo contendo "0300"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_IND_BEM</p> </td> <td> <p>Código individualizado do bem ou componente adotado no controle patrimonial do estabelecimento informante</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IDENT_MERC</p> </td> <td> <p>Identificação do tipo de mercadoria:</p> <p>1 = bem;</p> <p>2 = componente.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DESCR_ITEM</p> </td> <td> <p>Descrição do bem ou componente (modelo, marca e outras características necessárias a sua individualização)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_PRNC</p> </td> <td> <p>Código de cadastro do bem principal nos casos em que o bem ou componente ( campo 02) esteja vinculado a um bem principal.</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica de contabilização do bem ou componente (campo 06 do Registro 0500)</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>NR_PARC</p> </td> <td> <p>Número total de parcelas a serem apropriadas, segundo a legislação de cada unidade federada</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – Vários (por arquivo)

Observações:

**Campo 03 -** IDENT\_MERC:

a) **bem**: uma mercadoria será considerada **“bem”** quando possua todas as condições necessárias para ser utilizado nas atividades operacionais do estabelecimento, ou seja, está pronto para ser utilizado. Incluem-se no conceito de bem:

a.1) o bem construído no estabelecimento do contribuinte;

a.2) a parte de um bem móvel principal que possui todas as condições necessárias para ser utilizado nas atividades operacionais do estabelecimento, tendo em vista que essa parte possui vida útil diferenciada;

a.3) a parte de um bem principal móvel que será utilizada **exclusivamente** como **sobressalente**, **desde que a parte a ser substituída tenha sido imobilizada individualmente;**

**a.4) a parte** de um bem principal móvel, que será **agregada** a esse bem principal móvel, desde que essa parte **melhore as condições e amplie a vida útil econômica** originalmente estimada **do bem principal móvel;**

**a.5)** a utilização de uma mercadoria originada do Estoque do Ativo Circulante, tendo em vista que normalmente é destinada à revenda ou ao consumo na produção ou ao uso ou ao consumo, mas que será agregada ao imobilizado.

b) **componente**: uma mercadoria será considerada **“componente”** quando fizer parte de um bem móvel que estiver sendo construído no estabelecimento do contribuinte.

REGISTRO 0305 – INFORMAÇÃO SOBRE A UTILIZAÇÃO DO BEM

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> 1.1.1.2. REG </td> <td> <p>Texto fixo contendo "0305"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_CTA_DEPR</p> </td> <td> <p>Código da conta analítica de contabilização da depreciação acumulada do bem (campo 06 do Registro 0500)</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_DEPR_INI</p> </td> <td> <p>Data de início de depreciação do bem</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_CCUS</p> </td> <td> <p>Código do centro de custo onde está localizado o bem (campo 03 do Registro 0600)</p> </td> <td> <p>C</p> </td> <td> <p>010</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VIDA_UTIL</p> </td> <td> <p>Vida útil estimada do bem, em número de meses</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:1

**REGISTRO 0400**: TABELA DE NATUREZA DA OPERAÇÃO/PRESTAÇÃO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0400"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_NAT</p> </td> <td> <p>Código da natureza da operação/prestação</p> </td> <td> <p>C</p> </td> <td> <p>010</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR_NAT</p> </td> <td> <p>Descrição da natureza da operação/prestação</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 0450**: TABELA DE INFORMAÇÃO COMPLEMENTAR DO DOCUMENTO FISCAL

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0450"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar do documento fiscal.</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>TXT</p> </td> <td> <p>Texto livre da informação complementar existente no documento fiscal, inclusive espécie de normas legais, poder normativo, número, capitulação, data e demais referências pertinentes com indicação referentes ao tributo.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

REGISTRO **0460**: TABELA DE OBSERVAÇÕES DO LANÇAMENTO FISCAL

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0460"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da Observação do lançamento fiscal.</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>TXT</p> </td> <td> <p>Descrição da observação vinculada ao lançamento  fiscal</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

REGISTRO 0500: PLANO DE CONTAS CONTÁBEIS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0500”</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_ALT</p> </td> <td> <p>Data da inclusão/alteração</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ NAT_CC</p> </td> <td> <p>Código da natureza da conta/grupo de contas:</p> <p>01 - Contas de ativo;</p> <p>02 - Contas de passivo;</p> <p>03 - Patrimônio líquido;</p> <p>04 - Contas de resultado;</p> <p>05 - Contas de compensação;</p> <p>09 - Outras.</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IND_CTA</p> </td> <td> <p>Indicador do tipo de conta:</p> <p>S - Sintética (grupo de contas);</p> <p>A - Analítica (conta).</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NÍVEL</p> </td> <td> <p>Nível da conta analítica/grupo de contas.</p> </td> <td> <p>N</p> </td> <td> <p>005</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica/grupo de contas.</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NOME_CTA</p> </td> <td> <p>Nome da conta analítica/grupo de contas.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: informar somente as contas referenciadas nos tipos de registros: 0300 ou 0305 ou C170 ou C300 ou C350 ou C510 ou C610 ou D100 ou D300 ou D400 ou D500 ou D510 ou D610 ou H010 ou 1510.

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

REGISTRO 0600: CENTRO DE CUSTOS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>tipo</p> </td> <td> <p>tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “0600”.</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_ALT</p> </td> <td> <p>Data da inclusão/alteração.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_CCUS</p> </td> <td> <p>Código do centro de custos.</p> </td> <td> <p>C</p> </td> <td> <p>010</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CCUS</p> </td> <td> <p>Nome do centro de custos.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Informar somente os centros de custos referenciados no tipo de registro 0305

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 0990**: ENCERRAMENTO DO BLOCO 0

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "0990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_0</p> </td> <td> <p>Quantidade total de linhas do Bloco 0</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO C: DOCUMENTOS FISCAIS I - MERCADORIAS (ICMS/IPI)

**REGISTRO C001**: ABERTURA DO BLOCO C

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C001"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO C100**: NOTA FISCAL (CÓDIGO 01), NOTA FISCAL AVULSA (CÓDIGO 1B), NOTA FISCAL DE PRODUTOR (CÓDIGO 04) E NF-e (CÓDIGO 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C100"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>0- Entrada;</p> <p>1- Saída</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;</p> <p>- do adquirente, no caso de saídas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CHV_NFE</p> </td> <td> <p>Chave da Nota Fiscal Eletrônica</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>DT_E_S</p> </td> <td> <p>Data da entrada ou da saída</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>IND_PGTO</p> </td> <td> <p>Indicador do tipo de pagamento:</p> <p>0- À vista;</p> <p>1- A prazo;</p> <p>9- Sem pagamento.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_ABAT_NT</p> </td> <td> <p>Abatimento não tributado e não comercial Ex. desconto ICMS nas remessas para ZFM.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_MERC</p> </td> <td> <p>Valor total das mercadorias e serviços</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>IND_FRT</p> </td> <td> <p>Indicador do tipo do frete:</p> <p>0- Por conta de terceiros;</p> <p>1- Por conta do emitente;</p> <p>2- Por conta do destinatário;</p> <p>9- Sem cobrança de frete.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_FRT</p> </td> <td> <p>Valor do frete indicado no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_SEG</p> </td> <td> <p>Valor do seguro indicado no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_OUT_DA</p> </td> <td> <p>Valor de outras despesas acessórias</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>VL_IPI</p> </td> <td> <p>Valor total do IPI</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor total do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor total da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>VL_PIS_ST</p> </td> <td> <p>Valor total do PIS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>VL_COFINS_ST</p> </td> <td> <p>Valor total da COFINS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO C110**: INFORMAÇÃO COMPLEMENTAR DA NOTA FISCAL (CÓDIGO 01; 1B, 04 e 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C110"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar do documento fiscal (campo 02 do Registro 0450)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p>Descrição complementar do código de referência.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Campo 03: utilizado para complementar informações e ou observações cujo código é de informação genérica.

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C111**: PROCESSO REFERENCIADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C111"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_PROC</p> </td> <td> <p>Identificação do processo ou ato concessório</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_PROC</p> </td> <td> <p>Indicador da origem do processo:</p> <p>0- Sefaz;</p> <p>1 - Justiça Federal;</p> <p>2 - Justiça Estadual;</p> <p>3 - Secex/RFB</p> <p>9 - Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico – 4

Ocorrência - 1:N

**REGISTRO C112**: DOCUMENTO DE ARRECADAÇÃO REFERENCIADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C112"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_DA</p> </td> <td> <p>Código do modelo do documento de arrecadação :</p> <p>0 - documento estadual de arrecadação</p> <p>1 - GNRE</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>UF</p> </td> <td> <p>Unidade federada beneficiária do recolhimento</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_DA</p> </td> <td> <p>Número do documento de arrecadação</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_AUT</p> </td> <td> <p>Código completo da autenticação bancária</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor do total do documento de arrecadação (principal, atualização monetária, juros e multa)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_VCTO</p> </td> <td> <p>Data de vencimento do documento de arrecadação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>DT_PGTO</p> </td> <td> <p>Data de pagamento do documento de arrecadação, ou data do vencimento, no caso de ICMS antecipado a recolher.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C113**: DOCUMENTO FISCAL REFERENCIADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C113"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>0- Entrada/aquisição;</p> <p>1- Saída/prestação</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do título:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante emitente (campo 02 do Registro 0150)  do documento referenciado.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C114**: CUPOM FISCAL REFERENCIADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C114"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a tabela indicada no item 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ECF_FAB</p> </td> <td> <p>Número de série de fabricação do ECF</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ECF_CX</p> </td> <td> <p>Número do caixa atribuído ao ECF</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C115**: LOCAL DE COLETA E/OU ENTREGA (CÓDIGOS 01, 1B e 04)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C115"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_CARGA</p> </td> <td> <p>Indicador do tipo de transporte:</p> <p>0 – Rodoviário;</p> <p>1 – Ferroviário;</p> <p>2 – Rodo-Ferroviário;</p> <p>3 – Aquaviário;</p> <p>4 – Dutoviário;</p> <p>5 – Aéreo;</p> <p>9 – Outros</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CNPJ_COL</p> </td> <td> <p>Número do CNPJ do contribuinte do local de coleta</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IE_COL</p> </td> <td> <p>Inscrição Estadual do contribuinte do local de coleta</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CPF_COL</p> </td> <td> <p>CPF do contribuinte do local de coleta das mercadorias.</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_MUN_COL</p> </td> <td> <p>Código do Município do local de coleta</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CNPJ_ENTG</p> </td> <td> <p>Número do CNPJ do contribuinte do local de entrega</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>IE_ENTG</p> </td> <td> <p>Inscrição Estadual do contribuinte do local de entrega</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CPF_­ENTG</p> </td> <td> <p>Cpf do contribuinte do local de entrega</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>COD_MUN_ENTG</p> </td> <td> <p>Código do Município do local de entrega</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C120**: OPERAÇÕES DE IMPORTAÇÃO (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C120"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_DOC_IMP</p> </td> <td> <p>Documento de importação:</p> <p>0 – Declaração de Importação;</p> <p>1 – Declaração Simplificada de Importação.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_DOC__IMP</p> </td> <td> <p>Número do documento de Importação.</p> </td> <td> <p>C</p> </td> <td> <p>010</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>PIS_IMP</p> </td> <td> <p>Valor pago de PIS na importação</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COFINS_IMP</p> </td> <td> <p>Valor pago de COFINS na importação</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_ACDRAW</p> </td> <td> <p>Número do Ato Concessório do regime Drawback</p> </td> <td> <p>C</p> </td> <td> <p>011</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C130**: ISSQN, IRRF E PREVIDÊNCIA SOCIAL

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C130"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor dos serviços sob não-incidência ou não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_BC_ISSQN</p> </td> <td> <p>Valor da base de cálculo do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_ISSQN</p> </td> <td> <p>Valor do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_BC_IRRF</p> </td> <td> <p>Valor da base de cálculo do Imposto de Renda Retido na Fonte</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ IRRF</p> </td> <td> <p>Valor do Imposto de Renda - Retido na Fonte</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_BC_PREV</p> </td> <td> <p>Valor da base de cálculo de retenção da Previdência Social</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_ PREV</p> </td> <td> <p>Valor destacado para retenção da Previdência Social</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO C140**: FATURA (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C140"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do título:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_TIT</p> </td> <td> <p>Indicador do tipo de título de crédito:</p> <p>00- Duplicata;</p> <p>01- Cheque;</p> <p>02- Promissória;</p> <p>03- Recibo;</p> <p>99- Outros (descrever)</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DESC_TIT</p> </td> <td> <p>Descrição complementar do título de crédito</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_TIT</p> </td> <td> <p>Número ou código identificador do título de crédito</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>QTD_PARC</p> </td> <td> <p>Quantidade de parcelas a receber/pagar</p> </td> <td> <p>N</p> </td> <td> <p>02</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_TIT</p> </td> <td> <p>Valor total dos títulos de créditos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO C141**: VENCIMENTO DA FATURA (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C141"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_PARC</p> </td> <td> <p>Número da parcela a receber/pagar</p> </td> <td> <p>N</p> </td> <td> <p>02</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_VCTO</p> </td> <td> <p>Data de vencimento da parcela</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_PARC</p> </td> <td> <p>Valor da parcela a receber/pagar</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C160**: VOLUMES TRANSPORTADOS (CÓDIGO 01 E 04) - EXCETO COMBUSTÍVEIS.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C160"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- transportador, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Placa de identificação do veículo automotor</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD_VOL</p> </td> <td> <p>Quantidade de volumes transportados</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>PESO_BRT</p> </td> <td> <p>Peso bruto dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>PESO_LIQ</p> </td> <td> <p>Peso líquido dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>UF_ID</p> </td> <td> <p>Sigla da UF da placa do veículo</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO C165**: OPERAÇÕES COM COMBUSTÍVEIS(CÓDIGO 01; 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C165”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- transportador, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Placa de identificação do veículo</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_AUT</p> </td> <td> <p>Código da autorização fornecido pela SEFAZ (combustíveis)</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NR_PASSE</p> </td> <td> <p>Número do Passe Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>HORA</p> </td> <td> <p>Hora da saída das mercadorias</p> </td> <td> <p>N</p> </td> <td> <p>006*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>TEMPER</p> </td> <td> <p>Temperaturaem graus Celsiusutilizada para quantificação do volume de combustível</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>01</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>QTD_VOL</p> </td> <td> <p>Quantidade de volumes transportados</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>PESO_BRT</p> </td> <td> <p>Peso bruto dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>PESO_LIQ</p> </td> <td> <p>Peso líquido dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>NOM_MOT</p> </td> <td> <p>Nome do motorista</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>CPF</p> </td> <td> <p>CPF do motorista</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>UF_ID</p> </td> <td> <p>Sigla da UF da placa do veículo</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C170**: ITENS DO DOCUMENTO (CÓDIGO 01, 1B, 04 e 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C170"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DESCR_COMPL</p> </td> <td> <p>Descrição complementar do item como adotado no documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>05</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item(Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor total do item (mercadorias ou serviços)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor do desconto comercial</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Movimentação física do ITEM/PRODUTO:</p> <p>0. SIM</p> <p>1. NÃO</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária referente ao ICMS, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>COD_NAT</p> </td> <td> <p>Código da natureza da operação (campo 02 do Registro 0400)</p> </td> <td> <p>C</p> </td> <td> <p>010</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS creditado/debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>ALIQ_ST</p> </td> <td> <p>Alíquota do ICMS da substituição tributária na unidade da federação de destino</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>IND_APUR</p> </td> <td> <p>Indicador de período de apuração do IPI:</p> <p>0 - Mensal;</p> <p>1 - Decendial</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>CST_IPI</p> <p> </p> </td> <td> <p>Código da Situação Tributária referente ao IPI, conforme a Tabela indicada no item 4.3.2.</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>COD_ENQ</p> </td> <td> <p>Código de enquadramento legal do IPI, conforme tabela indicada no item 4.5.3.</p> </td> <td> <p>C</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_BC_IPI</p> </td> <td> <p>Valor da base de cálculo do IPI</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>ALIQ_IPI</p> </td> <td> <p>Alíquota do IPI</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>VL_IPI</p> </td> <td> <p>Valor do IPI creditado/debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>CST_PIS</p> </td> <td> <p>Código da Situação Tributária referente ao PIS.</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>VL_BC_PIS</p> </td> <td> <p>Valor da base de cálculo do PIS</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>ALIQ_PIS</p> </td> <td> <p>Alíquota do PIS (em percentual)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>QUANT_BC_PIS</p> </td> <td> <p>Quantidade – Base de cálculo PIS</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>ALIQ_PIS</p> </td> <td> <p>Alíquota do PIS (em reais)</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>04</p> </td> </tr><tr><td> <p>30</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>31</p> </td> <td> <p>CST_COFINS</p> </td> <td> <p>Código da Situação Tributária referente ao COFINS.</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>32</p> </td> <td> <p>VL_BC_COFINS</p> </td> <td> <p>Valor da base de cálculo da COFINS</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>33</p> </td> <td> <p>ALIQ_COFINS</p> </td> <td> <p>Alíquota do COFINS (em percentual)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>34</p> </td> <td> <p>QUANT_BC_COFINS</p> </td> <td> <p>Quantidade – Base de cálculo COFINS</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>35</p> </td> <td> <p>ALIQ_COFINS</p> </td> <td> <p>Alíquota da COFINS (em reais)</p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p>04</p> </td> </tr><tr><td> <p>36</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>37</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C171**: ARMAZENAMENTO DE COMBUSTIVEIS (código 01, 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C171"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_TANQUE</p> </td> <td> <p>Tanque onde foi armazenado o combustível</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTDE</p> </td> <td> <p>Quantidade ou volume armazenado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>003</p> </td> </tr></tbody></table>

Observações: Somente na aquisição dos combustíveis.

Nível hierárquico – 4

Ocorrência - 1:N

**REGISTRO C172**: OPERAÇÕES COM ISSQN (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C172"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_BC_ISSQN</p> </td> <td> <p>Valor da base de cálculo do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ALIQ_ISSQN</p> </td> <td> <p>Alíquota do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_ISSQN</p> </td> <td> <p>Valor do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:1

**REGISTRO C173**: OPERAÇÕES COM MEDICAMENTOS (CÓDIGO 01, 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C173"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>LOTE_MED</p> </td> <td> <p>Número do lote de fabricação do medicamento</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD_ITEM</p> </td> <td> <p>Quantidade de item por lote</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>003</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_FAB</p> </td> <td> <p>Data de fabricação do medicamento</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_VAL</p> </td> <td> <p>Data de expiração da validade do medicamento</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>IND_MED</p> </td> <td> <p>Indicador de tipo de referência da base de cálculo do ICMS (ST) do produto farmacêutico:</p> <p>0- Base de cálculo referente ao preço tabelado ou preço máximo sugerido;</p> <p>1- Base cálculo – Margem de valor agregado;</p> <p>2- Base de cálculo referente à Lista Negativa;</p> <p>3- Base de cálculo referente à Lista Positiva;</p> <p>4- Base de cálculo referente à Lista Neutra</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>TP_PROD</p> </td> <td> <p>Tipo de produto:</p> <p>0- Similar;</p> <p>1- Genérico;</p> <p>2- Ético ou de marca;</p> </td> <td> <p>C</p> </td> <td> <p>1*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_TAB_MAX</p> </td> <td> <p>Valor do preço tabelado ou valor do preço máximo</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C174**: OPERAÇÕES COM ARMAS DE FOGO (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C174"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_ARM</p> </td> <td> <p>Indicador do tipo da arma de fogo:</p> <p>0- Uso permitido;</p> <p>1- Uso restrito</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_ARM</p> </td> <td> <p>Numeração de série de fabricação da arma</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DESCR_COMPL</p> </td> <td> <p>Descrição da arma, compreendendo: número do cano, calibre, marca, capacidade de cartuchos, tipo de funcionamento, quantidade de canos, comprimento, tipo de alma, quantidade e sentido das raias e demais elementos que permitam sua perfeita identificação</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C175**: OPERAÇÕES COM VEÍCULOS NOVOS (CÓDIGO 01, 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C175"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_VEIC_OPER</p> </td> <td> <p>Indicador do tipo de operação com veículo:</p> <p>0- Venda para concessionária;</p> <p>1- Faturamento direto;</p> <p>2- Venda direta;</p> <p>3- Venda da concessionária;</p> <p>9- Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CNPJ</p> </td> <td> <p>CNPJ da Concessionária</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>UF</p> </td> <td> <p>Sigla da unidade da federação da Concessionária</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CHASSI_VEIC</p> </td> <td> <p>Chassi do veículo</p> </td> <td> <p>C</p> </td> <td> <p>017</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C176**: RESSARCIMENTO DE ICMSEM OPERAÇÕES COM SUBSTITUIÇÃO TRIBUTÁRIA (CÓDIGO 01,55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C176”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD_ULT_E</p> </td> <td> <p>Código do modelo do documento fiscal relativa a última entrada</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_DOC_ULT_E</p> </td> <td> <p>Número do documento fiscal relativa a última entrada</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER_ULT_E</p> </td> <td> <p>Série do documento fiscal relativa a última entrada</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_ULT_E</p> </td> <td> <p>Data relativa a última entrada da mercadoria</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_PART_ULT_E</p> </td> <td> <p>Código do participante (do emitente do documento relativa a última entrada)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>QUANT_ULT_E</p> </td> <td> <p>Quantidade do item relativa a última entrada</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_UNIT_ULT_E</p> </td> <td> <p>Valor unitário da mercadoria constante na NF relativa a última entrada inclusive despesas acessórias.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_UNIT_BC_ST</p> </td> <td> <p>Valor unitário da base de cálculo do imposto pago por substituição.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO C177**: OPERAÇÕES COM PRODUTOS SUJEITOS A SELO DE CONTROLE IPI

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C177"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_SELO_IPI</p> </td> <td> <p>Código do selo de controle do IPI, conforme Tabela 4.5.2</p> </td> <td> <p>C</p> </td> <td> <p>006*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QT_SELO_IPI</p> </td> <td> <p>Quantidade de selo de controle do IPI aplicada</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações:

Nível hierárquico - 4

Ocorrência - 1:1

**REGISTRO C178**: OPERAÇÕES COM PRODUTOS SUJEITOS A TRIBUTAÇÀO DE IPI POR UNIDADE OU QUANTIDADE DE PRODUTO.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C178"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CL_ENQ</p> </td> <td> <p>Código da classe de enquadramento do IPI, conforme Tabela 4.5.1.</p> </td> <td> <p>C</p> </td> <td> <p>005</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_UNID</p> </td> <td> <p>Valor por unidade padrão de tributação</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QUANT_PAD</p> </td> <td> <p>Quantidade total de produtos na unidade padrão de tributação</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:1

**REGISTRO C179**: INFORMAÇÕES COMPLEMENTARES ST (CÓDIGO 01)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C179”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>BC_ST_ORIG_DEST</p> </td> <td> <p>Valor da base de cálculo ST na origem/destino em operações interestaduais.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ICMS_ST_REP</p> </td> <td> <p>Valor do ICMS-ST a repassar/deduzir em operações interestaduais</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ICMS_ST_COMPL</p> </td> <td> <p>Valor do ICMS-ST a complementar à UF de destino</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>BC_RET</p> </td> <td> <p>Valor da BC de retenção em remessa promovida por Substituído intermediário</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>ICMS_RET</p> </td> <td> <p>Valor da parcela do imposto retido em remessa promovida por substituído intermediário</p> </td> <td> <p>N’</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:1

**REGISTRO C190**: REGISTRO ANALÍTICO DO DOCUMENTO (CÓDIGO 01, 1B, 04 E 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C190"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação do agrupamento de itens</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação na combinação de CST_ICMS, CFOP e alíquota do ICMS, correspondente ao somatório do valor das mercadorias, despesas acessórias (frete, seguros e outras despesas acessórias), ICMS_ST  e IPI</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" da substituição tributária referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao valor creditado/debitado do ICMS da substituição tributária, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_IPI</p> </td> <td> <p>Parcela correspondente ao "Valor do IPI" referente à combinação CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C195**: OBSERVAÇOES DO LANÇAMENTO FISCAL(CÓDIGO 01, 1B E 55)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C195"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p>Descrição complementar do código de observação.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C197**: OUTRAS OBRIGAÇÕES TRIBUTÁRIAS, AJUSTES E INFORMAÇÕES DE VALORES PROVENIENTES DE DOCUMENTO FISCAL.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C197"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_AJ</p> </td> <td> <p>Código do ajustes/benefício/incentivo, conforme tabela indicada no item 5.3.</p> </td> <td> <p>C</p> </td> <td> <p>010*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR_COMPL_AJ</p> </td> <td> <p>Descrição complementar do ajuste da apuração, nos casos em que o código da tabela for “9999”</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Base de cálculo do ICMS ou do ICMS ST</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS ou do ICMS ST</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_OUTROS</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: 1- Os dados que gerarem crédito ou débito de ICMS (ou seja, aqueles que não são simplesmente informativos) serão somados na apuração assim como os registros C190.

2- Campo 4 – COD\_ITEM só deverá ser informado se o ajuste/benefício for relacionado ao produto.

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C300**: RESUMO DIÁRIO DAS NOTAS FISCAIS DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C300"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_DOC_INI</p> </td> <td> <p>Número do documento fiscal inicial</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC_FIN</p> </td> <td> <p>Número do documento fiscal final</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão dos documentos fiscais</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total dos documentos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor total do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor total da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO C310**: DOCUMENTOS CANCELADOS DE NOTAS FISCAIS DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C310"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DOC_CANC</p> </td> <td> <p>Número do documento fiscal cancelado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: O número do documento cancelado deverá constar do intervalo informado.

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C320**: REGISTRO ANALÍTICO DO RESUMO DIÁRIO DAS NOTAS FISCAIS DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C320"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor total acumulado das operações correspondentes à combinação de CST_ICMS, CFOP e alíquota do ICMS, incluídas as despesas acessórias e acréscimos.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C321**: ITENS DO RESUMO DIÁRIO DOS DOCUMENTOS (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C321"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade acumulada do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor acumulado do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor do desconto acumulado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor acumulado do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor acumulado da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C350**: NOTA FISCAL DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> <td> <p>Tipo</p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p>1.1.1.2.1.1.1.1     Dec</p> </td> <td></td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C350"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> <td></td> </tr><tr><td> <p>02</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> <td></td> </tr><tr><td> <p>03</p> </td> <td> <p>SUB_SER</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>- </p> </td> <td></td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td></td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008</p> </td> <td> <p>-</p> </td> <td></td> </tr><tr><td rowspan="2"> <p>06</p> </td> <td rowspan="2"> <p>CNPJ_CPF</p> </td> <td rowspan="2"> <p>CNPJ ou CPF do destinatário</p> </td> <td rowspan="2"> <p>N</p> </td> <td rowspan="2"> <p>014</p> </td> <td rowspan="2"> <p>-</p> </td> <td></td> </tr><tr><td></td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_MERC</p> </td> <td> <p>Valor das mercadorias constantes no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td></td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td></td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td></td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor total do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td></td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor total da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td></td> </tr><tr><td> <p>12</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td></td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – vários (por arquivo)

**REGISTRO C370:** ITENS DO DOCUMENTO (CÓDIGO 02)

<table><tbody><tr><td> <p><strong>Nº</strong></p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C370"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do Item (campo 02 do registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor total do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto no item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO C390** – REGISTRO ANALÍTICO DAS NOTAS FISCAIS DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C390"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor total acumulado das operações correspondentes à combinação de CST_ICMS, CFOP e alíquota do ICMS, incluídas as despesas acessórias e acréscimos.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO C400** – EQUIPAMENTO ECF (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C400"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ECF_MOD</p> </td> <td> <p>Modelo do equipamento</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ECF_FAB</p> </td> <td> <p>Número de série de fabricação do ECF</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>ECF_CX</p> </td> <td> <p>Número do caixa atribuído ao ECF</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO C405** – REDUÇÃO Z (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C405"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data do movimento a que se refere a Redução Z</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CRO</p> </td> <td> <p>Posição do Contador de Reinício de Operação</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CRZ</p> </td> <td> <p>Posição do Contador de Redução Z</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_COO_FIN</p> </td> <td> <p>Número do Contador de Ordem de Operação do último documento emitido no dia. (Número do COO na Redução Z)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>GT_FIN</p> </td> <td> <p>Valor do Grande Total final</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_BRT</p> </td> <td> <p>Valor da venda bruta</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO C410**: PIS E COFINS TOTALIZADOS NO DIA (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C410"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor total do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor total da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 4

Ocorrência – 1:1

**REGISTRO C420**: REGISTRO DOS TOTALIZADORES PARCIAIS DA REDUÇÃO Z (COD 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C420"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_TOT_PAR</p> </td> <td> <p>Código do totalizador, conforme Tabela 4.4.6</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VLR_ACUM_TOT</p> </td> <td> <p>Valor acumulado no totalizador, relativo à respectiva Redução Z.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NR_TOT</p> </td> <td> <p>Número do totalizador quando ocorrer mais de uma situação com a mesma carga tributária efetiva.</p> </td> <td> <p>N</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DESCR_NR_TOT</p> </td> <td> <p>Descrição da situação tributária relativa ao totalizador parcial, quando houver mais de um com a mesma carga tributária efetiva.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C425**: RESUMO DE ITENS DO MOVIMENTO DIÁRIO (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C425"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade acumulada do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor acumulado do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Registro Obrigatório para as empresas enquadradas no perfil “B” (quando os totalizadores forem iguais a *xx*T*nnnn*, T*nnnn*, F*n*, I*n*, N*n)*.

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO C460**: DOCUMENTO FISCAL EMITIDO POR ECF (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C460"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal (COO)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CPF_CNPJ</p> </td> <td> <p>CPF ou CNPJ do adquirente</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>NOM_ADQ</p> </td> <td> <p>Nome do adquirente</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO C470**: ITENS DO DOCUMENTO FISCAL EMITIDO POR ECF (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>TAM</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C470"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD_CANC</p> </td> <td> <p>Quantidade cancelada, no caso de cancelamento parcial de item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1.</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS – Carga tributária efetiva em percentual</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO C490**: REGISTRO ANALÍTICO DO MOVIMENTO DIÁRIO (CÓDIGO 02 E 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C490"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS, incluídas as despesas acessórias e acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C495**: RESUMO MENSAL DE ITENS DO ECF POR ESTABELECIMENTO (CÓDIGO 02, 2D)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C495"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade acumulada do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>QTD_CANC</p> </td> <td> <p>Quantidade cancelada acumulada, no caso de cancelamento parcial de item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item  (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor acumulado do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_CANC</p> </td> <td> <p>Valor acumulado dos cancelamentos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_ACMO</p> </td> <td> <p>Valor acumulado dos acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ISEN</p> </td> <td> <p>Valor das saídas isentas do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_NT</p> </td> <td> <p>Valor das saídas sob não-incidência ou não-tributadas pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor das saídas de mercadorias adquiridas com substituição tributária do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - V

**REGISTRO C500**: NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL CONSUMO FORNECIMENTO DE GÁS (CÓDIGO 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C500"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>0- Entrada;</p> <p>1- Saída</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do adquirente, no caso das saídas;</p> <p>- do fornecedor no caso de entradas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COD_CONS</p> </td> <td> <p>Código de classe de consumo de energia elétrica ou gás:</p> <p>01 - Comercial</p> <p>02 - Consumo Próprio</p> <p>03 - Iluminação Pública</p> <p>04 - Industrial</p> <p>05 - Poder Público       </p> <p>06 - Residencial</p> <p>07 - Rural</p> <p>08 -Serviço Público</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>DT_E_S</p> </td> <td> <p>Data da entrada ou da saída</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_FORN</p> </td> <td> <p>Valor total fornecido/consumido</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor total dos serviços não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_TERC</p> </td> <td> <p>Valor total cobrado em nome de terceiros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor total de despesas acessórias indicadas no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor acumulado do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar do documento fiscal (campo 02 do Registro 0450)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>TP_LIGACAO</p> </td> <td> <p>Código de tipo de Ligação       </p> <p>1 - Monofásico</p> <p>2 - Bifásico</p> <p>3 - Trifásico</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>COD_GRUPO_TENSAO</p> </td> <td> <p>Código de grupo de tensão:     </p> <p>01 - A1 - Alta Tensão (230kV ou mais)</p> <p>02 - A2 - Alta Tensão (88 a 138kV)</p> <p>03 - A3 - Alta Tensão (69kV)</p> <p>04 - A3a - Alta Tensão (30kV a 44kV)</p> <p>05 - A4 - Alta Tensão (2,3kV a 25kV)</p> <p>06 - AS - Alta Tensão Subterrâneo       06</p> <p>07 - B1 - Residencial    07</p> <p>08 - B1 - Residencial Baixa Renda        08</p> <p>09 - B2 - Rural  09</p> <p>10 - B2 - Cooperativa de Eletrificação Rural</p> <p>11 - B2 - Serviço Público de Irrigação</p> <p>12 - B3 - Demais Classes</p> <p>13 - B4a - Iluminação Pública - rede de distribuição</p> <p>14 - B4b - Iluminação Pública - bulbo de lâmpada           </p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO C510**: ITENS DO DOCUMENTO NOTA FISCAL/CONTA ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C510"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_CLASS</p> </td> <td> <p>Código de classificação do item de energia elétrica, conforme a Tabela 4.4.1</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS creditado/debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>ALIQ_ST</p> </td> <td> <p>Alíquota do ICMS da substituição tributária na unidade da federação de destino</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>IND_REC</p> </td> <td> <p>Indicador do tipo de receita:</p> <p>0- Receita própria;</p> <p>1- Receita de terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante receptor da receita, terceiro da operação (campo 02 do Registro 0150)</p> </td> <td> <p>C</p> </td> <td> <p> 060</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C590**: REGISTRO ANALÍTICO DO DOCUMENTO - NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL CONSUMO FORNECIMENTO DE GÁS (CÓDIGO 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C590"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1.</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação do agrupamento de itens</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" da substituição tributária referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao valor creditado/debitado do ICMS da substituição tributária, referente à combinação de CST_ICMS,  CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C600**: CONSOLIDAÇÃO DIÁRIA DE NOTAS FISCAIS/CONTAS DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28) (EMPRESAS NÃO OBRIGADAS AO CONVENIO ICMS 115/03)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C600"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MUN</p> </td> <td> <p>Código do município dos pontos de consumo, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_CONS</p> </td> <td> <p>Código de classe de consumo de energia elétrica, conforme a Tabela 4.4.5, ou Código de Consumo de Fornecimento D´água – Tabela 4.4.2 ou Código da classe de consumo de gás canalizado   conforme Tabela 4.4.3.</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>QTD_CONS</p> </td> <td> <p>Quantidade de documentos consolidados neste registro</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>QTD_CANC</p> </td> <td> <p>Quantidade de documentos cancelados</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data dos documentos consolidados</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total dos documentos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>CONS</p> </td> <td> <p>Consumo total acumulado, em kWh (Código 06)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_FORN</p> </td> <td> <p>Valor acumulado do fornecimento</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor acumulado dos serviços não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_TERC</p> </td> <td> <p>Valores cobrados em nome de terceiros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor acumulado das despesas acessórias</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor acumulado do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor acumulado do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor acumulado COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO C601**: DOCUMENTOS CANCELADOS - CONSOLIDAÇÃO DIÁRIA DE NOTAS FISCAIS/CONTAS DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C601"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DOC_CANC</p> </td> <td> <p>Número do documento fiscal cancelado</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO C610**: ITENS DO DOCUMENTO CONSOLIDADO NOTAS FISCAIS/CONTAS DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28) (EMPRESAS NÃO OBRIGADAS AO CONVENIO ICMS 115/03)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C610"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_CLASS</p> </td> <td> <p>Código de classificação do item de energia elétrica, conforme Tabela 4.4.1</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade acumulada do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item  (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor acumulado do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação conforme tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C690**: REGISTRO ANALÍTICO DOS DOCUMENTOS (Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água CANALIZADA (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C690"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS, CFOP  e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS, CFOP e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C700**: Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas ao Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C700"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo d documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NRO_ORD_INI</p> </td> <td> <p>Número de ordem inicial</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NRO_ORD_FIN</p> </td> <td> <p>Número de ordem final</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>DT_DOC_INI</p> </td> <td> <p>Data de emissão inicial dos documentos / Data inicial de vencimento da fatura</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC_FIN</p> </td> <td> <p>Data de emissão final dos documentos / Data final do vencimento da fatura</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NOM_MEST</p> </td> <td> <p>Nome do arquivo Mestre de Documento Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CHV_COD_DIG</p> </td> <td> <p>Chave de codificação digital do arquivo Mestre de Documento Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>032</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - V – vários por arquivo

**REGISTRO C790**: REGISTRO ANALÍTICO DOS DOCUMENTOS (COD 06)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C790"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS, CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS,  CFOP e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS..</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C791:** REGISTRO DE INFORMAÇÕES DE ICMS ST POR UF (COD 06)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C791"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UF</p> </td> <td> <p>Sigla da unidade da federação a que se refere a retenção ST</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO C990**: ENCERRAMENTO DO BLOCO C

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "C990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_C</p> </td> <td> <p>Quantidade total de linhas do Bloco C</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO D: DOCUMENTOS FISCAIS II - SERVIÇOS (ICMS)

**REGISTRO D001**: ABERTURA DO BLOCO D

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D001"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO D100**: NOTA FISCAL DE SERVIÇO DE TRANSPORTE (CÓDIGO 07) E CONHECIMENTOS DE TRANSPORTE RODOVIÁRIO DE CARGAS (CÓDIGO 08), Conhecimento de Transporte de Cargas Avulso (Código 8B), AQUAVIÁRIO DE CARGAS (CÓDIGO 09), AÉREO (CÓDIGO 10), FERROVIÁRIO DE CARGAS (CÓDIGO 11), MULTIMODAL DE CARGAS (CÓDIGO 26), NOTA FISCAL DE TRANSPORTE FERROVIÁRIO DE CARGA (CÓDIGO 27) E CONHECIMENTO DE TRANSPORTE ELETRÔNICO – CT-e (CÓDIGO 57)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D100"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>0- Aquisição;</p> <p>1- Prestação</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do prestador de serviço, no caso de aquisição de serviço;</p> <p>- do tomador do serviço, no caso de prestação de serviços.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CHV_CTE</p> </td> <td> <p>Chave do Conhecimento de Transporte Eletrônico</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>DT_A_P</p> </td> <td> <p>Data da aquisição ou da prestação do serviço</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>TP_CT-e</p> </td> <td> <p>Tipo de Conhecimento de Transporte Eletrônico conforme definido no Manual de Integração do CT-e</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>CHV_CTE_REF</p> </td> <td> <p>Chave do CT-e de referência cujos valores foram complementados (opção “1” do campo anterior) ou cujo débito foi anulado(opção “2” do campo anterior).</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>IND_FRT</p> </td> <td> <p>Indicador do tipo do frete:</p> <p>0- Por conta de terceiros;</p> <p>1- Por conta do emitente;</p> <p>2- Por conta do destinatário;</p> <p>9- Sem cobrança de frete.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor total da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_NT</p> </td> <td> <p>Valor não-tributado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar do documento fiscal (campo 02 do Registro 0450)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO D110**: ITENS do documento - NOTA FISCAL DE SERVIÇOS DE TRANSPORTE (CÓDIGO 07)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D110"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor do serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OUT</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D120**: COMPLEMENTO DA NOTA FISCAL DE SERVIÇOS DE TRANSPORTE (CÓDIGO 07)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D120"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Placa de identificação do veículo</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UF_ID</p> </td> <td> <p>Sigla da UF da placa do veículo</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO D130**: COMPLEMENTO DO CONHECIMENTO RODOVIÁRIO DE CARGAS (CÓDIGO 08) E CONHECIMENTO DE TRANSPORTES DE CARGAS AVULSO (CÓDIGO 8B)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D130"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART_CONSG</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- consignatário, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_PART_RED</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- redespachado, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IND_FRT_RED</p> </td> <td> <p>Indicador do tipo do frete da operação de redespacho:</p> <p>0 – Sem redespacho;</p> <p>1 - Por conta do emitente;</p> <p>2 - Por conta do destinatário;</p> <p>9 – Outros.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Placa de identificação do veículo</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_LIQ_FRT</p> </td> <td> <p>Valor líquido do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_SEC_CAT</p> </td> <td> <p>Soma de valores de Sec/Cat (serviços de coleta/custo adicional de transporte)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DESP</p> </td> <td> <p>Soma de valores de despacho</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_PEDG</p> </td> <td> <p>Soma dos valores de pedágio</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_OUT</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_FRT</p> </td> <td> <p>Valor total do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>UF_ID</p> </td> <td> <p>Sigla da UF da placa do veículo</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D140**: COMPLEMENTO DO CONHECIMENTO AQUAVIÁRIO DE CARGAS (CÓDIGO 09)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D140"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART_CONSG</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- consignatário, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>IND_VEIC</p> </td> <td> <p>Indicador do tipo do veículo transportador:</p> <p>0- Embarcação;</p> <p>1- Empurrador/rebocador</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Identificação da embarcação (IRIM ou Registro CPP)</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IND_NAV</p> </td> <td> <p>Indicador do tipo da navegação:</p> <p>0- Interior;</p> <p>1- Cabotagem</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VIAGEM</p> </td> <td> <p>Número da viagem</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_FRT_LIQ</p> </td> <td> <p>Valor líquido do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DESP_PORT</p> </td> <td> <p>Valor das despesas portuárias</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_DESP_CAR_DESC</p> </td> <td> <p>Valor das despesas com carga e descarga</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_OUT</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_FRT_BRT</p> </td> <td> <p>Valor bruto do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_FRT_MM</p> </td> <td> <p>Valor adicional do frete para renovação da Marinha Mercante</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO D150**: COMPLEMENTO DO CONHECIMENTO AÉREO (CÓDIGO 10)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D150"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Identificação da aeronave (DAC)</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VIAGEM</p> </td> <td> <p>Número do vôo.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>IND_TFA</p> </td> <td> <p>Indicador do tipo de tarifa aplicada:</p> <p>0- Exp.;</p> <p>1- Enc.;</p> <p>2- C.I.;</p> <p>9- Outra</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_PESO_TX</p> </td> <td> <p>Peso taxado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_TX_TERR</p> </td> <td> <p>Valor da taxa terrestre</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_TX_RED</p> </td> <td> <p>Valor da taxa de redespacho</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_OUT</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_TX_ADV</p> </td> <td> <p>Valor da taxa "ad valorem"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO D160**: CARGA TRANSPORTADA (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D160"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DESPACHO</p> </td> <td> <p>Identificação do número do despacho</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CNPJ_CPF_REM</p> </td> <td> <p>CNPJ ou CPF do remetente das mercadorias que constam na nota fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IE_REM</p> </td> <td> <p>Inscrição Estadual do remetente das mercadorias que constam na nota fiscal.</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MUN_ORI</p> </td> <td> <p>Código do Município de origem, conforme tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CNPJ_CPF_DEST</p> </td> <td> <p>CNPJ ou CPF do destinatário das mercadorias que constam na nota fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IE_DEST</p> </td> <td> <p>Inscrição Estadual do destinatário</p> <p>das mercadorias que constam na nota fiscal.</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do Município de destino, conforme tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D161**: LOCAL DA COLETA E ENTREGA (CÓDIGO 07, 08, 8B, 09, 10, 11, 26 E 27)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D161"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_CARGA</p> </td> <td> <p>Indicador do tipo de transporte da carga coletada:</p> <p>0 – Rodoviário;</p> <p>1 – Ferroviário;</p> <p>2 – Rodo-Ferroviário;</p> <p>3 – Aquaviário;</p> <p>4 – Dutoviário;</p> <p>5 – Aéreo;</p> <p>9 – Outros</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CNPJ_CPF_COL</p> </td> <td> <p>Número do CNPJ ou CPF do local da coleta</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IE_COL</p> </td> <td> <p>Inscrição Estadual do contribuinte do local de coleta</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MUN_COL</p> </td> <td> <p>Código do Município do local de coleta, conforme tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CNPJ_CPF_ENTG</p> </td> <td> <p>Número do CNPJ ou CPF do local da entrega</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IE_ENTG</p> </td> <td> <p>Inscrição Estadual do contribuinte do local de entrega</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_MUN_ENTG</p> </td> <td> <p>Código do Município do local de entrega, conforme tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Este registro só será preenchido quando o local de coleta e/ou entrega for diferente do endereço do emitente e/ou destinatário.

Nível hierárquico - 4

Ocorrência - 1:1

**REGISTRO D162**: IDENTIFICAÇÃO DOS DOCUMENTOS FISCAIS (CÓDIGOS 08, 8B, 09, 10, 11, 26 E 27)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D162"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_MERC</p> </td> <td> <p>Valor das mercadorias constantes no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>QTD_VOL</p> </td> <td> <p>Quantidade de volumes transportados</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>PESO_BRT</p> </td> <td> <p>Peso bruto dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>PESO_LIQ</p> </td> <td> <p>Peso líquido dos volumes transportados (em Kg)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO D170**: COMPLEMENTO DO CONHECIMENTO MULTIMODAL DE CARGAS (CÓDIGO 26)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D170"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART_CONSG</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- consignatário, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_PART_RED</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- redespachante, se houver</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>OTM</p> </td> <td> <p>Registro do operador de transporte multimodal</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IND_NAT_FRT</p> </td> <td> <p>Indicador da natureza do frete:</p> <p>0- Negociável;</p> <p>1- Não negociável</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_LIQ_FRT</p> </td> <td> <p>Valor líquido do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_GRIS</p> </td> <td> <p>Valor do gris (gerenciamento de risco)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_PDG</p> </td> <td> <p>Somatório dos valores de pedágio</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_OUT</p> </td> <td> <p>Outros valores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_FRT</p> </td> <td> <p>Valor total do frete</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VEIC_ID</p> </td> <td> <p>Placa de identificação do veículo</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>UF_ID</p> </td> <td> <p>Sigla da UF da placa do veículo</p> </td> <td> <p>C</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO D180**: MODAIS (CÓDIGO 26)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D180"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_SEQ</p> </td> <td> <p>Número de ordem seqüencial do modal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CNPJ_CPF_EMIT</p> </td> <td> <p>CNPJ ou CPF do participante emitente do modal</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UF_EMIT</p> </td> <td> <p>Sigla da unidade da federação do participante emitente do modal</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>IE_EMIT</p> </td> <td> <p>Inscrição Estadual do participante emitente do modal</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CNPJ_CPF_TOM</p> </td> <td> <p>CNPJ/CPF do participante tomador do serviço</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>UF_TOM</p> </td> <td> <p>Sigla da unidade da federação do participante tomador do serviço</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>IE_TOM</p> </td> <td> <p>Inscrição Estadual do participante tomador do serviço</p> </td> <td> <p>C</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE(Preencher com 9999999, se Exterior)</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D190**: REGISTRO ANALÍTICO DOS DOCUMENTOS (CÓDIGOS 07, 08, 8B, 09, 10, 11, 26, 27 e 57)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D190"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS, CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS,  CFOP e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D300**: REGISTRO ANALÍTICO DOS BILHETES CONSOLIDADOS DE PASSAGEM RODOVIÁRIO (CÓDIGO 13), DE PASSAGEM AQUAVIÁRIO (CÓDIGO 14), DE PASSAGEM E NOTA DE BAGAGEM (CÓDIGO 15) E DE PASSAGEM FERROVIÁRIO (CÓDIGO 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D300"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_DOC_INI</p> </td> <td> <p>Número do primeiro documento fiscal emitido (mesmo modelo, série e subsérie)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC_FIN</p> </td> <td> <p>Número do último documento fiscal emitido (mesmo modelo, série e subsérie)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação conforme tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão dos documentos fiscais</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor total acumulado das operações correspondentes à combinação de CST_ICMS, CFOP e alíquota do ICMS, incluídas as despesas acessórias e acréscimos.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor total da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_SEG</p> </td> <td> <p>Valor de seguro</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_OUT DESP</p> </td> <td> <p>Valor de outras despesas</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor total da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor total do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO D301**: DOCUMENTOS CANCELADOS DOS BILHETES DE PASSAGEM RODOVIÁRIO (CÓDIGO 13), DE PASSAGEM AQUAVIÁRIO (CÓDIGO 14), DE PASSAGEM E NOTA DE BAGAGEM (CÓDIGO 15) E DE PASSAGEM FERROVIÁRIO (CÓDIGO 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D301"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DOC_CANC</p> </td> <td> <p>Número do documento fiscal cancelado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - vários (por arquivo)

**REGISTRO D310**: COMPLEMENTO DOS BILHETES (CÓDIGO 13, 14, 15 E 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D310"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor total da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor total da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor total do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D350** – EQUIPAMENTO ECF (CÓDIGOS 2E, 13, 14, 15 e 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D350"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ECF_MOD</p> </td> <td> <p>Modelo do equipamento</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ECF_FAB</p> </td> <td> <p>Número de série de fabricação do ECF</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>ECF_CX</p> </td> <td> <p>Número do caixa atribuído ao ECF</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO D355** – REDUÇÃO Z (CÓDIGOS 2E, 13, 14, 15 e 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D355"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data do movimento a que se refere a Redução Z</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CRO</p> </td> <td> <p>Posição do Contador de Reinício de Operação</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CRZ</p> </td> <td> <p>Posição do Contador de Redução Z</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_COO_FIN</p> </td> <td> <p>Número do Contador de Ordem de Operação do último documento emitido no dia. (Número do COO na Redução Z)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>GT_FIN</p> </td> <td> <p>Valor do Grande Total final</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_BRT</p> </td> <td> <p>Valor da venda bruta</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO D360**: PIS E COFINS TOTALIZADOS NO DIA (CÓDIGOS 2E, 13, 14, 15 e 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D360"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor total do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor total da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 4

Ocorrência – 1:1

**REGISTRO D365**: REGISTRO DOS TOTALIZADORES PARCIAIS DA REDUÇÃO Z (CÓDIGOS 2E, 13, 14, 15 e 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D365"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_TOT_PAR</p> </td> <td> <p>Código do totalizador, conforme Tabela 4.4.6</p> </td> <td> <p>C</p> </td> <td> <p>007</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VLR_ACUM_TOT</p> </td> <td> <p>Valor acumulado no totalizador, relativo à respectiva Redução Z.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NR_TOT</p> </td> <td> <p>Número do totalizador quando ocorrer mais de uma situação com a mesma carga tributária efetiva.</p> </td> <td> <p>N</p> </td> <td> <p>002</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>DESCR_NR_TOT</p> </td> <td> <p>Descrição da situação tributária relativa ao totalizador parcial, quando houver mais de um com a mesma carga tributária efetiva.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Obrigatório

Nível hierárquico - 4

Ocorrência - vários (por arquivo)

**REGISTRO D370**: COMPLEMENTO DOS DOCUMENTOS INFORMADOS (CÓDIGO 13, 14, 15, 16 E 2E)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D370"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor total da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD_BILH</p> </td> <td> <p>Quantidade de bilhetes emitidos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor total da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor total do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Registro Obrigatório quando os totalizadores forem iguais a *xx*T*nnnn*, T*nnnn*, F*n*, I*n*, N*n*.

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO D390**: REGISTRO ANALÍTICO DO MOVIMENTO DIÁRIO (CÓDIGOS 13, 14, 15, 16 E 2E)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D390"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1.</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS, incluídas as despesas acessórias e acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ISSQN</p> </td> <td> <p>Valor da base de cálculo do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>ALIQ_ISSQN</p> </td> <td> <p>Alíquota do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_ISSQN</p> </td> <td> <p>Valor do ISSQN</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Base de cálculo do ICMS acumulada relativa à alíquota informada</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS acumulado relativo à alíquota informada</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO D400**: RESUMO DE MOVIMENTO DIÁRIO (CÓDIGO 18)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D400"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- agência, filial ou posto</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal resumo.</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor acumulado da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor total da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor total do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO D410**: DOCUMENTOS INFORMADOS (CÓDIGOS 13, 14, 15 E 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D410"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal , conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_DOC_INI</p> </td> <td> <p>Número do documento fiscal inicial (mesmo modelo, série e subsérie)</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC_FIN</p> </td> <td> <p>Número do documento fiscal final(mesmo modelo, série e subsérie)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão dos documentos fiscais</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor total acumulado das operações correspondentes à combinação de CST_ICMS, CFOP e alíquota do ICMS, incluídas as despesas acessórias e acréscimos.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor acumulado da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D411**: DOCUMENTOS CANCELADOS DOS DOCUMENTOS INFORMADOS (CÓDIGOS 13, 14, 15 E 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D411"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DOC_CANC</p> </td> <td> <p>Número do documento fiscal cancelado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - vários (por arquivo)

**REGISTRO D420**: COMPLEMENTO DOS DOCUMENTOS INFORMADOS(CÓDIGOS 13, 14, 15 E 16)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D420"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor total da prestação de serviço</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor total da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor total do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D500**: NOTA FISCAL DE SERVIÇO DE COMUNICAÇÃO (CÓDIGO 21) E NOTA FISCAL DE SERVIÇO DE TELECOMUNICAÇÃO (CÓDIGO 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D500"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>0- Aquisição;</p> <p>1- Prestação</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do prestador do serviço, no caso de aquisição;</p> <p>- do tomador do serviço, no caso de prestação.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Çódigo da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>DT_A_P</p> </td> <td> <p>Data da entrada (aquisição) ou da saída (prestação do serviço)</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor da prestação de serviços</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor total dos serviços não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_TERC</p> </td> <td> <p>Valores cobrados em nome de terceiros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor de outras despesas indicadas no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar (campo 02 do Registro 0450)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>TP_ASSINANTE</p> </td> <td> <p>Código do Tipo de Assinante:</p> <p>1 - Comercial/Industrial</p> <p>2 - Poder Público         </p> <p>3 - Residencial/Pessoa física</p> <p>4 - Público</p> <p>5 - Semi-Público</p> <p>6 - Outros</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO D510**: ITENS DO DOCUMENTO – NOTA FISCAL DE SERVIÇO DE COMUNICAÇÃO (CÓDIGO 21) E SERVIÇO DE TELECOMUNICAÇÃO (CÓDIGO 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D510"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_CLASS</p> </td> <td> <p>Código de classificação do item do serviço de comunicação ou de telecomunicação, conforme a Tabela 4.4.1</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item  (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS creditado/debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>IND_REC</p> </td> <td> <p>Indicador do tipo de receita:</p> <p>0- Receita própria - serviços prestados;</p> <p>1- Receita própria - cobrança de débitos;</p> <p>2- Receita própria - venda de mercadorias;</p> <p>3- Receita própria - venda de serviço pré-pago;</p> <p>4- Outras receitas próprias;</p> <p>5- Receitas de terceiros (co-faturamento);</p> <p>9- Outras receitas de terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150) receptor da receita, terceiro da operação, se houver.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D530**: TERMINAL FATURADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D530"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_SERV</p> </td> <td> <p>Indicador do tipo de serviço prestado:</p> <p>0- Telefonia;</p> <p>1- Comunicação de dados;</p> <p>2- TV por assinatura;</p> <p>3- Provimento de acesso à Internet;</p> <p>4- Multimídia;</p> <p>9- Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_INI_SERV</p> </td> <td> <p>Data em que se iniciou a prestação do serviço</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_FIN_SERV</p> </td> <td> <p>Data em que se encerrou a prestação do serviço</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>PER_FISCAL</p> </td> <td> <p>Período fiscal da prestação do serviço (MMAAAA)</p> </td> <td> <p>N</p> </td> <td> <p>006*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_AREA</p> </td> <td> <p>Código de área do terminal faturado, próprio da prestadora</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>TERMINAL</p> </td> <td> <p>Identificação do terminal faturado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D590**: REGISTRO ANALÍTICO DO DOCUMENTO (CÓDIGO 21 E 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D590"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS, incluídas as despesas acessórias e acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" da substituição tributária referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao valor creditado/debitado do ICMS da substituição tributária, referente à combinação de CST_ICMS,  CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código  da observação  (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D600**: CONSOLIDAÇÃO DA PRESTAÇÃO DE SERVIÇOS - NOTAS DE SERVIÇO DE COMUNICAÇÃO (CÓDIGO 21) E DE SERVIÇO DE TELECOMUNICAÇÃO (CÓDIGO 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D600"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MUN</p> </td> <td> <p>Código do município dos terminais faturados, conforme a tabela IBGE</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_CONS</p> </td> <td> <p>Código de classe de consumo dos serviços de comunicação ou de telecomunicação, conforme a Tabela 4.4.4</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>QTD_CONS</p> </td> <td> <p>Quantidade de documentos consolidados neste registro</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data dos documentos consolidados</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total acumulado dos documentos fiscais</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_SERV</p> </td> <td> <p>Valor acumulado das prestações de serviços tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor acumulado dos serviços não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_TERC</p> </td> <td> <p>Valores cobrados em nome de terceiros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor acumulado das despesas acessórias</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO D610**: ITENS DO DOCUMENTO CONSOLIDADO (CÓDIGO 21 E 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D610"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_CLASS</p> </td> <td> <p>Código de classificação do item do serviço de comunicação ou de telecomunicação, conforme a Tabela 4.4.1</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade acumulada do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item  (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor acumulado do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor acumulado dos descontos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação conforme tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor acumulado do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor acumulado da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D690**: REGISTRO ANALÍTICO DOS DOCUMENTOS (CÓDIGOS 21 e 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D690"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS, incluídas as despesas acessórias e acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" da substituição tributária referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Parcela correspondente ao valor creditado/debitado do ICMS da substituição tributária, referente à combinação de CST_ICMS,  CFOP, e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D695**: CONSOLIDAÇÃO DA PRESTAÇÃO DE SERVIÇOS - NOTAS DE SERVIÇO DE COMUNICAÇÃO (CÓDIGO 21) E DE SERVIÇO DE TELECOMUNICAÇÃO (CÓDIGO 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D695"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NRO_ORD_INI</p> </td> <td> <p>Número de ordem inicial</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NRO_ORD_FIN</p> </td> <td> <p>Número de ordem final</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>DT_DOC_INI</p> </td> <td> <p>Data de emissão inicial dos documentos / Data inicial de vencimento da fatura</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC_FIN</p> </td> <td> <p>Data de emissão final dos documentos / Data final do vencimento da fatura</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NOM_MEST</p> </td> <td> <p>Nome do arquivo Mestre de Documento Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CHV_COD_DIG</p> </td> <td> <p>Chave de codificação digital do arquivo Mestre de Documento Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>032</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - Vários (por arquivo)

**REGISTRO D696**: REGISTRO ANALÍTICO DOS DOCUMENTOS (CÓDIGO 21 E 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D696"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação, conforme a tabela indicada no item 4.2.2</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OPR</p> </td> <td> <p>Valor da operação correspondente à combinação de CST_ICMS, CFOP, e alíquota do ICMS, incluídas as despesas acessórias e acréscimos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Parcela correspondente ao "Valor do ICMS" referente à combinação CST_ICMS,  CFOP, e alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_RED_BC</p> </td> <td> <p>Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST_ICMS, CFOP e alíquota do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>COD_OBS</p> </td> <td> <p>Código da observação do lançamento fiscal (campo 02 do Registro 0460)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO D697:** REGISTRO DE INFORMAÇÕES DE ICMS ST POR UF (CÓDIGO 21 E 22)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D697"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UF</p> </td> <td> <p>Sigla da unidade da federação a que se refere a retenção ST</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO D990**: ENCERRAMENTO DO BLOCO D

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "D990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_D</p> </td> <td> <p>Quantidade total de linhas do Bloco D</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO E: APURAÇÃO DO ICMS E DO IPI

**REGISTRO E001**: ABERTURA DO BLOCO E

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E001"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO E100**: PERÍODO DA APURAÇÃO DO ICMS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E100"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_FIN</p> </td> <td> <p>Data final a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro Obrigatório

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO E110**: APURAÇÃO DO ICMS – OPERAÇÕES PRÓPRIAS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E110"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_TOT_DEBITOS</p> </td> <td> <p>Valor total dos débitos por "Saídas e prestações com débito do imposto"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_AJ_DEBITOS</p> </td> <td> <p>Valor total dos ajustes a débito decorrentes do documento fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_TOT_AJ_DEBITOS</p> </td> <td> <p>Valor total de "Ajustes a débito"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_ESTORNOS_CRED</p> </td> <td> <p>Valor total de Ajustes “Estornos de créditos”</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_TOT_CREDITOS</p> </td> <td> <p>Valor total dos créditos por "Entradas e aquisições com crédito do imposto"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_AJ_CREDITOS</p> </td> <td> <p>Valor total dos ajustes a crédito decorrentes do documento fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_TOT_AJ_CREDITOS</p> </td> <td> <p>Valor total de "Ajustes a crédito"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_ESTORNOS_DEB</p> </td> <td> <p>Valor total de Ajustes “Estornos de Débitos”</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_SLD_CREDOR_ANT</p> </td> <td> <p>Valor total de "Saldo credor do período anterior"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_SLD_APURADO</p> </td> <td> <p>Valor do saldo devedor apurado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_TOT_DED</p> </td> <td> <p>Valor total de "Deduções"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS_RECOLHER</p> </td> <td> <p>Valor total de "ICMS a recolher (11-12)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_SLD_CREDOR_TRANSPORTAR</p> </td> <td> <p>Valor total de "Saldo credor a transportar para o período seguinte”</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>DEB_ESP</p> </td> <td> <p>Valores recolhidos ou a recolher, extra-apuração.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Observações: Registro Obrigatório

Nível hierárquico - 3

Ocorrência - um (por período)

**REGISTRO E111**: AJUSTE/BENEFÍCIO/INCENTIVO DA APURAÇÃO DO ICMS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E111"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_AJ_APUR</p> </td> <td> <p>Código do ajuste da apuração e dedução, conforme a Tabela indicada no item 5.1.1.</p> </td> <td> <p>C</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR_COMPL_AJ</p> </td> <td> <p>Descrição complementar do ajuste da apuração.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_AJ_APUR</p> </td> <td> <p>Valor do ajuste da apuração</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO E112**: INFORMAÇÕES ADICIONAIS DOS AJUSTES DA APURAÇÃO DO ICMS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E112"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DA</p> </td> <td> <p>Número do documento de arrecadação estadual, se houver</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_PROC</p> </td> <td> <p>Número do processo ao qual o ajuste está vinculado, se houver</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IND_PROC</p> </td> <td> <p>Indicador da origem do processo:</p> <p>0- Sefaz;</p> <p>1- Justiça Federal;</p> <p>2- Justiça Estadual;</p> <p>9- Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>PROC</p> </td> <td> <p>Descrição resumida do processo que embasou o lançamento</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p>Descrição complementar</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO E113**: INFORMAÇÕES ADICIONAIS DOS AJUSTES DA APURAÇÃO DO ICMS – IDENTIFICAÇÃO DOS DOCUMENTOS FISCAIS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E113"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;</p> <p>- do adquirente, no caso de saídas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subserie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_AJ_ITEM</p> </td> <td> <p>Valor do ajuste para a operação/item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO E115**: INFORMAÇÕES ADICIONAIS DA APURAÇÃO – VALORES DECLARATÓRIOS.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E115"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_INF_ADIC</p> </td> <td> <p>Código da informação adicional conforme tabela a ser definida pelas SEFAZ, conforme tabela definida no item 5.2.</p> </td> <td> <p>C</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_INF_ADIC</p> </td> <td> <p>Valor referente à informação adicional</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DESCR_COMPL_AJ</p> </td> <td> <p>Descrição complementar do ajuste</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO E116**: OBRIGAÇÕES DO ICMS A RECOLHER – OPERAÇÕES PRÓPRIAS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E116"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_OR</p> </td> <td> <p>Código da obrigação a recolher, conforme a Tabela 5.4</p> </td> <td> <p>C</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_OR</p> </td> <td> <p>Valor da obrigação a recolher</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_VCTO</p> </td> <td> <p>Data de vencimento da obrigação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_REC</p> </td> <td> <p>Código de receita referente à obrigação, próprio da unidade da federação, conforme legislação estadual,</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_PROC</p> </td> <td> <p>Número do processo ou auto de infração ao qual a obrigação está vinculada, se houver.</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IND_PROC</p> </td> <td> <p>Indicador da origem do processo:</p> <p>0- Sefaz;</p> <p>1- Justiça Federal;</p> <p>2- Justiça Estadual;</p> <p>9- Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>PROC</p> </td> <td> <p>Descrição resumida do processo que embasou o lançamento</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p> Descrição complementar das obrigações a recolher.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO E200**: PERÍODO DA APURAÇÃO DO ICMS - SUBSTITUIÇÃO TRIBUTÁRIA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E200"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>UF</p> </td> <td> <p>Sigla da unidade da federação a que se refere a apuração do ICMS ST</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_FIN</p> </td> <td> <p>Data final a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO E210**: APURAÇÃO DO ICMS – SUBSTITUIÇÃO TRIBUTÁRIA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E210"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV_ST</p> </td> <td> <p>Indicador de movimento:</p> <p>0 – Sem operações com ST</p> <p>1 – Com operações de ST</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_SLD_CRED_ANT_ST</p> </td> <td> <p>Valor do "Saldo credor de período anterior – Substituição Tributária"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_DEVOL_ST</p> </td> <td> <p>Valor total do ICMS ST de devolução de mercadorias</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_RESSARC_ST</p> </td> <td> <p>Valor total do ICMS ST de ressarcimentos</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_OUT_CRED_ST</p> </td> <td> <p>Valor total de Ajustes "Outros créditos ST" e “Estorno de débitos ST”</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_AJ_CREDITOS_ST</p> </td> <td> <p>Valor total dos ajustes a crédito de ICMS ST, provenientes de ajustes do documento fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_RETENÇAO_ST</p> </td> <td> <p>Valor Total do ICMS retido por Substituição Tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_OUT_DEB_ST</p> </td> <td> <p>Valor Total dos ajustes "Outros débitos ST" " e “Estorno de créditos ST”</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_AJ_DEBITOS_ST</p> </td> <td> <p>Valor total dos ajustes a débito de ICMS ST, provenientes de ajustes do documento fiscal.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_SLD_DEV_ANT_ST</p> </td> <td> <p>Valor total de Saldo devedor antes das deduções</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>VL_DEDUÇÕES_ST</p> </td> <td> <p>Valor total dos ajustes "Deduções ST"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS_RECOL_ST</p> </td> <td> <p>Imposto a recolher ST (11-12)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_SLD_CRED_ST_TRANSPORTAR</p> </td> <td> <p>Saldo credor de ST a transportar para o período seguinte [(03+04+05+06+07)– (08+09+10)].</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>DEB_ESP_ST</p> </td> <td> <p>Valores recolhidos ou a recolher, extra-apuração.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - um (por período)

**REGISTRO E220**: AJUSTE/BENEFÍCIO/INCENTIVO DA APURAÇÃO DO ICMS SUBSTITUIÇÃO TRIBUTÁRIA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E220"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_AJ_APUR</p> </td> <td> <p>Código do ajuste da apuração e dedução, conforme a Tabela indicada no item 5.1.1</p> </td> <td> <p>C</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DESCR_COMPL_AJ</p> </td> <td> <p>Descrição complementar do ajuste da apuração</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_AJ_APUR</p> </td> <td> <p>Valor do ajuste da apuração</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO E230**: INFORMAÇÕES ADICIONAIS DOS AJUSTES DA APURAÇÃO DO ICMS SUBSTITUIÇÃO TRIBUTÁRIA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E230"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DA</p> </td> <td> <p>Número do documento de arrecadação estadual, se houver</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_PROC</p> </td> <td> <p>Número do processo ao qual o ajuste está vinculado, se houver</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>IND_PROC</p> </td> <td> <p>Indicador da origem do processo:</p> <p>0- Sefaz;</p> <p>1- Justiça Federal;</p> <p>2- Justiça Estadual;</p> <p>9- Outros</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>PROC</p> </td> <td> <p>Descrição resumida do processo que embasou o lançamento</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p>Descrição complementar</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO E240**: INFORMAÇÕES ADICIONAIS DOS AJUSTES DA APURAÇÃO DO ICMS SUBSTITUIÇÃO TRIBUTÁRIA – IDENTIFICAÇÃO DOS DOCUMENTOS FISCAIS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E240"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;</p> <p>- do adquirente, no caso de saídas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subserie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_AJ_ITEM</p> </td> <td> <p>Valor do ajuste para a operação/item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

**REGISTRO E250**: OBRIGAÇÕES DO ICMS A RECOLHER – SUBSTITUIÇÃO TRIBUTÁRIA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E250"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_OR</p> </td> <td> <p>Código da obrigação a recolher, conforme a Tabela 5.4</p> </td> <td> <p>C</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_OR</p> </td> <td> <p>Valor da obrigação ICMS ST a recolher</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_VCTO</p> </td> <td> <p>Data de vencimento da obrigação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_REC</p> </td> <td> <p>Código de receita referente à obrigação, próprio da unidade da federação do contribuinte substituído.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_PROC</p> </td> <td> <p>Número do processo ou auto de infração ao qual a obrigação está vinculada, se houver</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IND_PROC</p> </td> <td> <p>Indicador da origem do processo:</p> <p>0- Sefaz;</p> <p>1- Justiça Federal;</p> <p>2- Justiça Estadual;</p> <p>9- Outros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>PROC</p> </td> <td> <p>Descrição resumida do processo que embasou o lançamento</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>TXT_COMPL</p> </td> <td> <p>Descrição complementar das obrigações a recolher</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO E500**: PERÍODO DE APURAÇÃO DO IPI

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E500"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_APUR</p> </td> <td> <p>Indicador de período de apuração do IPI:</p> <p>0 - Mensal;</p> <p>1 - Decendial</p> </td> <td> <p>C</p> </td> <td> <p>1*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_FIN</p> </td> <td> <p>Data final a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - um ou vários (por período)

**REGISTRO E510**: CONSOLIDAÇÃO DOS VALORES DO IPI

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E510"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação do agrupamento de itens</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>CST_IPI</p> </td> <td> <p>Código da Situação Tributária referente ao IPI, conforme a Tabela indicada no item 4.3.2.</p> </td> <td> <p>C</p> <p> </p> </td> <td> <p>002*</p> <p> </p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_CONT_IPI</p> </td> <td> <p>Parcela correspondente ao "Valor Contábil" referente ao CFOP e ao Código de Tributação do IPI</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_BC_IPI</p> </td> <td> <p>Parcela correspondente ao "Valor da base de cálculo do IPI" referente ao CFOP e ao Código de Tributação do IPI, para operações tributadas</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_IPI</p> </td> <td> <p>Parcela correspondente ao "Valor do IPI" referente ao CFOP e ao Código de Tributação do IPI, para operações tributadas</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO E520**: APURAÇÃO DO IPI

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E520"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_SD_ANT_IPI</p> </td> <td> <p>Saldo credor do IPI transferido do período anterior</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_DEB_IPI</p> </td> <td> <p>Valor total dos débitos por "Saídas com débito do imposto"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_CRED_IPI</p> </td> <td> <p>Valor total dos créditos por "Entradas e aquisições com crédito do imposto"</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_OD_IPI</p> </td> <td> <p>Valor de "Outros débitos" do IPI (inclusive estornos de crédito)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_OC_IPI</p> </td> <td> <p>Valor de "Outros créditos" do IPI (inclusive estornos de débitos)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_SC_IPI</p> </td> <td> <p>Valor do saldo credor do IPI a transportar para o período seguinte</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_SD_IPI</p> </td> <td> <p>Valor do saldo devedor do IPI a recolher</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:1

**REGISTRO E530**: AJUSTES DA APURAÇÃO DO IPI

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E530"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_AJ</p> </td> <td> <p>Indicador do tipo de ajuste:</p> <p>0- Ajuste a débito;</p> <p>1- Ajuste a crédito</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_AJ</p> </td> <td> <p>Valor do ajuste</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_AJ</p> </td> <td> <p>Código do ajuste da apuração, conforme a Tabela indicada no item 4.5.4.</p> </td> <td> <p>C</p> </td> <td> <p>003*</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>IND_DOC</p> </td> <td> <p>Indicador da origem do documento vinculado ao ajuste:</p> <p>0 - Processo Judicial;</p> <p>1 - Processo Administrativo;</p> <p>2 - PER/DCOMP;</p> <p>9 – Outros.</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento / processo / declaração ao qual o ajuste está vinculado, se houver</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DESCR_AJ</p> </td> <td> <p>Descrição resumida do ajuste.</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N (por período)

**REGISTRO E990**: ENCERRAMENTO DO BLOCO E

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_E</p> </td> <td> <p>Quantidade total de linhas do Bloco E</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO G – CONTROLE DO CRÉDITO DE ICMS DO ATIVO PERMANENTE – CIAP – modelos “C” e “D”

REGISTRO G001: ABERTURA DO BLOCO G

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G001"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

REGISTRO G110 – ICMS – ATIVO PERMANENTE – CIAP

<table><tbody><tr><td> <p> Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G110"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_INI</p> </td> <td> <p>Data inicial a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_FIN</p> </td> <td> <p>Data final a que a apuração se refere</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>MOD_CIAP</p> </td> <td> <p>Modelo de CIAP adotado: “C” ou “D”</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SALDO_IN_ICMS</p> </td> <td> <p>Saldo inicial de ICMS do CIAP, composto por ICMS de bens que entraram anteriormente ao período de apuração (Modelo C)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>SALDO_FN_ICMS</p> </td> <td> <p>Saldo final de ICMS do CIAP, utilizado como base de cálculo do ICMS apropriado no período de apuração (Modelo C)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SOM_PARC</p> </td> <td> <p>Somatório das parcelas de ICMS passível de apropriação de cada bem – campo 10 do G125 (Modelo D)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_TRIB_EXP</p> </td> <td> <p>Valor do somatório das saídas tributadas e saídas para exportação</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_TOTAL</p> </td> <td> <p>Valor total de saídas</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>PER_SAI_TRIB</p> </td> <td> <p>Participação percentual do valor do somatório das saídas tributadas e saídas para exportação no valor total de saídas</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>04</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>ICMS_APROP</p> </td> <td> <p>Parcela de ICMS a ser apropriada no Registro de Apuração do ICMS.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – um (por período de apuração)

REGISTRO G125 – MOVIMENTAÇÃO DE BEM OU COMPONENTE DO ATIVO IMOBILIZADO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G125"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_IND_BEM</p> </td> <td> <p>Código individualizado do bem ou componente adotado no controle patrimonial do estabelecimento informante</p> </td> <td> <p>C</p> </td> <td> <p>015</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_MOV</p> </td> <td> <p>Data da movimentação ou do saldo inicial</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>TIPO_MOV</p> </td> <td> <p>Tipo de movimentação do bem ou componente:</p> <p>SI = Saldo inicial de bens imobilizados;</p> <p>IM = Imobilização de bem individual;</p> <p>IA = Imobilização em Andamento - Componente;</p> <p>CI = Conclusão de Imobilização em Andamento – Bem Resultante;</p> <p>MC = Imobilização oriunda do Ativo Circulante;</p> <p>BA = Baixa do Saldo de ICMS - Fim do período de apropriação;</p> <p>AT = Alienação ou Transferência;</p> <p>PE = Perecimento, Extravio ou Deterioração;</p> <p>OT = Outras Saídas do Imobilizado</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_IMOB_ICMS_OP</p> </td> <td> <p>Valor do ICMS da Operação Própria na entrada do bem ou componente</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_IMOB_ICMS_ST</p> </td> <td> <p>Valor do ICMS da Oper. por Sub. Tributária na entrada do bem ou componente</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_IMOB_ICMS_FRT</p> </td> <td> <p>Valor do ICMS sobre Frete do Conhecimento de Transporte na entrada do bem ou componente</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_IMOB_ICMS_DIF</p> </td> <td> <p>Valor do ICMS - Diferencial de Alíquota, conforme Doc. de Arrecadação, na entrada do bem ou componente</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>NUM_PARC</p> </td> <td> <p>Número da parcela do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_PARC_PASS</p> </td> <td> <p>Valor da parcela de ICMS passível de apropriação  - antes da aplicação da participação percentual do valor das saídas tributadas/exportação sobre as saídas totais (Modelo D)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_PARC_APROP</p> </td> <td> <p>Valor da parcela apropriada de ICMS (Modelo D).</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

Observações:

1) os bens que compõem o saldo inicial de ICMS do período de apuração devem ser informados com o tipo de movimentação “SI”. A data de movimentação deve ser a data inicial do período de apuração;

2) a entrada de componente de um bem que esteja sendo construído no estabelecimento do contribuinte deverá ser informada com o tipo de movimentação “IA”, mesmo que o bem resultante ainda não tenha sido concluído – CI;

3) a conclusão de um bem que esteja sendo construído no estabelecimento do contribuinte deverá ser informada com o tipo de movimentação “CI”;

4) caso ocorra a conclusão de um bem que esteja sendo construído no estabelecimento do contribuinte – CI – no período de apuração, e caso exista a entrada de componentes em períodos anteriores ao período de apuração, a entrada desses componentes deverá ser informada com o tipo de movimentação “IA”, e com a data de movimentação em que ocorreu;

5) a imobilização de mercadorias oriundas de estoque do Ativo Circulante deverá ser informada com o tipo de movimentação “MC”.

Campos 09, 10 e 11: somente devem ser informados quando o modelo adotado se referir ao modelo D, previsto no Ajuste SINIEF nº 08/97.

G130 – Identificação do documento fiscal

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G130"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> <p>1- Terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td colspan="2"> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante :</p> <p>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;</p> <p>- do adquirente, no caso de saídas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td colspan="2"> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo de documento fiscal, conforme tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SERIE</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número de documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CHV_NFE_CTE</p> </td> <td> <p>Chave do documento fiscal eletrônico</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência - 1:N

G140 – IDENTIFICAÇÃO DO ITEM DO DOCUMENTO FISCAL

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G140"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código correspondente do bem no documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência - 1:N

REGISTRO G990: ENCERRAMENTO DO BLOCO G

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "G990"</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_G</p> </td> <td> <p>Quantidade total de linhas do Bloco G</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO H: INVENTÁRIO FÍSICO

**REGISTRO H001**: ABERTURA DO BLOCO H

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "H001"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO H005**: TOTAIS DO INVENTÁRIO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "H005"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_INV</p> </td> <td> <p>Data do inventário</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_INV</p> </td> <td> <p>Valor total do estoque</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - um (por data)

REGISTRO H010: INVENTÁRIO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "H010"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VL_UNIT</p> </td> <td> <p>Valor unitário do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>06</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>IND_PROP</p> </td> <td> <p>Indicador de propriedade/posse do item:</p> <p>0- Item de propriedade do informante e em seu poder;</p> <p>1- Item de propriedade do informante em posse de terceiros;</p> <p>2- Item de propriedade de terceiros em posse do informante</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- proprietário/possuidor que não seja o informante do arquivo</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p> TXT_COMPL</p> </td> <td> <p>Descrição complementar</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO H990**: ENCERRAMENTO DO BLOCO H

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "H990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_H</p> </td> <td> <p>Quantidade total de linhas do Bloco H</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO 1: OUTRAS INFORMAÇÕES

**REGISTRO 1001**: ABERTURA DO BLOCO 1

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1001"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações:Registro obrigatório

Nível hierárquico – 1

Ocorrência - um (por arquivo)

**REGISTRO 1100**: REGISTRO DE INFORMAÇÕES SOBRE EXPORTAÇÃO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “1100”</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_DOC</p> </td> <td> <p>Informe o tipo de documento:</p> <p>0 – Declaração de Exportação;</p> <p>1 - Declaração Simplificada de Exportação.</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NRO_DE</p> </td> <td> <p>Número da declaração</p> </td> <td> <p>N</p> </td> <td> <p>011</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>DT_DE</p> </td> <td> <p>Data da declaração (DDMMAAAA)</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NAT_EXP</p> </td> <td> <p>Preencher com:</p> <p>0 - Exportação Direta</p> <p>1 - Exportação Indireta</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NRO_RE</p> </td> <td> <p>Nº do registro de Exportação</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_RE</p> </td> <td> <p>Data do Registro de Exportação (DDMMAAAA)</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>CHC_EMB</p> </td> <td> <p>Nº do conhecimento de embarque</p> </td> <td> <p>C</p> </td> <td> <p>016</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>DT_CHC</p> </td> <td> <p>Data do conhecimento de embarque (DDMMAAAA)</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>DT_AVB</p> </td> <td> <p>Data da averbação da Declaração de exportação (ddmmaaaa)</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>TP_CHC</p> </td> <td> <p>Informação do tipo de conhecimento de embarque :</p> <p>01 – AWB;</p> <p>02 – MAWB;</p> <p>03 – HAWB;</p> <p>04 – COMAT;</p> <p>06 – R. EXPRESSAS;</p> <p>07 – ETIQ. REXPRESSAS;</p> <p>08 – HR. EXPRESSAS;</p> <p>09 – AV7;</p> <p>10 – BL;</p> <p>11 – MBL;</p> <p>12 – HBL;</p> <p>13 – CRT;</p> <p>14 – DSIC;</p> <p>16 – COMAT BL;</p> <p>17 – RWB;</p> <p>18 – HRWB;</p> <p>19 – TIF/DTA;</p> <p>20 – CP2;</p> <p>91 – NÂO IATA;</p> <p>92 – MNAO IATA;</p> <p>93 – HNAO IATA;</p> <p>99 – OUTROS.</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>PAIS</p> </td> <td> <p>Código do país de destino da mercadoria (Preencher conforme tabela do SISCOMEX)</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro a ser preenchido no mês em que se concluir a exportação direta ou indireta.

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO 1105**: DOCUMENTOS FISCAIS DE EXPORTAÇÃO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1105"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo da NF, conforme tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SERIE</p> </td> <td> <p>Série da Nota Fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número de Nota Fiscal de Exportação emitida pelo Exportador</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CHV_NFE</p> </td> <td> <p>Chave da Nota Fiscal Eletrônica</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão da NF de exportação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO 1110**: OPERAÇÕES DE EXPORTAÇÃO INDIRETA DE PRODUTOS NÃO INDUSTRIALIZADOS PELO ESTABELECIMENTO EMITENTE.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1110"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante-Fornecedor da Mercadoria destinada à exportação (campo 02 do Registro 0150)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal recebido com fins específicos de exportação.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal recebido com fins específicos de exportação.</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal recebido com fins específicos de exportação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CHV_NFE</p> </td> <td> <p>Chave da Nota Fiscal Eletrônica</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NR_ MEMO</p> <p> </p> </td> <td> <p>Número do Memorando de Exportação</p> <p> </p> </td> <td> <p>N</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item efetivamente exportado.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item  (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro só será preenchido se for exportação indireta. Campo 04 - NAT\_EXP do registro 1100 for igual a “1”

Nível hierárquico - 4

Ocorrência - 1:N

**REGISTRO 1200**: CONTROLE DE CRÉDITOS FISCAIS – ICMS

<table><tbody><tr><td> <p>1.1.1.2.1.1.1.2     Nº</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1200"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_AJ_APUR</p> </td> <td> <p>Código de ajuste, conforme informado na Tabela indicada no item 5.1.1.</p> </td> <td> <p>C</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>SLD_CRED</p> </td> <td> <p>Saldo de créditos fiscais de períodos anteriores</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>CRÉD_APR</p> </td> <td> <p>Total de crédito apropriado no mês</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>CRED_RECEB</p> </td> <td> <p>Total de créditos recebidos por transferência</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CRED_UTIL</p> </td> <td> <p>Total de créditos utilizados no período</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SLD_CRED_FIM</p> </td> <td> <p>Saldo de crédito fiscal acumulado a transportar para o período seguinte</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – 1:N

**REGISTRO 1210**: UTILIZAÇÃO DE CRÉDITOS FISCAIS - ICMS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1210"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>TIPO_UTIL</p> </td> <td> <p>Tipo de utilização do crédito, conforme tabela indicada no item 5.5</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NR_DOC</p> </td> <td> <p>Número do documento utilizado na baixa de créditos</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_CRED_UTIL</p> </td> <td> <p>Total de crédito utilizado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO 1300**: MOVIMENTAÇÃO DIÁRIA DE COMBUSTÍVEIS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1300"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do Produto, constante do registro 0200</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_FECH</p> </td> <td> <p>Data do fechamento da movimentação</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>ESTQ_ABERT</p> </td> <td> <p>Estoque no inicio do dia, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VOL_ENTR</p> </td> <td> <p>Volume Recebido no dia (em litros)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VOL_DISP</p> </td> <td> <p>Volume Disponível (04 + 05), em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VOL_SAIDAS</p> </td> <td> <p>Volume Total das Saídas, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>ESTQ_ESCR</p> </td> <td> <p>Estoque Escritural (06 – 07), litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VAL_AJ_PERDA</p> </td> <td> <p>Valor da Perda, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VAL_AJ_GANHO</p> </td> <td> <p>Valor do ganho, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>FECH_FISICO</p> </td> <td> <p>Estoque de Fechamento, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr></tbody></table>

Nível hierárquico – 2

Ocorrência - 1:N

**REGISTRO 1310**: MOVIMENTAÇÃO DIÁRIA DE COMBUSTÍVEIS POR TANQUE

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1310"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_TANQUE</p> </td> <td> <p>Tanque que armazena o combustível.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>ESTQ_ABERT</p> </td> <td> <p>Estoque no inicio do dia, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VOL_ENTR</p> </td> <td> <p>Volume Recebido no dia (em litros)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>VOL_DISP</p> </td> <td> <p>Volume Disponível (03 + 04), em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VOL_SAIDAS</p> </td> <td> <p>Volume Total das Saídas, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>ESTQ_ESCR</p> </td> <td> <p>Estoque Escritural(05 – 06), litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VAL_AJ_PERDA</p> </td> <td> <p>Valor da Perda, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VAL_AJ_GANHO</p> </td> <td> <p>Valor do ganho, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>FECH_FISICO</p> </td> <td> <p>Volume aferido no tanque,em litros. Estoquede fechamento físico do tanque.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr></tbody></table>

Nível hierárquico – 3

Ocorrência - 1:N

**REGISTRO 1320**: VOLUME DE VENDAS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1320"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_BICO</p> </td> <td> <p>Bico Ligado à Bomba</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NR_INTERV</p> </td> <td> <p>Número da intervenção</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>MOT_INTERV</p> </td> <td> <p>Motivo da Intervenção</p> </td> <td> <p>C</p> </td> <td> <p>050</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>NOM_INTERV</p> </td> <td> <p>Nome do Interventor</p> </td> <td> <p>C</p> </td> <td> <p>030</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>CNPJ_INTERV</p> </td> <td> <p>CNPJ da empresa responsável pela intervenção</p> </td> <td> <p>N</p> </td> <td> <p>014*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>CPF_INTERV</p> </td> <td> <p>CPF do técnico responsável pela intervenção</p> </td> <td> <p>N</p> </td> <td> <p>011*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VAL_FECHA</p> </td> <td> <p>Valor da leitura final do contador, no fechamento do bico.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VAL_ABERT</p> </td> <td> <p>Valor da leitura inicial do contador, na abertura do bico.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VOL_AFERI</p> </td> <td> <p>Aferições da Bomba, em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VOL_VENDAS</p> </td> <td> <p>Vendas (08 – 09 - 10 ) do bico , em litros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr></tbody></table>

Nível hierárquico – 4

Ocorrência - 1:N

REGISTRO 1350: BOMBAS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1350"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>SERIE</p> </td> <td> <p>Número de Série da Bomba</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>FABRICANTE</p> </td> <td> <p>Nome do Fabricante da Bomba</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>MODELO</p> </td> <td> <p>Modelo da Bomba</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>TIPO_MEDICAO</p> </td> <td> <p>Identificador de medição:</p> <p>0 - analógico;</p> <p>1 - digital</p> </td> <td> <p>C</p> </td> <td> <p>001</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico – 2

Ocorrência - 1:N

**REGISTRO 1360:** LACRES DA BOMBA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1360"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_LACRE</p> </td> <td> <p>Número do Lacre associado na Bomba</p> </td> <td> <p>C</p> </td> <td> <p>020</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_APLICACAO</p> </td> <td> <p>Data de aplicação do Lacre</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico – 3

Ocorrência - 1:N

**REGISTRO 1370:** BICOS DA BOMBA

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1370"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_BICO</p> </td> <td> <p>Número seqüencial do bico ligado à bomba</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do Produto, constante do registro 0200</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>NUM_TANQUE</p> </td> <td> <p>Tanque que armazena o combustível.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico – 3

Ocorrência - 1:N

**REGISTRO 1400**: INFORMAÇÃO SOBRE VALORES AGREGADOS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1400"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>MUN</p> </td> <td> <p>Código do Município de origem</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VALOR</p> </td> <td> <p>Valor mensal correspondente ao município</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>2</p> </td> </tr></tbody></table>

Observações: Registro utilizado para subsidiar cálculos de índices de participação de municípios.

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO 1500:** NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06) – OPERAÇÕES INTERESTADUAIS.

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1500"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_OPER</p> </td> <td> <p>Indicador do tipo de operação:</p> <p>1- Saída</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>IND_EMIT</p> </td> <td> <p>Indicador do emitente do documento fiscal:</p> <p>0- Emissão própria;</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do adquirente, no caso das saídas.</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>COD_SIT</p> </td> <td> <p>Código da situação do documento fiscal, conforme a Tabela 4.1.2</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>COD_CONS</p> </td> <td> <p>Código de classe de consumo de energia elétrica ou gás:</p> <p>01 - Comercial</p> <p>02 - Consumo Próprio</p> <p>03 - Iluminação Pública</p> <p>04 - Industrial</p> <p>05 - Poder Público</p> <p>06 - Residencial</p> <p>07 - Rural</p> <p>08 -Serviço Público</p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>DT_E_S</p> </td> <td> <p>Data da entrada ou da saída</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_DOC</p> </td> <td> <p>Valor total do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>VL_FORN</p> </td> <td> <p>Valor total fornecido/consumido</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_SERV_NT</p> </td> <td> <p>Valor total dos serviços não-tributados pelo ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>VL_TERC</p> </td> <td> <p>Valor total cobrado em nome de terceiros</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>VL_DA</p> </td> <td> <p>Valor total de despesas acessórias indicadas no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor acumulado do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor acumulado da base de cálculo do ICMS substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor acumulado do ICMS retido por substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>COD_INF</p> </td> <td> <p>Código da informação complementar do documento fiscal (campo 02 do Registro 0450)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>TP_LIGACAO</p> </td> <td> <p>Código de tipo de Ligação       </p> <p>1 - Monofásico</p> <p>2 - Bifásico</p> <p>3 - Trifásico</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>COD_GRUPO_TENSAO</p> </td> <td> <p>Código de grupo de tensão:     </p> <p>01 - A1 - Alta Tensão (230kV ou mais)</p> <p>02 - A2 - Alta Tensão (88 a 138kV)</p> <p>03 - A3 - Alta Tensão (69kV)</p> <p>04 - A3a - Alta Tensão (30kV a 44kV)</p> <p>05 - A4 - Alta Tensão (2,3kV a 25kV)</p> <p>06 - AS - Alta Tensão Subterrâneo       06</p> <p>07 - B1 - Residencial    07</p> <p>08 - B1 - Residencial Baixa Renda        08</p> <p>09 - B2 - Rural  09</p> <p>10 - B2 - Cooperativa de Eletrificação Rural</p> <p>11 - B2 - Serviço Público de Irrigação</p> <p>12 - B3 - Demais Classes</p> <p>13 - B4a - Iluminação Pública - rede de distribuição</p> <p>14 - B4b - Iluminação Pública - bulbo de lâmpada        </p> </td> <td> <p>N</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 1510:** ITENS DO DOCUMENTO NOTA FISCAL/CONTA ENERGIA ELÉTRICA (CÓDIGO 06)

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1510"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_ITEM</p> </td> <td> <p>Número seqüencial do item no documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_CLASS</p> </td> <td> <p>Código de classificação do item de energia elétrica, conforme a Tabela 4.4.1</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>03</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>UNID</p> </td> <td> <p>Unidade do item (Campo 02 do registro 0190)</p> </td> <td> <p>C</p> </td> <td> <p>006</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_ITEM</p> </td> <td> <p>Valor do item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_DESC</p> </td> <td> <p>Valor total do desconto</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>CST_ICMS</p> </td> <td> <p>Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1</p> </td> <td> <p>N</p> </td> <td> <p>003*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CFOP</p> </td> <td> <p>Código Fiscal de Operação e Prestação</p> </td> <td> <p>N</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>ALIQ_ICMS</p> </td> <td> <p>Alíquota do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>VL_ICMS</p> </td> <td> <p>Valor do ICMS creditado/debitado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>VL_BC_ICMS_ST</p> </td> <td> <p>Valor da base de cálculo referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>ALIQ_ST</p> </td> <td> <p>Alíquota do ICMS da substituição tributária na unidade da federação de destino</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>VL_ICMS_ST</p> </td> <td> <p>Valor do ICMS referente à substituição tributária</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>IND_REC</p> </td> <td> <p>Indicador do tipo de receita:</p> <p>0- Receita própria;</p> <p>1- Receita de terceiros</p> </td> <td> <p>C</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante receptor da receita, terceiro da operação (campo 02 do Registro 0150)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>VL_PIS</p> </td> <td> <p>Valor do PIS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>VL_COFINS</p> </td> <td> <p>Valor da COFINS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>COD_CTA</p> </td> <td> <p>Código da conta analítica contábil debitada/creditada</p> </td> <td> <p>C</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO 1600**: TOTAL DAS OPERAÇÕES COM CARTÃO DE CRÉDITO E/OU DÉBITO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1600"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150): identificação da administradora do cartão de débito/crédito</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>TOT_CREDITO</p> </td> <td> <p>Valor total das operações realizadas no período referente a Cartão de Crédito</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>002</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>TOT_DEBITO</p> </td> <td> <p>Valor total das operações realizadas no período referente a Cartão de Débito</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>002</p> </td> </tr></tbody></table>

Nível hierárquico – 2

Ocorrência - 1:N

**REGISTRO 1700** - DOCUMENTOS FISCAIS UTILIZADOS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “1700”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_DISP</p> </td> <td> <p>Código dispositivo autorizado:</p> <p>00 - Formulário de Segurança</p> <p>01 - FS-DA – Formulário de Segurança para Impressão de DANFE</p> <p>02 – Formulário de segurança - NF-e</p> <p>03 - Formulário Contínuo</p> <p>04 – Blocos</p> <p>05 - Jogos Soltos</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC_INI</p> </td> <td> <p>Número do documento fiscal inicial</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>NUM_DOC_FIN</p> </td> <td> <p>Número do documento fiscal final</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>NUM_AUT</p> </td> <td> <p>Número da autorização, conforme dispositivo autorizado</p> </td> <td> <p>N</p> </td> <td> <p>014</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – V

**REGISTRO 1710** - DOCUMENTOS FISCAIS CANCELADOS/INUTILIZADOS

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “1710”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>NUM_DOC_INI</p> </td> <td> <p>Número do documento fiscal inicial</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>NUM_DOC_FIN</p> </td> <td> <p>Número do documento fiscal final</p> </td> <td> <p>N</p> </td> <td> <p>012</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO 1800** – DCTA – DEMONSTRATIVO DE CRÉDITO DO ICMS SOBRE TRANSPORTE AÉREO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “<strong>1800</strong>”.</p> </td> <td> <p>C</p> </td> <td> <p>004*</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>VL_CARGA</p> </td> <td> <p>Valor das prestações cargas (Tributado)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>VL_PASS</p> </td> <td> <p>Valor das prestações passageiros/cargas (Não Tributado)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>VL_FAT</p> </td> <td> <p>Valor total do faturamento (3+4)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>IND_RAT</p> </td> <td> <p>Índice para rateio</p> </td> <td> <p>N</p> </td> <td> <p>006</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>VL_ICMS_ANT</p> </td> <td> <p>Valor do ICMS anteriormente cobrado</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>VL_BC_ICMS</p> </td> <td> <p>Valor da base de cálculo do ICMS</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>VL_ICMS_APUR</p> </td> <td> <p>Valor do ICMS apurado (6 x 7)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_BC_ICMS_APUR</p> </td> <td> <p>Valor da base de cálculo do ICMS apurada (6 x 8)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>VL_DIF</p> </td> <td> <p>Valor da diferença a ser levada a estorno de crédito na apuração (7 - 9)</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> </tr></tbody></table>

Nível hierárquico - 2

Ocorrência – 1:1

**REGISTRO 1990**: ENCERRAMENTO DO BLOCO 1

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "1990"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_1</p> </td> <td> <p>Quantidade total de linhas do Bloco 1</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

BLOCO 9: CONTROLE E ENCERRAMENTO DO ARQUIVO DIGITAL

**REGISTRO 9001**: ABERTURA DO BLOCO 9

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “9001”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>IND_MOV</p> </td> <td> <p>Indicador de movimento:</p> <p>0- Bloco com dados informados;</p> <p>1- Bloco sem dados informados.</p> </td> <td> <p>N</p> </td> <td> <p>001*</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO 9900**: REGISTROS DO ARQUIVO

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “9900”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>REG_BLC</p> </td> <td> <p>Registro que será totalizado no próximo campo.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD_REG_BLC</p> </td> <td> <p>Total de registros do tipo informado no campo anterior.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 9990**: ENCERRAMENTO DO BLOCO 9

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “9990”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN_9</p> </td> <td> <p>Quantidade total de linhas do Bloco 9.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 1

Ocorrência - um (por arquivo)

**REGISTRO 9999**: ENCERRAMENTO DO ARQUIVO DIGITAL

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo “9999”.</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>QTD_LIN</p> </td> <td> <p>Quantidade total de linhas do arquivo digital.</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Observações: Registro obrigatório

Nível hierárquico - 0

Ocorrência - um (por arquivo)
