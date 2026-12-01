---
titulo: "Despacho nº 45, de 4 de abril de 2017"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Despacho"
numero: "45"
data: 2017-04-04
ementa: "Publica o leiaute das informações, recibos e mensagens, exceções e detalhamentos do Bloco X do Ato COTEPE ICMS 09/2013."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 06.04.17."
data_publicacao: "2017-04-06"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/despacho/2017/dp045_17"
sha256_html_fonte: "23fe3c9845e52a5b805a9d6b3cb2a5f0b3c8788406cb4ef1c070cb99a4a08d83"
baixado_em: 2026-11-28
---
# Despacho nº 45, de 4 de abril de 2017

DESPACHO DO SECRETÁRIO-EXECUTIVO

Em 4 de abril de 2017

Publicado no DOU de 06.04.17.

Publica o leiaute das informações, recibos e mensagens, exceções e detalhamentos do Bloco X do Ato COTEPE ICMS 09/2013.

**Nº 45 - O Secretário-Executivo do Conselho Nacional de Política Fazendária – CONFAZ,** no uso das atribuições que lhe são conferidas pelo inciso IX, do art. 5º do Regimento desse Conselho, e em cumprimento ao disposto na alínea “b” do § 1º do art. 1º do Ato COTEPE ICMS 09/2013, de 13 de março de 2013, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS na sua 165ª reunião ordinária, realizada em Brasília, DF, nos dias 31 de agosto a 2 de setembro de 2016, aprovou o leiaute das informações, recibos e mensagens, bem como exceções e detalhamentos do Bloco X previstos naquele Ato, conforme o Anexo I que segue.

## ANEXO I — Leiaute das informações, recibos e mensagens, exceções e detalhamentos do Bloco X do Ato COTEPE ICMS 09/2013 – Requisitos LVIII e LIX

1\. Padrão Técnico do Arquivo XML

1.1 Codificação

Linguagem XML 1.0 do W3C e codificação dos caracteres UTF-8, sendo que não pode conter:

1\. Espaços no início ou no final de campos;

2\. Comentários;

3\. Elementos *annotation* e *documentation*;

4\. No valor dos elementos, caracteres de formatação, como *linefeed*, *carriage return*, *tab*, caractere de espaço;

*5. Namespace*.

1.2 XML Schema Definition

O arquivo XML enviado passará pela validação do XML Schema Definition, o XSD, correspondente a sua versão. A identificação da versão do XML se dará no atributo “Versao”, no elemento raiz.

1.3 Assinatura Digital

A assinatura digital deve ser implementada utilizando-se o padrão XML Digital Signature, o XMLDSig, com certificado emitido por entidade credenciada pela Infra-estrutura de Chaves Públicas Brasileira, o ICP-Brasil, contendo o CNPJ do usuário do PAF-ECF e seguindo os padrões:

<table><tbody><tr><td> <p>Sintaxe</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>CanonicalizationMethod</p> </td> <td> <p>http://www.w3.org/TR/2001/REC-xml-c14n-20010315</p> </td> </tr><tr><td> <p>SignatureMethod</p> </td> <td> <p>http://www.w3.org/2000/09/xmldsig#rsa-sha1</p> </td> </tr><tr><td> <p>Transform algorithm</p> </td> <td> <p>http://www.w3.org/2000/09/xmldsig#enveloped-signature</p> </td> </tr><tr><td> <p>DigestMethod</p> </td> <td> <p> http://www.w3.org/2000/09/xmldsig#sha1</p> </td> </tr></tbody></table>

Tabela 1: Padrões do XMLDSig

2\. Formato dos Campos das Mensagens

O formato dos campos das mensagens XML é definido segundo a tabela a seguir. Cada coluna representa uma informação de formato do campo.

<table><tbody><tr><td> <p>#</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>For</strong></p> </td> <td> <p><strong>Pai</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Ocor</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> </tr></tbody></table>

Tabela 2: Descrição dos campos

2.1 Coluna #

Indetificador númerico sequencial.

2.2 Coluna Campo

Nome do campo.

2.3 Coluna For

Formato do campo. Valores possíveis:

<table><tbody><tr><td> <p>Valor</p> </td> <td> <p>Significado</p> </td> <td> <p>Exemplo</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Elemento do XML</p> </td> <td> <p><strong>&lt;Elemento&gt;&lt;/Elemento&gt;</strong></p> <p><strong>&lt;Elemento /&gt;</strong></p> </td> </tr><tr><td> <p>A</p> </td> <td> <p>Atributo do elemento XML</p> </td> <td> <p>&lt;Elemento <strong>Atributo="valor-do-atributo"</strong>&gt;</p> </td> </tr></tbody></table>

Tabela 3: Coluna For

2.4 Coluna Pai

Emento pai. Os valores correspondem a coluna #. Exemplo:

<table><tbody><tr><td> <p>#</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>For</strong></p> </td> <td> <p><strong>Pai</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Ocor</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>CampoA</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>2</p> </td> <td> <p>CampoB</p> </td> <td> <p>E</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>3</p> </td> <td> <p>CampoC</p> </td> <td> <p>A</p> </td> <td> <p>2</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr></tbody></table>

Tabela 4: Coluna Pai

XML gerado:

&lt;?xml version="1.0" encoding="utf-8"?>

&lt;CampoA>

&lt;CampoB CampoC="" />

&lt;/CampoA>

2.5 Coluna Tipo

Tipo de dado do elemento ou do atributo. Valores possíveis:

<table><tbody><tr><td> <p>Tipo</p> </td> <td> <p>Descrição</p> </td> <td> <p>Exemplo</p> </td> </tr><tr><td> <p>N</p> </td> <td> <p>Número</p> </td> <td> <p>0123456789</p> </td> </tr><tr><td> <p>A</p> </td> <td> <p>Alfanumérico</p> </td> <td> <p>0123456789abcdEFG&amp;</p> </td> </tr><tr><td> <p>B</p> </td> <td> <p>Booleano</p> </td> <td> <p>true, false</p> </td> </tr><tr><td> <p>E</p> </td> <td> <p>Enumerador com valores pré-definidos</p> </td> <td> <p>I, N, F, T, S</p> </td> </tr><tr><td> <p>D</p> </td> <td> <p>Data, no formato aaaa-MM-dd</p> </td> <td> <p>2001-02-01<br> 1992-11-11</p> </td> </tr></tbody></table>

