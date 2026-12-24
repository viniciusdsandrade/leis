---
titulo: "Ato COTEPE/ICMS nº 47, de 4 de dezembro de 2015"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "47"
data: 2015-12-04
ementa: "Dispõe sobre as especificações técnicas para a geração de arquivos da Declaração de Substituição Tributária, Diferencial de Alíquota e Antecipação - DeSTDA."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 07.12.15"
data_publicacao: "2015-12-07"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2015/ac047_15"
sha256_html_fonte: "5372ca245e24e7f2159b7b781c72a0652aa147b5daf9668314cafeaf8668c99f"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 47, de 4 de dezembro de 2015

ATO COTEPE/ICMS 47, DE 4 DE DEZEMBRO DE 2015

Publicado no DOU de 07.12.15

Retificação no DOU de 09.12.15

Dispõe sobre as especificações técnicas para a geração de arquivos da Declaração de Substituição Tributária, Diferencial de Alíquota e Antecipação - DeSTDA.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, por este ato, torna público que a Comissão, na sua 162ª reunião ordinária, realizada nos dias 23 a 27 de novembro de 2015, em Brasília, DF, decidiu:

**Art. 1º** Fica instituído, nos termos do Anexo Único deste ato, o Manual de Orientação do Leiaute da Declaração de Substituição Tributária, Diferencial de Alíquota e Antecipação - DeSTDA, a que se refere cláusula quarta do Ajuste SINIEF 12/15, de 4 de dezembro de 2015.

**Art. 2º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de janeiro de 2016.

MANUEL DOS ANJOS MARQUES TEIXEIRA

**ANEXO ÚNICO**

**Manual De Orientação Do Leiaute da Declaração de Substituição Tributária, Diferencial de Alíquota e Antecipação - DeSTDA**

APRESENTAÇÃO

Este manual visa a orientar a geração em arquivo digital dos dados da Declaração de Substituição Tributária, Diferencial de Alíquota e Antecipação – DeSTDA, para uso das administrações tributárias.

O leiaute do DeSTDA está organizado em blocos de informações dispostos por tipo de documento, que, por sua vez, estão organizados em registros que contém dados.

Os blocos, ainda, são dispostos no arquivo por tipo de documento.

O arquivo digital será gerado na seguinte forma (em visão esquemática),

Bloco 0: Abertura, identificação e referências

Bloco G:Informações econômico-fiscais

Bloco 9: Controle e encerramento do arquivo digital

Os registros de dados contidos nos blocos de informações do leiaute DeSTDA estão organizados na forma hierárquica (registro pai/registro filho &lt;=> linha principal/linha dependente).

Registro 0000 - abertura do arquivo

Registro 0001 - abre o Bloco 0

Registros 0002 a 0100: informa os dados (tabelas de referência)

Registro 0990 - encerra o Bloco 0

...

Registro G001 - abre o Bloco G

Registros G600 - dados do documento totalizadores ICMS Antecipação e Diferencial de Alíquotas entradas (Registro PAI)

Registros G605 - informação complementar do documento 600 (Registro FILHO): Antecipação ou Diferencial por UF.

...

Registro 9001 - abre o Bloco 9

Registro 9900 - registros do arquivo digital

Registro 9990 - encerra o Bloco 9

Registro 9999 - encerramento do arquivo

**APÊNDICE A** - DAS INFORMAÇÕES DE REFERÊNCIA

**1- INFORMAÇÕES GERAIS**

1.1- GERAÇÃO

O contribuinte, de acordo com a legislação pertinente, está sujeito a declarar e prestar informações fiscais referentes à totalidade do ICMS devido em Substituição Tributária, Diferencial de Alíquota e Antecipação Tributária.

1.2- FORMA, LOCAL E PRAZO DE ENTREGA

O contribuinte sujeito à DeSTDA está obrigado a prestar informações fiscais em meio digital, cujo arquivo será gerado de acordo com as especificações deste manual.

1.2.1 – A declaração será obrigatoriamente gerada a partir de aplicativo único, disponibilizado no Portal do Simples Nacional e transmitida aos fiscos das unidades federadas, para validação de conteúdo, assinatura digital e identificação de responsáveis.

1.2.2 - O arquivo digital conterá as informações dos períodos de apuração do imposto e será transmitido dentro do prazo estabelecido pela legislação nacional.

1.2.3 - O contribuinte poderá efetuar a remessa de arquivo em substituição ao arquivo anteriormente remetido e, caso o novo arquivo seja transmitido após o prazo nacional, deverão ser observadas as regras porventura estabelecidas pela legislação de cada unidade federada.

1.2.4 -. A substituição de arquivos entregues deverá ser feita na sua íntegra, não se aceitando arquivos complementares para o mesmo período informado.

1.2.5 - A assinatura digital será verificada quanto a sua existência, prazo e validade para o contribuinte identificado na DeSTDA, no início do processo de transmissão do arquivo para os fiscos.

1.2.6 - As unidades federadas, a seu critério, poderão dispensar a assinatura digital no arquivo da DeSTDA dos contribuintes domiciliados em seu território que não possuam cadastro como substituto tributário em outra UF.

**2 - REFERÊNCIAS PARA O PREENCHIMENTO DO ARQUIVO**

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

2.2.1.1- O conteúdo do arquivo deve obedecer as regras deste manual e respeitar as normas tributárias dos estados e do Distrito Federal, aplicável aos documentos e informações fiscais de que trata a DeSTDA.

2.2.2- Formato dos campos:

a) ALFANUMÉRICO: representados por "C" - todos os caracteres das posições da Tabela ASCII, excetuados os caracteres "|" (Pipe ou Barra Vertical: caractere 124 da Tabela ASCII) e os não-imprimíveis (caracteres 00 a 31 da Tabela ASCII);

b) NUMÉRICO: representados por "N" - algarismos das posições de 48 a 57 da Tabela ASCII.

2.2.3- Regras de preenchimento dos campos com conteúdo alfanumérico (C):

Todos os campos alfanuméricos terão tamanho máximo de 255 caracteres, exceto se houver indicação distinta.

Exemplo:

| COD\_INF | C | - |
| --- | --- | --- |
| TXT | C | 65536 |

2.2.4- Regras de preenchimento dos campos com conteúdo numérico nos quais há indicação de casas decimais:

a) Deverão ser preenchidos sem os separadores de milhar, sinais ou quaisquer outros caracteres (tais como: "." "-" "%"), devendo a vírgula ser utilizada como separador decimal (Vírgula: caractere 44 da Tabela ASCII);

