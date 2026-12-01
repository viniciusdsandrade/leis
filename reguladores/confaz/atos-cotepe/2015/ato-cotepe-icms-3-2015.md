---
titulo: "Ato COTEPE/ICMS nº 3, de 25 de março de 2015"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "3"
data: 2015-03-25
ementa: "Altera o Ato COTEPE/ICMS 05/14, que Dispõe sobre o leiaute e a especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 31.03.15"
data_publicacao: "2015-03-31"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2015/ac003_15"
sha256_html_fonte: "b3080fe1746e32c47ff4a139f368cff4e6679ee11fedb31a4820eaaf8e43ee9c"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 3, de 25 de março de 2015

ATO COTEPE/ICMS 3, DE 25 DE MARÇO DE 2015

Publicado no DOU de 31.03.15

Altera o Ato COTEPE/ICMS 05/14, que Dispõe sobre o leiaute e a especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML.

O **Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ**, no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, informa que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS, na sua 159ª reunião ordinária, realizada nos dias 24, 25 e 26 de março de 2015, em Brasília, DF, considerando o disposto no Convênio ICMS 15/08, de 4 de abril de 2008, decidiu:

**Art. 1º** O Anexo II - especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML, do Ato COTEPE/ICMS 05/14, de 25 de fevereiro de 2014, passa a vigorar conforme disposto no Anexo Único deste Ato COTEPE/ICMS.

**Art. 2º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao de sua publicação.

MANUEL DOS ANJOS MARQUES TEIXEIRA

**ANEXO ÚNICO**

**“Anexo II**

**Leiaute do arquivo do laudo do PAF-ECF em XML**

**1. Padrão Técnico do Arquivo XML**

**1.1 Codificação**

A especificação do documento XML é a recomendada pelo W3C para XML 1.0, disponível em http://www.w3.org/TR/REC-xml e a codificação dos caracteres será em UTF-8, assim todos os documentos XML serão iniciados com a seguinte declaração:

&lt;?xml version="1.0" encoding="UTF-8"?>

**1.2 Montagem do Arquivo**

O arquivo xml não pode conter:

Zeros não significativos para campos numéricos;

Espaços no início ou no final de campos numéricos e alfanuméricos;

Comentários;

Elementos *annotation* e *documentation*;

Caracteres de formatação, como *linefeed*, *carriage return*, *tab*, caractere de espaço;

*Namespace*.

**1.3 Schema**

O arquivo de laudo XML enviado deverá passar pela validação pelo Schema do XML (XSD), disponibilizado no endereço https://tributario.sef.sc.gov.br/tax.net/sat.cei.web/xsd/laudo.xsd

**1.4 Versionamento do XML e do XSD**

A identificação da versão do XML se dará no atributo “Versao”, no elemento “Laudo”, conforme:

&lt;Laudo Versao="1.0">

Para toda mudança de versão do arquivo XML, implica na atualização do seu respectivo Schema XML.

**1.5 Assinatura Digital**

A assinatura digital deve ser implementada utilizando-se o padrão XML Digital Signature (XMLDSig), com certificado emitido por entidade credenciada pela Infra-estrutura de Chaves Públicas Brasileira, o ICP-Brasil, contendo CNPJ do OTC, Órgão Técnico Credenciado pelo CONFAZ para Homologar PAF-ECF, ou o CPF do responsável pelo PAF-ECF, e seguindo os padrões:

Canonicalization method http://www.w3.org/TR/2001/REC-xml-c14n-20010315;

Signature method http://www.w3.org/2000/09/xmldsig#rsa-sha1;

Transform algorithm Enveloped, http://www.w3.org/2000/09/xmldsig#enveloped-signature;

Digest method algorithm http://www.w3.org/2000/09/xmldsig#sha1.

**2. Leiaute do Arquivo**

**2.1 Tabela**

Legenda das colunas:

Ele: campo elemento, no qual E corresponde a elemento e A para atributo;

Ni: campo nível, indica o nível hieráquico do elemento;

Pai: indica o elemento pai;

Tipo:

N – campo numérico;

C – campo alfanumérico;

B – campo booleano;

Oc: campo ocorrência, sendo:

x indica que há ocorrência fixa;

x-y indica a ocorrência mínima (x) e ocorrência máxima (y);

Tam: campo tamanho, sendo:

x-y, onde x indica o tamanho mínimo e y o tamanho máximo; a existência de um único valor indica que o campo tem tamanho fixo, devendo-se informar a quantidade de caracteres exigidos, preenchendo-se os zeros não significativos; tamanhos separados por vírgula indicam que o campo deve ter um dos tamanhos fixos da lista. O ‘\*’ é utilizado quando há uma lista de opções;

Dec: campo decimal, indica a quantidade máxima de casas decimais do campo;

