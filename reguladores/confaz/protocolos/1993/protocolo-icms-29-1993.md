---
titulo: "Protocolo ICMS nº 29, de 10 de setembro de 1993"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Protocolo ICMS"
numero: "29"
data: 1993-09-10
ementa: "Dispõe sobre a Rede Nacional de Automação Fazendária - RENAF."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 16.09.93."
data_publicacao: "1993-09-16"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/protocolos/1993/pt029_93"
sha256_html_fonte: "7e50104bc692d55fc14f1b77fb1dbe9f6ba881ba3ba0a7799fd9edb05136a678"
baixado_em: 2026-11-23
---
# Protocolo ICMS nº 29, de 10 de setembro de 1993

**PROTOCOLO ICMS 29/93**

**Publicado no DOU de 16.09.93.**

**Adesão da PB pelo Prot. ICMS**

**02/94 , efeitos a partir de 07.04.94.**

**Adesão de AL, ES e GO pelo Prot. ICMS**

**13/94 , efeitos a partir de 05.10.94.**

**Adesão do RJ pelo Prot. ICMS**

**08/95 , efeitos a partir de 01.05.95.**

**Adesão do MS pelo Prot. ICMS**

**14/95 , efeitos a partir de 30.06.95.**

**Dispõe sobre a Rede Nacional de Automação Fazendária - RENAF.**

Os Estados da Bahia, Maranhão, Minas Gerais, Paraná, Pernambuco, Rio Grande do Norte, Rio Grande do Sul, Santa Catarina, São Paulo e Rio Grande do Norte, neste ato representados pelos seus respectivos Secretários de Fazenda, Economia ou Finanças, tendo em vista o disposto no artigo 199 do Código Tributário Nacional , no artigo 91 do Convênio SINIEF, de 15 de dezembro de 1970, no Convênio ICM 45/87 , de 18 de agosto de 1987, e no artigo 37, inciso II, do Regimento Interno do Conselho Nacional de Política Fazendária, anexo ao Convênio ICMS 17/90 , de 13 de setembro de 1990, resolvem celebrar o seguinte

PROTOCOLO

**Cláusula primeira**

A Rede Nacional de Automação Fazendária - RENAF, integrada pelos Estados signatários deste Protocolo, tem como objetivo o intercâmbio de informações econômico-fiscais, via teleprocessamento de dados.

**§ 1º** O Distrito Federal e as demais unidades da Federação poderão integrar a RENAF, mediante adesão ao presente Protocolo, desde que disponham de meios técnicos para tal.

**§ 2º** Poderá, também, integrar a RENAF, observadas as disposições deste Protocolo, a Superintendência da Zona Franca de Manaus, e, ainda, mediante prévia autorização do Conselho Nacional de Política Fazendária - CONFAZ, outras entidades públicas interessadas.

Cláusula segunda

O intercâmbio dar-se-á através do fornecimento mútuo de informações cadastrais dos contribuintes e das pessoas dos respectivos titulares e sócios constantes dos correspondentes bancos de dados de cada signatário, nos termos do que dispõem as instruções anexas a este Protocolo.

**Parágrafo único.** As instruções de natureza técnico-operacional serão estabelecidas em manual próprio, periodicamente atualizado conjuntamente pelos representantes dos Estados signatários.

Cláusula terceira

A interligação dos bancos de dados será efetuada por meio de serviço de comunicação de dados da EMBRATEL.

Cláusula quarta

Os Estados signatários comprometem-se a manter seus bancos de dados atualizados e disponíveis para o intercâmbio de que trata este Protocolo, no mínimo, nos dias úteis, durante o horário das 8:00 às 18:00 horas.

Cláusula quinta

O ônus decorrente do intercâmbio previsto neste Protocolo será suportado:

I - pelo consulente, relativamente aos custos de comunicação dos dados;

II - pelo consultado, relativamente aos custos de processamento de dados.

**Parágrafo único.** Os Estados signatários poderão reavaliar, a qualquer tempo, os termos desta cláusula, por solicitação à Secretaria Executiva da Comissão Nacional de Intercâmbio de Técnicas e Informações Fiscais - CONIF, que providenciará a convocação dos respectivos representantes para apresentarem solução no prazo máximo de 60 dias.

Cláusula sexta

As informações obtidas nos termos do que dispõe este Protocolo serão autenticadas pelas autoridades fazendárias do consulente e servirão como elemento de prova nos processos fiscais correspondentes.

**Parágrafo único.** A unidade consulente ao receber informação que identifique situação irregular, está obrigada a comunicar imediatamente tal fato ao órgão de fiscalização da unidade consultada.

Cláusula sétima

