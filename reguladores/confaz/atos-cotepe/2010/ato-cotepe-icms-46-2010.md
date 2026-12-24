---
titulo: "Ato COTEPE/ICMS nº 46, de 24 de novembro de 2010"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "46"
data: 2010-11-24
ementa: "Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD, a que se refere a cláusula quarta do Ajuste SINIEF 02/09, de 03 de abril de 2009."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 15.12.10."
data_publicacao: "2010-12-15"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2010/ac046_10"
sha256_html_fonte: "fa3de647f00e7e9e8a80b8da2640b9b8917ff925967825cad9e376c374d31127"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 46, de 24 de novembro de 2010

ATO COTEPE/ICMS 46, DE 24 DE NOVEMBRO DE 2010

· Publicado no DOU de 15.12.10.

Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD, a que se refere a cláusula quarta do Ajuste SINIEF 02/09, de 03 de abril de 2009.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 143ª reunião ordinária, realizada nos dias 23 a 25 de novembro de 2010, em Brasília, DF, aprovou as seguintes alterações do Ato COTEPE/ICMS nº 09/08 , de 18 de abril de 2008.

**Art. 1º** Acrescentar o parágrafo único ao art. 1º do Ato COTEPE/ICMS 09/08 :

**Parágrafo único.** Deverão ser observadas as orientações do Guia Prático da Escrituração Fiscal Digital, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a seqüência ab43a6bb06eba8d6fee39ad3065f8c38, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5.

**Art. 2º** Alterar a tabela constante do item 4.1.1- Tabela Documentos Fiscais do ICMS, com a inclusão do documento Cupom Fiscal Eletrônico - CF-e:

| Código | Descrição | Modelo |
| --- | --- | --- |
| 01 | Nota Fiscal | 1/1ª |
| 1B | Nota Fiscal Avulsa | - |
| 02 | Nota Fiscal de Venda a Consumidor | 2 |
| 2D | Cupom Fiscal | - |
| 2E | Cupom Fiscal Bilhete de Passagem | - |
| 04 | Nota Fiscal de Produtor | 4 |
| 06 | Nota Fiscal/Conta de Energia Elétrica | 6 |
| 07 | Nota Fiscal de Serviço de Transporte | 7 |
| 08 | Conhecimento de Transporte Rodoviário de Cargas | 8 |
| 8B | Conhecimento de Transporte de Cargas Avulso | - |
| 09 | Conhecimento de Transporte Aquaviário de Cargas | 9 |
| 10 | Conhecimento Aéreo | 10 |
| 11 | Conhecimento de Transporte Ferroviário de Cargas | 11 |
| 13 | Bilhete de Passagem Rodoviário | 13 |
| 14 | Bilhete de Passagem Aquaviário | 14 |
| 15 | Bilhete de Passagem e Nota de Bagagem | 15 |
| 17 | Despacho de Transporte | 17 |
| 16 | Bilhete de Passagem Ferroviário | 16 |
| 18 | Resumo de Movimento Diário | 18 |
| 20 | Ordem de Coleta de Cargas | 20 |
| 21 | Nota Fiscal de Serviço de Comunicação | 21 |
| 22 | Nota Fiscal de Serviço de Telecomunicação | 22 |
| 23 | GNRE | 23 |
| 24 | Autorização de Carregamento e Transporte | 24 |
| 25 | Manifesto de Carga | 25 |
| 26 | Conhecimento de Transporte Multimodal de Cargas | 26 |
| 27 | Nota Fiscal De Transporte Ferroviário De Carga | - |
| 28 | Nota Fiscal/Conta de Fornecimento de Gás Canalizado | - |
| 29 | Nota Fiscal/Conta De Fornecimento D'água Canalizada | - |
| 55 | Nota Fiscal Eletrônica |  |
| 57 | Conhecimento de Transporte Eletrônico - CT-e | - |
| 59 | Cupom Fiscal Eletrônico - CF-e | - |