<table><tbody><tr><td> <p> </p> </td> <td> <p>Campo</p> </td> <td> <p>Ele</p> </td> <td> <p>Ni</p> </td> <td> <p>Pai</p> </td> <td> <p>Tipo</p> </td> <td> <p>Oco</p> </td> <td> <p>Tam</p> </td> <td> <p>Dec</p> </td> <td> <p>Descrição</p> </td> </tr><tr><td> <p>1</p> </td> <td> <p>xml</p> </td> <td> <p>E</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Especificação do documento XML</p> </td> </tr><tr><td> <p>2</p> </td> <td> <p>Laudo</p> </td> <td> <p>E</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>3</p> </td> <td> <p>Versao</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>2</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p>2</p> </td> <td> <p>Versão do leiaute do arquivo  XML</p> </td> </tr><tr><td> <p>4</p> </td> <td> <p>Mensagem</p> </td> <td> <p>E</p> </td> <td> <p>2</p> </td> <td> <p>2</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>5</p> </td> <td> <p>Numero</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>12</p> </td> <td> <p>-</p> </td> <td> <p>Número do laudo PAF-ECF.</p> <p>Formatos:</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1. LLLNNNNNNN;</p> <p>2. RNLLLNNNNNNN.</p> <p>Exemplo:</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1. ABC1234567;</p> <p>2. R1ABC1234567.</p> </td> </tr><tr><td> <p>6</p> </td> <td> <p>EmiteNfe</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>B</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Se emite NFe.</p> </td> </tr><tr><td> <p>7</p> </td> <td> <p>Desenvolvedora</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Empresa desenvolvedora requerente</p> </td> </tr><tr><td> <p>8</p> </td> <td> <p>RazaoSocial</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>7</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Razão social</p> </td> </tr><tr><td> <p>9</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>7</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>10</p> </td> <td> <p>Ie</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>7</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>-</p> </td> <td> <p>Inscrição Estadual. Se for isento, informar “Isento”.</p> </td> </tr><tr><td> <p>11</p> </td> <td> <p>Endereco</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>7</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Endereço da empresa desenvolvedora requerente</p> </td> </tr><tr><td> <p>12</p> </td> <td> <p>Logradouro</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>13</p> </td> <td> <p>Numero</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-25</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>14</p> </td> <td> <p>Complemento</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>0-1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>15</p> </td> <td> <p>Bairro</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>16</p> </td> <td> <p>Municipio</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>17</p> </td> <td> <p>Uf</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>2</p> </td> <td> <p>-</p> </td> <td> <p>Unidade federativa.</p> <p> </p> <p>Exemplo: SC</p> </td> </tr><tr><td> <p>18</p> </td> <td> <p>Cep</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>11</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>8</p> </td> <td> <p>-</p> </td> <td> <p>Código de endereçamento postal.</p> <p> </p> <p>Exemplo: 88000000</p> </td> </tr><tr><td> <p>19</p> </td> <td> <p>Contato</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>7</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Contato na empresa desenvolvedora requerente</p> </td> </tr><tr><td> <p>20</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>19</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>21</p> </td> <td> <p>Cpf</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>11</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>22</p> </td> <td> <p>Telefone</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>19</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>15</p> </td> <td> <p>-</p> </td> <td> <p>DDD juntamente com o  número de telefone.</p> <p> </p> <p>Exemplo: 4836645504</p> </td> </tr><tr><td> <p>23</p> </td> <td> <p>Email</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>19</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>24</p> </td> <td> <p>ResponsavelAcompanhamentoTestes</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Nome do responsável pelo acompanhamento dos testes</p> </td> </tr><tr><td> <p>25</p> </td> <td> <p>Otc</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Órgão técnico credenciado</p> </td> </tr><tr><td> <p>26</p> </td> <td> <p>RazaoSocial</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>25</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Razão social</p> </td> </tr><tr><td> <p>27</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>25</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>28</p> </td> <td> <p>Ie</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>25</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-20</p> </td> <td> <p>-</p> </td> <td> <p>Inscrição Estadual. Se for isento, informar “Isento”</p> </td> </tr><tr><td> <p>29</p> </td> <td> <p>Endereco</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>25</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Endereço</p> </td> </tr><tr><td> <p>30</p> </td> <td> <p>Logradouro</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Endereço do órgão técnico credenciado</p> <p> </p> </td> </tr><tr><td> <p>31</p> </td> <td> <p>Numero</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-25</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>32</p> </td> <td> <p>Complemento</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>0-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>33</p> </td> <td> <p>Bairro</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>34</p> </td> <td> <p>Municipio</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>35</p> </td> <td> <p>Uf</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>2</p> </td> <td> <p>-</p> </td> <td> <p>Unidade federativa.</p> <p> </p> <p>Exemplo: SC</p> </td> </tr><tr><td> <p>36</p> </td> <td> <p>Cep</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>8</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>37</p> </td> <td> <p>PeriodoAnalise</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>25</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Período de realização da análise</p> </td> </tr><tr><td> <p>38</p> </td> <td> <p>DataInicio</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>37</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p>-</p> </td> <td> <p>Data de início.</p> <p> </p> <p>Formato: NNNN-NN-NN, sendo  AAAA-MM-DD.</p> <p> </p> <p>Exemplo: 2014-12-31</p> </td> </tr><tr><td> <p>39</p> </td> <td> <p>DataFim</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>37</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p>-</p> </td> <td> <p>Data de término.</p> <p> </p> <p>Formato: NNNN-NN-NN, sendo  AAAA-MM-DD.</p> <p>Exemplo: 2014-12-31</p> </td> </tr><tr><td> <p>40</p> </td> <td> <p>VersaoEspecificacaoRequisitos</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>29</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-5</p> </td> <td> <p>2</p> </td> <td> <p>Versão da especificação de requisitos.</p> <p>Formato: NN.NN</p> </td> </tr><tr><td> <p>41</p> </td> <td> <p>IdentificacaoPaf</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação do programa aplicativo fiscal (PAF-ECF)</p> </td> </tr><tr><td> <p>42</p> </td> <td> <p>NomeComercial</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Nome comercial</p> </td> </tr><tr><td> <p>43</p> </td> <td> <p>Versao</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Versão</p> </td> </tr><tr><td> <p>44</p> </td> <td> <p>ArquivoExecutavelPrincipal</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Principal arquivo executável</p> </td> </tr><tr><td> <p>45</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>44</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>46</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>44</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>47</p> </td> <td> <p>ArquivosRelacaoExecutaveis</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Arquivo que contém a relação dos arquivos executáveis que realizam os procedimentos constantes da ER-PAF</p> </td> </tr><tr><td> <p>48</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>47</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>49</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>47</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>50</p> </td> <td> <p>ArquivosExecutaveis</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Relação dos arquivos executáveis que realizam os requisitos estabelecidos na ER-PAF-EC</p> </td> </tr><tr><td> <p>51</p> </td> <td> <p>ArquivoExecutavel</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>50</p> </td> <td> <p>-</p> </td> <td> <p>1-40000</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Arquivo executável</p> </td> </tr><tr><td> <p>52</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>51</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>53</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>51</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>54</p> </td> <td> <p>ArquivosOutros</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Outros arquivos utilizados</p> </td> </tr><tr><td> <p>55</p> </td> <td> <p>ArquivoOutro</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>54</p> </td> <td> <p>-</p> </td> <td> <p>0-40000</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>56</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>55</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>57</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>55</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>58</p> </td> <td> <p>EnvelopeSeguranca</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação do envelope de segurança onde foram lacrados os arquivos fontes e executáveis</p> </td> </tr><tr><td> <p>59</p> </td> <td> <p>Marca</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>58</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>60</p> </td> <td> <p>Modelo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>58</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>61</p> </td> <td> <p>Numero</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>58</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>62</p> </td> <td> <p>PerfisRequisitos</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>41</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Perfis de Requisitos que podem ser configurados para funcionamento do PAF-ECF</p> </td> </tr><tr><td> <p>63</p> </td> <td> <p>PerfilRequisito</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>62</p> </td> <td> <p>A</p> </td> <td> <p>1-255</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>64</p> </td> <td> <p>CaracteristicasPaf</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Características do programa aplicativo fiscal</p> </td> </tr><tr><td> <p>65</p> </td> <td> <p>LinguagemProgramacao</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Linguagem de programação.</p> </td> </tr><tr><td> <p>66</p> </td> <td> <p>SistemaOperacional</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Sistema operacional.</p> <p> </p> </td> </tr><tr><td> <p>67</p> </td> <td> <p>GerenciadorBancoDados</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Gerenciado de banco de dados.</p> </td> </tr><tr><td> <p>68</p> </td> <td> <p>TipoDesenvolvimento</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Tipo de desenvolvimento.</p> <p> </p> <p>Opções:</p> <p>1. Comercializável;</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>2. Exclusivo próprio;</p> <p>3. Exclusivo terceirizado.</p> <p> </p> </td> </tr><tr><td> <p>69</p> </td> <td> <p>TipoFuncionamento</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Tipo de funcionamento.</p> <p> </p> <p>Opções:</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>1. Exclusivamente  stand alone;</p> <p>2. Em rede;</p> <p>3. Parametrizável.</p> </td> </tr><tr><td> <p>70</p> </td> <td> <p>MeioGeracaoArquivoSintegraEfd</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Meio de geração do arquivo SINTEGRA ou EFD (SPED)</p> <p> </p> </td> </tr><tr><td> <p>71</p> </td> <td> <p>Modo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>70</p> </td> <td> <p>A</p> </td> <td> <p>1-3</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Opções:</p> <p>1. Pelo PAF-ECF;</p> <p>2. Pelo sistema de retaguarda;</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>3. Pelo istema PED ou EFD</p> </td> </tr><tr><td rowspan="2"> <p>72</p> </td> <td rowspan="2"> <p>IntegracaoPaf</p> </td> <td rowspan="2"> <p>E</p> </td> <td rowspan="2"> <p>4</p> </td> <td rowspan="2"> <p>64</p> </td> <td rowspan="2"> <p>A</p> </td> <td rowspan="2"> <p>1</p> </td> <td rowspan="2"> <p>*</p> </td> <td rowspan="2"> <p>-</p> </td> <td> <p>Integração do programa aplicativo fiscal.</p> <p>Opções:</p> </td> </tr><tr><td> <p> </p> </td> </tr><tr><td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td rowspan="2"> <p> </p> </td> <td> <p>1. Com sistema de gestão ou retaguarda;</p> <p>2. Com sistema PED;</p> </td> </tr><tr><td> <p> </p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>3. Ccom ambos;</p> <p>4. Não integrado.</p> </td> </tr><tr><td> <p>73</p> </td> <td> <p>FormaImpressao</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Forma de impressão de item em cupom fiscal (concomitância com dispositivo de visualização do registro do item)</p> </td> </tr><tr><td> <p>74</p> </td> <td> <p>Modo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>73</p> </td> <td> <p>A</p> </td> <td> <p>1-255</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Opções: </p> <p>1. Concomitante;</p> <p>2. Não concomitante, com emissão de DAV;</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>3. Não concomitante, com</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>controle de pré-venda;</p> <p>4. Não concomitante, com controle de conta de cliente;</p> <p>5. DAV - emitido sem</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>possibilidade de impressão;</p> <p>6. DAV - impresso em impressora não fiscal;</p> <p>7. DAV - impresso em ECF.</p> <p> </p> </td> </tr><tr><td> <p>75</p> </td> <td> <p>TratamentoInterrupcao</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Tratamento da interrupção durante a emissão de cupom fiscal</p> <p> </p> </td> </tr><tr><td> <p>76</p> </td> <td> <p>Modo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>75</p> </td> <td> <p>A</p> </td> <td> <p>1-255</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Opções:</p> <p>1. Recuperação de dados;</p> <p>2. Cancelamento automático;</p> <p>3. Bloqueio de funções.</p> </td> </tr><tr><td> <p>77</p> </td> <td> <p>AplicacoesEspeciais</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>64</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Aplicações especiais</p> </td> </tr><tr><td> <p>78</p> </td> <td> <p>AplicacaoEspecial</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>77</p> </td> <td> <p>A</p> </td> <td> <p>1-255</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Opções ver no item 2.3</p> </td> </tr><tr><td> <p>79</p> </td> <td> <p>SistemasGestao</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação do sistema de gestão ou retaguarda que executa pelo menos um dos requisitos atribuídos ao</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>PAF-ECF e que, obrigatória e exclusivamente, funciona integrado ao PAF-ECF.</p> </td> </tr><tr><td> <p>80</p> </td> <td> <p>SistemaGestao</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>79</p> </td> <td> <p>-</p> </td> <td> <p>0-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>81</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>80</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Nome do sistema</p> </td> </tr><tr><td> <p>82</p> </td> <td> <p>EmpresaDesenvolvedora</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>80</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>83</p> </td> <td> <p>RazaoSocial</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>82</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Razão social</p> </td> </tr><tr><td> <p>84</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>82</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>85</p> </td> <td> <p>ArquivosExecutaveis</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>80</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Arquivos executáveis</p> </td> </tr><tr><td> <p>86</p> </td> <td> <p>ArquivoExecutavel</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>85</p> </td> <td> <p>-</p> </td> <td> <p>1-40000</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>87</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>86</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>88</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>86</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>89</p> </td> <td> <p>RequisitosExecutados</p> </td> <td> <p>E</p> </td> <td> <p>8</p> </td> <td> <p>88</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Requisitos executados</p> </td> </tr><tr><td> <p>90</p> </td> <td> <p>RequisitoExecutado</p> </td> <td> <p>E</p> </td> <td> <p>9</p> </td> <td> <p>89</p> </td> <td> <p>A</p> </td> <td> <p>1-255</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>91</p> </td> <td> <p>SistemasPed</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação dos sistemas de PED (SPED, SINTEGRA, documentos e livros) que funcionam integrados ao PAF-ECF</p> </td> </tr><tr><td> <p>92</p> </td> <td> <p>SistemaPed</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>91</p> </td> <td> <p>-</p> </td> <td> <p>0-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>93</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>92</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Nome do sistema</p> </td> </tr><tr><td> <p>94</p> </td> <td> <p>EmpresaDesenvolvedora</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>92</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Empresa desenvolvedora</p> </td> </tr><tr><td> <p>95</p> </td> <td> <p>RazaoSocial</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>94</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Razão social</p> </td> </tr><tr><td> <p>96</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>94</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>97</p> </td> <td> <p>ArquivosExecutaveis</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>92</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Arquivos executáveis</p> </td> </tr><tr><td> <p>98</p> </td> <td> <p>ArquivoExecutavel</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>97</p> </td> <td> <p>-</p> </td> <td> <p>1-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>99</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>98</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>100</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>98</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>101</p> </td> <td> <p>Funcao</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>98</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Função</p> </td> </tr><tr><td> <p>102</p> </td> <td> <p>SistemasPedNfe</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação dos sistemas de PED que geram a NF-e e funcionam integrados ao PAF-ECF</p> </td> </tr><tr><td> <p>103</p> </td> <td> <p>SistemaPedNfe</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>102</p> </td> <td> <p>-</p> </td> <td> <p>0-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>104</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>103</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Nome do sistema</p> </td> </tr><tr><td> <p>105</p> </td> <td> <p>EmpresaDesenvolvedora</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>103</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Empresa desenvolvedora</p> </td> </tr><tr><td> <p>106</p> </td> <td> <p>RazaoSocial</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>105</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Razão social</p> </td> </tr><tr><td> <p>107</p> </td> <td> <p>Cnpj</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>105</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>14</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>108</p> </td> <td> <p>ArquivosExecutaveis</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>103</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Arquivos executáveis</p> </td> </tr><tr><td> <p>109</p> </td> <td> <p>ArquivoExecutavel</p> </td> <td> <p>E</p> </td> <td> <p>6</p> </td> <td> <p>108</p> </td> <td> <p>-</p> </td> <td> <p>1-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>110</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>109</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>111</p> </td> <td> <p>Md5</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>109</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>32</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>112</p> </td> <td> <p>Funcao</p> </td> <td> <p>E</p> </td> <td> <p>7</p> </td> <td> <p>109</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Função</p> </td> </tr><tr><td> <p>113</p> </td> <td> <p>EcfAnaliseFuncional</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Identificação dos equipamentos ECF utilizados para a análise funcional</p> </td> </tr><tr><td> <p>114</p> </td> <td> <p>MarcaModelo</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>113</p> </td> <td> <p>-</p> </td> <td> <p>1-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>115</p> </td> <td> <p>Marca</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>114</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>116</p> </td> <td> <p>Modelo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>114</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>117</p> </td> <td> <p>MarcasModelosCompativeis</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Relação de marcas e modelos de equipamentos ECF compatíveis com o PAF-ECF</p> </td> </tr><tr><td> <p>118</p> </td> <td> <p>MarcaModelo</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>117</p> </td> <td> <p>-</p> </td> <td> <p>1-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>119</p> </td> <td> <p>Marca</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>118</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>120</p> </td> <td> <p>Modelo</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>178</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>121</p> </td> <td> <p>VersaoErPaf</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Versão do ER-PAF</p> </td> </tr><tr><td> <p>122</p> </td> <td> <p>RoteiroAnalise</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Informações do roteiro</p> </td> </tr><tr><td> <p>123</p> </td> <td> <p>VersaoRoteiro</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>122</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Versão do roteiro de análise</p> </td> </tr><tr><td> <p>124</p> </td> <td> <p>Mes</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>122</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>2</p> </td> <td> <p>-</p> </td> <td> <p>Mês. Exemplo: 12</p> </td> </tr><tr><td> <p>125</p> </td> <td> <p>Ano</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>122</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>Ano. Exemplo: 2014</p> </td> </tr><tr><td> <p>126</p> </td> <td> <p>NaoConformidades</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Relatório de não conformidade</p> </td> </tr><tr><td> <p>127</p> </td> <td> <p>NaoConformidade</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>126</p> </td> <td> <p>-</p> </td> <td> <p>0-255</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>128</p> </td> <td> <p>Requisito</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>127</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>129</p> </td> <td> <p>Item</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>127</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Item do requisito</p> <p> </p> <p>Exemplo: 2c</p> </td> </tr><tr><td> <p>130</p> </td> <td> <p>Descricao</p> </td> <td> <p>E</p> </td> <td> <p>5</p> </td> <td> <p>16</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p> </p> </td> <td> <p>Descrição do motivo da não conformidade</p> <p> </p> <p>Exemplo: Não</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>conformidade ao item 2c do requisito Y, faz isso ou aquilo</p> </td> </tr><tr><td> <p>131</p> </td> <td> <p>ComentarioOtc</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>0-50000</p> </td> <td> <p>-</p> </td> <td> <p>Comentários e observações a critério do Órgão Técnico Credenciado (OTC)</p> </td> </tr><tr><td> <p>132</p> </td> <td> <p>Declaracao</p> </td> <td> <p>E</p> </td> <td> <p> </p> </td> <td> <p>4</p> </td> <td> <p>B</p> </td> <td> <p>1</p> </td> <td> <p>*</p> </td> <td> <p>-</p> </td> <td> <p>Se apresentou a declaração de não conformidade para o requisito XXXI.</p> <p>Opções:</p> </td> </tr><tr><td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p> </p> </td> <td> <p>true - apresentou;</p> <p>false - não apresentou.</p> </td> </tr><tr><td> <p>133</p> </td> <td> <p>Emissao</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Local e data de emissão</p> </td> </tr><tr><td> <p>134</p> </td> <td> <p>Data</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>133</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>10</p> </td> <td> <p>-</p> </td> <td> <p>Formato: NNNN-NN-NN, sendo  AAAA-MM-DD.</p> <p> </p> <p>Exemplo: 2014-12-31</p> <p> </p> </td> </tr><tr><td> <p>135</p> </td> <td> <p>Local</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>133</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p>Local de emissão.</p> <p>Formato: cidade, estado.</p> <p>Exemplo: Florianópolis, Santa Catarina</p> </td> </tr><tr><td> <p>136</p> </td> <td> <p>ExecucaoTestes</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Execução dos Testes</p> </td> </tr><tr><td> <p>137</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>136</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>138</p> </td> <td> <p>Cargo</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>136</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>139</p> </td> <td> <p>Cpf</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>136</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>11</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>140</p> </td> <td> <p>AprovacaoRelatorio</p> </td> <td> <p>E</p> </td> <td> <p>3</p> </td> <td> <p>4</p> </td> <td> <p>-</p> </td> <td> <p>1</p> </td> <td> <p>-</p> </td> <td> <p>-</p> </td> <td> <p>Aprovação do relatório</p> </td> </tr><tr><td> <p>141</p> </td> <td> <p>Nome</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>140</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>142</p> </td> <td> <p>Cargo</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>140</p> </td> <td> <p>A</p> </td> <td> <p>1</p> </td> <td> <p>1-4000</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr><tr><td> <p>143</p> </td> <td> <p>Cpf</p> </td> <td> <p>E</p> </td> <td> <p>4</p> </td> <td> <p>140</p> </td> <td> <p>N</p> </td> <td> <p>1</p> </td> <td> <p>11</p> </td> <td> <p>-</p> </td> <td> <p> </p> </td> </tr></tbody></table>

