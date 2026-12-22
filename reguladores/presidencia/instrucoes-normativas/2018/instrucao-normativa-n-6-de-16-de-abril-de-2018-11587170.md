---
titulo: "INSTRUÇÃO NORMATIVA Nº 6, DE 16 DE ABRIL DE 2018"
orgao: "Presidência da República/Casa Civil/Instituto Nacional de Tecnologia da Informação"
tipo: "Instrução Normativa"
numero: "6"
data: 2018-04-16
revogada: null
versao_texto: "publicação original"
publicacao: "DOU de 24/04/2018, seção 1, p. 4"
data_publicacao: 2018-04-24
edicao: "78"
fonte: "https://www.in.gov.br/web/dou/-/instrucao-normativa-n-6-de-16-de-abril-de-2018-11587170"
sha256_html_fonte: 9a80e63e8375d3266916683da87b2e1c232dc65a331aa760c8ef5143f51814e4
baixado_em: 2026-10-27
---
# INSTRUÇÃO NORMATIVA Nº 6, DE 16 DE ABRIL DE 2018

INSTITUTO NACIONAL DE TECNOLOGIADA INFORMAÇÃO

**INSTRUÇÃO NORMATIVA Nº 6, DE 16 DE ABRIL DE 2018**

Inclui o Item 6.4 no DOC-ICP-17.01, referente a requisitos para serviços de confiança de uso de chaves privadas.

**O DIRETOR-PRESIDENTE DO INSTITUTO NACIONAL DE TECNOLOGIA DA INFORMAÇÃO,**no uso das atribuições que lhe foram conferidas pelo inciso VI do art. 9º do anexo I do Decreto nº 8.985, de 8 de fevereiro de 2017, pelo art. 1º da Resolução nº 33, do Comitê Gestor da ICP-Brasil, de 21 de outubro de 2004, resolve:

**Art. 1º** O DOC-ICP-17.01, versão 1.0, passa a vigorar acrescido do item 6.4 com a seguinte redação:

"6.4. Requisitos para serviços de confiança de uso de chaves privadas

6.4.1. Definições para Interface de Serviços de Confiança

Deverá ser utilizado o protocolo TLS, definido pela RFC 5246, para comunicação com serviços de confiança.

Deverá ser utilizado o framework OAuth 2.0 (RFC 6749 e RFC 7636) para implementação da interface aos s erviços de confiança dos PSC.

Adicionalmente, poderá ser implementada outra interface para os serviços de confiança, desde que o PSC proveja o software necessário para possibilitar ao titular o uso das suas chaves privadas de forma segura.

6.4.2. Definições para URI de base para Serviços de Confiança

A URI de base - URI-base - definirá o estilo e formato dos endereços HTTPS de serviços de confiança.

A URI de base conterá número correspondendo à versão de API definida pela ICP-Brasil.

Este documento trata da versão "v0" de API para PSC.

Exemplo de URI-base:

*https://servico.provedor\_de\_servico.com.br/v0/*

Obs.: O endereço*servico.provedor\_de\_servico.com.br*

representa neste exemplo a porção authority da URI em domínio utilizado pelo PSC.

As demais porções de URI presentes neste documento devem ser concatenadas à URI-base.

6.4.3. Autorização e Autenticação para Requisição de Serviços

6.4.3.1. Fluxo básico para Uso de Serviços de Confiança

Seguindo o fluxo de autorização estabelecido pela RFC 6749, o uso de chaves privadas em PSC deverá ser precedido de solicitação bem-sucedida, por parte de aplicações, dos seguintes serviços:

i. Requisição de Código de Autorização

ii. Requisição de Token de Acesso

iii. Serviço de assinatura utilizando chave de usuários:

6.4.3.2. Trânsito de Fatores de Autenticação

As aplicações não deverão coletar fatores de autenticação do usuário. Para este fim, os PSC deverão se comunicar diretamente com equipamento do usuário, previamente identificado e cadastrado junto ao PSC de forma segura.

