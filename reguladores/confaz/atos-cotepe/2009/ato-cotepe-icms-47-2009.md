---
titulo: "Ato COTEPE/ICMS nº 47, de 27 de novembro de 2009"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "47"
data: 2009-11-27
ementa: "Altera o Anexo Único ao Ato COTEPE/ICMS 09 de 18 de abril de 2008, que instituiu o Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, a que se refere a cláusula quinta do Ajuste SINIEF 02/09, de 03 de abril de 2009."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 04.12.09."
data_publicacao: "2009-12-04"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2009/ac047_09"
sha256_html_fonte: "3c29b3558a8cad4ae8c3cf4e81ee9da4fa56486efc285d6d262aa3126432a20d"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 47, de 27 de novembro de 2009

ATO COTEPE/ICMS Nº 47, DE 27 DE NOVEMBRO DE 2009

· Publicado no DOU de 04.12.09.

Altera o Anexo Único ao Ato COTEPE/ICMS 09 de 18 de abril de 2008, que instituiu o Manual de Orientação do Leiaute da Escrituração Fiscal Digital - EFD, a que se refere a cláusula quinta do Ajuste SINIEF 02/09, de 03 de abril de 2009.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 139° reunião ordinária, realizada nos dias 24 a 27 de novembro de 2009, em Brasília, DF, resolveu

**Art. 1º** Ficam acrescentados ao Anexo Único do Ato COTEPE/ICMS 09/08 de 18 de abril 2008:

I - o Registro C105 - OPERAÇÕES COM ICMS ST RECOLHIDO PARA UF DIVERSA DO DESTINATÁRIO DO DOCUMENTO FISCAL (CÓDIGO 55).

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C105" | C | 004 | - |
| 02 | OPER | Indicador do tipo de operação:<br>0 - Combustíveis e Lubrificantes;<br>1 - leasing de veículos ou faturamento direto. | N | 001\* | - |
| 03 | UF | Sigla da UF de destino do ICMS\_ST | C | 002\* | - |

Observações:

Nível hierárquico - 3

II - o campo 10 - MES\_REF ao REGISTRO E116: OBRIGAÇÕES DO ICMS A RECOLHER - OPERAÇÕES PRÓPRIAS

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "E116" | C | 004 | - |
| 02 | COD\_OR | Código da obrigação a recolher, conforme a Tabela 5.4 | C | 003\* | - |
| 03 | VL\_OR | Valor da obrigação a recolher | N | - | 02 |
| 04 | DT\_VCTO | Data de vencimento da obrigação | N | 008\* | - |
| 05 | COD\_REC | Código de receita referente à obrigação, próprio da unidade da federação, conforme legislação estadual, | C | - | - |
| 06 | NUM\_PROC | Número do processo ou auto de infração ao qual a obrigação está vinculada, se houver. | C | 015 | - |
| 07 | IND\_PROC | Indicador da origem do processo:<br>0- Sefaz;<br>1- Justiça Federal;<br>2- Justiça Estadual;<br>9- Outros | C | 001\* | - |
| 08 | PROC | Descrição resumida do processo que embasou o lançamento | C | - | - |
| 09 | TXT\_COMPL | Descrição complementar das obrigações a recolher. | C | - | - |
| 10 | MES\_REF | Informe o mês de referência no formato “mmaaaa” | N | 006\* | - |

Nível hierárquico - 4

Ocorrência - 1:N

III - o campo 10 - MES\_REF ao REGISTRO E250: OBRIGAÇÕES DO ICMS A RECOLHER - SUBSTITUIÇÃO TRIBUTÁRIA

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "E250" | C | 004 | - |
| 02 | COD\_OR | Código da obrigação a recolher, conforme a Tabela 5.4 | C | 003\* | - |
| 03 | VL\_OR | Valor da obrigação ICMS ST a recolher | N | - | 02 |
| 04 | DT\_VCTO | Data de vencimento da obrigação | N | 008\* | - |
| 05 | COD\_REC | Código de receita referente à obrigação, próprio da unidade da federação do contribuinte substituído. | C | - | - |
| 06 | NUM\_PROC | Número do processo ou auto de infração ao qual a obrigação está vinculada, se houver | C | 015 | - |
| 07 | IND\_PROC | Indicador da origem do processo:<br>0- Sefaz;<br>1- Justiça Federal;<br>2- Justiça Estadual;<br>9- Outros | C | 001\* | - |
| 08 | PROC | Descrição resumida do processo que embasou o lançamento | C | - | - |
| 09 | TXT\_COMPL | Descrição complementar das obrigações a recolher | C | - | - |
| 10 | MES\_REF | Informe o mês de referência no formato “mmaaaa” | N | 006\* | - |

Nível hierárquico - 4

Ocorrência - 1:N

Ocorrência - 1:1

IV - na tabela 2.6.1.2 - Bloco C o registro C105 - Operações com ICMS ST recolhido para UF diversa do destinatário do documento fiscal (Código 55), passando a vigorar com a seguinte redação:

<table>
<tr><td></td><td colspan="9">Obrigatoriedade do registro</td></tr>
<tr><td></td><td>Perfil A</td><td colspan="8">Perfil B</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td>Entradas</td><td>Saídas</td><td>Entradas</td><td colspan="2">Saídas</td></tr>
<tr><td>C</td><td>Abertura do Bloco C</td><td>C001</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td colspan="2">O</td></tr>
<tr><td>C</td><td>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e Nota Fiscal Eletrônica (código 55)</td><td>C100</td><td>2</td><td>V</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Operações com ICMS ST recolhido para UF diversa do destinatário do documento fiscal (Código 55)</td><td>C105</td><td>3</td><td>1:1</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</td><td>C110</td><td>3</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Processo referenciado</td><td>C111</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento de Arrecadação Referenciado</td><td>C112</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento Fiscal Referenciado</td><td>C113</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Cupom Fiscal Referenciado</td><td>C114</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Local de coleta e/ou entrega (CÓDIGOS 01, 1B e 04)</td><td>C115</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações de Importação (código 01)</td><td>C120</td><td>3</td><td>1:N</td><td>OC</td><td>N</td><td>OC</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Complemento de Documento - ISSQN, IRRF e Previdência Social</td><td>C130</td><td>3</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Fatura (código 01)</td><td>C140</td><td>3</td><td>1:1</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Vencimento da Fatura (código 01)</td><td>C141</td><td>4</td><td>1:N</td><td>O( Se existir C140)</td><td>O( Se existir C140)</td><td>O( Se existir C140)</td><td colspan="2">O( Se existir C140)</td></tr>
<tr><td>C</td><td>Complemento de Documento - Volumes Transportados (código 01 e 04) Exceto Combustíveis</td><td>C160</td><td>3</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações com combustíveis (código 01,55)</td><td>C165</td><td>3</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55)</td><td>C170</td><td>3</td><td>1:N</td><td>O( Se existir C100)</td><td>O( Se existir C100)</td><td>O( Se existir C100)</td><td colspan="2">O( Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento de Item - Armazenamento de Combustíveis (código 01,55)</td><td>C171</td><td>4</td><td>1:N</td><td>OC</td><td>N</td><td>OC</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com ISSQN (código 01)</td><td>C172</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Medicamentos (código 01,55)</td><td>C173</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Armas de Fogo (código 01)</td><td>C174</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Veículos Novos (código 01,55)</td><td>C175</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item -Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55)</td><td>C176</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Selo de Controle IPI (código 01)</td><td>C177</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Produtos Sujeitos a Tributação de IPI por Unidade ou Quantidade de produto</td><td>C178</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Informações Complementares ST (código 01)</td><td>C179</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento (código 01, 1B, 04 e 55)</td><td>C190</td><td>3</td><td>1:N</td><td>O( Se existir C100)</td><td>O( Se existir C100)</td><td>O( Se existir C100)</td><td colspan="2">O( Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento do Registro Analítico - Observações do Lançamento Fiscal (código 01, 1B e 55)</td><td>C195</td><td>3</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Outras Obrigações Tributárias, Ajustes e Informações provenientes de Documento Fiscal</td><td>C197</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Documento - Resumo Diário das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C300</td><td>2</td><td>V</td><td>N</td><td>N</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Documentos Cancelados de Nota Fiscal de Venda a Consumidor (código 02)</td><td>C310</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C320</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">O(Se existir C300 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Itens dos Resumos Diários dos Documentos (código 02)</td><td>C321</td><td>4</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">O(Se existir C320 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Nota Fiscal de venda a consumidor (código 02)</td><td>C350</td><td>2</td><td>V</td><td>N</td><td>OC</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Itens do documento (código 02)</td><td>C370</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir C350)</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C390</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir C350)</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Equipamento ECF (código 02 e 2D)</td><td>C400</td><td>2</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Redução Z (código 02 e 2D)</td><td>C405</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td colspan="2">O(Se existir C400)</td></tr>
<tr><td>C</td><td>PIS e COFINS Totalizados no Dia (código 02 e 2D)</td><td>C410</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Registro dos Totalizadores Parciais da Redução Z (código 02 e 2D)</td><td>C420</td><td>4</td><td>1:N</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td colspan="2">O(Se existir C400)</td></tr>
<tr><td>C</td><td>Resumo de itens do movimento diário (código 02 e 2D)</td><td>C425</td><td>5</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">O(se existir C420 e não existir C495 e COD_TOT_PAR(C420)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td></tr>
<tr><td>C</td><td>Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C460</td><td>4</td><td>1:N</td><td>N</td><td>O(Se existir C400 e não existir C495)</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Itens do Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C470</td><td>5</td><td>1:N</td><td>N</td><td>O(Se existir C460)</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Registro Analítico do movimento diário (código 02 e 2D)</td><td>C490</td><td>4</td><td>1:N</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td colspan="2">O(Se existir C400)</td></tr>
<tr><td>C</td><td>Resumo Mensal de Itens do ECF por Estabelecimento (código 02 e 2D e 2E)</td><td>C495</td><td>2</td><td>V</td><td>N</td><td>O(Se informante for BA( UF(0000)=BA) e não for informado C460</td><td>N</td><td colspan="2">O(Se informante for BA(UF(0000)=BA) e não existir C425)</td></tr>
<tr><td>C</td><td>Nota Fiscal/Conta de Energia Elétrica (código 06) Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Consumo Fornecimento de Gás (Código 28)</td><td>C500</td><td>2</td><td>V</td><td>OC</td><td>OC</td><td>OC</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Itens do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C510</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir C500)</td><td>N</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C590</td><td>3</td><td>1:N</td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td colspan="2">N</td></tr>
<tr><td>C</td><td>Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C600</td><td>2</td><td>V</td><td>N</td><td>N</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Documentos cancelados - Consolidação diária de notas fiscais/conta de energia elétrica (Código 06), nota fiscal/conta de fornecimento de água (código 29) e nota fiscal/conta de fornecimento de gás (código 28)</td><td>C601</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Itens do Documento Consolidado - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C610</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">O(Se existir C600)</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)</td><td>C690</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td colspan="2">O(Se existir C600)</td></tr>
<tr><td>C</td><td>Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas ao Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)</td><td>C700</td><td>2</td><td>V</td><td>N</td><td>OC</td><td>N</td><td colspan="2">OC</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única</td><td>C790</td><td>3</td><td>1:N</td><td>N</td><td>O( Se existir C700)</td><td>N</td><td>O( Se existir C700)</td><td></td></tr>
<tr><td>C</td><td>Registro de Informações de ICMS ST por UF</td><td>C791</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td><td></td></tr>
<tr><td>C</td><td>Encerramento do Bloco C</td><td>C990</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td>O</td><td></td></tr>
</table>