Tabela 5: Coluna Tipo

2.6 Coluna Ocor

Ocorrência permitida do elemento ou do atributo. Valores possíveis:

<table><tbody><tr><td> <p>Ocor</p> </td> <td> <p>Descrição</p> </td> <td> <p>Exemplo</p> </td> </tr><tr><td> <p>0+</p> </td> <td> <p>Zero ou mais ocorrências</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>1+</p> </td> <td> <p>Uma ou mais ocorrências</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>x,  x=1,2,3...</p> </td> <td> <p>‘x’ ocorrências</p> </td> <td> <p>1 = 1 ocorrência<br> 2 = 2 ocorrências</p> </td> </tr><tr><td> <p>x-y,   x,y=1,2,3...</p> </td> <td> <p>Ocorrência mínima (x) e ocorrência máxima (y)</p> </td> <td> <p>1-5 = no mínimo 1 e no máximo 5 ocorrências</p> </td> </tr></tbody></table>

Tabela 6: Coluna Ocor

2.7 Coluna Tam

Indica o tamanho do campo, expresso em número de caracteres. Valores possíveis:

<table><tbody><tr><td> <p>Tam</p> </td> <td> <p>Descrição</p> </td> <td> <p>Exemplo</p> </td> </tr><tr><td> <p>x</p> </td> <td> <p>Tamanho fixo. Preenchendo-se os zeros não significativos caso o tipo seja numérico</p> </td> <td> <p>14</p> </td> </tr><tr><td> <p>x-y</p> </td> <td> <p>Tamanho mínimo e máximo</p> </td> <td> <p>1-20 = comporta valores que vão de 1 a 20 caracteres</p> <p>Exemplo:<br> N, 1-10: valor mínimo: 0; valor máximo: 9999999999</p> <p>A, 1-5: tamanho mínimo: ‘a’; tamanho máximo: ‘abcde’</p> </td> </tr><tr><td> <p>*</p> </td> <td> <p>Sem limite de tamanho definido. O limite de tamanho será verificado na recepção por questões de segurança.</p> </td> <td> <p>-</p> </td> </tr></tbody></table>

Tabela 7: Coluna Tam

2.8 Coluna Dec

Quantidade de casas decimais do campo. O número de casas decimais é extra ao tamanho do campo.

Exemplo:

<table><tbody><tr><td> <p>Tamanho</p> </td> <td> <p>Exemplo</p> </td> </tr><tr><td> <p>Tipo = N<br> Tamanho = 20<br> Dec = 2</p> <p> </p> <p>Legenda: há 20 números antes da vírgula, seguidos de 2 após</p> </td> <td> <p>0,01</p> <p>1,23</p> <p>300,00</p> <p>12345678901234567890,00</p> <p> </p> </td> </tr></tbody></table>

Tabela 8: Coluna Dec

3\. Mensagens

Esta sessão traz o detalhamento do formato das mensagens utilizadas no envio de informações do PAF-ECF (Bloco X).

Todos os xmls enviados deverão ser compactados no formato zip.

3.1 Mensagens

3.1.1 Envio de Redução Z

Enviar o número do CNPJ do estabelecimento, a data de referência e o XML a seguir, compactado em formato zip.

