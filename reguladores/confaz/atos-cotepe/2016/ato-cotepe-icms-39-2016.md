---
titulo: "Ato COTEPE/ICMS nº 39, de 28 de dezembro de 2016"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "39"
data: 2016-12-28
ementa: "Altera o Ato COTEPE ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital – EFD."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 29.12.16"
data_publicacao: "2016-12-29"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2016/ac039-16"
sha256_html_fonte: "d58c8e73fdc2f89d18fa3f68f2a95851fdd7b15c88a815aec676b73b2c589503"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 39, de 28 de dezembro de 2016

ATO COTEPE/ICMS 39, DE 28 DE DEZEMBRO DE 2016

Publicado no DOU de 29.12.16

Altera o Ato COTEPE ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital – EFD.

O **Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ**, no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS – COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 262ª Reunião Extraordinária, realizada nos dias 14 a 28 de dezembro de 2016, em Brasília, DF, decidiu:

**Art. 1º** Os dispositivos a seguir indicados do Ato COTEPE/ICMS 09/08, de 18 de abril de 2008 passam a vigorar com as seguintes redações:

I - o parágrafo único do art. 1º:

“Parágrafo único. Deverão ser observadas as orientações do Guia Prático da Escrituração Fiscal Digital – versão 2.0.20, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a sequência “6F0D0A1258BB59A8F7B02B133B477084”, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5”.";

II – do Manual de Orientação do Leiaute da Escrituração Fiscal Digidal – EFD, Anexo Único:

a) os títulos dos seguintes registros:

1\. D100:

“REGISTRO D100: NOTA FISCAL DE SERVIÇO DE TRANSPORTE (CÓDIGO 07) E CONHECIMENTOS DE TRANSPORTE RODOVIÁRIO DE CARGAS (CÓDIGO 08), CONHECIMENTOS DE TRANSPORTE DE CARGAS AVULSO (CÓDIGO 8B), AQUAVIÁRIO DE CARGAS (CÓDIGO 09), AÉREO (CÓDIGO 10), FERROVIÁRIO DE CARGAS (CÓDIGO 11), MULTIMODAL DE CARGAS (CÓDIGO 26), NOTA FISCAL DE TRANSPORTE FERROVIÁRIO DE CARGA (CÓDIGO 27), CONHECIMENTO DE TRANSPORTE ELETRÔNICO – CT-e (CÓDIGO 57) E CONHECIMENTO DE TRANSPORTE ELETRÔNICO PARA OUTROS SERVIÇOS - CT-e OS (CÓDIGO 67)”;

2\. D101:

“REGISTRO D101: INFORMAÇÃO COMPLEMENTAR DOS DOCUMENTOS FISCAIS QUANDO DAS PRESTAÇÕES INTERESTADUAIS DESTINADAS A CONSUMIDOR FINAL NÃO CONTRIBUINTE EC 87/15 (CÓDIGOS 57 e 67)”;

3\. D190:

“REGISTRO D190: REGISTRO ANALÍTICO DOS DOCUMENTOS (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27, 57 e 67);

b) do Registro 0206:

1\. o título:

“REGISTRO 0206: CÓDIGO DE PRODUTO CONFORME TABELA PUBLICADA PELA ANP”;

2\. a descrição do campo 02:

“Código do produto, conforme tabela publicada pela ANP”;

c) o tamanho dos seguintes campos:

1\. 08 (NOM\_MEST) do Registro C700 para 33;

2\. 08 (NOM\_MEST) do Registro D695 para 33;

d) as seguintes tabelas:

1\. tabela 2.6.1.1 - Abertura do arquivo digital e Bloco 0:

“2.6.1.1 - - Abertura do arquivo digital e Bloco 0

