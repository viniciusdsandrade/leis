---
titulo: "Ato COTEPE/ICMS nº 41, de 14 de setembro de 2011"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "41"
data: 2011-09-14
ementa: "Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 20.09.11"
data_publicacao: "2011-09-20"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2011/ac041_11"
sha256_html_fonte: "8a7c6a288a55c586f6817f70a567028fab63e6144e441abdbc552b5b2fd593ff"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 41, de 14 de setembro de 2011

ATO COTEPE/ICMS 41, DE 14 DE SETEMBRO DE 2011

· Publicado no DOU de 20.09.11

Altera o Ato COTEPE/ICMS 09/08, que dispõe sobre as especificações técnicas para a geração de arquivos da Escrituração Fiscal Digital - EFD a que se refere a cláusula quarta do Ajuste SINIEF 02/09.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso das atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 146ª reunião ordinária, realizada nos dias 13 a 15 de setembro de 2011, em Brasília, DF, aprovou as seguintes alterações no Ato COTEPE/ICMS 09/08, de 18 de abril de 2008:

**Art. 1º** O parágrafo único do art. 1º do Ato COTEPE/ICMS 09/08 , passa a vigorar com a seguinte redação:

“Parágrafo único. Deverão ser observadas as orientações do Guia Prático da Escrituração Fiscal Digital – versão 2.0.6, publicado no Portal Nacional do Sistema Público de Escrituração Digital (SPED), que terá como chave de codificação digital a seqüência “fcd1dbb406c09bb334d31f4955531a2e”, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5”.

**Art. 2º** Alterar o Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE ICMS nº 09/08, que passa a vigorar com a seguinte redação:

**I.** Tabela 3.1.1 – Tabela de versão do Leiaute:

| Código | Versão | Leiaute instituído por | Obrigatoriedade (Início) |
| --- | --- | --- | --- |
| 001 | 100 | Ato COTEPE | 01/01/2008 |
| 002 | 101 | Ato COTEPE | 01/01/2009 |
| 003 | 102 | Ato COTEPE | 01/01/2010 |
| 004 | 103 | Ato COTEPE | 01/01/2011 |
| 005 | 104 | Ato COTEPE | 01/01/2012 |

**II.** A quantidade de caracteres do campo 08 - FONE e do campo 09 – Fax do registro 0005 – Dados complementares da entidade, do campo 11 – FONE e do campo 12 – FAX do registro 0100 – Dados do contabilista para tamanho igual a “011”;

**III.** O tamanho dos campos 27 - ALIQ\_PIS e 33 - ALIQ\_COFINS, ambos do registro C170 - Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55) para “008”;

**IV** . A quantidade de casas decimais dos campos 27 - ALIQ\_PIS e 33 - ALIQ\_COFINS, ambos do registro C170 - Complemento de Documento - Itens do Documento (código 01, 1B, 04 e 55), para tamanho igual a “04”;

**V.** A descrição do campo 03 - DESCR\_COMPL\_AJ do registro C197 para “Descrição complementar do ajuste do documento fiscal”;

**VI.** Os títulos dos registros E116 e E250 para “Obrigações do ICMS recolhido ou a Recolher – Operações próprias” e “Obrigações do ICMS recolhido ou a Recolher – Substituição Tributária”, respectivamente.

**Art. 3º** Alterar o Manual de Orientação do Leiaute da Escrituração Fiscal Digital – EFD, Anexo Único do Ato COTEPE ICMS 09/08, que passa a vigorar com a seguinte redação:

**I.** Inclusão no leiaute o registro D195:

**REGISTRO D195** : OBSERVAÇOES DO LANÇAMENTO FISCAL

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "D195" | C | 004 | - |
| 02 | COD\_OBS | Código da observação do lançamento fiscal (campo 02 do Registro 0460) | C | 006 | - |
| 03 | TXT\_COMPL | Descrição complementar do código de observação. | C | - | - |

Observações:

Nível hierárquico - 4

Ocorrência - 1:N

**II** . Inclusão no leiaute o registro D197:

**REGISTRO D197** : OUTRAS OBRIGAÇÕES TRIBUTÁRIAS, AJUSTES E INFORMAÇÕES DE VALORES PROVENIENTES DE DOCUMENTO FISCAL.

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "D197" | C | 004 |  |
| 02 | COD\_AJ | Código do ajustes/benefício/incentivo, conforme tabela indicada no item 5.3. | C | 010\* |  |
| 03 | DESCR\_COMPL\_AJ | Descrição complementar do ajuste do documento fiscal | C |  |  |
| 04 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | 060 |  |
| 05 | VL\_BC\_ICMS | Base de cálculo do ICMS ou do ICMS ST | N | - | 02 |
| 06 | ALIQ\_ICMS | Alíquota do ICMS | N | 006 | 02 |
| 07 | VL\_ICMS | Valor do ICMS ou do ICMS ST | N | - | 02 |
| 08 | VL\_OUTROS | Outros valores | N | - | 02 |

Observações:

Nível hierárquico - 5