**Art. 3º** Alterar a tabela constante no item 2.6.1.2 - Bloco C com a inserção dos registros C116, C800, C850, C860 e C890, passando a vigorar com a seguinte redação:

<table>
<tr><td colspan="5" rowspan="2"></td><td></td><td colspan="4">Obrigatoriedade do registro</td></tr>
<tr><td></td><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entradas</td><td>Saídas</td><td>Entradas</td><td>Saídas</td></tr>
<tr><td>C</td><td>Abertura do Bloco C</td><td>C001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>C</td><td>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e Nota Fiscal Eletrônica (código 55)</td><td>C100</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Operações com ICMS ST recolhido para UF diversa do destinatário do documento fiscal (Código 55)</td><td>C105</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</td><td>C110</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Processo referenciado</td><td>C111</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento de Arrecadação Referenciado</td><td>C112</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento Fiscal Referenciado</td><td>C113</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Cupom Fiscal Referenciado</td><td>C114</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Local de coleta e/ou entrega (CÓDIGOS 01, 1B e 04)</td><td>C115</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Cupom Fiscal Eletrônico - CF-e referenciado</td><td>C116</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações de Importação (código 01)</td><td>C120</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - ISSQN, IRRF e Previdência Social</td><td>C130</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Fatura (código 01)</td><td>C140</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Vencimento da Fatura (código 01)</td><td>C141</td><td>4</td><td>1:N</td><td></td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td><td>O(Se existir C140)</td></tr>
<tr><td>C</td><td>Complemento de Documento - Volumes Transportados (código 01 e 04) Exceto Combustíveis</td><td>C160</td><td>3</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações com combustíveis (código 01)</td><td>C165</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55)</td><td>C170</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento de Item - Armazenamento de Combustíveis (código 01,55)</td><td>C171</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com ISSQN (código 01)</td><td>C172</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Medicamentos (código 01,55)</td><td>C173</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Armas de Fogo (código 01)</td><td>C174</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item - Operações com Veículos Novos (código 01,55)</td><td>C175</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Complemento de Item -Ressarcimento de ICMS em operações com Substituição Tributária (código 01,55)</td><td>C176</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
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
<tr><td>C</td><td>Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Consumo Fornecimento de Gás (Código 28)</td><td>C500</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C510</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C500)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do Documento - Nota Fiscal/Conta de Energia Elétrica (código 06), Nota Fiscal/Conta de fornecimento dágua canalizada (código 29) e Nota Fiscal/Conta Fornecimento de Gás (Código 28)</td><td>C590</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>O(Se existir C500)</td><td>N</td></tr>
<tr><td>C</td><td>Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C600</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Documentos cancelados - Consolidação diária de notas fiscais/conta de energia elétrica (Código 06), nota fiscal/conta de fornecimento de água (código 29) e nota fiscal/conta de fornecimento de gás (código 28)</td><td>C601</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Itens do Documento Consolidado - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) - (Empresas não obrigadas ao Convênio ICMS 115/03)</td><td>C610</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28)</td><td>C690</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C600)</td></tr>
<tr><td>C</td><td>Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas à entrega do arquivo previsto no Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)</td><td>C700</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico dos Documentos - Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única</td><td>C790</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C700)</td><td>N</td><td>O(Se existir C700)</td></tr>
<tr><td>C</td><td>Registro de Informações de ICMS ST por UF</td><td>C791</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Cupom Fiscal Eletrônico - CF-e (Código 59)</td><td>C800</td><td>2</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do CF-e (Código 59)</td><td>C850</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Identificação do equipamento SAT-CF-e (Código 59)</td><td>C860</td><td>2</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Resumo diário de CF-e (Código 59) por equipamento SAT-CF-e</td><td>C890</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Encerramento do Bloco C</td><td>C990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**Art. 4º** Ficam acrescentados ao Anexo Único do Ato COTEPE/ICMS 09/08 , os seguintes registros:

I - o registro C116 - Cupom fiscal eletrônico - CF-e referenciado