| Bloco | Descrição | Registro | Nível | Ocorrência | Obrigatoriedade do registro (Todos os contribuintes) |
| --- | --- | --- | --- | --- | --- |
| 0 | Abertura do Arquivo Digital e Identificação da entidade | 0000 | 0 | 1 | O |
| 0 | Abertura do Bloco 0 | 0001 | 1 | 1 | O |
| 0 | Dados Complementares da entidade | 0005 | 2 | 1 | O |
| 0 | Dados do Contribuinte Substituto ou Responsável pelo ICMS Destino | 0015 | 2 | V | OC |
| 0 | Dados do Contabilista | 0100 | 2 | 1 | O (se perfil A ou B), |
| 0 | Tabela de Cadastro do Participante | 0150 | 2 | V | OC |
| 0 | Alteração da Tabela de Cadastro de Participante | 0175 | 3 | 1:N | OC |
| 0 | Identificação das unidades de medida | 0190 | 2 | V | OC |
| 0 | Tabela de Identificação do Item (Produtos e Serviços) | 0200 | 2 | V | OC |
| 0 | Alteração do Item | 0205 | 3 | 1:N | OC |
| 0 | Código de produto conforme Tabela ANP | 0206 | 3 | 1:1 | OC |
| 0 | Consumo Específico Padronizado | 0210 | 3 | 1:N | OC |
| 0 | Fatores de Conversão de Unidades | 0220 | 3 | 1:N | OC |
| 0 | Cadastro de bens ou componentes do Ativo Imobilizado | 0300 | 2 | V | OC |
| 0 | Informação sobre a Utilização do Bem | 0305 | 3 | 1:1 | OC |
| 0 | Tabela de Natureza da Operação/ Prestação | 0400 | 2 | V | OC |
| 0 | Tabela de Informação Complementar do documento fiscal | 0450 | 2 | V | OC |
| 0 | Tabela de Observações do Lançamento Fiscal | 0460 | 2 | V | OC |
| 0 | Plano de contas contábeis | 0500 | 2 | V | O (se existir 0300) |
| 0 | Centro de custos | 0600 | 2 | V | O (se existir 0305) |
| 0 | Encerramento do Bloco 0 | 0990 | 1 | 1 | O |

“;

2\. tabela 2.6.1.2 – Bloco C:

“2.6.1.2 - Bloco C

