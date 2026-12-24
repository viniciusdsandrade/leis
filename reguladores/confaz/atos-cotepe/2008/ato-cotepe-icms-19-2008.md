---
titulo: "Ato COTEPE/ICMS nº 19, de 23 de junho de 2008"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "19"
data: 2008-06-23
ementa: "Altera o Anexo Único ao Ato COTEPE/ICMS 09/08, que instituiu o Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, a que se refere a cláusula primeira do Convênio ICMS 143/06, de 15 de dezembro de 2006."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 25.06.08."
data_publicacao: "2008-06-25"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2008/ac019_08"
sha256_html_fonte: "117c57a415cf7f4ff8bfbe8de4317bb64058daf35569dd832a42a3768e3afd75"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 19, de 23 de junho de 2008

ATO COTEPE/ICMS Nº 19, DE 23 DE JUNHO DE 2008

· Publicado no DOU de 25.06.08.

Altera o Anexo Único ao Ato COTEPE/ICMS 09/08, que instituiu o Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, a que se refere a cláusula primeira do Convênio ICMS 143/06, de 15 de dezembro de 2006.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 133ª reunião ordinária, realizada nos dias 17 e 18 de junho de 2008, resolveu

**Art. 1°** Alterar os dispositivos, adiante indicados, do Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, anexo único ao Ato COTEPE/ICMS 09/08 , de 18 de abril de 2008, que passam a vigorar com a seguinte redação:

I - a alínea “a”, do item 2.3.1:

a) Os campos numéricos com tamanho definido e com “\*” (asterisco) deverão conter exatamente a quantidade de caracteres indicada.”“.

Exemplo (campos numéricos com indicação de tamanho):

| CNPJ | N | 014\* |
| --- | --- | --- |
| CPF | N | 011\* |
| COD\_MUN | N | 007\* |
| CEP | N | 008\* |

Exemplo (campos numéricos com indicação de tamanho):

CNPJ: 23.456.789/0001-10 è |23456789000110|

CNPJ: 00.456.789/0001-10 è |00456789000110|

CPF: 882.440.449-40 è |88244044940|

CPF: 002.333.449-40 è |00233344940|

campo vazio è ||

II - a tabela 2.6.1.2 - Bloco C, excluindo a obrigatoriedade de apresentação dos Registros C165, C177 e C179, nas operações de entradas;

III - o item 4.5.1- Tabela de Códigos da Classe de Enquadramento do IPI - Tabela publicada pela RFB.

IV - o item 4.5.2- Tabela de Código de Selo de Controle - Tabela publicada pela RFB.

V - os campos Observações dos registros C197 passam a ser:

Observações:

1- Os dados que gerarem crédito ou débito de ICMS (ou seja, aqueles que não são simplesmente informativos) serão somados na apuração assim como os registros C190.

2- Campo 4 - COD\_ITEM só deverá ser informado se o ajuste/benefício for relacionado ao produto.

VI - o tipo de conteúdo do campo 02 - COD\_INF\_ADIC do registro E115 - INFORMAÇÕES ADICIONAIS DA APURAÇÃO - VALORES DECLARATÓRIOS.

| 02 | COD\_INF\_ADIC | Código da informação adicional conforme tabela a ser definida pelas SEFAZ, conforme tabela definida no item 5.2. | C | - | - |
| --- | --- | --- | --- | --- | --- |

VII - o tipo de conteúdo do campo 08 - CHC\_EMB do registro 1100 - REGISTRO DE INFORMAÇÕES SOBRE EXPORTAÇÃO

| 08 | CHC\_EMB | Nº do conhecimento de embarque | C | 016 | - |
| --- | --- | --- | --- | --- | --- |

VIII - a descrição do campo 11 - TP\_CHC do registro 1100 - REGISTRO DE INFORMAÇÕES SOBRE EXPORTAÇÃO, para inserir a tabela correspondente ao tipo de conhecimento de transporte:

| 11 | TP\_CHC | Informação do tipo de conhecimento de transporte :<br>01 - AWB;<br>02 - MAWB;<br>03 - HAWB;<br>04 - COMAT;<br>06 - R. EXPRESSAS;<br>07 - ETIQ. REXPRESSAS;<br>08 - HR. EXPRESSAS;<br>09 - AV7;<br>10 - BL;<br>11 - MBL;<br>12 - HBL;<br>13 - CRT;<br>14 - DSIC;<br>16 - COMAT BL;<br>17 - RWB;<br>18 - HRWB;<br>19 - TIF/DTA;<br>20 - CP2;<br>91 - NÂO IATA;<br>92 - MNAO IATA;<br>93 - HNAO IATA;<br>99 - OUTROS. | N | 002\* | - |
| --- | --- | --- | --- | --- | --- |

IX - o tamanho do campo 02 - CL\_ENQ do registro C178 - OPERAÇÕES COM PRODUTOS SUJEITOS A TRIBUTAÇÀO DE IPI POR UNIDADE OU QUANTIDADE DE PRODUTO para tamanho máximo de 005;

X - o título do registro D100, D130, D160, D161 e D190 para incluir o documento Conhecimento de Transporte de Cargas Avulso (Código 8B) no Apêndice C e na tabela indicada no item 2.6.1.3 - Bloco D;

XI - o campo TAM (tamanho) do item 2.7.1- Tabela Campos, que passa a vigorar com a seguinte descrição:

Indica a quantidade de caracteres com que cada campo deve ser preenchido.

§ A indicação de um algarismo após um campo (N) representa o seu tamanho máximo;

§ A indicação "-" após um campo (N) significa que não há um número máximo de caracteres;

§ A indicação de um algarismo após um campo (C) representa o seu tamanho máximo, no caso geral;

§ A indicação "-" após um campo (C) representa que seu tamanho máximo é 255 caracteres, no caso geral;

§ A indicação "65536" após um campo (C) representa que seu tamanho máximo é 65.536 caracteres, excepcionalmente.

§ O caractere “\*” (asterisco) no tamanho de campo indica que o campo deverá ser preenchido exatamente com o número de caracteres informado.

XII - o item 3.1.1:

3.1.1- Tabela Versão do Leiaute

| Código | Versão | leiaute instituído por | Obrigatoriedade (Início) |
| --- | --- | --- | --- |
| 001 | 100 | Ato Cotepe | 01/01/2008 |
| 002 | 101 | Ato Cotepe | 01/01/2009 |

XIII - a descrição do campo 03 - CNPJ do registro C175 - Operações com Veículos Novos para “CNPJ da Concessionária”, com a exclusão do termo “nos casos de vendas diretas”;

XIV - O tamanho dos campos 08 e 09 do registro 0005 - Dados Complementares da Entidade:

| 08 | FONE | Número do telefone (DDD+FONE). | C | 10\* | - |
| --- | --- | --- | --- | --- | --- |
| 09 | FAX | Número do fax. | C | 10\* | - |

XV - O tamanho dos campos 11 e 12 do registro 0100 - Dados do Contabilista:

| 11 | FONE | Número do telefone (DDD+FONE). | C | 10\* | - |
| --- | --- | --- | --- | --- | --- |
| 12 | FAX | Número do fax. | C | 10\* | - |

XVI - O tamanho dos campos 07 - SER e 08 - NUM\_DOC do registro C100:

| 07 | SER | Série do documento fiscal | N | 003 | - |
| --- | --- | --- | --- | --- | --- |
| 08 | NUM\_DOC | Número do documento fiscal | N | 009 | - |

XVII - O número de decimais do campo 07 - VL\_ITEM do registro C510: ITENS DO DOCUMENTO NOTA FISCAL/CONTA ENERGIA ELÉTRICA (CÓDIGO 06) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28)

| 07 | VL\_ITEM | Valor do item | N | - | 02 |
| --- | --- | --- | --- | --- | --- |

XVIII - O nome e descrição do campo 08 dos registros C700 e D695 para “NOM\_MEST” e “Nome do arquivo Mestre de Documento Fiscal”, respectivamente;

XIX - O número de ocorrências para o registro C700 - Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas ao Convênio ICMS 115/03) para “V - vários por arquivo”;

XX - O termo “preponderante” para “conforme tabela indicada no item 4.2.2” do campo CFOP, dos registros C610, D300 e D610.

XXI - O tamanho do campo NUM\_DOC para tamanho igual a “9” nos registros C113, C500, D160 e D180, D500, E113, E240, 1105, 1110 e 1500;

XXII - O tamanho do campo NUM\_DOC\_CANC do registro C601 para tamanho igual a 9;