**REGISTRO C116:** CUPOM FISCAL ELETRONICO REFERENCIADO

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C116" | C | 004 | - |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002 | - |
| 03 | NR\_SAT | Número de Série do equipamento SAT | N | 009 | - |
| 04 | CHV\_CFE | Chave do Cupom Fiscal Eletrônico | N | 044 | - |
| 05 | NUM\_CFE | Número do cupom fiscal eletrônico | N | 006 | - |
| 06 | DT\_DOC | Data da emissão do documento fiscal | N | 008 | - |

Observações:

Nível hierárquico - 4

Ocorrência - 1:N

II - o registro C800 - Cupom fiscal eletrônico - CF-e

**REGISTRO C800:** CUPOM FISCAL ELETRÔNICO (CÓDIGO 59)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C800" | C | 004 | - |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002 | - |
| 03 | COD\_SIT | Código da situação do documento fiscal, conforme a Tabela 4.1.2 | N | 002 | - |
| 04 | NUM\_CFE | Número do Cupom Fiscal Eletrônico | N | 009 | - |
| 05 | DT\_DOC | Data da emissão do Cupom Fiscal Eletrônico | N | 008 | - |
| 06 | VL\_CFE | Valor total do Cupom Fiscal Eletrônico | N | - | 02 |
| 07 | VL\_PIS | Valor total do PIS | N | - | 02 |
| 08 | VL\_COFINS | Valor total da COFINS | N | - | 02 |
| 09 | CNPJ\_CPF | CNPJ ou CPF do destinatário | N | 14 | - |
| 10 | NR\_SAT | Número de Série do equipamento SAT | N | 009 | - |
| 11 | CHV\_CFE | Chave do Cupom Fiscal Eletrônico | N | 044 | - |
| 12 | VL\_DESC | Valor total do desconto sobre item | N | - | 02 |
| 13 | VL\_MERC | Valor total das mercadorias e serviços | N | - | 02 |
| 14 | VL\_OUT\_DA | Valor de outras desp. acessórias (acréscimo) | N | - | 02 |
| 15 | VL\_ICMS | Valor do ICMS | N | - | 02 |
| 16 | VL\_PIS\_ST | Valor total do PIS retido por subst. trib. | N | - | 02 |
| 17 | VL\_COFINS\_ST | Valor total da COFINS retido por subst. trib. | N | - | 02 |

Observações:

Nível hierárquico: 2

Ocorrência - 1:N

III - o registro C850 - registro analítico do cupom fiscal eletrônico - CF-e

**REGISTRO C850:** REGISTRO ANALÍTICO DO CF-E (CODIGO 59)

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C850" | C | 004 | - |
| 02 | CST\_ICMS | Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1 | N | 003 | - |
| 03 | CFOP | Código Fiscal de Operação e Prestação do agrupamento de itens | N | 004 | - |
| 04 | ALIQ\_ICMS | Alíquota do ICMS | N | 006 | 02 |
| 05 | VL\_OPR | “Valor total do CF-e” na combinação de CST\_ICMS, CFOP e alíquota do ICMS, correspondente ao somatório do valor líquido dos itens. | N | - | 02 |
| 06 | VL\_BC\_ICMS | Valor acumulado da base de cálculo do ICMS, referente à combinação de CST\_ICMS, CFOP, e alíquota do ICMS. | N | - | 2 |
| 07 | VL\_ICMS | Parcela correspondente ao "Valor do ICMS" referente à combinação de CST\_ICMS, CFOP e alíquota do ICMS. | N | - | 02 |
| 08 | COD\_OBS | Código da observação do lançamento fiscal (campo 02 do registro 0460) | C | 006 | - |

Observações:

Nível hierárquico: 3

Ocorrência - 1:N

IV - o registro C860 - Identificação do equipamento SAT - CF-e

**REGISTRO C860:** IDENTIFICAÇÃO DO EQUIPAMENTO SAT-CF-E