<table>
<tr><td colspan="5" rowspan="2"></td><td rowspan="2"></td><td colspan="6">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td><td colspan="2">Perfil C</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td></tr>
<tr><td>C</td><td>Abertura do Bloco C</td><td>C001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>0</td></tr>
<tr><td>C</td><td>Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04), Nota Fiscal Eletrônica (código 55), Nota Fiscal Eletrônica ao Consumidor Final (código 65)</td><td>C100</td><td>2</td><td>V</td><td></td><td>OC (N para código 65)</td><td>OC</td><td>OC (N para código 65)</td><td>OC</td><td>OC (N para código 65)</td><td>OC</td></tr>
<tr><td>C</td><td>Informação complementar dos documentos fiscais quando das operações interestaduais destinadas a consumidor final não contribuinte - EC 87/15 (Código 55)</td><td>C101</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Operações com ICMS ST recolhido para UF diversa do destinatário do documento fiscal (Código 55)</td><td>C105</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Informação Complementar da Nota Fiscal (código 01, 1B, 55)</td><td>C110</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Processo referenciado</td><td>C111</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento de Arrecadação Referenciado</td><td>C112</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Documento Fiscal Referenciado</td><td>C113</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Cupom Fiscal Referenciado</td><td>C114</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Local de coleta e/ou entrega (CÓDIGOS 01, 1B e 04)</td><td>C115</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Cupom Fiscal Eletrônico - CF-e referenciado</td><td>C116</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento de Documento - Operações de Importação (códigos 01 e 55)</td><td>C120</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td></tr>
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
<tr><td>C</td><td>Registro Analítico do Documento (código 01, 1B, 04, 55 e 65)</td><td>C190</td><td>3</td><td>1:N</td><td></td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td><td>O(Se existir C100)</td></tr>
<tr><td>C</td><td>Complemento do Registro Analítico - Observações do Lançamento Fiscal (código 01, 1B, 04 e 55)</td><td>C195</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Outras Obrigações Tributárias, Ajustes e Informações provenientes de Documento Fiscal</td><td>C197</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>C</td><td>Documento - Resumo Diário das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C300</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Documentos Cancelados de Nota Fiscal de Venda a Consumidor (código 02)</td><td>C310</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C320</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C300 e VL_DOC(C300) &gt; 0)</td><td>N</td><td>O(Se existir C300 e VL_DOC(C300) &gt; 0)</td></tr>
<tr><td>C</td><td>Itens dos Resumos Diários dos Documentos (código 02)</td><td>C321</td><td>4</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir C320 e VL_DOC(C300) &gt; 0)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Nota Fiscal de venda a consumidor (código 02)</td><td>C350</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do documento (código 02)</td><td>C370</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico das Notas Fiscais de Venda a Consumidor (código 02)</td><td>C390</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C350)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Equipamento ECF (código 02, 2D e 60)</td><td>C400</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Redução Z (código 02, 2D e 60)</td><td>C405</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>PIS e COFINS Totalizados no Dia (código 02 e 2D)</td><td>C410</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro dos Totalizadores Parciais da Redução Z (código 02, 2D e 60)</td><td>C420</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
<tr><td>C</td><td>Resumo de itens do movimento diário (código 02 e 2D)</td><td>C425</td><td>5</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(se existir C420 e não existir C495 e COD_TOT_PAR(C420)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Documento Fiscal Emitido por ECF (código 02, 2D e 60)</td><td>C460</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400 e não existir C495)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Complemento do Cupom Fiscal Eletrônico Emitido por ECF – CF-e-ECF (código 60).</td><td>C465</td><td>5</td><td>1:1</td><td></td><td>N</td><td>O(Se existir C460 e COD_MOD=60)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Itens do Documento Fiscal Emitido por ECF (código 02 e 2D)</td><td>C470</td><td>5</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C460)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do movimento diário (código 02, 2D e 60)</td><td>C490</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td><td>N</td><td>O(Se existir C400)</td></tr>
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
<tr><td>C</td><td>Registro Cupom Fiscal Eletrônico - CF-e-SAT (Código 59)</td><td>C800</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Registro Analítico do CF-e-SAT (Código 59)</td><td>C850</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>C</td><td>Identificação do equipamento SAT-CF-e (Código 59)</td><td>C860</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>C</td><td>Resumo diário de CF-e-SAT (Código 59) por equipamento SAT-CF-e</td><td>C890</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>O(Se existir C860)</td></tr>
<tr><td>C</td><td>Encerramento do Bloco C</td><td>C990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

“;

3\. Tabela 2.6.1.3 - Bloco D:

“2.6.1.3 - Bloco D