XXIII - O tamanho dos campos NRO\_ORD\_INI e NRO\_ORD\_FIN dos registros C700 e D695 para tamanho igual a “9”;

XXIV - O tamanho do campo COD\_INF\_ADIC do registro E115 para “8\*”;

XXV - a obrigatoriedade de apresentação para os contribuintes enquadrados no perfil A, os registros C300, C310, C320 e C321 para operações de venda.

XXVI - o nome e a descrição do campo 09 dos registros E250 e H010, que passam a ser TXT\_COMPL e as descrições “Descrição complementar das obrigações a recolher” e “Descrição complementar.”

XXVII - decorrente das alterações e inclusões a tabela 2.6.1.2 - Bloco C passa a vigorar com a seguinte redação:

2.6.1.2 - Bloco C

<table>
<tr><td colspan="5" rowspan="2"></td><td rowspan="2"></td><td colspan="4">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entradas</td><td>Saídas</td><td>Entradas</td><td>Saídas</td></tr>
<tr><td>C</td><td>Abertura do Bloco C</td><td>C001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>C</td><td>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e Nota Fiscal Eletrônica (código 55)</td><td>C100</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</td><td>C110</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Processo referenciado</td><td>C111</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento de Arrecadação Referenciado</td><td>C112</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento Fiscal Referenciado</td><td>C113</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Cupom Fiscal Referenciado</td><td>C114</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Local da Coleta e Entrega (código 01, 1B e 04)</td><td>C115</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações de Importação (código 01)</td><td>C120</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - ISSQN, IRRF e Previdência Social</td><td>C130</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Fatura (código 01)</td><td>C140</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Vencimento da Fatura (código 01)</td><td>C141</td><td>4</td><td>1:N</td><td></td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td></tr>
<tr><td>C</td><td>Complemento de Documento - Volumes Transportados (código 01 e 04) Exceto Combustíveis</td><td>C160</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações com combustíveis (código 01,55)</td><td>C165</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55)</td><td>C170</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento de Item - Armazenamento de Combustíveis (código 01,55)</td><td>C171</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com ISSQN (código 01)</td><td>C172</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Medicamentos (código 01,55)</td><td>C173</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Armas de Fogo (código 01)</td><td>C174</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Veículos Novos (código 01,55)</td><td>C175</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item -Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55)</td><td>C176</td><td>4</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Selo de Controle IPI (código 01)</td><td>C177</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Tributação de IPI por Unidade ou Quantidade de produto</td><td>C178</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Informações Complementares ST (código 01)</td><td>C179</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento (código 01, 1B, 04 e 55)</td><td>C190</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento do Registro Analítico - Observações do Lançamento Fiscal (código 01, 1B e 55)</td><td>C195</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Outras Obrigações Tributárias, Ajustes e Informações provenientes de Documento Fiscal</td><td>C197</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Documento - Resumo Diário das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C300</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Documentos Cancelados de Nota Fiscal de Venda a Consumidor (código 02)</td><td>C310</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C320</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C300 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Itens dos Resumos Diários dos Documentos (código 02)</td><td>C321</td><td>4</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C320 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Nota Fiscal de venda a consumidor (código 02)</td><td>C350</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do documento (código 02)</td><td>C370</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C390</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Equipamento ECF (código 02 e 2D)</td><td>C400</td><td>2</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Redução Z (código 02 e 2D)</td><td>C405</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>PIS e COFINS Totalizados no Dia (código 02 e 2D)</td><td>C410</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro dos Totalizadores Parciais da Redução Z (código 02 e 2D)</td><td>C420</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>Resumo de itens do movimento diário (código 02 e 2D)</td><td>C425</td><td>5</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(se existir C420 e não existir C495 e COD_TOT_PAR(C420)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td></tr>
<tr><td>C</td><td>Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C460</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400 e não existir C495)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C470</td><td>5</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C460)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do movimento diário (código 02 e 2D)</td><td>C490</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td rowspan="2">C</td><td rowspan="2">Resumo Mensal de Itens do ECF por Estabelecimento (código 02 e 2D e 2E)</td><td rowspan="2">C495</td><td rowspan="2">2</td><td rowspan="2">V</td><td rowspan="2"></td><td rowspan="2">N</td><td>O(Se informante for BA( UF(0000)=BA) e não for informado C460</td><td>N</td><td>O(Se informante for BA( UF(0000)=BA) e não existir C425)</td></tr>
<tr><td>N - demais UF´s</td><td></td><td>N - demais UF´s</td></tr>
<tr><td>C</td><td>Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Consumo Fornecimento de Gás (Código 28)</td><td>C500</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C510</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C500)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C590</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>N</td></tr>
<tr><td>C</td><td>Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C600</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Documentos cancelados - Consolidação diária de notas fiscais/conta de energia elétrica (Código 06), nota fiscal/conta de fornecimento de água (código 29) e nota fiscal/conta de fornecimento de gás (código 28)</td><td>C601</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Itens do Documento Consolidado - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C610</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)</td><td>C690</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td></tr>
<tr><td>C</td><td>Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas ao Convênio ICMS 115/03)</td><td>C700</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única</td><td>C790</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C700)</td><td>N</td><td>O(Se existir C700)</td></tr>
<tr><td>C</td><td>Registro de Informações de ICMS ST por UF</td><td>C791</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Encerramento do Bloco C</td><td>C990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**Art. 2º** Ficam acrescentados, ao Ato COTEPE/ICMS 09/08:

I - campo 04 do registro E115 - INFORMAÇÕES ADICIONAIS DA APURAÇÃO - VALORES DECLARATÓRIOS:

| 04 | DESCR\_COMPL\_AJ | Descrição complementar do ajuste | C | - | - |
| --- | --- | --- | --- | --- | --- |

II - na tabela 2.6.1.2 - Bloco C, os registros C350 - Nota Fiscal de venda a consumidor (código 02), C370 - Itens do documento (código 02) e C390 - Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02);

III - leiautes dos registros C350, C370 e C390 como seguem:

**REGISTRO C350:** NOTA FISCAL DE VENDA A CONSUMIDOR (CÓDIGO 02)

<table>
<tr><td>Nº</td><td>Campo</td><td>Descrição</td><td>Tipo</td><td>Tam</td><td>Dec</td><td></td></tr>
<tr><td>01</td><td>REG</td><td>Texto fixo contendo "C350"</td><td>C</td><td>004</td><td>-</td><td></td></tr>
<tr><td>02</td><td>SER</td><td>Série do documento fiscal</td><td>N</td><td>002</td><td>-</td><td></td></tr>
<tr><td>03</td><td>SUB_SER</td><td>Subsérie do documento fiscal</td><td>C</td><td>-</td><td>-</td><td></td></tr>
<tr><td>04</td><td>NUM_DOC</td><td>Número do documento fiscal</td><td>C</td><td>-</td><td>-</td><td></td></tr>
<tr><td>05</td><td>DT_DOC</td><td>Data da emissão do documento fiscal</td><td>N</td><td>008</td><td>-</td><td></td></tr>
<tr><td rowspan="2">06</td><td rowspan="2">CNPJ_CPF</td><td rowspan="2">CNPJ ou CPF do destinatário</td><td rowspan="2">N</td><td rowspan="2">014</td><td rowspan="2">-</td><td></td></tr>
<tr><td></td></tr>
<tr><td>07</td><td>VL_MERC</td><td>Valor das mercadorias constantes no documento fiscal</td><td>N</td><td>-</td><td>02</td><td></td></tr>
<tr><td>08</td><td>VL_DOC</td><td>Valor total do documento fiscal</td><td>N</td><td>-</td><td>02</td><td></td></tr>
<tr><td>09</td><td>VL_DESC</td><td>Valor total do desconto</td><td>N</td><td>-</td><td>02</td><td></td></tr>
<tr><td>10</td><td>VL_PIS</td><td>Valor total do PIS</td><td>N</td><td>-</td><td>02</td><td></td></tr>
<tr><td>11</td><td>VL_COFINS</td><td>Valor total da COFINS</td><td>N</td><td>-</td><td>02</td><td></td></tr>
<tr><td>12</td><td>COD_CTA</td><td>Código da conta analítica contábil debitada/creditada</td><td>C</td><td>-</td><td>-</td><td></td></tr>
</table>

Observações:

Nível hierárquico - 2

Ocorrência - 1:N

