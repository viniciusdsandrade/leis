---
titulo: "Ato COTEPE/ICMS nº 30, de 16 de junho de 2005"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "30"
data: 2005-06-16
ementa: "Registro nº 024. Revisão do ECF da marca ELGIN, tipo ECF-MR, modelo ECF-MR 10000S, aprovado pelo Ato COTEPE/ICMS 63/99 que aprovou o Parecer 58/99, de 21.05.99 , para aprovação da versão V:6.2 de Software Básico."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2005/ac030_05"
sha256_html_fonte: "7d5a827eba3554f7a1da6ff8d27d1234379c0adf5133df89d282385e24408a3d"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 30, de 16 de junho de 2005

**ATO COTEPE/ICMS Nº 30/05, DE 16 DE JUNHO DE 2005**

(DOU de 07.07.05)

**Registro nº 024. Revisão do ECF da marca ELGIN, tipo ECF-MR, modelo ECF-MR 10000S, aprovado pelo Ato COTEPE/ICMS 63/99 que aprovou o Parecer 58/99, de 21.05.99 , para aprovação da versão V:6.2 de *Software* Básico.**

**O Secretário Executivo da COTEPE/ICMS, no uso de suas atribuições, torna público que a Comissão Técnica Permanente do ICMS (COTEPE/ICMS)** , na 121ª reunião realizada no dia 14 a 16/06/05, com base na cláusula quarta do Convênio ICMS 16/03 , de 04 de abril de 2003, e observado o Certificado de Conformidade de Hardware à Legislação TECPAR nº 10221066, revisão 00 do TECPAR CERT, decidiu revisar o equipamento Emissor de Cupom Fiscal (ECF) com as seguintes características:

1\. IDENTIFICAÇÃO DO FABRICANTE:

| 1.1. Razão Social | 1.2. CNPJ |
| --- | --- |
| ELGIN INDUSTRIAL DA AMAZÔNIA LTDA | 14.200.166/0001-66 |

2\. IDENTIFICAÇÃO DO EQUIPAMENTO

<table>
<tr><td colspan="3">EQUIPAMENTO</td><td colspan="3"><em>SOFTWARE</em> BÁSICO</td></tr>
<tr><td>MARCA</td><td>TIPO</td><td>MODELO</td><td>VERSÃO</td><td>CHECKSUM</td><td>MEMÓRIA</td></tr>
<tr><td>ELGIN</td><td>ECF-MR</td><td>ECF-MR 10000S</td><td>V: 6.2</td><td>468D hex</td><td>27C2001 ou equivalente</td></tr>
</table>

3\. CARACTERISTICA DO EQUIPAMENTO CONFERIDA PELO *SOFTWARE* :

| ITEM | CARACTERISTICAS | SITUAÇÃO |
| --- | --- | --- |
| 3.1. | Símbolo de acumulação no Totalizador Geral, impresso a direita do valor do item; | @ |
| 3.2. | Modo de Treinamento; | Não |
| 3.3. | Capacidade de item na Memória de Trabalho; | 10.000 |
| 3.4. | Transmissão de dados referentes ao movimento do dia, para computador externo, antes da impressão da Redução Z (Convênio ICMS 57/95); | Obrigatório, por parametrização |
| 3.5. | Registro de item com três casas decimais para o valor unitário | Sim |
| 3.6. | Comprovante Não Fiscal para registro de operação de pagamento com cartão; | Sim |
| 3.7. | Identifica o consumidor por meio de CNPJ ou CPF, entre o cabeçalho e a denominação do documento; | Sim |

3.8. PARÂMETROS PROGRAMÁVEIS:

| ENDEREÇO | PRIMEIRO CARACTERE | SEGUNDO CARACTERE | TERCEIRO CARACTERE | FUNÇÃO | STATUS |
| --- | --- | --- | --- | --- | --- |
| 28 | 0 = não<br>1= sim |  |  | Emissão de contra vale | A critério da unidade federada |
| 28 |  | 0 = não<br>1 = sim |  | geração de arquivo em meio magnético | A critério da unidade federada |
| 28 |  |  | 0 ou 1 = fechado<br>2 = aberto | Preço unitário via teclado | A critério da unidade federada |