Excetua-se desta regra o Serviço "Autorização com Credenciais do Titular".

6.4.3.3. Autenticação de Aplicações de Assinatura

Para obter acesso aos serviços de confiança, os PSC deverão implementar obrigatoriamente o Serviço de Cadastro de Aplicação com Certificado ICP Brasil para SSL.

O PSC poderá também implementar Serviços de Confiança Opcionais para Cadastro de Aplicação sem Certificado, Token de Acesso para Aplicações e Manutenção de Aplicações.

Os PSC poderão implementar, para as aplicações, outros métodos de acesso aos seus serviços, desde que os riscos associados sejam avaliados e possibilitem rastreabilidade.

6.4.4. Relação de Serviços de Confiança Disponibilizados por PSC

a) Serviços de Confiança Obrigatórios

i. Código de Autorização

ii. Token de Acesso

iii. Assinatura

iv. Cadastro de Aplicação com Certificado

b) Serviços de Confiança Opcionais

i. Cadastro de Aplicação sem Certificado

ii. Token de Acesso para Aplicação

iii. Manutenção de Aplicação

iv. Autorização com Credenciais do Titular

6.4.5. Detalhamento de Serviços de Confiança Obrigatórios

6.4.5.1. Serviços de Autorização

6.4.5.1.1. Código de Autorização (Authorization Code Request)

Serviço para obter do titular a autorização de uso da sua chave privada.

a) Solicitação

.Path : &lt;URI-base>/oauth/authorize;

.Método HTTPS : GET;

.Parâmetros da requisição: concatenados após o Path como parâmetros http query, usando o formato "application/x-www-form-urlencoded":

.response\_type : obrigatório, valor "code";

.client\_id : obrigatório, deve conter a identificação da aplicação;

.redirect\_uri : opcional, deve ter a URI para redirecionar o usuário de volta para a aplicação de origem. A URI deve estar na lista de URI's autorizadas para a aplicação. Deve ser URL ENCODED. Se não informado, será considerada a primeira URI cadastrada para a aplicação;

.state : opcional, é retornado sem modificações para aplicação de origem;

.*Recomendado. Um valor opaco usado pela aplicação para manter o estado entre a requisição e a resposta. O serviço de autorização incluirá este valor ao redirecionar o módulo do usuário de volta ao endereço da aplicação. Este parâmetro deverá ser usado para prevenir ataques de falsificação de requisições entre sites (cross-site request forgery).*

.lifetime : opcional, indica o tempo de vida desejado para o token a ser gerado. Inteiro, em segundos;

.scope : opcional, se não informado, será considerado "single\_signature".

(ver lista de escopos abaixo). Possíveis valores para o parâmetro:

.**single\_signature**: token que permite a assinatura de apenas um conteúdo (hash), sendo invalidado apos a sua utilização;

.multi\_signature: token que permite a assinatura de multiploshashes em uma única requisicao, sendo invalidado apos a sua utilização;

.signature\_session: token de sessão OAuth que permite várias assinaturas em várias chamadas a API, desde que o token esteja dentro do prazo de validade ou que não tenha sido revogado pela aplicação ou pelo usuário.

.code\_challenge : obrigatório, ver RFC 7636

.code\_challenge\_method : obrigatório, valor "S256" (ver RFC 7636).

b) Resposta da Requisição de Código de Autorização:

É retornado um URI de redirecionamento com dois parâmetros http query, usando o formato "application/x-www-form-urlencoded":

.code : obrigatório, código de autorização gerado pelo PSC, a ser usado na solicitação do token de acesso;

.state : obrigatório caso tenha sido informado na requisição, deverá conter o que foi enviado na requisição.

6.4.5.1.2. Token de Acesso

Após a obtenção de código de autorização, o token de acesso deve ser solicitado com parâmetros no formato "application/x-www-form-urlencoded" .

a) Solicitação

.Path : &lt;URI-base>/oauth/token ;

.Método HTTPS : POST;

