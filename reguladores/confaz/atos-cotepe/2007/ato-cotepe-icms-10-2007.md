---
titulo: "Ato COTEPE/ICMS nº 10, de 28 de junho de 2007"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "10"
data: 2007-06-28
ementa: "Estabelece o Protocolo de Comunicação e a Especificação de Comandos do equipamento Emissor de Cupom Fiscal (EsC-ECF)."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 03.07.07"
data_publicacao: "2007-07-03"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2007/ac010_07"
sha256_html_fonte: "181a9fc8bb3f083774a7acaa0e304911da766422682e3fde2bced71598745383"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 10, de 28 de junho de 2007

ATO COTEPE/ICMS Nº 10, DE 28 DE JUNHO DE 2007

· Publicado no DOU de 03.07.07

Estabelece o Protocolo de Comunicação e a Especificação de Comandos do equipamento Emissor de Cupom Fiscal (EsC-ECF).

O Secretário-Executivo do Conselho Nacional de Política Fazendária - CONFAZ, no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão , na sua 129ª reunião ordinária, realizada nos dias 18 a 20 de junho de 2007, em Brasília, DF, aprovou o Protocolo de Comunicação e a Especificação de Comandos do equipamento Emissor de Cupom Fiscal (EsC-ECF).

**Art. 1º** Fica aprovado o Anexo Único deste ato contendo o Protocolo de Comunicação e a Especificação de Comandos do equipamento Emissor de Cupom Fiscal (EsC-ECF) que descreve as camadas do protocolo de comunicação com o computador externo, bem como os comandos e respostas da comunicação remota realizada por meio de modem interno, conforme previsto no Convênio ICMS 85/01 , de 28 de setembro de 2001.

**Art. 2º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União.

MANUEL DOS ANJOS MARQUES TEIXEIRA

ANEXO ÚNICO

PROTOCOLO DE COMUNICAÇÃO E ESPECIFICAÇÃO DE COMANDOS DO EQUIPAMENTO EMISSOR DE CUPOM FISCAL – “EsC-ECF”

Versão 01.00

REVISÕES

| Versão | Data | Observações |
| --- | --- | --- |
| 01.00.E | 29-Maio-2007 | Versão inicial |

Protocolo de Comunicação

Parâmetros

No caso da interface de comunicação ser RS232 a sugestão é:

Velocidade: 38400 57600 ou 115200 bps.

Bits de Dados: 8

Paridade: Sem paridade  
Bits de Parada: 1  
Controle e Fluxo: Nenhum

Cabo RS-232

No caso da interface de comunicação ser RS232 e o conector DB9 a configuração do cabo deve obedecer a seguinte pinagem:

3 - Tx ------------------//----------------Rs - 2

(PC) 2 - Rs ------------------//----------------Tx - 3 (ECF)

5 - GND ---------------//----------------GND - 5

------- à RTS -7

|

------- à CTS - 8

------- à DTR - 4

|

------- à DSR - 6

Onde:

Rs – Recepção

Tx – Transmissão

GND – Terra

Composição dos Pacotes

A comunicação entre o ECF e o aplicativo ocorre mediante a troca de pacotes, ou seja, blocos de bytes, pela porta de comunicação.

Cada pacote é iniciado sempre por um caractere de controle que permitirá ao receptor identificar a natureza da requisição ou o tipo de informação nele contida, podendo ser seguido, ou não, de campos de dados.

Caracteres de Controle

A tabela a seguir apresenta os caracteres de controle utilizados no protocolo acompanhados dos respectivos significados:

| Código | Hexa | Decimal | Significado | Utilização |
| --- | --- | --- | --- | --- |
| SOH | 0x01 | 1 | Start Of Heading | Envio de Comando<br>Resultado de Comando |
| ENQ | 0x05 | 5 | ENQuiry | Solicitação de Status |
| ACK | 0x06 | 6 | ACKnowledge | Aceite de Comando Enviado |
| WAK | 0x11 | 17 | Wait for AcKnowledge | ECF Ocupado |
| NAK | 0x15 | 21 | Negative AcKnowledge | Erro de Protocolo |
| SYN | 0x16 | 22 | SYNchronous Idle | Solicitação de Sincronismo<br>Resposta de Sincronismo |

Campos de Dados

O Caractere de Controle de cada Pacote pode ou não ser seguido de Campos de Dados. Nesses campos estarão representados os dados necessários à execução da requisição implícita no Pacote.

A seguir estão descritos os diversos Campos de Dados utilizados:

SEQ - Seqüência do Pacote de Comando

O campo *Seqüência do Pacote de Comando* possui o tamanho de um byte e seu conteúdo é binário contendo valores no intervalo de 0 (0x00) a 255 (0xFF).

O campo seqüência deverá ser incrementado pelo aplicativo a cada pacote de comando enviado.

O ECF rebaterá seu conteúdo quando do envio do resultado ou de um erro na execução do comando.

SPR - Seqüência do Pacote de Resposta

O campo *Seqüência do Pacote de Resposta* possui o tamanho de um byte e seu conteúdo é binário contendo valores no intervalo de 0 (0x00) a 255 (0xFF).

Esse campo será enviado no Pacote de Solicitação d e Status e deverá ser iniciado com 0 (zero) após o envio de cada comando. Caso a resposta ao comando possua mais de um pacote, esse campo deverá ser incrementado de uma unidade a cada solicitação de um novo pacote de resposta.

Caso a resposta possua mais de 255 pacotes o número do pacote retorna a 0, continuando a incrementação enviando os demais pacotes na seqüência.

CMD - Código do Comando

O campo *Código do Comando* possui o tamanho de um byte e seu conteúdo é binário representando um código de comando válido (1 -255).

Esse campo deverá conter o código de comando a ser executado pelo ECF.

EXT – Extensão de Comando

O campo *Extensão de Comando* possui o tamanho de um byte e seu conteúdo é binário representando um código de comando válido.

Esse campo representa a extensão do código de comando a ser executado pelo ECF quando o campo **CMD** contiver o valor 0xFF, para todos os outros valores de **CMD** esse campo deverá conter 0x00.

TBC - Tamanho do Buffer de Comando

O campo *Tamanho do Buffer de Comando* possui o tamanho de dois bytes e seu conteúdo é binário no formato INTEL (Byte Low / Byte High).

Esse campo deverá conter o tamanho em bytes do campo Buffer existente no Pacote de Comando.

BCD - Buffer de Comando

O campo *Buffer de Comando* possui tamanho variável de 0 até 1024 bytes e seu conteúdo é ASCII.

Esse campo deverá conter os parâmetros necessários à execução do comando.

TBR - Tamanho do Buffer de Resposta

O campo *Tamanho do Buffer de Resposta* possui o tamanho de dois bytes e seu conteúdo é binário no formato INTEL (Byte Low / Byte High).

Esse campo conterá o tamanho em bytes do campo *Buffer de Resposta* existente no pacote de Resultado de Comando.

BRS - Buffer de Resposta

O campo *Buffer de Resposta* possui tamanho variável de até 4096 bytes e seu conteúdo é ASCII.

Esse campo conterá os dados solicitados ao ECF quando houver Resultado de Comando.

CHK - Checksum

O campo *Checksum* possui o tamanho de um byte e seu conteúdo é binário.

O conteúdo desse campo deverá ser calculado através da soma, sem sinal módulo 256, de todos os bytes do pacote de comando ou de resposta, excetuando-se o caractere de controle inicial (SOH).

Na recepção de um pacote de Resultado de Comando esse campo deverá ser conferido pelo aplicativo para verificar se a transmissão do pacote terminou isenta de problemas.

Esse campo contém o código do erro retornado em um pacote de Resultado de Comando com Erro.

CAT – Categoria do Retorno

O campo *Categoria* possui o tamanho de um byte e seu conteúdo é binário.

Esse campo contém o Código da Categoria de Ocorrências retornado em um pacote de Resultado de Comando.

RET - Retorno

O campo *Retorno* possui o tamanho de 4 (quatro) bytes e seu conteúdo é binário.

Esse campo contém o Código do Retorno devolvido em um pacote de Resultado de Comando dependente do Código da Categoria de Ocorrências

Especificação dos Pacotes

Solicitação de Sincronismo

Solicita ao ECF a transmissão do último SEQ enviado pelo aplicativo e processado pelo ECF, com ou sem erro.

Formato:

SYN

Resposta de sincronismo

Envia ao aplicativo o último SEQ recebido e processado pelo ECF, com ou sem erro.

Formato:

| SYN | SEQ |
| --- | --- |

Solicitação de Status

Solicita ao ECF o estado da execução do último comando enviado.

Formato:

| ENQ | SPR |
| --- | --- |

Comando

Envia ao ECF um comando para a execução de uma função ou de uma leitura de dados.

Formato:

| SOH | SE | CMD | EXT | TBC | BCD | CHK |
| --- | --- | --- | --- | --- | --- | --- |

Aceite de Comando Enviado

Informa ao aplicativo que o pacote de comando foi aceito pelo ECF.

Formato:

ACK

Erro de Protocolo

Informa ao aplicativo que o pacote de comando foi recebido pelo ECF e não será executado em função de um erro de protocolo.

