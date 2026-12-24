---
titulo: "Ato COTEPE/ICMS nº 43, de 4 de setembro de 2012"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "43"
data: 2012-09-04
ementa: "Altera o Ato COTEPE/ICMS 33, que dispõe sobre o leiaute do Cupom Fiscal Eletrônico - SAT (CF-e-SAT) e sobre as especificações técnicas para fabricação e desenvolvimento do Sistema de Autenticação e Transmissão de Cupom Fiscal Eletrônico (SAT), conforme previsto no § 4º da cláusula segunda do Ajuste SINIEF 11/10, de 24 de setembro de 2010."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
imagens_nao_transcritas: "2 imagens no corpo do ato na página da fonte (modelo de documento, mapa ou tabela escaneada), sem transcrição neste arquivo"
publicacao: "Publicado no DOU de 10.09.12."
data_publicacao: "2012-09-10"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2012/ac043_12"
sha256_html_fonte: "737b4382cbcccffbc4b63a51b7a6ed6a78090855af6b79b099632622d1377ea5"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 43, de 4 de setembro de 2012

ATO COTEPE/ICMS 43, DE 4 DE SETEMBRO DE 2012

· Publicado no DOU de 10.09.12.

· Retificação no DOU de 29.10.12.

Altera o Ato COTEPE/ICMS 33, que dispõe sobre o leiaute do Cupom Fiscal Eletrônico - SAT (CF-e-SAT) e sobre as especificações técnicas para fabricação e desenvolvimento do Sistema de Autenticação e Transmissão de Cupom Fiscal Eletrônico (SAT), conforme previsto no § 4º da cláusula segunda do Ajuste SINIEF 11/10, de 24 de setembro de 2010.

**O Secretário-Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso **das** atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 150ª reunião ordinária, realizada nos dias 3 a 5 de setembro de 2012, em Brasília, DF, decidiu:

**Art 1º** O parágrafo único do art. 1º do Ato COTEPE/ICMS 33 , de 14 de setembro de 2011, passa a vigorar **com** a seguinte redação:

“Parágrafo único A referida especificação estará disponível no site do CONFAZ, endereço eletrônico www.fazenda.gov.br/confaz, identificada como Especificacao\_SAT\_v\_ER\_2\_2\_21.pdf e terá como chave de codificação digital a sequência AA73EBD2F0A0E7E421962966BD65805F, obtida com a aplicação do algoritmo MD5 - "Message Digest" 5.”

**Art 2º** Este convênio entra em vigor na data da sua publicação, produzindo efeitos a partir de 1º de outubro de 2012.

MANUEL DOS ANJOS MARQUES TEIXEIRA

**RETIFICAÇÃO**

· Publicado no DOU de 29.10.12.

Na Especificação Técnica de Requisitos do Sistema de Autenticação e Transmissão de Cupom Fiscal Eletrônico (SAT) - versão ER 2.2.21., a que se refere o Ato COTEPE/ICMS 43/12, de 4 de setembro de 2012, publicado no DOU de 10 de setembro de 2012, Seção 1, página 19.

1\. Ativação do Equipamento SAT (item 2.1.1.b.2, Campo “Código de ativação do Equipamento SAT”, Tamanho), página 8.

Aonde se lê:

“6 a 32”

leia-se:

“8 a 32”

2\. Renovação de Certificado Digital do Equipamento SAT (item 2.1.13), página 19.

Aonde se lê:

“Para possibilitar ao contribuinte informar a renovação de certificado ICP-BRASIL, o software de ativação disponibilizará a função ComunicarCertificadoICPBRASIL (vide **Erro! A origem da referência não foi encontrada.** ), de modo análogo ao processo de ativação do SAT.

Nos casos onde o SAT operar com certificado AC-SAT, a renovação será automática e comandada pela SEFAZ, através de processo descrito no item **Erro! A origem da referência não foi encontrada. Erro! A origem da referência não foi encontrada.** .”

leia-se:

“Para possibilitar ao contribuinte informar a renovação de certificado ICP-BRASIL, o software de ativação deverá solicitar o novo código de ativação do Equipamento SAT nos mesmos padrões estabelecidos pelo processo de ativação e acionar a função AtivarSAT (vide 6.1.1) usando a opção “3” no parâmetro “subComando”.

Após exibição em tela de um novo CSR (baseado em um novo par de chaves) gerado pelo equipamento SAT-CF-e e sua respectiva certificação por uma autoridade certificadora vinculada à ICP-BRASIL, o software de ativação deve disponibilizar a função ComunicarCertificadoICPBRASIL (vide 6.1.2), de modo análogo ao processo de ativação do SAT.

Até finalizar este processo e obter o reconhecimento do novo certificado pela SEFAZ, o equipamento SAT-CF-e deve continuar em operação.

Nos casos onde o SAT operar com certificado AC-SAT, a renovação será automática e comandada pela SEFAZ, através de processo descrito no item 2.2.1.”

3\. Assinatura Digital do Número de Segurança (item 2.4.1), página 32.

Aonde se lê:

“b. A assinatura deve ser executada de forma que o resultado da operação seja uma string de dados codificada em base64, seguindo o padrão PKCS #1;”

leia-se:

“b. A assinatura deve ser executada de forma que o resultado da operação seja uma string de dados codificada em base64, seguindo o padrão PKCS #1 versão 1.5;”

4\. Leiaute do arquivo de Venda (CF-e-SAT) (item “4.2.2”, ID “B13”, campo “assinaturaQRCODE”, origem), página 46.

Aonde se lê:

“AC”

leia-se:

“SAT”

5\. Leiaute do arquivo de Venda (CF-e-SAT) (item “4.2.2”, grupo “Q03”, ID “Q10”, campo “vPIS”, conteúdo), página 46.

Aonde se lê:

“Calculado pelo SAT: vPIS = qBCProd (id:Q11) \* vAliqProd (id:Q12)/100”

leia-se:

“Calculado pelo SAT: vPIS = qBCProd (id:Q11) \* vAliqProd (id:Q12)”

6\. Leiaute do arquivo de Venda (CF-e-SAT) (item “4.2.2”, grupo “S06”, campo “COFINSOutr”, conteúdo), página 46.

Aonde se lê:

“CST = 99  
Informar campos para cálculo da COFINS com aliquota em percentual (S08) ou campos para COFINS com aliquota em valor (S10 e S11).”

leia-se:

“CST = 99  
Informar campos para cálculo da COFINS com aliquota em percentual (S08 e S09) ou campos para COFINS com aliquota em valor (S11 e S12).”

7\. Leiaute do arquivo de cancelamento (CF-e-SAT) (item “4.2.3”, ID “B12”, campo “assinaturaQRCODE”, origem), página 74.

Aonde se lê:

“AC”

leia-se:

“SAT”