**2.2 Exemplo**

&lt;?xml version="1.0" encoding="UTF-8"?> 1

&lt;Laudo 2 Versao="1.0" 3>

&lt;Mensagem> 4

&lt;Numero>R1ABC1234567&lt;/Numero> 5

&lt;EmiteNfe>true&lt;/EmiteNfe> 6

&lt;Desenvolvedora> 7

&lt;RazaoSocial>RazaoSocial&lt;/RazaoSocial> 8

&lt;Cnpj>11111111111111&lt;/Cnpj> 9

&lt;Ie>11111111111111111111&lt;/Ie> 10

&lt;Endereco> 11

&lt;Logradouro>Logradouro&lt;/Logradouro> 12

&lt;Numero>1234&lt;/Numero> 13

&lt;Complemento /> 14

&lt;Bairro>Centro&lt;/Bairro> 15

&lt;Municipio>Florianópolis&lt;/Municipio> 16

&lt;Uf>SC&lt;/Uf> 17

&lt;Cep>88000000&lt;/Cep> 18

&lt;/Endereco>

&lt;Contato> 19

&lt;Nome>João da Silva&lt;/Nome> 20

&lt;Cpf>11111111111&lt;/Cpf> 21

&lt;Telefone>4832333333&lt;/Telefone> 22

