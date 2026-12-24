---
titulo: "Protocolo ICMS nº 26, de 19 de outubro de 2020"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Protocolo ICMS"
numero: "26"
data: 2020-10-19
ementa: "Altera o Protocolo ICMS 20/05, que dispõe sobre a substituição tributária nas operações com sorvetes e com preparados para fabricação de sorvete em máquina."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 22.10.2020, pelo Despacho 79/20."
data_publicacao: "2020-10-22"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/protocolos/2020/pt026_20"
sha256_html_fonte: "50998b9287ed1e3b87bd819a301fc3cc4ebd9196b014526cb520183b2b591544"
baixado_em: 2026-11-24
---
# Protocolo ICMS nº 26, de 19 de outubro de 2020

PROTOCOLO ICMS 26/20, DE 19 DE OUTUBRO DE 2020.

Publicado no DOU de 22.10.2020, pelo Despacho 79/20.

Altera o Protocolo ICMS 20/05, que dispõe sobre a substituição tributária nas operações com sorvetes e com preparados para fabricação de sorvete em máquina.

**Os Estados de Acre, Alagoas, Amapá, Amazonas, Bahia, Espírito Santo, Goiás, Maranhão, Mato Grosso, Mato Grosso do Sul, Minas Gerais, Pará, Paraíba, Paraná, Pernambuco, Piauí, Rio de Janeiro, Rio Grande do Norte, Rio Grande do Sul, Rondônia, Roraima, Santa Catarina, São Paulo, Sergipe, Tocantins e o Distrito Federal**, neste ato representados pelos Secretários de Fazenda, Economia, Finanças, Receita ou Tributação, considerando o disposto nos arts. 102 e 199 do Código Tributário Nacional, Lei nº 5.172, de 25 de outubro de 1966, no art. 9º da Lei Complementar nº 87, de 13 de setembro de 1996 e no Convênio ICMS 142/18, de 14 de dezembro de 2018, resolvemp celebrar o seguinte

P R O T O C O L O

**Cláusula primeira** Fica alterado o inciso I do § 3º da cláusula segunda do Protocolo ICMS 20/05, de 11 de julho de 2005, que passa a vigorar com a seguinte redação:

“I - o fabricante ou importador fica responsável por enviar diretamente, ou através de suas entidades representativas, ao setor responsável das Secretarias de Fazenda das unidades federadas signatárias de destino, a lista de preço final sugerido a consumidor nos termos do inciso IV da cláusula vigésima primeira do Convênio ICMS 142/18, de 14 de dezembro de 2018, no formato do Anexo Único deste protocolo;”.

**Cláusula segunda** Fica acrescido o Anexo Único ao Protocolo ICMS 20/05, com a seguinte redação:

“ANEXO ÚNICO

Leiaute do arquivo XML para “Lista de Preço Final a Consumidor Sugerido pelo Fabricante ou Importador – Versão 1.0”

Schema XML: envPSCF\_v9.99.xsd

