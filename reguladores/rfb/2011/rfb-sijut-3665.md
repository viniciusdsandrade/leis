---
titulo: "Ato Declaratório Executivo Cofis nº 11, de 17 de junho de 2011"
orgao: "Coordenação-Geral de Fiscalização"
tipo: "Ato Declaratório Executivo"
numero: "11"
data: "2011-06-17"
revogada: false
evidencia_revogacao: "vigente:true"
vigente_fonte: true
versao_texto: "publicação original — visão original da fonte"
publicacao: "Publicado(a) no DOU de 24/06/2011, página 28"
data_publicacao: "2011-06-24"
fonte: "https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/3665/visao/original"
fonte_api: "https://normasinternet2.receita.fazenda.gov.br/api/consulta-externa/ato/3665/visao/original"
fonte_indice: "https://normas.receita.fazenda.gov.br/api/indexacao/ato/pesquisar"
id_rfb: "3665"
sha256_texto: "b92a0794827ba467cda597afe0d3501b9f27471a9a9a03d84eabe78e0deb000b"
baixado_em: "2026-10-21"
---
# Ato Declaratório Executivo Cofis nº 11, de 17 de junho de 2011

Altera o Manual de Orientação do Leiaute da Escrituração Fiscal Digital da Contribuição para o PIS/Pasep e da Cofins (EFDPIS/Cofins) do Anexo Único do ADE Cofis nº 34, de 28 de outubro de 2010.

O COORDENADOR-GERAL DE FISCALIZAÇÃO, no uso da atribuição que lhe confere o inciso III do art. 290 do Regimento Interno da Secretaria da Receita Federal do Brasil, aprovado pela Portaria MF nº 125, de 04 de março de 2009, e tendo em vista o disposto no

**Art. 1º** O Anexo Único do Ato Declaratório Executivo Cofis nº 34, de 28 de outubro de 2010, passa a vigorar com os ajustes e alterações do Anexo Único deste Ato Declaratório.

**Art. 2º** Este Ato Declaratório entra em vigor na data de sua publicação.

ANTONIO ZOMER

ANEXO ÚNICO

Anexo Único

Altera o Manual de Orientação do Leiaute da Escrituração Fiscal Digital da Contribuição para o PIS/Pasep e da Cofins (EFDPIS/ Cofins) do Anexo Único do ADE Cofis n~~º~~ 34, de 28 de outubro de 2010.

2.6.1- Tabela de Registros e de obrigatoriedade de apresentação - EFD-PIS/Cofins.

2.6.1.3 - Bloco C

<table>
<tr><td rowspan="2">Bloco</td><td rowspan="2">Descrição</td><td rowspan="2">Registro</td><td rowspan="2">Nível</td><td rowspan="2">Ocorrência</td><td rowspan="2">Obrigatoriedade do Registro</td><td colspan="2">Escrituração</td></tr>
<tr><td>Contribuição Social</td><td>Crédito</td></tr>
<tr><td>C</td><td>Consolidação de Documentos Emitidos por ECF (Códigos 02 e2D)</td><td>C490</td><td>3</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento da Consolidação de Documentos Emitidos por ECF (Códigos 02 e 2D) - PIS/PASEP</td><td>C491</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento da Consolidação de Documentos Emitidos por ECF (Códigos 02 e 2D) - COFINS</td><td>C495</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Cupom Fiscal Eletrônico (Código 59)</td><td>C800</td><td>3</td><td>1:N</td><td>OC N(se existir C860)</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento do Cupom Fiscal Eletrônico (Código 59) -PIS/PASEP e COFINS</td><td>C810</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento do Cupom Fiscal Eletrônico (código 59) -PIS/PASEP e COFINS Apurado por Unidade de Medida de Produto</td><td>C820</td><td>4</td><td>1:N</td><td>O (se não existir C810)</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Processo Referenciado</td><td>C830</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Identificação do Equipamento SAT - CF-e</td><td>C860</td><td>3</td><td>1:N</td><td>OC N(se existir C800)</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento do Cupom Fiscal Eletrônico (Código 59) -PIS/PASEP e COFINS</td><td>C870</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Detalhamento do Cupom Fiscal Eletrônico (Código 59) -PIS/PASEP e COFINS Apurado por Unidade de Medida de Produto</td><td>C880</td><td>4</td><td>1:N</td><td>O (se não existir C870)</td><td>S</td><td>N</td></tr>
<tr><td>C</td><td>Processo Referenciado</td><td>C890</td><td>4</td><td>1:N</td><td>OC</td><td>S</td><td>N</td></tr>
</table>