&lt;Email>email@sef.sc.gov.br&lt;/Email> 23

&lt;/Contato>

&lt;ResponsavelAcompanhamentoTestes>Maria dos Santos&lt;/ResponsavelAcompanhamentoTestes> 24

&lt;/Desenvolvedora>

&lt;Otc> 25

&lt;RazaoSocial>Fundação Universidade Regional de Blumenau - FURB&lt;/RazaoSocial> 26

&lt;Cnpj>11111111111111&lt;/Cnpj> 27

&lt;Ie>Isento&lt;/Ie> 28

&lt;Endereco> 29

&lt;Logradouro>Rua da empresa desenvolvedora&lt;/Logradouro> 30

&lt;Numero>999&lt;/Numero> 31

&lt;Complemento /> 32

&lt;Bairro>Vila Formosa&lt;/Bairro> 33

&lt;Municipio>Blumenau&lt;/Municipio> 34

&lt;Uf>SC&lt;/Uf> 35

&lt;Cep>10900000&lt;/Cep> 36

&lt;/Endereco>

&lt;PeriodoAnalise> 37

&lt;DataInicio>2012-10-07&lt;/DataInicio> 38

&lt;DataFim>2012-10-07&lt;/DataFim> 39

&lt;/PeriodoAnalise>

&lt;VersaoEspecificacaoRequisitos>01.00&lt;/VersaoEspecificacaoRequisitos> 40