Este Protocolo entrará em vigor 90 dias após a data de sua publicação no Diário Oficial da União, ficando revogados os Protocolos ICMS 04/91 , de 21 de fevereiro de 1991; 09/92 , de 3 de abril de 1992; 15/92 , de 25 de junho de 1992; e 45/92 , de 15 de dezembro de 1992.

Fortaleza, CE, 10 de setembro de 1993.

## ANEXO

TRANSAÇÕES DISPONÍVEIS PARA CONSULTAS

I. TRANSAÇÃO RF01 - Informações Cadastrais do Contribuinte.

II. TRANSAÇÃO RF02 - Informações Cadastrais dos Sócios de Determinada Empresa.

III. TRANSAÇÃO RF03 - Informações Cadastrais das Empresas, das quais participe determinado sócio.

IV. PADRONIZAÇÃO DE INCONSISTÊNCIAS.

I - TRANSAÇÃO RF01

INFORMAÇÕES CADASTRAIS DO CONTRIBUINTE

<table>
<tr><td>Campo</td><td colspan="3">Discriminação</td><td colspan="2">Comentário_</td></tr>
<tr><td>"EST"</td><td colspan="3">Sigla do Estado Consultado</td><td colspan="2">dois caracteres alfabéticos;</td></tr>
<tr><td>"CST"</td><td colspan="3">Código da Consulta</td><td colspan="2">01-dois caracteres numéricos;</td></tr>
<tr><td>"CGC"</td><td colspan="3">Número do Cadastro Geral de Contribuintes do Ministério da Fazenda</td><td colspan="2">quinze caracteres numéricos;</td></tr>
<tr><td>"SIT"</td><td colspan="2">Situação do contribuinte</td><td colspan="3">onze caracteres alfabéticos, com o seguinte conteúdo: "REGULAR", "IRREGULAR", "INEXIS-TENTE" ou "INVÁLIDO";_</td></tr>
<tr><td>"DIN"</td><td colspan="3">Data do início da atividade do estabelecimento</td><td colspan="2">oito caracteres numéricos, contendo dia, mês e ano, no formato "DDMMAAAA";</td></tr>
<tr><td>"DIR"</td><td colspan="3">Data do evento determinante de irregularidade</td><td colspan="2">seis caracteres numéricos, contendo dia, mês e ano, no formato "DDMMAA";</td></tr>
<tr><td>"IES"</td><td colspan="3">Número da inscrição estadual do contribuinte</td><td colspan="2">tamanho variável e caracteres alfanuméricos;</td></tr>
<tr><td>"RAZ"</td><td colspan="2">Razão Social do Contribuinte</td><td colspan="3">tamanho variável e caracteres alfanuméricos;</td></tr>
<tr><td>"CAE"</td><td colspan="3">Atividade econômica</td><td colspan="2">tamanho variável e caracteres alfanuméricos, em duas linhas, a saber:</td></tr>
<tr><td colspan="6">- primeira linha com o conteúdo "indústria extrativa", "indústria de transformação", "comércio varejista", "comércio atacadista", "serviços" ou "outros",</td></tr>
<tr><td colspan="6">- segunda linha com informações complementares;</td></tr>
<tr><td colspan="2">"END"</td><td colspan="3">Endereço do estabelecimento</td><td>tamanho variável e caracteres alfanuméricos, conteúdo "Tipo e nome do logradouro", "número", "complemento", "bairro" e "nome do município";</td></tr>
<tr><td colspan="2">"@@"</td><td colspan="3">Finalização das informações</td><td>dois caracteres especiais.</td></tr>
</table>

II - TRANSAÇÃO RF02

INFORMAÇÕES CADASTRAIS DOS SÓCIOS DE DETERMINADA EMPRESA