REGISTRO A170: COMPLEMENTO DO DOCUMENTO - ITENS DO DOCUMENTO

<table>
<tr><td>N<del>º</del></td><td>Campo</td><td>Descrição</td><td>Tipo</td><td colspan="2">Tam</td><td>Dec</td></tr>
<tr><td>02</td><td>NUM_ITEM</td><td>Número seqüencial do item no documento fiscal</td><td colspan="2">N</td><td>004</td><td>-</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

REGISTRO C800: CUPOM FISCAL ELETRÔNICO (CÓDIGO 59)

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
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
| 12 | VL\_DESC | Valor total do desconto/exclusão sobre item | N | - | 02 |
| 13 | VL\_MERC | Valor total das mercadorias e serviços | N | - | 02 |
| 14 | VL\_OUT\_DA | Valor de outras desp. Acessórias (acréscimo) | N | - | 02 |
| 15 | VL\_ICMS | Valor do ICMS | N | - | 02 |
| 16 | VL\_PIS\_ST | Valor total do PIS retido por subst. trib. | N | - | 02 |
| 17 | VL\_COFINS\_ST | Valor total da COFINS retido por subst. trib. | N | - | 02 |

Observações:

1\. As operações de vendas com emissão de cupom fiscal eletrônico (código 59) podem ser escrituradas na EFD-PIS/Cofins, de forma individualizada por documento fiscal (Registro C800) ou de forma consolidada (resumos diários) por equipamentos SAT-CF-e (C860), a critério da pessoa jurídica;

2\. Caso a pessoa jurídica opte por escriturar as operações de vendas por CF-e, no Registro C800, não precisa proceder à escrituração do Registro C860 (e registros filhos).

Nível hierárquico - 3

Ocorrência - 1:N

REGISTRO C810: DETALHAMENTO DO CUPOM FISCAL ELETRÔNICO (CÓDIGO 59) - PIS/PASEP E COFINS

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C810" | C | 004\* | - |
| 02 | CFOP | Código fiscal de operação e prestação | N | 004 | - |
| 03 | VL\_ITEM | Valor total dos itens | N | - | 02 |
| 04 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | 060 | - |
| 05 | CST\_PIS | Código da Situação Tributária referente ao PIS/PASEP | N | 002\* | - |
| 06 | VL\_BC\_PIS | Valor da base de cálculo do PIS/PASEP | N |  | 02 |
| 07 | ALIQ\_PIS | Alíquota do PIS/PASEP (em percentual) | N | 008 | 04 |
| 08 | VL\_PIS | Valor do PIS/PASEP | N | - | 02 |
| 09 | CST\_COFINS | Código da Situação Tributária referente a COFINS | N | 002\* | - |
| 10 | VL\_BC\_COFINS | Valor da base de cálculo da COFINS | N |  | 02 |
| 11 | ALIQ\_COFINS | Alíquota da COFINS (em percentual) | N | 008 | 04 |
| 12 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 13 | C O D \_ C TA | Código da conta analítica contábil debitada/creditada | C | 060 | - |

Observações:

1\. Este registro tem por objetivo representar a escrituração do CF-e (código 59) segmentado por CST (CST PIS/Pasep e CST Cofins) ou por item;

2\. No caso do detalhamento do CF-e ser efetuado por item, deve ser gerado um registro para cada item vendido, conforme o código de item cadastrado no Registro 0200;

