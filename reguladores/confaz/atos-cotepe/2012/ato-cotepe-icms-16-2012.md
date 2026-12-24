---
titulo: "Ato COTEPE/ICMS nº 16, de 10 de abril de 2012"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "16"
data: 2012-04-10
ementa: "Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 11.04.12"
data_publicacao: "2012-04-11"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2012/ac016_12"
sha256_html_fonte: "03203dc9e33d003d4bc3dc4a51165f51b007b9b4372bf045882b3dc37f4e0acf"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 16, de 10 de abril de 2012

ATO COTEPE/ICMS 16, DE 10 DE ABRIL DE 2012

· Publicado no DOU de 11.04.12

**Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09.**

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 172ª reunião extraordinária, realizada no dia 9 de abril de 2012, em Brasília, aprovou as seguintes alterações do Ato COTEPE/ICMS nº 09/08 de 18 de abril de 2008.

**Art. 1º** Alterar o parágrafo único do art. 1º do Ato Cotepe/ICMS 09/08 , inserido pelo Ato Cotepe/ICMS 46/10, que passa a vigorar com a seguinte redação:

“Parágrafo único. Deverão ser observadas as orientações do Guia Prático da Escrituração Fiscal Digital – versão 2.0.8, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a seqüência “bb0f81466e32a483c174fea38c745ef1”, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5”.

**Art. 2º** Alterar o Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE ICMS nº 09/08, que passa a vigorar com a seguinte redação:

I. item 5.1- AJUSTES DOS SALDOS DA APURAÇÃO DO ICMS do Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE/ICMS nº 09/08 , que passa a vigorar com a seguinte redação:

**“5.1- AJUSTES DOS SALDOS DA APURAÇÃO DO ICMS**

5.1.1- Tabela de Códigos de Ajustes da Apuração do ICMS - Tabela de códigos de ajustes da apuração que será disponibilizada pelas administrações tributárias, conforme regras abaixo especificadas:

Regras de formação do Código de Ajuste da Apuração do ICMS:

O Código do Ajuste da Apuração (Oito caracteres) identificará a unidade da federação criadora do código, a identificação do campo a ser ajustado na apuração do ICMS e código da descrição da ocorrência, e obedecerá a seguinte estrutura:

Os dois primeiros caracteres (UF) referem-se à unidade da federação do estabelecimento;

O caractere seguinte refere-se à apuração própria, da apuração da substituição tributária, onde:

0 - ICMS e

1 - ICMS ST.

O quarto caractere refere-se à UTILIZAÇÃO e identificará o campo a ser ajustado:

0 - Outros débitos;

1 - Estorno de créditos;

2 - Outros créditos;

3 - Estorno de débitos;

4 - Deduções do imposto apurado;

5 - Débito especial;

9 – Controle do ICMS extra-apuração.

Os quatro caracteres seguintes, SEQÜÊNCIA, iniciando-se por 0001 deverá ser referente a identificação do tipo de ajuste deixando sempre um código genérico para a possibilidade de outras ocorrências não previstas.

| UF | Apuração | Utilização | Seqüência |
| --- | --- | --- | --- |
| AC | 0 | 0 - Outros Débitos | 0001 |
| AC | 1 | 1 - Estorno de crédito | 0001 |
| AC | 0 | 2 - Outros créditos | 0001 (motivo a) |
| AC | 0 | 2 - Outros créditos | 0002 (motivo b) apuração da Substituição Tributária |
| AC | 1 | 2 - Outros créditos | 0001 (motivo c) |
| AC | 1 | 3 - Estorno de débito | 0001 |
| AC | 0 | 4 - Deduções | 0001 |
| MG | 0 | 5 - Débito especial | 0001 |
| GO | 0 | 9 – Controle do ICMS extra-apuração | 0001 |

Ex.: Código SC110001 - Código criado pelo estado de Santa Catarina e refere-se a apuração da Substituição Tributária, Estorno de créditos, e descrição de ajuste 0001.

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

XX149999 - Deduções do imposto apurado na apuração ICMS ST para a UF XX;

XX059999 - Débito especial de ICMS para a UF XX;

XX159999 - Débito especial de ICMS ST para a UF XX;

XX999999 - Controle do ICMS extra-apuração para a UF XX.

O código em que o 4º caractere for igual a 9 (nove) deverá ser informado exclusivamente no registro 1200”.

II. item 5.3 – Tabela de Ajustes e Informações de Valores Provenientes de documento fiscal, do Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE/ICMS nº 09/08 , que passa a vigorar com a seguinte redação:

**“5.3 - TABELA DE AJUSTES E INFORMAÇÕES DE VALORES PROVENIENTES DE DOCUMENTO FISCAL**