&lt;/Otc>

&lt;IdentificacaoPaf> 41

&lt;NomeComercial>PAF-ECF&lt;/NomeComercial> 42

&lt;Versao>1.0&lt;/Versao> 43

&lt;ArquivoExecutavelPrincipal> 44

&lt;Nome>Venda.exe&lt;/Nome> 45

&lt;Md5>a1207371072bb6436b29110542a419d5&lt;/Md5> 46

&lt;/ArquivoExecutavelPrincipal>

&lt;ArquivoRelacaoExecutaveis> 47

&lt;Nome>Lista.TXT&lt;/Nome> 48

&lt;Md5>91207371072bb6436b29110542a41927&lt;/Md5> 49

&lt;/ArquivoRelacaoExecutaveis>

&lt;ArquivosExecutaveis> 50

&lt;ArquivoExecutavel> 51

&lt;Nome>Venda.exe&lt;/Nome> 52

&lt;Md5>01207371072bb6436b29110542a41927&lt;/Md5> 53

&lt;/ArquivoExecutavel>

&lt;/ArquivosExecutaveis>

&lt;ArquivosOutros> 54

&lt;ArquivoOutro> 55

&lt;Nome>Relacao.txt&lt;/Nome> 56

&lt;Md5>aaa07371072bb6436b29110542a41927&lt;/Md5> 57