3\. No caso de ocorrência de venda com CST distintos, deve ser gerado um registro para cada CST. Como também, no caso de a operação tributável incidir a alíquotas distintas;

4\. Os valores escriturados nos campos de bases de cálculo 06 (VL\_BC\_PIS) e 10 (VL\_BC\_COFINS) correspondentes a itens vendidos com CST representativos de receitas tributadas, serão recuperados no Bloco M, para a demonstração das bases de cálculo do PIS/Pasep e da Cofins, nos Campos "VL\_BC\_CONT" dos registros M210 e M610, respectivamente.

Nível hierárquico - 4

Ocorrência - 1:N REGISTRO C820:

DETALHAMENTO DO CUPOM FISCAL ELETRÔNICO (CÓDIGO 59) - PIS/PASEP E COFINS APURADO POR UNIDADE DE MEDIDA DE PRODUTO

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C820" | C | 004\* | - |
| 02 | CFOP | Código fiscal de operação e prestação | N | 004\* | - |
| 03 | VL\_ITEM | Valor total dos itens | N | - | 02 |
| 04 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | 060 | - |
| 05 | CST\_PIS | Código da Situação Tributária referente ao PIS/PASEP | N | 002\* | - |
| 06 | QUANT\_BC\_PIS | Base de cálculo em quantidade - PIS/PASEP | N | - | 03 |
| 07 | ALIQ\_PIS\_QUANT | Alíquota do PIS/PASEP (em reais) | N | - | 04 |
| 08 | VL\_PIS | Valor do PIS/PASEP | N | - | 02 |
| 09 | CST\_COFINS | Código da Situação Tributária referente a COFINS | N | 002\* | - |
| 10 | QUANT\_BC\_COFINS | Base de cálculo em quantidade - COFINS | N | - | 03 |
| 11 | ALIQ\_COFINS\_QUANT | Alíquota da COFINS (em reais) | N | - | 04 |
| 12 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 13 | C O D \_ C TA | Código da conta analítica contábil debitada/creditada | C | 060 | - |

Observações:

1\. Este registro tem por objetivo representar a escrituração do CF-e (código 59) segmentado por CST (CST PIS/Pasep e CST Cofins) ou por item, correspondente a receitas tributadas por quantidade de produtos vendidos;

2\. No caso do detalhamento do CF-e ser efetuado por item, deve ser gerado um registro para cada item vendido, conforme o código de item cadastrado no Registro 0200;

3\. No caso de ocorrência de venda com CST distintos, deve ser gerado um registro para cada CST. Como também, no caso de a operação tributável incidir a alíquotas distintas.

4\. Os valores escriturados nos campos de bases de cálculo 06 (QUANT\_BC\_PIS) e 10 (QUANT\_BC\_COFINS) correspondentes a itens vendidos com CST representativos de receitas tributadas por quantidade de produto vendido, serão recuperados no Bloco M, para a demonstração das bases de cálculo do PIS/Pasep e da Cofins, no Campo "QUANT\_BC\_PIS" do registro M210 e no Campo "QUANT\_BC\_PIS" do registro M610, respectivamente.

Nível hierárquico - 4

Ocorrência - 1:N

REGISTRO C830: PROCESSO RERENCIADO

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C830" | C | 004 | - |
| 02 | NUM\_PROC | Identificação do processo ou ato concessório | C | 020 | - |
| 03 | IND\_PROC | Indicador da origem do processo:1 - Justiça Federal;3 - Secretaria da Receita Federal do Brasil 9 - Outros. | C | 001\* | - |

Observações:

1\. registro é específico para a pessoa jurídica informar a existência de processo administrativo ou judicial que autoriza a adoção de tratamento tributário (CST), base de cálculo ou alíquota diversa da prevista na legislação. Trata-se de informação essencial a ser prestada na escrituração para a adequada validação das contribuições sociais ou dos créditos.

2\. Uma vez procedida à escrituração do Registro "C830", deve a pessoa jurídica gerar os registros "1010" ou "1020" referente ao detalhamento do processo judicial ou do processo administrativo, conforme o caso, que autoriza a adoção de procedimento especifico de apuração das contribuições sociais ou dos créditos.