<table>
<tr><td colspan="6" rowspan="2"></td><td colspan="6">Obrigatoriedade do registro</td></tr>
<tr><td colspan="2">Perfil A</td><td colspan="2">Perfil B</td><td colspan="2">Perfil C</td></tr>
<tr><td>Bloco</td><td>Descrição</td><td>Registro</td><td>Nível</td><td>Ocorrência</td><td></td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td><td>Entrada</td><td>Saída</td></tr>
<tr><td>D</td><td>Abertura do Bloco D</td><td>D001</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td>D</td><td>REGISTRO D100: NOTA FISCAL DE SERVIÇO DE TRANSPORTE (CÓDIGO 07) E CONHECIMENTOS DE TRANSPORTE RODOVIÁRIO DE CARGAS (CÓDIGO 08), CONHECIMENTOS DE TRANSPORTE DE CARGAS AVULSO (CÓDIGO 8B), AQUAVIÁRIO DE CARGAS (CÓDIGO 09), AÉREO (CÓDIGO 10), FERROVIÁRIO DE CARGAS (CÓDIGO 11), MULTIMODAL DE CARGAS (CÓDIGO 26), NOTA FISCAL DE TRANSPORTE FERROVIÁRIO DE CARGA (CÓDIGO 27), CONHECIMENTO DE TRANSPORTE ELETRÔNICO – CT-e (CÓDIGO 57) E CONHECIMENTO DE TRANSPORTE ELETRÔNICO PARA OUTROS SERVIÇOS - CT-e OS (CÓDIGO 67).</td><td>D100</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Informação complementar dos documentos fiscais quando das prestações interestaduais destinadas a consumidor final não contribuinte - EC 87/15 (Código 57 e 67)</td><td>D101</td><td>3</td><td>1:1</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do documento - Nota Fiscal de Serviços de Transporte (código 07)</td><td>D110</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento da Nota Fiscal de Serviços de Transporte (código 07)</td><td>D120</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Rodoviário de Cargas (código 08) e Conhecimento de Transporte de Cargas Avulso (Código 8B)</td><td>D130</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aquaviário de Cargas (código 09)</td><td>D140</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Aéreo de Cargas (código 10)</td><td>D150</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Carga Transportada (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)</td><td>D160</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</td><td>N</td><td>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Local de Coleta e Entrega (códigos 08, 8B, 09, 10, 11 e 26)</td><td>D161</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Identificação dos documentos fiscais (código 08,8B, 09,10,11,26 e 27)</td><td>D162</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Complemento do Conhecimento Multimodal de Cargas (código 26)</td><td>D170</td><td>3</td><td>1:1</td><td></td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>O (Se existir D100)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Modais (código 26)</td><td>D180</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27, 57 e 67)</td><td>D190</td><td>3</td><td>1:N</td><td></td><td>O(Se existir D100)</td><td>O(Se existir D100)</td><td>O(Se existir D100)</td><td>O(Se existir D100)</td><td>O(Se existir D100)</td><td>O(Se existir D100)</td></tr>
<tr><td>D</td><td>Observações do lançamento (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D195</td><td>3</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Outras obrigações tributárias, ajustes e informações de valores provenientes do documento fiscal.</td><td>D197</td><td>4</td><td>1:N</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Registro Analítico dos bilhetes consolidados de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D300</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos cancelados dos Bilhetes de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</td><td>D301</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Complemento dos Bilhetes (código 13, código 14, código 15 e código 16)</td><td>D310</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D300)</td><td>N</td><td>O (Se existir D300)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Equipamento ECF (Códigos 2E, 13, 14, 15 e 16)</td><td>D350</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D355</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>PIS E COFINS totalizados no dia (Códigos 2E, 13, 14, 15 e 16)</td><td>D360</td><td>4</td><td>1:1</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro dos Totalizadores Parciais da Redução Z (Códigos 2E, 13, 14, 15 e 16)</td><td>D365</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Complemento dos documentos informados (Códigos 13, 14, 15, 16 E 2E)</td><td>D370</td><td>5</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350 e COD_TOT_PAR(D365)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro analítico do movimento diário (Códigos 13, 14, 15, 16 E 2E)</td><td>D390</td><td>4</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td><td>N</td><td>O(Se existir D350)</td></tr>
<tr><td>D</td><td>Resumo do Movimento Diário (código 18)</td><td>D400</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D410</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>O (Se existir D400)</td></tr>
<tr><td>D</td><td>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D411</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Complemento dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D420</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D400)</td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D500</td><td>2</td><td>V</td><td></td><td>OC</td><td>OC</td><td>OC</td><td>N</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Itens do Documento – Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</td><td>D510</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O (Se existir D500)</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Terminal Faturado</td><td>D530</td><td>3</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico do Documento (códigos 21 e 22)</td><td>D590</td><td>3</td><td>1:N</td><td></td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td><td>N</td><td>O(Se existir D500)</td><td>O(Se existir D500)</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D600</td><td>2</td><td>V</td><td></td><td>N</td><td>N</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Itens do Documento Consolidado (códigos 21 e 22)</td><td>D610</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O (Se existir D600)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D690</td><td>3</td><td>1:N</td><td></td><td>N</td><td>N</td><td>N</td><td>O(Se existir D600)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</td><td>D695</td><td>2</td><td>V</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro Analítico dos Documentos (códigos 21 e 22)</td><td>D696</td><td>3</td><td>1:N</td><td></td><td>N</td><td>O(Se existir D695)</td><td>N</td><td>O(Se existir D695)</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Registro de informações de outras UFs, relativamente aos serviços “não-medidos” de televisão por assinatura via satélite</td><td>D697</td><td>4</td><td>1:N</td><td></td><td>N</td><td>OC</td><td>N</td><td>OC</td><td>N</td><td>N</td></tr>
<tr><td>D</td><td>Encerramento do Bloco D</td><td>D990</td><td>1</td><td>1</td><td></td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

