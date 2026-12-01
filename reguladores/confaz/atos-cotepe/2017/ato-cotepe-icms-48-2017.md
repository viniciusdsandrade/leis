---
titulo: "Ato COTEPE/ICMS nº 48, de 24 de agosto de 2017"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "48"
data: 2017-08-24
ementa: "Altera o Ato COTEPE ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital – EFD."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 28.08.2017"
data_publicacao: "2017-08-28"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2017/ato-cotepe-icms-48-17"
sha256_html_fonte: "2b3a99e0b001fea61203bae828360986ac5dd601812f9d807bae1ec7efd7ce3b"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 48, de 24 de agosto de 2017

ATO COTEPE/ICMS 48, DE 24 DE AGOSTO DE 2017

Publicado no DOU de 28.08.2017

Retificado no DOU de 16.11.17

Altera o Ato COTEPE ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital – EFD.

O **Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ**, no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS – COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 272ª Reunião Extraordinária, realizada no dia 24 de agosto de 2017, em Brasília, DF, decidiu:

**Art. 1º** Os dispositivos a seguir indicados do Ato COTEPE/ICMS 09/08, de 18 de abril de 2008, passam a vigorar com as seguintes redações:

I - o parágrafo único do art. 1º:

“Parágrafo único. A partir de primeiro de janeiro de 2018, deverão ser observadas as regras de escrituração e de validação do Guia Prático da Escrituração Fiscal Digital – EFD ICMS/IPI, versão 2.0.21, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a sequência “65DDB0D3662B800C5E3B63BC3638ED07”, obtida com a aplicação do algoritmo MD5 - "Message Digest 5”.";

II – do Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD ICMS IPI, Anexo Único:

a) do Registro D100:

1\. o nome:

“REGISTRO D100: NOTA FISCAL DE SERVIÇO DE TRANSPORTE (CÓDIGO 07) E CONHECIMENTOS DE TRANSPORTE RODOVIÁRIO DE CARGAS (CÓDIGO 08), CONHECIMENTOS DE TRANSPORTE DE CARGAS AVULSO (CÓDIGO 8B), AQUAVIÁRIO DE CARGAS (CÓDIGO 09), AÉREO (CÓDIGO 10), FERROVIÁRIO DE CARGAS (CÓDIGO 11), MULTIMODAL DE CARGAS (CÓDIGO 26), NOTA FISCAL DE TRANSPORTE FERROVIÁRIO DE CARGA (CÓDIGO 27), CONHECIMENTO DE TRANSPORTE ELETRÔNICO – CT-e (CÓDIGO 57), CONHECIMENTO DE TRANSPORTE ELETRÔNICO PARA OUTROS SERVIÇOS - CT-e OS (CÓDIGO 67) e BILHETE DE PASSAGEM ELETRÔNICO (CÓDIGO 63)”;

2\. a descrição do Campo 10:

“Chave do Conhecimento de Transporte Eletrônico ou do Bilhete de Passagem Eletrônico”;

3\. a descrição do Campo 13:

“Tipo de Conhecimento de Transporte Eletrônico conforme definido no Manual de Integração do CT-e ou do Bilhete de Passagem Eletrônico conforme definido no Manual de Integração do BP-e”;

4\. a descrição do Campo 14:

“Chave do CT-e de referência cujos valores foram complementados (opção “1” do campo anterior) ou cujo débito foi anulado (opção “2” do campo anterior). ou do Bilhete de Passagem Eletrônico substituído.”;

b) do Registro 1100:

1\. a descrição do campo 02 (IND\_DOC):

“Informe o tipo de documento:

0 – Declaração de Exportação;

1 - Declaração Simplificada de Exportação.

2 – Declaração Única de Exportação”;

2\. o tamanho do campo 03 (NRO\_DE) para 14;

3\. o tipo do campo 03 (NRO\_DE) para C;

c) a descrição do campo 19 (COD\_MOT\_RES) do Registro C176:

“Código do motivo do ressarcimento

1 – Venda para outra UF;

2 – Saída amparada por isenção ou não incidência;

3 – Perda ou deterioração;

4 – Furto ou roubo;

5- Exportação

9 - Outros”;

d) a descrição do campo 17 (IND\_FRT) do Registro C100

<table><tbody><tr><td rowspan="3"> <p>17</p> </td> <td rowspan="3"> <p>IND_FRT</p> </td> <td> <p>Indicador do tipo do frete:</p> <p>0- Por conta de terceiros;</p> <p>1- Por conta do emitente;</p> <p>2- Por conta do destinatário;</p> <p>9- Sem cobrança de frete.</p> </td> <td rowspan="3"> <p>C</p> </td> <td rowspan="3"> <p>001*</p> </td> <td rowspan="3"> <p>-</p> </td> <td rowspan="3"> <p>O</p> </td> <td rowspan="3"> <p>O</p> </td> </tr><tr><td> <p>Obs.: A partir de 01/01/2012 passará a ser:</p> <p>Indicador do tipo do frete:</p> <p>0- Por conta do emitente;</p> <p>1- Por conta do destinatário/remetente;</p> <p>2- Por conta de terceiros;</p> <p>9- Sem cobrança de frete.</p> </td> </tr><tr><td> <p>Obs.: A partir de 01/01/2018 passará a ser:</p> <p>Indicador do tio de frete:</p> <p>0=Contratação do Frete por conta do Remetente (CIF);</p> <p>1=Contratação do Frete por conta do Destinatário (FOB);</p> <p>2=Contratação do Frete por conta de Terceiros;</p> <p>3=Transporte Próprio por conta do Remetente;</p> <p>4=Transporte Próprio por conta do Destinatário;</p> <p>9=Sem Ocorrência de Transporte.</p> </td> </tr></tbody></table>

e) do Bloco E:

1\. a descrição do campo 03 do Registro E530:

“Indicador da origem do documento vinculado ao ajuste:

0 - Processo Judicial;

1 - Processo Administrativo;

2 - PER/DCOMP;

3 – Documento Fiscal

9 – Outros.”

2\. a obrigatoriedade do campo 05 do Registro E530 para “O”;

f) do Bloco K:

1\. o nome e a descrição do campo 05 do Registro K220:

<table><tbody><tr><td> <p>05</p> </td> <td> <p>QTD_ORI</p> </td> <td> <p>Quantidade movimentada do item de origem</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

3\. o nome do Registro K270:

“**REGISTRO K270**: CORREÇÃO DE APONTAMENTO DOS REGISTROS K210, K220, K230, K250, K260, K291, K292, K301 E K302”;

4\. a descrição do campo 08 do Registro K270:

“1 - correção de apontamento de produção e/ou consumo relativo aos Registros K230/K235;

2 - correção de apontamento de produção e/ou consumo relativo aos Registros K250/K255;

3 - correção de apontamento de desmontagem e/ou consumo relativo aos Registros K210/K215;

4 - correção de apontamento de reprocessamento/reparo e/ou consumo relativo aos Registros K260/K265;

5 - correção de apontamento de movimentação interna relativo ao Registro K220.

6 – correção de apontamento de produção relativo ao Registro K291;

7 – correção de apontamento de consumo relativo ao Registro K292;

8 – correção de apontamento de produção relativo ao Registro K301;

9 – correção de apontamento de consumo relativo ao Registro K302.”;

g) as seguintes tabelas:

1\. item 3.1.1 - da Tabela Versão do Leiaute:

<table><tbody><tr><td> <p>Código</p> </td> <td> <p>Versão</p> </td> <td> <p>Leiaute instituído por</p> </td> <td> <p>Obrigatoriedade (Início)</p> </td> </tr><tr><td> <p>001</p> </td> <td> <p>100</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2008</p> </td> </tr><tr><td> <p>002</p> </td> <td> <p>101</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2009</p> </td> </tr><tr><td> <p>003</p> </td> <td> <p>102</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2010</p> </td> </tr><tr><td> <p>004</p> </td> <td> <p>103</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2011</p> </td> </tr><tr><td> <p>005</p> </td> <td> <p>104</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2012</p> </td> </tr><tr><td> <p>006</p> </td> <td> <p>105</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/07/2012</p> </td> </tr><tr><td> <p>007</p> </td> <td> <p>106</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2013</p> </td> </tr><tr><td> <p>008</p> </td> <td> <p>107</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2014</p> </td> </tr><tr><td> <p>009</p> </td> <td> <p>108</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2015</p> </td> </tr><tr><td> <p>010</p> </td> <td> <p>109</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2016</p> </td> </tr><tr><td> <p>011</p> </td> <td> <p>110</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2017</p> </td> </tr><tr><td> <p>012</p> </td> <td> <p>111</p> </td> <td> <p>Ato COTEPE</p> </td> <td> <p>01/01/2018</p> </td> </tr></tbody></table>

2\. item 2.6.1.7 - Bloco K:

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do bloco (Todos os contribuintes)</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Abertura do Bloco K</p> </td> <td> <p>K001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Período de Apuração do ICMS/IPI</p> </td> <td> <p>K100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Estoque Escriturado</p> </td> <td> <p>K200</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Desmontagem de mercadorias – Item de Origem</p> </td> <td> <p>K210</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Desmontagem de mercadorias – Item de Destino</p> </td> <td> <p>K215</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Outras Movimentações Internas entre Mercadorias</p> </td> <td> <p>K220</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Itens Produzidos</p> </td> <td> <p>K230</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Insumos Consumidos</p> </td> <td> <p>K235</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Industrialização Efetuada por Terceiros – Itens Produzidos</p> </td> <td> <p>K250</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Industrialização em Terceiros – Insumos Consumidos</p> </td> <td> <p>K255</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Reprocessamento/Reparo de Produto/Insumo</p> </td> <td> <p>K260</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Reprocessamento/Reparo – Mercadorias Consumidas e/ou Retornadas</p> </td> <td> <p>K265</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Correção de Apontamento dos Registros K210, K220, K230, K250, K260, K291, K292, K301 e K302</p> </td> <td> <p>K270</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Correção de Apontamento e Retorno de Insumos dos Registros K215, K220, K235, K255 e K265</p> </td> <td> <p>K275</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Correção de Apontamento – Estoque Escriturado</p> </td> <td> <p>K280</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Ordem de Produção</p> </td> <td> <p>K290</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Itens Produzidos</p> </td> <td> <p>K291</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Insumos Consumidos</p> </td> <td> <p>K292</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Industrialização Efetuada por Terceiros</p> </td> <td> <p>K300</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Industrialização Efetuada por Terceiros – Itens Produzidos</p> </td> <td> <p>K301</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Produção Conjunta – Industrialização Efetuada por Terceiros – Insumos Consumidos</p> </td> <td> <p>K302</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>K</p> </td> <td> <p>Encerramento do Bloco K</p> </td> <td> <p>K990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

3\. item 2.6.1.3 – Bloco D:

<table><tbody><tr><td colspan="6" rowspan="2"> <p> </p> </td> <td colspan="6"> <p>Obrigatoriedade do registro</p> </td> </tr><tr><td colspan="2"> <p>Perfil A</p> </td> <td colspan="2"> <p>Perfil B</p> </td> <td colspan="2"> <p>Perfil C</p> </td> </tr><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p> </p> </td> <td> <p>Entrada</p> </td> <td> <p>Saída</p> </td> <td> <p>Entrada</p> </td> <td> <p>Saída</p> </td> <td> <p>Entrada</p> </td> <td> <p>Saída</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Abertura do Bloco D</p> </td> <td> <p>D001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>REGISTRO D100: NOTA FISCAL DE SERVIÇO DE TRANSPORTE (CÓDIGO 07) E CONHECIMENTOS DE TRANSPORTE RODOVIÁRIO DE CARGAS (CÓDIGO 08), CONHECIMENTOS DE TRANSPORTE DE CARGAS AVULSO (CÓDIGO 8B), AQUAVIÁRIO DE CARGAS (CÓDIGO 09), AÉREO (CÓDIGO 10), FERROVIÁRIO DE CARGAS (CÓDIGO 11), MULTIMODAL DE CARGAS (CÓDIGO 26), NOTA FISCAL DE TRANSPORTE FERROVIÁRIO DE CARGA (CÓDIGO 27), CONHECIMENTO DE TRANSPORTE ELETRÔNICO – CT-e (CÓDIGO 57) E CONHECIMENTO DE TRANSPORTE ELETRÔNICO PARA OUTROS SERVIÇOS - CT-e OS (CÓDIGO 67) e BILHETE DE PASSAGEM ELETRÔNICO (CÓDIGO 63).</p> </td> <td> <p>D100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Informação complementar dos documentos fiscais quando das prestações   interestaduais destinadas  a   consumidor final não contribuinte - EC 87/15 (Código 57 e 67)</p> </td> <td> <p>D101</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do documento - Nota Fiscal de Serviços de Transporte (código 07)</p> </td> <td> <p>D110</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento da Nota Fiscal de Serviços de Transporte (código 07)</p> </td> <td> <p>D120</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Rodoviário de Cargas (código 08) e Conhecimento de Transporte de Cargas Avulso (Código 8B)</p> </td> <td> <p>D130</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> <p> </p> <p> </p> </td> <td> <p> </p> <p> </p> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Aquaviário de Cargas (código 09)</p> </td> <td> <p>D140</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Aéreo de Cargas (código 10)</p> </td> <td> <p>D150</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Carga Transportada  (CÓDIGO 08, 8B, 09, 10, 11, 26 E 27)</p> </td> <td> <p>D160</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</p> </td> <td> <p>N</p> </td> <td> <p>O ( Se modelo diferente de “07” e não existir CFOP (D190) = 5359 ou 6359)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Local de Coleta e Entrega (códigos 08, 8B, 09, 10, 11 e 26)</p> </td> <td> <p>D161</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Identificação dos documentos fiscais (código 08,8B, 09,10,11,26 e 27)</p> </td> <td> <p>D162</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento do Conhecimento Multimodal de Cargas (código 26)</p> </td> <td> <p>D170</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D100)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Modais (código 26)</p> </td> <td> <p>D180</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27, 57 e 67)</p> </td> <td> <p>D190</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> <p> </p> <p> </p> </td> <td> <p> </p> <p> </p> <p> </p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> <td> <p>O(Se existir D100)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Observações do lançamento (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</p> </td> <td> <p>D195</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Outras obrigações tributárias, ajustes e informações de valores provenientes do documento fiscal.</p> </td> <td> <p>D197</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos bilhetes consolidados de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</p> </td> <td> <p>D300</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos cancelados dos Bilhetes de Passagem Rodoviário (código 13), de Passagem Aquaviário (código 14), de Passagem e Nota de Bagagem (código 15) e de Passagem Ferroviário (código 16)</p> </td> <td> <p>D301</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos Bilhetes (código 13, código 14, código 15 e código 16)</p> </td> <td> <p>D310</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D300)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D300)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Equipamento ECF (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D350</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Redução Z (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D355</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>PIS E COFINS totalizados no dia (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D360</p> </td> <td> <p>4</p> </td> <td> <p>1:1</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro dos Totalizadores Parciais da Redução Z (Códigos 2E, 13, 14, 15 e 16)</p> </td> <td> <p>D365</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos documentos informados (Códigos 13, 14, 15, 16 E 2E)</p> </td> <td> <p>D370</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350 e COD_TOT_PAR(D365)= xxTnnnn ou Tnnnn ou Fn ou In ou Nn)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro analítico do movimento diário (Códigos 13, 14, 15, 16 E 2E)</p> </td> <td> <p>D390</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D350)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Resumo do Movimento Diário (código 18)</p> </td> <td> <p>D400</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D410</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D411</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Complemento dos Documentos Informados (Códigos 13, 14, 15 e 16)</p> </td> <td> <p>D420</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D400)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do Documento – Nota Fiscal de Serviço de Comunicação (código 21) e Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D500)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Terminal Faturado</p> </td> <td> <p>D530</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico do Documento (códigos 21 e 22)</p> </td> <td> <p>D590</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D500)</p> </td> <td> <p>O(Se existir D500)</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D600</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Itens do Documento Consolidado (códigos 21 e 22)</p> </td> <td> <p>D610</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O (Se existir D600)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (códigos 21 e 22)</p> </td> <td> <p>D690</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D600)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Consolidação da Prestação de Serviços - Notas de Serviço de Comunicação (código 21) e de Serviço de Telecomunicação (código 22)</p> </td> <td> <p>D695</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro Analítico dos Documentos (códigos 21 e 22)</p> </td> <td> <p>D696</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D695)</p> </td> <td> <p>N</p> </td> <td> <p>O(Se existir D695)</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Registro de informações de outras UFs, relativamente aos serviços “não-medidos” de televisão por assinatura via satélite</p> </td> <td> <p>D697</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p> </p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>OC</p> </td> <td> <p>N</p> </td> <td> <p>N</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Encerramento do Bloco D</p> </td> <td> <p>D990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