<table><tbody><tr><td> <p>#</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>For</strong></p> </td> <td> <p><strong>Pai</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Ocor</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>xml</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Especificação do documento XML. Conteúdo fixo deve ser &lt;?xml version="1.0" encoding="utf-8" ?&gt;</p> </td> </tr><tr><td> <p>2</p> </td> <td> <p>ReducaoZ</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Elemento raiz da mensagem</p> </td> </tr><tr><td> <p>3</p> </td> <td> <p>Versao</p> </td> <td> <p>A</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-10</p> </td> <td> <p> </p> </td> <td> <p>Versão do leiaute da mensagem. A mais atual é a 1.0</p> </td> </tr><tr><td> <p>4</p> </td> <td> <p>Mensagem</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Elemento que contém a mensagem</p> </td> </tr><tr><td> <p>5</p> </td> <td> <p>Estabelecimento</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Estabelecimento usuário do ECF</p> </td> </tr><tr><td> <p>6</p> </td> <td> <p>Ie</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p> </p> </td> <td> <p>Inscrição Estadual do estabelecimento,  usuário do ECF.</p> </td> </tr><tr><td> <p>7</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p> </p> </td> <td> <p>CNPJ do estabelecimento usuário do ECF</p> </td> </tr><tr><td> <p>8</p> </td> <td> <p>NomeEmpresarial</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Nome Empresarial (Razão Social) do estabelecimento usuário do ECF</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>PafEcf</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>PAF-ECF</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>NumeroCredenciamento</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>15</p> </td> <td> <p> </p> </td> <td> <p>Número do credenciamento do PAF-ECF na unidade federativa que autorizou seu uso, quando aplicável.</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>NomeComercial</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Nome comercial do PAF-ECF</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>Versao</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p> </p> </td> <td> <p>Versão do PAF-ECF</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>CnpjDesenvolvedor</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p> </p> </td> <td> <p>CNPJ da empresa desenvolvedora do PAF-ECF</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>NomeEmpresarialDesenvolvedor</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Nome Empresarial (Razão Social) da empresa desenvolvedora do PAF-ECF</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>Ecf</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>ECF</p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>NumeroCredenciamento</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>15</p> </td> <td> <p> </p> </td> <td> <p>Número do credenciamento do ECF na unidade federativa que autorizou seu uso</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>NumeroFabricacao</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Número de fabricação do ECF</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>Tipo</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Tipo do ECF</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>Marca</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Marca do ECF</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>Modelo</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Modelo do ECF</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>Versao</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Versão do Software Básico do ECF</p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>Caixa</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-9</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>DadosReducaoZ</p> </td> <td> <p>E</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Dados da redução Z</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>DataReferencia</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p> </p> </td> <td> <p>Data da jornada fiscal das operações e prestações relativas à respectiva Redução Z .</p> <p>Formato: aaaa-MM-dd</p> <p> </p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>DataEmissaoReducaoZ</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p> </p> </td> <td> <p>Data de emissão da Redução Z.</p> <p>Formato: aaaa-MM-dd</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>HoraEmissaoReducaoZ</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p> </p> </td> <td> <p>Hora de emissão da RZ.</p> <p>Formato: hh-mm-ss</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>CRZ</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-9</p> </td> <td> <p> </p> </td> <td> <p>Nº do Contador de Redução Z relativo à respectiva Redução Z</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>COO</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-6</p> </td> <td> <p> </p> </td> <td> <p>Nº do Contador de Ordem de Operação relativo à respectiva Redução Z</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>CRO</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-6</p> </td> <td> <p> </p> </td> <td> <p>Nº do Contador de Reinício de Operação relativo à respectiva Redução Z</p> </td> </tr><tr><td> <p>30</p> </td> <td> <p>VendaBrutaDiaria</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-9</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado no totalizador Venda Bruta Diária relativo à respectiva Redução Z</p> </td> </tr><tr><td> <p>31</p> </td> <td> <p>GT</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-9</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado no Totalizador Geral</p> </td> </tr><tr><td> <p>32</p> </td> <td> <p>TotalizadoresParciais</p> </td> <td> <p>E</p> </td> <td> <p>23</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>33</p> </td> <td> <p>TotalizadorParcial</p> </td> <td> <p>E</p> </td> <td> <p>32</p> </td> <td> <p> </p> </td> <td> <p>1+</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Totalizador parcial</p> </td> </tr><tr><td> <p>34</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>33</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Identificação de cada Totalizador Parcial</p> </td> </tr><tr><td> <p>35</p> </td> <td> <p>Valor</p> </td> <td> <p>E</p> </td> <td> <p>33</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-9</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado em cada Totalizador Parcial</p> </td> </tr><tr><td> <p>36</p> </td> <td> <p>ProdutosServicos</p> </td> <td> <p>E</p> </td> <td> <p>33</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>37</p> </td> <td> <p>Produto</p> </td> <td> <p>E</p> </td> <td> <p>36</p> </td> <td> <p> </p> </td> <td> <p>0+</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Contém os elementos que descrevem  um produto</p> </td> </tr><tr><td> <p>38</p> </td> <td> <p>Servico</p> </td> <td> <p>E</p> </td> <td> <p>36</p> </td> <td> <p> </p> </td> <td> <p>0+</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Contém os elementos que descrevem  um serviço</p> </td> </tr><tr><td> <p>39</p> </td> <td> <p>Descricao</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Descrição da mercadoria ou serviço relativa a codificação da mercadoria ou Serviço</p> </td> </tr><tr><td> <p>40</p> </td> <td> <p>Codigo</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>41</p> </td> <td> <p>CodigoGTIN</p> </td> <td> <p>E</p> </td> <td> <p>38</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Número Global de Item Comercial – GTIN, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>42</p> </td> <td> <p>CodigoCEST</p> </td> <td> <p>E</p> </td> <td> <p>38</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Código Especificador da Substituição Tributária – CEST, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>43</p> </td> <td> <p>CodigoNCMSH</p> </td> <td> <p>E</p> </td> <td> <p>38</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Código da Nomenclatura Comum do Mercosul / Sistema Harmonizado - NCM/SH, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>44</p> </td> <td> <p>CodigoProprio</p> </td> <td> <p>E</p> </td> <td> <p>38</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Código Próprio da mercadoria ou do serviço, conforme o convênio ICMS 09/09, Clausula 54, requisito 13, § 1°.</p> </td> </tr><tr><td> <p>45</p> </td> <td> <p>Quantidade</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td> <p>Quantidade acumulada da mercadoria ou serviço cujo valor foi acumulado no Totalizador Parcial respectivo</p> </td> </tr><tr><td> <p>46</p> </td> <td> <p>Unidade</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Unidade de medida relativa a codificação da mercadoria ou serviço</p> </td> </tr><tr><td> <p>47</p> </td> <td> <p>ValorDesconto</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado dos descontos concedidos sobre a mercadoria ou serviço cujo valor foi acumulado no Totalizador Parcial respectivo</p> </td> </tr><tr><td> <p>48</p> </td> <td> <p>ValorAcrescimo</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado dos acréscimos aplicados sobre a mercadoria ou serviço cujo valor foi acumulado no Totalizador Parcial respectivo</p> </td> </tr><tr><td> <p>49</p> </td> <td> <p>ValorCancelamento</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td> <p>Valor acumulado dos cancelamentos aplicados sobre a mercadoria ou serviço cujo valor foi acumulado no Totalizador Parcial respectivo</p> </td> </tr><tr><td> <p>50</p> </td> <td> <p>ValorTotalLiquido</p> </td> <td> <p>E</p> </td> <td> <p>37<br> 38</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td> <p>Valor total líquido da mercadoria ou serviço cujo valor foi acumulado no Totalizador Parcial respectivo</p> </td> </tr><tr><td> <p>51</p> </td> <td> <p>Signature</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p> </p> </td> <td> <p>Assinatura digital</p> </td> </tr></tbody></table>

Tabela 8: Descrição do formato da mensagem envio de Redução Z

3.1.2 Envio de Estoque

Enviar o número do CNPJ do estabelecimento, a data de referência inicial, a data de referência final e o XML abaixo, compactado em formato zip.

O estoque deve compreender sempre um mês completo, como: 01 a 31 de janeiro ou 01 a 31 de março.