Formato:

| NAK | CAT | RET |
| --- | --- | --- |

ECF Ocupado

Informa ao aplicativo que o ECF encontra-se ocupado executando algum comando.

Importante: A implementação desse recurso é obrigatória e o ECF deverá ser capaz de monitorar a porta de comunicação durante a execução de um comando ou rotina interna.

Formato:

| WAK | CAT | RET |
| --- | --- | --- |

Resultado de Comando

Retorna ao aplicativo o status da execução do último comando aceito pelo ECF.

Formato:

| SOH | SEQ | CMD | EXT | CAT | RET | TBR | BRS | CHK |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Fluxos de Comunicação

Sincronismo

<table>
<tr><td colspan="6">APLICATIVO</td><td></td><td colspan="6">ECF</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo envia o Pacote de Solicitação de Sincronismo</td><td rowspan="2">è</td><td colspan="6"></td></tr>
<tr><td colspan="6">SYN</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">De acordo com o estado do ECF, podem ocorrer as seguintes situações:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 1<br>O ECF responde com um pacote Resposta de sincronismo sinalizando que está em repouso, ou seja, não está executando nenhum comando ou rotina interna, informando o seqüencial do último comando recebido.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">SYN SEQ</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo deverá prosseguir com o Fluxo de Solicitação de Status.</td><td></td><td colspan="6"></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 2<br>O ECF responde com um pacote de ECF ocupado sinalizando que está executando algum comando ou rotina interna.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">WAK CAT RET</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo deverá aguardar 500ms e executar novamente o Fluxo de Sincronismo.</td><td></td><td colspan="6"></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">Situação 3<br>O aplicativo não recebe resposta em função do ECF estar desligado ou a conexão serial estar interrompida.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo identifica a ocorrência de timeout após aguardar 200ms e deve executar novamente o fluxo (o ECF poderá estar desligado).</td><td></td><td colspan="6"></td></tr>
</table>

Envio de Comandos

<table>
<tr><td colspan="6">APLICATIVO</td><td></td><td colspan="6">ECF</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo envia o Pacote de Comando</td><td rowspan="2">è</td><td colspan="6"></td></tr>
<tr><td colspan="6">SOH SEQ CMD EXT TBC BCD CHK</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">De acordo com o estado do ECF, podem ocorrer as seguintes situações:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 1<br>O ECF responde com um pacote de Aceite de Comando Enviado.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">ACK</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 2<br>O ECF responde com um pacote de Erro de Protocolo.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">NAK CAT RET</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 3<br>O ECF responde com um pacote de ECF ocupado sinalizando que está executando algum comando ou rotina interna.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">WAK CAT RET</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo deverá aguardar 500ms e executar novamente o Fluxo de Solicitação de Status.</td><td></td><td colspan="6"></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">Situação 4<br>O aplicativo não recebe resposta em função do ECF estar desligado ou a conexão serial estar interrompida.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo identifica a ocorrência de timeout após aguardar 200ms.</td><td></td><td colspan="6"></td></tr>
</table>

Solicitação de Status

<table>
<tr><td colspan="6">APLICATIVO</td><td></td><td colspan="6">ECF</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo envia o Pacote de Solicitação de Status</td><td rowspan="2">è</td><td colspan="6"></td></tr>
<tr><td colspan="6">ENQ SPR</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">De acordo com o estado do ECF, podem ocorrer as seguintes situações:</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 1<br>O ECF responde com um pacote de Resultado de Comando.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">SOH SEQ CMD EXT CAT RET TBR BRS CHK</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td rowspan="2">ç</td><td colspan="6">Situação 2<br>O ECF responde com um pacote de ECF ocupado sinalizando que está executando algum comando ou rotina interna.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">WAK CAT RET</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo deverá aguardar 500ms e executar novamente o Fluxo de Solicitação de Status.</td><td></td><td colspan="6"></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6"></td><td></td><td colspan="6">Situação 3<br>O aplicativo não recebe resposta em função do ECF estar desligado ou a conexão serial estar interrompida.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="6">O aplicativo identifica a ocorrência de timeout após aguardar 200ms e deve executar novamente o fluxo (o ECF poderá estar desligado).</td><td></td><td colspan="6"></td></tr>
</table>

Códigos das Categorias de Retorno

Comando realizado com sucesso – Categoria, CAT , 0 (0x00)

Indica sucesso na execução do comando.

Nessa categoria o **RET** está dividido em :

<table>
<tr><td>Byte</td><td colspan="3">Conteúdo</td></tr>
<tr><td>0</td><td colspan="3">Cada bit representa um status retornado pelo ECF conforme a seguir:</td></tr>
<tr><td></td><td>Bit</td><td>Valor</td><td>Significado</td></tr>
<tr><td></td><td>0</td><td>0</td><td>Indica a existência de um outro pacote de resposta para o comando executado.</td></tr>
<tr><td></td><td></td><td>1</td><td>Indica que esse é o último pacote de resposta para o comando executado.</td></tr>
<tr><td></td><td>1</td><td>0</td><td>Indica Status de Papel OK</td></tr>
<tr><td></td><td></td><td>1</td><td>Indica Status de papel – Pouco papel</td></tr>
<tr><td></td><td>2</td><td>0</td><td>Em operação normal</td></tr>
<tr><td></td><td></td><td>1</td><td>Em MIT</td></tr>
<tr><td></td><td>3</td><td>0</td><td>Tampa Fechada</td></tr>
<tr><td></td><td></td><td>1</td><td>Tampa Aberta</td></tr>
<tr><td></td><td>4</td><td>0</td><td>Livre do Fabricante</td></tr>
<tr><td></td><td></td><td>1</td><td></td></tr>
<tr><td></td><td>5</td><td>0</td><td>Livre do Fabricante</td></tr>
<tr><td></td><td></td><td>1</td><td></td></tr>
<tr><td></td><td>6</td><td>0</td><td>Reservado ao Fisco</td></tr>
<tr><td></td><td></td><td>1</td><td></td></tr>
<tr><td></td><td>7</td><td>0</td><td>Reservado ao Fisco</td></tr>
<tr><td></td><td></td><td>1</td><td></td></tr>
<tr><td>1</td><td colspan="3">Reservado ao Fisco</td></tr>
<tr><td>2</td><td colspan="3">Esse byte irá conter o campo de dados <strong>SPR</strong> rebatido</td></tr>
<tr><td>3</td><td colspan="3">Livre do fabricante</td></tr>
<tr><td colspan="4">Reserva-se 10 bits ao Fisco para padronização futura de status</td></tr>
</table>

Comando com retorno de erro de execução – Categoria, CAT , diferente de zero (0xYY).

Indica erro na execução do comando.

Nessa categoria o **RET** está dividido em :

| Byte | Conteúdo |
| --- | --- |
| 0 | Motivo da ocorrência |
| 1 | Reservado ao Fisco |
| 2 | Livre do fabricante |
| 3 | Livre do fabricante |

Os códigos de retorno foram agregados em categorias afins que possuem um descritivo do erro e os motivos que podem ocasionar o erro. O detalhamento do motivo da ocorrência do erro – terceira coluna da tabela abaixo – serão codificados em binário, em ordem crescente, no primeiro byte do campo **RET** .. Detalhamento adicional, que não contemple nenhum motivo de ocorrência dos listados abaixo, serão opcionais do fabricante nos bytes 2 e 3, reservando-se ao Fisco a possibilidade, no futuro, de implementação desse ou qualquer outro detalhamento no primeiro ou segundo byte - bytes 0 e 1 do campo **RET** .

Categorias de Retorno:

| Categoria | Descritivo do Retorno/Erro | Motivo da ocorrência |
| --- | --- | --- |
| 00 | Sem erro | 00 |
| 01\* | Comando Inválido\* | .01 O comando enviado para a impressora não existe no software básico. |
| 02 | Erro em parâmetro do comando | .01 Conteúdo de parâmetro inválido no comando.<br>. 02 Falta parâmetro no comando<br>. 03 Excesso de parâmetros no comando<br>. 04 COO inicial maior que COO final.<br>05 CRZ inicial maior que CRZ final<br>. 06 Data inicial maior que Data final |
| 03 | Overflow de capacidade | 01 Excedeu a capacidade máxima do totalizador. |
| 04 | Erro de contexto | . 01 Comando só pode ser executado em MIT<br>. 02 Comando não pode ser executado em MIT<br>. 03 Comando não pode ser executado localmente<br>. 04 Comando não pode ser executado remotamente |
| 05 | Erro em cupom fiscal | .01 O comando enviado não pode ser executado, pois existe um Cupom Fiscal aberto.<br>.02 O comando enviado não pode ser executado, pois existe um Comprovante Não Fiscal aberto.<br>. 03 O comando enviado não pode ser executado, pois existe um Comprovante de Crédito ou Débito aberto.<br>.04 O comando enviado não pode ser executado, pois existe um Estorno de Comprovante de Crédito ou Débito aberto.<br>.05 O comando enviado não pode ser executado, pois existe um Relatório Gerencial aberto.<br>. 06 O comando enviado não pode ser executado, pois o ECF está em repouso.<br>. 07 A quantidade máxima de itens em um Cupom Fiscal foi ultrapassada.<br>. 08 A quantidade de parcelas somente pode ser especificada para os pagamentos que envolvam meios que aceitem a emissão de CCD.<br>. 09 O limite máximo de pagamentos por documento já foi atingido.<br>. 10 O cancelamento de um Cupom Fiscal somente será permitido após o estorno de todos os CCDs emitidos.<br>. 11 Comando não pode ser executado em documento não pago.<br>. 12 Comando não pode ser executado após desconto ou acréscimo em Subtotal<br>. 13 Comando de acréscimo/desconto já executado.<br>. 14 Comando de consumidor já executado no clichê |
| 06 | Erro em Comprovante Não Fiscal | .01 O comando enviado não pode ser executado, pois existe um Cupom Fiscal aberto.<br>.02 O comando enviado não pode ser executado, pois existe um Comprovante Não Fiscal aberto.<br>.03 O comando enviado não pode ser executado, pois existe um Comprovante de Crédito ou Débito aberto.<br>.04 O comando enviado não pode ser executado, pois existe um Estorno de Comprovante de Crédito ou Débito aberto.<br>.05 O comando enviado não pode ser executado, pois existe um Relatório Gerencial aberto.<br>. 06 A quantidade máxima de itens em um Comprovante Não Fiscal foi ultrapassada.<br>07 A quantidade de parcelas somente pode ser especificada para os pagamentos que envolvam meios que aceitem a emissão de CCD.<br>. 08 O limite máximo de pagamentos por documento já foi atingido.<br>. 09 O cancelamento de um Comprovante Não Fiscal somente será permitido após o estorno de todos os CCDs emitidos.<br>. 10 Comando não pode ser executado em documento não pago. 11 Comando não pode ser executado após desconto ou acréscimo em Subtotal<br>.12 Comando de acréscimo/desconto já executado.<br>.13 Comando de consumidor já executado no clichê |
| 07 | Erro em Relatório gerencial ou CCD | .01 O comando enviado não pode ser executado, pois existe um Cupom Fiscal aberto.<br>.02 O comando enviado não pode ser executado, pois existe um Comprovante Não Fiscal aberto.<br>.03 O comando enviado não pode ser executado, pois existe um Comprovante de Crédito ou Débito aberto.<br>.04 O comando enviado não pode ser executado, pois existe um Estorno de Comprovante de Crédito ou Débito aberto.<br>.05 O comando enviado não pode ser executado, pois existe um Relatório Gerencial aberto.<br>.06 Não existe CCD para o pagamento especificado.<br>.07 O CCD especificado já foi impresso.<br>.08 O CCD especificado já foi re-impresso<br>.09 O CCD especificado já foi estornado.<br>.10 O CDD não especificado no estorno não foi impresso<br>.11 O limite máximo de CCD’s por cupom foi excedido.<br>.12 Comando enviado não pode ser executado dentro de CCD<br>.13 Documento anterior diferente de Cupom Fiscal e Comprovante Não fiscal.<br>.14 Envio de texto genérico para CCD ou Relatório Gerencial já fechado. |
| 08 | Erro em Redução Z | . 01 Redução Z pendente ou já realizada na data |
| 09 | Integridade | . 01 Memória Fiscal inicializada em outro ECF<br>.02 Memória de Fita Detalhe inicializada em outro de ECF.<br>03 Marca do ECF, Tipo ou Modelo incompatível com o gravado na Memória Fiscal.<br>04 Número de série da MF diferente do gravado na MFD.<br>05 Não foi localizado o número de série na MF<br>. 06 Não foi localizado na MF o registro do BR.<br>07 Não foi localizado na MF o Símbolo da moeda<br>. 08 Não foram localizados na MF os símbolos de criptografia do GT.<br>09 Não foi localizado na MF o CNPJ/ IE ou IM do usuário<br>. 10 Versão do Software básico inválida.<br>. 11 Memória fiscal foi desconectada.<br>12 MFD foi desconectada<br>.13 Erro de gravação na Memória fiscal.<br>14 Erro de gravação na MFD<br>. 15 Erro na recuperação de dados da MF.<br>16 Erro na recuperação de dados da MFD<br>.17 Checksum inválido no comando recebido pelo ECF. |
| 10 | Cheque/CMC-7 | .01 Documento não inserido |
| 11 | Autenticação | .01 Excedida a quantidade permitida. 02Não permitida na condição |
| 12 | Sem Papel | 01 |
| 13 | Relógio | . 01 Qualquer alteração do relógio não permitida.<br>. 02 Entrada ou saída de verão não permitida<br>. 03 Relógio com data/hora anterior ao último documento gravado na MFD.<br>04 Data/hora do relógio inválida |
| 14 | Programação | .01 Índice de alíquota de ICMS já existente. 02 Índice de alíquota de ISSQN já existente<br>. 03 Índice de ISSQN não permitido.<br>04 Índice de Meio de pagamento já existente<br>.05 Índice de Não Fiscal já existente.<br>06 Índice de relatório gerencial já existente<br>. 07 Excedida a quantidade máxima |
| 15 | Protocolo | . 01 Caractere de controle inválido no comando recebido pelo ECF.<br>02 Checksum inválido no comando recebido pelo ECF |
| 16 | Específicos de fabricante |  |

\*Quando o aplicativo for de versão anterior do EsC-ECF, o ECF deverá aceitar o comando e enviar mensagem informando para providenciar a atualização do aplicativo.

A categoria do retorno e o motivo da ocorrência são de implementações obrigatórias segundo a tabela, entretanto a implementação de um detalhamento da categoria de retorno, campo **RET** , diferente das listadas acima é opcional, e seu conteúdo será especificado pelo fabricante no terceito e quarto bytes - . bytes 2 e 3 do campo **RET** .. No caso de não implementação, o segundo, terceiro e quarto bytes deverão vir sempre em zero.

Programação

Introdução

Grupos de comandos

Os comandos estão divididos em 3 grupos distintos:

Comandos de implementação obrigatória – Os comandos constantes deste grupo são aqueles que, por convênio, são de implementação obrigatória e deverão obedecer rigosoramente o padrão definido neste documento. (códigos de comando 1 a 149)

Comandos de implementação opcional – Os comandos constantes deste grupo são aqueles que, por convênio, são de implementação opcional, que se implementados deverão obedecer rigorosamente o padrão especificado neste documento. (códigos de comando 150 a 254)

Comandos do Fabricante – Os comandos constantes deste grupo são aqueles cuja funcionalidade não está definida nos itens a) e b) acima, que terão especificação determinada pelo fabricante. (código de comando 255)

Padrão de mensagem

Todos os comandos seguem o padrão de mensagem de envio e de recepção estabelecidos no protocolo especificado neste documento.

Formato de envio:

| SOH | SEQ | CMD | EXT | TBC | BCD | CHK |
| --- | --- | --- | --- | --- | --- | --- |

Formato de recepção:

| SOH | SEQ | CMD | EXT | CAT | RET | TBR | BRS | CHK |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

CMD = *Código do Comando* com tamanho de 1 (um) byte e seu conteúdo binário de 1 a 255

EXT = *Extensão do Comando* , possui tamanho de 1 (um) byte e seu conteúdo é binário.

CAT = *Categoria* possui o tamanho de 1 (um) byte e seu conteúdo é binário.

RET = *Retorno* possui o tamanho de 3 (três) bytes e seu conteúdo é binário.

Parâmetros

Um comando pode, opcionalmente, ser acompanhado de parâmetros.

Os parâmetros são posicionais, e de tamanho variável, devendo cada um, obrigatoriamente, ser finalizado com um caractere pipe “|” mesmo que o seu conteúdo seja nulo.

Exemplo do comando:

|| ... ||

No Buffer de Resposta os campos serão posicionais, de tamanho variável, finalizados pelo caractere pipe “|” mesmo que seu conteúdo seja nulo.

Exemplo do comando:

|| ... ||

Os parâmetros e os retornos, quando presentes, são caracterizados segundo:

| Formato | Tipo de informação aceita no campo, conforme tabela abaixo. |
| --- | --- |
| Min | Tamanho mínimo do campo. Se zero, trata-se de campo opcional. |
| Max | Tamanho máximo do campo (não inclui o delimitador pipe “\|”). |

O campo Formato é codificado conforme:

| N | Campo numérico. Compreende caracteres “0” (0x30) a “9” (0x39) |
| --- | --- |
| A | Campo alfanumérico. Compreende os caracteres estampáveis igual ou superior a “ ” ( 0x20 ), exceto “ \| “ e 0x7f.<br>Um campo alfanumérico obrigatório não pode conter apenas espaços<br>A codificação dos caracteres obedecerá a Code Page 1252 (Latin I) |
| H | Campo alfanumérico com suporte a caracteres de controle do fabricante. |
| D | Data e Hora, no formato DDMMAAAAHHMMSS<br>O campo será o caractere “V” (0x56) se em Horário de Verão, ou “ “ ( 0x20) se não. |
| B | Campo binário (qualquer caractere: 0x00 a 0xFF) |

Os parâmetros opcionais estão caracterizados pelo tamanho mínimo zero, no descritivo de cada comando.