**REGISTRO C370:** ITENS DO DOCUMENTO (CÓDIGO 02)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C370" | C | 4 | - |
| 02 | NUM\_ITEM | Número seqüencial do item no documento fiscal | N | - | - |
| 03 | COD\_ITEM | Código do Item (campo 02 do registro 0200) | C | - | - |
| 04 | QTD | Quantidade do item | N | - | 3 |
| 05 | UNID | Unidade do item (campo 02 do registro 0190) | C | - | - |
| 06 | VL\_ITEM | Valor total do item | N | - | 2 |
| 07 | VL\_DESC | Valor total do desconto no item | N | - | 2 |

Observações:

Nível hierárquico - 3

Ocorrência - 1:N

**REGISTRO C390** - REGISTRO ANALÍTICO DAS NOTAS FISCAIS DE VENDA A CONSUMIDOR (CÓDIGO 02)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C390" | C | 004 | - |
| 02 | CST\_ICMS | Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1 | N | 003\* | - |
| 03 | CFOP | Código Fiscal de Operação e Prestação | N | 004\* | - |
| 04 | ALIQ\_ICMS | Alíquota do ICMS | N | 005 | 02 |
| 05 | VL\_OPR | Valor total acumulado das operações correspondentes à combinação de CST\_ICMS, CFOP e alíquota do ICMS, incluídas as despesas acessórias e acréscimos. | N | - | 02 |
| 06 | VL\_BC\_ICMS | Valor acumulado da base de cálculo do ICMS, referente à combinação de CST\_ICMS, CFOP, e alíquota do ICMS. | N | - | 02 |
| 07 | VL\_ICMS | Valor acumulado do ICMS, referente à combinação de CST\_ICMS, CFOP e alíquota do ICMS. | N | - | 02 |
| 08 | VL\_RED\_BC | Valor não tributado em função da redução da base de cálculo do ICMS, referente à combinação de CST\_ICMS, CFOP, e alíquota do ICMS. | N | - | 02 |
| 09 | COD\_OBS | Código da observação do lançamento fiscal (campo 02 do Registro 0460) | C | - | - |

Observações:

Nível hierárquico - 3

Ocorrência - 1:N

IV - os registros 1500 - Nota fiscal/Conta de energia elétrica (código 06) - Operações Interestaduais e 1510 - Itens do documento Nota fiscal/Conta de energia elétrica (código 06) na tabela 2.6.1.6:

2.6.1.6 - Bloco 1

| Bloco | Descrição | Registro | Nível | Ocorrência | Obrigatoriedade do registro (Todos contribuintes) |
| --- | --- | --- | --- | --- | --- |
| 1 | Abertura do Bloco 1 | 1001 | 1 | 1 | O |
| 1 | Registro de Informações sobre Exportação | 1100 | 2 | 1:N | OC |
| 1 | Documentos Fiscais de Exportação | 1105 | 3 | 1:N | OC |
| 1 | Operações de Exportação Indireta - Produtos não Industrializados pelo Estabelecimento Emitente | 1110 | 4 | 1:N | OC |
| 1 | Controle de Créditos Fiscais - ICMS | 1200 | 2 | 1:N | OC |
| 1 | Utilização de Créditos Fiscais - ICMS | 1210 | 3 | 1:N | OC |
| 1 | Movimentação de Combustíveis | 1300 | 2 | 1:N | OC |
| 1 | Volume das Vendas | 1310 | 3 | 1:N | OC |
| 1 | Conciliação de Estoques | 1320 | 3 | 1:N | OC |
| 1 | Informação sobre Valor Agregado | 1400 | 2 | 1:N | OC |
| 1 | Nota fiscal/Conta de energia elétrica (código 06) - Operações Interestaduais | 1500 | 2 | 1:N | OC |
| 1 | Itens do documento Nota fiscal/Conta de energia elétrica (código 06) | 1510 | 3 | 1:N | OC |
| 1 | Encerramento do Bloco 1 | 1990 | 1 | 1 | O |

V - leiautes dos registros 1500 - Nota fiscal/Conta de energia elétrica (código 06) - Operações Interestaduais e 1510 - Itens do documento Nota fiscal/Conta de energia elétrica (código 06), do Apêndice B :