**Art. 2º** Retificar e republicar a tabela constante no item 2.6.1.3 e os registros 0300, 0305, 0500, 0600, C500, C600, D161, 1500, 1700, G125, G130, G140, 1100 e 1800, constantes do Anexo Único do Ato COTEPE/ICMS 09/08, com redação dada pelo Ato COTEPE/ICMS 38/09, de 10 de setembro de 2009, que passam a vigorar com a seguinte redação:

I - tabela 2.6.1.3 - Bloco D, registro D100 e D190, o documento CONHECIMENTO DE TRANSPORTE ELETRÔNICO - CT-e (código 57), passando a vigorar com a seguinte redação:

<table>
<tr><td colspan="5" rowspan="2"></td><td colspan="4">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td>Entradas</td><td>Saídas</td><td>Entradas</td><td>Saídas</td></tr>
<tr><td>D</td><td>Abertura do Bloco D</td><td>D001</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>D</td><td>Nota Fiscal de Serviço de Transporte (código 07) e Conhecimentos de Transporte Rodoviário de Cargas (código 08), Conhecimento de Transporte de Cargas Avulso (Código 8B), Aquaviário de Cargas (código 09), Aéreo (código 10), Ferroviário de Cargas (código 11) e Multimodal de Cargas (código 26) e Nota Fiscal de Transporte Ferroviário de Cargas(código 27) e Conhecimento de Transporte Eletrônico - CT-e (código 57).</td><td>D100</td><td>2</td><td>V</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do documento - Nota Fiscal de Serviços de Transporte (código 07)</td><td>D110</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Complemento da Nota Fiscal de Serviços de Transporte (código 07)</td><td>D120</td><td>4</td><td>1:N</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Rodoviário de Cargas (código 08) e Conhecimento de Transporte de Cargas Avulso (Código 8B)</td><td>D130</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aquaviário de Cargas (código 09)</td><td>D140</td><td>3</td><td>1:1</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aéreo de Cargas (código 10)</td><td>D150</td><td>3</td><td>1:1</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Carga Transportada (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)</td><td>D160</td><td>3</td><td>1:N</td><td>N</td><td>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</td><td>N</td><td>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</td></tr>
<tr><td>D</td><td>Local de Coleta e Entrega (códigos 08, 8B, 09, 10, 11 e 26)</td><td>D161</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Identificação dos documentos fiscais (código 08,8B, 09,10,11,26 e 27)</td><td>D162</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Multimodal de Cargas (código 26)</td><td>D170</td><td>3</td><td>1:1</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td></tr>
<tr><td>D</td><td>Modais (código 26)</td><td>D180</td><td>3</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D190</td><td>3</td><td>1:N</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td><td>O( Se existir D100)</td></tr>
<tr><td>D</td><td>Registro Analítico dos bilhetes consolidados de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D300</td><td>2</td><td>V</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos cancelados dos Bilhetes de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D301</td><td>3</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Complemento dos Bilhetes (código 13, código 14, código 15 e código 16)</td><td>D310</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D300)</td><td>N</td><td>O (Se existir D300)</td></tr>
<tr><td>D</td><td>Equipamento ECF (Códigos 2E, 13, 14, 15 e 16)</td><td>D350</td><td>2</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D355</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>PIS E COFINS totalizados no dia (Códigos 2E, 13, 14, 15 e 16)</td><td>D360</td><td>4</td><td>1:1</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Registro dos Totalizadores Parciais da Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D365</td><td>4</td><td>1:N</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Complemento dos documentos informados (Códigos 13, 14, 15, 16 E 2E)</td><td>D370</td><td>5</td><td>1:N</td><td>N</td><td>O(Se existir D350 e COD_TOT_PAR(D365)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro analítico do movimento diário (Códigos 13, 14, 15, 16 E 2E)</td><td>D390</td><td>4</td><td>1:N</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Resumo do Movimento Diário (código 18)</td><td>D400</td><td>2</td><td>V</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D410</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D411</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D420</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir D400)</td><td>N</td><td>O (Se existir D400)</td></tr>
<tr><td>D</td><td>Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D500</td><td>2</td><td>V</td><td>OC</td><td>OC</td><td>OC</td><td>N</td></tr>
<tr><td>D</td><td>Itens do Documento - Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D510</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D500)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Terminal Faturado</td><td>D530</td><td>3</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico do Documento (códigos 21 e 22)</td><td>D590</td><td>3</td><td>1:N</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>N</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D600</td><td>2</td><td>V</td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do Documento Consolidado (códigos 21 e 22)</td><td>D610</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td>O (Se existir D600)</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D690</td><td>3</td><td>1:N</td><td>N</td><td>N</td><td>N</td><td>O(Se existir D600)</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D695</td><td>2</td><td>V</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D696</td><td>3</td><td>1:N</td><td>N</td><td>O(Se existir D695)</td><td>N</td><td>O(Se existir D695)</td></tr>
<tr><td>D</td><td>Registro de Informações de ICMS ST POR UF</td><td>D697</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Encerramento do Bloco D</td><td>D990</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**II.** 3.1.1- Tabela Versão do Leiaute