<table><tbody><tr><td> <p>#</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p><strong>For</strong></p> </td> <td> <p><strong>Pai</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Ocor</strong></p> </td> <td colspan="2"> <p><strong>Tam</strong></p> </td> <td colspan="2"> <p><strong>Dec</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>xml</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Especificação do documento XML. Conteúdo fixo deve ser &lt;?xml version="1.0" encoding="utf-8" ?&gt;</p> </td> </tr><tr><td> <p>2</p> </td> <td> <p>Estoque</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Elemento raiz</p> </td> </tr><tr><td> <p>3</p> </td> <td> <p>Versao</p> </td> <td> <p>A</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-10</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Versão do leiaute da mensagem. A mais atual é a 1.0</p> </td> </tr><tr><td> <p>4</p> </td> <td> <p>Mensagem</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Elemento que contém a mensagem</p> </td> </tr><tr><td> <p>5</p> </td> <td> <p>Estabelecimento</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Elemento que agrupa informações do contribuinte</p> </td> </tr><tr><td> <p>6</p> </td> <td> <p>Ie</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>*</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Inscrição Estadual do estabelecimento do contribuinte</p> </td> </tr><tr><td> <p>7</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>14</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>CNPJ do contribuinte</p> </td> </tr><tr><td> <p>8</p> </td> <td> <p>NomeEmpresarial</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Nome Empresarial (Razão Social) do contribuinte</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>PafEcf</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Elemento que agrupa informações do PAF-ECF ou do Sistema de Gestão responsável pelo controle de estoque</p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>NumeroCredenciamento</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-15</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Número do credenciamento do PAF-ECF ou do Sistema de Gestão na unidade federativa que autorizou seu uso, quando aplicável</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>NomeComercial</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Nome comercial do PAF-ECF ou do Sistema de Gestão, conforme o Arquivo seja gerado por um ou por outro</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>Versao</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-20</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Versão do PAF-ECF ou do Sistema de Gestão</p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>CnpjDesenvolvedor</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>14</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>CNPJ da empresa desenvolvedora do PAF-ECF ou do Sistema de Gestão, conforme o Arquivo seja gerado por um ou por outro</p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>NomeEmpresarialDesenvolvedor</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Nome Empresarial (Razão Social) da empresa desenvolvedora do PAF-ECF ou do Sistema de Gestão, conforme o Arquivo seja gerado por um ou por outro</p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>DadosEstoque</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p> </p> </td> <td> <p>1+</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>DataReferenciaInicial</p> </td> <td> <p>E</p> </td> <td> <p>15</p> </td> <td> <p>D</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>10</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Data inicial de referência do Estoque. Se o estoque se refere ao período entre 01/01/2015 e 31/01/2015, a data de referência inicial será 01/01/2015.</p> <p> </p> <p>Formato: aaaa-MM-dd</p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>DataReferenciaFinal</p> </td> <td> <p>E</p> </td> <td> <p>15</p> </td> <td> <p>D</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>10</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Data final de referência do Estoque. Se o estoque se refere ao período entre 01/01/2015 e 31/01/2015, a data de referência final será 31/01/2015.</p> <p> </p> <p>Formato: aaaa-MM-dd</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>Produtos</p> </td> <td> <p>E</p> </td> <td> <p>15</p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Nó contendo a lista de produtos contidos no estoque</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>Produto</p> </td> <td> <p>E</p> </td> <td> <p>18</p> </td> <td> <p> </p> </td> <td> <p>0+</p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Produto do estoque</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>Descricao</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Descrição do produto</p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>Codigo</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td colspan="2"> <p> </p> </td> <td> <p> </p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>CodigoGTIN</p> </td> <td> <p>E</p> </td> <td> <p>21</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Número Global de Item Comercial – GTIN, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>CodigoCEST</p> </td> <td> <p>E</p> </td> <td> <p>21</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Código Especificador da Substituição Tributária – CEST, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>CodigoNCMSH</p> </td> <td> <p>E</p> </td> <td> <p>21</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Código da Nomenclatura Comum do Mercosul / Sistema Harmonizado - NCM/SH, conforme o convênio ICMS 09/09, Clausula 54, requisito 13</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>CodigoProprio</p> </td> <td> <p>E</p> </td> <td> <p>21</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td colspan="2"> <p>1-4000</p> </td> <td colspan="2"> <p> </p> </td> <td> <p>Código Próprio do produto ou do serviço, conforme o convênio ICMS 09/09, Clausula 54, requisito 13, § 1°.</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>Quantidade</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>Quantidade do produto</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>Unidade</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>A</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Unidade de medida utilizada para armazenagem no estoque</p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>ValorUnitario</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>Valor bruto unitário do produto em estoque</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>SituacaoTributaria</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>E</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Enumerador:</p> <p>Isento<br> Nao tributado<br> Substituicao tributaria<br> Tributado pelo ICMS<br> Tributado pelo ISSQN</p> </td> </tr><tr><td> <p>30</p> </td> <td> <p>Aliquota</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-2</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>Alíquota de tributação da mercadoria. Caso não seja tributado, deixar em branco.</p> <p>Exemplo:<br> 7,00 = 7,00%<br> 17,00 = 17,00%</p> </td> </tr><tr><td> <p>31</p> </td> <td> <p>IsArredondado</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>B</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p>true = houve arredondamento<br> false = não houve arredondamento</p> </td> </tr><tr><td> <p>32</p> </td> <td> <p>Ippt</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>E</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Enumerador:</p> <p>Proprio<br> Terceiros</p> </td> </tr><tr><td> <p>33</p> </td> <td> <p>SituacaoEstoque</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>E</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Enumerador:</p> <p>Positivo<br> Negativo</p> </td> </tr><tr><td> <p>34</p> </td> <td> <p>ValorTotalAquisicaoMercadoria</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>Valor total de aquisição da mercadoria</p> </td> </tr><tr><td> <p>35</p> </td> <td> <p>QuantidadeTotalAquisicaoMercadoria</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>3</p> </td> <td colspan="2"> <p>Quantidade total adquirida da mercadoria</p> </td> </tr><tr><td> <p>36</p> </td> <td> <p>ValorTotalICMSDebitoFornecedor</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>Valor total do ICMS informado como débito da operação ou prestação praticada pelo fornecedor da mercadoria, quando for o caso</p> </td> </tr><tr><td> <p>37</p> </td> <td> <p>ValorBaseCalculoICMSST</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>A base de cálculo do ICMS devido por substituição tributária da mercadoria, quando for o caso</p> </td> </tr><tr><td> <p>38</p> </td> <td> <p>ValorTotalICMSST</p> </td> <td> <p>E</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>2</p> </td> <td colspan="2"> <p>O Valor total do ICMS devido por substituição tributária da mercadoria, quando for o caso</p> </td> </tr><tr><td> <p>39</p> </td> <td> <p>Signature</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td colspan="2"> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td colspan="2"> <p>Assinatura digital</p> </td> </tr><tr><td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr></tbody></table>