.Parâmetros da requisição : formato "application/x-www-formurlencoded"

.grant\_type : obrigatório, valor "authorization\_code";

.client\_id : obrigatório, deve conter a identificação da aplicação;

.client\_secret : opcional, sendo obrigatório se a aplicação não utilizar certificado ICP-Brasil;

.code : deve conter código de autorização retornado do Serviço Código de Autorização como redirect\_uri;

.redirect\_uri : opcional, deve ser igual ao informado no Serviço Código de Autorização;

.code\_verifier : obrigatório, correspondendo a code\_challenge enviado na Requisição de Código de Autorização, ver RFC 7636.

Exemplo:

POST {.../oauth/token} HTTP/1.1

Host: {servidor do PSC}

*Content-Type: application/x-www-form-urlencoded*

*grant\_type=authorization\_code*

*&client\_id=MyApplicationId*

*&client\_secret=123qwe*

*& code=09b30f74d40a7fece1a26cccc97746c364e61022*

*& redirect\_uri=https://idg.receita.fazenda.gov.br*

*& code\_verifier={Verifier}*

b) Resposta da Requisição de Token de Acesso:

.Parâmetros de retorno : formato "application/json;charset=UTF-8"

.access\_token : obrigatório, valor do token de acesso;

.token\_type : obrigatório, valor "Bearer";

.expires\_in : obrigatório, valor inteiro com validade do token em segundos. Não deve ultrapassar o valor 300 (5 minutos);

.scope : opcional, deve ser informado se o escopo retornado for diferente do solicitado pela aplicação.

Exemplo:

*HTTP/1.1 200 OK Content-Type: application/json;charset=UTF-8 Cache-Control: no-store Pragma: no-cache { "access\_token": "b923575f1ced0ee732ee274b2e02784040bd9606", "expires\_in": 300, "token\_type": "Bearer" }*

OBS: Não será permitido o refresh\_token.

6.4.5.2. Assinatura

Os parâmetros com conteúdo a ser assinado e assinaturas deverão conter valores em hexadecimal.

Se o escopo do token permitir apenas uma assinatura (sigle\_signature) e for informado mais de um conteúdo, uma mensagem de erro deve ser retornada.

a) Solicitação

.Path : &lt;URI-base>/oauth/signature

.Método HTTPS : POST

.Cabeçalho :

.Content-type : application/json ;

.Accept : application/json ;

.Authorization : Bearer*access\_token;*

.Parâmetros : formato "application/json;charset=UTF-8" :

.certificate\_alias": identificador da chave ;

.hashes : conjunto com valores a serem assinados. Cada elemento do conjunto conterá:

.id: identificador do conteúdo a ser assinado;

.alias: forma legível do identificador do conteúdo;

.hash: conteúdo a ser assinado

Exemplo

*"certificate\_alias": "cert001abc",*

*"hashes": [{*

*"id": "Signature request ID 1",*

*"alias": "Contrato de aluguel XPTO",*

*"hash": "hash to sign"*

},

{

*"id": "Signature request ID 2",*

*"alias": "Documento do Word",*

*"hash": "hash to sign"*

}

{

*"id": "Signature request ID n",*

*"alias": "Firefox",*

*"hash": "hash to sign"*

}

]}

b) Resposta da Requisição de Assinatura:

.Parâmetros : formato "application/json;charset=UTF-8" :

.status : obrigatório, "success" para sucesso;

.message: obrigatório, mensagem com informações adicionais;

.id : identificador do conteúdo assinado;

.raw\_signature : valor numérico em base64 da assinatura produzida.

Exemplo

{

*"status": "success",*

*"message": "Hashes assinados com sucesso",*

*"signatures": [{*

*"id": "Signature request ID 1",*

*"raw\_signature": "my raw signature base64"*

},

{

*"id": "Signature request ID 2",*

*"raw\_signature": "my raw signature base64"*

},

{

*"id": "Signature request ID n",*

*"raw\_signature": "my raw signature base64"*

}]}