<table>
<tr><td>Campo</td><td>Discriminação</td><td>Comentário</td></tr>
<tr><td>"EST"</td><td>Sigla do Estado consultado</td><td>dois caracteres alfabéticos;</td></tr>
<tr><td>"CST"</td><td>Código da consulta</td><td>02. dois caracteres numéricos;</td></tr>
<tr><td>"CGC"</td><td>Número do Cadastro Geral de Contribuinte do Ministério da Fazenda</td><td>quinze caracteres numéricos;</td></tr>
<tr><td>"SIT"</td><td>Situação do contribuinte</td><td>onze caracteres alfabéticos, com o seguinte conteúdo: "REGULAR", "IRREGULAR", "INEXIS-TENTE" ou "INVÁLIDO";</td></tr>
<tr><td>"IES"</td><td>Número da inscrição estadual do contribuinte</td><td>tamanho variável e caracteres alfanuméricos;</td></tr>
<tr><td>"RAZ"</td><td>Razão social do contribuinte</td><td>tamanho variável e caracteres alfanuméricos;</td></tr>
<tr><td>"SÓCIOS CADAS-TRADOS"</td><td>Título</td><td>18 caracteres alfabéticos centralizados;</td></tr>
<tr><td>"TIPO DE DOCU-MENTO"</td><td>Subtítulo da primeira coluna</td><td>16 caracteres alfabéticos, <em>caput</em> de coluna que conterá a discriminação dos documentos "CGC" ou "CPF";</td></tr>
<tr><td>"NÚM. DO DOCTO."</td><td>Subtítulo da segunda coluna</td><td>quinze caracteres alfanuméricos, <em>caput</em> de coluna que conterá os números dos documentos dos sócios da empresa;</td></tr>
<tr><td>"NOME DO SÓCIO"</td><td>Subtítulo da terceira coluna</td><td>tamanho variável e caracteres alfanuméricos, <em>caput</em> de coluna que conterá o nome dos sócios da empresa;</td></tr>
<tr><td colspan="2">"CONTINUA"</td><td>mensagem - mensagem indicativa da continuidade das informações se houver enchimento da tela;</td></tr>
<tr><td>"@@"</td><td>Finalização das informações</td><td>dois caracteres especiais.__</td></tr>
</table>

III - TRANSAÇÃO RF03

INFORMAÇÕES CADASTRAIS DAS EMPRESAS DAS QUAIS PARTICIPE DETERMINADO SÓCIO

<table>
<tr><td>Campo</td><td colspan="2">Discriminação</td><td>Comentário</td></tr>
<tr><td>"EST"</td><td colspan="2">Sigla do Estado consultado</td><td>dois caracteres alfabéticos;</td></tr>
<tr><td>"CST"</td><td colspan="2">Código da consulta</td><td>03. dois caracteres numéricos;</td></tr>
<tr><td>"CGC"</td><td colspan="2">CGC do sócio consultado</td><td>quinze caracteres numéricos;</td></tr>
<tr><td>"CPF"</td><td colspan="2">CPF do sócio consultado</td><td>onze caracteres numéricos;</td></tr>
<tr><td>"NOM"</td><td colspan="2">Nome do sócio</td><td>tamanho variável e caracteres alfanuméricos;</td></tr>
<tr><td>"EMPRE-SAS DO SÓCIO"</td><td colspan="2">Título</td><td>17 caracteres alfanuméricos centralizados;</td></tr>
<tr><td colspan="2">"CGC DA EMPRESA"</td><td>Subtítulo da primeira coluna</td><td>15 caracteres alfanuméricos, <em>caput</em> de coluna que conterá os números dos "CGCs" das empresas do sócio;</td></tr>
<tr><td colspan="2">"RAZÃO SOCIAL DA EMPRESA"</td><td>Subtítulo da segunda coluna</td><td>tamanho variável e caracteres alfanuméricos, <em>caput</em> de coluna que conterá as razões sociais das empresas do sócio;</td></tr>
<tr><td colspan="3">"CONTINUA"</td><td>mensagem - mensagem indicativa da continuidade das informações se houver enchimento da tela;</td></tr>
<tr><td>"@@"</td><td colspan="2">Finalização das informações</td><td>dois caracteres especiais.</td></tr>
</table>

IV - PADRONIZAÇÃO DE INCONSISTÊNCIA NAS TRANSAÇÕES

("RF01", "RF02" e "RF03")

| Consistência | Mensagem |
| --- | --- |
| Código de Estado solicitante não coincide com o da Tabela SINIEF | "CÓDIGO DO ESTADO INVÁLIDO" |
| Código de consulta da Transação diferente de "RF01", "RF02" ou "RF03" (após a implantação das "RF02" e "RF03") | "CÓDIGO DE CONSULTA INVÁLIDO" |
| Código de consulta da Transação "RF02" ou "RF03" (antes da implantação das "RF02" e "RF03") | "OPÇÃO NÃO DISPONÍVEL" |
| Falta de caracter "branco" após o código da transação | "SINTAXE INVÁLIDA" |
| Informações de entrada em desacordo com o padrão | "SINTAXE INVÁLIDA" |
| Banco de dados do Estado solicitado indisponível | "BANCO DE DADOS INDISPONÍVEL" |
| No caso de transação "RF01", quando "SIT" = "INEXISTENTE" ou "INVÁLIDA". | A área de saída se resumirá aos campos "EST", "CST", "CGC", "IES" e "SIT". |
| No caso de transação "RF02" quando o CPF ou CGC não estiverem disponíveis. | TIPO DE DOCUMENTO estará em branco e NUM. DO DOCTO., "NÃO DISPONÍVEL" |