Tabela 9: Descrição do formato da mensagem envio de Estoque

3.1.3 Resposta de Envio de Redução Z e de Estoque

<table><tbody><tr><td> <p>#</p> </td> <td> <p><strong>Campo</strong></p> </td> <td> <p>For</p> </td> <td> <p><strong>Pai</strong></p> </td> <td> <p><strong>Tipo</strong></p> </td> <td> <p><strong>Ocor</strong></p> </td> <td> <p><strong>Tam</strong></p> </td> <td> <p><strong>Dec</strong></p> </td> <td> <p><strong>Descrição</strong></p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>xml</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Especificação do documento XML</p> </td> </tr><tr><td> <p>2</p> </td> <td> <p>Resposta</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Elemento raiz</p> </td> </tr><tr><td> <p>3</p> </td> <td> <p>Recibo</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-100</p> </td> <td> <p> </p> </td> <td> <p>Elemento que identifica a resposta ao envio de uma Redução Z</p> </td> </tr><tr><td> <p>4</p> </td> <td> <p>Tipo</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>E</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Redução Z ou Estoque</p> </td> </tr><tr><td> <p>5</p> </td> <td> <p>DataReferencia</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>D</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>Redução Z: aaaa-MM-dd</p> <p>Exemplo: 2016-05-10</p> <p>Estoque: aaaa-MM-dd a aaaa-MM-dd</p> <p>Exemplo: 2016-04-09 a 2016-05-08</p> </td> </tr><tr><td> <p>6</p> </td> <td> <p>EstadoProcessamentoCodigo</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1</p> </td> <td> <p> </p> </td> <td> <p>Código do estado do processamento:<br><br> 0 - Aguardando; <br> 1 - Sucesso; <br> 2 - Erro.</p> </td> </tr><tr><td> <p>7</p> </td> <td> <p>EstadoProcessamentoDescricao</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-100000</p> </td> <td> <p> </p> </td> <td> <p>Descrição do estado:</p> <p>Aguardando, Sucesso, Erro</p> </td> </tr><tr><td> <p>8</p> </td> <td> <p>Mensagem</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p> </p> </td> <td> <p>Mensagem descritiva, caso haja erro no processamento</p> </td> </tr></tbody></table>

Tabela 10: Descrição do formato da mensagem de resposta de envio de Redução Z e de Estoque

3.1.4 Consulta de Processamento de Redução Z e de Estoque

Enviar o número do recibo.

Recomenda-se aguardar um intervalo de, ao menos, 15 minutos após o envio e entre cada consulta.

3.1.5 Resposta de Consulta de Processamento de Redução Z e de Estoque

Ver item 3.1.3.

3.1.6 Validar Redução Z e Estoque

Valida o xml da Redução Z e do Estoque. É utilizado pelo método enviar.

Para validar um xml sem credenciamento de ECF ou de PAF-ECF, este método possui parâmetros para pular estas validações.

3.2 Validações das Mensagens

As validações sintáticas das mensagens serão feitas, inicialmente, através da verificação utilizando um arquivo XSD respectivo para cada mensagem e versão de mensagem.

A unidade federativa que receber as mensagens poderá, no momento do recebimento e/ou posteriormente, validá-la quanto ao seu formato e conteúdo, ficando a critério da unidade federativa estabelecer uma forma de alerta ao remetente quanto a verificação das informações recebidas.

3.3 Código de Recibo

O recibo gerado pelo sistema é provisório, ficando a critério da unidade federativa que receber a mensagem a sua geração. Seu formato e conteúdo poderão mudar, de acordo com as especificações de cada unidade federativa.

A validação dos arquivos, em geral, será implementada pela unidade federativa de forma Assíncrona, sendo o código de recibo apenas um atestado de que dados foram recebidos e armazenados, não representando garantia quanto ao correto recebimento das informações ou quanto à correta formatação dos dados apresentados.

Sendo um processo em geral assíncrono, essa verificação deverá ser feita a posteriori, ficando a critério da unidade federativa estabelecer uma forma de alerta ao remetente quanto a verificação das informações recebidas.

3.4 Exemplos de Formatos de Mensagens

Os exemplos apresentados a seguir ilustram possíveis arquivos XML montados a partir das especificações apresentadas nesta sessão. É imperativo observar que os exemplos não excluem as especificações desta sessão, que devem ser seguidas em sua totalidade para assegurar o correto envio das mensagens.

3.4.1 Mensagem de Envio de Redução Z