3.9. OPERAÇÃO DE CANCELAMENTO, ACRÉSCIMO E DESCONTO:

<table>
<tr><td colspan="6">CANCELAMENTO</td><td colspan="4">ACRÉSCIMO</td><td colspan="4">DESCONTO</td></tr>
<tr><td colspan="2">Item</td><td colspan="2">Cupom Emitido</td><td colspan="2">Cupom em Emissão</td><td colspan="2">Item</td><td colspan="2">Subtotal</td><td colspan="2">Item</td><td colspan="2">Subtotal</td></tr>
<tr><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td><td>ICMS</td><td>ISSQN</td></tr>
<tr><td>Sim</td><td>Não</td><td>Não</td><td>Não</td><td>Sim</td><td>Não</td><td>Sim</td><td>Não</td><td>Sim</td><td>Não</td><td>Sim</td><td>Não</td><td>Sim</td><td>Não</td></tr>
<tr><td colspan="2">Observação:</td><td colspan="12">1. desconto e acréscimo em item, somente em percentual ;<br>2. desconto e acréscimo em subtotal, somente se o Cupom Fiscal não contiver item vinculado a ISSQN;</td></tr>
</table>

3.10. TOTALIZADOR:

| QTDE | TOTALIZADOR | IDENTIFICAÇÃO |
| --- | --- | --- |
| 1 | Totalizador Geral | GT ATUAL |
| 1 | Venda Bruta | VD BRUTA |
| 1 | Cancelamento | CANCELAMENTO |
| 1 | Desconto | DESCONTO |
| 1 | De ISSQN | TOTAL DE ISSQN |
| 1 | Venda Líquida | VDA LIQUIDA R$ |
| 1 | Acréscimo | ACRESCIMO |
| 8 | Tributados pelo ICMS | Tn *nn,nn* %, onde *nn,nn* representa a carga tributária efetiva |
| 1 | Tributado pelo ISSQN | S *nn,nn* %, onde *nn,nn* representa a carga tributária efetiva |
| 1 | Isento de ICMS | I |
| 1 | Substituição Tributária ICMS | F |
| 1 | Não Tributado ICMS | N |

3.11. CONTADOR:

| CONTADOR | IDENTIFICAÇÃO |
| --- | --- |
| Redução Z | “CRZ” e “Contador de Reduções (CRZ)” na Leitura da Memória Fiscal, ou “(CRZ) Contador de Reduções Z”, na Leitura X e na Redução Z. |
| Cancelamento de Cupom Fiscal | “(CFC) Cont. de Cup. Fiscal Canc.:”, na Leitura X e Reduçao Z |
| Geral de Comprovante Não Fiscal não vinculado | “GNF” ou "(GNF) Cont. Geral de Comp. Não Fiscal” na Leitura X, Redução Z e “GNF” na Leitura da Memória Fiscal |
| Reinício de Operação | “CRO” e “Contador de Reinício de Operação(CRO)”, na Leitura da Memória Fiscal, ou “(CRO) Contador de Reinício”, na Leitura X e na Redução Z |
| Leitura X | “(CLX) Contador de Leitura X”, na Leitura X e na Redução Z |
| Ordem de Operação | COO |
| Contador de Crédito ou Débito | “(CCD) Cont. de Crédito/Débito”, na Leitura X e na Redução Z |

4\. CARACTERISTICAS DO EQUIPAMENTO CONFERIDAS PELO *HARDWARE* :

<table>
<tr><td colspan="5">LACRAÇÃO</td></tr>
<tr><td>Quantidade: 03</td><td colspan="4">Local: um na parte frontal, a cerca de 8,5cm da face direita, um no centro da lateral direita e outro no centro da lateral esquerda</td></tr>
<tr><td colspan="5">PLAQUETA DE IDENTIFICAÇÃO</td></tr>
<tr><td colspan="2">Material: metálica</td><td>Fixação: rebitada</td><td colspan="2">Local: parte posterior</td></tr>
<tr><td colspan="5">MECANISMO IMPRESSOR</td></tr>
<tr><td colspan="2">Marca: CITIZEN</td><td>Modelo: DP-614 ou DP-430</td><td>Impressão: impacto</td><td>Colunas: 40</td></tr>
<tr><td colspan="5">SENSOR DE PAPEL: Óptico eletrônico de fim de papel</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
</table>