3\. Devem ser relacionados todos os processos judiciais ou administrativos que fundamente ou autorize a adoção de procedimento especifico na apuração das contribuições sociais e dos créditos.

Nível hierárquico - 4

Ocorrência - 1:

N REGISTRO C860: IDENTIFICAÇÃO DO EQUIPAMENTO SAT-CF-E

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C860" | C | 004 | - |
| 02 | COD\_MOD | Código do modelo do documento fiscal, conforme a Tabela 4.1.1 | C | 002 | - |
| 03 | NR\_SAT | Número de Série do equipamento SAT | N | 009 | - |
| 04 | DT\_DOC | Data de emissão dos documentos fiscais | N | 008 | - |
| 05 | DOC\_INI | Número do documento inicial | N | 009 | - |
| 06 | DOC\_FIM | Número do documento final | N | 009 | - |

Observações:

1\. A critério da pessoa jurídica, as operações de vendas com emissão de cupom fiscal eletrônico (código 59) podem ser escrituradas na EFD-PIS/Cofins, de forma individualizada por documento fiscal (Registro C800) ou de forma consolidada, neste registro C860, por resumos diários de vendas por equipamento SAT-CF-e;

2\. Caso a pessoa jurídica opte por escriturar as operações de vendas por CF-e, no Registro C800, não precisa proceder à escrituração do Registro C860 (e registros filhos).

Nível hierárquico:

3 Ocorrência - 1:N

REGISTRO C870: RESUMO DIÁRIO DE DOCUMENTOS EMITIDOS POR EQUIPAMENTO SAT-CF-E (CÓDIGO 59) - PIS/PASEP E COFINS

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C810" | C | 004\* | - |
| 02 | CFOP | Código fiscal de operação e prestação | N | 004\* | - |
| 03 | VL\_ITEM | Valor total dos itens | N | - | 02 |
| 04 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | 060 | - |
| 05 | CST\_PIS | Código da Situação Tributária referente ao PIS/PASEP | N | 002\* | - |
| 06 | VL\_BC\_PIS | Valor da base de cálculo do PIS/PASEP | N |  | 02 |
| 07 | ALIQ\_PIS | Alíquota do PIS/PASEP (em percentual) | N | 008 | 04 |
| 08 | VL\_PIS | Valor do PIS/PASEP | N | - | 02 |
| 09 | CST\_COFINS | Código da Situação Tributária referente a COFINS | N | 002\* | - |
| 10 | VL\_BC\_COFINS | Valor da base de cálculo da COFINS | N |  | 02 |
| 11 | ALIQ\_COFINS | Alíquota da COFINS (em percentual) | N | 008 | 04 |
| 12 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 13 | C O D \_ C TA | Código da conta analítica contábil debitada/creditada | C | 060 | - |

Observações:

1\. Este registro tem por objetivo representar a escrituração consolidada das vendas diárias por equipamento SAT-DF-E, segmentado por CST (CST PIS/Pasep e CST Cofins) ou por item;

2\. No caso da pessoa jurídica escriturar as suas operações diárias de cada equipamento SAT-CF-E, por item vendido, deve ser gerado um registro para cada item, conforme o código de item cadastrado no Registro 0200;

3\. No caso de ocorrência de venda com CST distintos, deve ser gerado um registro para cada CST. Como também, no caso de a operação tributável incidir a alíquotas distintas;

4\. Os valores escriturados nos campos de bases de cálculo 06 (VL\_BC\_PIS) e 10 (VL\_BC\_COFINS) correspondentes a itens vendidos com CST representativos de receitas tributadas, serão recuperados no Bloco M, para a demonstração das bases de cálculo do PIS/Pasep e da Cofins, nos Campos "VL\_BC\_CONT" dos registros M210 e M610, respectivamente.

Nível hierárquico - 4

Ocorrência - 1:

N REGISTRO C880:

DETALHAMENTO DO CUPOM FISCAL ELETRÔNICO (CÓDIGO 59) - PIS/PASEP E COFINS APURADO POR UNIDADE DE MEDIDA DE PRODUTO

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 01 | REG | Texto fixo contendo "C820" | C | 004\* | - |
| 02 | COD\_ITEM | Código do item (campo 02 do Registro 0200) | C | 060 | - |
| 03 | CFOP | Código fiscal de operação e prestação | N | 004\* | - |
| 04 | VL\_ITEM | Valor total dos itens | N | - | 02 |
| 06 | CST\_PIS | Código da Situação Tributária referente ao PIS/PASEP | N | 002\* | - |
| 07 | QUANT\_BC\_PIS | Base de cálculo em quantidade - PIS/PASEP | N | - | 03 |
| 08 | ALIQ\_PIS\_QUANT | Alíquota do PIS/PASEP (em reais) | N | - | 04 |
| 09 | VL\_PIS | Valor do PIS/PASEP | N | - | 02 |
| 10 | CST\_COFINS | Código da Situação Tributária referente a COFINS | N | 002\* | - |
| 11 | QUANT\_BC\_COFINS | Base de cálculo em quantidade - COFINS | N | - | 03 |
| 12 | ALIQ\_COFINS\_QUANT | Alíquota da COFINS (em reais) | N | - | 04 |
| 13 | VL\_COFINS | Valor da COFINS | N | - | 02 |
| 14 | C O D \_ C TA | Código da conta analítica contábil debitada/creditada | C | 060 | - |

Observações:

1\. Este registro tem por objetivo representar a escrituração consolidada das vendas diárias por equipamento SAT-DF-E, segmentado por CST (CST PIS/Pasep e CST Cofins) ou por item, correspondente a receitas tributadas por quantidade de produtos vendidos;

2\. No caso da pessoa jurídica escriturar as suas operações diárias de cada equipamento SAT-CF-E, por item vendido, deve ser gerado um registro para cada item, conforme o código de item cadastrado no Registro 0200;

3\. No caso de ocorrência de venda com CST distintos, deve ser gerado um registro para cada CST. Como também, no caso de a operação tributável incidir a alíquotas distintas;

4\. Os valores escriturados nos campos de bases de cálculo 06 (QUANT\_BC\_PIS) e 10 (QUANT\_BC\_COFINS) correspondentes a itens vendidos com CST representativos de receitas tributadas por quantidade de produto vendido, serão recuperados no Bloco M, para a demonstração das bases de cálculo do PIS/Pasep e da Cofins, no Campo "QUANT\_BC\_PIS" do registro M210 e no Campo "QUANT\_BC\_PIS" do registro M610, respectivamente.

Nível hierárquico - 4

Ocorrência - 1:N

REGISTRO C890: PROCESSO REFERENCIADO

| N~~º~~ | Campo | Descrição | Tipo | Tam | Dec |
| --- | --- | --- | --- | --- | --- |
| 02 | NUM\_PROC | Identificação do processo ou ato concessório | C | 020 | - |
| 03 | IND\_PROC | Indicador da origem do processo:1 - Justiça Federal;3 - Secretaria da Receita Federal do Brasil 9 - Outros. | C | 001\* | - |

Observações:

1\. registro é específico para a pessoa jurídica informar a existência de processo administrativo ou judicial que autoriza a adoção de tratamento tributário (CST), base de cálculo ou alíquota diversa da prevista na legislação. Trata-se de informação essencial a ser prestada na escrituração para a adequada validação das contribuições sociais ou dos créditos.

2\. Uma vez procedida à escrituração do Registro "C890", deve a pessoa jurídica gerar os registros "1010" ou "1020" referente ao detalhamento do processo judicial ou do processo administrativo, conforme o caso, que autoriza a adoção de procedimento especifico de apuração das contribuições sociais ou dos créditos.

3\. Devem ser relacionados todos os processos judiciais ou administrativos que fundamente ou autorize a adoção de procedimento especifico na apuração das contribuições sociais e dos créditos.

Nível hierárquico - 4

Ocorrência - 1:N