4\. item 2.6.1.4 - Bloco E:

<table><tbody><tr><td> <p>Bloco</p> </td> <td> <p>Descrição</p> </td> <td> <p>Registro</p> </td> <td> <p>Nível</p> </td> <td> <p>Ocorrência</p> </td> <td> <p>Obrigatoriedade do registro (contribuinte IPI Pernambuco e Distrito Federal)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Abertura do Bloco E</p> </td> <td> <p>E001</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do ICMS</p> </td> <td> <p>E100</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS - Operações Próprias</p> </td> <td> <p>E110</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajuste/Benefício/Incentivo da Apuração do ICMS</p> </td> <td> <p>E111</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS</p> </td> <td> <p>E112</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS - Identificação dos documentos fiscais</p> </td> <td> <p>E113</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>DISPENSADO</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais da Apuração do ICMS - Valores Declaratórios</p> </td> <td> <p>E115</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>DISPENSADO</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Obrigações do ICMS a Recolher - Obrigações Próprias</p> </td> <td> <p>E116</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do ICMS - Substituição Tributária</p> </td> <td> <p>E200</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS - Substituição Tributária</p> </td> <td> <p>E210</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O(Se existir E200)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajuste/Benefício/Incentivo da Apuração do ICMS - Substituição Tributária</p> </td> <td> <p>E220</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS Substituição Tributária</p> </td> <td> <p>E230</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS Substituição Tributária - Identificação dos documentos fiscais</p> </td> <td> <p>E240</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>DISPENSADO</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Obrigações do ICMS a Recolher - Substituição Tributária</p> </td> <td> <p>E250</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do ICMS Diferencial de Alíquota – UF Origem/Destino EC 87/15</p> </td> <td> <p>E300</p> </td> <td> <p>2</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do ICMS Diferencial de Alíquota – UF Origem/Destino EC 87/15</p> </td> <td> <p>E310</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajuste/Benefício/Incentivo da Apuração do ICMS Diferencial de Alíquota – UF Origem/Destino EC 87/1</p> </td> <td> <p>E311</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do ICMS Diferencial de Alíquota – UF Origem/Destino EC 87/15</p> </td> <td> <p>E312</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais da Apuração do ICMS Diferencial de Alíquota – UF Origem/Destino EC 87/15 Identificação dos Documentos Fiscais</p> </td> <td> <p>E313</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>Dispensado</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Obrigações do ICMS recolhido ou a recolher – Diferencial de Alíquota – UF Origem/Destino EC 87/15</p> </td> <td> <p>E316</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Período de Apuração do IPI</p> </td> <td> <p>E500</p> </td> <td> <p>2</p> </td> <td> <p>V</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Consolidação dos Valores de IPI</p> </td> <td> <p>E510</p> </td> <td> <p>3</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Apuração do IPI</p> </td> <td> <p>E520</p> </td> <td> <p>3</p> </td> <td> <p>1:1</p> </td> <td> <p>O(Se existir E500)</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Ajustes da Apuração do IPI</p> </td> <td> <p>E530</p> </td> <td> <p>4</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Informações Adicionais dos Ajustes da Apuração do IPI – Identificação dos Documentos Fiscais (01 e 55)</p> </td> <td> <p>E531</p> </td> <td> <p>5</p> </td> <td> <p>1:N</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Encerramento do Bloco E</p> </td> <td> <p>E990</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

