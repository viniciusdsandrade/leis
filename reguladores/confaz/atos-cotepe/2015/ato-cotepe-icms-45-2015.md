---
titulo: "Ato COTEPE/ICMS nº 45, de 19 de outubro de 2015"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "45"
data: 2015-10-19
ementa: "Altera o Anexo II – especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML, do Ato COTEPE/ICMS 5, de 25 de fevereiro de 2014."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU em 26.10.15"
data_publicacao: "2015-10-26"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2015/ac045_15"
sha256_html_fonte: "1f109612f3bbb23fc098828416cdcea098831d0913e920b63eb29d90fb957758"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 45, de 19 de outubro de 2015

ATO COTEPE/ICMS 45, DE 19 DE OUTUBRO DE 2015

Publicado no DOU em 26.10.15

Altera o Anexo II – especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML, do Ato COTEPE/ICMS 5, de 25 de fevereiro de 2014.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ,** no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, informa que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS), na sua 242ª reunião extraordinária, realizada no dia 19 de outubro de 2015, em Brasília, DF, aprovou o leiaute e para elaboração do Laudo de Análise Funcional de PAF-ECF, em formato XML, prevista no Convênio ICMS 15, de 4 de abril de 2008.

**Art. 1º** Fica alterado o Anexo II - especificação técnica para elaboração do Laudo de Análise Funcional de PAF-ECF em formato XML, do Ato COTEPE/ICMS 5, de 25 de fevereiro de 2014, prevista no Convênio ICMS 15, de 4 de abril de 2008, conforme disposto no Anexo Único deste Ato COTEPE/ICMS.

**Art. 2º** Este Ato entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao de sua publicação.

MANUEL DOS ANJOS MARQUES TEIXEIRA

ANEXO ÚNICO

“Anexo II

Leiaute do arquivo do laudo do PAF-ECF em XML

**1. Padrão Técnico do Arquivo XML**

1.1 Codificação

A especificação do documento XML é a recomendada pelo W3C para XML 1.0, disponível em http://www.w3.org/TR/REC-xml e a codificação dos caracteres será em UTF-8, assim todos os documentos XML serão iniciados com a seguinte declaração:

&lt;?xml version="1.0" encoding="UTF-8"?>

1.2 Montagem do Arquivo

O arquivo xml não pode conter:

Zeros não significativos para campos numéricos;

Espaços no início ou no final de campos numéricos e alfanuméricos;

Comentários;

Elementos *annotation* e *documentation*;

Caracteres de formatação, como *linefeed*, *carriage return*, *tab*, caractere de espaço;

*Namespace*.

1.3 Schema

O arquivo de laudo XML enviado deverá passar pela validação pelo Schema do XML (XSD), disponibilizado no endereço https://tributario.sef.sc.gov.br/tax.net/sat.cei.web/xsd/laudo.xsd

1.4 Versionamento do XML e do XSD

A identificação da versão do XML se dará no atributo “Versao”, no elemento “Laudo”, conforme:

&lt;Laudo Versao="1.0">

Para toda mudança de versão do arquivo XML, implica na atualização do seu respectivo Schema XML.

1.5 Assinatura Digital

A assinatura digital deve ser implementada utilizando-se o padrão XML Digital Signature (XMLDSig), com certificado emitido por entidade credenciada pela Infra-estrutura de Chaves Públicas Brasileira, o ICP-Brasil, contendo CNPJ do OTC, Órgão Técnico Credenciado pelo CONFAZ para Homologar PAF-ECF, ou o CPF do responsável pelo PAF-ECF, e seguindo os padrões:

Canonicalization method http://www.w3.org/TR/2001/REC-xml-c14n-20010315;

Signature method http://www.w3.org/2000/09/xmldsig#rsa-sha1;

Transform algorithm Enveloped, http://www.w3.org/2000/09/xmldsig#enveloped-signature;

Digest method algorithm http://www.w3.org/2000/09/xmldsig#sha1.

**2. Leiaute do Arquivo**

2.1 Tabela

Legenda das colunas:

Ele: campo elemento, no qual E corresponde a elemento e A atributo;

Pai: indica o elemento pai;

Tipo:

N – campo numérico;

A – campo alfanumérico;

B – campo booleano;

E – campo enumerador;

Oc: campo ocorrência, sendo:

x indica que há ocorrência fixa;

x-y indica a ocorrência mínima (x) e ocorrência máxima (y);