b) Não há limite de caracteres para os campos numéricos;

c) Observar a quantidade máxima de casas decimais que constar no respectivo campo;

d) Preencher os valores percentuais desprezando-se o símbolo (%), sem nenhuma convenção matemática.

Exemplo (valores monetários, quantidades, percentuais, etc):

$ 1.129.998,99 -> |1129998,99|

1.255,42 -> |1255,42|

234,567 -> |234,567|

10.000 -> |10000|

10.000,00 -> |10000| ou |10000,00|

17,00 % -> |17,00| ou |17|

18,50 % -> |18,5| ou |18,50|

30 -> |30|

1.123,456 Kg -> |1123,456|

0,010 litros -> |0,010|

0,00 -> |0| ou |0,00|

0 -> |0|

campo vazio -> ||

2.2.5- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa data:

Devem ser informados conforme o padrão "diamêsano" (ddmmaaaa), excluindo-se quaisquer caracteres de separação (tais como: ".", "/", "-", etc);

Exemplos (data):

01 de Janeiro de 2005 -> |01012005|

11.11.1911 -> |11111911|

21-03-1999 -> |21031999|

09/08/04 -> |09082004|

campo vazio -> ||

2.2.6- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa período:

Devem ser informados conforme o padrão "mêsano" (mmaaaa), excluindo-se quaisquer caracteres de separação (tais como: ".", "/", "-", etc);

Exemplos (período):

Janeiro de 2005 -> |012005|

11.1911 -> |111911|

03-1999 -> |031999|

08/04 -> |082004|

campo vazio -> ||

2.2.7- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa exercício:

Devem ser informados conforme o padrão "ano" (aaaa);

Exemplos (ano/exercício):

2005 -> |2005|

911 -> |1911|

99 -> |1999|

04 -> |2004|

campo vazio -> ||

2.2.8- Regras de preenchimento de campos numéricos (N) cujo conteúdo representa hora:

a) Devem ser informados conforme o padrão "horaminutosegundo" (hhmmss), formato 24 horas, excluindo-se quaisquer caracteres de separação (tais como: ".", ":", "-" " ", etc);

Exemplos (hora):

09:13:17 -> |091317|

21:13:17 -> |211317|

00:00:00 -> |000000|

00:00:01 -> |000001|

campo vazio -> ||

2.3- NÚMEROS, CARACTERES OU CÓDIGOS DE IDENTIFICAÇÃO.

2.3.1- Os campos com conteúdo numérico nos quais se faz necessário registrar números ou códigos de identificação (CNPJ, CPF, CEP, dentre outros) deverão seguir a regra de formação definida pelo respectivo órgão regulador. Estes campos deverão ser informados com todos os dígitos, inclusive os zeros (0) à esquerda. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos numéricos com tamanho definido e com “\*” (asterisco) deverão conter exatamente a quantidade de caracteres indicada.”“.

Exemplo (campos numéricos com indicação de tamanho):

| CNPJ | N | 014\* |
| --- | --- | --- |
| CPF | N | 011\* |
| COD\_MUN | N | 007\* |
| CEP | N | 008\* |

Exemplo (campos numéricos com indicação de tamanho):

CNPJ: 23.456.789/0001-10 -> |23456789000110|

CNPJ: 00.456.789/0001-10 -> |00456789000110|

CPF: 882.440.449-40 -> |88244044940|

CPF: 002.333.449-40 -> |00233344940|

campo vazio -> ||

2.3.2- Os campos com conteúdo alfanumérico nos quais se faz necessário registrar números ou códigos de identificação (IE, IM, dentre outros) deverão seguir a regra de formação definida pelo respectivo órgão regulador. Estes campos deverão ser informados com todos os dígitos, incluindo os zeros (0) à esquerda, quando exigido pelo órgão. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos que contiverem informações sobre números ou códigos de identificação com conteúdo alfanumérico devem obedecer à quantidade de caracteres estabelecida pelo respectivo órgão regulador.

Exemplo (números ou códigos de identificação com conteúdo alfanumérico):

| IE | C | - |
| --- | --- | --- |
| IM | C | - |

Exemplos (números ou códigos de identificação com conteúdo alfanumérico):

IE: 129.876.543.215-77 -> |12987654321577|

IE: 04.123.123-7 -> |041231237|

IM: 876.543.219-21 -> |00087654321921|

campo vazio -> ||

2.3.3- Os campos nos quais se faz necessário registrar algarismos ou caracteres que identifiquem ou façam parte da identificação de documento ou equipamento fiscal (SER, SUB, ECF\_FAB, etc) deverão ser informados com todos os dígitos válidos. As máscaras (caracteres especiais de formatação, tais como: ".", "/", "-", etc) não devem ser informadas.

a) Os campos que contiverem informações com algarismos ou caracteres que façam parte da identificação de documento ou equipamento fiscal devem ter o mesmo tamanho em todos os registros que se refiram a documento ou equipamento, em todos os blocos de dados e em todos os arquivos do contribuinte, conforme dispõe a legislação específica.

Exemplo (algarismos ou caracteres de identificação):

| SER | C | - |
| --- | --- | --- |
| SUB | N | - |

Exemplos (algarismos ou caracteres de identificação):

Série (C): 01 -> |01|

Série: 2 -> |2|

Série: C -> |C|

Série: U -> |U|

Série: BU -> |BU|

Série: EU -> |EU|

Série: U-2 -> |U2|

Subsérie (N): 1 -> |1|

Série/Subsérie (C)/(N): D-1 -> |D|1|

Série/Subsérie: D/ -> |D||

campo vazio -> ||

2.3.4- Os campos nos quais se faz necessário registrar algarismos ou caracteres que identifiquem ou façam parte da identificação de objeto documento (NUM\_DA, NUM\_PROC, etc), excetuados os citados no item anterior, deverão seguir a regra de formação definida pelo respectivo órgão regulador, se houver. Estes campos deverão ser informados com todos os dígitos válidos, aí incluídos os caracteres especiais de formatação (tais como: ".", "/", "-", etc).

a) Os campos que contiverem informações com algarismos ou caracteres que identifiquem um documento devem ter a exata quantidade de caracteres indicada no objeto original.

Exemplo (algarismos ou caracteres de identificação):

| NUM\_DA | C | - |
| --- | --- | --- |
| NUM\_PROC | C | - |

Exemplos (algarismos ou caracteres de identificação):

Documento de arrecadação: 98.765-43 -> |98.765-43|

