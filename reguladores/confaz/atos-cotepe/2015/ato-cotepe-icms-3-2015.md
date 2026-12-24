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

<table>
<tr><td></td><td>Campo</td><td>Ele</td><td>Ni</td><td>Pai</td><td>Tipo</td><td>Oco</td><td>Tam</td><td>Dec</td><td>Descrição</td></tr>
<tr><td>1</td><td>xml</td><td>E</td><td>1</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Especificação do documento XML</td></tr>
<tr><td>2</td><td>Laudo</td><td>E</td><td>1</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td></td></tr>
<tr><td>3</td><td>Versao</td><td>A</td><td>1</td><td>2</td><td>A</td><td>1</td><td>10</td><td>2</td><td>Versão do leiaute do arquivo XML</td></tr>
<tr><td>4</td><td>Mensagem</td><td>E</td><td>2</td><td>2</td><td>-</td><td>1</td><td>-</td><td>-</td><td></td></tr>
<tr><td>5</td><td>Numero</td><td>E</td><td>3</td><td>4</td><td>A</td><td>1</td><td>12</td><td>-</td><td>Número do laudo PAF-ECF.<br>Formatos:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1. LLLNNNNNNN;<br>2. RNLLLNNNNNNN.<br>Exemplo:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1. ABC1234567;<br>2. R1ABC1234567.</td></tr>
<tr><td>6</td><td>EmiteNfe</td><td>E</td><td>3</td><td>4</td><td>B</td><td>1</td><td>*</td><td>-</td><td>Se emite NFe.</td></tr>
<tr><td>7</td><td>Desenvolvedora</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Empresa desenvolvedora requerente</td></tr>
<tr><td>8</td><td>RazaoSocial</td><td>E</td><td>4</td><td>7</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Razão social</td></tr>
<tr><td>9</td><td>Cnpj</td><td>E</td><td>4</td><td>7</td><td>N</td><td>1</td><td>14</td><td>-</td><td></td></tr>
<tr><td>10</td><td>Ie</td><td>E</td><td>4</td><td>7</td><td>N</td><td>1</td><td>1-20</td><td>-</td><td>Inscrição Estadual. Se for isento, informar “Isento”.</td></tr>
<tr><td>11</td><td>Endereco</td><td>E</td><td>4</td><td>7</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Endereço da empresa desenvolvedora requerente</td></tr>
<tr><td>12</td><td>Logradouro</td><td>E</td><td>5</td><td>11</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>13</td><td>Numero</td><td>E</td><td>5</td><td>11</td><td>A</td><td>1</td><td>1-25</td><td>-</td><td></td></tr>
<tr><td>14</td><td>Complemento</td><td>E</td><td>5</td><td>11</td><td>A</td><td>0-1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>15</td><td>Bairro</td><td>E</td><td>5</td><td>11</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>16</td><td>Municipio</td><td>E</td><td>5</td><td>11</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>17</td><td>Uf</td><td>E</td><td>5</td><td>11</td><td>A</td><td>1</td><td>2</td><td>-</td><td>Unidade federativa.<br>Exemplo: SC</td></tr>
<tr><td>18</td><td>Cep</td><td>E</td><td>5</td><td>11</td><td>N</td><td>1</td><td>8</td><td>-</td><td>Código de endereçamento postal.<br>Exemplo: 88000000</td></tr>
<tr><td>19</td><td>Contato</td><td>E</td><td>4</td><td>7</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Contato na empresa desenvolvedora requerente</td></tr>
<tr><td>20</td><td>Nome</td><td>E</td><td>5</td><td>19</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>21</td><td>Cpf</td><td>E</td><td>5</td><td>19</td><td>N</td><td>1</td><td>11</td><td>-</td><td></td></tr>
<tr><td>22</td><td>Telefone</td><td>E</td><td>5</td><td>19</td><td>N</td><td>1</td><td>15</td><td>-</td><td>DDD juntamente com o número de telefone.<br>Exemplo: 4836645504</td></tr>
<tr><td>23</td><td>Email</td><td>E</td><td>5</td><td>19</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>24</td><td>ResponsavelAcompanhamentoTestes</td><td>E</td><td>3</td><td>4</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Nome do responsável pelo acompanhamento dos testes</td></tr>
<tr><td>25</td><td>Otc</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Órgão técnico credenciado</td></tr>
<tr><td>26</td><td>RazaoSocial</td><td>E</td><td>4</td><td>25</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Razão social</td></tr>
<tr><td>27</td><td>Cnpj</td><td>E</td><td>4</td><td>25</td><td>N</td><td>1</td><td>14</td><td>-</td><td></td></tr>
<tr><td>28</td><td>Ie</td><td>E</td><td>4</td><td>25</td><td>N</td><td>1</td><td>1-20</td><td>-</td><td>Inscrição Estadual. Se for isento, informar “Isento”</td></tr>
<tr><td>29</td><td>Endereco</td><td>E</td><td>4</td><td>25</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Endereço</td></tr>
<tr><td>30</td><td>Logradouro</td><td>E</td><td>5</td><td>29</td><td>-</td><td>1</td><td>1-4000</td><td>-</td><td>Endereço do órgão técnico credenciado</td></tr>
<tr><td>31</td><td>Numero</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>1-25</td><td>-</td><td></td></tr>
<tr><td>32</td><td>Complemento</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>0-4000</td><td>-</td><td></td></tr>
<tr><td>33</td><td>Bairro</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>34</td><td>Municipio</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>35</td><td>Uf</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>2</td><td>-</td><td>Unidade federativa.<br>Exemplo: SC</td></tr>
<tr><td>36</td><td>Cep</td><td>E</td><td>5</td><td>29</td><td>A</td><td>1</td><td>8</td><td>-</td><td></td></tr>
<tr><td>37</td><td>PeriodoAnalise</td><td>E</td><td>4</td><td>25</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Período de realização da análise</td></tr>
<tr><td>38</td><td>DataInicio</td><td>E</td><td>5</td><td>37</td><td>A</td><td>1</td><td>10</td><td>-</td><td>Data de início.<br>Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31</td></tr>
<tr><td>39</td><td>DataFim</td><td>E</td><td>5</td><td>37</td><td>A</td><td>1</td><td>10</td><td>-</td><td>Data de término.<br>Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31</td></tr>
<tr><td>40</td><td>VersaoEspecificacaoRequisitos</td><td>E</td><td>4</td><td>29</td><td>A</td><td>1</td><td>1-5</td><td>2</td><td>Versão da especificação de requisitos.<br>Formato: NN.NN</td></tr>
<tr><td>41</td><td>IdentificacaoPaf</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação do programa aplicativo fiscal (PAF-ECF)</td></tr>
<tr><td>42</td><td>NomeComercial</td><td>E</td><td>4</td><td>41</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Nome comercial</td></tr>
<tr><td>43</td><td>Versao</td><td>E</td><td>4</td><td>41</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Versão</td></tr>
<tr><td>44</td><td>ArquivoExecutavelPrincipal</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Principal arquivo executável</td></tr>
<tr><td>45</td><td>Nome</td><td>E</td><td>5</td><td>44</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>46</td><td>Md5</td><td>E</td><td>5</td><td>44</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>47</td><td>ArquivosRelacaoExecutaveis</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Arquivo que contém a relação dos arquivos executáveis que realizam os procedimentos constantes da ER-PAF</td></tr>
<tr><td>48</td><td>Nome</td><td>E</td><td>5</td><td>47</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>49</td><td>Md5</td><td>E</td><td>5</td><td>47</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>50</td><td>ArquivosExecutaveis</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Relação dos arquivos executáveis que realizam os requisitos estabelecidos na ER-PAF-EC</td></tr>
<tr><td>51</td><td>ArquivoExecutavel</td><td>E</td><td>5</td><td>50</td><td>-</td><td>1-40000</td><td>-</td><td>-</td><td>Arquivo executável</td></tr>
<tr><td>52</td><td>Nome</td><td>E</td><td>6</td><td>51</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>53</td><td>Md5</td><td>E</td><td>6</td><td>51</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>54</td><td>ArquivosOutros</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Outros arquivos utilizados</td></tr>
<tr><td>55</td><td>ArquivoOutro</td><td>E</td><td>5</td><td>54</td><td>-</td><td>0-40000</td><td>-</td><td>-</td><td></td></tr>
<tr><td>56</td><td>Nome</td><td>E</td><td>6</td><td>55</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>57</td><td>Md5</td><td>E</td><td>6</td><td>55</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>58</td><td>EnvelopeSeguranca</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação do envelope de segurança onde foram lacrados os arquivos fontes e executáveis</td></tr>
<tr><td>59</td><td>Marca</td><td>E</td><td>5</td><td>58</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>60</td><td>Modelo</td><td>E</td><td>5</td><td>58</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>61</td><td>Numero</td><td>E</td><td>5</td><td>58</td><td>N</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>62</td><td>PerfisRequisitos</td><td>E</td><td>4</td><td>41</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Perfis de Requisitos que podem ser configurados para funcionamento do PAF-ECF</td></tr>
<tr><td>63</td><td>PerfilRequisito</td><td>E</td><td>5</td><td>62</td><td>A</td><td>1-255</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>64</td><td>CaracteristicasPaf</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Características do programa aplicativo fiscal</td></tr>
<tr><td>65</td><td>LinguagemProgramacao</td><td>E</td><td>4</td><td>64</td><td>A</td><td>1</td><td>*</td><td>-</td><td>Linguagem de programação.</td></tr>
<tr><td>66</td><td>SistemaOperacional</td><td>E</td><td>4</td><td>64</td><td>A</td><td>1</td><td>*</td><td>-</td><td>Sistema operacional.</td></tr>
<tr><td>67</td><td>GerenciadorBancoDados</td><td>E</td><td>4</td><td>64</td><td>A</td><td>1</td><td>*</td><td>-</td><td>Gerenciado de banco de dados.</td></tr>
<tr><td>68</td><td>TipoDesenvolvimento</td><td>E</td><td>4</td><td>64</td><td>A</td><td>1</td><td>*</td><td>-</td><td>Tipo de desenvolvimento.<br>Opções:<br>1. Comercializável;</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>2. Exclusivo próprio;<br>3. Exclusivo terceirizado.</td></tr>
<tr><td>69</td><td>TipoFuncionamento</td><td>E</td><td>4</td><td>64</td><td>A</td><td>1</td><td>*</td><td>-</td><td>Tipo de funcionamento.<br>Opções:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1. Exclusivamente stand alone;<br>2. Em rede;<br>3. Parametrizável.</td></tr>
<tr><td>70</td><td>MeioGeracaoArquivoSintegraEfd</td><td>E</td><td>4</td><td>64</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Meio de geração do arquivo SINTEGRA ou EFD (SPED)</td></tr>
<tr><td>71</td><td>Modo</td><td>E</td><td>5</td><td>70</td><td>A</td><td>1-3</td><td>*</td><td>-</td><td>Opções:<br>1. Pelo PAF-ECF;<br>2. Pelo sistema de retaguarda;</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>3. Pelo istema PED ou EFD</td></tr>
<tr><td rowspan="2">72</td><td rowspan="2">IntegracaoPaf</td><td rowspan="2">E</td><td rowspan="2">4</td><td rowspan="2">64</td><td rowspan="2">A</td><td rowspan="2">1</td><td rowspan="2">*</td><td rowspan="2">-</td><td>Integração do programa aplicativo fiscal.<br>Opções:</td></tr>
<tr><td></td></tr>
<tr><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td>1. Com sistema de gestão ou retaguarda;<br>2. Com sistema PED;</td></tr>
<tr><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>3. Ccom ambos;<br>4. Não integrado.</td></tr>
<tr><td>73</td><td>FormaImpressao</td><td>E</td><td>4</td><td>64</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Forma de impressão de item em cupom fiscal (concomitância com dispositivo de visualização do registro do item)</td></tr>
<tr><td>74</td><td>Modo</td><td>E</td><td>5</td><td>73</td><td>A</td><td>1-255</td><td>*</td><td>-</td><td>Opções:<br>1. Concomitante;<br>2. Não concomitante, com emissão de DAV;</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>3. Não concomitante, com</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>controle de pré-venda;<br>4. Não concomitante, com controle de conta de cliente;<br>5. DAV - emitido sem</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>possibilidade de impressão;<br>6. DAV - impresso em impressora não fiscal;<br>7. DAV - impresso em ECF.</td></tr>
<tr><td>75</td><td>TratamentoInterrupcao</td><td>E</td><td>4</td><td>64</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Tratamento da interrupção durante a emissão de cupom fiscal</td></tr>
<tr><td>76</td><td>Modo</td><td>E</td><td>5</td><td>75</td><td>A</td><td>1-255</td><td>*</td><td>-</td><td>Opções:<br>1. Recuperação de dados;<br>2. Cancelamento automático;<br>3. Bloqueio de funções.</td></tr>
<tr><td>77</td><td>AplicacoesEspeciais</td><td>E</td><td>4</td><td>64</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Aplicações especiais</td></tr>
<tr><td>78</td><td>AplicacaoEspecial</td><td>E</td><td>5</td><td>77</td><td>A</td><td>1-255</td><td>*</td><td>-</td><td>Opções ver no item 2.3</td></tr>
<tr><td>79</td><td>SistemasGestao</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação do sistema de gestão ou retaguarda que executa pelo menos um dos requisitos atribuídos ao</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>PAF-ECF e que, obrigatória e exclusivamente, funciona integrado ao PAF-ECF.</td></tr>
<tr><td>80</td><td>SistemaGestao</td><td>E</td><td>4</td><td>79</td><td>-</td><td>0-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>81</td><td>Nome</td><td>E</td><td>5</td><td>80</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Nome do sistema</td></tr>
<tr><td>82</td><td>EmpresaDesenvolvedora</td><td>E</td><td>5</td><td>80</td><td>-</td><td>1</td><td>-</td><td>-</td><td></td></tr>
<tr><td>83</td><td>RazaoSocial</td><td>E</td><td>6</td><td>82</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Razão social</td></tr>
<tr><td>84</td><td>Cnpj</td><td>E</td><td>6</td><td>82</td><td>N</td><td>1</td><td>14</td><td>-</td><td></td></tr>
<tr><td>85</td><td>ArquivosExecutaveis</td><td>E</td><td>5</td><td>80</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Arquivos executáveis</td></tr>
<tr><td>86</td><td>ArquivoExecutavel</td><td>E</td><td>6</td><td>85</td><td>-</td><td>1-40000</td><td>-</td><td>-</td><td></td></tr>
<tr><td>87</td><td>Nome</td><td>E</td><td>7</td><td>86</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>88</td><td>Md5</td><td>E</td><td>7</td><td>86</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>89</td><td>RequisitosExecutados</td><td>E</td><td>8</td><td>88</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Requisitos executados</td></tr>
<tr><td>90</td><td>RequisitoExecutado</td><td>E</td><td>9</td><td>89</td><td>A</td><td>1-255</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>91</td><td>SistemasPed</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação dos sistemas de PED (SPED, SINTEGRA, documentos e livros) que funcionam integrados ao PAF-ECF</td></tr>
<tr><td>92</td><td>SistemaPed</td><td>E</td><td>4</td><td>91</td><td>-</td><td>0-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>93</td><td>Nome</td><td>E</td><td>5</td><td>92</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Nome do sistema</td></tr>
<tr><td>94</td><td>EmpresaDesenvolvedora</td><td>E</td><td>5</td><td>92</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Empresa desenvolvedora</td></tr>
<tr><td>95</td><td>RazaoSocial</td><td>E</td><td>6</td><td>94</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Razão social</td></tr>
<tr><td>96</td><td>Cnpj</td><td>E</td><td>6</td><td>94</td><td>N</td><td>1</td><td>14</td><td>-</td><td></td></tr>
<tr><td>97</td><td>ArquivosExecutaveis</td><td>E</td><td>5</td><td>92</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Arquivos executáveis</td></tr>
<tr><td>98</td><td>ArquivoExecutavel</td><td>E</td><td>6</td><td>97</td><td>-</td><td>1-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>99</td><td>Nome</td><td>E</td><td>7</td><td>98</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>100</td><td>Md5</td><td>E</td><td>7</td><td>98</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>101</td><td>Funcao</td><td>E</td><td>7</td><td>98</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Função</td></tr>
<tr><td>102</td><td>SistemasPedNfe</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação dos sistemas de PED que geram a NF-e e funcionam integrados ao PAF-ECF</td></tr>
<tr><td>103</td><td>SistemaPedNfe</td><td>E</td><td>4</td><td>102</td><td>-</td><td>0-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>104</td><td>Nome</td><td>E</td><td>5</td><td>103</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Nome do sistema</td></tr>
<tr><td>105</td><td>EmpresaDesenvolvedora</td><td>E</td><td>5</td><td>103</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Empresa desenvolvedora</td></tr>
<tr><td>106</td><td>RazaoSocial</td><td>E</td><td>6</td><td>105</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Razão social</td></tr>
<tr><td>107</td><td>Cnpj</td><td>E</td><td>6</td><td>105</td><td>N</td><td>1</td><td>14</td><td>-</td><td></td></tr>
<tr><td>108</td><td>ArquivosExecutaveis</td><td>E</td><td>5</td><td>103</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Arquivos executáveis</td></tr>
<tr><td>109</td><td>ArquivoExecutavel</td><td>E</td><td>6</td><td>108</td><td>-</td><td>1-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>110</td><td>Nome</td><td>E</td><td>7</td><td>109</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>111</td><td>Md5</td><td>E</td><td>7</td><td>109</td><td>A</td><td>1</td><td>32</td><td>-</td><td></td></tr>
<tr><td>112</td><td>Funcao</td><td>E</td><td>7</td><td>109</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Função</td></tr>
<tr><td>113</td><td>EcfAnaliseFuncional</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Identificação dos equipamentos ECF utilizados para a análise funcional</td></tr>
<tr><td>114</td><td>MarcaModelo</td><td>E</td><td>4</td><td>113</td><td>-</td><td>1-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>115</td><td>Marca</td><td>E</td><td>5</td><td>114</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>116</td><td>Modelo</td><td>E</td><td>5</td><td>114</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>117</td><td>MarcasModelosCompativeis</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Relação de marcas e modelos de equipamentos ECF compatíveis com o PAF-ECF</td></tr>
<tr><td>118</td><td>MarcaModelo</td><td>E</td><td>4</td><td>117</td><td>-</td><td>1-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>119</td><td>Marca</td><td>E</td><td>5</td><td>118</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>120</td><td>Modelo</td><td>E</td><td>5</td><td>178</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>121</td><td>VersaoErPaf</td><td>E</td><td>3</td><td>4</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Versão do ER-PAF</td></tr>
<tr><td>122</td><td>RoteiroAnalise</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Informações do roteiro</td></tr>
<tr><td>123</td><td>VersaoRoteiro</td><td>E</td><td>4</td><td>122</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Versão do roteiro de análise</td></tr>
<tr><td>124</td><td>Mes</td><td>E</td><td>4</td><td>122</td><td>N</td><td>1</td><td>2</td><td>-</td><td>Mês. Exemplo: 12</td></tr>
<tr><td>125</td><td>Ano</td><td>E</td><td>4</td><td>122</td><td>N</td><td>1</td><td>4</td><td>-</td><td>Ano. Exemplo: 2014</td></tr>
<tr><td>126</td><td>NaoConformidades</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Relatório de não conformidade</td></tr>
<tr><td>127</td><td>NaoConformidade</td><td>E</td><td>4</td><td>126</td><td>-</td><td>0-255</td><td>-</td><td>-</td><td></td></tr>
<tr><td>128</td><td>Requisito</td><td>E</td><td>5</td><td>127</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>129</td><td>Item</td><td>E</td><td>5</td><td>127</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Item do requisito<br>Exemplo: 2c</td></tr>
<tr><td>130</td><td>Descricao</td><td>E</td><td>5</td><td>16</td><td>A</td><td>1</td><td>1-4000</td><td></td><td>Descrição do motivo da não conformidade<br>Exemplo: Não</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>conformidade ao item 2c do requisito Y, faz isso ou aquilo</td></tr>
<tr><td>131</td><td>ComentarioOtc</td><td>E</td><td>3</td><td>4</td><td>A</td><td>1</td><td>0-50000</td><td>-</td><td>Comentários e observações a critério do Órgão Técnico Credenciado (OTC)</td></tr>
<tr><td>132</td><td>Declaracao</td><td>E</td><td></td><td>4</td><td>B</td><td>1</td><td>*</td><td>-</td><td>Se apresentou a declaração de não conformidade para o requisito XXXI.<br>Opções:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>true - apresentou;<br>false - não apresentou.</td></tr>
<tr><td>133</td><td>Emissao</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Local e data de emissão</td></tr>
<tr><td>134</td><td>Data</td><td>E</td><td>4</td><td>133</td><td>A</td><td>1</td><td>10</td><td>-</td><td>Formato: NNNN-NN-NN, sendo AAAA-MM-DD.<br>Exemplo: 2014-12-31</td></tr>
<tr><td>135</td><td>Local</td><td>E</td><td>4</td><td>133</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td>Local de emissão.<br>Formato: cidade, estado.<br>Exemplo: Florianópolis, Santa Catarina</td></tr>
<tr><td>136</td><td>ExecucaoTestes</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Execução dos Testes</td></tr>
<tr><td>137</td><td>Nome</td><td>E</td><td>4</td><td>136</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>138</td><td>Cargo</td><td>E</td><td>4</td><td>136</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>139</td><td>Cpf</td><td>E</td><td>4</td><td>136</td><td>N</td><td>1</td><td>11</td><td>-</td><td></td></tr>
<tr><td>140</td><td>AprovacaoRelatorio</td><td>E</td><td>3</td><td>4</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Aprovação do relatório</td></tr>
<tr><td>141</td><td>Nome</td><td>E</td><td>4</td><td>140</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>142</td><td>Cargo</td><td>E</td><td>4</td><td>140</td><td>A</td><td>1</td><td>1-4000</td><td>-</td><td></td></tr>
<tr><td>143</td><td>Cpf</td><td>E</td><td>4</td><td>140</td><td>N</td><td>1</td><td>11</td><td>-</td><td></td></tr>
</table>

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
