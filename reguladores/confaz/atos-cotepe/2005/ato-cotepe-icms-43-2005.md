---
titulo: "Ato COTEPE/ICMS nº 43, de 15 de setembro de 2005"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "43"
data: 2005-09-15
ementa: "Dá nova redação a dispositivos do Ato COTEPE/ICMS 17/04, que dispõe sobre especificações técnicas para geração do arquivo eletrônico."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 22.09.05."
data_publicacao: "2005-09-22"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2005/ac043_05"
sha256_html_fonte: "e7fafc2dab20679f6fad1e6a4b52c40ef780ae9dc6ff2dfaf46e208bd50576ef"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 43, de 15 de setembro de 2005

ATO COTEPE/ICMS Nº 43/05, DE 15 DE SETEMBRO DE 2005.

· Publicado no DOU de 22.09.05.

Dá nova redação a dispositivos do Ato COTEPE/ICMS 17/04, que dispõe sobre especificações técnicas para geração do arquivo eletrônico.

**O Secretário Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão Técnica Permanente do ICMS - COTEPE/ICMS , na sua 122ª reunião ordinária realizada nos dias 13 a 15 de setembro de 2005, resolveu:

**Art. 1º** O item 5.2 do Ato COTEPE/ICMS 17/04 , de 29 de março de 2004, passa a vigorar com a seguinte redação:

“5.2 – Sendo obrigatória a geração do registro, considerando o disposto nos itens 7.3.1.1, 7.4.1.1, 7.5.1.1, 7.6.1.1, 7.7.1.1, 7.8.1.1, 7.10.1.1, 7.14.1.1, 7.15.1.1 e 7.16.1.1, e não houver informação relativa ao tipo de registro, deverá ser gerado apenas um registro do respectivo tipo devendo:

5.2.1 – conter a informação dos quatro primeiros campos do registro, de modo a identificar o ECF;

5.2.2 – observar o disposto nos itens 3.1 e 3.2 para os demais campos do registro;”.

**Art. 2º** O item 7.15 do Ato COTEPE/ICMS 17/04 de 29 de março de 2004, passa a vigorar com a seguinte redação:

“7.15 - REGISTRO TIPO E15 – DETALHE DO CUPOM FISCAL, DA NOTA FISCAL DE VENDA A CONSUMIDOR OU DO BILHETE DE PASSAGEM

<table>
<tr><td>Nº</td><td>Denominação do Campo</td><td>Conteúdo</td><td>Tamanho</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>01</td><td>Tipo</td><td>“E15”</td><td>03</td><td>1</td><td>3</td><td>X</td></tr>
<tr><td>02</td><td>Número de fabricação</td><td>Número de fabricação do ECF</td><td>20</td><td>4</td><td>23</td><td>X</td></tr>
<tr><td>03</td><td>MF adicional</td><td>Letra indicativa de MF adicional</td><td>01</td><td>24</td><td>24</td><td>X</td></tr>
<tr><td>04</td><td>Modelo</td><td>Modelo do ECF</td><td>20</td><td>25</td><td>44</td><td>X</td></tr>
<tr><td>05</td><td>Número do usuário</td><td>Número de ordem do usuário do ECF</td><td>02</td><td>45</td><td>46</td><td>N</td></tr>
<tr><td>06</td><td>COO (Contador de Ordem de Operação)</td><td>Número do COO relativo ao respectivo documento</td><td>06</td><td>47</td><td>52</td><td>N</td></tr>
<tr><td>07</td><td>CCF, CVC ou CBP, conforme o documento emitido</td><td>Número do contador do respectivo documento emitido</td><td>06</td><td>53</td><td>58</td><td>N</td></tr>
<tr><td>08</td><td>Número do item</td><td>Número do item registrado no documento</td><td>03</td><td>59</td><td>61</td><td>N</td></tr>
<tr><td>09</td><td>Código do Produto ou Serviço</td><td>Código do produto ou serviço registrado no documento.</td><td>14</td><td>62</td><td>75</td><td>X</td></tr>
<tr><td>10</td><td>Descrição</td><td>Descrição do produto ou serviço constante no Cupom Fiscal</td><td>100</td><td>76</td><td>175</td><td>X</td></tr>
<tr><td>11</td><td>Quantidade</td><td>Quantidade comercializada, sem a separação das casas decimais.</td><td>07</td><td>176</td><td>182</td><td>N</td></tr>
<tr><td>12</td><td>Unidade</td><td>Unidade de medida</td><td>03</td><td>183</td><td>185</td><td>X</td></tr>
<tr><td>13</td><td>Valor unitário</td><td>Valor unitário do produto ou serviço, sem a separação das casas decimais.</td><td>08</td><td>186</td><td>193</td><td>N</td></tr>
<tr><td>14</td><td>Desconto sobre item</td><td>Valor do desconto incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>194</td><td>201</td><td>N</td></tr>
<tr><td>15</td><td>Acréscimo sobre item</td><td>Valor do acréscimo incidente sobre o valor do item, com duas casas decimais.</td><td>08</td><td>202</td><td>209</td><td>N</td></tr>
<tr><td>16</td><td>Valor total líquido</td><td>Valor total líquido do item, com duas casas decimais.</td><td>14</td><td>210</td><td>223</td><td>N</td></tr>
<tr><td>17</td><td>Totalizador parcial</td><td>Código do Totalizador relativo ao produto ou serviço conforme tabela abaixo.</td><td>05</td><td>224</td><td>228</td><td>X</td></tr>
<tr><td>18</td><td>Indicador de Cancelamento</td><td>Informar “S” ou “N”, conforme tenha ocorrido ou não, o cancelamento total do item no documento. Informar “P” quando ocorrer o cancelamento parcial do item.</td><td>01</td><td>229</td><td>229</td><td>X</td></tr>
<tr><td>19</td><td>Quantidade cancelada</td><td>Quantidade cancelada, no caso de cancelamento parcial de item, sem a separação das casas decimais.</td><td>07</td><td>230</td><td>236</td><td>N</td></tr>
<tr><td>20</td><td>Valor cancelado</td><td>Valor cancelado, no caso de cancelamento parcial de item.</td><td>13</td><td>237</td><td>249</td><td>N</td></tr>
</table>

7.15.1 – OBSERVAÇÕES:

7.15.1.1 – Este registro deverá ser criado somente no caso de ECF dotado de Memória de Fita-detalhe (MFD);

7.15.1.2 – Deve ser criado um registro tipo E16 para cada item (produto ou serviço) registrado no documento emitido pelo ECF;

7.15.1.3 – Campo 05 - no caso de ECF que contenha registro de mais de um usuário do equipamento, o número do usuário do ECF deve corresponder ao contribuinte, informado no registro tipo E04, a que se refere o respectivo documento;

7.15.1.4 - Campo 10 - Deve conter os primeiros cem caracteres da descrição do produto ou serviço constante no documento;

7.15.1.5 – Campo 17 - vide tabela do subitem 7.13.1.3;

7.15.1.6 – Campo 19 - Informar a quantidade cancelada somente quando ocorrer o cancelamento parcial do item;

7.15.1.7 – Campo 20 - Informar o valor cancelado somente quando ocorrer o cancelamento parcial do item.”.

**Art. 3º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União.”.

Brasília, DF, 15 de setembro de 2005.

Manuel dos Anjos Marques Teixeira

Secretário-Executivo do CONFAZ