Documento de arrecadação: A1B2C-34 -> |A1B2C-34|

Autenticação do documento de arrecadação -> 001-1234/02120512345 -> |001-1234/02120512345|

Número do processo: 2002/123456-78 -> |2002/123456-78|

campo vazio -> ||

2.5- BLOCOS DO ARQUIVO

Entre o registro inicial e o registro final, o arquivo digital é constituído de blocos, referindo-se cada um deles a um agrupamento de documentos e outras informações.

2.5.1 - Tabela Blocos

| Bloco | Descrição |
| --- | --- |
| 0 | Abertura, Identificação e Referências |
| G | Informações Econômico Fiscais |
| 9 | Controle e Encerramento do Arquivo Digital |

2.5.2- Observações:

a) O arquivo digital é composto por blocos de informação, cada qual com um registro de abertura, com registros de dados e com um registro de encerramento;

b) Após o Bloco 0, inicial, a ordem de apresentação dos demais blocos é a sequência constante na Tabela Blocos acima;

c) Salvo quando houver especificação em contrário, todos os blocos são obrigatórios e o respectivo registro de abertura indicará a presença ou a ausência de dados informados.

2.6- REGISTROS DOS BLOCOS

O arquivo digital pode ser composto com os registros abaixo descritos:

2.6.1- Tabela Registros e de obrigatoriedade de apresentação.

2.6.1.1 - Abertura do arquivo digital e Bloco 0

<table>
<tr><td><strong>BLOCO 0:</strong></td><td colspan="4"><strong>ABERTURA, IDENTIFICAÇÃO E REFERÊNCIAS</strong></td></tr>
<tr><td>Registros</td><td>CAMPO</td><td>Registro</td><td>nível</td><td>ocorrência</td></tr>
<tr><td>0000:</td><td>ABERTURA DO ARQUIVO DIGITAL E IDENTIFICAÇÃO DO CONTRIBUINTE</td><td>0000</td><td>0</td><td>1</td></tr>
<tr><td>0001:</td><td>ABERTURA DO BLOCO 0</td><td>0001</td><td>1</td><td>1</td></tr>
<tr><td>0002:</td><td>INSCRIÇÕES ESTADUAIS COMO CONTRIBUINTE SUBSTITUTOS EM OUTRA</td><td>0002</td><td>2</td><td>N</td></tr>
<tr><td>0005:</td><td>DADOS COMPLEMENTARES DO CONTRIBUINTE</td><td>0005</td><td>2</td><td>1</td></tr>
<tr><td>0030:</td><td>PERFIL DO CONTRIBUINTE</td><td>0030</td><td>2</td><td>1</td></tr>
<tr><td>0100:</td><td>CONTABILISTA</td><td>0100</td><td>2</td><td>1</td></tr>
<tr><td>0990:</td><td>ENCERRAMENTO DO BLOCO 0</td><td>0990</td><td>1</td><td>1</td></tr>
<tr><td><strong>BLOCO G:</strong></td><td colspan="4"><strong>INFORMAÇÕES ECONÔMICO-FISCAIS</strong></td></tr>
<tr><td>Registros</td><td>CAMPO</td><td>Registro</td><td>nível</td><td>ocorrência</td></tr>
<tr><td>G001:</td><td>ABERTURA DO BLOCO G</td><td>G001</td><td>1</td><td>1</td></tr>
<tr><td>G020:</td><td>GUIA DE INFORMAÇÕES ECONÔMICO-FISCAIS</td><td>G020</td><td>2</td><td>1/mês</td></tr>
<tr><td>G600:</td><td>TOTALIZADORES ICMS ANTECIPAÇÃO E DIFERENCIAL DE ALÍQUOTAS ENTRADAS</td><td>G600</td><td>3</td><td>1</td></tr>
<tr><td>G605:</td><td>ANTECIPAÇÃO OU DIFERENCIAL POR UF</td><td>G605</td><td>4</td><td>N/1</td></tr>
<tr><td>G610:</td><td>TOTALIZADOR DA SUBSTITUIÇÃO TRIBUTÁRIA NAS VENDAS PARA CONSUMO (OU CONSUMIDOR FINAL)</td><td>G610</td><td>3</td><td>2</td></tr>
<tr><td>G615:</td><td>ANTECIPAÇÃO POR UF DE ORIGEM (VENDA PARA CONSUMO FINAL)</td><td>G615</td><td>4</td><td>N/1</td></tr>
<tr><td>G620:</td><td>ICMS SUBSTITUIÇÃO TRIBUTÁRIA</td><td>G620</td><td>3</td><td>2</td></tr>
<tr><td>G625:</td><td>ST- SUBSTITUIÇÃO POR UF DE DESTINO</td><td>G625</td><td>4</td><td>N/1</td></tr>
<tr><td>G990:</td><td>ENCERRAMENTO DO BLOCO G</td><td>G990</td><td>1</td><td>1</td></tr>
<tr><td><strong>BLOCO 9:</strong></td><td colspan="4"><strong>CONTROLE E ENCERRAMENTO DO ARQUIVO DIGITAL</strong></td></tr>
<tr><td>Registros</td><td>CAMPO</td><td>Registro</td><td>nível</td><td>ocorrência</td></tr>
<tr><td>9001:</td><td>ABERTURA DO BLOCO 9</td><td>9001</td><td>1</td><td>1</td></tr>
<tr><td>9020:</td><td>INFORMAÇÕES DE ARQUIVOS ASSOCIADOS</td><td>9020</td><td>2</td><td>N</td></tr>
<tr><td>9030:</td><td>REGISTROS DO ARQUIVO ASSOCIADO</td><td>9030</td><td>3</td><td>N/1</td></tr>
<tr><td>9900:</td><td>REGISTROS DO ARQUIVO DIGITAL</td><td>9900</td><td>2</td><td>N</td></tr>
<tr><td>9990:</td><td>ENCERRAMENTO DO BLOCO 9</td><td>9990</td><td>1</td><td>1</td></tr>
<tr><td>9999:</td><td>ENCERRAMENTO DO ARQUIVO DIGITAL</td><td>9999</td><td>0</td><td>1</td></tr>
</table>

**APÊNDICE B** – DO LEIAUTE DO ARQUIVO