6.4.5.4. Cadastro de Aplicação com Certificado

Serviço para cadastro de uma aplicação junto ao PSC, sendo que a aplicação utilizará um certificado SSL ICP-Brasil para assinar os dados enviados, substituindo neste caso o Serviço de Cadastro de Aplicação.

a) Solicitação

.Path : &lt;URI-base>/oauth/application\_cert

.Método HTTPS: POST

.Cabeçalho :

.Content-type : application/json ;

.Accept : application/json ;

.Parâmetros : formato "application/json;charset=UTF-8" :

.signed\_info, estrutura de dados assinada com certificado SSL ICPBrasil, contendo:

.name, obrigatório, nome da aplicação;

.comments, obrigatório, descrição da aplicação;

.redirect\_uris, obrigatório, URI's autorizadas para redirecionamento (para serviços de requisição de autorização). Devem ser oriundas da URL Base do certificado de equipamento apresentado, sendo vedada a utilização de fragments;

b) Resposta do Serviço de Cadastro de Aplicação com Certificado

.Parâmetros : formato "application/json;charset=UTF-8" :

.status, obrigatório, "success" para sucesso;

.message,*obrigatório, mensagem com informações adicionais.*

*Exemplo:*

{

.*"status": "success",*

.*"message": "Aplicacao cadastrada com sucesso"*

}

6.4.6.2. Serviços de Manutenção de Cadastro de Aplicação Serviço para manutenção das informações armazenadas de uma aplicação no PSC.

É obrigatório para todas as aplicações que utilizarem serviços de autorização não identificadas por certificados ICP-Brasil para SSL.

6.4.6.2.1. Token de Acesso para Aplicação Requisição para que uma aplicação obtenha token de acesso para manutenção de seu cadastro junto ao PSC.

a) Solicitação

.Método HTTPS : POST;

.Path : &lt;URI-base>/oauth/client\_token ;

.Parâmetros da requisição: concatenados após o Path como parâmetros http query, usando o formato "application/x-www-form-urlencoded":

.grant\_type, obrigatório, valor "client\_credentials";

.client\_id, obrigatório, deve conter a identificação da aplicação;

.client\_secret, obrigatório se a aplicação não utilizar certificado SSL ICP-Brasil;

.lifetime, opcional, validade desejada para o token a ser gerado, deve conter valor Inteiro, em segundos.

Exemplo

*POST {.../oauth/client\_token} HTTP/1.1*

*Host: {servidor do PSC}*

*Content-Type: application/x-www-form-urlencoded*

*client\_id=Identificacao\_aplicacao*

*&client\_secret=123qwe*

*&grant\_type=client\_credentials*

*&lifetime=900*

b) Resposta da Requisição de Token de Acesso para Aplicações:

.Parâmetros de retorno : formato "application/json;charset=UTF-8" :

.access\_token, obrigatório, valor do token de acesso;

.oken\_type, obrigatório, valor "Bearer";

.expires\_in, opcional, validade do token em segundos.

Exemplo:

{

*"access\_token": "b923575f1ced0ee732ee274b2e02784040bd9606",*

*"expires\_in": 7200, "*

*token\_type": "Bearer"*

}

6.4.6.2.2. Manutenção de Aplicação

Serviço para atualização de informações de uma aplicação. Requer um token de acesso para aplicações, enviado no parâmetro de cabeçalho "Authorization" .

a) Solicitação

.Path : &lt;URI-base>/oauth/client\_maintenance ;

.Método HTTPS : PUT ;

.Cabeçalho :

.Content-type : application/json ;

.Accept : application/json ;

.Authorization : Bearer*access\_token ("Bearer" concatenado espaço e access\_token);*

.Parâmetros : formato "application/json;charset=UTF-8" :

.client\_id, obrigatório, CNPJ base da aplicacao (antes da "/");

.client\_secret, opcional, nova senha da aplicacao;

.name, opcional, nome da aplicação;