**REGISTRO 1500:** NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06) - OPERAÇÕES INTERESTADUAIS.

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1500" | C | 004 | - |
| 02 | IND\_OPER | Indicador do tipo de operação:<br>1- Saída | C | 001\* | - |
| 03 | IND\_EMIT | Indicador do emitente do documento fiscal:<br>0- Emissão própria; | C | 001\* | - |
| 04 | COD\_PART | Código do participante (campo 02 do Registro 0150):<br>- do adquirente, no caso das saídas. | C | - | - |
| 05 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 06 | COD\_SIT | Código da situação do documento fiscal, conforme a Tabela 4.1.2 | N | 002\* | - |
| 07 | SER | Série do documento fiscal | C | - | - |
| 08 | SUB | Subsérie do documento fiscal | N | - | - |
| 09 | COD\_CONS | Código de classe de consumo de energia elétrica, conforme a Tabela 4.4.5 ou Código da classe de consumo de gás canalizado conforme Tabela 4.4.3. | N | 002\* | - |
| 10 | NUM\_DOC | Número do documento fiscal | N | - | - |
| 11 | DT\_DOC | Data da emissão do documento fiscal | N | 008\* | - |
| 12 | DT\_E\_S | Data da entrada ou da saída | N | 008\* | - |
| 13 | VL\_DOC | Valor total do documento fiscal | N | - | 02 |
| 14 | VL\_DESC | Valor total do desconto | N | - | 02 |
| 15 | VL\_FORN | Valor total fornecido/consumido | N | - | 02 |
| 16 | VL\_SERV\_NT | Valor total dos serviços não-tributados pelo ICMS | N | - | 02 |
| 17 | VL\_TERC | Valor total cobrado em nome de terceiros | N | - | 02 |
| 18 | VL\_DA | Valor total de despesas acessórias indicadas no documento fiscal | N | - | 02 |
| 19 | VL\_BC\_ICMS | Valor acumulado da base de cálculo do ICMS | N | - | 02 |
| 20 | VL\_ICMS | Valor acumulado do ICMS | N | - | 02 |
| 21 | VL\_BC\_ICMS\_ST | Valor acumulado da base de cálculo do ICMS substituição tributária | N | - | 02 |
| 22 | VL\_ICMS\_ST | Valor acumulado do ICMS retido por substituição tributária | N | - | 02 |
| 23 | COD\_INF | Código da informação complementar do documento fiscal (campo 02 do Registro 0450) | C | - | - |
| 24 | VL\_PIS | Valor do PIS | N | - | 02 |
| 25 | VL\_COFINS | Valor da COFINS | N | - | 02 |

Observações:

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**REGISTRO 1510** : ITENS DO DOCUMENTO NOTA FISCAL/CONTA ENERGIA ELÉTRICA (CÓDIGO 06)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1510" | C | 004 | - |
| 02 | NUM\_ITEM | Número seqüencial do item no documento fiscal | N | - | - |
| 03 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | - | - |
| 04 | COD\_CLASS | Código de classificação do item de energia elétrica, conforme a Tabela 4.4.1 | N | 004\* | - |
| 05 | QTD | Quantidade do item | N | - | 03 |
| 06 | UNID | Unidade do item (Campo 02 do registro 0190) | C | - | - |
| 07 | VL\_ITEM | Valor do item | N | - | 02 |
| 08 | VL\_DESC | Valor total do desconto | N | - | 02 |
| 09 | CST\_ICMS | Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1 | N | 003\* | - |
| 10 | CFOP | Código Fiscal de Operação e Prestação | N | 004\* | - |
| 11 | VL\_BC\_ICMS | Valor da base de cálculo do ICMS | N | - | 02 |
| 12 | ALIQ\_ICMS | Alíquota do ICMS | N | - | 02 |
| 13 | VL\_ICMS | Valor do ICMS creditado/debitado | N | - | 02 |
| 14 | VL\_BC\_ICMS\_ST | Valor da base de cálculo referente à substituição tributária | N | - | 02 |
| 15 | ALIQ\_ST | Alíquota do ICMS da substituição tributária na unidade da federação de destino | N | - | 02 |
| 16 | VL\_ICMS\_ST | Valor do ICMS referente à substituição tributária | N | - | 02 |
| 17 | IND\_REC | Indicador do tipo de receita:<br>0- Receita própria;<br>1- Receita de terceiros | C | 001\* | - |
| 18 | COD\_PART | Código do participante receptor da receita, terceiro da operação (campo 02 do Registro 0150) | C |  |  |
| 19 | VL\_PIS | Valor do PIS | N | - | 02 |
| 20 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 21 | COD\_CTA | Código da conta analítica contábil debitada/creditada | C | - | - |