| 01 | REG | Texto fixo contendo "C860" | C | 004 | - |
| --- | --- | --- | --- | --- | --- |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002 | - |
| 03 | NR\_SAT | Número de Série do equipamento SAT | N | 009 | - |
| 04 | DT\_DOC | Data de emissão dos documentos fiscais | N | 008 | - |
| 05 | DOC\_INI | Número do documento inicial | N | 008 | - |
| 06 | DOC\_FIM | Número do documento final | N | 008 | - |

Observações:

Nível hierárquico: 2

Ocorrência - 1:N

V - o registro C890 - Resumo diário de CF-e por equipamento SAT - CF-e

**REGISTRO C890:** RESUMO DIÁRIO DO CF-E (CÓDIGO 59) POR EQUIPAMENTO SAT-CF-E

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C890" | C | 004 | - |
| 02 | CST\_ICMS | Código da Situação Tributária, conforme a Tabela indicada no item 4.3.1 | N | 003 | - |
| 03 | CFOP | Código Fiscal de Operação e Prestação do agrupamento de itens | N | 004 | - |
| 04 | ALIQ\_ICMS | Alíquota do ICMS | N | 006 | 02 |
| 05 | VL\_OPR | “Valor total do CF-e” na combinação de CST\_ICMS, CFOP e alíquota do ICMS, correspondente ao somatório do valor líquido dos itens. | N | - | 02 |
| 06 | VL\_BC\_ICMS | Valor acumulado da base de cálculo do ICMS, referente à combinação de CST\_ICMS, CFOP, e alíquota do ICMS. | N | - | 2 |
| 07 | VL\_ICMS | Parcela correspondente ao "Valor do ICMS" referente à combinação de CST\_ICMS, CFOP e alíquota do ICMS. | N | - | 02 |
| 08 | COD\_OBS | Código da observação do lançamento fiscal (campo 02 do registro 0460) | C | 006 | - |

Observações:

Nível hierárquico: 3

Ocorrência - 1:N

**Art. 5º** Inclusão de texto de observação nos registros C500, C600, D500 e D600, passando a constar: “registro obrigatório nas operações de saídas, apenas para documentos emitidos fora do Convênio ICMS nº 115/2003, ou quando dispensados pela SEFAZ da entrega do arquivo previsto naquele convênio”.

**Art. 6º** Alterar o título do registro C700 para: “Consolidação dos Documentos Nota Fiscal/Conta Energia Elétrica (código 06) emitidas em via única - (Empresas obrigadas à entrega do arquivo previsto no Convênio ICMS 115/03) e Nota Fiscal/Conta de Fornecimento de Gás Canalizado (Código 28)”.

**Art. 7º** Alterar o título do registro D695: Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22) (Empresas obrigadas à entrega dos arquivos previstos no Convênio ICMS nº 115/03).

**Art. 8º** Alterar o tamanho do campo 06 - NUM\_ACDRAW do registro C120 para 020;

**Art. 9º** Alterar a descrição do campo 03 - DESCR\_COMPL\_AJ do registro C197 para “Descrição complementar do ajuste da apuração”

**Art. 10.** Alterar a descrição do campo 11 - VL\_ICMS\_RECOLHER\_OA do registro 1920 para “Valor total de "ICMS a recolher (09-10)”.

**Art. 11.** Alterar o tamanho do campo NUM dos registros 0005, 0100 e 0150 para “010”.

**Art. 12.** Alterar o tamanho do campo COD\_IND\_BEM do registro G125 para "060".

**Art. 13.** Alterar o tamanho do campo NUM\_AUT do registro 1700 para “060”.

**Art. 14.** Alterar o conteúdo do campo descrição da tabela constante do item 2.6.1.7 - Bloco 1, referente ao registro 1110 e o título do registro 1110 para “ Operações de Exportação Indireta - Mercadorias de terceiros ”.

**Art. 15.** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, exceto o art. 4º que produz efeitos a partir de 1º de abril de 2011.

MANUEL DOS ANJOS MARQUES TEIXEIRA