&lt;?xml version="1.0" encoding="UTF-8"?>  
&lt;ReducaoZ Versao="1.0">  
&lt;Mensagem>  
&lt;Estabelecimento>  
&lt;Ie>253525000&lt;/Ie>  
&lt;Cnpj>72170269000000&lt;/Cnpj>  
&lt;NomeEmpresarial>FARMACIA&lt;/NomeEmpresarial>  
&lt;/Estabelecimento>  
&lt;PafEcf>  
&lt;NumeroCredenciamento>123456789012345&lt;/NumeroCredenciamento>  
&lt;NomeComercial>PROGRAMA&lt;/NomeComercial>  
&lt;Versao>1.02&lt;/Versao>  
&lt;CnpjDesenvolvedor>73711814000000&lt;/CnpjDesenvolvedor>  
&lt;NomeEmpresarialDesenvolvedor>PODIUM&lt;/NomeEmpresarialDesenvolvedor>  
&lt;/PafEcf>  
&lt;Ecf>

&lt;NumeroCredenciamento>123456789012345&lt;/NumeroCredenciamento>  
&lt;NumeroFabricacao>UR010905000&lt;/NumeroFabricacao>  
&lt;Tipo>ECF-IF&lt;/Tipo>  
&lt;Marca>URANO&lt;/Marca>  
&lt;Modelo>ZPM/1EF&lt;/Modelo>  
&lt;Versao>5.0&lt;/Versao>  
&lt;Caixa>1&lt;/Caixa>  
&lt;DadosReducaoZ>  
&lt;DataReferencia>2015-07-16&lt;/DataReferencia>

&lt;DataEmissaoReducaoZ>2015-07-17&lt;/DataEmissaoReducaoZ>  
&lt;HoraEmissaoReducaoZ>09:05:15&lt;/HoraEmissaoReducaoZ>  
&lt;CRZ>1&lt;/CRZ>  
&lt;COO>123456&lt;/COO>  
&lt;CRO>123456&lt;/CRO>  
&lt;VendaBrutaDiaria>123456789,01&lt;/VendaBrutaDiaria>  
&lt;GT>123456789,01&lt;/GT>  
&lt;TotalizadoresParciais>  
&lt;TotalizadorParcial>  
&lt;Nome>F&lt;/Nome>  
&lt;Valor>10,00&lt;/Valor>  
&lt;ProdutosServicos>  
&lt;Produto>  
&lt;Descricao>Coca Cola Garrafa PET 2L Promocional&lt;/Descricao>

&lt;Codigo>

&lt;CodigoGTIN>1234&lt;/CodigoGTIN>

&lt;CodigoCEST>1234&lt;/CodigoCEST>

&lt;CodigoNCMSH>1234&lt;/CodigoNCMSH>

&lt;CodigoProprio>1234&lt;/CodigoProprio>

&lt;/Codigo>

&lt;Quantidade>230,00&lt;/Quantidade>  
&lt;Unidade>Un&lt;/Unidade>

&lt;ValorDesconto>0,00&lt;/ValorDesconto>  
&lt;ValorAcrescimo>0,00&lt;/ValorAcrescimo>  
&lt;ValorCancelamento>0,00&lt;/ValorCancelamento>  
&lt;ValorTotalLiquido>230,00&lt;/ValorTotalLiquido>  
&lt;/Produto>  
&lt;Servico>  
&lt;Descricao>Servico1&lt;/Descricao>  
&lt;CodigoGTIN>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoGTIN>

&lt;CodigoCEST>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoCEST>

&lt;CodigoNCMSH>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoNCMSH>

&lt;CodigoProprio>

&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoProprio>

&lt;Quantidade>2,00&lt;/Quantidade>  
&lt;Unidade>Un&lt;/Unidade>  
&lt;ValorDesconto>0,00&lt;/ValorDesconto>  
&lt;ValorAcrescimo>0,00&lt;/ValorAcrescimo>  
&lt;ValorCancelamento>0,00&lt;/ValorCancelamento>  
&lt;ValorTotalLiquido>1200,00&lt;/ValorTotalLiquido>  
&lt;/Servico>  
&lt;/ProdutosServicos>  
&lt;/TotalizadorParcial>  
&lt;TotalizadorParcial>  
&lt;Nome>H&lt;/Nome>  
&lt;Valor>200,00&lt;/Valor>  
&lt;ProdutosServicos>  
&lt;Produto>  
&lt;Descricao>Guaraná&lt;/Descricao>  
&lt;CodigoGTIN>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoGTIN>

&lt;CodigoCEST>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoCEST>

&lt;CodigoNCMSH>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoNCMSH>

&lt;CodigoProprio>

&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoProprio>

&lt;Quantidade>30,00&lt;/Quantidade>  
&lt;Unidade>Un&lt;/Unidade>  
&lt;ValorDesconto>0,00&lt;/ValorDesconto>  
&lt;ValorAcrescimo>0,00&lt;/ValorAcrescimo>  
&lt;ValorCancelamento>0,00&lt;/ValorCancelamento>  
&lt;ValorTotalLiquido>310,00&lt;/ValorTotalLiquido>  
&lt;/Produto>  
&lt;Servico>  
&lt;Descricao>Descricao&lt;/Descricao>  
&lt;CodigoGTIN>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoGTIN>

&lt;CodigoCEST>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoCEST>

&lt;CodigoNCMSH>  
&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoNCMSH>

&lt;CodigoProprio>

&lt;Codigo>1234&lt;/Codigo>  
&lt;/CodigoProprio>