| Código | Versão | leiaute instituído por | Obrigatoriedade (Início) |
| --- | --- | --- | --- |
| 001 | 100 | Ato COTEPE | 01/01/2008 |
| 002 | 101 | Ato COTEPE | 01/01/2009 |
| 003 | 102 | Ato COTEPE | 01/01/2010 |
| 004 | 103 | Ato COTEPE | 01/07/2010 |

**III. REGISTRO 0300: CADASTRO DE BENS OU COMPONENTES DO ATIVO IMOBILIZADO**

| Nº | Campo | Descrição | tipo | tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "0300" | C | 004\* | - |
| 02 | COD\_IND\_BEM | Código individualizado do bem ou componente adotado no controle patrimonial do estabelecimento informante | C | 060 | - |
| 03 | IDENT\_MERC | Identificação do tipo de mercadoria:<br>1 = bem;<br>2 = componente. | C | 001\* | - |
| 04 | DESCR\_ITEM | Descrição do bem ou componente (modelo, marca e outras características necessárias a sua individualização) | C | 060 | - |
| 05 | COD\_PRNC | Código de cadastro do bem principal nos casos em que o bem ou componente ( campo 02) esteja vinculado a um bem principal. | C | 060 | - |
| 06 | COD\_CTA | Código da conta analítica de contabilização do bem ou componente (campo 06 do Registro 0500) | C | 060 | - |
| 07 | NR\_PARC | Número total de parcelas a serem apropriadas, segundo a legislação de cada unidade federada | N | 003 | - |

Nível hierárquico - 2

Ocorrência - Vários (por arquivo)

Observações:

Campo 03 - IDENT\_MERC :

a) bem: uma mercadoria será considerada “bem” quando possua todas as condições necessárias para ser utilizado nas atividades operacionais do estabelecimento. Incluem-se no conceito de bem:

a.1) o bem construído no estabelecimento do contribuinte;

a.2) a parte de um bem móvel principal que possua todas as condições necessárias para ser utilizado nas atividades operacionais do estabelecimento, tendo em vista que essa parte possui vida útil diferenciada;

a.3) a parte de um bem principal móvel que será utilizada exclusivamente como sobressalente, desde que a parte a ser substituída tenha sido imobilizada individualmente;

a.4) a parte de um bem principal móvel, que será agregada a este, desde que essa parte melhore as condições e amplie a vida útil econômica originalmente estimada para o referido bem;

a.5) a utilização de uma mercadoria originada do Estoque do Ativo Circulante, tendo em vista que normalmente é destinada à revenda ou ao consumo na produção ou ao uso ou ao consumo, mas que será agregada ao imobilizado.

b) componente: uma mercadoria será considerada “componente” quando fizer parte de um bem móvel que estiver sendo construído no estabelecimento do contribuinte.

IV. REGISTRO 0305 - INFORMAÇÃO SOBRE A UTILIZAÇÃO DO BEM

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "0305" | C | 004\* | - |
| 02 | COD\_CTA\_DEPR | Código da conta analítica de contabilização da depreciação acumulada do bem (campo 06 do Registro 0500) | C | 060 | - |
| 03 | DT\_DEPR\_INI | Data de início de depreciação do bem | N | 008\* | - |
| 04 | COD\_CCUS | Código do centro de custo onde está localizado o bem (campo 03 do Registro 0600) | C | 060 | - |
| 05 | VIDA\_UTIL | Vida útil estimada do bem, em número de meses | N | - | - |

Nível hierárquico - 3

Ocorrência - 1:1

V. REGISTRO 0500: PLANO DE CONTAS CONTÁBEIS

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo “0500” | C | 004\* | - |
| 02 | DT\_ALT | Data da inclusão/alteração | N | 008\* | - |
| 03 | COD\_ NAT\_CC | Código da natureza da conta/grupo de contas:<br>01 - Contas de ativo;<br>02 - Contas de passivo;<br>03 - Patrimônio líquido;<br>04 - Contas de resultado;<br>05 - Contas de compensação;<br>09 - Outras. | C | 002\* | - |
| 04 | IND\_CTA | Indicador do tipo de conta:<br>S - Sintética (grupo de contas);<br>A - Analítica (conta). | C | 001\* | - |
| 05 | NÍVEL | Nível da conta analítica/grupo de contas. | N | 005 | - |
| 06 | COD\_CTA | Código da conta analítica/grupo de contas. | C | 060 | - |
| 07 | NOME\_CTA | Nome da conta analítica/grupo de contas. | C | 060 | - |

Observações: Este registro tem o objetivo de identificar as contas contábeis utilizadas pelo contribuinte informante em sua Contabilidade Geral, no que se refere às contas referenciadas nos registros 0300, 0305, C170, C300, C350, C510, C610, D100, D300, D400, D500, D510, D610, H010 e 1510.

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

VI. REGISTRO 0600: CENTRO DE CUSTOS

| Nº | Campo | Descrição | tipo | tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo “0600”. | C | 004\* | - |
| 02 | DT\_ALT | Data da inclusão/alteração. | N | 008\* | - |
| 03 | COD\_CCUS | Código do centro de custos. | C | 060 | - |
| 04 | CCUS | Nome do centro de custos. | C | 060 | - |