Ocorrência - 1:N

**III.** O leiaute do registro H005 para:

REGISTRO H005: Totais do Inventário

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "H005" | C | 004 | - |
| 02 | DT\_INV | Data do inventário | N | 008\* | - |
| 03 | VL\_INV | Valor total do estoque | N | - | 02 |
| 04 | MOT\_INV | Informe o motivo do Inventário:<br>01 – No final no período;<br>02 – Na mudança de forma de tributação da mercadoria (ICMS);<br>03 – Na solicitação da baixa cadastral, paralisação temporária e outras situações;<br>04 – Na alteração de regime de pagamento – condição do contribuinte;<br>05 – Por determinação dos fiscos. | C | 002\* | - |

Nível hierárquico - 2

Ocorrência - um (por data e por motivo).

**IV.** Inclusão do registro H020 – Informação complementar do Inventário, com o seguinte leiaute:

REGISTRO H020: Informação complementar do Inventário.

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "H020" | C | 004 | - |
| 02 | CST\_ICMS | Código da Situação Tributária referente ao ICMS, conforme a Tabela indicada no item 4.3.1 | N | 003\* | - |
| 03 | BC\_ICMS | Informe a base de cálculo do ICMS | N | - | 02 |
| 04 | VL\_ICMS | Informe o valor do ICMS a ser debitado ou creditado | N |  | 02 |

Obs.: O registro é obrigatório quando o motivo do inventário, informado no campo MOV\_INV do registro H005 for de “02” a “05”.

Nível hierárquico - 4

Ocorrência – 1:N

**V.** Inclusão do registro 1010 – Obrigatoriedade de registros do Bloco 1, com o seguinte leiaute:

REGISTRO 1010: Obrigatoriedade de registros do Bloco 1

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1010" | C | 004\* | - |
| 02 | IND\_EXP | Reg. 1100 - Ocorreu averbação (conclusão) de exportação no período:<br>S – Sim<br>N - Não | C | 001\* | - |
| 03 | IND\_CCRF | Reg 1200 – Existem informações acerca de créditos de ICMS a serem controlados, definidos pela Sefaz:<br>S – Sim<br>N - Não | C | 001\* | - |
| 04 | IND\_COMB | Reg. 1300 – É comercio varejista de combustíveis:<br>S – Sim<br>N - Não | C | 001\* | - |
| 05 | IND\_USINA | Reg. 1390 – Usinas de açúcar e/álcool – O estabelecimento é produtor de açúcar e/ou álcool carburante:<br>S – Sim<br>N - Não | C | 001\* | - |
| 06 | IND\_VA | Reg 1400 – Existem informações a serem prestadas neste registro e o registro é obrigatório em sua Unidade da Federação:<br>S – Sim;<br>N - Não | C | 001\* | - |
| 07 | IND\_EE | Reg 1500 - A empresa é distribuidora de energia e ocorreu fornecimento de energia elétrica para consumidores de outra UF:<br>S – Sim;<br>N - Não | C | 001\* | - |
| 08 | IND\_CART | Reg 1600 - Realizou vendas com Cartão de Crédito ou de débito:<br>S – Sim;<br>N - Não | C | 001\* | - |
| 09 | IND\_FORM | Reg. 1700 - É obrigatório em sua unidade da federação o controle de utilização de documentos fiscais em papel:<br>S – Sim<br>N - Não | C | 001\* | - |
| 10 | IND\_AER | Reg 1800 – A empresa prestou serviços de transporte aéreo de cargas e de passageiros:<br>S – Sim<br>N - Não | C | 001\* | - |

Obs.:

Nível hierárquico - 2

Ocorrência – 1:1

**VI.** Inclusão do registro 1390 – Controle de produção de usina e do registro 1391 – Produção diária da usina, com os seguintes leiautes:

Registro 1390 – CONTROLE DE PRODUÇÃO DE USINA

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1390" | C | 004 | - |
| 02 | COD\_PROD | Código do produto:<br>01 – Álcool Etílico Hidratado Carburante<br>02 - Álcool Etílico Anidro Carburante<br>03 – Açúcar | N | 002\* | - |

Observações:

Nível hierárquico - 2

Ocorrência – 1:N

**Registro 1391 - PRODUÇÃO DIÁRIA DA USINA**