<table>
<tr><td colspan="5"><strong>BLOCO 0: ABERTURA, IDENTIFICAÇÃO E REFERÊNCIAS</strong></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 0000</strong>: ABERTURA DO ARQUIVO DIGITAL E IDENTIFICAÇÃO DO CONTRIBUINTE</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "0000"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>LFPD</td><td colspan="2">Texto fixo contendo "LFPD"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>03</td><td>DT_INI</td><td colspan="2">Data inicial das informações contidas no arquivo</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td></td><td>04</td><td>DT_FIN</td><td colspan="2">Data final das informações contidas no arquivo</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td></td><td>05</td><td>NOME_EMPR</td><td colspan="2">Nome empresarial do contribuinte</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>06</td><td>CNPJ</td><td colspan="2">CNPJ do contribuinte (vedado informar CPF)</td><td>N</td><td>14</td><td>-</td></tr>
<tr><td></td><td>07</td><td>UF</td><td colspan="2">Sigla da unidade da Federação do domicílio fiscal do contribuinte</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>08</td><td>IE</td><td colspan="2">Inscrição estadual do contribuinte</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>09</td><td>COD_MUN</td><td colspan="2">Código do município do domicílio fiscal do contribuinte, conforme a tabela IBGE</td><td>N</td><td>7</td><td>-</td></tr>
<tr><td></td><td>10</td><td>IM</td><td colspan="2">Inscrição municipal do contribuinte</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>11</td><td>VAZIO1</td><td colspan="2">Texto fixo contendo ""</td><td>C</td><td>0</td><td>-</td></tr>
<tr><td></td><td>12</td><td>SUFRAMA</td><td colspan="2">Inscrição do contribuinte na Suframa</td><td>C</td><td>9</td><td>-</td></tr>
<tr><td></td><td>13</td><td>COD_VER</td><td colspan="2">Código da versão do leiaute, de acordo com o item 3.1.1</td><td>N</td><td>4</td><td>-</td></tr>
<tr><td></td><td>14</td><td>COD_FIN</td><td colspan="2">Código da finalidade do arquivo, conforme a tabela indicada no item 3.2.1</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>15</td><td>COD_CTD</td><td colspan="2">Código do conteúdo do arquivo, conforme a tabela indicada no item 3.2.2</td><td>N</td><td>2</td><td>-</td></tr>
<tr><td></td><td>16</td><td>PAIS</td><td colspan="2">Texto fixo contendo "Brasil"</td><td>C</td><td>6</td><td>-</td></tr>
<tr><td></td><td>17</td><td>FANTASIA</td><td colspan="2">Nome de fantasia associado ao nome empresarial</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>18</td><td>NIRE</td><td colspan="2">Número de Identificação do Registro de Empresas da Junta Comercial</td><td>N</td><td>11</td><td>-</td></tr>
<tr><td></td><td>19</td><td>CPF</td><td colspan="2">CPF do contribuinte (vedado informar CNPJ)</td><td>N</td><td>11</td><td>-</td></tr>
<tr><td></td><td>20</td><td>VAZIO2</td><td colspan="2">Texto fixo contendo ""</td><td>C</td><td>0</td><td>-</td></tr>
<tr><td colspan="2">Campos: 20</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 0</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 0001</strong>: ABERTURA DO BLOCO 0</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "0001"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>IND_DAD</td><td colspan="2">Indicador de conteúdo:<br>0 - Documento com conteúdo<br>1 - Documento sem conteúdo</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 0002</strong>: INSCRIÇÕES ESTADUAIS COMO CONTRIBUINTE SUBSTITUTOS EM OUTRA UF</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "0002"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>UF</td><td colspan="2">Sigla da unidade da Federação do domicílio fiscal do contribuinte substituto</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>03</td><td>IE_ST</td><td colspan="2">Inscrição estadual do participante emitente contribuinte-substituto na unidade da Federação do destinatário substituído</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 3</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 2</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: N</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 0005</strong>: DADOS COMPLEMENTARES DO CONTRIBUINTE</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "0005"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>NOME_RESP</td><td colspan="2">Nome do responsável</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>03</td><td>COD_ASSIN</td><td colspan="2">Código de qualificação do assinante, conforme a tabela indicada no item 3.3.1</td><td>N</td><td>3</td><td>-</td></tr>
<tr><td></td><td>04</td><td>CPF_RESP</td><td colspan="2">CPF do responsável</td><td>N</td><td>11</td><td>-</td></tr>
<tr><td></td><td>05</td><td>CEP</td><td colspan="2">Código de Endereçamento Postal</td><td>C</td><td>8</td><td>-</td></tr>
<tr><td></td><td>06</td><td>END</td><td colspan="2">Endereço do imóvel</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>07</td><td>NUM</td><td colspan="2">Número do imóvel</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>08</td><td>COMPL</td><td colspan="2">Dados complementares do endereço</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>09</td><td>BAIRRO</td><td colspan="2">Bairro em que o imóvel está situado</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>10</td><td>CEP_CP</td><td colspan="2">Código de Endereçamento Postal da caixa postal</td><td>C</td><td>8</td><td>-</td></tr>
<tr><td></td><td>11</td><td>CP</td><td colspan="2">Caixa postal</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td></td><td>12</td><td>FONE</td><td colspan="2">Número do telefone</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>13</td><td>FAX</td><td colspan="2">Número do fax</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>14</td><td>EMAIL</td><td colspan="2">Endereço do correio eletrônico</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 14</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 2</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 0030</strong>: PERFIL DO CONTRIBUINTE</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="2">Campo</td><td>Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="2">LIN</td><td>Texto fixo contendo "0030"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="2">IND_ED</td><td>Indicador de entrada de dados:<br>0 - Digitação de dados<br>1 - Importação de arquivo-texto<br>2 - Adição de documentos/arquivo-texto<br>3 - Exportação de arquivo-texto</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="2">IND_ARQ</td><td>Indicador do documento contido no arquivo:<br>7- Guias de informações econômico-fiscais</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>04</td><td colspan="2">PRF_ISS</td><td>Indicador de exigibilidade da escrituração do ISS:<br>0 - Sim, no modo simplificado de escrituração do imposto<br>2 - Sim, no modo integral de escrituração do regime normal de apuração do imposto<br>9 - Não obrigado a escriturar</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>05</td><td colspan="2">PRF_ICMS</td><td>Indicador de exigibilidade da escrituração do ICMS:<br>0 - Sim, no modo simplificado de escrituração do imposto<br>1 - Sim, no modo intermediário de escrituração do regime normal de apuração do imposto<br>2 - Sim, no modo integral de escrituração do regime normal de apuração do imposto<br>9 - Não obrigado a escriturar</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>06</td><td colspan="2">PRF_RIDF</td><td>Indicador de exigibilidade do Registro de Impressão de Documentos Fiscais:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>07</td><td colspan="2">PRF_RUDF</td><td>Indicador de exigibilidade do Registro de Utilização de Documentos Fiscais:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>08</td><td colspan="2">PRF_LMC</td><td>Indicador de exigibilidade do Livro de Movimentação de Combustíveis:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>09</td><td colspan="2">PRF_RV</td><td>Indicador de exigibilidade do Registro de Veículos:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>10</td><td colspan="2">PRF_RI</td><td>Indicador de exigibilidade anual do Registro de Inventário:<br>0 - Sim<br>1- Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>11</td><td colspan="2">IND_EC</td><td>Indicador de apresentação da escrituração contábil:<br>1 - Completa registrada em arquivo digital<br>2 - Completa registrada em papel, microfilme, fichas avulsas, ou 3 - fichas/folhas contínuas<br>3 - Simplificada registrada em arquivo digital, Simplificada registrada papel, microfilme, fichas avulsas, ou fichas/folhas contínuas<br>4 - Livro Caixa registrado em arquivo digital<br>5 - Livro Caixa registrado papel, microfilme, fichas avulsas, ou fichas/folhas contínuas<br>9 - Não obrigado a escriturar</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>12</td><td colspan="2">IND_ISS</td><td>Indicador de operações sujeitas ao ISS<br>0 - Sim<br>1- Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>13</td><td colspan="2">IND_RT</td><td>Indicador de operações sujeitas à retenção tributária do ISS, na condição de contribuinte-substituído:<br>0 - Sim<br>1- Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>14</td><td colspan="2">IND_ICMS</td><td>Indicador de operações sujeitas ao ICMS:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>15</td><td colspan="2">IND_ST</td><td>Indicador de operações sujeitas à substituição tributária do ICMS, na condição de contribuinte-substituto:<br>0 - Sim<br>1- Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>16</td><td colspan="2">IND_AT</td><td>Indicador de operações sujeitas à antecipação tributária do ICMS, nas entradas:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>17</td><td colspan="2">IND_IPI</td><td>Indicador de operações sujeitas ao IPI:<br>0 - Sim<br>1- Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>18</td><td colspan="2">IND_RI</td><td>Indicador de apresentação avulsa do Registro de Inventário:<br>0 - Sim<br>1 - Não</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td colspan="2">Campos: 18</td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Nível hierárquico: 2</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Ocorrência: 1</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Observações:</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4"><strong>REGISTRO 0100</strong>: CONTABILISTA</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="2">Campo</td><td>Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="2">LIN</td><td>Texto fixo contendo "0100"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="2">NOME</td><td>Nome do contabilista/escritório de contabilidade</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="2">COD_ASSIN</td><td>Código de qualificação do assinante, conforme a tabela interna indicada no item 3.3.1</td><td>N</td><td>3</td><td>-</td></tr>
<tr><td></td><td>04</td><td colspan="2">CNPJ</td><td>CNPJ do escritório de contabilidade</td><td>N</td><td>14</td><td>-</td></tr>
<tr><td></td><td>05</td><td colspan="2">CPF</td><td>CPF do contabilista</td><td>N</td><td>11</td><td>-</td></tr>
<tr><td></td><td>06</td><td colspan="2">CRC</td><td>CRC do contabilista</td><td>C</td><td>10</td><td>-</td></tr>
<tr><td></td><td>07</td><td colspan="2">CEP</td><td>Código de Endereçamento Postal</td><td>C</td><td>8</td><td>-</td></tr>
<tr><td></td><td>08</td><td colspan="2">END</td><td>Endereço do imóvel</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>09</td><td colspan="2">NUM</td><td>Número do imóvel</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>10</td><td colspan="2">COMPL</td><td>Dados complementares do endereço</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>11</td><td colspan="2">BAIRRO</td><td>Bairro em que o imóvel está situado</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>12</td><td colspan="2">UF</td><td>Sigla da unidade da Federação do endereço do contabilista/escritório de contabilidade</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>13</td><td colspan="2">COD_MUN</td><td>Código do município, conforme a tabela externa IBGE</td><td>N</td><td>7</td><td>-</td></tr>
<tr><td></td><td>14</td><td colspan="2">CEP_CP</td><td>Código de Endereçamento Postal da caixa postal</td><td>C</td><td>8</td><td>-</td></tr>
<tr><td></td><td>15</td><td colspan="2">CP</td><td>Caixa postal</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td></td><td>16</td><td colspan="2">FONE</td><td>Número do telefone</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>17</td><td colspan="2">FAX</td><td>Número do fax</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>18</td><td colspan="2">EMAIL</td><td>Endereço do correio eletrônico</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 18</td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Nível hierárquico: 2</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Ocorrência: 1</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Observações:</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">REGISTRO 0990: ENCERRAMENTO DO BLOCO 0</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "0990"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>QTD_LIN_0</td><td colspan="2">Quantidade total de registros do Bloco 0</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><td colspan="7"><strong>BLOCO G: INFORMAÇÕES ECONÔMICO-FISCAIS</strong></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="4"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G001</strong>: ABERTURA DO BLOCO G</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="4">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="4">Texto fixo contendo "G001"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>IND_DAD</td><td colspan="4">Indicador de conteúdo:<br>0 - Documento com conteúdo<br>1 - Documento sem conteúdo</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 1</td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="4"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G020</strong>: GUIA DE INFORMAÇÕES ECONÔMICO-FISCAIS</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="2">Campo</td><td colspan="3">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="2">LIN</td><td colspan="3">Texto fixo contendo "G020"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="2">IND_GEF</td><td colspan="3">Indicador de conteúdo:<br>0 - Guia com informações de operações do ISS<br>1 - Guia com informações de operações do ICMS<br>2 - Guia com informações de operações do Simples Nacional<br>8 - Resultado do recálculo do valor adicionado em operações do ICMS<br>9 - Guia sem dados informados</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="2">DT_INI</td><td colspan="3">Data inicial a que a guia se refere</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td></td><td>04</td><td colspan="2">DT_FIN</td><td colspan="3">Data final a que a guia se refere</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td colspan="2">Campos: 4</td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Nível hierárquico: 2</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Ocorrência: 1/período</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Observações:</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="8"><strong>REGISTRO G600:</strong> TOTALIZADORES ICMS ANTECIPAÇÃO E DIFERENCIAL DE ALÍQUOTAS ENTRADAS</td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="2">Campo</td><td colspan="3">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="2">LIN</td><td colspan="3">Texto fixo contendo "G600"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="2">VL_TOT_NF</td><td colspan="3">Valor total das NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>03</td><td colspan="2">VL_TOT_AJ</td><td colspan="3">Valor total dos Ajustes</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>04</td><td colspan="2">VL_TOT_DA</td><td colspan="3">Valor total a declarar</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 4</td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Nível hierárquico: 3</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Ocorrência: 1</td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Observações:</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7">1-Campos de valor devem ser nulos ou maior que zero</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="4"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G605:</strong> ANTECIPAÇÃO OU DIFERENCIAL POR UF</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="2">Campo</td><td colspan="3">Descrição</td><td><strong>Tipo</strong></td><td><strong>Tam.</strong></td><td><strong>Dec.</strong></td></tr>
<tr><td></td><td>01</td><td colspan="2">LIN</td><td colspan="3">Texto fixo contendo "G605"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="2">IND_SIT</td><td colspan="3">Indicador de situação de diferencial de alíquota e antecipação em operações interestaduais:<br>0 - Diferencia de alíquota pelas entradas interestaduais para aquisição de ativo permanente<br>1 - Diferencial de Alíquota pelas entradas interestaduais para aquisição de mercadoria para o uso e/ou consumo<br>2 - Antecipação pelas entradas interestaduais com encerramento de fase de tributação (sem cobrança de ICMS nas operações subsequentes)<br>3 - Antecipação pelas entradas interestaduais sem encerramento de fase de tributação (com cobrança de ICMS nas operações subsequentes)</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="2">VL_TOT_ANTC_NF</td><td colspan="3">Valor total das Antecipações ou Diferencial de Alíquotas destacados nas NFs de entradas interestaduais</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>04</td><td colspan="2">VL_TOT_AJ_ANTC</td><td colspan="3">Valor total dos Ajustes das compras sujeitas a Antecipações ou Diferencial de Alíquotas nas entradas interestaduais</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>05</td><td colspan="2">VL_TOT_DA_ANTC</td><td colspan="3">Valor total a declarar de ICMS das Antecipações ou Diferencial de Alíquotas nas entradas interestaduais</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 5</td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Nível hierárquico: 4</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Ocorrência: 4</td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Observações:</td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2"></td><td colspan="3"></td><td></td><td></td><td></td></tr>
<tr><td colspan="10"><strong>REGISTRO G610:</strong> TOTALIZADOR DA SUBSTITUIÇÃO TRIBUTÁRIA NAS VENDAS PARA CONSUMO (OU CONSUMIDOR FINAL)</td></tr>
<tr><td></td><td>Nº</td><td colspan="3">Campo</td><td colspan="2">Descrição</td><td><strong>Tipo</strong></td><td><strong>Tam.</strong></td><td><strong>Dec.</strong></td></tr>
<tr><td></td><td>01</td><td colspan="3">LIN</td><td colspan="2">Texto fixo contendo "G610"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="3">VL_TOT_ST_NF</td><td colspan="2">Valor total de Substituição Tributária destacado nas NFs de vendas interestaduais para consumo ou consumidor final</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>03</td><td colspan="3">VL_TOT_AJ_ST</td><td colspan="2">Valor total dos Ajustes nas vendas interestaduais para consumo ou consumidor final</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>04</td><td colspan="3">VL_TOT_ST_DEC</td><td colspan="2">Valor total a declarar nas vendas interestaduais para consumo ou consumidor final</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 4</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Nível hierárquico: 3</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Ocorrência: 1</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7">1-Campos de valor devem ser nulos ou maior que zero</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="4"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G615:</strong> ANTECIPAÇÃO POR UF DE ORIGEM (VENDA PARA CONSUMO FINAL)</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="3">Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="3">LIN</td><td colspan="2">Texto fixo contendo "G615"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="3">UF</td><td colspan="2">Sigla da unidade da Federação de destino das operações interestaduais</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="3">VL_TOT_ST_UF_NF</td><td colspan="2">Valor total de Substituição Tributária destacado nas NFs de vendas interestaduais para consumo ou consumidor final por UF</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>04</td><td colspan="3">VL_TOT_AJ_ST_UF</td><td colspan="2">Valor total dos Ajustes na Substituição Tributária destacado nas NFs de vendas interestaduais para consumo ou consumidor final por UF</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>05</td><td colspan="3">VL_TOT_ST_UF_DEC</td><td colspan="2">Valor total a declarar de Substituição Tributária nas vendas interestaduais para consumo ou consumidor final por UF</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 5</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Nível hierárquico: 4</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Ocorrência: N/1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G620:</strong> ICMS SUBSTITUIÇÃO TRIBUTÁRIA</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="3">Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="3">LIN</td><td colspan="2">Texto fixo contendo "G620"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="3">IND_OPER</td><td colspan="2">Indicador de totalização da operações interestaduais:<br>0 - Entradas interestaduais (2ª fase)<br>1 - Saídas interestaduais</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="3">IND_EMIT</td><td colspan="2">Indicador do emitente do documento fiscal:<br>0 - Emissão própria<br>1 - Emissão por terceiros</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>04</td><td colspan="3">VL_TOT_ST_NF</td><td colspan="2">Valor total de ST destacado nas NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>05</td><td colspan="3">VL_TOT_AJ_ST</td><td colspan="2">Valor total dos Ajustes de ST destacado nas NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>06</td><td colspan="3">VL_TOT_ST_DEC</td><td colspan="2">Valor total a declarar de ST</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>07</td><td colspan="3">VL_TOT_ST_COMB</td><td colspan="2">Valor total referente a ST de combustível</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 7</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Nível hierárquico: 3</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Ocorrência: N/1</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7">1-Campos de valor devem ser nulos ou maior que zero</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="4"></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G625:</strong> ST- SUBSTITUIÇÃO POR UF DE DESTINO</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="3">Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="3">LIN</td><td colspan="2">Texto fixo contendo "G625"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="3">UF</td><td colspan="2">Sigla da unidade da Federação de origem ou de destino das operações interestaduais</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>03</td><td colspan="3">IND_TP_ST</td><td colspan="2">Indicador do tipo de valor<br>0 - ICMS ST Operações Subsequentes<br>1 - ICMS ST Operações Antecedentes<br>2 - ICMS ST Serviço de Transporte (operações concomitantes)<br>3 - ICMS ST Ref. a Combustíveis</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>04</td><td colspan="3">VL_TOT_ST_NF</td><td colspan="2">Valor ST destacado nas NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>05</td><td colspan="3">VL_TOT_AJ_ST</td><td colspan="2">Valor ST de Ajustes destacada nas NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td></td><td>06</td><td colspan="3">VL_TOT_DEC_ST</td><td colspan="2">Valor ST Declarado nas NFs</td><td>N</td><td>-</td><td>2</td></tr>
<tr><td colspan="2">Campos: 6</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Nível hierárquico: 4</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Ocorrência: N/1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="7"><strong>REGISTRO G990:</strong> ENCERRAMENTO DO BLOCO G</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td colspan="3">Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td colspan="3">LIN</td><td colspan="2">Texto fixo contendo "G990"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td colspan="3">QTD_LIN_G</td><td colspan="2">Quantidade total de registros do Bloco G</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td colspan="3"></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Nível hierárquico: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><td colspan="5"><strong>BLOCO 9: CONTROLE E ENCERRAMENTO DO ARQUIVO DIGITAL</strong></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9001:</strong> ABERTURA DO BLOCO 9</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9001"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>IND_DAD</td><td colspan="2">Indicador de conteúdo:<br>0 - Arquivo com conteúdo<br>1 - Arquivo sem conteúdo</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9020:</strong> INFORMAÇÕES DE ARQUIVOS ASSOCIADOS</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9020"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>LEIAUTE</td><td colspan="2">Texto fixo contendo "LFPD" ou "LECD"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>03</td><td>ARQ_DT_INI</td><td colspan="2">Data inicial das informações do arquivo associado</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td></td><td>04</td><td>ARQ_DT_FIN</td><td colspan="2">Data final das informações do arquivo associado</td><td>N</td><td>8</td><td>-</td></tr>
<tr><td></td><td>05</td><td>ARQ_NOME_EMPR</td><td colspan="2">Nome empresarial do contribuinte do arquivo associado</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>06</td><td>ARQ_CNPJ</td><td colspan="2">CNPJ do contribuinte do arquivo associado</td><td>N</td><td>14</td><td>-</td></tr>
<tr><td></td><td>07</td><td>ARQ_UF</td><td colspan="2">Sigla da unidade da Federação do arquivo associado</td><td>C</td><td>2</td><td>-</td></tr>
<tr><td></td><td>08</td><td>ARQ_IE</td><td colspan="2">Inscrição estadual do contribuinte do arquivo associado</td><td>C</td><td>14</td><td>-</td></tr>
<tr><td></td><td>09</td><td>ARQ_COD_MUN</td><td colspan="2">Código do município do arquivo associado</td><td>N</td><td>7</td><td>-</td></tr>
<tr><td></td><td>10</td><td>ARQ_IM</td><td colspan="2">Inscrição municipal do contribuinte do arquivo associado</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>11</td><td>VAZIO</td><td colspan="2">Texto fixo contendo ""</td><td>C</td><td>0</td><td>-</td></tr>
<tr><td></td><td>12</td><td>ARQ_SUFRAMA</td><td colspan="2">Inscrição do contribuinte na Suframa do arquivo associado</td><td>C</td><td>9</td><td>-</td></tr>
<tr><td></td><td>13</td><td>ARQ_COD_VER</td><td colspan="2">Código da versão do leiaute do arquivo associado</td><td>N</td><td>4</td><td>-</td></tr>
<tr><td></td><td>14</td><td>ARQ_COD_FIN</td><td colspan="2">Código da finalidade do arquivo associado</td><td>N</td><td>1</td><td>-</td></tr>
<tr><td></td><td>15</td><td>ARQ_COD_CTD</td><td colspan="2">Código do conteúdo do arquivo associado</td><td>N</td><td>2</td><td>-</td></tr>
<tr><td></td><td>16</td><td>ARQ_PAIS</td><td colspan="2">Texto fixo contendo "Brasil"</td><td>C</td><td>6</td><td>-</td></tr>
<tr><td></td><td>17</td><td>ARQ_CPF</td><td colspan="2">CPF do contribuinte do arquivo associado</td><td>N</td><td>11</td><td>-</td></tr>
<tr><td></td><td>18</td><td>ARQ_FANTASIA</td><td colspan="2">Nome de fantasia associado ao nome empresarial do arquivo associado</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>19</td><td>ARQ_QTD_LIN</td><td colspan="2">Quantidade total de registros do arquivo associado</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td></td><td>20</td><td>ARQ_NOME</td><td colspan="2">Nome atribuído pelo informante ao arquivo associado (com ponto separador e extensão)</td><td>C</td><td>-</td><td>-</td></tr>
<tr><td></td><td>21</td><td>ASS_HASH</td><td colspan="2">Hash do arquivo associado</td><td>C</td><td>128</td><td>-</td></tr>
<tr><td colspan="2">Campos: 21</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 2</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: N</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">1- Um registro por arquivo associado</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9030:</strong> REGISTROS DO ARQUIVO ASSOCIADO</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9030"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>ARQ_LIN_BLC</td><td colspan="2">Sigla do registro que será totalizada no próximo campo</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>03</td><td>ARQ_QTD_LIN_BLC</td><td colspan="2">Quantidade de linhas (quantidade de registros) informadas no campo anterior constante no arquivo</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 3</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 3</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: N/1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9900:</strong> REGISTROS DO ARQUIVO DIGITAL</td><td></td><td></td><td></td></tr>
<tr><td></td><td>N</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9900"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>LIN_BLC</td><td colspan="2">Sigla do registro que será totalizada no próximo campo</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>03</td><td>QTD_LIN_BLC</td><td colspan="2">Quantidade de linhas (quantidade de registros) informadas no campo anterior constante no arquivo</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 3</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 2</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: N</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9990:</strong> ENCERRAMENTO DO BLOCO 9</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9990"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>QTD_LIN_9</td><td colspan="2">Quantidade total de registros do Bloco 9</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="5"><strong>REGISTRO 9999:</strong> ENCERRAMENTO DO ARQUIVO DIGITAL</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Nº</td><td>Campo</td><td colspan="2">Descrição</td><td>Tipo</td><td>Tam.</td><td>Dec.</td></tr>
<tr><td></td><td>01</td><td>LIN</td><td colspan="2">Texto fixo contendo "9999"</td><td>C</td><td>4</td><td>-</td></tr>
<tr><td></td><td>02</td><td>QTD_LIN</td><td colspan="2">Quantidade total de registros do arquivo digital</td><td>N</td><td>-</td><td>-</td></tr>
<tr><td colspan="2">Campos: 2</td><td></td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Nível hierárquico: 0</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Ocorrência: 1</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">Observações:</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td colspan="3">1- Registro obrigatório</td><td colspan="2"></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