4.1. PORTAS:

| LOCAL | IDENTIFICAÇÃO | TIPO | FUNÇÃO |
| --- | --- | --- | --- |
| Externa |  | DB9 (RS485) fêmea | Interligar outro ECF dos modelos ECF-MR 10000S, ECF-MR 12000S ou ECF-MR 10000S1 |
| Externa |  | DB9 (RS232) macho | Operação TEF, computador ou *scanner* |
| Externa |  | DB9 (RS232) macho | Operação TEF, computador ou *scanner* |
| Externa |  | DB9 (RS232) macho | Comunicação com balança |
| Interna | ST1 | Barra de pinos 1x5 | Fonte de alimentação |
| Interna | ST13<br>ST15 | Barra de pinos 1x14<br>Barra de pinos 1x12 | *Display* da torre |
| Interna | ST14<br>ST12 | Barra de pinos 1x12<br>Barra de pinos 1x14 | *Display* do operador |
| Interna | ST23 | Barra de Pinos 1x6 | Chave de controle |
| Interna | ST20<br>ST21 | Barra de Pinos 1x8<br>Barra de pinos 1x8 | Teclado |
| Interna | ST7 | Barra de Pinos 2x17 | Memória Fiscal |
| Interna | ST16 | Barra de pinos 2x8 | *Display* de LCD, não instalado e não utilizado |
| Interna | ST10<br>ST11 | Barra de pinos 1x8<br>Barra de pinos 1x16 | Mecanismo impressor |
| Interna | ST8 | Barra de pinos 1x4 | Sensor de fim de papel |
| Interna | ST9 | Barra de pinos 1x2 | Rebobinador |
| Interna | ST17 | Barra de pinos 1x4 | Sensor de pouco papel, não utilizado |
| Interna | ST18 | Barra de pinos 1x3 | Gaveta |
| Interna | ST19 | Barra de pinos 1x4 | Não utilizado |
| Interna | ST4 | Barra de pinos 2x5 | Interface de expansão de comunicação |

4.2. MEMÓRIA FISCAL:

<table>
<tr><td>TIPO</td><td>IDENTIFICAÇÃO</td><td>CAPACIDADE</td><td>RECEPTÁCULO ADICIONAL</td></tr>
<tr><td>EPROM</td><td>27C2001 ou equivalente</td><td>256Kb</td><td>Um</td></tr>
<tr><td>Observação:</td><td colspan="3">1. permite a gravação de, no mínimo, 1.825 Reduções Z;</td></tr>
</table>

5\. PROCEDIMENTOS PARA EMISSÃO DE LEITURAS:

5.1. Leitura X diretamente no ECF:

5.1.1. colocar a chave de controle na posição X;

5.1.2. pressionar a tecla DINHEIRO;

5.2. Leitura da Memória Fiscal:

5.2.1. diretamente no ECF:

5.2.1.1. leitura geral: colocar a chave de controle na posição Z e pressionar a tecla GVTA;

5.2.1.2. por intervalo de datas:

5.2.1.2.1. colocar a chave de controle na posição Z;

5.2.1.2.2. digitar a data inicial no formato *ddmmaa* e pressionar a tecla X/HORA;

5.2.1.2.3. digitar a data final no formato *ddmmaa* e pressionar a tecla X/HORA;

5.2.1.3. por intervalo de Redução Z:

5.2.1.3.1. colocar a chave de controle na posição Z;

5.2.1.3.2. digitar o número da redução inicial no formato *nnnn* e pressionar a tecla GVTA;

5.2.1.3.3. digitar o número da redução final no formato *nnnn* e pressionar a tecla GVTA;

5.2.2. para meio magnético:

5.2.2.1. a partir do diretório onde conste o *software* de comunicação “Lerfisc.exe”, execute-o e selecione o ícone RECEBER;

5.2.2.2. na janela RECEBER indicar:

5.2.2.2.1. nome do arquivo a ser gerado;

5.2.2.2.2. diretório e *drive* a ser gravado;

5.2.2.2.3. no campo CR, número de ordem seqüencial do equipamento;

5.2.2.2.4. porta de comunicação;