“;

4\. tabela 2.6.1.8 - Bloco 1:

“2.6.1.8 - Bloco 1

| Bloco | Descrição | Registro | Nível | Ocorrência | Obrigatoriedade do registro (Todos contribuintes) |
| --- | --- | --- | --- | --- | --- |
| 1 | Abertura do Bloco 1 | 1001 | 1 | 1 | O |
| 1 | Obrigatoriedade de registros do Bloco 1 | 1010 | 2 | 1 | O |
| 1 | Registro de Informações sobre Exportação | 1100 | 2 | V | OC |
| 1 | Documentos Fiscais de Exportação | 1105 | 3 | 1:N | OC |
| 1 | Operações de Exportação Indireta - Mercadorias de terceiros | 1110 | 4 | 1:N | OC |
| 1 | Controle de Créditos Fiscais - ICMS | 1200 | 2 | V | OC |
| 1 | Utilização de Créditos Fiscais - ICMS | 1210 | 3 | 1:N | OC |
| 1 | Movimentação diária de combustíveis | 1300 | 2 | V | OC |
| 1 | Movimentação diária de combustíveis por tanque | 1310 | 3 | 1:N | O(Se existir 1300) |
| 1 | Volume de vendas | 1320 | 4 | 1:N | OC |
| 1 | Bombas | 1350 | 2 | V | O(Se existir 1300) |
| 1 | Lacres das bombas | 1360 | 3 | 1:N | O(Se existir 1300) |
| 1 | Bicos da bomba | 1370 | 3 | 1:N | O(Se existir 1300) |
| 1 | Controle de produção de Usina | 1390 | 2 | V | OC |
| 1 | Produção diária da usina | 1391 | 3 | 1:1 | OC |
| 1 | Informação sobre Valor Agregado | 1400 | 2 | V | OC |
| 1 | Nota fiscal/Conta de energia elétrica (código 06) - Operações Interestaduais | 1500 | 2 | V | OC |
| 1 | Itens do documento Nota fiscal/Conta de energia elétrica (código 06) | 1510 | 3 | 1:N | OC |
| 1 | Total das operações com cartão de crédito e/ou débito | 1600 | 2 | V | OC |
| 1 | Documentos fiscais utilizados | 1700 | 2 | V | OC |
| 1 | Documentos fiscais cancelados/inutilizados | 1710 | 3 | 1:N | OC |
| 1 | DCTA - Demonstrativo de crédito do ICMS sobre transporte aéreo | 1800 | 2 | 1 | OC |
| 1 | Indicador de sub-apuração do ICMS | 1900 | 2 | V | OC |
| 1 | Período da sub-apuração do ICMS | 1910 | 3 | 1:N | OC |
| 1 | Sub-apuração do ICMS | 1920 | 4 | 1:1 | OC |
| 1 | Ajuste/benefício/incentivo da sub-apuração do ICMS | 1921 | 5 | 1:N | OC |
| 1 | Informações adicionais dos ajustes da sub-apuração do ICMS | 1922 | 6 | 1:N | OC |
| 1 | Informações adicionais dos ajustes da sub-apuração do ICMS - Identificação dos documentos fiscais | 1923 | 6 | 1:N | OC |
| 1 | Informações adicionais da sub-apuração do ICMS - Valores declaratórios | 1925 | 5 | 1:N | OC |
| 1 | Obrigações do ICMS a recolher - Operações referentes à sub-apuração do ICMS | 1926 | 5 | 1:N | OC |
| 1 | Encerramento do Bloco 1 | 1990 | 1 | 1 | O |

“.

**Art. 2º.** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, exceto para o art 1º, inciso II, alinea “a”, que produz efeitos a partir de 1º de abril de 2017.

MANUEL DOS ANJOS MARQUES TEIXEIRA