**Art. 2º** Ficam acrescidos os dispositivos a seguir ao Manual de Orientação do leiaute da Escrituração Fiscal Digital – EFD ICMS/IPI, Anexo Único do Ato COTEPE/ICMS 09/08, com as seguintes redações:

a) Do **Bloco K:**

Os seguintes Registros:

“**REGISTRO K290: PRODUÇÃO CONJUNTA – ORDEM DE PRODUÇÃO**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K290"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_INI_OP</p> </td> <td> <p>Data de início da ordem de produção</p> </td> <td> <p>N</p> </td> <td> <p>8</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>DT_FIN_OP</p> </td> <td> <p>Data de conclusão da ordem de produção</p> </td> <td> <p>N</p> </td> <td> <p>8</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>COD_DOC_OP</p> </td> <td> <p>Código de identificação da ordem de produção</p> </td> <td> <p>C</p> </td> <td> <p>30</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO K291: PRODUÇÃO CONJUNTA - ITENS PRODUZIDOS**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K291"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item produzido (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>60</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade de produção acabada</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO K292: PRODUÇÃO CONJUNTA – INSUMOS CONSUMIDOS**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K292"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do insumo/componente consumido (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>60</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade consumida</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO K300: PRODUÇÃO CONJUNTA – INDUSTRIALIZAÇÃO EFETUADA POR TERCEIROS**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K300"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>DT_PROD</p> </td> <td> <p>Data do reconhecimento da produção ocorrida no terceiro</p> </td> <td> <p>N</p> </td> <td> <p>8</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nível hierárquico - 3

Ocorrência – 1:N

**REGISTRO K301: PRODUÇÃO CONJUNTA – INDUSTRIALIZAÇÃO EFETUADA POR TERCEIROS – ITENS PRODUZIDOS**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K301"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item produzido (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>60</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade produzida</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N

**REGISTRO K302: PRODUÇÃO CONJUNTA – INDUSTRIALIZAÇÃO EFETUADA POR TERCEIROS – INSUMOS CONSUMIDOS**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig.</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "K302"</p> </td> <td> <p>C</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do insumo (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>60</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>QTD</p> </td> <td> <p>Quantidade consumida</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

Nível hierárquico - 4

Ocorrência – 1:N”

2\. o campo 06 no Registro K220:

<table><tbody><tr><td> <p>06</p> </td> <td> <p>QTD_DEST</p> </td> <td> <p>Quantidade movimentada do item de destino</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>3</p> </td> <td> <p>O</p> </td> </tr></tbody></table>

b) do **Bloco E:**

1\. o Registro E531:

**REGISTRO E531: INFORMAÇÕES ADICIONAIS DOS AJUSTES DA APURAÇÃO DO IPI – IDENTIFICAÇÃO DOS DOCUMENTOS FISCAIS (01 e 55)**

<table><tbody><tr><td> <p>Nº</p> </td> <td> <p>Campo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Tipo</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Obrig</p> </td> </tr><tr><td> <p>01</p> </td> <td> <p>REG</p> </td> <td> <p>Texto fixo contendo "E531"</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>02</p> </td> <td> <p>COD_PART</p> </td> <td> <p>Código do participante (campo 02 do Registro 0150):</p> <p>- do emitente do documento ou do remetente das mercadorias, no caso de entradas;</p> <p>- do adquirente, no caso de saídas</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>03</p> </td> <td> <p>COD_MOD</p> </td> <td> <p>Código do modelo do documento fiscal, conforme a Tabela 4.1.1</p> </td> <td> <p>C</p> </td> <td> <p>002*</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>04</p> </td> <td> <p>SER</p> </td> <td> <p>Série do documento fiscal</p> </td> <td> <p>C</p> </td> <td> <p>004</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>05</p> </td> <td> <p>SUB</p> </td> <td> <p>Subsérie do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>003</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>06</p> </td> <td> <p>NUM_DOC</p> </td> <td> <p>Número do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>009</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>07</p> </td> <td> <p>DT_DOC</p> </td> <td> <p>Data da emissão do documento fiscal</p> </td> <td> <p>N</p> </td> <td> <p>008*</p> </td> <td> <p>-</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>08</p> </td> <td> <p>COD_ITEM</p> </td> <td> <p>Código do item (campo 02 do Registro 0200)</p> </td> <td> <p>C</p> </td> <td> <p>060</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>09</p> </td> <td> <p>VL_AJ_ITEM</p> </td> <td> <p>Valor do ajuste para a operação/item</p> </td> <td> <p>N</p> </td> <td> <p>-</p> </td> <td> <p>02</p> </td> <td> <p>O</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>CHV_NFE</p> </td> <td> <p>Chave da Nota Fiscal Eletrônica (modelo 55)</p> </td> <td> <p>N</p> </td> <td> <p>044*</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> </tr></tbody></table>

Nível hierárquico - 5

Ocorrência – 1:N

c) Os campos 24 e 25 no Registro D100:

<table><tbody><tr><td> <p>24</p> </td> <td> <p>COD_MUN_ORIG</p> </td> <td> <p>Código do município de origem do serviço, conforme a tabela IBGE (Preencher com 9999999, se Exterior)</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>COD_MUN_DEST</p> </td> <td> <p>Código do município de destino, conforme a tabela IBGE (Preencher com 9999999, se Exterior)</p> </td> <td> <p>N</p> </td> <td> <p>007*</p> </td> <td> <p>-</p> </td> <td> <p>OC</p> </td> <td> <p>OC</p> </td> </tr></tbody></table>

**Art. 3º**. Este ato entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir de:

I - 1º de janeiro de 2019:

a) Itens 3 e 4 da alínea “f” do inciso II do Art. 1º;

b) Item 1 da alínea “a” do Art. 2º;

II – 1º de janeiro de 2018, quanto aos demais dispositivos.

MANUEL DOS ANJOS MARQUES TEIXEIRA

RETIFICAÇÃO

Publicado no DOU de 16.11.2017

No Ato COTEPE/ICMS 48, de 24 de agosto de 2017, publicado no DOU DE 28.08.2017, na seção 1, páginas 20/22:

a) No artigo 1º, inciso II, alínea “e”, item 2,

**onde se lê:** “2. a obrigatoriedade do campo 03 ...”,

**leia-se:** “2. a obrigatoriedade do campo 05 ...”;

b) No artigo 3º, inciso I, alínea “a”,

**onde se lê:** “a) Item 4 do inciso 2 do Art. 1º;”,

**leia-se:** “Itens 3 e 4 da alínea “f” do inciso II do Art. 1º;”.

MANUEL DOS ANJOS MARQUES TEIXEIRA