Observações: Informar somente os centros de custos referenciados no tipo de registro 0305

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**VII** . **REGISTRO C500:** NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL CONSUMO FORNECIMENTO DE GÁS (CÓDIGO 28)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C500" | C | 004 | - |
| 02 | IND\_OPER | Indicador do tipo de operação:<br>0- Entrada;<br>1- Saída | C | 001\* | - |
| 03 | IND\_EMIT | Indicador do emitente do documento fiscal:<br>0- Emissão própria;<br>1- Terceiros | C | 001\* | - |
| 04 | COD\_PART | Código do participante (campo 02 do Registro 0150):<br>- do adquirente, no caso das saídas;<br>- do fornecedor no caso de entradas | C | 060 | - |
| 05 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 06 | COD\_SIT | Código da situação do documento fiscal, conforme a Tabela 4.1.2 | N | 002\* | - |
| 07 | SER | Série do documento fiscal | C | 004 | - |
| 08 | SUB | Subsérie do documento fiscal | N | 003 | - |
| 09 | COD\_CONS | - Código de classe de consumo de energia elétrica ou gás:<br>01 - Comercial<br>02 - Consumo Próprio<br>03 - Iluminação Pública<br>04 - Industrial<br>05 - Poder Público<br>06 - Residencial<br>07 - Rural<br>08 -Serviço Público<br>- Código de Consumo de Fornecimento D´água - Tabela 4.4.2. | C | 002\* | - |
| 10 | NUM\_DOC | Número do documento fiscal | N | 009 | - |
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
| 23 | COD\_INF | Código da informação complementar do documento fiscal (campo 02 do Registro 0450) | C | 006 | - |
| 24 | VL\_PIS | Valor do PIS | N | - | 02 |
| 25 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 26 | TP\_LIGACAO | Código de tipo de Ligação<br>1 - Monofásico<br>2 - Bifásico<br>3 - Trifásico | N | 001\* | - |
| 27 | COD\_GRUPO\_TENSAO | Código de grupo de tensão:<br>01 - A1 - Alta Tensão (230kV ou mais)<br>02 - A2 - Alta Tensão (88 a 138kV)<br>03 - A3 - Alta Tensão (69kV)<br>04 - A3a - Alta Tensão (30kV a 44kV)<br>05 - A4 - Alta Tensão (2,3kV a 25kV)<br>06 - AS - Alta Tensão Subterrâneo 06<br>07 - B1 - Residencial 07<br>08 - B1 - Residencial Baixa Renda 08<br>09 - B2 - Rural 09<br>10 - B2 - Cooperativa de Eletrificação Rural<br>11 - B2 - Serviço Público de Irrigação<br>12 - B3 - Demais Classes<br>13 - B4a - Iluminação Pública - rede de distribuição<br>14 - B4b - Iluminação Pública - bulbo de lâmpada | C | 002\* | - |

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

**VIII. REGISTRO C600: CONSOLIDAÇÃO DIÁRIA DE NOTAS FISCAIS/CONTAS DE ENERGIA ELÉTRICA (CÓDIGO 06), NOTA FISCAL/CONTA DE FORNECIMENTO D'ÁGUA CANALIZADA (CÓDIGO 29) E NOTA FISCAL/CONTA DE FORNECIMENTO DE GÁS (CÓDIGO 28) (EMPRESAS NÃO OBRIGADAS AO CONVENIO ICMS 115/03)**

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C600" | C | 004 | - |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 03 | COD\_MUN | Código do município dos pontos de consumo, conforme a tabela IBGE | N | 007\* | - |
| 04 | SER | Série do documento fiscal | C | 004 | - |
| 05 | SUB | Subsérie do documento fiscal | N | 003 | - |
| 06 | COD\_CONS | - Código de classe de consumo de energia elétrica ou gás:<br>01 - Comercial<br>02 - Consumo Próprio<br>03 - Iluminação Pública<br>04 - Industrial<br>05 - Poder Público<br>06 - Residencial<br>07 - Rural<br>08 -Serviço Público<br>- Código de Consumo de Fornecimento D´água - Tabela 4.4.2. | C | 002\* | - |
| 07 | QTD\_CONS | Quantidade de documentos consolidados neste registro | N | - | - |
| 08 | QTD\_CANC | Quantidade de documentos cancelados | N | - | - |
| 09 | DT\_DOC | Data dos documentos consolidados | N | 008\* | - |
| 10 | VL\_DOC | Valor total dos documentos | N | - | 02 |
| 11 | VL\_DESC | Valor acumulado dos descontos | N | - | 02 |
| 12 | CONS | Consumo total acumulado, em kWh (Código 06) | N | - | - |
| 13 | VL\_FORN | Valor acumulado do fornecimento | N | - | 02 |
| 14 | VL\_SERV\_NT | Valor acumulado dos serviços não-tributados pelo ICMS | N | - | 02 |
| 15 | VL\_TERC | Valores cobrados em nome de terceiros | N | - | 02 |
| 16 | VL\_DA | Valor acumulado das despesas acessórias | N | - | 02 |
| 17 | VL\_BC\_ICMS | Valor acumulado da base de cálculo do ICMS | N | - | 02 |
| 18 | VL\_ICMS | Valor acumulado do ICMS | N | - | 02 |
| 19 | VL\_BC\_ICMS\_ST | Valor acumulado da base de cálculo do ICMS substituição tributária | N | - | 02 |
| 20 | VL\_ICMS\_ST | Valor acumulado do ICMS retido por substituição tributária | N | - | 02 |
| 21 | VL\_PIS | Valor acumulado do PIS | N | - | 02 |
| 22 | VL\_COFINS | Valor acumulado COFINS | N | - | 02 |

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