8\. Padrão de Assinatura Digital CF-e-SAT (item “4.3”, quadro “Layout assinaturas XML do CF-e-SAT”, # “XS06”, Campo “Algorithm”, Descrição/Observação), página 80.

Aonde se lê:

“Atributo Algorithm de SignatureMethod: http://www.w3.org/2000/09/xmldsig#rsa-sha1”

leia-se:

“Atributo Algorithm de SignatureMethod: http://www.w3.org/2001/04/xmldsig-more#rsa-sha256”

9\. Padrão de Assinatura Digital CF-e-SAT (item “4.3’, quadro “Layout assinaturas XML do CF-e-SAT”, # “XS16”, Campo “DigestValue”, Descrição/Observação), página 80.

Aonde se lê:

“Digest Value (Hash SHA-1 – Base64)”

leia-se:

“Digest Value (Hash SHA-256 – Base64)”

10\. Padrão de Assinatura Digital CF-e-SAT (item “4.3’, exemplo), página 80.

Aonde se lê: “...

...

vFL68WETQ+mvj1aJAMDx+oVi928=

IhXNhbdL1F9UGb2ydVc5v/gTB/y6r0KIFaf5evUi1i ...

MIIFazCCBFOgAwIBAgIQaHEfNaxSeOEvZGlVDAN ...

”

...”

leia-se: “...

...

vFL68WETQ+mvj1aJAMDx+oVi928=

IhXNhbdL1F9UGb2ydVc5v/gTB/y6r0KIFaf5evUi1i ...

MIIFazCCBFOgAwIBAgIQaHEfNaxSeOEvZGlVDAN ...

”

...”

11\. Padrão de Assinatura Digital CF-e-SAT (item “4.3’), página 80.

Aonde se lê:

“f) Função criptográfica assimétrica: RSA ( http://www.w3.org/2000/09/xmldsig#rsasha1 );”

leia-se:

“f) Função criptográfica assimétrica: RSA

(http://www.w3.org/2001/04/xmldsig-more#rsa-sha256);”

12\. Validação de regras de negócio do CF-e-SAT (item 5.2.9.e, grupo PIS – PISQtde, # ”G64”, campo “Q10” Regra de Validação), página 99.

Aonde se lê:

“Validação se  
vPIS = qBCProd (id:Q11) \* vAliqProd (id:Q12)/100”

leia-se:

“Validação se  
vPIS = qBCProd (id:Q11) \* vAliqProd (id:Q12)”

13\. Web Service CfeParametrizacao - Leiaute Mensagem de Retorno (item 5.6.2), página 123.

Aonde se lê:

“ **Retorno** : Estrutura XML contendo o arquivo de Parametrização de uso. ”

leia-se:

“ **Retorno** : Estrutura XML contendo o arquivo de Parametrização de uso ou de bloqueio. ”

14\. Web Service CfeParametrizacao - Descrição do processo de Web Service (item 5.6.3), página 123.

Aonde se lê:

“ Este Web Service receberá a identificação do tipo de ambiente atual do Equipamento SAT (1 – Produção e 2 - Testes) e retornará o arquivo de Parametrização de Uso referente ao ambiente informado. ”

leia-se:

“ Este Web Service receberá a identificação do tipo de ambiente atual do Equipamento SAT (1 – Produção e 2 - Testes) e retornará o arquivo de Parametrização de Uso ou Bloqueio referente ao ambiente informado. ”

15\. Web Service CFeParametrizacao - Validação das Regras de Negócios (item 5.6.7.b, #E01, Regra de Validação), página 125.

Aonde se lê:

“ Verificar se Equipamento SAT encontra-se com status diferente de Ativo ou Desativação Solicitada ”

leia-se:

“ Verificar se Equipamento SAT encontra-se com status diferente de Vinculado ao Contribuinte ou Ativo ou Desativação Solicitada. ”

16\. Web Service CFeAtualizacao - Validação das Regras de Negócios (item 5.8.7.b, #E01, Regra de Validação), página 133.

Aonde se lê:

“ Verificar se o Equipamento SAT encontra-se ativo.”

leia-se:

“ Verificar se Equipamento SAT encontra-se com status diferente de Ativo ou Bloqueado Sefaz ou Bloqueado Contribuinte. ”

17\. Web Service CFeCertificacao - Leiaute Mensagem de Retorno (item 5.10.2, #IR08, campo “cert”, TAM), página 137.

Aonde se lê:

“ 1-2048 ”

leia-se:

“ - ”

18\. AtivarSAT - AtivarSAT (item 6.1.1), página 161.

Aonde se lê: “...

...”

Leia-se: “...

...”

19\. AtivarSAT – Descrição e Parâmetros (item 6.1.1.1, Tabela 1 – Descrição dos Parâmetros da Função *AtivarSAT, Parâmetro “subComando”, Exemplo),* página 161.

Aonde se lê:

“Ex: 1 e 2”

Leia-se:

“Ex: 1, 2 ou 3”

20\. AtivarSAT – Retorno (item 6.1.1.2, Tabela 2 – Descrição dos Parâmetros de retorno da Função AtivarSAT *, Campo “CSR”, Descrição),* página 162.

Aonde se lê:

“CSR arquivo (codificado em base 64) contendo as informações para a solicitação do Certificado Digital. Nota: este campo só será retornado caso o parâmetro “ *subComando”* for igual a “02”

Leia-se:

“CSR arquivo (codificado em base 64) contendo as informações para a solicitação do Certificado Digital. Nota: este campo só será retornado caso o parâmetro “ *subComando”* for igual a “2 ou 3””

21\. EnviarDadosVenda - Retorno (item 6.1.3.3) , página 167.

Aonde se lê:

“ **Retorno** : “numeroSessao|EEEEE|CCCC|mensagem|cod|mensagemSEFAZ|Arquivo CF-e-SAT em base64|timeStamp|ChaveConsulta|Valor Total do CF-e|Digest Value|Signature Value”, onde:”

Leia-se:

“ **Retorno** : “numeroSessao|EEEEE|CCCC|mensagem|cod|mensagemSEFAZ|arquivoCFeBase64|timeStamp|chaveConsulta|valorTotalCFe|CPFCNPJValue|assinaturaQRCODE”, onde:”

22\. EnviarDadosVenda - Retorno (item 6.1.3.3, Tabela 22 - Descrição dos Parâmetros de Retorno da Função EnviarDadosVenda, Campo) , página 167.

Aonde se lê: “...

| **Campo** | **Descrição** | **Exemplo** |
| --- | --- | --- |
| numeroSessao | Número aleatório gerado pelo AC para controle da comunicação | Ex: “000000”, “002101” |
| EEEEE | o código EEEEE é substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** . | Ex: “06001”, ”06005” |
| CCCC | Em caso de rejeição nos dados de venda (EEEEE = 06010) o código CCCC será substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** .<br>Nos demais casos este campo retornará o código “0000”. | Ex: “0000”, “1025”, “1232” |
| mensagem | são as descrições dos códigos EEEEE conforme item **Erro! A origem da referência não foi encontrada.** .<br>Em caso de rejeição nos dados de cancelamento (EEEEE = 06010) este campo retornará a descrição da mensagem conforme o item **Erro! A origem da referência não foi encontrada.** | Ex: “Emitido com sucesso + conteúdo notas.” |
| cod | “cod” é o código de referência de cada mensagemSEFAZ (vide **Erro! A origem da referência não foi encontrada.** ). | Ex: “002”, “999” |
| mensagemSEFAZ | Mensagem de texto enviada pela SEFAZ referente ao “Envio de avisos ao usuário” (vide **Erro! A origem da referência não foi encontrada.** ) | Ex: “Existem atualizações para o SAT, porém o prazo para instalação é menor que 30 dias” |
| Arquivo CF-e-SAT em base64 | arquivo em XML assinado pelo SAT em formato idêntico ao que o SAT enviará para a SEFAZ. (vide **Erro! A origem da referência não foi encontrada.** ).<br>Arquivo codificado em base64. | Segue um exemplo resumido após a tabela. |
| Chave de consulta | Chave de acesso do CF-e-SAT. (vide **Erro! A origem da referência não foi encontrada.** ) | 35111202767579000148598583801050151865833992 |
| timeStamp | Data e hora da emissão no formato: AAAAMMDDHHMMSS | Ex: “20110101170101” |
| Valor Total do Cupom | Valor total do CF-e calculado pelo SAT | Ex do valor a ser informado referente ao valor R$ 65,53. 6553 |
| CPF ou CNPJ do adquirente | Número do CPF ou CNPJ do adquirente no seguinte sem pontos, traços e barras. | Exemplo:<br>CPF: 12345678912<br>CNPJ:12345678912345 |
| Conteúdo do campo (tag) *assinaturaQRCODE* | Campo “assinaturaQRCODE” presente no leiaute do arquivo de venda. | SiXo47hPq8asxsIvY2TqRUhI0mFKL+PVjNcGu/ws+OEOYvdGdlse87MlhjS60huafx+zplSgdxyZClxODqzIRyW30JJHLTX2Hun2F404hL2iu7Op9jBQ+B0NHLS/pNLoYka4OomkzA49xUsh/Z5uE+G7L9NTz1rRvc5JtD3WvqFHxpPL15pzm2oprBogrPw+ut959eaRCqMYQizm7TsjjMutD3Zv2yG+SD70wazhzuRutZ9U0LrmgIk1s2VYdwhp+EYGbF3s+ldWbzC8HLf4UKiyZd/YILTKs5J/bOjUeRBIZm1fDaDycdO0bluO5vnMlahDU/8J/F8vglK4u6GHnQ== |

...”

Leia-se: “...

| **Campo** | **Descrição** | **Exemplo** |
| --- | --- | --- |
| numeroSessao | Número aleatório gerado pelo AC para controle da comunicação | Ex: “000000”, “002101” |
| EEEEE | o código EEEEE é substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** . | Ex: “06001”, ”06005” |
| CCCC | Em caso de rejeição nos dados de venda (EEEEE = 06010) o código CCCC será substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** .<br>Nos demais casos este campo retornará o código “0000”. | Ex: “0000”, “1025”, “1232” |
| mensagem | são as descrições dos códigos EEEEE conforme item **Erro! A origem da referência não foi encontrada.** .<br>Em caso de rejeição nos dados de cancelamento (EEEEE = 06010) este campo retornará a descrição da mensagem conforme o item **Erro! A origem da referência não foi encontrada.** | Ex: “Emitido com sucesso + conteúdo notas.” |
| cod | “cod” é o código de referência de cada mensagemSEFAZ (vide **Erro! A origem da referência não foi encontrada.** ). | Ex: “002”, “999” |
| mensagemSEFAZ | Mensagem de texto enviada pela SEFAZ referente ao “Envio de avisos ao usuário” (vide **Erro! A origem da referência não foi encontrada.** ) | Ex: “Existem atualizações para o SAT, porém o prazo para instalação é menor que 30 dias” |
| Arquivo CF-e-SAT em base64 | arquivo em XML assinado pelo SAT em formato idêntico ao que o SAT enviará para a SEFAZ. (vide **Erro! A origem da referência não foi encontrada.** ).<br>Arquivo codificado em base64. | Segue um exemplo resumido após a tabela. |
| timeStamp | Data e hora da emissão no formato: AAAAMMDDHHMMSS | Ex: “20110101170101” |
| chaveConsulta | Chave de acesso do CF-e-SAT. (vide **Erro! A origem da referência não foi encontrada.** ) | 35111202767579000148598583801050151865833992 |
| valorTotalCFe | Valor total do CF-e calculado pelo SAT. Campo presente no leiaute do arquivo de venda. | Ex do valor a ser informado referente ao valor R$ 65,53. 6553 |
| CPFCNPJValue | Número do CPF ou CNPJ do adquirente no seguinte sem pontos, traços e barras. | Exemplo:<br>CPF: 12345678912<br>CNPJ:12345678912345 |
| *assinaturaQRCODE* | Conteúdo do Campo “assinaturaQRCODE” presente no leiaute do arquivo de venda. | SiXo47hPq8asxsIvY2TqRUhI0mFKL+PVjNcGu/ws+OEOYvdGdlse87MlhjS60huafx+zplSgdxyZClxODqzIRyW30JJHLTX2Hun2F404hL2iu7Op9jBQ+B0NHLS/pNLoYka4OomkzA49xUsh/Z5uE+G7L9NTz1rRvc5JtD3WvqFHxpPL15pzm2oprBogrPw+ut959eaRCqMYQizm7TsjjMutD3Zv2yG+SD70wazhzuRutZ9U0LrmgIk1s2VYdwhp+EYGbF3s+ldWbzC8HLf4UKiyZd/YILTKs5J/bOjUeRBIZm1fDaDycdO0bluO5vnMlahDU/8J/F8vglK4u6GHnQ== |

...”

23\. CancelarUltimaVenda – Retorno (item 6.1.4.2) , página 171.

Aonde se lê:

“ **Retorno** : “numeroSessao|EEEEE|CCCC|mensagem|cod|mensagemSEFAZ|Arquivo CF-e-SAT em base64|timeStamp|ChaveConsulta|Valor Total do CF-e|Digest Value|Signature Value”, onde:”

Leia-se:

**“Retorno** : “numeroSessao|EEEEE|CCCC|mensagem|cod|mensagemSEFAZ|arquivoCFeBase64|timeStamp|chaveConsulta|valorTotalCFe|CPFCNPJValue| *assinaturaQRCODE* ”, onde:”

24\. CancelarUltimaVenda – Retorno (item 6.1.4.2, Tabela 24 - Descrição dos Parâmetros de Retorno da Função CancelarUltimaVenda, Campo) , página 171.

Aonde se lê: “...

| **Campo** | **Descrição** | **Exemplo** |
| --- | --- | --- |
| numeroSessao | Número aleatório gerado pelo AC para controle da comunicação | Ex: “000000”, “002101” |
| EEEEE | o código EEEEE é substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** . | Ex: “07001”, ”07005” |
| CCCC | Em caso de rejeição nos dados de cancelamento (EEEEE = 07007) o código CCCC será substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** .<br>Nos demais casos este campo retornará o código “0000”. | Ex: “0000”, “1025”, “1232” |
| mensagem | são as descrições dos códigos EEEEE conforme item **Erro! A origem da referência não foi encontrada.** .<br>Em caso de rejeição nos dados de cancelamento (EEEEE = 07007) este campo retornará a descrição da mensagem conforme o item **Erro! A origem da referência não foi encontrada.** | Ex: “ Código ativação inválido ” |
| cod | “cod” é o código de referência de cada mensagemSEFAZ (vide **Erro! A origem da referência não foi encontrada.** ). | Ex: “002”, “999” |
| mensagemSEFAZ | Mensagem de texto enviada pela SEFAZ referente ao “Envio de avisos ao usuário” (vide **Erro! A origem da referência não foi encontrada.** ) | Ex: “Existem atualizações para o SAT, porém o prazo para instalação é menor que 30 dias” |
| Arquivo CF-e-SAT em base64 | Arquivo de cancelamento em XML assinado pelo SAT em formato idêntico ao que o SAT enviará para a SEFAZ. (vide **Erro! A origem da referência não foi encontrada.** ).<br>Arquivo codificado em base64. | Segue um exemplo resumido após a tabela. |
| Chave de consulta | Chave de acesso do CF-e-SAT. (vide **Erro! A origem da referência não foi encontrada.** ) | 35111202767579000148598583801050151865833992 |
| timeStamp | Data e hora do cancelamento no formato: AAAAMMDDHHMMSS | Ex: “20110101170101” |
| Valor Total do Cupom | Valor total do CF-e calculado pelo SAT | Ex do valor a ser informado referente ao valor R$ 65,53. 6553 |
| CPF ou CNPJ do adquirente | Número do CPF ou CNPJ do adquirente no seguinte sem pontos, traços e barras. | Exemplo:<br>CPF: 12345678912<br>CNPJ:12345678912345 |
| Conteúdo do campo (tag) *assinaturaQRCODE* | Campo “assinaturaQRCODE” presente no leiaute do arquivo de cancela. | SiXo47hPq8asxsIvY2TqRUhI0mFKL+PVjNcGu/ws+OEOYvdGdlse87MlhjS60huafx+zplSgdxyZClxODqzIRyW30JJHLTX2Hun2F404hL2iu7Op9jBQ+B0NHLS/pNLoYka4OomkzA49xUsh/Z5uE+G7L9NTz1rRvc5JtD3WvqFHxpPL15pzm2oprBogrPw+ut959eaRCqMYQizm7TsjjMutD3Zv2yG+SD70wazhzuRutZ9U0LrmgIk1s2VYdwhp+EYGbF3s+ldWbzC8HLf4UKiyZd/YILTKs5J/bOjUeRBIZm1fDaDycdO0bluO5vnMlahDU/8J/F8vglK4u6GHnQ== |

”

Leia-se: “...

| **Campo** | **Descrição** | **Exemplo** |
| --- | --- | --- |
| numeroSessao | Número aleatório gerado pelo AC para controle da comunicação | Ex: “000000”, “002101” |
| EEEEE | o código EEEEE é substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** . | Ex: “07001”, ”07005” |
| CCCC | Em caso de rejeição nos dados de cancelamento (EEEEE = 07007) o código CCCC será substituído por um dentre os possíveis códigos de retorno descritos no item **Erro! A origem da referência não foi encontrada.** .<br>Nos demais casos este campo retornará o código “0000”. | Ex: “0000”, “1025”, “1232” |
| mensagem | são as descrições dos códigos EEEEE conforme item **Erro! A origem da referência não foi encontrada.** .<br>Em caso de rejeição nos dados de cancelamento (EEEEE = 07007) este campo retornará a descrição da mensagem conforme o item **Erro! A origem da referência não foi encontrada.** | Ex: “ Código ativação inválido ” |
| cod | “cod” é o código de referência de cada mensagemSEFAZ (vide **Erro! A origem da referência não foi encontrada.** ). | Ex: “002”, “999” |
| mensagemSEFAZ | Mensagem de texto enviada pela SEFAZ referente ao “Envio de avisos ao usuário” (vide **Erro! A origem da referência não foi encontrada.** ) | Ex: “Existem atualizações para o SAT, porém o prazo para instalação é menor que 30 dias” |
| arquivoCFeBase64 | Arquivo de cancelamento em XML assinado pelo SAT em formato idêntico ao que o SAT enviará para a SEFAZ. (vide **Erro! A origem da referência não foi encontrada.** ).<br>Arquivo codificado em base64. | Segue um exemplo resumido após a tabela. |
| timeStamp | Data e hora do cancelamento no formato: AAAAMMDDHHMMSS | Ex: “20110101170101” |
| chaveConsulta | Chave de acesso do CF-e-SAT. (vide **Erro! A origem da referência não foi encontrada.** ) | 35111202767579000148598583801050151865833992 |
| valorTotalCFe | Valor total do CF-e calculado pelo SAT. Campo presente no leiaute do arquivo de venda. | Ex do valor a ser informado referente ao valor R$ 65,53. 6553 |
| CPFCNPJValue | Número do CPF ou CNPJ do adquirente no seguinte sem pontos, traços e barras. | Exemplo:<br>CPF: 12345678912<br>CNPJ:12345678912345 |
| *assinaturaQRCODE* | Conteúdo do Campo “assinaturaQRCODE” presente no leiaute do arquivo de cancelamento. | SiXo47hPq8asxsIvY2TqRUhI0mFKL+PVjNcGu/ws+OEOYvdGdlse87MlhjS60huafx+zplSgdxyZClxODqzIRyW30JJHLTX2Hun2F404hL2iu7Op9jBQ+B0NHLS/pNLoYka4OomkzA49xUsh/Z5uE+G7L9NTz1rRvc5JtD3WvqFHxpPL15pzm2oprBogrPw+ut959eaRCqMYQizm7TsjjMutD3Zv2yG+SD70wazhzuRutZ9U0LrmgIk1s2VYdwhp+EYGbF3s+ldWbzC8HLf4UKiyZd/YILTKs5J/bOjUeRBIZm1fDaDycdO0bluO5vnMlahDU/8J/F8vglK4u6GHnQ== |

...”

25\. Códigos de Retorno do Equipamento SAT (item 6.2, Tabela 48 – Códigos de retorno do Equipamento SAT) , página 198.

Aonde se lê: “...

<table>
<tr><td colspan="12"><strong>Identificação do fluxo de informação. Ocorre a cada troca de mensagem com o SAT</strong></td></tr>
<tr><td>N°.</td><td><strong>Função</strong></td><td><strong>Código de Retorno</strong></td><td colspan="3"><strong>Fluxo</strong></td><td colspan="5"><strong>Mensagem</strong></td><td><strong>Observação</strong></td></tr>
<tr><td>01</td><td rowspan="9">AtivarSAT</td><td>04000</td><td colspan="3">SAT/AC</td><td colspan="5">Ativado corretamente</td><td>SAT Ativado com Sucesso.</td></tr>
<tr><td>02</td><td>04001</td><td colspan="3">SAT/AC</td><td colspan="5">Erro na criação do certificado</td><td>processo de ativação foi interrompido.</td></tr>
<tr><td>03</td><td>04002</td><td colspan="3">SAT/AC</td><td colspan="5">SEFAZ não reconhece este SAT (CNPJ inválido)</td><td>Verificar junto a SEFAZ o CNPJ cadastrado.</td></tr>
<tr><td>04</td><td>04003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT já ativado</td><td>SAT disponível para uso.</td></tr>
<tr><td>05</td><td>04004</td><td colspan="3">SAT/AC</td><td colspan="5">SAT com uso cessado</td><td>SAT bloqueado por cessação de uso.</td></tr>
<tr><td>06</td><td>04005</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação com a SEFAZ</td><td>Tentar novamente.</td></tr>
<tr><td>07</td><td>04098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>08</td><td>04099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido na ativação</td><td>Informar ao administrador.</td></tr>
<tr><td>09</td><td colspan="7">TIMEOUT 5 MINUTOS</td><td colspan="3">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>10</td><td rowspan="6">ComunicarCertificadoICPBRASIL</td><td>05001</td><td colspan="3">SAT/AC</td><td colspan="5">Certificado transmitido com Sucesso</td><td>Certificado reconhecido pela SEFAZ.</td></tr>
<tr><td>11</td><td>05002</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação com a SEFAZ.</td><td>Tentar novamente.</td></tr>
<tr><td>12</td><td>05003</td><td colspan="3">SAT/AC</td><td colspan="5">Certificado Inválido</td><td>Em casos onde o Software Básico ou a SEFAZ rejeitar o certificado informado</td></tr>
<tr><td>13</td><td>05098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>14</td><td>05099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>15</td><td colspan="6">TIMEOUT 5 MINUTOS</td><td colspan="4">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>16</td><td rowspan="14">EnviarDadosVenda</td><td>06000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso + conteúdo notas.</td><td>Retorno CF-e-SAT ao AC para contingência.</td></tr>
<tr><td>17</td><td>06001</td><td colspan="3">SAT/AC</td><td colspan="5">Código de ativação inválido.</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>18</td><td>06002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação.</td></tr>
<tr><td>19</td><td>06003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT não vinculado ao AC</td><td>Efetuar vinculação</td></tr>
<tr><td>20</td><td>06004</td><td colspan="3">SAT/AC</td><td colspan="5">Vinculação do AC não confere</td><td>Efetuar vinculação</td></tr>
<tr><td>21</td><td>06005</td><td colspan="3">SAT/AC</td><td colspan="5">Tamanho do CF-e-SAT superior a 1.500KB</td><td>Dividir CF-e-SAT em dois ou mais documentos.</td></tr>
<tr><td>22</td><td>06006</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pelo contribuinte</td><td>Não é possível realizar venda</td></tr>
<tr><td>23</td><td>06007</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pela SEFAZ</td><td>Não é possível realizar venda</td></tr>
<tr><td>24</td><td>06008</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado por falta de comunicação</td><td>Não é possível realizar venda até ser restabelecida a comunicação com a SEFAZ.</td></tr>
<tr><td>25</td><td>06009</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado, código de ativação incorreto</td><td>Aguarde o número de minutos conforme tabela de bloqueio em caso de tentativas erradas do código de ativação (vide 2.3.7).</td></tr>
<tr><td>26</td><td>06010</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de validação do conteúdo.</td><td>Informar o erro de acordo com a tabela do item <strong>Erro! A origem da referência não foi encontrada.</strong></td></tr>
<tr><td>27</td><td>06098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>28</td><td>06099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido na emissão.</td><td>Informar o administrador.</td></tr>
<tr><td>29</td><td colspan="8">TIMEOUT 1 ou 3 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando conforme a quantidade de itens</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>30</td><td rowspan="11">CancelarUltimaVenda</td><td>07000</td><td colspan="3">SAT/AC</td><td colspan="5">Cupom cancelado com sucesso + conteúdo CF-e-SAT cancelado.</td><td>Retorno conteúdo CF-e-SAT cancelado ao AC.</td></tr>
<tr><td>31</td><td>07001</td><td colspan="3">SAT/AC</td><td colspan="5">Código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>32</td><td>07002</td><td colspan="3">SAT/AC</td><td colspan="5">Cupom inválido</td><td>Informar o administrador.</td></tr>
<tr><td>33</td><td>07003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pelo contribuinte</td><td>Não é possível realizar venda</td></tr>
<tr><td>34</td><td>07004</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pela SEFAZ</td><td>Não é possível realizar venda</td></tr>
<tr><td>35</td><td>07005</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado por falta de comunicação</td><td>Não é possível realizar venda até ser restabelecida a comunicação com a SEFAZ.</td></tr>
<tr><td>36</td><td>07006</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado, código de ativação incorreto</td><td>Aguarde o número de minutos conforme tabela de bloqueio em caso de tentativas erradas do código de ativação (vide 2.3.7).</td></tr>
<tr><td>37</td><td>07007</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de validação do conteúdo</td><td>Informar o erro de acordo com a tabela do item <strong>Erro! A origem da referência não foi encontrada.</strong></td></tr>
<tr><td>38</td><td>07098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>39</td><td>07099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido no cancelamento.</td><td>Informar o administrador.</td></tr>
<tr><td>40</td><td colspan="8">TIMEOUT 1 SEGUNDO</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>41</td><td rowspan="4">ConsultarSAT</td><td>08000</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em operação.</td><td>Verifica se o SAT está ativo.</td></tr>
<tr><td>42</td><td>08098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>43</td><td>08099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido.</td><td>Informar o administrador.</td></tr>
<tr><td>44</td><td colspan="8">TIMEOUT 2 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>45</td><td rowspan="6">TesteFimAFim</td><td>09000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso</td><td>Gera e envia um cupom de teste para SEFAZ, para verificar a comunicação.</td></tr>
<tr><td>46</td><td>09001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>47</td><td>09002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação</td></tr>
<tr><td>48</td><td>09098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>49</td><td>09099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>50</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>51</td><td rowspan="4">ConsultarStatusOperacional</td><td>10000</td><td colspan="3">SAT/AC</td><td colspan="5">Resposta com Sucesso.</td><td>Informações de status do SAT.</td></tr>
<tr><td>52</td><td>10098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>53</td><td>10099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>54</td><td colspan="8">TIMEOUT 2 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>55</td><td rowspan="7">ConsultarNumeroSessao</td><td>11000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso</td><td>Retorna o conteúdo do CF-ao AC.</td></tr>
<tr><td>56</td><td>11001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>57</td><td>11002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação.</td></tr>
<tr><td>58</td><td>11003</td><td colspan="3">SAT/AC</td><td colspan="5">Sessão não existe.</td><td>AC deve executar a sessão novamente.</td></tr>
<tr><td>59</td><td>11098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>60</td><td>11099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido.</td><td>Informar o administrador.</td></tr>
<tr><td>61</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Aguardar retorno durante 20 segundos.</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>62</td><td rowspan="5">ConfigurarInterfaceDeRede</td><td>12000</td><td colspan="3">SAT/AC</td><td colspan="5">Rede Configurada com Sucesso</td><td>Efetuada a configuração da Rede</td></tr>
<tr><td>63</td><td>12001</td><td colspan="3">SAT/AC</td><td colspan="5">Dados fora do padrão a ser informado</td><td>Corrigir dados</td></tr>
<tr><td>64</td><td>12098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>65</td><td>12099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>66</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>67</td><td rowspan="5">AssociarAssinatura</td><td>13000</td><td colspan="3">SAT/AC</td><td colspan="5">Assinatura do AC Registrada</td><td>Confirmação de recebimento da SEFAZ</td></tr>
<tr><td>68</td><td>13001</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível enviar assinatura à SEFAZ</td></tr>
<tr><td>69</td><td>13002</td><td colspan="3">SAT/AC</td><td colspan="5">Assinatura fora do padrão informado</td><td>Corrigir dados</td></tr>
<tr><td>70</td><td>13098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>71</td><td>13099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>72</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>73</td><td rowspan="5">AtualizarSoftwareSAT</td><td>14000</td><td colspan="3">SAT/AC</td><td colspan="5">Software Atualizado com Sucesso</td><td>Confirmação de atualização do software do SAT</td></tr>
<tr><td>74</td><td>14001</td><td colspan="3">SAT/AC</td><td colspan="5">Atualização em Andamento</td><td>SAT em processo de Atualização. Aguardar..</td></tr>
<tr><td>75</td><td>14002</td><td colspan="3">SAT/AC</td><td colspan="5">Erro na atualização</td><td>Não foi possível Atualizar o SAT.</td></tr>
<tr><td>76</td><td>14098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função.</td></tr>
<tr><td>77</td><td>14099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>78</td><td></td><td colspan="8">TIMEOUT 30 MINUTOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>79</td><td rowspan="4">ExtrairLogs</td><td colspan="3">15000</td><td>SAT/AC</td><td colspan="5">Transferência completa</td><td>Arquivos de Logs extraídos</td></tr>
<tr><td>80</td><td colspan="3">15001</td><td>SAT/AC</td><td colspan="5">Transferência em andamento</td><td>Aguardar termino de transmissão</td></tr>
<tr><td>81</td><td colspan="3">15098</td><td>SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>82</td><td colspan="3">15099</td><td>SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>83</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>84</td><td rowspan="5">BloquearSAT</td><td colspan="2">16000</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT bloqueado com sucesso.</td><td>Confirmação de bloqueio do SAT.</td></tr>
<tr><td>85</td><td colspan="2">16001</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT já está bloqueado.</td><td>Equipamento SAT já bloqueado.</td></tr>
<tr><td>86</td><td colspan="2">16002</td><td colspan="3">SAT/AC</td><td colspan="4">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível bloquear o Equipamento SAT.</td></tr>
<tr><td>87</td><td colspan="2">16098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>88</td><td colspan="2">16099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>89</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>90</td><td rowspan="6">DesbloquearSAT</td><td colspan="2">17000</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT desbloqueado com sucesso.</td><td>Confirmação de desbloqueio do SAT</td></tr>
<tr><td>91</td><td colspan="2">17001</td><td colspan="3">SAT/AC</td><td colspan="4">SAT bloqueado pelo contribuinte</td><td>Não foi possível desbloquear o Equipamento SAT.</td></tr>
<tr><td>92</td><td colspan="2">17002</td><td colspan="3">SAT/AC</td><td colspan="4">SAT bloqueado pela SEFAZ</td><td>Não foi possível desbloquear o Equipamento SAT.</td></tr>
<tr><td>93</td><td colspan="2">17003</td><td colspan="3">SAT/AC</td><td colspan="4">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível desbloquear o Equipamento SAT.</td></tr>
<tr><td>94</td><td colspan="2">17098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>95</td><td colspan="2">17099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>96</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>97</td><td rowspan="5"><em>TrocarCodigoDeAtivacao</em></td><td colspan="2">18000</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação alterado com sucesso.</td><td>Confirmação de troca do código de ativação.</td></tr>
<tr><td>98</td><td colspan="2">18001</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação Incorreto.</td><td>Não foi possível alterar o código de ativação.</td></tr>
<tr><td>99</td><td colspan="2">18002</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação de emergência Incorreto.</td><td>Não foi possível alterar o código de ativação.</td></tr>
<tr><td>100</td><td colspan="2">18098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>101</td><td colspan="2">18099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>102</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

...”

Leia-se: “...

<table>
<tr><td colspan="12"><strong>Identificação do fluxo de informação. Ocorre a cada troca de mensagem com o SAT</strong></td></tr>
<tr><td><strong>N°.</strong></td><td><strong>Função</strong></td><td><strong>Código de Retorno</strong></td><td colspan="3"><strong>Fluxo</strong></td><td colspan="5"><strong>Mensagem</strong></td><td><strong>Observação</strong></td></tr>
<tr><td>01</td><td rowspan="11">AtivarSAT</td><td>04000</td><td colspan="3">SAT/AC</td><td colspan="5">Ativado corretamente</td><td>SAT Ativado com Sucesso.</td></tr>
<tr><td>02</td><td>04001</td><td colspan="3">SAT/AC</td><td colspan="5">Erro na criação do certificado</td><td>processo de ativação foi interrompido.</td></tr>
<tr><td>03</td><td>04002</td><td colspan="3">SAT/AC</td><td colspan="5">SEFAZ não reconhece este SAT (CNPJ inválido)</td><td>Verificar junto a SEFAZ o CNPJ cadastrado.</td></tr>
<tr><td>04</td><td>04003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT já ativado</td><td>SAT disponível para uso.</td></tr>
<tr><td>05</td><td>04004</td><td colspan="3">SAT/AC</td><td colspan="5">SAT com uso cessado</td><td>SAT bloqueado por cessação de uso.</td></tr>
<tr><td>06</td><td>04005</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação com a SEFAZ</td><td>Tentar novamente.</td></tr>
<tr><td>07</td><td>04006</td><td colspan="3">SAT/AC</td><td colspan="5">CSR ICP-BRASIL criado com sucesso</td><td>Processo de criação do CSR para certificação ICP-BRASIL com sucesso</td></tr>
<tr><td>08</td><td>04007</td><td colspan="3">SAT/AC</td><td colspan="5">Erro na criação do CSR ICP-BRASIL</td><td>Processo de criação do CSR para certificação ICP-BRASIL com erro</td></tr>
<tr><td>09</td><td>04098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>10</td><td>04099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido na ativação</td><td>Informar ao administrador.</td></tr>
<tr><td>11</td><td colspan="7">TIMEOUT 5 MINUTOS</td><td colspan="3">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>12</td><td rowspan="6">ComunicarCertificadoICPBRASIL</td><td>05000</td><td colspan="3">SAT/AC</td><td colspan="5">Certificado transmitido com Sucesso</td><td>Certificado reconhecido pela SEFAZ.</td></tr>
<tr><td>13</td><td>05001</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação com a SEFAZ.</td><td>Tentar novamente.</td></tr>
<tr><td>14</td><td>05002</td><td colspan="3">SAT/AC</td><td colspan="5">Certificado Inválido</td><td>Em casos onde o Software Básico ou a SEFAZ rejeitar o certificado informado</td></tr>
<tr><td>15</td><td>05098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>16</td><td>05099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>17</td><td colspan="6">TIMEOUT 5 MINUTOS</td><td colspan="4">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>18</td><td rowspan="14">EnviarDadosVenda</td><td>06000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso + conteúdo notas.</td><td>Retorno CF-e-SAT ao AC para contingência.</td></tr>
<tr><td>19</td><td>06001</td><td colspan="3">SAT/AC</td><td colspan="5">Código de ativação inválido.</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>20</td><td>06002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação.</td></tr>
<tr><td>21</td><td>06003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT não vinculado ao AC</td><td>Efetuar vinculação</td></tr>
<tr><td>22</td><td>06004</td><td colspan="3">SAT/AC</td><td colspan="5">Vinculação do AC não confere</td><td>Efetuar vinculação</td></tr>
<tr><td>23</td><td>06005</td><td colspan="3">SAT/AC</td><td colspan="5">Tamanho do CF-e-SAT superior a 1.500KB</td><td>Dividir CF-e-SAT em dois ou mais documentos.</td></tr>
<tr><td>24</td><td>06006</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pelo contribuinte</td><td>Não é possível realizar venda</td></tr>
<tr><td>25</td><td>06007</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pela SEFAZ</td><td>Não é possível realizar venda</td></tr>
<tr><td>26</td><td>06008</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado por falta de comunicação</td><td>Não é possível realizar venda até ser restabelecida a comunicação com a SEFAZ.</td></tr>
<tr><td>27</td><td>06009</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado, código de ativação incorreto</td><td>Aguarde o número de minutos conforme tabela de bloqueio em caso de tentativas erradas do código de ativação (vide 2.3.7).</td></tr>
<tr><td>28</td><td>06010</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de validação do conteúdo.</td><td>Informar o erro de acordo com a tabela do item <strong>Erro! A origem da referência não foi encontrada.</strong></td></tr>
<tr><td>29</td><td>06098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>30</td><td>06099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido na emissão.</td><td>Informar o administrador.</td></tr>
<tr><td>31</td><td colspan="8">TIMEOUT 1 ou 3 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando conforme a quantidade de itens</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>32</td><td rowspan="11">CancelarUltimaVenda</td><td>07000</td><td colspan="3">SAT/AC</td><td colspan="5">Cupom cancelado com sucesso + conteúdo CF-e-SAT cancelado.</td><td>Retorno conteúdo CF-e-SAT cancelado ao AC.</td></tr>
<tr><td>33</td><td>07001</td><td colspan="3">SAT/AC</td><td colspan="5">Código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>34</td><td>07002</td><td colspan="3">SAT/AC</td><td colspan="5">Cupom inválido</td><td>Informar o administrador.</td></tr>
<tr><td>35</td><td>07003</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pelo contribuinte</td><td>Não é possível realizar venda</td></tr>
<tr><td>36</td><td>07004</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado pela SEFAZ</td><td>Não é possível realizar venda</td></tr>
<tr><td>37</td><td>07005</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado por falta de comunicação</td><td>Não é possível realizar venda até ser restabelecida a comunicação com a SEFAZ.</td></tr>
<tr><td>38</td><td>07006</td><td colspan="3">SAT/AC</td><td colspan="5">SAT bloqueado, código de ativação incorreto</td><td>Aguarde o número de minutos conforme tabela de bloqueio em caso de tentativas erradas do código de ativação (vide 2.3.7).</td></tr>
<tr><td>39</td><td>07007</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de validação do conteúdo</td><td>Informar o erro de acordo com a tabela do item <strong>Erro! A origem da referência não foi encontrada.</strong></td></tr>
<tr><td>40</td><td>07098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>41</td><td>07099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido no cancelamento.</td><td>Informar o administrador.</td></tr>
<tr><td>42</td><td colspan="8">TIMEOUT 1 SEGUNDO</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>43</td><td rowspan="4">ConsultarSAT</td><td>08000</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em operação.</td><td>Verifica se o SAT está ativo.</td></tr>
<tr><td>44</td><td>08098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>45</td><td>08099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido.</td><td>Informar o administrador.</td></tr>
<tr><td>46</td><td colspan="8">TIMEOUT 2 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>47</td><td rowspan="6">TesteFimAFim</td><td>09000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso</td><td>Gera e envia um cupom de teste para SEFAZ, para verificar a comunicação.</td></tr>
<tr><td>48</td><td>09001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>49</td><td>09002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação</td></tr>
<tr><td>50</td><td>09098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>51</td><td>09099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>52</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>53</td><td rowspan="5">ConsultarStatusOperacional</td><td>10000</td><td colspan="3">SAT/AC</td><td colspan="5">Resposta com Sucesso.</td><td>Informações de status do SAT.</td></tr>
<tr><td>54</td><td>10001</td><td colspan="3">SAT/AC</td><td colspan="5">Código de ativação inválido</td><td>Verificar o código e tentar mais uma vez</td></tr>
<tr><td>55</td><td>10098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>56</td><td>10099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>57</td><td colspan="8">TIMEOUT 2 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>58</td><td rowspan="7">ConsultarNumeroSessao</td><td>11000</td><td colspan="3">SAT/AC</td><td colspan="5">Emitido com sucesso</td><td>Retorna o conteúdo do CF-ao AC.</td></tr>
<tr><td>59</td><td>11001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>60</td><td>11002</td><td colspan="3">SAT/AC</td><td colspan="5">SAT ainda não ativado.</td><td>Efetuar ativação.</td></tr>
<tr><td>61</td><td>11003</td><td colspan="3">SAT/AC</td><td colspan="5">Sessão não existe.</td><td>AC deve executar a sessão novamente.</td></tr>
<tr><td>62</td><td>11098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>63</td><td>11099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido.</td><td>Informar o administrador.</td></tr>
<tr><td>64</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Aguardar retorno durante 20 segundos.</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>65</td><td rowspan="6">ConfigurarInterfaceDeRede</td><td>12000</td><td colspan="3">SAT/AC</td><td colspan="5">Rede Configurada com Sucesso</td><td>Efetuada a configuração da Rede</td></tr>
<tr><td>66</td><td>12001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>67</td><td>12002</td><td colspan="3">SAT/AC</td><td colspan="5">Dados fora do padrão a ser informado</td><td>Corrigir dados</td></tr>
<tr><td>68</td><td>12098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>69</td><td>12099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>70</td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>71</td><td rowspan="6">AssociarAssinatura</td><td>13000</td><td colspan="3">SAT/AC</td><td colspan="5">Assinatura do AC Registrada</td><td>Confirmação de recebimento da SEFAZ</td></tr>
<tr><td>72</td><td>13001</td><td colspan="3">SAT/AC</td><td colspan="5">código ativação inválido</td><td>Verificar o código e tentar mais uma vez.</td></tr>
<tr><td>73</td><td>13002</td><td colspan="3">SAT/AC</td><td colspan="5">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível enviar assinatura à SEFAZ</td></tr>
<tr><td>74</td><td>13003</td><td colspan="3">SAT/AC</td><td colspan="5">Assinatura fora do padrão informado</td><td>Corrigir dados</td></tr>
<tr><td>75</td><td>13098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>76</td><td>13099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>77</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>78</td><td rowspan="6">AtualizarSoftwareSAT</td><td>14000</td><td colspan="3">SAT/AC</td><td colspan="5">Software Atualizado com Sucesso</td><td>Confirmação de atualização do software do SAT</td></tr>
<tr><td>79</td><td>14001</td><td colspan="3">SAT/AC</td><td colspan="5">Atualização em Andamento</td><td>SAT em processo de Atualização. Aguardar..</td></tr>
<tr><td>80</td><td>14002</td><td colspan="3">SAT/AC</td><td colspan="5">Erro na atualização</td><td>Não foi possível Atualizar o SAT.</td></tr>
<tr><td>81</td><td>14003</td><td colspan="3">SAT/AC</td><td colspan="5">Arquivo de atualização inválido</td><td>Em casos onde o Hash do arquivo de atualização recebido pelo equipamento não for válido.</td></tr>
<tr><td>82</td><td>14098</td><td colspan="3">SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função.</td></tr>
<tr><td>83</td><td>14099</td><td colspan="3">SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>84</td><td></td><td colspan="8">TIMEOUT 30 MINUTOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>85</td><td rowspan="4">ExtrairLogs</td><td colspan="3">15000</td><td>SAT/AC</td><td colspan="5">Transferência completa</td><td>Arquivos de Logs extraídos</td></tr>
<tr><td>86</td><td colspan="3">15001</td><td>SAT/AC</td><td colspan="5">Transferência em andamento</td><td>Aguardar termino de transmissão</td></tr>
<tr><td>87</td><td colspan="3">15098</td><td>SAT/AC</td><td colspan="5">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>88</td><td colspan="3">15099</td><td>SAT/AC</td><td colspan="5">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>89</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>90</td><td rowspan="6">BloquearSAT</td><td colspan="2">16000</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT bloqueado com sucesso.</td><td>Confirmação de bloqueio do SAT.</td></tr>
<tr><td>91</td><td colspan="2">16001</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT já está bloqueado.</td><td>Equipamento SAT já bloqueado.</td></tr>
<tr><td>92</td><td colspan="2">16002</td><td colspan="3">SAT/AC</td><td colspan="4">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível bloquear o Equipamento SAT.</td></tr>
<tr><td>93</td><td colspan="2">16003</td><td colspan="3">SAT/AC</td><td colspan="4">Não existe parametrização de bloqueio disponível. Verifique configurações na SEFAZ</td><td>O contribuinte não configurou o Equipamento SAT para bloqueio na retaguarda</td></tr>
<tr><td>94</td><td colspan="2">16098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>95</td><td colspan="2">16099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>96</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>97</td><td rowspan="6">DesbloquearSAT</td><td colspan="2">17000</td><td colspan="3">SAT/AC</td><td colspan="4">Equipamento SAT desbloqueado com sucesso.</td><td>Confirmação de desbloqueio do SAT</td></tr>
<tr><td>98</td><td colspan="2">17001</td><td colspan="3">SAT/AC</td><td colspan="4">SAT bloqueado pelo contribuinte. Verifique configurações na SEFAZ</td><td>Não foi possível desbloquear o Equipamento SAT. O contribuinte não configurou o Equipamento SAT para bloqueio na retaguarda</td></tr>
<tr><td>99</td><td colspan="2">17002</td><td colspan="3">SAT/AC</td><td colspan="4">SAT bloqueado pela SEFAZ</td><td>Não foi possível desbloquear o Equipamento SAT.</td></tr>
<tr><td>100</td><td colspan="2">17003</td><td colspan="3">SAT/AC</td><td colspan="4">Erro de comunicação<br>com a SEFAZ</td><td>Não foi possível desbloquear o Equipamento SAT.</td></tr>
<tr><td>101</td><td colspan="2">17098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>102</td><td colspan="2">17099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>103</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td colspan="12"></td></tr>
<tr><td>104</td><td rowspan="5"><em>TrocarCodigoDeAtivacao</em></td><td colspan="2">18000</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação alterado com sucesso.</td><td>Confirmação de troca do código de ativação.</td></tr>
<tr><td>105</td><td colspan="2">18001</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação Incorreto.</td><td>Não foi possível alterar o código de ativação.</td></tr>
<tr><td>106</td><td colspan="2">18002</td><td colspan="3">SAT/AC</td><td colspan="4">Código de ativação de emergência Incorreto.</td><td>Não foi possível alterar o código de ativação.</td></tr>
<tr><td>107</td><td colspan="2">18098</td><td colspan="3">SAT/AC</td><td colspan="4">SAT em processamento. Tente novamente.</td><td>Em casos onde o SAT estiver processando outra função</td></tr>
<tr><td>108</td><td colspan="2">18099</td><td colspan="3">SAT/AC</td><td colspan="4">Erro desconhecido</td><td>Informar o administrador.</td></tr>
<tr><td>109</td><td></td><td colspan="8">TIMEOUT 20 SEGUNDOS</td><td colspan="2">Tempo limite para o processamento do comando</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

...”

26\. Anexo 1 (Arquivo: ParametrizacaoDeFabrica.xml, #AR07, campo “servidores”, Pai) , página 215.

Aonde se lê:

“ **Os Arquivos de Parametrização podem conter mais de uma informação para o mesmo campo. Esta funcionalidade é usada para aumentar o grau de disponibilidade aos serviços oferecidos pela SEFAZ.**

**Nestas situações, a prioridade de utilização da informação pelo Equipamento SAT deve seguir a ordem apresentada no arquivo.”**

Leia-se:

“ **Os Arquivos de Parametrização podem conter mais de uma informação para o mesmo campo. Esta funcionalidade é usada para aumentar o grau de disponibilidade aos serviços oferecidos pela SEFAZ.**

**Nestas situações, a prioridade de utilização da informação pelo Equipamento SAT deve seguir a ordem apresentada no arquivo.**

**Ao trocar ou renovar seus arquivos de parametrização, o equipamento SAT-CF-e deve obrigatoriamente seguir as novas configurações disponíveis. Caso um dos itens não seja informado na troca ou renovação do arquivo de parametrização, o equipamento SAT-CF-e deve manter as configurações do arquivo de parametrizações anterior exclusivamente para o item não informado.”**

27\. Anexo 1 (Arquivo: ParametrizacaoDeUso.xml, #DR42, campo “valor”, descrição/observação) , página 213.

Aonde se lê:

“ Valor de Hora no formato “hhmmss” ou da quantidade de cupons armazenados na memória local ”

Leia-se:

“ Valor do intervalo de tempo entre transmissões no formato “hhmmss” ou da quantidade de cupons armazenados na memória local ”

28\. Anexo 1 (Arquivo: ParametrizacaoDeUso.xml, #DR45, campo “valor”, descrição/observação) , página 213.

Aonde se lê:

“ Valor de Hora no formato “hhmmss” ou da quantidade de cupons armazenados na memória local”

Leia-se:

“ Valor do intervalo de tempo entre verificações no formato “hhmmss” ou da quantidade de cupons armazenados na memória local”

29\. Anexo 1 (Arquivo: ParametrizacaoDeUso.xml, #DR49, campo “valor”, descrição/observação) , página 215.

Aonde se lê:

“ Valor de Hora no formato “hhmmss”

Leia-se:

“ Valor do intervalo de tempo entre verificações no formato “hhmmss” ou da quantidade de cupons armazenados na memória local”

30\. Anexo 1 (Arquivo: ParametrizacaoDeBloqueio.xml, #ER28, Campo “valor”, Descrição/Observação) , página 213.

Aonde se lê:

“ **Valor de Hora no formato “hhmmss””**

Leia-se:

“ **Valor do intervalo de tempo entre verificações no formato “hhmmss” ou da quantidade de cupons armazenados na memória local”**

MANUEL DOS ANJOS MARQUES TEIXEIRA
