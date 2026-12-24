---
titulo: "Ato COTEPE/ICMS nº 52, de 29 de novembro de 2011"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "52"
data: 2011-11-29
ementa: "Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 06.12.11."
data_publicacao: "2011-12-06"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2011/ac052_11"
sha256_html_fonte: "b0d553ad1fdd7ff62c9075d00bc7eea2fb24e7004315a1b48c58f3e470d7fee9"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 52, de 29 de novembro de 2011

ATO COTEPE ICMS 52, DE 29 DE NOVEMBRO DE 2011

· Publicado no DOU de 06.12.11.

· Retificação no DOU de 26.12.11.

Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09.

O **Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 147ª reunião ordinária, realizada nos dias 28 a 30 de novembro de 2011, em Brasília, DF, aprovou as seguintes alterações do Ato COTEPE/ICMS nº 09/08 de 18 de abril de 2008.

**Art. 1º** Alterar o parágrafo único do art. 1º do Ato COTEPE/ICMS 09/08 , inserido pelo Ato Cotepe/ICMS 46/10 , que passa a vigorar com a seguinte redação:

“Parágrafo único. Deverão ser observadas as orientações do Guia Prático da Escrituração Fiscal Digital – versão 2.0.7, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a seqüência “44a328e878fef64441488b84f4090380”, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5”.

**Art. 2º** Alterar o Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE/ICMS nº 09/08 , que passa a vigorar com a seguinte redação:

I. A redação da descrição do campo 13 - IND\_PGTO do registro para C100:

| 13 | IND\_PGTO | Indicador do tipo de pagamento:<br>0- À vista;<br>1- A prazo;<br>2 - Outros | C | 001\* | - |
| --- | --- | --- | --- | --- | --- |

II. A redação da descrição do campo 17 – IND\_FRT do registro D100 para:

| 17 | IND\_FRT | Indicador do tipo do frete:<br>0- Por conta do emitente;<br>1- Por conta do destinatário/remetente;<br>2- Por conta de terceiros;<br>9- Sem cobrança de frete. | C | 001\* | - |
| --- | --- | --- | --- | --- | --- |

III. A obrigatoriedade de apresentação dos registros D410 e D411, nas operações de saídas, perfil B, passando a tabela citada no Item 2.6.1.3 - Bloco D da tabela Registros dos Blocos a ser assim definida:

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
<tr><td>D</td><td>Registro Analítico dos Documentos (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D190</td><td>3</td><td>1:N</td><td>O(Se existirD100)</td><td>O(Se existir D100)</td><td>O(Se existirD100)</td><td>O(Se existirD100)</td></tr>
<tr><td>D</td><td>Observações do lançamento (CÓDIGO 07, 08, 8B, 09, 10, 11, 26, 27 e 57)</td><td>D195</td><td>4</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
<tr><td>D</td><td>Outras obrigações tributárias, ajustes e informações de valores provenientes do documento fiscal.</td><td>D197</td><td>5</td><td>1:N</td><td>OC</td><td>OC</td><td>OC</td><td>OC</td></tr>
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
<tr><td>D</td><td>Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D410</td><td>3</td><td>1:N</td><td>N</td><td>O (Se existir D400)</td><td>N</td><td>O (Se existir D400)</td></tr>
<tr><td>D</td><td>Documentos Cancelados dos Documentos Informados (Códigos 13, 14, 15 e 16)</td><td>D411</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>O (Se existir D400)</td></tr>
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
<tr><td>D</td><td>Registro de informações de outras UFs, relativamente aos serviços “não-medidos” de televisão por assinatura via satélite</td><td>D697</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Encerramento do Bloco D</td><td>D990</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**Art. 3º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, exceto para o art. 2° que passa a vigorar a partir de 1º de julho de 2012.

MANUEL DOS ANJOS MARQUES TEIXEIRA

RETIFICAÇÃO

· Pubicada no DOU de 26.12.11

No Art. 1º do Ato COTEPE/ICMS 52/11, de 29 de novembro de 2011, publicado no DOU de 6 de dezembro de 2011, Seção 1, páginas 22 e 23:

Onde se lê: “ … que terá como chave de codificação digital a seqüência “f2e30919500ea094808fb83f605b1bc0”...”,

leia-se: “ … que terá como chave de codificação digital a seqüência “44a328e878fef64441488b84f4090380”...”.

MANUEL DOS ANJOS MARQUES TEIXEIRA