Tabela a ser disponibilizada pelas administrações tributárias, conforme regras de formação abaixo:

<table>
<tr><td colspan="14">CÓDIGO DE OCORRÊNCIA DE AJUSTE DE ICMS</td></tr>
<tr><td colspan="12">Itens Padrões a Todos os Estados</td><td colspan="2">Item Variável</td></tr>
<tr><td>UF</td><td colspan="3">Reflexo na Apuração ICMS</td><td colspan="2">Tipo de Apuração</td><td colspan="2">Responsabilidade</td><td colspan="2">Influência no Recolhimento</td><td colspan="2">Origem da Tributação</td><td colspan="2">Ajuste de ICMS Ex.</td></tr>
<tr><td>Cód.</td><td colspan="2">Cód.</td><td>Descrição</td><td>Cód.</td><td>Descrição</td><td>Cód.</td><td>Descrição</td><td>Cód.</td><td>Descrição</td><td>Cód.</td><td>Descrição</td><td>Cód.</td><td>Descrição</td></tr>
<tr><td></td><td colspan="2">0</td><td>C - Crédito por Entrada</td><td>0</td><td>Operação Própria</td><td>0</td><td>Própria</td><td>0</td><td>A apurar</td><td>0</td><td>Mercadoria</td><td>000</td><td>Operação Normal</td></tr>
<tr><td></td><td colspan="2">1</td><td>C - Outros Créditos</td><td>1</td><td>Operação por ST</td><td>1</td><td>Solidária</td><td>1</td><td>Recolhimento espontâneo</td><td>1</td><td>Transporte</td><td>001</td><td>Dif. de Alíquota</td></tr>
<tr><td></td><td colspan="2">2</td><td>C - Estorno de Débito</td><td>2</td><td>Outras Apurações</td><td>9</td><td>Informativo</td><td>2</td><td>Recolhimento por autuação</td><td>2</td><td>Comunicação</td><td>002</td><td>Transf. de Crédito</td></tr>
<tr><td></td><td colspan="2">3</td><td>D - Débito por Saída</td><td>3</td><td>Apuração 1 - Bloco 1900</td><td></td><td></td><td>8</td><td>Incentivo fiscal</td><td>3</td><td>Energia Elétrica</td><td>003</td><td>Compensação de Saldo</td></tr>
<tr><td></td><td colspan="2">4</td><td>D - Outros Débitos</td><td>4</td><td>Apuração 2 - Bloco 1900</td><td></td><td></td><td>9</td><td>Informativo</td><td>9</td><td>Outras</td><td>004</td><td>Antecipação Tributária</td></tr>
<tr><td></td><td colspan="2">5</td><td>D - Estorno de Crédito</td><td>5</td><td>Apuração 3 - Bloco 1900</td><td></td><td></td><td></td><td></td><td></td><td></td><td>005</td><td>ST - Dif. de Alíquota</td></tr>
<tr><td></td><td colspan="2">6</td><td>Dedução</td><td>9</td><td>Informativo</td><td></td><td></td><td></td><td></td><td></td><td></td><td>006</td><td>Reembolso Comercial</td></tr>
<tr><td></td><td colspan="2">7</td><td>Débitos especiais</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>007</td><td>Desconto pelo ICMS</td></tr>
<tr><td></td><td colspan="2">9</td><td>Informativo</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>008</td><td>Ativo Permanente</td></tr>
<tr><td></td><td colspan="2"></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>009</td><td>Crédito Presumido</td></tr>
<tr><td></td><td colspan="2"></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>999</td><td>Outros Ajustes</td></tr>
<tr><td colspan="12">Estrutura do Código: AABCDEFGGG</td><td></td><td></td></tr>
<tr><td colspan="2">AA</td><td colspan="10">identifica a unidade da federação;</td><td></td><td></td></tr>
<tr><td colspan="2">B</td><td colspan="12">informa se há reflexo na apuração de ICMS; ou se há reflexo após a apuração; ou se não tem nenhum reflexo - informativo;</td></tr>
<tr><td colspan="2">C</td><td colspan="12">informa o tipo de apuração de ICMS ou se é informativo;</td></tr>
<tr><td colspan="2">D</td><td colspan="12">informa a responsabilidade - própria ou solidária ou se é informativo;</td></tr>
<tr><td colspan="2">E</td><td colspan="12">informa se o ICMS foi recolhido antecipadamente ou se ainda será recolhido ou se é informativo;</td></tr>
<tr><td colspan="2">F</td><td colspan="12">informa a origem da tributação.</td></tr>
<tr><td colspan="2">GGG</td><td colspan="12">Informa a descrição do motivo do Ajuste</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