Para efeito de abertura de dia, a data do movimento deve ser entendida como a data do primeiro Cupom Fiscal, Nota Fiscal de Venda a Consumidor, Bilhete de Passagem ou Comprovante Não-Fiscal emitido após a última Redução Z, ou a data de emissão da Redução Z, no caso de não ter havido emissão de nenhum daqueles documentos após a última Redução Z conforme convênio.

Nos comandos onde há texto livre, os campos deverão ter o “line feed” indicando a quebra de linha. Caso contrário o software básico fará a quebra automaticamente de acordo com o número de caracteres permitido pelo mecanismo impressor.

Lista de comandos

| Número | Comando |
| --- | --- |
| 1 | Abertura de Cupom Fiscal |
| 2 | Registro de Item em Cupom Fiscal |
| 3 | Cancelamento de Item Fiscal ou Comprovante Não Fiscal |
| 4 | Pagamento Cupom Fiscal e Comprovante Não Fiscal |
| 5 | Encerramento de Cupom Fiscal |
| 6 | Abertura de Gaveta |
| 7 | Cancelamento de Cupom Fiscal e Comprovante Não Fiscal |
| 8 | Abertura de CCD |
| 9 | Texto livre para CCD e Relatório Gerencial |
| 10 | Fechamento de CCD ou Gerencial |
| 11 | Aciona Guilhotina |
| 12 | Abertura de Relatório Gerencial |
| 13 | Abertura de Estorno de CCD |
| 14 | Emissão de Segunda via de CCD |
| 15 | Re-impressão de CCD |
| 16 | Abertura de Comprovante Não fiscal |
| 17 | Registro de Item em Comprovante Não Fiscal |
| 18 | Encerramento de Comprovante Não Fiscal |
| 19 | Estorno de Meio de Pagamento |
| 20 | Leitura X |
| 21 | Redução Z |
| 22 | Leitura da MF por data/CRZ |
| 23 | Sangria/Fundo de Troco |
| 24 | Mensagem Complementar - Identificação do Aplicativo |
| 25 | Interrompe Leituras |
| 26 | Captura Eletrônica de Dados |
| 27 | Desconto ou Acréscimo em Item |
| 28 | Cancela Desconto ou Acréscimo em Item |
| 29 | Desconto ou Acréscimo em Subtotal |
| 30 | Cancela Desconto ou Acréscimo em Subtotal |
| 80 | Entrada/Saída de Horário de Verão |
| 81 | Inserir Alíquota ICMS ou ISSQN |
| 82 | Habilitar I,F,N,IS,FS,NS |
| 83 | Desabilitar I,F,N,IS,FS,NS |
| 84 | Inserir Registradores de Meios de Pagamento |
| 85 | Inserir Registradores de Operações Não Fiscais |
| 86 | Inserir Relatório Gerencial |
| 87 | Inserir o número do ECF na tabela de ECF’s da rede |
| 88 | Configurar o ECF para atender à chamada |
| 100 | Re-impressão de MFD |
| 101 | Ajuste de Relógio |
| 140\* | Identificação do ECF – Registro E01 |
| 141\* | Pesquisa de Atualização de Software Básico – Registros E01, E02 e E07 |
| 142\* | Pesquisa de Intervenção Técnica – Registros E01, E02 e E09 |
| 143\* | Leitura de Memória de Trabalho – Registros E01, E02 e E11 |
| 144\* | Leitura de Memória Fiscal – Registro E01, E02, E12 e E13 |
| 145\* | Comando de Passagem do Canal Virtual |
| 146\* | Obtenção do mapa de ECFs operacionais ligados à rede de modems |
| 147\* | Pesquisa de Versão da Especificação de Comandos |
| 150 | Identificação do Consumidor no Rodapé |
| 151 | Cancelamento Parcial de Item |
| 152 | Preenchimento de Cheque |
| 153 | Autenticação |
| 154 | Operador |
| 255 | Comando de Fabricante |

\*Observações:

1 - Os comandos de códigos 140 a 147 são os únicos usados no monitoramento remoto de estabelecimentos;

2 - O comando 145 é reservado exclusivamente ao monitoramento remoto de estabelecimentos;

3 – O comando 146 deverá preencher o campo definido no Inciso II da cláusula sexta-A do  
Convênio 85/2001 com zeros e sua resposta deverá indicar neste campo o número de ordem do ECF definido em MIT para dar resposta automática à chamada telefônica;

4 – Os comandos 140 a 145 e 147, bem como suas respostas, deverão preencher o campo definido no Inciso II da cláusula sexta-A do Convënio-ICMS 85/2001 com o número de ordem do ECF a quem se destina o comando ou resposta no canal virtual;

5 – No campo definido no Inciso III da Cláusula sexta-A, os dois primeiros bytes serão equivalentes alfanuméricos dos comandos binários padronizados no presente documento – **CMD** -, se for o caso, e o terceiro e quarto bytes, preenchidos com zeros e reservados ao Fisco.

Comandos de Implementação Obrigatóri

Abertura de Cupom Fiscal

Inicia a emissão de um Cupom Fiscal.

Comando: 1 (0x01)

Modo: Operação Normal

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| CNPJ/CPF do Consumidor | A | 0 | 20 |  |
| Nome do Consumidor | A | 0 | 30 |  |
| Endereço do Consumidor | A | 0 | 79 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da Venda Bruta | N | 1 | 14 |  |
| Número de série do ECF | A | 1 | 20 | Número de fabricação |

Exemplo do Comando:

1 99999999999999999999|MARIA DA SILVA|AVENIDA BRASIL 123|

Registro de Item em Cupom Fiscal

Registra item em cupom fiscal.

Comando: 2 (0x02)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Código do Produto\* | A | 0 | 14 |  |
| Descritivo | A | 1 | 233 |  |
| Situação Tributária – Tipo<br>+<br>Índice | A<br>N | 1<br>1 | 2<br>2 | T, S, I, F, N, IS, FS, NS<br>Índice = 1 a 30 se tipo T ou Tipo S<br>Demais = 1 2 ou 3 |
| Unidade | A | 1 | 3 |  |
| Quantidade | N | 1 | 7 |  |
| Preço unitário | N | 1 | 8 |  |
| Indicador do tipo de cálculo | A | 1 | 1 | A = Arredondado<br>T = Truncado |

\* Opcional apenas quando se tratar de item vinculado a totalizador tributado pelo ISSQN

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Número do Item | N | 1 | 3 | 1 a 999 |
| Valor do Item | N | 1 | 8 |  |
| Valor do Subtotal | N | 1 | 13 |  |

Exemplo do Comando:

2 78900012345678|SABAO EM PO|T1|UN|3000|4200|

(programada quantidade e preço unitário com 3 decimais)

Cancelamento de Item Fiscal ou Não Fiscal

Cancela um item de cupom fiscal ou item de cupom não fiscal.

Comando: 3 (0x03)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Número de seqüência do item | N | 1 | 3 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Valor do subtotal | N | 1 | 13 |  |

Exemplo do Comando:

3 2|

(Cancela item número 2)

Pagamento em Cupom Fiscal ou Comprovante Não Fiscal

Efetua o pagamento do valor do subtotal do cupom fiscal ou comprovante não fiscal.

Comando: 4 (0x04)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice do Pagamento | N | 1 | 2 | De 1 a 30 |
| Valor | N | 1 | 13 |  |
| Número de Parcelas | N | 1 | 2 | De 1 a 99 |
| Informações adicionais | A | 0 | 84 |  |

Quando o número de parcelas informado for maior que 1, será impressa na informação suplementar a expressão: N. PARC: XX onde XX será o número de parcelas. Neste caso o campo de informações adicional terá seu máximo reduzido a 73 caracteres.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Valor a pagar faltante | N | 1 | 13 |  |

O índice de pagamento “1” será pré-programado pelo software básico como “DINHEIRO” não admitindo CCD.

O número de parcelas informado indicará o número de CCD’s disponíveis para impressão para a referida forma de pagamento.

Caso haja troco, o valor a pagar faltante será zero.

Exemplo do Comando:

4 02|1000|2|Parcelado pelo cartão

Encerramento de Cupom Fiscal

Encerra um cupom fiscal e dependendo dos parâmetros enviados imprime as 8 linhas de mensagem promocional, aciona a guilhotina e imprime o cupom adicional.

Comando: 5 (0x05)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Imprime adicional | N | 1 | 1 | 0 = Não imprime adicional<br>1 = Imprime adicional |
| Aciona Guilhotina | N | 1 | 1 | 0 = Não aciona Guilhotina<br>1 = Aciona Guilhotina |
| Mensagem Promocional | H | 0 | \* |  |

\* Limitado ao buffer de envio de comando e/ou 8 linhas impressas

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da Venda Bruta | N | 1 | 14 |  |
| Seqüência do pagamento\* | N | 1 | 2 |  |
| Indicador do meio de pagamento\* | N | 1 | 2 |  |
| Valor\* | N | 1 | 13 |  |
| Número de Parcelas\* | N | 1 | 2 |  |

\*Até 20 ocorrências dentro do buffer de resposta, uma para cada pagamento que admita CCD.

Exemplo do Comando:

5 0|1|Mensagem Promocional|

Abertura de Gaveta

Abre a gaveta.

Comando: 6 (0x06)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Exemplo do Comando:

6

Cancelamento de Cupom Fiscal e Comprovante Não Fiscal

Cancela um cupom fiscal ou um cupom não fiscal em emissão ou já emitido.

Comando: 7 (0x07)

Modo: Operação Normal.

Parâmetros: Nenhum

Exemplo do Comando:

7

Abertura de CCD

Inicia a emissão de um Comprovante de Crédito e Débito.

Comando: 8 (0x8)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Seqüência do Pagto | N | 0 | 2 | Seqüência do pagamento no cupom ou comprovante |
| Índice do meio de pagamento | N | 1 | 2 | De 2 a 30 |
| Número da Parcela | N | 0 | 2 |  |
| CNPJ | A | 0 | 20 |  |
| Nome | A | 0 | 30 |  |
| Endereço | A | 0 | 79 |  |

O CCD deverá ser emitido imediatamente após o Cupom Fiscal/Não Fiscal. Se não forem informados os campos de seqüência de pagamento e número da parcela, os CCD’s serão emitidos em ordem crescente de seqüência e parcela.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de Fabricação |
| Seqüência do pagamento | N | 1 | 2 |  |
| Número da Parcela | N | 1 | 2 |  |
| Número de parcelas faltantes | N | 1 | 2 |  |

Exemplo do Comando:

8 1|4|1|123.123.123/0001-01|MARIA DA SILVA|AVENIDA BRASIL 123|

CCD de seqüência 1 (um) do pagamento, meio de pagamento 4, parcela 1 (um).

Texto Livre para CCD e Relatório Gerencial

Imprime as linhas de texto livre em CCD ou relatório gerencial.

Comando: 09 (0x09)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Mensagem | H | 0 | \* |  |

\* Limitado ao tamanho do buffer de comando

As linhas serão quebradas no “line feed” ou no limite do mecanismo impressor.

Exemplo do Comando:

9 Texto da Operadora|

Fechamento de CCD ou Gerencial

Encerra o CCD ou o relatório gerencial, acionando a guilhotina de acordo com o parâmetro.

Comando: 10 (0x0A)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Aciona Guilhotina | N | 1 | 1 | 0 = Não aciona Guilhotina<br>1 = Aciona Guilhotina |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |

Exemplo do Comando:

10 1|

Fecha o documento e aciona guilhotina.

Aciona Guilhotina

Aciona a guilhotina

Comando: 11 (0x0B)

Modo: Operação Normal/MIT.

Parâmetros: Nenhum

Exemplo do Comando:

11

Abertura de Relatório Gerencial

Inicia a emissão de um relatório gerencial.

Comando: 12 (0x0C)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice do Relatório Gerencial | N | 1 | 2 | De 1 a 30 |

O índice de relatório Gerencial “01” será pré-programado pelo software básico como “Gerencial Geral” e utilizado para emissão do relatório dos parâmetros de configuração na saída de Intervenção.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de fabricação |

Exemplo do Comando:

12 5

Emissão do Relatório Gerencial de índice 5

Abertura de Estorno de CCD

Inicia o comprovante de estorno de CCD.

Comando: 13 (0x0D)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| CNPJ | A | 0 | 20 |  |
| Nome | A | 0 | 30 |  |
| Endereço | A | 0 | 79 |  |

O estorno de CCD poderá ser emitido desde que não tenha havido após o CCD, emissão de outro documento que não seja CCD.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de fabricação |
| Seqüência do pagamento | N | 1 | 2 |  |
| Número da Parcela | N | 1 | 2 |  |

Exemplo do Comando:

13 123|123.123.123/0001-01|Maria da Silva |Rua do Ouvidor, 128|

Emissão de Segunda Via de CCD

Emite a 2 a via do Comprovante de Crédito ou Débito ou Estorno de Comprovante de Crédito ou Débito.

Comando: 14 (0x0E)

Modo: Operação Normal.

Parâmetros: Nenhum

A segunda via de CCD só poderá ser emitidos imediatamente após a impressão do CCD.

Exemplo do comando:

14

Re-impressão de CCD

Reimprime o Comprovante de Crédito ou Débito ou Estorno de Comprovante de Crédito ou Débito.

Comando: 15 (0x0F)

Modo: Operação Normal.

Parâmetros: Nenhum

A re-impressão de CCD só poderá ser emitida imediatamente após a impressão do CCD.

Exemplo do comando:

15

Abertura de Comprovante Não Fiscal

Inicia a emissão de um Comprovante Não Fiscal.

Comando: 16 (0x10)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| CNPJ/CPF | A | 0 | 20 |  |
| Nome | A | 0 | 30 |  |
| Endereço | A | 0 | 79 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de fabricação |

Exemplo do Comando:

16 123.123.123/001-01|Maria da Silva|Rua do Ouvidor, 128|

R egistro de Item em Comprovante Não Fisca L

Registra o item de Comprovante Não Fiscal.

Comando: 17 (0x11)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice do Item Não fiscal cadastrado | N | 1 | 2 | 03 a 30 |
| Valor | N | 1 | 13 |  |

O índice 01 será pré-programado pelo Software Básico como “Fundo de Troco”, o índice 02 como “Sangria”. Estes índices só poderão ser utilizados com o comando 23- Operação de Fundo de Troco/Sangria.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Max | Conteúdo |
| --- | --- | --- | --- | --- |
| Número do item | N | 1 | 13 |  |
| Subtotal | N | 1 | 13 |  |

Exemplo do Comando:

17 3|1000 E ncerramento de Comprovante Não Fiscal

Finaliza a emissão de um comprovante Não Fiscal.

Comando: 18 (0x12)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Aciona Guilhotina | N | 1 | 1 | 0 = Não aciona Guilhotina<br>1 = Aciona Guilhotina |
| Mensagem Promocional | H | 0 | \* |  |

\* Limitado ao buffer de envio de comando e/ou 8 linhas de impressas

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 16 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Seqüência do pagamento\* | N | 1 | 2 |  |
| Indicador do meio de pagamento\* | N | 1 | 2 |  |
| Valor\* | N | 1 | 13 |  |
| Número de Parcelas\* | N | 1 | 2 |  |

\*Até 20 ocorrências dentro do buffer de resposta, uma para cada pagamento que admita CCD.

Exemplo do Comando:

18 1|Mensagem Promocional|

Estorno de Meio de Pagamento

Efetua a troca de um meio de pagamento utilizado por outro.

Comando: 19 (0x13)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice do meio de pagamento a ser estornado | N | 1 | 2 |  |
| Índice do meio de pagamento a ser somado | N | 1 | 2 |  |
| Valor | N | 1 | 13 |  |
| Mensagem | H | 0 | \* |  |

\* Limitado ao buffer de comando e/ou a 8 linhas impressas.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de Fabricação |
| Seqüência do pagamento\* | N | 1 | 2 |  |
| Indicador do meio de pagamento\* | N | 1 | 2 |  |
| Valor\* | N | 1 | 13 |  |
| Número de Parcelas\* | N | 1 | 2 |  |

\* Até 20 ocorrências dentro do buffer de resposta, uma para cada pagamento que admita CCD.

Exemplo do Comando:

19 1|2|1000|Mensagem |

Estorno do meio de pagamento índice um, soma no meio de pagamento índice 2, no valor de R$10,00

Leitura X

Realiza a impressão do relatório de Leitura X.

Comando: 20 (0x14)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Mídia | N | 1 | 1 | 0 – Imprime no ECF<br>1- Envia txt pela serial |

No envio do TXT pela porta serial o valor do COO deverá estar em branco.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Texto da leitura X (\*) | H | 1 | \* |  |

(\*) No caso do parâmetro de mídia ser igual a “0“ o BRS será vazio.

Exemplo do Comando:

20 0|

Redução Z

Emite a Redução Z permitindo o ajuste do relógio interno do ECF em mais ou menos 5 minutos.

Comando: 21 (0x15)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Data | N | 1 | 8 |  |
| Hora | N | 1 | 6 |  |

O ajuste será de no máximo cinco minutos a maior ou a menor em relação ao horário da impressora, quando possível. Se os parâmetros enviados forem Nulos a Redução Z será feita sem ajuste de horário.

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Data do Movimento | N | 8 | 8 | ddmmaaaa |

Exemplo do Comando:

21 22122006|1040|

Leitura da MF por Data ou CRZ

Realiza a Impressão do relatório de Leitura da Memória Fiscal por Data ou por Redução Z.

Comando: 22 (0x16)

Modo: Operação Fiscal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Mídia | N | 1 | 1 | 0 – Imprime no ECF<br>1 – Gera txt pela serial |
| Tipo | N | 1 | 1 | 1 – Analítico<br>2 - Simplificado |
| Modo | N | 1 | 1 | 1 – Data<br>2 - CRZ |
| Referencia inicial (Data ou CRZ) | N | 1 | 8 |  |
| Referencia final (Data ou CRZ) | N | 1 | 8 |  |

No envio do TXT pela serial será enviado valor do COO deverá estar em branco

Retorno:

<table>
<tr><td>BRS – Buffer de Resposta</td><td>Formato</td><td>Min</td><td>Máx</td><td colspan="2">Conteúdo</td></tr>
<tr><td>Texto da leitura da MF (*)</td><td>H</td><td>1</td><td>*</td><td></td><td></td></tr>
</table>

(\*) No caso do parâmetro de mídia ser igual a “0“ o BRS será vazio.

Exemplo do Comando:

22 0|1|2|20|32

Emissão da LMF analítica por CRZ, CRZi = 20, CRZf = 32

Sangria/Fundo de Troco

Realiza a emissão do Cupom de Sangria ou de Fundo de Troco.

Comando: 23 (0x17)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Tipo | N | 1 | 1 | 0 – Sangria<br>1 – Fundo de Troco |
| Valor | N | 1 | 13 |  |
| Mensagem Suplementar | H | 0 | \* |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |
| Número de Série do ECF | A | 1 | 20 | Número de Fabricação |

Exemplo do comando:

23 0|10000| Mensagem suplementar |

(Sangria de 100,00)

Mensagem Complementar – Identificação do Aplicativo

Cadastra até duas linhas de comentário que serão impressas no rodapé dos documentos emitidos.

Comando: 24 (0x18)

Modo: Operação Fiscal/MIT.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Texto | A | 1 | 84 |  |

Exemplo do comando:

24 Texto da mensagem complementar|

Interrompe Leituras

Interrompe processos de leitura da MF ou da MFD.

Comando: 25 (0x19)

Modo: Operação Fiscal/MIT.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| COO | N | 1 | 6 |  |
| Data/Hora atual | D | 15 | 15 |  |
| Valor da venda Bruta | N | 1 | 14 |  |

Exemplo do comando:

25

Captura Eletrônica de Dados

Realiza a leitura de totalizadores, contadores e demais parâmetros do ECF, enviando os dados para a aplicação via porta serial.

Comando: 26 (0x1A)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Grupo | N | 1 | 2 | \* |
| Índice | N | 1 | 2 | \* |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| \* |  |  |  |  |

\* Ver item 3.6. Tabela para Leitura dos Contadores, Totalizadores e demais parâmetros do ECF.

Exemplo do Comando:

26 4|1|

Leitura do totalizador de GT

Desconto ou Acréscimo em Item

Aplica um desconto ou acréscimo no item de venda em um Cupom Fiscal ou em item de um Comprovante Não Fiscal.

Comando: 27 (0x1B)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Operação | N | 1 | 1 | 0 – Desconto<br>1 – Acréscimo |
| Tipo | N | 1 | 1 | 0 – %<br>1 - Valor |
| Valor | N | 1 | 13 |  |
| Número do item | N | 1 | 3 | Se nulo será considerado o último item registrado |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Valor líquido do item | N | 1 | 13 |  |
| Subtotal do cupom | N | 1 | 13 |  |

Exemplo do comando:

27 0|1|130||

Aplica um desconto de R$ 1,30 ao último registro efetuado.

Cancelamento de Desconto ou Acréscimo em item

Efetua o cancelamento do desconto ou do acréscimo em item de Cupom Fiscal ou de Comprovante Não Fiscal.

Comando: 28 (0x1C)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Operação | N | 1 | 1 | 0 – Desconto<br>1 – Acréscimo |
| Número do item | N | 1 | 3 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Valor líquido do item | N | 1 | 13 |  |
| Subtotal do cupom | N | 1 | 13 |  |

Exemplo do comando:

28 0| 12|

Cancela desconto no item 12.

Desconto ou Acréscimo em Subtotal

Aplica um desconto ou acréscimo ao total em um Cupom Fiscal ou em um Comprovante Não Fiscal.

Comando: 29 (0x1D)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Operação | N | 1 | 1 | 0 – Desconto<br>1 – Acréscimo |
| Tipo | N | 1 | 1 | 0 – %<br>1 - Valor |
| Valor | N | 1 | 13 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Subtotal do cupom | N | 1 | 13 |  |

Exemplo do comando:

29 0|1|120|

Aplica um desconto de R$ 1,20 ao subtotal do cupom.

Cancela Desconto ou Acréscimo em Subtotal

Cancela um desconto ou um acréscimo ao subtotal de um Cupom Fiscal ou de um Comprovante Não Fiscal.

Comando: 30 (0x1E)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Operação | N | 1 | 1 | 0 – Desconto<br>1 – Acréscimo |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Subtotal do cupom | N | 1 | 13 |  |

Exemplo do comando:

30 0|120|

Cancela um desconto de R$ 1,20 no subtotal do Cupom Fiscal ou do Comprovante Não Fiscal.

Entrada e Saída de Horário de Verão

Coloca o ECF em Horário de Verão ou Em horário Normal.

Comando: 80 (0x50)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Modo | N | 1 | 1 | 0 – Sai de horário verão<br>1 – Entra em horário verão |

Exemplo do Comando:

80 0|

Inserir Alíquota de ICMS/ISSQN

Insere os dados das alíquotas de ICMS ou ISSQN no ECF.

Comando: 81 (0x51)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice | N | 1 | 2 | 1 a 30 |
| Tipo da Situação Tributária | A | 1 | 1 | T ou S |
| Valor da % | N | 4 | 4 | 0000 |

Exemplo do Comando:

81 1|T|0840|

Insere alíquota T08,40 no índice 1(um)

Habilitar F, I, N, FS, IS, NS.

Habilita os totalizadores de F, I, N, FS, IS, NS de índices dois e 3.

Comando: 82 (0x52)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| F | N | 0 | 1 | 2 ou 3 |
| I | N | 0 | 1 | 2 ou 3 |
| N | N | 0 | 1 | 2 ou 3 |
| FS | N | 0 | 1 | 2 ou 3 |
| IS | N | 0 | 1 | 2 ou 3 |
| NS | N | 0 | 1 | 2 ou 3 |

Os totalizadores F1, I1, N1, FS1, IS1 e NS1 serão automaticamente habilitados pelo Software Básico.

Os totalizadores de índice 2 e 3 poderão ser habilitados ou desabilitados de acordo com as necessidades da aplicação.

Exemplo do comando:

82 2||2|||2|

Habilita os totalizadores F2, N2, NS2.

Desabilitar F, I, N, FS, IS, NS.

Desabilita os totalizadores de F, I, N, FS, IS, NS de índices 2 e 3.

Comando: 83 (0x53)

Modo: Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| F | N | 0 | 1 | 2 ou 3 |
| I | N | 0 | 1 | 2 ou 3 |
| N | N | 0 | 1 | 2 ou 3 |
| FS | N | 0 | 1 | 2 ou 3 |
| IS | N | 0 | 1 | 2 ou 3 |
| NS | N | 0 | 1 | 2 ou 3 |

Os totalizadores de índice 2 e 3 poderão ser desabilitados, se habilitados anteriormente, de acordo com as necessidades da aplicação.

Exemplo do comando:

83 2||2|||2|

Desabilitar os totalizadores F2, N2, NS2.

Inserir Registradores de Meios de Pagamento

Insere os registradores de meio de pagamento.

Comando: 84 (0x54)

Modo: Operação Normal/Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice | N | 1 | 2 | 2 a 20 |
| Nome | A | 1 | 15 |  |
| Vinculado CCD | N | 1 | 1 | 0 = sem CCD<br>1 = com CCD |

01 – DINHEIRO, sem CCD (Fixo).

Exemplo do comando:

84 2|Cartão Crédito|1|

Inserir o meio de pagamento de índice 2, nome Cartão Crédito, com CCD.

Inserir Registradores de Operações Não Fiscais

Insere os registradores de Operações Não Fiscais.

Comando: 85 (0x55)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice | N | 1 | 2 | 3 a 30 |
| Nome | A | 1 | 15 |  |

01 – Sangria e 02 – Fundo de Troco (fixos)

Exemplo do comando:

85 2|Conta de Luz|

Inserir o registrador não fiscal de índice 2, nome Conta de Luz.

Inserir Relatório Gerencial

Insere os contadores de Relatório Gerencial.

Comando: 86 (0x56)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice | N | 1 | 2 | 2 a 30 |
| Nome | A | 1 | 15 |  |

01 – Gerencial Geral (fixo)

Exemplo do comando:

86 2| Média de Venda/Hora |

Inserir o Relatório Gerencial de índice 2, nome “Média de Venda/Hora”.

Inserir o número do ECF na tabela de ECF’s da rede

Insere o ECF na tabela da rede.

Comando: 87 (0x57)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Índice | N | 1 | 3 | 1 a 999 |
| Número de Sequência do ECF | N | 1 | 3 |  |

Exemplo do comando:

87 1| 001 |

Insere o ECF de número sequencial igual a 001.

Configurar o ECF para atender à chamada

Configura o ECF para atender à chamada telefônica.

Comando: 88 (0x58)

Modo: Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Tipo | N | 1 | 1 | 0 = Não atende<br>1 = Atende |

Exemplo do comando:

88 1

Programa o ECF para atender a ligação.

Re-impressão MFD

Re-imprime as operações realizadas gravadas na MFD.

Comando: 100 (0x64)