<table>
<tr><td>#</td><td>Campo</td><td>Ele</td><td>Pai</td><td>Tipo</td><td colspan="2">Ocorr</td><td>Tam</td><td>Dec</td><td>Descrição/Observação</td></tr>
<tr><td>A01</td><td>enviPSCF</td><td>Raiz</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>TAG raiz do documento</td></tr>
<tr><td>A02</td><td>Versão</td><td>A</td><td>A01</td><td>N</td><td>1-1</td><td colspan="2">1-4</td><td>2</td><td>Versão do leiaute do arquivo.</td></tr>
<tr><td>B01</td><td>dadosDeclarante</td><td>G</td><td>A01</td><td></td><td>1-1</td><td colspan="2"></td><td></td><td>Dados do declarante do arquivo de produtos.</td></tr>
<tr><td>C01</td><td>CNPJ</td><td>E</td><td>B01</td><td>N</td><td>1-1</td><td colspan="2">14</td><td></td><td>CNPJ do declarante.</td></tr>
<tr><td>C02</td><td>IEST</td><td>E</td><td>B01</td><td>N</td><td>0-1</td><td colspan="2">2-14</td><td></td><td>Inscrição Estadual de Substituto Tributário na UF de destino.</td></tr>
<tr><td>C03</td><td>xNome</td><td>E</td><td>B01</td><td>C</td><td>1-1</td><td colspan="2">3-100</td><td></td><td>Razão social do declarante.</td></tr>
<tr><td>D01</td><td>listaProdutos</td><td>G</td><td>A01</td><td></td><td>1-1</td><td colspan="2"></td><td></td><td>Lista de produtos.</td></tr>
<tr><td>E01</td><td>Produtos</td><td>G</td><td>D01</td><td></td><td>1-N</td><td colspan="2"></td><td></td><td>TAG de grupo do detalhamento das informações de produtos.</td></tr>
<tr><td>F01</td><td>cProd</td><td>E</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">1-60</td><td></td><td>Código do produto conforme informado na Nota Fiscal Eletrônica – NF-e, modelo 55.</td></tr>
<tr><td>F02</td><td>xProd</td><td>E</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">1-120</td><td></td><td>Descrição completa do item como adotada na NF-e.</td></tr>
<tr><td>F03</td><td>CEST</td><td>E</td><td>E01</td><td>N</td><td>1-1</td><td colspan="2">7</td><td></td><td>Código CEST do produto declarado.</td></tr>
<tr><td>F04</td><td>NCM</td><td>E</td><td>E01</td><td>N</td><td>1-1</td><td colspan="2">2-8</td><td></td><td>Código NCM/SH do produto.</td></tr>
<tr><td>F05</td><td>cEAN</td><td>E</td><td>E01</td><td>N</td><td>0-1</td><td colspan="2">0,8,12 13,14</td><td></td><td>GTIN (Global Trade Item Number) do produto, antigo código EAN Comercial ou código de barras, conforme informada na NF-e.</td></tr>
<tr><td>F06</td><td>cEANTrib</td><td>E</td><td>E01</td><td>N</td><td>0-1</td><td colspan="2">0,8,12 13,14</td><td></td><td>GTIN (Global Trade Item Number) do produto, antigo código EAN Tributário ou código de barras, conforme informada na NF-e.</td></tr>
<tr><td>F07</td><td>uCom</td><td>E</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">2</td><td></td><td>Unidade de comercialização do produto, conforme informada na NF-e.</td></tr>
<tr><td>F08</td><td>uTrib</td><td>E</td><td>E01</td><td>C</td><td>1.1</td><td colspan="2">2</td><td></td><td>Unidade Tributária do produto, conforme informada na NF-e.</td></tr>
<tr><td>F09</td><td>cUF</td><td>E</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">2</td><td></td><td>Sigla da UF de destino.</td></tr>
<tr><td>F10</td><td>vUnTrib</td><td>E</td><td>E01</td><td>N</td><td>1-1</td><td colspan="2">10</td><td>2</td><td>Preço final a consumidor sugerido pelo fabricante ou importador conforme Unidade Tributária definida em F08.</td></tr>
<tr><td>F11</td><td>INIC_TAB</td><td>D</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">2-8</td><td></td><td>Data de início da vigência do preço final a consumidor sugerido pelo fabricante ou importador - lista atual. Formato: AAAA-MM-DD</td></tr>
<tr><td>F12</td><td>INIC_TAB_ANTERIOR</td><td>D</td><td>E01</td><td>C</td><td>1-1</td><td colspan="2">2-8</td><td></td><td>Data de início da vigência do preço final a consumidor sugerido pelo fabricante ou importador – lista anterior. Formato: AAAA-MM-DD</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

FORMATOS DOS CAMPOS:

| Tipo | N → Indica campo numérico<br>C → Indica campo alfanumérico<br>D → Indica campo de data |
| --- | --- |
| Ocorr. | Campo Ocorrência iniciado com 1 → Indica que o campo de é preenchimento obrigatório<br>Campo Ocorrência iniciado com 0 → Indica que o campo só será preenchido se houver a informação |
| Tam. | Tamanho do campo (1-n) → pode ter de 1 a “n” caracteres<br>Tamanho do campo (n) → deve ter “n” caracteres<br>Tamanho do campo (n, n’, n”, n’”...) → pode ter n, n”, n”’... caracteres |
| Dec. | Quantidade de casas decimais do campo numérico |

.”.

**Cláusula terceira** Este protocolo entra em vigor na data da sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do terceiro mês subsequente ao da sua publicação.