IX. REGISTRO D161: LOCAL DA COLETA E ENTREGA (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "D161" | C | 004 | - |
| 02 | IND\_CARGA | Indicador do tipo de transporte da carga coletada:<br>0 - Rodoviário;<br>1 - Ferroviário;<br>2 - Rodo-Ferroviário;<br>3 - Aquaviário;<br>4 - Dutoviário;<br>5 - Aéreo;<br>9 - Outros | N | 001\* | - |
| 03 | CNPJ\_CPF\_COL | Número do CNPJ ou CPF do local da coleta | C | 014 | - |
| 04 | IE\_COL | Inscrição Estadual do contribuinte do local de coleta | C | 014 | - |
| 05 | COD\_MUN\_COL | Código do Município do local de coleta, conforme tabela IBGE | N | 007\* | - |
| 06 | CNPJ\_CPF\_ENTG | Número do CNPJ ou CPF do local da entrega | C | 014 | - |
| 07 | IE\_ENTG | Inscrição Estadual do contribuinte do local de entrega | C | 014 | - |
| 08 | COD\_MUN\_ENTG | Código do Município do local de entrega, conforme tabela IBGE | N | 007\* | - |

Observações: Este registro só será preenchido quando o local de coleta e/ou entrega for diferente do endereço do emitente e/ou destinatário.

Nível hierárquico - 4

Ocorrência - 1:1

X. REGISTRO 1100: REGISTRO DE INFORMAÇÕES SOBRE EXPORTAÇÃO

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo “1100” | C | 004 | - |
| 02 | IND\_DOC | Informe o tipo de documento:<br>0 - Declaração de Exportação;<br>1 - Declaração Simplificada de Exportação. | N | 001\* | - |
| 03 | NRO\_DE | Número da declaração | N | 011 | - |
| 04 | DT\_DE | Data da declaração (DDMMAAAA) | N | 008\* | - |
| 05 | NAT\_EXP | Preencher com:<br>0 - Exportação Direta<br>1 - Exportação Indireta | N | 001\* | - |
| 06 | NRO\_RE | Nº do registro de Exportação | N | 012 | - |
| 07 | DT\_RE | Data do Registro de Exportação ( DDMMAAAA ) | N | 008\* | - |
| 08 | CHC\_EMB | Nº do conhecimento de embarque | C | 018 | - |
| 09 | DT\_CHC | Data do conhecimento de embarque (DDMMAAAA) | N | 008\* | - |
| 10 | DT\_AVB | Data da averbação da Declaração de exportação (ddmmaaaa) | N | 008\* | - |
| 11 | TP\_CHC | Informação do tipo de conhecimento de embarque :<br>01 - AWB;<br>02 - MAWB;<br>03 - HAWB;<br>04 - COMAT;<br>06 - R. EXPRESSAS;<br>07 - ETIQ. REXPRESSAS;<br>08 - HR. EXPRESSAS;<br>09 - AV7;<br>10 - BL;<br>11 - MBL;<br>12 - HBL;<br>13 - CRT;<br>14 - DSIC;<br>16 - COMAT BL;<br>17 - RWB;<br>18 - HRWB;<br>19 - TIF/DTA;<br>20 - CP2;<br>91 - NÂO IATA;<br>92 - MNAO IATA;<br>93 - HNAO IATA;<br>99 - OUTROS. | N | 002\* | - |
| 12 | PAIS | Código do país de destino da mercadoria (Preencher conforme tabela do SISCOMEX) | N | 003 | - |

Observações: Registro a ser preenchido no mês em que se concluir a exportação direta ou indireta.

Nível hierárquico - 2

Ocorrência - 1:N

XI. REGISTRO 1500: NOTA FISCAL/CONTA DE ENERGIA ELÉTRICA (CÓDIGO 06) - OPERAÇÕES INTERESTADUAIS.

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1500" | C | 004 | - |
| 02 | IND\_OPER | Indicador do tipo de operação:<br>1- Saída | C | 001\* | - |
| 03 | IND\_EMIT | Indicador do emitente do documento fiscal:<br>0- Emissão própria; | C | 001\* | - |
| 04 | COD\_PART | Código do participante (campo 02 do Registro 0150):<br>- do adquirente, no caso das saídas. | C | 060 | - |
| 05 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 06 | COD\_SIT | Código da situação do documento fiscal, conforme a Tabela 4.1.2 | N | 002\* | - |
| 07 | SER | Série do documento fiscal | C | 004 | - |
| 08 | SUB | Subsérie do documento fiscal | N | 003 | - |
| 09 | COD\_CONS | Código de classe de consumo de energia elétrica ou gás:<br>01 - Comercial<br>02 - Consumo Próprio<br>03 - Iluminação Pública<br>04 - Industrial<br>05 - Poder Público<br>06 - Residencial<br>07 - Rural<br>08 -Serviço Público | C | 002\* | - |
| 10 | NUM\_DOC | Número do documento fiscal | N | 009 | - |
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
| 23 | COD\_INF | Código da informação complementar do documento fiscal (campo 02 do Registro 0450) | C | 006 | - |
| 24 | VL\_PIS | Valor do PIS | N | - | 02 |
| 25 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 26 | TP\_LIGACAO | Código de tipo de Ligação<br>1 - Monofásico<br>2 - Bifásico<br>3 - Trifásico | N | 001\* | - |
| 27 | COD\_GRUPO\_TENSAO | Código de grupo de tensão:<br>01 - A1 - Alta Tensão (230kV ou mais)<br>02 - A2 - Alta Tensão (88 a 138kV)<br>03 - A3 - Alta Tensão (69kV)<br>04 - A3a - Alta Tensão (30kV a 44kV)<br>05 - A4 - Alta Tensão (2,3kV a 25kV)<br>06 - AS - Alta Tensão Subterrâneo 06<br>07 - B1 - Residencial 07<br>08 - B1 - Residencial Baixa Renda 08<br>09 - B2 - Rural 09<br>10 - B2 - Cooperativa de Eletrificação Rural<br>11 - B2 - Serviço Público de Irrigação<br>12 - B3 - Demais Classes<br>13 - B4a - Iluminação Pública - rede de distribuição<br>14 - B4b - Iluminação Pública - bulbo de lâmpada | C | 002\* | - |

Nível hierárquico - 2

Ocorrência - vários (por arquivo)

XII. REGISTRO 1700 - DOCUMENTOS FISCAIS UTILIZADOS

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo “1700”. | C | 004 | - |
| 02 | COD\_DISP | Código dispositivo autorizado:<br>00 - Formulário de Segurança<br>01 - FS-DA - Formulário de Segurança para Impressão de DANFE<br>02 - Formulário de segurança - NF-e<br>03 - Formulário Contínuo<br>04 - Blocos<br>05 - Jogos Soltos | C | 002\* | - |
| 03 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002\* | - |
| 04 | SER | Série do documento fiscal | C | 004 | - |
| 05 | SUB | Subsérie do documento fiscal | C | 003 | - |
| 06 | NUM\_DOC\_INI | Número do documento fiscal inicial | N | 012 | - |
| 07 | NUM\_DOC\_FIN | Número do documento fiscal final | N | 012 | - |
| 08 | NUM\_AUT | Número da autorização, conforme dispositivo autorizado | N | 060 | - |

Nível hierárquico - 2

Ocorrência - V

XIII. REGISTRO G125 - MOVIMENTAÇÃO DE BEM OU COMPONENTE DO ATIVO IMOBILIZADO

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "G125" | C | 004\* | - |
| 02 | COD\_IND\_BEM | Código individualizado do bem ou componente adotado no controle patrimonial do estabelecimento informante | C | 060 | - |
| 03 | DT\_MOV | Data da movimentação ou do saldo inicial | N | 008\* | - |
| 04 | TIPO\_MOV | Tipo de movimentação do bem ou componente:<br>SI = Saldo inicial de bens imobilizados;<br>IM = Imobilização de bem individual;<br>IA = Imobilização em Andamento - Componente;<br>CI = Conclusão de Imobilização em Andamento - Bem Resultante;<br>MC = Imobilização oriunda do Ativo Circulante;<br>BA = Baixa do Saldo de ICMS - Fim do período de apropriação;<br>AT = Alienação ou Transferência;<br>PE = Perecimento, Extravio ou Deterioração;<br>OT = Outras Saídas do Imobilizado | C | 002\* | - |
| 05 | VL\_IMOB\_ICMS\_OP | Valor do ICMS da Operação Própria na entrada do bem ou componente | N | - | 02 |
| 06 | VL\_IMOB\_ICMS\_ST | Valor do ICMS da Oper. por Sub. Tributária na entrada do bem ou componente | N | - | 02 |
| 07 | VL\_IMOB\_ICMS\_FRT | Valor do ICMS sobre Frete do Conhecimento de Transporte na entrada do bem ou componente | N | - | 02 |
| 08 | VL\_IMOB\_ICMS\_DIF | Valor do ICMS - Diferencial de Alíquota, conforme Doc. de Arrecadação, na entrada do bem ou componente | N | - | 02 |
| 09 | NUM\_PARC | Número da parcela do ICMS | N | 003 | - |
| 10 | VL\_PARC\_PASS | Valor da parcela de ICMS passível de apropriação - antes da aplicação da participação percentual do valor das saídas tributadas/exportação sobre as saídas totais (Modelo D) | N | - | 02 |
| 11 | VL\_PARC\_APROP | Valor da parcela apropriada de ICMS (Modelo D). | N | - | 02 |

Nível hierárquico - 3

Ocorrência - 1:N

Observações:

1) os bens que compõem o saldo inicial de ICMS do período de apuração (Modelo “C”) ou os bens que ainda existem parcelas a serem apropriadas (Modelo “D”), bens estes que entraram em período anterior ao período de apuração, devem ser informados com o tipo de movimentação “SI”. A data de movimentação deve ser a data inicial do período de apuração;