Modo: Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Tipo | N | 1 | 1 | 1 – Data<br>2 – COO |
| Referencia Inicial (Data ou COO) | N | 1 | 8 |  |
| Referencia Final (Data ou COO) | N | 1 | 8 |  |

Exemplo do Comando:

100 2|1125|1230|

Re-impressão de COOi = 1125 a COOf = 1230

Ajuste de Relógio

Faz o ajuste do relógio.

Comando: 101 (0x65)

Modo: Intervenção Técnica.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Data | N | 8 | 8 | ddmmaaaa |
| Hora | N | 6 | 6 | hhmmss |
| Flag de Horário de Verão | N | 1 | 1 | V ou espaço |

Exemplo do Comando:

101 22122006|104000|V|

Identificação do ECF – Registro E01

Gera o Registro do Tipo E01 previsto no Ato Cotepe/ICMS 17/04

Comando: 140 (0x8C)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01 | A |  |  | Para o registro E01 os campos de 1 ao 13. Os campos de 14 ao 18 devem ser preenchidos com brancos ou zeros de acordo com o respectivo tipo de dado. |

Exemplo do Comando:

140

Pesquisa de Atualização de Software Básico – Registros E01, E02 e E07

Gera os Registros do Tipo E01, E02 e E07 previsto no Ato Cotepe/ICMS 17/04

Comando: 141 (0x8D)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01, E02 e E07 | A |  |  | Para o registro E01 os campos de 1 ao 13. Os campos de 14 ao 18 devem ser preenchidos com brancos ou zeros de acordo com o respectivo tipo de dado. |

Exemplo do Comando:

141

Pesquisa de Intervenção Técnica – Registros E01, E02 e E09

Gera os Registros do Tipo E01, E02 e E09 previsto no Ato Cotepe/ICMS 17/04

Comando: 142 (0x8E)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01, E02 e E09 | A |  |  | Para o registro E01 os campos de 1 ao 13. Os campos de 14 ao 18 devem ser preenchidos com brancos ou zeros de acordo com o respectivo tipo de dado. |

Exemplo do Comando:

142

Leitura de Memória de Trabalho – Registros E01, E02 e E11

Gera os Registros do Tipo E01, E02 e E011 previsto no Ato Cotepe/ICMS 17/04

Comando: 143 (0x8F)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01, E02 e E11 | A |  |  | Para o registro E01 os campos de 1 ao 13. Os campos de 14 ao 18 devem ser preenchidos com brancos ou zeros de acordo com o respectivo tipo de dado. |

Os campos que envolvem valores monetários serão criptografados.

Exemplo do Comando:

143

Leitura de Memória Fiscal – Registro E01, E02, E12 e E13

Gera os Registros do Tipo E01, E02, E12 e E13 previsto no Ato Cotepe/ICMS 17/04

Comando: 144 (0x90)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Número de Reduções

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Número de Reduções | N | 1 | 2 | Variando de 1 a 60 correspondente às últimas N reduções efetuadas |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01, E02, E12 e E13 | A |  |  | Correspondente às N últimas reduções solicitadas |

Os campos que envolvem valores monetários serão criptografados.

Exemplo do Comando:

144 10

Corresponde à solicitação das 10 últimas reduções realzadas.

Comando de Passagem do Canal Virtual.

Comando: 145 (0x91)

Modo: Operação Normal/ Intervenção Técnica - exclusivamente via modem

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Tipo | N | 1 | 1 | 0 – ECF Anterior<br>1 – Próximo ECF<br>2 – ECF Específico |
| Número de Sequência do ECF | N | 0 | 3 | Número de Sequência do ECF quando o parâmetro Tipo for igual a 2 |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Registro Tipo E01 | A |  |  | Para o registro E01 os campos de 1 ao 13. Os campos de 14 ao 18 devem ser preenchidos com brancos ou zeros de acordo com o respectivo tipo de dado. |

Exemplo do Comando:

145 0| |

Passar para o próximo ECF

Em caso de falha ou de perda de energia elétrica, o canal virtual retornará sempre para o ECF habilitado em MIT para atendimento da ligação telefônica.

Obtenção do mapa de ECFs operacionais ligados à rede de modems.

Envia o número de ordem de cada ECF com modem ligado à rede remota.

Comando: 146 (0x92)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Um a três bytes por número de ordem de cada ECF do mapa da rede que está *on line* | N | 1 | 2889 | Variando de 1 a 999 por ECF |
| Número de ordem, dentre os ECFs acima, daquele programado em MIT para dar resposta automática à chamada telefônica e funcionar como canal virtual inicial | N | 1 | 3 | 1 a 999 |

Exemplo do Comando:

146

Pesquisa de Versão da Especificação de Comandos

Envia a versão da especificação de comandos implementada no software básico.

Comando: 147 (0x93)

Modo: Operação Normal/ Intervenção Técnica.

Parâmetros: Nenhum

Retorno:

<table>
<tr><td>BRS – Buffer de Resposta</td><td>Formato</td><td>Min</td><td>Máx</td><td>Conteúdo</td></tr>
<tr><td rowspan="2">Identifica a versão da EsC-ECF implementada no software básico, relativamente à versão inicial 01.00, e o fabricante do ECF.</td><td>N</td><td>1</td><td>2</td><td>Indica acréscimo nos comandos anterirores</td></tr>
<tr><td>N</td><td>1</td><td>2</td><td>Indica correção nos comandos anteriores</td></tr>
<tr><td>Indica o fabricante do ECF</td><td>A</td><td>1</td><td>2</td><td>Código do fabricante</td></tr>
</table>

Exemplo do Comando:

147

Comandos de Implementação Opcional

Identificação do Consumidor no Rodapé

Totaliza um Cupom Fiscal ou Comprovante Não Fiscal.

Comando: 150 (0x96)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| CNPJ do Consumidor | A | 0 | 20 |  |
| Nome do Consumidor | A | 0 | 30 |  |
| Endereço do Consumidor | A | 0 | 79 |  |

Só poderá ser enviado se não houve impressão dos dados do consumidor no cabeçalho.

Exemplo do comando:

150 999.999.999/9999-99|João da Silva|Rua do Ouvidor, 28|

Cancelamento Parcial de item

Comando: 151 (0x97)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Número do item | N | 1 | 3 |  |
| Quantidade | N | 1 | 7 |  |

Retorno:

| BRS – Buffer de Resposta | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Valor Líquido do item | N | 1 | 13 |  |
| Subtotal do cupom | N | 1 | 13 |  |

Exemplo do comando:

151 1|3000|

Cancela 3 unidades do ítem1. (Programada quantidade com 3 decimais)

Preenchimento de Cheque

Preenche os campos do cheque.

Comando: 152 (0x98)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Banco | N | 1 | 3 |  |
| Valor | N | 1 | 10 |  |
| Favorecido | A | 1 | 80 |  |
| Local | A | 1 | 30 |  |
| Data | N | 0 | 8 | Se campo vazio será utilizada a data da impressora |
| Quantidade de dígitos do ano a ser impressa | N | 1 | 4 | Default AA |
| Linha adicional | A | 1 | 240 |  |

Importante: Em função das diferenças entre os mecanismos, cada fabricante aceitará o número de caracteres máximo compatível com o seu mecanismo. O que exceder ao tamanho será truncado pelo Software Básico.

A tabela de bancos com as coordenadas de campo estará armazenada na impressora.

Exemplo do comando:

152 237|12000|Maria da Silva|São Paulo|||Bom para 22/01/2007|

Preenche o cheque no valor de R$120,00 com a data do dia da emissão.

Autenticação

Comando: 153 (0x99)

Modo: Operação Normal.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Texto | A | 1 | \* |  |

\* Depende do mecanismo impressor

Exemplo do Comando:

153 Texto da Autenticação|

Operador

Registra os dados do Operador a ser impresso no cupom fiscal.

Comando: 154 (0x9A)

Modo: Operação Normal/MIT.

Parâmetros:

| Descritivo | Formato | Min | Máx | Conteúdo |
| --- | --- | --- | --- | --- |
| Texto | A | 1 | 20 |  |

Exemplo do comando:

154 1233 - Cristina|

Comandos do Fabricante

O comando 255

Os comandos do fabricante são identificados pelo campo CMD = 255 e o campo de EXT diferente de 0, e que deverá identificar a funcionalidade do comando, conforme definição do fabricante

Os comandos de leitura serial da MFD e os comandos de programação do ECF deverão ser implementados neste grupo.

Somente poderão ser implementados comandos cuja funcionalidade não esteja definida no grupo de Comandos de implementação obrigatória ou Comandos de implementação opcional

Tabela para Leitura dos Contadores, Totalizadores e demais parâmetros do ECF – Comando 26.

A tabela está organizada de forma a conter grupos de leituras agregados por funcionalidade. Cada grupo possui índices para endereçar informações específicas, sendo que o índice 0 significa a leitura de todo o grupo.

Em qualquer caso as informações serão enviadas no buffer de resposta sem máscara e separadas pelo caractere pipe ”|”.