III. O registro C176 - Complemento de Item -Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55) nas operações de entradas;

IV. Item 2.6.1.2 - Bloco C da tabela Registros dos Blocos para:

<table>
<tr><td colspan="5" rowspan="2"></td><td rowspan="2"></td><td colspan="6">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td><td colspan="2">Perfil C</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td></tr>
<tr><td>C</td><td>Abertura do Bloco C</td><td>C001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>0</td></tr>
<tr><td>C</td><td>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e Nota Fiscal Eletrônica (código 55)</td><td>C100</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Operações com ICMS ST recolhido para UF diversa do destinatário do documento fiscal (Código 55)</td><td>C105</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</td><td>C110</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Processo referenciado</td><td>C111</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento de Arrecadação Referenciado</td><td>C112</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento Fiscal Referenciado</td><td>C113</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Cupom Fiscal Referenciado</td><td>C114</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Local de coleta e/ou entrega (CÓDIGOS 01, 1B e 04)</td><td>C115</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Cupom Fiscal Eletrônico - CF-e referenciado</td><td>C116</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações de Importação (código 01)</td><td>C120</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - ISSQN, IRRF e Previdência Social</td><td>C130</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Fatura (código 01)</td><td>C140</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Vencimento da Fatura (código 01)</td><td>C141</td><td>4</td><td>1:N</td><td></td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Volumes Transportados (código 01 e 04) Exceto Combustíveis</td><td>C160</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações com combustíveis (código 01)</td><td>C165</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55)</td><td>C170</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Armazenamento de Combustíveis (código 01,55)</td><td>C171</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com ISSQN (código 01)</td><td>C172</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Medicamentos (código 01,55)</td><td>C173</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Armas de Fogo (código 01)</td><td>C174</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Veículos Novos (código 01,55)</td><td>C175</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item -Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55)</td><td>C176</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Selo de Controle IPI (código 01)</td><td>C177</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Tributação de IPI por Unidade ou Quantidade de produto</td><td>C178</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Informações Complementares ST (código 01)</td><td>C179</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento (código 01, 1B, 04 e 55)</td><td>C190</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento do Registro Analítico - Observações do Lançamento Fiscal (código 01, 1B e 55)</td><td>C195</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Outras Obrigações Tributárias, Ajustes e Informações provenientes de Documento Fiscal</td><td>C197</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Documento - Resumo Diário das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C300</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Documentos Cancelados de Nota Fiscal de Venda a Consumidor (código 02)</td><td>C310</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C320</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C300 e VL_DOC(C300) &gt; 0)</td><td>N</td><td>O(Se existir C300 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Itens dos Resumos Diários dos Documentos (código 02)</td><td>C321</td><td>4</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C320 e VL_DOC(C300) &gt; 0)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Nota Fiscal de venda a consumidor (código 02)</td><td>C350</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do documento (código 02)</td><td>C370</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C390</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Equipamento ECF (código 02 e 2D)</td><td>C400</td><td>2</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Redução Z (código 02 e 2D)</td><td>C405</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>PIS e COFINS Totalizados no Dia (código 02 e 2D)</td><td>C410</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro dos Totalizadores Parciais da Redução Z (código 02 e 2D)</td><td>C420</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>Resumo de itens do movimento diário (código 02 e 2D)</td><td>C425</td><td>5</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(se existir C420 e não existir C495 e COD_TOT_PAR(C420)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C460</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400 e não existir C495)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C470</td><td>5</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C460)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do movimento diário (código 02 e 2D)</td><td>C490</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td rowspan="2">C</td><td rowspan="2">Resumo Mensal de Itens do ECF por Estabelecimento (código 02 e 2D e 2E)</td><td rowspan="2">C495</td><td rowspan="2">2</td><td rowspan="2">V</td><td rowspan="2"></td><td rowspan="2">N</td><td>O(Se informante for BA( UF(0000)=BA) e não for informado C460</td><td>N</td><td>O(Se informante for BA( UF(0000)=BA) e não existir C425)</td><td>N</td><td>N</td></tr>
<tr><td>N - demais UF´s</td><td></td><td>N - demais UF´s</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Consumo Fornecimento de Gás (Código 28)</td><td>C500</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C510</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C500)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C590</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>N</td><td>O(Se existir C500)</td><td>N</td></tr>
<tr><td>C</td><td>Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C600</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Documentos cancelados - Consolidação diária de notas fiscais/conta de energia elétrica (Código 06), nota fiscal/conta de fornecimento de água (código 29) e nota fiscal/conta de fornecimento de gás (código 28)</td><td>C601</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento Consolidado - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C610</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)</td><td>C690</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas à entrega do arquivo previsto no Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)</td><td>C700</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única</td><td>C790</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C700)</td><td>N</td><td>O(Se existir C700)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro de Informações de ICMS ST por UF</td><td>C791</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Cupom Fiscal Eletrônico - CF-e (Código 59)</td><td>C800</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do CF-e (Código 59)</td><td>C850</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Identificação do equipamento SAT-CF-e (Código 59)</td><td>C860</td><td>2</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Resumo diário de CF-e (Código 59) por equipamento SAT-CF-e</td><td>C890</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>O(Se existir C850)</td></tr>
<tr><td>C</td><td>Encerramento do Bloco C</td><td>C990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