5.2.2.3. escolher a opção OK para iniciar a leitura;

5.2.2.4. concluída a leitura, escolher a opção OK que salvará o arquivo conforme configuração, apresentando-o em seguida na tela;

5.3. relatório de programação ou de parâmetros:

5.3.1. PLU:

3.3.1.1. geral:

5.3.1.1.1. colocar a chave de controle na posição P;

5.3.1.1.2. digitar 1110 e pressionar a tecla SUBTOTAL;

5.3.1.1.3. para interromper a impressão pressione a tecla LIMPA por mais de três segundos e solte-a;

5.3.1.2. por intervalo de PLU:

5.3.1.2.1. colocar a chave de controle na posição P;

5.3.1.2.2. digitar número da PLU inicial e pressionar a tecla PLU;

5.3.1.2.3. digitar número da PLU final e pressionar a tecla CHEQUE;

5.3.2. situação tributária:

5.3.2.1. colocar a chave de controle na posição P;

5.3.2.2. digitar 1111 e pressionar a tecla SUBTOTAL;

5.3.3. parâmetros:

5.3.3.1. colocar a chave de controle na posição P;

5.3.3.2. digitar 1112 e pressionar a tecla SUBTOTAL;

5.3.4. operadores:

5.3.4.1. colocar a chave de controle na posição X;

5.3.4.2. pressionar a tecla PGTO

5.4.no parâmetro 28 (indicado no item 3.8 desta Leitura):

5.4.1.o primeiro dígito (da esquerda para a direita) com valor “0”, indica finalizadora CRED 3 desabilitada para emitir contra-vale; com valor “1”, indica finalizadora CRED 3 habilitada para emitir contra-vale;

5.4.2.o segundo dígito (da esquerda para a direita) com valor “0”, indica modo de operação sem a obrigatoriedade de geração de arquivo eletrônico em atendimento ao Convênio ICMS 57/95; com valor em “1”, modo de operação com a geração obrigatória do referido arquivo eletrônico, só permitindo emitir Redução Z após a geração e transmissão deste arquivo para computador que possua o programa de recepção “ **OPTICASH.EXE** ” (disponibilizado pelo fabricante), bloqueando o ECF para novos registros de vendas de itens até a abertura para operações de novo dia;

5.4.3.o programa “ **OPTICASH.EXE”** possibilita apenas uma captura dos dados se efetuada no tipo “Relatórios”, e opção “Z”;

5.4.4.o terceiro dígito (da esquerda para a direita) com valor “0 ou 1”, indica que os registros de vendas são efetuados apenas para os itens com códigos e preços dos itens cadastrados no ECF; com valor “2”, possibilita a venda de itens com códigos e preços programados no ECF, permitindo, entretanto, no momento do registro, inserir novos preços para os itens.

6\. LEGISLAÇÃO ATENDIDA:

| LEGISLAÇÃO | ÚLTIMA ALTERAÇÃO | SITUAÇÃO |
| --- | --- | --- |
| Convênio ICMS 156/94, de 07.12.94 | Convênio ICMS 65/98, de 19.06.98 | Atende, observadas as prerrogativas da cláusula quadragésima sétima do Convênio ICMS 156/94 |
| Convênio ECF 01/98, de 18.02.98 | Convênio ECF 06/99, de 10.12.99 | Atende |

7\. DISPOSIÇÃO GERAL:

7.1. a Memória Fiscal deve ser iniciada antes da saída do equipamento do fabricante;

7.2. a revisão de homologação foi solicitada pelo fabricante conforme Protocolo COTEPE/ICMS nº 009/05, de 12 de maio de 2005 ;

7.3. o fabricante deverá promover a atualização do parque instalado com versão, V:4.2, para a versão homologada neste ato, na primeira intervenção técnica que ocorrer no equipamento ou até 31.12.05, o que ocorrer primeiro;

7.4.a partir da publicação deste ato, somente poderá ser autorizado equipamento com a versão de *Software* Básico homologada neste ato;

7.5. na primeira intervenção técnica nos equipamentos autorizados para uso fiscal pelas unidades federadas deverá ser adotada a forma de lacração prevista neste ato;

7.6. este ato poderá ser revogado nos termos do Convênio ICMS 16/03.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