| Grupo | Índice | Buffer de resposta |
| --- | --- | --- |
| 1. Contadores Fixos | 0. Todo o grupo de contadores fixos | índice\|valor\|índice\|valor... índice\|valor\|<br>(o índice e o valor de todos os contadores). |
|  | 1. COO – Contador de Operação | índice\|valor\| |
|  | 2. GNF – Contador Geral Não Fiscal | índice\|valor\| |
|  | 3. CRO – Contador Reinício de Operação | índice\|valor\| |
|  | 4. CRZ – Reduções Z | índice\|valor\| |
|  | 5. CCF - | índice\|valor\| |
|  | 6. CVC | índice\|valor\| |
|  | 7. CFD | índice\|valor\| |
|  | 8. CCD | índice\|valor\| |
|  | 9. GRG | índice\|valor\| |
|  | 10. NFC | índice\|valor\| |
|  | 11. CFC | índice\|valor\| |
|  | 12. CNC | índice\|valor\| |
|  | 13. CBC | índice\|valor\| |
|  | 14. NCN | índice\|valor\| |
|  | 14. RZR – Reduções restantes | índice\|valor\| |
|  | 16. CMV | índice\|valor\| |
|  | 17. CBP | índice\|valor\| |
| 2. Contador Relatório Gerencial | 0. Todos os Relatórios Gerenciais programados | índice\|valor\|índice\|valor...índice\|valor\|<br>(o índice e o valor de todos os contadores) |
|  | 1 a 30 – Específico do índice | índice\|valor\|<br>(específico do índice solicitado) |
| 3. Contador e totalizador de Operações Não Fiscais | 0. Todos os Não Fiscais programados | índice\|contador\|valor\|...índice\|contador\|valor\|<br>(o índice, o contador e o valor de todos os contadores). |
|  | 1 a 30 – Específico do índice | índice\|contador\|valor\|<br>(específico do índice solicitado) |
| 4. Totalizadores Gerais | 0. Todos os totalizadores gerais | índice\|valor\|índice\|valor...índice\|valor\|<br>(o índice e o valor de todos os totalizadores) |
|  | 1. GT | índice\|valor\| |
|  | 2. VB | índice\|valor\| |
|  | 3. Cancelamentos ICMS | índice\|valor\| |
|  | 4. Desconto ICMS | índice\|valor\| |
|  | 5. Cancelamento ISSQN | índice\|valor\| |
|  | 6. Desconto ISSQN | índice\|valor\| |
|  | 7. Venda líquida ICMS | índice\|valor\| |
|  | 8. Acréscimo ICMS | índice\|valor\| |
|  | 9. Acréscimo ISSQN | índice\|valor\| |
| 5. Totalizadores ICMS/ISSQN | 0. Todos os totalizadores programados | índice\|tipo\|%\|valor... índice\|tipo\|%\|valor\|<br>(o índice, tipo, % e o valor acumulado de todos os totalizadores). |
|  | 1 a 30 – Específico do Índice | índice\|tipo\|%\|valor\|<br>(o índice, tipo, % e o valor acumulado específico do índice solicitado). |
| 6. Totalizadores F, I, N. | 0. Todos os programados | tipo\|valor\|......\|tipo\|valor\|<br>(o tipo e valor acumulado de todos os programados) |
|  | 1. F1, I1, N1, FS1, IS1, NS1. | tipo\|valor\|......\|tipo\|valor\|<br>(o tipo e valor acumulado do grupo 1) |
|  | 2. F2, I2, N2, FS2, IS2, NS2. | tipo\|valor\|......\|tipo\|valor\|<br>(o tipo e valor acumulado do grupo 2) |
|  | 3. F3, I3, N3, FS3, IS3, NS3 | tipo\|valor\|......\|tipo\|valor\|<br>(o tipo e valor acumulado do grupo 3) |
| 7. Totalizadores de Meios de Pagamento | 0. Todos os programados | Índice\|valor\|....índice\|valor\|<br>(índice e valor acumulado de todos os meios de pagamento programados + troco) |
|  | 1. a 20 – Específico do Índice | Índice\|valor\|<br>(índice e valor acumulado específico do índice solicitado) |
|  | 21. Troco | Índice\|valor\| |
| 8. Status do Movimento |  | ddmmaaaa\|status\|COOi\|Gti\|<br>(data do movimento, Status, COO inicial e GT inicial).<br>Status = 0 - Não houve movimento<br>Status = 1 - Com movimento aberto<br>Status = 2 - Redução Pendente |
| 9. Relógio |  | ddmmaaaahhmmssf<br>Onde:<br>ddmmaaaa – data do relógio<br>hhmmss – horário do relógio<br>f – flag de verão (V= horário de verão) |
| 10. Tempo EmitindoDoc Fiscal/Tempo Operacional |  | hhmmss\|hhmmss\| |
| 11. Tabela de Alíquotas | 0. Todas as cadastradas<br>1. Índice da Alíquota (1 a 30) | Se 0: Índice\|tipo\|alíquota\|....índice\|tipo\|alíquota\|<br>Se 1:<br>Índice\|tipo\|alíquota\| |
| 12. Tabela de Operações Não Fiscais | 0. Todas as Cadastradas<br>1. Índice das Operações Não Fiscais (1 a 30) | Se 0: Índice\|nome\|.......índice\|nome\|<br>Se 1: Índice\|nome\| |
| 13. Relatório Gerencial | 0. Todos os cadastrados<br>1. Índice do Relatório Gerencial | Se 0: Índice\|nome\|.......índice\|nome\|<br>Se 1: Índice\|nome\| |
| 14. Meios de Pagamento | 0. Todos os meios cadastrados<br>1. índice do Meio de Pagamento | Se 0: Índice\|nome\|CCD\|...índice\|nome\|CCD\|<br>Se 1:<br>Índice\|nome\|CCD\| |
| 15. Parâmetros | 0. Todo o grupo | Todos os campos separados por pipe “\|” |
|  | 1. Marca | Marca |
|  | 2. Modelo | Modelo |
|  | 3. Tipo ECF | Tipo ECF |
|  | 4. Número de série + MF adicional | Número de série + MF adicional |
|  | 5. Número do ECF na Loja | Número do ECF na Loja |
|  | 6. Número MFD | Número MFD |
|  | 7. Número Usuário | Número Usuário |
|  | 8. CNPJ | CNPJ |
|  | 9. I.E. | I.E. |
|  | 10. I.M. | I.M. |
|  | 11. Moeda | Moeda |
|  | 12. Casas decimais valor | Casas decimais valor |
|  | 13. Casas decimais quantidade | Casas decimais quantidade |
|  | 14. Versão atual software básico | Versão atual software básico |
|  | 15. Razão Social | Razão Social |
|  | 16. Nome Fantasia | Nome Fantasia |
|  | 17. Endereço | Endereço |
|  | 18. Leituras da criptografia do GT | Criptografia do GT |
|  | 19. Parâmetro de ISS habilitado | 0 = não habilitado 1 = habilitado |
|  | 20. Versão do EsC-ECF | 01.00 |
| 16. Status | 1. Gaveta | 0 = Fechada<br>1 = Aberta |
|  | 2. Bobina papel | 0 – Ok<br>1 – Pouco Papel<br>2 – Sem Papel |
|  | 3. Tampa | 0 – OK<br>1 – Aberta |
|  | 4. Modo de Operação | 0 – Normal<br>1 – Intervenção<br>2 – Em erro |
|  | 5. Contexto | 0 – Repouso<br>10 – Cupom Fiscal Aberto<br>11 – Cupom Fiscal Subtotalizado<br>12 – Cupom Fiscal Em pagamento<br>13 – Cupom Fiscal Pago e Não finalizado<br>20 – Comprovante Não Fiscal Aberto<br>21 – Comprovante Não Fiscal Subtotalizado<br>22 – Comprovante Não Fiscal em Pagamento<br>23 – Comprovante Não Fiscal Pago e Não Finalizado<br>30 – CCD Aberto<br>31 – Estorno de CCD Aberto<br>32 – Relatório Gerencial Aberto |
| 17. Dados da RZ gravados na MF | CRZ<br>\* Serão lidas as RZ’s que estiverem disponíveis. Caso contrário retorna erro. | CRZ<br>Data Movimento (ddmmaaaa)<br>Data da gravação (ddmmaaaahhmmssf)<br>CRO<br>COO inicial ( RZ anterior + 1)<br>COO da Redução<br>Número Usuário<br>GT<br>Desconto ICMS<br>Acréscimo ICMS<br>Cancelamentos ICMS<br>Desconto ISSQN<br>Acréscimo ISSQN<br>Cancelamento ISSQN<br>Total acumulador de Não Fiscais<br>Quantidade de acumuladores fiscais parciais<br>Tipo acumulador<br>Alíquota<br>Base de cálculo<br>(Se repete para cada acumulador fiscal)<br>Versão do Software básico<br>Parâmetro de habilitação de desconto em ISS<br>CNPJ<br>I.E.<br>I.M. |
| 18. Leitura da tabela de ECF’s na rede | 0. Todos os ECF’s da tabela | Todos os números separados por pipe “\|”<br>Ex: ECF\| ECF\| ECF.... |
| 19. Leitura do Tipo do ECF |  | Tipo 0 = Não Atende<br>Tipo 1 = Atende |