**APÊNDICE C** – DAS TABELAS INTERNAS

|  | **LEIAUTE FISCAL DE PROCESSAMENTO DE DADOS** |
| --- | --- |
|  | **TABELAS INTERNAS** |
| **2.5.1 -** | **Tabela Blocos** |
| **Bloco** | **Descrição** |
| **0** | Abertura, identificação e referências |
| **G** | Informações econômico-fiscais |
| **9** | Controle e encerramento do arquivo digital |
| **2.6.1 -** | **Tabela REGISTROs** |
| **REGISTRO** | **Descrição** |
| **0000** | Abertura do arquivo digital e identificação do contribuinte |
| **0001** | Abertura do Bloco 0 |
| **0002** | Inscrições estaduais como contribuinte substitutos em outra UF |
| **0005** | Dados complementares do contribuinte |
| **0030** | Perfil do contribuinte |
| **0100** | Contabilista |
| **0990** | Encerramento do Bloco 0 |
| **G001** | Abertura do Bloco G |
| **G020** | Guia de Informações Econômico-Fiscais |
| **G600** | ICMS Antecipação e Diferencial de Alíquota nas operações de entrada |
| **G605** | ICMS Antecipado ou Diferencial de Alíquota por UF emitente |
| **G610** | Totalização Substituição Tributária nas vendas para consumo final |
| **G615** | Subtotais do ICMS Antecipado nas vendas para consumo final por UF de destino |
| **G620** | Totalizadores ICMS por Substituição Tributária |
| **G625** | Subtotais do ICMS Substituição Tributária por UF de destino |
| **G990** | Encerramento do Bloco G |
| **9001** | Abertura do Bloco 9 |
| **9020** | Informações de arquivos associados |
| **9030** | Registros do arquivo associado |
| **9900** | Registros do arquivo digital |
| **9990** | Encerramento do Bloco 9 |
| **9999** | Encerramento do arquivo digital |
| **2.7.1 -** | **Tabela Campos** |
| **Item** | **Descrição** |
| **Nº** | Indica o número do campo em uma dada REGISTRO. |
| **Campo** | Indica o mnemônico do campo sugerido para banco de dados.<br>• É facultada a opção de seguir (ou não) esta indicação. |
| **Descrição** | Indica a descrição da informação requerida no campo respectivo.<br>• Deve-se atentar para as observações relativas ao preenchimento de cada campo, quando houver. |
| **Tipo** | Indica o tipo de caractere com que o campo será preenchido, de acordo com as regras gerais já descritas.<br>• N - Numérico;<br>• C - Alfanumérico. |
| **Tam** | Indica a quantidade de caracteres com que cada campo deve ser preenchido. Estas instruções devem ser seguidas rigorosamente.<br>• A indicação de um algarismo após um campo (N) representa o seu tamanho exato;<br>• A indicação "-” após um campo (N) significa que não há um número máximo de caracteres;<br>• A indicação de um algarismo após um campo (C) representa o seu tamanho exato, no caso geral;<br>• A indicação "-” em após um campo (C) representa que seu tamanho máximo é 255 caracteres, no caso geral;<br>• A indicação "65536” após um campo (C) representa que seu tamanho máximo é 65.536 caracteres, excepcionalmente. |
| **Dec** | Indica a quantidade de caracteres que devem constar como casas decimais, quando necessárias.<br>• A indicação de um algarismo representa a quantidade exata de decimais do campo (N);<br>• A indicação "-” após um campo (N) significa que não deve haver representação de casas decimais. |
| **3.1.1 -** | **Tabela Versão do Leiaute** |
| **cod** | **Versão do Leiaute** |
| **2000** | 2.0.0.0 |
| **3.2.1 -** | **Tabela Finalidade do Arquivo** |
| **cod** | **Descrição** |
| **0** | Arquivo original (O) |
| **1** | Arquivo substituto (S) |
| **3.2.2 -** | **Tabela Conteúdo do Arquivo-texto** |
| **cod** | **Descrição** |
| **30** | Resumos e informações consolidadas |
| **3.3.2 -** | **Tabela Qualificação de Assinantes** |
| **Cod\_Assin** | **Descrição** |
| **203** | Diretor |
| **204** | Conselheiro de administração |
| **205** | Administrador |
| **206** | Administrador de grupo |
| **207** | Administrador de sociedade filiada |
| **220** | Administrador judicial - pessoa física |
| **222** | Administrador judicial - pessoa jurídica/profissional responsável |
| **223** | Administrador judicial - gestor |
| **226** | Gestor judicial |
| **309** | Procurador |
| **312** | Inventariante |
| **313** | Liquidante |
| **315** | Interventor |
| **801** | Empresário |
| **900** | Contador |
| **999** | Outros |
| **4.2.3 -** | **Tabela Siglas das Unidades da Federação** |
| **UF** | **Estado** |
| **AC** | Acre |
| **AL** | Alagoas |
| **AM** | Amazonas |
| **AP** | Amapá |
| **BA** | Bahia |
| **CE** | Ceará |
| **DF** | Distrito Federal |
| **ES** | Espírito Santo |
| **GO** | Goiás |
| **MA** | Maranhão |
| **MG** | Minas Gerais |
| **MS** | Mato Grosso do Sul |
| **MT** | Mato Grosso |
| **PA** | Pará |
| **PB** | Paraíba |
| **PE** | Pernambuco |
| **PI** | Piauí |
| **PR** | Paraná |
| **RJ** | Rio de Janeiro |
| **RN** | Rio Grande do Norte |
| **RO** | Rondônia |
| **RR** | Roraima |
| **RS** | Rio Grande do Sul |
| **SC** | Santa Catarina |
| **SE** | Sergipe |
| **SP** | São Paulo |
| **TO** | Tocantins |
| **EX** | Exterior |

RETIFICAÇÃO

Publicado no DOU de 09.12.15

No art. 1º do Ato COTEPE/ICMS 47/15, de 4 de dezembro de 2015, publicado no DOU de 7 de dezembro de 2015, seção 1, páginas 18 a 24,

**onde se lê:** “Ajuste Sinief n. xx, de xx, dezembro de 2015.”,

**leia-se:** “Ajuste SINIEF 12/15, de 4 de dezembro de 2015.”.

MANUEL DOS ANJOS MARQUES TEIXEIRA