Tam: campo tamanho, sendo:

x-y, onde x indica o tamanho mínimo e y o tamanho máximo; a existência de um único valor indica que o campo tem tamanho fixo, devendo-se informar a quantidade de caracteres exigidos, preenchendo-se os zeros não significativos; tamanhos separados por vírgula indicam que o campo deve ter um dos tamanhos fixos da lista. O ‘\*’ é utilizado quando há uma lista de opções;

Dec: campo decimal, indica a quantidade máxima de casas decimais do campo. Utiliza o ponto. Exemplo: 2.25;

|  | **Campo** | **Ele** | **Pai** | **Tipo** | **Oco** | **Tam** | **Dec** | **Descrição** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | xml | E |  |  | 1 |  |  | Especificação do documento XML |
| 2 | Laudo | E |  |  | 1 |  |  |  |
| 3 | Versao | A | 2 | A | 1 | 1-10 |  | Versão do leiaute do arquivo XML |
| 4 | Mensagem | E | 2 |  | 1 |  |  |  |
| 5 | Numero | E | 4 | A | 1 | 12 |  | Número do laudo PAF-ECF.<br>Formatos:<br>1. LLLNNNNNNN;<br>2. RNLLLNNNNNNN.<br>Exemplo:<br>1. ABC1234567;<br>2. R1ABC1234567. |
| 6 | EmiteNfe | E | 4 | B | 1 |  |  | Se emite NFe. |
| 7 | Desenvolvedora | E | 4 |  | 1 |  |  | Empresa desenvolvedora requerente |
| 8 | RazaoSocial | E | 7 | A | 1 | 1-4000 |  | Razão social |
| 9 | Cnpj | E | 7 | N | 1 | 14 |  |  |
| 10 | Ie | E | 7 | N | 1 | 1-20 |  | Inscrição Estadual. Se for isento, informar “Isento”. |
| 11 | Endereco | E | 7 |  | 1 |  |  | Endereço da empresa desenvolvedora requerente |
| 12 | Logradouro | E | 11 | A | 1 | 1-4000 |  |  |
| 13 | Numero | E | 11 | A | 1 | 1-25 |  |  |
| 14 | Complemento | E | 11 | A | 0-1 | 1-4000 |  |  |
| 15 | Bairro | E | 11 | A | 1 | 1-4000 |  |  |
| 16 | Municipio | E | 11 | A | 1 | 1-4000 |  |  |
| 17 | Uf | E | 11 | A | 1 | 2 |  | Unidade federativa.<br>Exemplo: SC |
| 18 | Cep | E | 11 | N | 1 | 8 |  | Código de endereçamento postal.<br>Exemplo: 88000000 |
| 19 | Contato | E | 7 |  | 1 |  |  | Contato na empresa desenvolvedora requerente |
| 20 | Nome | E | 19 | A | 1 | 1-4000 |  |  |
| 21 | Cpf | E | 19 | N | 1 | 11 |  |  |
| 22 | Telefone | E | 19 | N | 1 | 15 |  | DDD juntamente com o número de telefone.<br>Exemplo: 4836645504 |
| 23 | Email | E | 19 | A | 1 | 1-4000 |  |  |
| 24 | ResponsavelAcompanhamentoTestes | E | 4 | A | 1 | 1-4000 |  | Nome do responsável pelo acompanhamento dos testes |
| 25 | Otc | E | 4 |  | 1 |  |  | Órgão técnico credenciado |
| 26 | RazaoSocial | E | 25 | A | 1 | 1-4000 |  | Razão social |
| 27 | Cnpj | E | 25 | N | 1 | 14 |  |  |
| 28 | Ie | E | 25 | N | 1 | 1-20 |  | Inscrição Estadual. Se for isento, informar “Isento” |
| 29 | Endereco | E | 25 |  | 1 |  |  | Endereço |
| 30 | Logradouro | E | 29 |  | 1 | 1-4000 |  | Endereço do órgão técnico credenciado |
| 31 | Numero | E | 29 | A | 1 | 1-25 |  |  |
| 32 | Complemento | E | 29 | A | 1 | 0-4000 |  |  |
| 33 | Bairro | E | 29 | A | 1 | 1-4000 |  |  |
| 34 | Municipio | E | 29 | A | 1 | 1-4000 |  |  |
| 35 | Uf | E | 29 | A | 1 | 2 |  | Unidade federativa.<br>Exemplo: SC |
| 36 | Cep | E | 29 | A | 1 | 8 |  |  |
| 37 | PeriodoAnalise | E | 25 |  | 1 |  |  | Período de realização da análise |
| 38 | DataInicio | E | 37 | A | 1 | 10 |  | Data de início.<br>Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31 |
| 39 | DataFim | E | 37 | A | 1 | 10 |  | Data de término.<br>Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31 |
| 40 | VersaoEspecificacaoRequisitos | E | 29 | A | 1 | 1-5 | 2 | Versão da especificação de requisitos.<br>Formato: NN.NN |
| 41 | IdentificacaoPaf | E | 4 |  | 1 |  |  | Identificação do programa aplicativo fiscal (PAF-ECF) |
| 42 | NomeComercial | E | 41 | A | 1 | 1-4000 |  | Nome comercial |
| 43 | Versao | E | 41 | A | 1 | 1-4000 |  | Versão |
| 44 | ArquivoExecutavelPrincipal | E | 41 |  | 1 |  |  | Principal arquivo executável |
| 45 | Nome | E | 44 | A | 1 | 1-4000 |  |  |
| 46 | Md5 | E | 44 | A | 1 | 32 |  |  |
| 47 | ArquivosRelacaoExecutaveis | E | 41 |  | 1 |  |  | Arquivo que contém a relação dos arquivos executáveis que realizam os procedimentos constantes da ER-PAF |
| 48 | Nome | E | 47 | A | 1 | 1-4000 |  |  |
| 49 | Md5 | E | 47 | A | 1 | 32 |  |  |
| 50 | ArquivosExecutaveis | E | 41 |  | 1 |  |  | Relação dos arquivos executáveis que realizam os requisitos estabelecidos na ER-PAF-EC |
| 51 | ArquivoExecutavel | E | 50 |  | 1-40000 |  |  | Arquivo executável |
| 52 | Nome | E | 51 | A | 1 | 1-4000 |  |  |
| 53 | Md5 | E | 51 | A | 1 | 32 |  |  |
| 54 | ArquivosOutros | E | 41 |  | 1 |  |  | Outros arquivos utilizados |
| 55 | ArquivoOutro | E | 54 |  | 0-40000 |  |  |  |
| 56 | Nome | E | 55 | A | 1 | 1-4000 |  |  |
| 57 | Md5 | E | 55 | A | 1 | 32 |  |  |
| 58 | EnvelopeSeguranca | E | 41 |  | 1 |  |  | Identificação do envelope de segurança onde foram lacrados os arquivos fontes e executáveis |
| 59 | Marca | E | 58 | A | 1 | 1-4000 |  |  |
| 60 | Modelo | E | 58 | A | 1 | 1-4000 |  |  |
| 61 | Numero | E | 58 | N | 1 | 1-4000 |  |  |
| 62 | PerfisRequisitos | E | 41 |  | 1 |  |  | Perfis de Requisitos que podem ser configurados para funcionamento do PAF-ECF |
| 63 | PerfilRequisito | E | 62 | A | 1-255 | 1-4000 |  |  |
| 64 | CaracteristicasPaf | E | 4 |  | 1 |  |  | Características do programa aplicativo fiscal |
| 65 | LinguagemProgramacao | E | 64 | E | 1 |  |  | Linguagem de programação |
| 66 | SistemaOperacional | E | 64 | E | 1 |  |  | Sistema operacional |
| 67 | GerenciadorBancoDados | E | 64 | E | 1 |  |  | Gerenciado de banco de dados |
| 68 | TipoDesenvolvimento | E | 64 | E | 1 |  |  | Tipo de desenvolvimento.<br>Opções:<br>1. Comercializável;<br>2. Exclusivo próprio;<br>3. Exclusivo terceirizado. |
| 69 | TipoFuncionamento | E | 64 | E | 1 |  |  | Tipo de funcionamento.<br>Opções:<br>1. Exclusivamente stand alone;<br>2. Em rede;<br>3. Parametrizável |
| 70 | MeioGeracaoArquivoSintegraEfd | E | 64 |  | 1 |  |  | Meio de geração do arquivo SINTEGRA ou EFD (SPED) |
| 71 | Modo | E | 70 | E | 1-3 |  |  | Opções:<br>1. Pelo PAF-ECF;<br>2. Pelo sistema de retaguarda;<br>3. Pelo istema PED ou EFD |
| 72 | IntegracaoPaf | E | 64 | E | 1 |  |  | Integração do programa aplicativo fiscal.<br>Opções:<br>1. Com sistema de gestão ou retaguarda;<br>2. Com sistema PED;<br>3. Ccom ambos;<br>4. Não integrado |
| 73 | FormaImpressao | E | 64 |  | 1 |  |  | Forma de impressão de item em cupom fiscal (concomitância com dispositivo de visualização do registro do item) |
| 74 | Modo | E | 73 | E | 1-255 |  |  | Opções:<br>1. Concomitante;<br>2. Não concomitante, com emissão de DAV;<br>3. Não concomitante, com controle de pré-venda;<br>4. Não concomitante, com controle de conta de cliente;<br>5. DAV - emitido sem possibilidade de impressão;<br>6. DAV - impresso em impressora não fiscal;<br>7. DAV - impresso em ECF |
| 75 | TratamentoInterrupcao | E | 64 |  | 1 |  |  | Tratamento da interrupção durante a emissão de cupom fiscal |
| 76 | Modo | E | 75 | E | 1-255 |  |  | Opções:<br>1. Recuperação de dados;<br>2. Cancelamento automático;<br>3. Bloqueio de funções |
| 77 | AplicacoesEspeciais | E | 64 |  | 1 |  |  | Aplicações especiais |
| 78 | AplicacaoEspecial | E | 77 | E | 1-255 |  |  | Opções ver no item 2.3 |
| 79 | SistemasGestao | E | 4 |  | 1 |  |  | Identificação do sistema de gestão ou retaguarda que executa pelo menos um dos requisitos atribuídos ao PAF-ECF e que, obrigatória e exclusivamente, funciona integrado ao PAF-ECF. |
| 80 | SistemaGestao | E | 79 |  | 0-255 |  |  |  |
| 81 | Nome | E | 80 | A | 1 | 1-4000 |  | Nome do sistema |
| 82 | EmpresaDesenvolvedora | E | 80 |  | 1 |  |  |  |
| 83 | RazaoSocial | E | 82 | A | 1 | 1-4000 |  | Razão social |
| 84 | Cnpj | E | 82 | N | 1 | 14 |  |  |
| 85 | ArquivosExecutaveis | E | 80 |  | 1 |  |  | Arquivos executáveis |
| 86 | ArquivoExecutavel | E | 85 |  | 1-40000 |  |  |  |
| 87 | Nome | E | 86 | A | 1 | 1-4000 |  |  |
| 88 | Md5 | E | 86 | A | 1 | 32 |  |  |
| 89 | RequisitosExecutados | E | 88 |  | 1 |  |  | Requisitos executados |
| 90 | RequisitoExecutado | E | 89 | A | 1-255 | 1-4000 |  |  |
| 91 | SistemasPed | E | 4 |  | 1 |  |  | Identificação dos sistemas de PED (SPED, SINTEGRA, documentos e livros) que funcionam integrados ao PAF-ECF |
| 92 | SistemaPed | E | 91 |  | 0-255 |  |  |  |
| 93 | Nome | E | 92 | A | 1 | 1-4000 |  | Nome do sistema |
| 94 | EmpresaDesenvolvedora | E | 92 |  | 1 |  |  | Empresa desenvolvedora |
| 95 | RazaoSocial | E | 94 | A | 1 | 1-4000 |  | Razão social |
| 96 | Cnpj | E | 94 | N | 1 | 14 |  |  |
| 97 | ArquivosExecutaveis | E | 92 |  | 1 |  |  | Arquivos executáveis |
| 98 | ArquivoExecutavel | E | 97 |  | 1-255 |  |  |  |
| 99 | Nome | E | 98 | A | 1 | 1-4000 |  |  |
| 100 | Md5 | E | 98 | A | 1 | 32 |  |  |
| 101 | Funcao | E | 98 | A | 1 | 1-4000 |  | Função |
| 102 | SistemasPedNfe | E | 4 |  | 1 |  |  | Identificação dos sistemas de PED que geram a NF-e e funcionam integrados ao PAF-ECF |
| 103 | SistemaPedNfe | E | 102 |  | 0-255 |  |  |  |
| 104 | Nome | E | 103 | A | 1 | 1-4000 |  | Nome do sistema |
| 105 | EmpresaDesenvolvedora | E | 103 |  | 1 |  |  | Empresa desenvolvedora |
| 106 | RazaoSocial | E | 105 | A | 1 | 1-4000 |  | Razão social |
| 107 | Cnpj | E | 105 | N | 1 | 14 |  |  |
| 108 | ArquivosExecutaveis | E | 103 |  | 1 |  |  | Arquivos executáveis |
| 109 | ArquivoExecutavel | E | 108 |  | 1-255 |  |  |  |
| 110 | Nome | E | 109 | A | 1 | 1-4000 |  |  |
| 111 | Md5 | E | 109 | A | 1 | 32 |  |  |
| 112 | Funcao | E | 109 | A | 1 | 1-4000 |  | Função |
| 113 | EcfAnaliseFuncional | E | 4 |  | 1 |  |  | Identificação dos equipamentos ECF utilizados para a análise funcional |
| 114 | MarcaModelo | E | 113 |  | 1-255 |  |  |  |
| 115 | Marca | E | 114 | A | 1 | 1-4000 |  |  |
| 116 | Modelo | E | 114 | A | 1 | 1-4000 |  |  |
| 117 | MarcasModelosCompativeis | E | 4 |  | 1 | - | - | Relação de marcas e modelos de equipamentos ECF compatíveis com o PAF-ECF |
| 118 | MarcaModelo | E | 117 | - | 1-255 | - | - |  |
| 119 | Marca | E | 118 | A | 1 | 1-4000 | - |  |
| 120 | Modelo | E | 178 | A | 1 | 1-4000 | - |  |
| 121 | VersaoErPaf | E | 4 | A | 1 | 1-4000 | - | Versão do ER-PAF |
| 122 | RoteiroAnalise | E | 4 | - | 1 | - | - | Informações do roteiro |
| 123 | VersaoRoteiro | E | 122 | A | 1 | 1-4000 | - | Versão do roteiro de análise |
| 124 | Mes | E | 122 | N | 1 | 2 | - | Mês. Exemplo: 12 |
| 125 | Ano | E | 122 | N | 1 | 4 | - | Ano. Exemplo: 2014 |
| 126 | NaoConformidades | E | 4 | - | 1 | - | - | Relatório de não conformidade |
| 127 | NaoConformidade | E | 126 | - | 0-255 | - | - |  |
| 128 | Requisito | E | 127 | A | 1 | 1-4000 | - |  |
| 129 | Item | E | 127 | A | 1 | 1-4000 | - | Item do requisito<br>Exemplo: 2c |
| 130 | Descricao | E | 16 | A | 1 | 1-4000 |  | Descrição do motivo da não conformidade<br>Exemplo: Não conformidade ao item 2c do requisito Y, faz isso ou aquilo |
| 131 | ComentarioOtc | E | 4 | A | 1 | 0-50000 | - | Comentários e observações a critério do Órgão Técnico Credenciado (OTC) |
| 132 | Declaracao | E | 4 | B | 1 |  | - | Se apresentou a declaração de não conformidade para o requisito XXXI.<br>Opções:<br>true - apresentou;<br>false - não apresentou |
| 133 | Emissao | E | 4 | - | 1 | - | - | Local e data de emissão |
| 134 | Data | E | 133 | A | 1 | 10 | - | Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31 |
| 135 | Local | E | 133 | A | 1 | 1-4000 | - | Local de emissão.<br>Formato: cidade, estado.<br>Exemplo: Florianópolis, Santa Catarina |
| 136 | ExecucaoTestes | E | 4 | - | 1 | - | - | Execução dos Testes |
| 137 | Nome | E | 136 | A | 1 | 1-4000 | - |  |
| 138 | Cargo | E | 136 | A | 1 | 1-4000 | - |  |
| 139 | Cpf | E | 136 | N | 1 | 11 | - |  |
| 140 | AprovacaoRelatorio | E | 4 | - | 1 | - | - | Aprovação do relatório |
| 141 | Nome | E | 140 | A | 1 | 1-4000 | - |  |
| 142 | Cargo | E | 140 | A | 1 | 1-4000 | - |  |
| 143 | Cpf | E | 140 | N | 1 | 11 | - |  |

2.2 Exemplo

&lt;?xml version="1.0" encoding="UTF-8"?>1

&lt;Laudo2 Versao="1.0"3>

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

2.3 Opções de Aplicações Especiais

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

15\. Estabelecimento enquadrado no simples nacional (art. 5º do Ato COTEPE da ER-PAF-ECF)