Observações:

Nível hierárquico - 3

Ocorrência - 1:N

VI - os campos CPF\_CNPJ e NOM\_ADQ ao registro C460 - DOCUMENTO FISCAL EMITIDO POR ECF (CÓDIGO 02 E 2D) que passa a ter o leiaute abaixo:

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C460" | C | 004 | - |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 03 | COD\_SIT | Código da situação do documento fiscal, conforme a Tabela 4.1.2 | N | 002\* | - |
| 04 | NUM\_DOC | Número do documento fiscal (COO) | N | - | - |
| 05 | DT\_DOC | Data da emissão do documento fiscal | N | 008\* | - |
| 06 | VL\_DOC | Valor total do documento fiscal | N | - | 02 |
| 07 | VL\_PIS | Valor do PIS | N | - | 02 |
| 08 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 09 | CPF\_CNPJ | CPF ou CNPJ do adquirente | N | 014 | - |
| 10 | NOM\_ADQ | Nom e do adquirente | C | - | - |

VII - o campo CRED\_UTIL no registro 1200 - CONTROLE DE CRÉDITOS FISCAIS - ICMS, conforme leiaute abaixo:

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1200" | C | 004 | - |
| 02 | COD\_AJ\_APUR | Código de ajuste, conforme informado na Tabela indicada no item 5.1.1. | C | 008\* | - |
| 03 | SLD\_CRED | Saldo de créditos fiscais de períodos anteriores | N | - | 02 |
| 04 | CRÉD\_APR | Total de crédito apropriado no mês | N | - | 02 |
| 05 | CRED\_RECEB | Total de créditos recebidos por transferência | N | - | 02 |
| 06 | CRED\_UTIL | Total de créditos utilizados no período | N | - | 02 |
| 07 | SLD\_CRED\_FIM | Saldo de crédito fiscal acumulado a transportar para o período seguinte | N | - | 02 |

VIII - o campo UF\_ID com a descrição “Sigla da UF da placa do veículo” tipo caractere e tamanho 002, ao final de cada um dos leiautes dos registros C160 (campo 07), C165 (campo 13), D120 (campo 08), D130 (campo 14) e D170 (campo 14).

**Art. 3º** Ficam excluídos, os dispositivos adiante indicados, do Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, anexo único ao Ato COTEPE/ICMS 09/08, de 18 de abril de 2008:

I - as tabelas constantes do item 4.5.1- Tabela de Códigos da Classe de Enquadramento do IPI e 4.5.2- Tabela de Código de Selo de Controle do Ato COTEPE/ICMS XX/08;

II - os registros C150 - Complemento do Documento - Dados Adicionais (Código 01), C520 - Complemento do Documento - Dados Adicionais (Código 06), C620 - Complemento do Documento - Dados Adicionais (Código 06), D520 - Complemento do Documento - Dados Adicionais (códigos 21 e 22) e D620 - Complemento do Documento - Dados Adicionais (códigos 21 e 22), constantes do item 2.6.1.2 - Bloco C do apêndice A;

III - os leiautes dos registros C150 - Complemento do Documento - Dados Adicionais (Código 01), C520 - Complemento do Documento - Dados Adicionais (Código 06), C620 - Complemento do Documento - Dados Adicionais (Código 06), D520 - Complemento do Documento - Dados Adicionais (códigos 21 e 22) e D620 - Complemento do Documento - Dados Adicionais (códigos 21 e 22), constantes do apêndice B;

IV - os documentos de código 07 e 27 dos registros D160 e D161 e da tabela 2.6.1.3 que passa a ser:

| D | Carga Transportada (código 08, 8B, 09, 10, 11 e 26) | D160 | 3 | 1:N | N | O (Se modelo diferente de “07” ou “27” e não existir CFOP (D190) = 5359 ou 6359) | N | O (Se modelo diferente de “07” ou “27” e não existir CFOP (D190) = 5359 ou 6359) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | Local de Coleta e Entrega (código08, 8B, 09, 10, 11 e 26) | D161 | 4 | 1:1 | N | OC | N | N |

**Art. 4º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de junho de 2008 para o artigo 1º e para os demais artigos a partir de 1º de janeiro de 2009.

MANUEL DOS ANJOS MARQUES TEIXEIRA