&lt;/ArquivoOutro>

&lt;/ArquivosOutros>

&lt;EnvelopeSeguranca> 58

&lt;Marca>Marca&lt;/Marca> 59

&lt;Modelo>Modelo&lt;/Modelo> 60

&lt;Numero>123456&lt;/Numero> 61

&lt;/EnvelopeSeguranca>

&lt;PerfisRequisitos> 62

&lt;PerfilRequisito>A&lt;/PerfilRequisito> 63

&lt;/PerfisRequisitos>

&lt;/IdentificacaoPaf>

&lt;CaracteristicasPaf> 64

&lt;LinguagemProgramacao>C#&lt;/LinguagemProgramacao> 65

&lt;SistemaOperacional>Windows&lt;/SistemaOperacional> 66

&lt;GerenciadorBancoDados>Informix&lt;/GerenciadorBancoDados> 67

&lt;TipoDesenvolvimento>Exclusivo terceirizado&lt;/TipoDesenvolvimento> 68

&lt;TipoFuncionamento>Em rede&lt;/TipoFuncionamento> 69

&lt;MeioGeracaoArquivoSintegraEfd> 70

&lt;Modo>Pelo sistema de retaguarda&lt;/Modo> 71

&lt;/MeioGeracaoArquivoSintegraEfd>