2) a entrada de bem no CIAP oriunda de estoque do Ativo Circulante deverá ser informada com o tipo de movimentação “MC”;

3) para o modelo “C”, a baixa pelo fim do período de apropriação deve ser informada no período de apuração imediatamente subseqüente à ocorrência. Será informado um registro com o tipo de movimentação igual a “SI” e um outro registro com tipo de movimentação igual a “BA”. Neste caso, os campos NUM\_PARC, VL\_PARC\_PASS e VL\_PARC\_APROP não devem ser informados.

4) a saída de um bem ou componente deve ser informada no período de ocorrência do fato. Será informado um registro com o tipo de movimentação igual a “SI” e um outro registro com tipo de movimentação igual a “AT”, “PE” ou “OT”, conforme o caso.

5) para o preenchimento dos campos VL\_IMOB\_ICMS\_OP, VL\_IMOB\_ICMS\_ST, VL\_IMOB\_ICMS\_FRT, VL\_IMOB\_ICMS\_DIF:

5.1 quando o tipo de movimentação for referente a uma entrada dos tipos: “SI” ou “IM” ou “IA” ou “MC”, considerar-se-á o valor do ICMS originado do documento fiscal;

5.2 quando o tipo de movimentação for uma entrada do tipo “CI”, considerar-se-á o valor do ICMS como o somatório do valor do ICMS dos seus respectivos componentes, cujas imobilizações ocorreram com o tipo “IA”.

5.3 quando o tipo de movimentação for referente a uma saída do CIAP - “BA” ou “AT” ou “PE” ou “OT”, considerar-se-á o valor do ICMS como o valor de entrada do bem respectivo no CIAP;