&lt;Quantidade>12,00&lt;/Quantidade>  
&lt;Unidade>Un&lt;/Unidade>  
&lt;ValorDesconto>0,00&lt;/ValorDesconto>  
&lt;ValorAcrescimo>0,00&lt;/ValorAcrescimo>  
&lt;ValorCancelamento>0,00&lt;/ValorCancelamento>  
&lt;ValorTotalLiquido>1,00&lt;/ValorTotalLiquido>  
&lt;/Servico>  
&lt;/ProdutosServicos>  
&lt;/TotalizadorParcial>  
&lt;/TotalizadoresParciais>  
&lt;/DadosReducaoZ>  
&lt;/Ecf>  
&lt;/Mensagem>  
&lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#">  
&lt;SignedInfo>  
&lt;CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315" />  
&lt;SignatureMethod Algorithm="http://www.w3.org/2000/09/xmldsig#rsa-sha1" />  
&lt;Reference URI="">  
&lt;Transforms>  
&lt;Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature" />  
&lt;/Transforms>  
&lt;DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1" />  
&lt;DigestValue>0G6GVAG5xL6GnE2lW9xxJydpUQs8=&lt;/DigestValue>  
&lt;/Reference>  
&lt;/SignedInfo>  
&lt;SignatureValue>DtYo84382tS9nQHZjmCR5sOSLwXQGu0P29BQC1v8bWLkCbrkUpH8LkqZSKAT3BNakfmcPIHrdDXveQcXerwR/2H3WM8m0q4kKB3knKpDZJcbDT+kgDHo1E21utAy54DyDRThT5vN9mqoJsNnasGnipm4xsy4Jl7UQWtfThejof4+eAvnBBlNhsC1cCopoB2LmIvGvcZr9Y56KmvI1YFBK7pPaK9T5r+GkU1wkLQX4BlMPLez4Gr/23Fg/dN2qSpgr9yewJE5GZZlDAK/Sooe1ACY/NPYtEVUsO4y9DrS/vz9on3nil1PXzmLDF3in3AzyLLTvVlJwVj1exqJz6rBDajeA==&lt;/SignatureValue>  
&lt;KeyInfo>  
&lt;X509Data>  
&lt;X509Certificate>XIIDCzCCAfOgAwIBAgIQJyeEWFflS6hPDf21PNRTDjANBgkqhkiG9w0BAQsFADAeMRwwGgYDVQQDDBNXaW5kb3dzIEF6dXJlIFRvb2xzMB4XDTE1MDgyNjIxMTMxMVoXDTE2MDgyNjIxMjMxMlowHjEcMBoGA1UEAwwTV2luZG93cyBBenVyZSBUb29sczCCASIwDQYJKSoZIhvcNAQEBBQADggEPADCCAQoCggEBAK3Duc/We4doidpQVFEGSRqi7VIBpoSttyn6+qEALeWyFZrUdRODY0fT7yzLfI+GNEOkypYkhVgSv3rRD4LDF927ARrN9jp1uly2m5ck6x02Ahh5tvC/XeL0JsvTzoE1cUJNANvqZbVBw5KJoIjxoFLucKhiDsiyop5KbR+dCnYqDbVHp656KVZQ3O3cgGKoBwNJ8A43ZYO66ZzwpMOOe3EgzSzUGXeWR++EMO7MpLbmf7B7z9z36wgaOAVgb3aG7571yfeLzn+YQ/mCydRWc8YazMciUMdfehE5jS3mLceIS0efVb4M3R2uzG26/8wnbteERNIavj4J5GcmUzAKZEsCAwEAAaNFMEMwEgYDVR0TAQH/BAgwBgIEf////zAdBgNVHQ4EFgQU0Ws2wk8yXvmQHmAecizrMy7XyDV0wDgYDVR0PAQH/BAQDAgUgMA0GCSqGSIb3DQEBCwUAA4IBAQAcRVTnJGegjQNt7g0Qe5YftSStmm0+unG94sdlVhhhIsGqaKhijZ7BJxmC+B7lvGmkahAbX59Wz0NbMHpjj8r3hOn1oV6wjBwzxAXVzujLsceP7G6YvhYph2P6pgKrULipdX7KAc2VvGGpJRbvTKnG4R3GNu8E7ZhyPKPtNtRZ0FCfRF/d1qhAZ0Kzqa1u5tsWLD9hstz9ZhBs2tJkVkEz32yok6xZFKXcPgj8FE0z9LOxQ6EHdqxfPpY0sMCdca1xgOE5gqQXpBLp5FHEEdvJbuEuurAic1cI23MkpTWjL1n0ea4g9cYBJJPLaaa9GeMW/KMmerrhrZ1Ou4y2QLw2&lt;/X509Certificate>  
&lt;/X509Data>  
&lt;/KeyInfo>  
&lt;/Signature>  
&lt;/ReducaoZ>

3.4.2 Mensagem de Envio de Estoque

&lt;?xml version="1.0" encoding="utf-8"?>  
&lt;Estoque Versao="1.0">  
&lt;Mensagem>  
&lt;Estabelecimento>  
&lt;Ie>253525000&lt;/Ie>  
&lt;Cnpj>72170269000000&lt;/Cnpj>  
&lt;NomeEmpresarial>FARMACIA&lt;/NomeEmpresarial>  
&lt;/Estabelecimento>  
&lt;PafEcf>  
&lt;NumeroCredenciamento>1106900003000&lt;/NumeroCredenciamento>  
&lt;NomeComercial>PROGRAMA&lt;/NomeComercial>  
&lt;Versao>1.02&lt;/Versao>  
&lt;CnpjDesenvolvedor>73711814000108&lt;/CnpjDesenvolvedor>  
&lt;NomeEmpresarialDesenvolvedor>PODIUM&lt;/NomeEmpresarialDesenvolvedor>  
&lt;/PafEcf>  
&lt;DadosEstoque>  
&lt;DataReferenciaInicial>2015-08-01&lt;/DataReferenciaInicial>  
&lt;DataReferenciaFinal>2015-09-01&lt;/DataReferenciaFinal>  
&lt;Produtos>  
&lt;Produto>  
&lt;Descricao>Descricao do Produto No Estoque&lt;/Descricao>

&lt;Codigo>

&lt;CodigoGTIN>1234&lt;/CodigoGTIN>

&lt;CodigoCEST>1234&lt;/CodigoCEST>

&lt;CodigoNCMSH>1234&lt;/CodigoNCMSH>

&lt;CodigoProprio>1234&lt;/CodigoProprio>

&lt;/Codigo>