| Nº | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "1391" | C | 004 | - |
| 02 | DT\_REGISTRO | Data de produção (DDMMAAAA) | C | 008\* | - |
| 03 | QTD\_MOID | Quantidade de cana esmagada (toneladas) | N | - | 02 |
| 04 | ESTQ\_INI | Estoque inicial (litros / Kg) | N | - | 02 |
| 05 | QTD\_PRODUZ | Quantidade produzida (litros / Kg) | N | - | 02 |
| 06 | ENT\_ANID\_HID | Entrada de álcool anidro decorrente da transformação do álcool hidratado ou<br>Entrada de álcool hidratado decorrente da transformação do álcool anidro (litros) | N | - | 02 |
| 07 | OUTR\_ENTR | Outras entradas (litros / Kg) | N | - | 02 |
| 08 | PERDA | Evaporação ( litros ) ou Quebra de peso (Kg) | N | - | 02 |
| 09 | CONS | Consumo (litros) | N | - | 02 |
| 10 | SAI\_ANI\_HID | Saída para transformação (litros). | N | - | 02 |
| 11 | SAÍDAS | Saídas (litros / Kg) |  |  |  |
| 12 | ESTQ\_FIN | Estoque final (litros / Kg) | N | - | 02 |
| 13 | ESTQ\_INI\_MEL | Estoque inicial de mel residual (Kg) | N | - | 02 |
| 14 | PROD\_DIA\_MEL | Produção de mel residual (Kg) | N | - | 02 |
| 15 | UTIL\_MEL | Mel residual utilizado (Kg) | N | - | 02 |
| 16 | PROD\_ALC\_MEL | Produção de álcool (litros) proveniente do mel residual. | N | - | 02 |
| 17 | OBS | Observações | C | - | - |

Observações:

Nível hierárquico - 3

Ocorrência – 1:1

**VII.** Item 2.6.1.3 - Bloco D da tabela Registros dos Blocos para:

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
<tr><td>D</td><td>Registro de informações de outras UFs, relativamente aos serviços “não-medidos” de televisão por assinatura via satélite</td><td>D697</td><td>4</td><td>1:N</td><td>N</td><td>OC</td><td>N</td><td>OC</td></tr>
<tr><td>D</td><td>Encerramento do Bloco D</td><td>D990</td><td>1</td><td>1</td><td>O</td><td>O</td><td>O</td><td>O</td></tr>
</table>

**VIII.** Item 2.6.1.6 - Bloco H da tabela Registros dos Blocos para:

| Bloco | Descrição | Registro | Nível | Ocorrência | Obrigatoriedade do registro (Todos contribuintes) |
| --- | --- | --- | --- | --- | --- |
| H | Abertura do Bloco H | H001 | 1 | 1 | O |
| H | Totais do Inventário | H005 | 2 | V | OC |
| H | Inventário | H010 | 3 | 1:N | OC |
| H | Informação complementar do Inventário | H020 | 4 | 1.N | OC |
| H | Encerramento do Bloco H | H990 | 1 | 1 | O |

**VI.** Item 2.6.1.7 - Bloco 1 da tabela Registros dos Blocos para:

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
| 1 | Movimentação diária de combustíveis por tanque | 1310 | 3 | 1:N | OC |
| 1 | Volume de vendas | 1320 | 4 | 1:N | OC |
| 1 | Bombas | 1350 | 2 | V | OC |
| 1 | Lacres das bombas | 1360 | 3 | 1:N | OC |
| 1 | Bicos da bomba | 1370 | 3 | 1:N | OC |
| 1 | Controle de produção de Usina | 1390 | 2 | V | OC |
| 1 | Produção diária da usina | 1391 | 3 | 1:1 | OC |
| 1 | Informação sobre Valor Agregado | 1400 | 2 | V | OC |
| 1 | Nota fiscal/Conta de energia elétrica (código 06) - Operações Interestaduais | 1500 | 2 | 1:N | OC |
| 1 | Itens do documento Nota fiscal/Conta de energia elétrica (código 06) | 1510 | 3 | 1:N | OC |
| 1 | Total das operações com cartão de crédito e/ou débito | 1600 | 2 | V | OC |
| 1 | Documentos fiscais utilizados | 1700 | 2 | V | OC |
| 1 | Documentos fiscais cancelados/inutilizados | 1710 | 3 | 1:N | OC |
| 1 | DCTA - Demonstrativo de crédito do ICMS sobre transporte aéreo | 1800 | 2 | 1:1 | OC |
| 1 | Indicador de sub-apuração do ICMS | 1900 | 2 | V | OC |
| 1 | Período da sub-apuração do ICMS | 1910 | 3 | 1:N | OC |
| 1 | Sub-apuração do ICMS | 1920 | 4 | 1:1 | OC |
| 1 | Ajuste/benefício/incentivo da sub-apuração do ICMS | 1921 | 5 | 1:N | OC |
| 1 | Informações adicionais dos ajustes da sub-apuração do ICMS | 1922 | 6 | 1:N | OC |
| 1 | Informações adicionais dos ajustes da sub-apuração do ICMS - Identificação dos documentos fiscais | 1923 | 6 | 1N | OC |
| 1 | Informações adicionais da sub-apuração do ICMS - Valores declaratórios | 1925 | 5 | 1:N | OC |
| 1 | Obrigações do ICMS a recolher - Operações referentes à sub-apuração do ICMS | 1926 | 5 | 1:N | OC |
| 1 | Encerramento do Bloco 1 | 1990 | 1 | 1 | O |

**Art. 4º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, exceto o art. 2° que passa a vigorar a partir de 01 de janeiro de 2012 e o art. 3° que passa a vigorar a partir de 01 de julho de 2012.

MANUEL DOS ANJOS MARQUES TEIXEIRA