V. Item 2.6.1.3 - Bloco D da tabela Registros dos Blocos para:

<table>
<tr><td colspan="6" rowspan="2"></td><td colspan="6">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td><td colspan="2">Perfil C</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td></tr>
<tr><td>D</td><td>Abertura do Bloco D</td><td>D001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>D</td><td>Nota Fiscal de Serviço de Transporte (código 07) e Conhecimentos de Transporte Rodoviário de Cargas (código 08), Conhecimento de Transporte de Cargas Avulso (Código 8B), Aquaviário de Cargas (código 09), Aéreo (código 10), Ferroviário de Cargas (código 11) e Multimodal de Cargas (código 26) e Nota Fiscal de Transporte Ferroviário de Cargas(código 27) e Conhecimento de Transporte Eletrônico - CT-e (código 57).</td><td>D100</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do documento - Nota Fiscal de Serviços de Transporte (código 07)</td><td>D110</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento da Nota Fiscal de Serviços de Transporte (código 07)</td><td>D120</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Rodoviário de Cargas (código 08) e Conhecimento de Transporte de Cargas Avulso (Código 8B)</td><td>D130</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aquaviário de Cargas (código 09)</td><td>D140</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aéreo de Cargas (código 10)</td><td>D150</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Carga Transportada (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)</td><td>D160</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O ( Se modelo diferente de “ 07 ” e não existir CFOP (D190) = 5359 ou 6359)</td><td>N</td><td>O ( Se modelo diferente de “ 07 ” e não existir CFOP (D190) = 5359 ou 6359)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Local de Coleta e Entrega (códigos 08, 8B, 09, 10, 11 e 26)</td><td>D161</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Identificação dos documentos fiscais (código 08,8B, 09,10,11,26 e 27)</td><td>D162</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Multimodal de Cargas (código 26)</td><td>D170</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Modais (código 26)</td><td>D180</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D190</td><td>3</td><td>1:N</td><td></td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td></tr>
<tr><td>D</td><td>Observações do lançamento (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D195</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Outras obrigações tributárias, ajustes e informações de valores provenientes do documento fiscal.</td><td>D197</td><td>5</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Registro Analítico dos bilhetes consolidados de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D300</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos cancelados dos Bilhetes de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D301</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Complemento dos Bilhetes (código 13, código 14, código 15 e código 16)</td><td>D310</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D300)</td><td>N</td><td>O (Se existir D300)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Equipamento ECF (Códigos 2E, 13, 14, 15 e 16)</td><td>D350</td><td>2</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D355</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>PIS E COFINS totalizados no dia (Códigos 2E, 13, 14, 15 e 16)</td><td>D360</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro dos Totalizadores Parciais da Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D365</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Complemento dos documentos informados (Códigos 13, 14, 15, 16 E 2E)</td><td>D370</td><td>5</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350 e COD_TOT_PAR(D365)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro analítico do movimento diário (Códigos 13, 14, 15, 16 E 2E)</td><td>D390</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Resumo do Movimento Diário (código 18)</td><td>D400</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D410</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>N</td><td>N</td><td>O (Se existir D400)</td></tr>
<tr><td>D</td><td>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D411</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D420</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D400)</td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D500</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do Documento - Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D510</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D500)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Terminal Faturado</td><td>D530</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico do Documento (códigos 21 e 22)</td><td>D590</td><td>3</td><td>1:N</td><td></td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>N</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D600</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Itens do Documento Consolidado (códigos 21 e 22)</td><td>D610</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O (Se existir D600)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D690</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir D600)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D695</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D696</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D695)</td><td>N</td><td>O(Se existir D695)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro de informações de outras UFs, relativamente aos serviços “ não-medidos ” de televisão por assinatura via satélite</td><td>D697</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Encerramento do Bloco D</td><td>D990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**Art. 3º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, exceto para o art. 2° que passa a vigorar a partir de 01 de janeiro de 2013.

MANUEL DOS ANJOS MARQUES TEIXEIRA