&lt;Quantidade>230&lt;/Quantidade>  
&lt;Unidade>Un&lt;/Unidade>  
&lt;ValorUnitario>230,00&lt;/ValorUnitario>  
&lt;SituacaoTributaria>Nao tributado&lt;/SituacaoTributaria>  
&lt;Aliquota>17,00&lt;/Aliquota>  
&lt;IsArredondado>true&lt;/IsArredondado>  
&lt;Ippt>Proprio&lt;/Ippt>  
&lt;SituacaoEstoque>Positivo&lt;/SituacaoEstoque>

&lt;ValorTotalAquisicaoMercadoria>1000,00&lt;/ValorTotalAquisicaoMercadoria>  
&lt;QuantidadeTotalAquisicaoMercadoria>99,999&lt;/QuantidadeTotalAquisicaoMercadoria>  
&lt;ValorTotalICMSDebitoFornecedor>80,00&lt;/ValorTotalICMSDebitoFornecedor>  
&lt;ValorBaseCalculoICMSST>850,00&lt;/ValorBaseCalculoICMSST>

&lt;ValorTotalICMSST>130,00&lt;/ValorTotalICMSST>  
&lt;/Produto>  
&lt;/Produtos>  
&lt;/DadosEstoque>  
&lt;/Mensagem>  
&lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#">  
&lt;SignedInfo>  
&lt;CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315" />  
&lt;SignatureMethod Algorithm="http://www.w3.org/2000/09/xmldsig#rsa-sha1" />  
&lt;Reference URI="">  
&lt;Transforms>  
&lt;Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature" />  
&lt;/Transforms>  
&lt;DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1" />  
&lt;DigestValue>0G6GVrG5xL6GnElW9xxJydpUQs8=&lt;/DigestValue>  
&lt;/Reference>  
&lt;/SignedInfo>  
&lt;SignatureValue>DtYo8438X2tS9nQHZjmCR5sOSLwXQGuP29BQC1v8bWLkCbrkUpH8LkqZSKAT3BNakfmcPIHrdDXveQcXerwR/2H3WM8m0q4akKB3knKpDZJcbDT+kgDHo1EutAy54DyDRThT5vN9mqoJsNnasGnipm4xsy4Jl7UQWtfThejof4+eAvnBBlNhsCZ1cCopoB2LmIvGvcZr9Y56KmvI1YFBK7pPaK9T5r+GkU1wkLQX4BlMPLez4Gr/23Fg/dN2qSpgr9yewJE5GZZlDAK/Sooe1ACY/NPYtEVUsO4y9DrS/vz9on3nil1PXzmLDF3in3AzyLLTvVlJwVj1exqJz6rBDajeA==&lt;/SignatureValue>  
&lt;KeyInfo>  
&lt;X509Data>  
&lt;X509Certificate>XIIDCzCCAfOgAwIBAgIQJyeEWFflS6hPDf21PNRTDjANBgkqhkiG9w0BAQsFADAeMRwwGgYDVQQDDBNXaW5kb3dzAIEF6dXJlIFRvb2xzMB4XDTE1MDgyNjIxMTMxMVoXDTE2MDgyNjIxMjMxMlowHjEcMBoGA1UEAwwTV2luZG93cyBVBenVyZSBUb29sczCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAK3Duc/We4doidpQVFEGSRqi7VIBpoSSttyn6+qEALeWyFZrUdRODY0fT7yzLfI+GNEOkypYkhVgSv3rRD4LDF927ARrN9jp1uly2m5ck6x02Ahh5tvC/XZeL0JsvTzoE1cUJNANvqZbVBw5KJoIjxoFLucKhiDsiyop5KbR+dCnYqDbVHp656KVZQ3O3cgGKoBwNJ8A43ZYO66ZzwpMOOe3EgzSzUGXeWR++EMO7MpLbmf7B7z9z36wgaOAVgb3aG7571yfeLzn+YQ/mCydRWc8YazMciUMdfehE5jS3mLceIS0efVb4M3R2uzG26/8wnbteERNIavj4J5GcmUzAKZEsCAwEAAaNFMEMwEgYDVR0TAQH/BAgwBgIEf////zAdBgNVHQ4EFgQU0Ws2wk8yvmQHmAecizrMy7XyDV0wDgYDVR0PAQH/BAQDAgUgMA0GCSqGSIb3DQEBCwUAA4IBAQAcRVTnJGegjQNt7g0Qe5YftSStmm0+unG94sdlVhhhIsGqaKhijZ7BJxmC+B7lvGmkahAbX59Wz0NbMHpjj8r3hOn1oV6wjBwzxAXVzujLsceP7G6YvhYph2P6pgKrULipdX7KAc2VvGGpJRbvTKnG4R3GNu8E7ZhyPKPtNtRZ0FCfRF/d1qhAZ0Kzqa1u5tsWLD9hstz9ZhBs2tJkVkEz32yok6xZFKXcPgj8FE0z9LOxQ6EHdqxfPpY0sMCdca1xgOE5gqQXpBLp5FHEEdvJbuEuurAic1cI23MkpTWjL1n0ea4g9cYBJJPLaaa9GeMW/KMmerrhrZ1Ou4y2QLw2&lt;/X509Certificate>  
&lt;/X509Data>  
&lt;/KeyInfo>  
&lt;/Signature>  
&lt;/Estoque>

3.4.3 Mensagem de Resposta de Envio de Redução Z e de Estoque

&lt;?xml version="1.0" encoding="UTF-8"?>  
&lt;Resposta Versao="1.0">  
&lt;Recibo>71CB9FFC-27F7-4184-ADCC-CA115C0F414B&lt;/Recibo>  
&lt;Tipo>Estoque&lt;/Tipo>  
&lt;DataReferencia>2016-01-01 a 2016-01-31&lt;/DataReferencia>  
&lt;EstadoProcessamentoCodigo>0&lt;/EstadoProcessamentoCodigo>  
&lt;EstadoProcessamentoDescricao>Aguardando&lt;/EstadoProcessamentoDescricao>  
&lt;Mensagem />  
&lt;/Resposta>

MANUEL DOS ANJOS MARQUES TEIXEIRA