&lt;IntegracaoPaf>Com ambos&lt;/IntegracaoPaf> 72

&lt;FormaImpressao> 73

&lt;Modo>Concomitante&lt;/Modo> 74

&lt;/FormaImpressao>

&lt;TratamentoInterrupcao> 75

&lt;Modo>Recuperação de dados&lt;/Modo> 76

&lt;/TratamentoInterrupcao>

&lt;AplicacoesEspeciais> 77

&lt;AplicacaoEspecial>Posto de pedágio&lt;/AplicacaoEspecial> 78

&lt;/AplicacoesEspeciais>

&lt;/CaracteristicasPaf>

&lt;SistemasGestao> 79

&lt;SistemaGestao> 80

&lt;Nome>Automação Comercial&lt;/Nome> 81

&lt;EmpresaDesenvolvedora> 82

&lt;RazaoSocial>Empresa Desenvolvedora Ltda.&lt;/RazaoSocial> 83

&lt;Cnpj>11111111111111&lt;/Cnpj> 84

&lt;/EmpresaDesenvolvedora>

&lt;ArquivosExecutaveis> 85

&lt;ArquivoExecutavel> 86

&lt;Nome>Arquivo.42r&lt;/Nome> 87

&lt;Md5>8c4170629e70b44701 fb3401260797ca&lt;/Md5> 88

&lt;RequisitosExecutados> 89

&lt;RequisitoExecutado>Requisito A (s) executado (s): Sistema de Gestao I Retaguarda.&lt;/RequisitoExecutado> 90

&lt;/RequisitosExecutados>

&lt;/ArquivoExecutavel>

&lt;/ArquivosExecutaveis>

&lt;/SistemaGestao>

&lt;/SistemasGestao>

&lt;SistemasPed> 91

&lt;SistemaPed> 92

&lt;Nome>Sistema&lt;/Nome> 93

&lt;EmpresaDesenvolvedora> 94

&lt;RazaoSocial>Razão Social&lt;/RazaoSocial> 95

&lt;Cnpj>11111111111111&lt;/Cnpj> 96

&lt;/EmpresaDesenvolvedora>

&lt;ArquivosExecutaveis> 97

&lt;ArquivoExecutavel> 98

&lt;Nome>Arquivo.exe&lt;/Nome> 99

&lt;Md5>8c4170629e70b44701 fb3401260797ca&lt;/Md5> 100

&lt;Funcao>Gerar Sintegra e Sped&lt;/Funcao> 101

&lt;/ArquivoExecutavel>

&lt;/ArquivosExecutaveis>

&lt;/SistemaPed>

&lt;/SistemasPed>

&lt;SistemasPedNfe> 102

&lt;SistemaPedNfe> 103

&lt;Nome>Nome&lt;/Nome> 104

&lt;EmpresaDesenvolvedora> 105

&lt;RazaoSocial>Empresa Desenvolvedora Ltda.&lt;/RazaoSocial> 106

&lt;Cnpj>11111111111111&lt;/Cnpj> 107

&lt;/EmpresaDesenvolvedora>

&lt;ArquivosExecutaveis> 108

&lt;ArquivoExecutavel> 109

&lt;Nome>Arquivo.exe&lt;/Nome> 110

&lt;Md5>8c4170629e70b44701 fb3401260797ca&lt;/Md5> 111

&lt;Funcao>Gerar Sintegra e Sped&lt;/Funcao> 112

&lt;/ArquivoExecutavel>

&lt;/ArquivosExecutaveis>

&lt;/SistemaPedNfe>

&lt;/SistemasPedNfe>

&lt;EcfAnaliseFuncional> 113

&lt;MarcaModelo> 114

&lt;Marca>Marca&lt;/Marca> 115

&lt;Modelo>Modelo&lt;/Modelo> 116

&lt;/MarcaModelo>

&lt;/EcfAnaliseFuncional>

&lt;MarcasModelosCompativeis> 117

&lt;MarcaModelo> 118

&lt;Marca>Marca&lt;/Marca> 119

&lt;Modelo>Modelo&lt;/Modelo> 120

&lt;/MarcaModelo>

&lt;/MarcasModelosCompativeis>

&lt;VersaoErPaf>1&lt;/VersaoErPaf> 121

&lt;RoteiroAnalise> 122

&lt;VersaoRoteiro>1&lt;/VersaoRoteiro> 123

&lt;Mes>12&lt;/Mes> 124

&lt;Ano>2013&lt;/Ano> 125

&lt;/RoteiroAnalise>

&lt;NaoConformidades> 126

&lt;NaoConformidade> 127

&lt;Requisito>X&lt;/Requisito> 128

&lt;Item>1&lt;/Item> 129

&lt;Descricao>Não há acesso ao campo quantidade do item comercializado.&lt;/Descricao> 130

&lt;/NaoConformidade>

&lt;/NaoConformidades>

&lt;ComentarioOtc/> 131

&lt;Declarao>true&lt;/Declaracao> 132

&lt;Emissao> 133

&lt;Data>2013-09-16&lt;/Data> 134

&lt;Local>Florianópolis, SC&lt;/Local> 135

&lt;/Emissao>

&lt;ExecucaoTestes> 136

&lt;Nome>Nome&lt;/Nome> 137