.comments, opcional, observações gerais de uso da aplicação;

.redirect\_uris, opcional, URI's autorizadas para redirecionamento (para requisição de código de autorização).

Exemplo:

{

*"client\_id": "(CNPJ da aplicacao)",*

*"client\_secret": "(Senha/Segredo da aplicacao)",*

*"name": "(Nome/Descricao da aplicacao)",*

*"comments": "(Observacoes gerais de uso da aplicacao)",*

*"redirect\_uris": [*

*"URI 1 pre cadastrada para redirecionamento",*

*"URI 2 pre cadastrada para redirecionamento",*

*"URI N pre cadastrada para redirecionamento"*

]}

b) Resposta da Requisição de Manutenção de Aplicações

.Parâmetros de retorno : formato "application/json;charset=UTF-8" :

.status, obrigatório, "success" para sucesso;

.message, obrigatório, mensagem com informações adicionais.

Exemplo :

{

*"status": "success",*

*"message": "Aplicacao atualizada com sucesso"*

}

6.4.6.3. Autorização com Credenciais do Titular Serviço para obter do titular autorização de uso da sua chave privada, com solicitação de fatores de autenticação.

No mínimo um fator de autenticação obtido deve ser válido para uma única solicitação de autorização (OTP- one-time password).

Os fatores de autenticação deverão ter seus valores concatenados e enviados no parâmetro "password".

a) Solicitação

.Path : &lt;URI-base>/oauth/pwd\_authorize ;

.Método HTTPS : POST ;

.Cabeçalho :

.Content-type : application/json ;

.Accept : application/json ;

.Parâmetros : formato "application/json;charset=UTF-8" :

.grant\_type, obrigatório, valor "password";

.client\_id, obrigatório, identificação da aplicação;

.client\_secret, opcional, sendo obrigatório apenas quando a aplicação não utilizar certificado ICP-Brasil;

.username, obrigatório, identificação do usuário por meio de CPF ou CNPJ;

.password, obrigatório, valor da concatenação de fatores de autenticação informadas pelo usuário;

.lifetime, opcional, indica o tempo de vida desejado para o token a ser gerado, valor inteiro, em segundos. Não deve ultrapassar o valor 300 (5minutos);

.scope, opcional, se não informado será considerado "single\_signature". (ver lista de escopos para Serviço de Código de Autorização).

Exemplo:

{

"*client\_id": "MyApplicationId",*

*"client\_secret": "123qwe","username": "0660457192",*

*"password": "123456SENHA",*

*"grant\_type": "password",*

*"scope": "single\_signature",*

*"lifetime": 900*

}

b) Resposta da Requisição de Manutenção de Aplicações

.Parâmetros de retorno : formato "application/json;charset=UTF-8" :

.access\_token, obrigatório, valor do token de acesso;

.token\_type, obrigatório, valor "Bearer";

.expires\_in, obrigatório, validade do token em segundos. Não deve ultrapassar o valor 300 (5 minutos);

.scope, opcional, informado apenas se o escopo retornado for diferente do solicitado pela aplicação.

Exemplo:{

*"access\_token":*

*"b923575f1ced0ee732ee274b2e02784040bd9606",*

*"expires\_in": 300,*

*"token\_type": "Bearer"*

}" (NR)

**Art. 2º** Aprovar a versão 1.1 do documento DOC-ICP-17.01 - PROCEDIMENTOS OPERACIONAIS MÍNIMOS PARA OS PRESTADORES DE SERVIÇO DE CONFIANÇA DA ICP-BRASIL.

**§ 1º** As demais cláusulas do referido documento, na sua versão imediatamente anterior, integram a presente versão e mantêm-se válidas.

**§ 2º** O documento referido no caput encontra-se disponibilizado, em sua totalidade, no sítiohttp://www.iti.gov.br.

**Art. 3º** Esta Instrução Normativa entra em vigor na data de sua publicação.

GASTÃO JOSÉ DE OLIVEIRA RAMOS
