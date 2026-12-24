---
titulo: "Convênio ICMS nº 136, de 14 de dezembro de 2007"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "136"
data: 2007-12-14
ementa: "Altera o Manual de Orientação aprovado pelo Convênio ICMS 57/95, que dispõe sobre a emissão de documentos fiscais e a escrituração de livros fiscais por contribuinte usuário de sistema eletrônico de processamento de dados."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 18.12.07, pelo Despacho 107/07 ."
data_publicacao: "2007-12-18"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2007/CV136_07"
sha256_html_fonte: "7601a6a496ab836c2959562a64e6852b26f7b3d14bd98516b279b470e7767338"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 136, de 14 de dezembro de 2007

CONVÊNIO ICMS 136, DE 14 DE DEZEMBRO DE 2007

· Publicado no DOU de 18.12.07, pelo Despacho 107/07 .

· Alterado pelo Conv. ICMS 45/08 .

Altera o Manual de Orientação aprovado pelo Convênio ICMS 57/95, que dispõe sobre a emissão de documentos fiscais e a escrituração de livros fiscais por contribuinte usuário de sistema eletrônico de processamento de dados.

**O Conselho Nacional de Política Fazendária - CONFAZ,** na sua 128ª reunião ordinária, realizada em Fortaleza, CE, no dia 14 de dezembro de 2007, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte

C O N V Ê N I O

**Cláusula primeira** Ficam acrescentados os seguintes dispositivos ao Manual de Orientação aprovado pelo Convênio ICMS 57/95 , de 28 de junho de 1995, com a redação:

I - no item 7 - ESTRUTURA DO ARQUIVO MAGNÉTICO, incluir o subitem:

“7.1.8A - Tipo 57 - Registro complementar para indicação do número de lote de fabricação”;

II - no item 8 - MONTAGEM DO ARQUIVO MAGNÉTICO DE DOCUMENTOS FISCAIS, incluir o registro:

| Tipos de Registros | Posições de Classificação | A/D | Denominação dos Campos de Classificação | Observações |
| --- | --- | --- | --- | --- |
| 57 | 3 a 16<br>33 a 35<br>36 a 41<br>49 a 51 | A<br>A<br>A<br>A | CNPJ<br>Série<br>Número<br>Número do Item |  |

III - incluir o item: “15B - REGISTRO TIPO 57

NÚMERO DE LOTE DE FABRICAÇÃO DE PRODUTO

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>"57"</td><td>2</td><td>1</td><td>2</td><td>N</td></tr>
<tr><td>02</td><td>CNPJ</td><td>CNPJ do remetente nas entradas e do destinatário nas saídas</td><td>14</td><td>3</td><td>16</td><td>N</td></tr>
<tr><td>03</td><td>Inscrição Estadual</td><td>Inscrição Estadual do Contribuinte</td><td>14</td><td>17</td><td>30</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Código do modelo da nota fiscal</td><td>2</td><td>31</td><td>32</td><td>N</td></tr>
<tr><td>05</td><td>Série</td><td>Série da nota fiscal</td><td>3</td><td>33</td><td>35</td><td>X</td></tr>
<tr><td>06</td><td>Número</td><td>Número da nota fiscal</td><td>6</td><td>36</td><td>41</td><td>N</td></tr>
<tr><td>07</td><td>CFOP</td><td>Código Fiscal de Operação e Prestação</td><td>4</td><td>42</td><td>45</td><td>N</td></tr>
<tr><td>08</td><td>CST</td><td>Código da Situação Tributária</td><td>3</td><td>46</td><td>48</td><td>X</td></tr>
<tr><td>09</td><td>Número do Item</td><td>Número de ordem do item na nota fiscal</td><td>3</td><td>49</td><td>51</td><td>N</td></tr>
<tr><td>10</td><td>Código do Produto</td><td>Código do produto do informante</td><td>14</td><td>52</td><td>65</td><td>X</td></tr>
<tr><td>11</td><td>Número do lote do produto</td><td>Número do lote de fabricação do produto</td><td>20</td><td>66</td><td>85</td><td>X</td></tr>
<tr><td>12</td><td>Branco</td><td></td><td>41</td><td>86</td><td>126</td><td>X</td></tr>
</table>

15B.1 - OBSERVAÇÕES:

15B.1.1 - Este registro se destina a informar dados relativos ao número de lote de fabricação de medicamentos;

15B.1.2 - Deverá ser informado por fabricantes, atacadistas e varejistas que atuem como centro de distribuição e que estejam obrigados a manter arquivo eletrônico contendo registro fiscal por item de mercadoria, conforme cláusula quinta deste convênio, nas operações com produtos classificados nos códigos NBM/SH 3003 e 3004;

15B.1.3 - Deverá ser gerado um registro para cada item da nota fiscal”

IV - no item 23.1.9 - Indicação dos totais por tipo de registro, indicando apenas os tipos existentes no arquivo magnético, cada tipo em uma linha - incluir o registro:

“tipo 57 = ..... registros”.

Acrescido o parágrafo único a cláusula primeira pelo Conv. ICMS 45/08, efeitos a partir de 09.04.08.

**Parágrafo único.** Fica dispensado da entrega das informações relativas ao registro tipo 57 de que trata o *caput* desta cláusula, o contribuinte emissor da Nota Fiscal Eletrônica - NF-e, instituída pelo Ajuste SINIEF 07/05, de 30 de setembro de 2005.

Nova redação dada a cláusula segunda pelo Conv. ICMS 45/08, efeitos a partir de 09.04.08.

**Cláusula segunda** Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de setembro de 2008.

Redação original, efeitos até 08.04.08.

Cláusula segunda Este convênio entrará em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de julho de 2008.

Fortaleza, CE, 14 de dezembro de 2007.