6) quando o tipo de movimentação for igual a “SI”(observado o item 3), “IM”, “CI” ou “MC”:

6.1. se Modelo C, deve ser informado o campo NUM\_PARC; Não informar os campos VL\_PARC\_PASS e VL\_PARC\_APROP;

6.2. se Modelo D, devem ser informados os campos NUM\_PARC, VL\_PARC\_PASS e VL\_PARC\_APROP.

7) para contribuinte localizado em UF que considere o critério do termo inicial de apropriação do crédito somente quando o bem estiver pronto para ser utilizado:

7.1) a entrada de componente de um bem que está sendo construído no estabelecimento do contribuinte deverá ser informada com o tipo de movimentação “IA”, mesmo que esse bem ainda não tenha sido concluído;

7.2) a conclusão de um bem que está sendo construído no estabelecimento do contribuinte deverá ser informada com o tipo de movimentação “CI”;

7.3) caso ocorra a conclusão de um bem que está sendo construído no estabelecimento do contribuinte no período de apuração, e caso exista a entrada de componentes respectivos em período anterior ao período de apuração, a entrada desses componentes deverá ser informada com o tipo de movimentação “IA”, e com a data de movimentação em que ocorreu;

7.4) caso o tipo de movimentação seja “SI” e caso o bem seja originado do tipo de movimentação “CI”, deverão ser informadas as entradas dos respectivos componentes com o tipo de movimentação “IA”;

8) campos 10 e 11: somente devem ser informados quando o modelo adotado se referir ao modelo D, previsto no Ajuste SINIEF nº 08/97.

**XIV. REGISTRO** G130 - Identificação do documento fiscal

<table>
<tr><td>Nº</td><td>Campo</td><td>Descrição</td><td>Tipo</td><td>Tam</td><td>Dec</td><td></td></tr>
<tr><td>01</td><td>REG</td><td>Texto fixo contendo "G130"</td><td>C</td><td>004</td><td>-</td><td></td></tr>
<tr><td>02</td><td>IND_EMIT</td><td>Indicador do emitente do documento fiscal:<br>0- Emissão própria;<br>1- Terceiros</td><td>C</td><td>001*</td><td colspan="2">-</td></tr>
<tr><td>03</td><td>COD_PART</td><td>Código do participante :<br>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;<br>- do adquirente, no caso de saídas</td><td>C</td><td>060</td><td colspan="2">-</td></tr>
<tr><td>04</td><td>COD_MOD</td><td>Código do modelo de documento fiscal, conforme tabela 4.1.1</td><td>C</td><td>002*</td><td>-</td><td></td></tr>
<tr><td>05</td><td>SERIE</td><td>Série do documento fiscal</td><td>C</td><td>003</td><td>-</td><td></td></tr>
<tr><td>06</td><td>NUM_DOC</td><td>Número de documento fiscal</td><td>N</td><td>009</td><td>-</td><td></td></tr>
<tr><td>07</td><td>CHV_NFE_CTE</td><td>Chave do documento fiscal eletrônico</td><td>N</td><td>044*</td><td>-</td><td></td></tr>
<tr><td>08</td><td>DT_DOC</td><td>Data da emissão do documento fiscal</td><td>N</td><td>008*</td><td>-</td><td></td></tr>
</table>

Nível hierárquico - 4

Ocorrência - 1:N

**XV. REGISTRO** G140 - IDENTIFICAÇÃO DO ITEM DO DOCUMENTO FISCAL

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "G140" | C | 004 | - |
| 02 | NUM\_ITEM | Número seqüencial do item no documento fiscal | N | 003 | - |
| 03 | COD\_ITEM | Código correspondente do bem no documento fiscal | C | 060 | - |

Nível hierárquico - 5

Ocorrência - 1:N

XVI. REGISTRO 1800 - DCTA - DEMONSTRATIVO DE CRÉDITO DO ICMS SOBRE TRANSPORTE AÉREO

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo “ **1800** ”. | C | 004\* | - |
| 02 | VL\_CARGA | Valor das prestações cargas (Tributado) | N | - | 02 |
| 03 | VL\_PASS | Valor das prestações passageiros/cargas (Não Tributado) | N | - | 02 |
| 04 | VL\_FAT | Valor total do faturamento (2+3) | N | - | 02 |
| 05 | IND\_RAT | Índice para rateio (2/4) | N | 006 | 02 |
| 06 | VL\_ICMS\_ANT | Valor total dos créditos de ICMS | N | - | 02 |
| 07 | VL\_BC\_ICMS | Valor da base de cálculo do ICMS | N | - | 02 |
| 08 | VL\_ICMS\_APUR | Valor do ICMS apurado (5 X 6) | N | - | 02 |
| 09 | VL\_BC\_ICMS\_APUR | Valor da base de cálculo do ICMS apurada (5 X 7) | N | - | 02 |
| 10 | VL\_DIF | Valor da diferença a ser levada a estorno de crédito na apuração (6 - 8) | N | - | 02 |

Observações:

Nível hierárquico - 2

Ocorrência - 1:1

**Art. 3º** Excluir o exemplo constante do item 2.4.2.2- Tabela de Identificação do Item (Produtos e Serviços) do Anexo Único do Ato COTEPE/ICMS 09/08 , de 18 de abril 2008.

**Art. 4º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 01 de janeiro de 2010, exceto para os incisos II e III do artigo 1º e incisos III a VI e XIII a XV do artigo 2º que produzem efeitos a partir de 1º de julho de 2010.

MANUEL DOS ANJOS MARQUES TEIXEIRA