&lt;Cargo>Cargo&lt;/Cargo> 138

&lt;Cpf>11111111111&lt;/Cpf> 139

&lt;/ExecucaoTestes>

&lt;AprovacaoRelatorio> 140

&lt;Nome>Nome&lt;/Nome> 141

&lt;Cargo>Cargo&lt;/Cargo> 142

&lt;Cpf>11111111111&lt;/Cpf> 143

&lt;/AprovacaoRelatorio>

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

&lt;DigestValue>E2TsF+B06hsd5OedUeme+lzlv+M=&lt;/DigestValue>

&lt;/Reference>

&lt;/SignedInfo>

&lt;SignatureValue>IfBq+BOkEO8czbFLuKQ3y0ZEVqVceBYIHo8gWDug/pa9oVJd4wBf5/FfxJkyJyN/jFDKAXK8kpdRHL1B+9bm2G1Nv9pjYRESj2B/yP3lbRyLUFUklQlcXyU4sL8ddNwhdNpXjn0FG+r81sTmX4CJCDbJNTRHYT0q8ks78wcc0gYfn4+0R0eQAE6nXG9LE8nKx3TmqSKgYseR4XdtDw7N6HsaGrSUIIwveGjqmWFcmv0tMXJFdCLwFCYJaNwWcpWtZxppEt10acynCk+XbvnUQvq/8RAaB6oqGvubxo46MJphGUG9cINvSdEgg4QOtkieja8OkfeG9IwtI/8c4Yo9bg==&lt;/SignatureValue>

&lt;KeyInfo>

&lt;X509Data>

&lt;X509Certificate>MIIDDTCCAfWgAwIBAgIQUudAoDCjfolNTXzG+nS+oDANBgkqhkiG9w0BAQUFADAUMRIwEAYDVQQDEwlibm9ndWVpcmEwIBcNMTMwNTI4MTc0MDQxWhgPMjExMzA1MDQxNzQwNDFaMBQxEjAQBgNVBAMTCWJub2d1ZWlyYTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAM6Vhdik+0moXsg7hCJnSlZ+pxe1BwlaFm3jPqKHWDvfTqTJWpm0qGienO+tzeodgccUTjkK7SQlb3XJwC3Gc2+4TivmuHrj751rFroiyS8EylwJBP914QiZTE830TZrdpT0y5ah97+cBzfRWwWqAG0g7TNiRSXiCkA3oWhgTH+0L0dqdGpHD//5tPeCnRf7Sn5lYeZv9mhYDl6NmydsNCzDz4oxO4HeULKet1jkUcPv4yqcmlnPiAPp5pG69Z96NzfakJAlkkn+ZoL1BiRW5ovvpMCgO5Ye9smjlNqiuGqKXLz1VchGwWwH0HMmfJ9ZPOXWbJW6pKmY7wgGDnDdWlsCAwEAAaNZMFcwFQYDVR0lBA4wDAYKKwYBBAGCNwoDBDAzBgNVHREELDAqoCgGCisGAQQBgjcUAgOgGgwYYm5vZ3VlaXJhQHNlZi5zYy5nb3YuYnIAMAkGA1UdEwQCMAAwDQYJKoZIhvcNAQEFBQADggEBAFCyhSK2OD5bQAuJ1/cFqQ6M6IoUV456a4ad128be+EfjxZZEAR5ZeC1B7YAfd6EqFpW4jeeHAlfJZ5oYr6FpvdCEIgasg1Ldbe4AT5gp6XDAKSW+YqUARfFg7W0fDkZ8QzdX3L4AIbcfyuBQ34cvGNBWtqvz2x8qWhY1lNcumYvXh/Uhzxdkpmr9+VqBoJ2XNH12iISznPmONk847FhX9+nIdoY0SGXX3Y7OFDAL8dkxS9aiXxaHCM9Pd6yQH/3fvZTWZEXZ6PxhxPCH5+3+ronRJakt31GiLQQI8pzqEmJ92ce40ebB1Czit6N5NcCGTX82hsAnm72fjkCUhPh6gE=&lt;/X509Certificate>

&lt;/X509Data>

&lt;/KeyInfo>

&lt;/Signature>

&lt;/Laudo>

**2.3 Opções de Aplicações Especiais**

1\. Posto de pedágio;

2\. Transporte de passageiros;

3\. Farmácia de manipulação;

4\. Oficina de conserto com DAV-OS;

5\. Oficina de conserto com conta de cliente;

6\. Bar, restaurante e estabelecimento similar com utilização de ECF-restaurante e balança interligada

7\. Bar, restaurante e estabelecimento similar com utilização de ECF-normal e balança interligada

8\. Bar, restaurante e estabelecimento similar com utilização de ECF-restaurante e sem balança interligada

9\. Bar, restaurante e estabelecimento similar com utilização de ECF-normal e sem balança interligada

10\. Posto revendedor de combustível com sistema de interligação de bombas

11\. Posto revendedor de combustível sem sistema de interligação de bombas

12\. Estacionamento, motéis e similares, que pratiquem o controle de tráfego de veículos ou pessoas

13\. Prestador de serviço de cinema, espetáculos ou similares

14\. Demais atividades

15\. Estabelecimento enquadrado no simples nacional (art. 5º do ato cotepe da ER-PAF-ECF)”.
