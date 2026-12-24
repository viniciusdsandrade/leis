---
titulo: "Convênio ICMS nº 131, de 9 de dezembro de 2016"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "131"
data: 2016-12-09
ementa: "Altera o Convênio ICMS 128/12, que autoriza os Estados e o Distrito Federal a adotar os procedimentos relativos à emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes concessionários de serviço público de distribuição de gás canalizado."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 15.12.16, pelo Despacho 214/16."
data_publicacao: "2016-12-15"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2016/CV131_16"
sha256_html_fonte: "bc7d0fb824ff9632d668288f0a1024fd714993927d5ebe7c5acd2557aee3109f"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 131, de 9 de dezembro de 2016

CONVÊNIO ICMS 131, DE 9 DE DEZEMBRO DE 2016

Publicado no DOU de 15.12.16, pelo Despacho 214/16.

Altera o Convênio ICMS 128/12, que autoriza os Estados e o Distrito Federal a adotar os procedimentos relativos à emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes concessionários de serviço público de distribuição de gás canalizado.

**O Conselho Nacional de Política Fazendária - CONFAZ,** na sua 163ª Reunião Ordinária, realizada em Palmas, TO, no dia 9 de dezembro de 2016, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte

**C O N V Ê N I O**

**Cláusula primeira** Os subitens a seguir indicados do Anexo Único do Convênio ICMS 128/12, de 17 de dezembro de 2012, passam a vigorar com as seguintes redações:

“4.1.3. Tamanho do registro: 425 bytes para o arquivo MESTRE DE DOCUMENTO FISCAL, 287 bytes para o arquivo de DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL, 331 bytes para o arquivo ITEM DE DOCUMENTO FISCAL e 797 bytes para o arquivo CONTROLE E IDENTIFICAÇÃO, acrescidos de CR/LF (Carriage Return/Line Feed) ao final de cada registro;”;

“4.1.5. Codificação: ASCII - ISSO 8859-1 (Latin-1).”;

“4.4.1. Os arquivos deverão ser gerados mensalmente, contendo todas as informações constantes dos documentos fiscais emitidos no mês. Em razão da grande quantidade de informações a serem apresentadas, os arquivos deverão ser divididos em volumes contendo 100 (cem) mil documentos fiscais, caso sejam apresentados em CD-R ou volumes contendo 1 (um) milhão de documentos fiscais, caso sejam apresentados em DVD-R. Assim, se determinado contribuinte emitir 4.513.091 Contas de fornecimento de gás canalizado, em determinado mês, o contribuinte deverá apresentar as informações referentes aos documentos fiscais emitidos em DVD-R, conforme critério do item 4.1.1, devendo os arquivos, previstos no item 3.2, serem gerados em 5 volumes, com os quatros primeiros contendo informações de 1 milhão de documentos fiscais e o último contendo as informações dos 513.091 documentos fiscais restantes.”;

“4.5.1. Os arquivos serão identificados no formato:

<table>
<tr><td colspan="8">Nome do Arquivo</td><td></td><td>Extensão</td></tr>
<tr><td>UU</td><td>CCCCCCCCCCCCCC</td><td>MM</td><td>SSS</td><td>AA</td><td>MM</td><td>Snn</td><td>T</td><td>..</td><td>VVV</td></tr>
<tr><td>UF</td><td>CNPJ</td><td>Modelo</td><td>Série</td><td>Ano</td><td>Mês</td><td>Status</td><td>Tipo</td><td></td><td>Volume</td></tr>
</table>

“4.6.1.2. ITEM DE DOCUMENTO FISCAL - conterá todos os itens de fornecimentos de gás canalizado que compõem o valor total de cada um dos documentos fiscais informados no arquivo MESTRE DE DOCUMENTO FISCAL. Deverá ser informado pelo menos um item para cada registro do arquivo MESTRE DE DOCUMENTO FISCAL;”;

“4.7.2.1. O segundo CD, do total de 3 (três), contendo Arquivos Mestre de Documento Fiscal e Controle e Identificação das Notas Fiscais de gás canalizado, série 2, números 000.100.001 a 000.200.000 , período de apuração: setembro de 1999, Status da apresentação: Normal, pelo contribuinte Nonononono S/A, inscrição estadual 111.111.111.111:

Registro Fiscal - Convênio ICMS XX/03

Contribuinte: Nonononono S/A

Insc.Estadual: 111.111.111.111

Arquivos: Mestre e Controle

Documento Fiscal: NFST, série 2

Numeração: 000.100.001 a 000.200.000

Período de apuração: 09/1999

Status da apresentação: Normal

CD: 002 de 003

“;

“5.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, classificadas pelo número do documento fiscal, em ordem crescente:

<table>
<tr><td rowspan="2">Nº</td><td rowspan="2">Conteúdo</td><td rowspan="2">Tam.</td><td colspan="2">Posição</td><td rowspan="2">Formato</td></tr>
<tr><td>Inicial</td><td>Final</td></tr>
<tr><td>1</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>2</td><td>IE</td><td>14</td><td>15</td><td>28</td><td>X</td></tr>
<tr><td>3</td><td>Razão Social</td><td>35</td><td>29</td><td>63</td><td>X</td></tr>
<tr><td>4</td><td>UF</td><td>2</td><td>64</td><td>65</td><td>X</td></tr>
<tr><td>5</td><td>Classe de Consumo</td><td>1</td><td>66</td><td>66</td><td>N</td></tr>
<tr><td>6</td><td>Fase ou Tipo de Utilização</td><td>1</td><td>67</td><td>67</td><td>N</td></tr>
<tr><td>7</td><td>Grupo de Tensão</td><td>2</td><td>68</td><td>69</td><td>N</td></tr>
<tr><td>8</td><td>Código de Identificação do consumidor ou assinante</td><td>12</td><td>70</td><td>81</td><td>X</td></tr>
<tr><td>9</td><td>Data de emissão</td><td>8</td><td>82</td><td>89</td><td>N</td></tr>
<tr><td>10</td><td>Modelo</td><td>2</td><td>90</td><td>91</td><td>N</td></tr>
<tr><td>11</td><td>Série</td><td>3</td><td>92</td><td>94</td><td>X</td></tr>
<tr><td>12</td><td>Número</td><td>9</td><td>95</td><td>103</td><td>N</td></tr>
<tr><td>13</td><td>Código de Autenticação Digital do documento fiscal</td><td>32</td><td>104</td><td>135</td><td>X</td></tr>
<tr><td>14</td><td>Valor Total (com 2 decimais)</td><td>12</td><td>136</td><td>147</td><td>N</td></tr>
<tr><td>15</td><td>BC ICMS (com 2 decimais)</td><td>12</td><td>148</td><td>159</td><td>N</td></tr>
<tr><td>16</td><td>ICMS destacado (com 2 decimais)</td><td>12</td><td>160</td><td>171</td><td>N</td></tr>
<tr><td>17</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>12</td><td>172</td><td>183</td><td>N</td></tr>
<tr><td>18</td><td>Outros valores (com 2 decimais)</td><td>12</td><td>184</td><td>195</td><td>N</td></tr>
<tr><td>19</td><td>Situação do documento</td><td>1</td><td>196</td><td>196</td><td>X</td></tr>
<tr><td>20</td><td>Ano e Mês de referência de apuração</td><td>4</td><td>197</td><td>200</td><td>N</td></tr>
<tr><td>21</td><td>Referência ao item da NF</td><td>9</td><td>201</td><td>209</td><td>N</td></tr>
<tr><td>22</td><td>Número da unidade consumidora</td><td>12</td><td>210</td><td>221</td><td>X</td></tr>
<tr><td>23</td><td>Indicação do tipo de informação contida no campo 1</td><td>1</td><td>222</td><td>222</td><td>N</td></tr>
<tr><td>24</td><td>Tipo de cliente</td><td>2</td><td>223</td><td>224</td><td>N</td></tr>
<tr><td>25</td><td>Subclasse de consumo</td><td>2</td><td>225</td><td>226</td><td>N</td></tr>
<tr><td>26</td><td>Número do terminal telefônico principal</td><td>12</td><td>227</td><td>238</td><td>X</td></tr>
<tr><td>27</td><td>CNPJ do emitente</td><td>14</td><td>239</td><td>252</td><td>N</td></tr>
<tr><td>28</td><td>Número ou código da fatura comercial</td><td>20</td><td>253</td><td>272</td><td>X</td></tr>
<tr><td>29</td><td>Valor total da fatura comercial</td><td>12</td><td>273</td><td>284</td><td>N</td></tr>
<tr><td>30</td><td>Data de leitura anterior</td><td>8</td><td>285</td><td>292</td><td>N</td></tr>
<tr><td>31</td><td>Data de leitura atual</td><td>8</td><td>293</td><td>300</td><td>N</td></tr>
<tr><td>32</td><td>Brancos - reservado para uso futuro</td><td>50</td><td>301</td><td>350</td><td>X</td></tr>
<tr><td>33</td><td>Brancos - reservado para uso futuro</td><td>8</td><td>351</td><td>358</td><td>N</td></tr>
<tr><td>34</td><td>Informações adicionais</td><td>30</td><td>359</td><td>388</td><td>X</td></tr>
<tr><td>35</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>389</td><td>393</td><td>X</td></tr>
<tr><td>36</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>394</td><td>425</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>425</td><td></td><td></td><td></td></tr>
</table>

“;

“5.2.1.5. Campo 05 - Preencher com zeros;”;

“5.2.2.3. Campo 11 - Informar a série do documento fiscal, que deverá conter, no mínimo, uma letra não acentuada, ou um algarismo de 1 a 9 e ter seu preenchimento iniciado a partir da esquerda (exemplo: “A “, e não “ A”), observando o seguinte:”;

“5.2.2.5. Campo 13 - Informar o código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.3 de 128 bits na cadeia de caracteres formada pelos campos 01, 12, 14, 15, 16, 09 e 27, nessa ordem, respeitando o tamanho previsto do campo, assim como os brancos e zeros de preenchimento.”;

“5.2.3.5. Campo 18 - Informar os outros valores constantes do documento fiscal, com 2 decimais. Neste campo devem ser informados as multas e juros, tributos que não compõe a BC do ICMS, cobrança de terceiros, mercadorias ou serviços com ICMS diferido, e quaisquer outros valores, ainda que estranho à tributação do ICMS.”;

“5.2.4.1. Campo 19 - Informar a situação do documento. Este campo deve ser preenchido com:”;

“5.2.4.5. Campo 23 - Identificar o tipo de informação contida no campo 1, preenchendo com o dígito “1” se o conteúdo for um CNPJ ou com o dígito “2” se o conteúdo for um CPF. Em se tratando de pessoa jurídica não obrigada à inscrição no CNPJ, preencher com o dígito “3”, se for pessoa física não obrigada ao CPF, preencher com o dígito “4”;

5.2.4.6. Campo 24 - Em se tratando de nota fiscal modelo 6, informar o tipo de cliente, conforme a tabela 11.8.1. Em se tratando de Nota Fiscal de Serviço de Fornecimento de gás canalizado, modelo 21, informar o tipo de cliente, conforme a tabela 11.8.2.

5.2.4.7. Campo 26 - Preencher com brancos.”;

“5.2.5. Outras informações complementares aos itens 5.2.1, 5.2.2, 5.2.3 e 5.2.4:”;

“6.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, classificadas pelo número do documento fiscal e número de item, em ordem crescente:

<table>
<tr><td rowspan="2">Nº</td><td rowspan="2">Conteúdo</td><td rowspan="2">Tam.</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td>Inicial</td><td>Final</td><td></td></tr>
<tr><td>1</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>2</td><td>UF</td><td>2</td><td>15</td><td>16</td><td>X</td></tr>
<tr><td>3</td><td>Classe do Consumo ou Tipo de Assinante</td><td>1</td><td>17</td><td>17</td><td>N</td></tr>
<tr><td>4</td><td>Fase ou Tipo de Utilização</td><td>1</td><td>18</td><td>18</td><td>N</td></tr>
<tr><td>5</td><td>Grupo de Tensão</td><td>2</td><td>19</td><td>20</td><td>N</td></tr>
<tr><td>6</td><td>Data de Emissão</td><td>8</td><td>21</td><td>28</td><td>N</td></tr>
<tr><td>7</td><td>Modelo</td><td>2</td><td>29</td><td>30</td><td>N</td></tr>
<tr><td>8</td><td>Série</td><td>3</td><td>31</td><td>33</td><td>X</td></tr>
<tr><td>9</td><td>Número</td><td>9</td><td>34</td><td>42</td><td>N</td></tr>
<tr><td>10</td><td>CFOP</td><td>4</td><td>43</td><td>46</td><td>N</td></tr>
<tr><td>11</td><td>Nº de ordem do Item</td><td>3</td><td>47</td><td>49</td><td>N</td></tr>
<tr><td>12</td><td>Código do item</td><td>10</td><td>50</td><td>59</td><td>X</td></tr>
<tr><td>13</td><td>Descrição do item</td><td>40</td><td>60</td><td>99</td><td>X</td></tr>
<tr><td>14</td><td>Código de classificação do item</td><td>4</td><td>100</td><td>103</td><td>N</td></tr>
<tr><td>15</td><td>Unidade</td><td>6</td><td>104</td><td>109</td><td>X</td></tr>
<tr><td>16</td><td>Quantidade contratada (com 3 decimais)</td><td>12</td><td>110</td><td>121</td><td>N</td></tr>
<tr><td>17</td><td>Quantidade medida (com 3 decimais)</td><td>12</td><td>122</td><td>133</td><td>N</td></tr>
<tr><td>18</td><td>Total (com 2 decimais)</td><td>11</td><td>134</td><td>144</td><td>N</td></tr>
<tr><td>19</td><td>Desconto / Redutores (com 2 decimais)</td><td>11</td><td>145</td><td>155</td><td>N</td></tr>
<tr><td>20</td><td>Acréscimos e Despesas Acessórias (com 2 decimais)</td><td>11</td><td>156</td><td>166</td><td>N</td></tr>
<tr><td>21</td><td>BC ICMS (com 2 decimais)</td><td>11</td><td>167</td><td>177</td><td>N</td></tr>
<tr><td>22</td><td>ICMS (com 2 decimais)</td><td>11</td><td>178</td><td>188</td><td>N</td></tr>
<tr><td>23</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>11</td><td>189</td><td>199</td><td>N</td></tr>
<tr><td>24</td><td>Outros valores (com 2 decimais)</td><td>11</td><td>200</td><td>210</td><td>N</td></tr>
<tr><td>25</td><td>Alíquota do ICMS (com 2 decimais)</td><td>4</td><td>211</td><td>214</td><td>N</td></tr>
<tr><td>26</td><td>Situação</td><td>1</td><td>215</td><td>215</td><td>X</td></tr>
<tr><td>27</td><td>Ano e Mês de referência de apuração</td><td>4</td><td>216</td><td>219</td><td>X</td></tr>
<tr><td>28</td><td>Número do Contrato</td><td>15</td><td>220</td><td>234</td><td>X</td></tr>
<tr><td>29</td><td>Quantidade faturada (com 3 decimais)</td><td>12</td><td>235</td><td>246</td><td>N</td></tr>
<tr><td>30</td><td>Tarifa Aplicada / Preço Médio Efetivo (com 6 decimais)</td><td>11</td><td>247</td><td>257</td><td>N</td></tr>
<tr><td>31</td><td>Alíquota PIS/PASEP (com 4 decimais)</td><td>6</td><td>258</td><td>263</td><td>N</td></tr>
<tr><td>32</td><td>PIS/PASEP (com 2 decimais)</td><td>11</td><td>264</td><td>274</td><td>N</td></tr>
<tr><td>33</td><td>Alíquota COFINS (com 4 decimais)</td><td>6</td><td>275</td><td>280</td><td>N</td></tr>
<tr><td>34</td><td>COFINS (com 2 decimais)</td><td>11</td><td>281</td><td>291</td><td>N</td></tr>
<tr><td>35</td><td>Indicador de Desconto Judicial</td><td>1</td><td>292</td><td>292</td><td>X</td></tr>
<tr><td>36</td><td>Tipo de Isenção/Redução de Base de Cálculo</td><td>2</td><td>293</td><td>294</td><td>N</td></tr>
<tr><td>37</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>295</td><td>299</td><td>X</td></tr>
<tr><td>38</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>300</td><td>331</td><td>X</td></tr>
<tr><td></td><td><strong>Total</strong></td><td>331</td><td></td><td></td><td></td></tr>
</table>

“;

“6.2.2.3. Campo 08 - Informar a série do documento fiscal conforme informado no item 5.2.2.3, campo 11, do registro Mestre;”;

“6.2.3.3. Campo 12 - Informar o código do item atribuído pelo contribuinte;

6.2.3.4. Campo 13 - Informar a descrição do fornecimento ou serviço do item. A descrição deverá detalhada, clara e objetiva de forma que seja possível a correta e perfeita identificação do item, sendo vedadas descrições genéricas.

6.2.3.5. Campo 14 - Informar o código da classificação do item do documento fiscal conforme tabela 11.1;”;

“6.2.3.7. Campo 16 - Preencher com brancos;

6.2.3.8. Campo 17 - Preencher com brancos.”;

“6.2.4.2. Campo 19 - Preencher com zeros. Os descontos concedidos e outros redutores devem ser lançados individualmente como itens distintos do documento fiscal, com a descrição clara de sua natureza, inclusive com menção a que item o desconto ou redutor se refere;

6.2.4.3. Campo 20 - Preencher com zeros. Os acréscimos e outras despesas acessórias devem ser lançados individualmente como itens distintos do documento fiscal, com descrição clara de sua natureza, inclusive com menção a que item o acréscimo ou despesa se refere, quando for o caso;”;

“6.2.4.7. Campo 24 - Informar os outros valores do item, com 2 decimais. Neste campo devem ser informados as multas e juros, tributos que não compõe a BC do ICMS, cobrança de terceiros, mercadorias ou serviços com ICMS diferido, e quaisquer outros valores, ainda que estranhos à tributação do ICMS, constantes do documento fiscal;”;

“6.2.5.1 Campo 26 - Informar a situação do item com a mesma situação informada no campo 19 do registro Mestre (item 5.2.4.1);”;

“6.2.5.3. Campo 28 - Preencher com brancos;

6.2.5.4. Campo 29 - Informar a quantidade de serviço faturado do item com 3 decimais.”;

“7.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, devendo ser apresentado um registro para cada documento fiscal contido no Arquivo MESTRE DE DOCUMENTO FISCAL, classificados pelo número do documento fiscal, em ordem crescente:

<table>
<tr><td rowspan="2">Nº</td><td rowspan="2">Conteúdo</td><td rowspan="2">Tam.</td><td colspan="2">Posição</td><td rowspan="2">Formato</td></tr>
<tr><td>Inicial</td><td>Final</td></tr>
<tr><td>1</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>2</td><td>IE</td><td>14</td><td>15</td><td>28</td><td>X</td></tr>
<tr><td>3</td><td>Razão Social</td><td>35</td><td>29</td><td>63</td><td>X</td></tr>
<tr><td>4</td><td>Logradouro</td><td>45</td><td>64</td><td>108</td><td>X</td></tr>
<tr><td>5</td><td>Número</td><td>5</td><td>109</td><td>113</td><td>N</td></tr>
<tr><td>6</td><td>Complemento</td><td>15</td><td>114</td><td>128</td><td>X</td></tr>
<tr><td>7</td><td>CEP</td><td>8</td><td>129</td><td>136</td><td>N</td></tr>
<tr><td>8</td><td>Bairro</td><td>15</td><td>137</td><td>151</td><td>X</td></tr>
<tr><td>9</td><td>Município</td><td>30</td><td>152</td><td>181</td><td>X</td></tr>
<tr><td>10</td><td>UF</td><td>2</td><td>182</td><td>183</td><td>X</td></tr>
<tr><td>11</td><td>Telefone de contato</td><td>12</td><td>184</td><td>195</td><td>X</td></tr>
<tr><td>12</td><td>Código de identificação do consumidor ou assinante</td><td>12</td><td>196</td><td>207</td><td>X</td></tr>
<tr><td>13</td><td>Número da unidade consumidora</td><td>12</td><td>208</td><td>219</td><td>X</td></tr>
<tr><td>14</td><td>UF de entrega do gás canalizado</td><td>2</td><td>220</td><td>221</td><td>X</td></tr>
<tr><td>15</td><td>Data de emissão</td><td>8</td><td>222</td><td>229</td><td>N</td></tr>
<tr><td>16</td><td>Modelo</td><td>2</td><td>230</td><td>231</td><td>N</td></tr>
<tr><td>17</td><td>Série</td><td>3</td><td>232</td><td>234</td><td>X</td></tr>
<tr><td>18</td><td>Número</td><td>9</td><td>235</td><td>243</td><td>N</td></tr>
<tr><td>19</td><td>Código do Município</td><td>7</td><td>244</td><td>250</td><td>N</td></tr>
<tr><td>20</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>251</td><td>255</td><td>X</td></tr>
<tr><td>21</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>256</td><td>287</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>287</td><td></td><td></td><td></td></tr>
</table>

“;

“7.2.1.9. Campo 09 - Informar o Município do endereço, de acordo com a tabela de municípios elaborada pelo Instituto Brasileiro de Geografia e Estatística - IBGE;”;

“7.2.1.11. Campo 11 - Informar a localidade de registro e o número do telefone de contato no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN” o número de identificação do terminal/aparelho telefônico. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”;”;

“7.2.1.13. Campo 13 - Informar o número da conta de consumo informado no campo 22 do registro Mestre (item 5.2.4.4);”;

“7.2.2.1. Campo 20 - Brancos, reservado para uso futuro;

7.2.2.2. Campo 21 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.3) de 128 bits na cadeia de caracteres formada pelos campos 01 a 20.”;

“11.1. Tabela de Classificação do Item de Documento Fiscal:

<table>
<tr><td rowspan="8">08. Cobranças</td><td>0801</td><td>Cobrança de Serviços de Terceiros</td></tr>
<tr><td>0802</td><td>Cobrança de Seguros</td></tr>
<tr><td>0803</td><td>Cobrança de Financiamento de Aparelho/Serviços</td></tr>
<tr><td>0804</td><td>Cobrança de Juros de Mora</td></tr>
<tr><td>0805</td><td>Cobrança de Multa de Mora</td></tr>
<tr><td>0806</td><td>Cobrança de Conta de meses anteriores</td></tr>
<tr><td>0808</td><td>Retenção de ICMS-ST</td></tr>
<tr><td>0899</td><td>Outras Cobranças</td></tr>
<tr><td rowspan="5">09. Deduções</td><td>0901</td><td>Dedução relativa a impugnação de serviços</td></tr>
<tr><td>0902</td><td>Dedução referente ajuste de conta</td></tr>
<tr><td>0904</td><td>Dedução relativa à multa pela interrupção de fornecimento</td></tr>
<tr><td>0906</td><td>Dedução relativa à subvenção econômica para consumidores da subclasse “baixa renda”</td></tr>
<tr><td>0999</td><td>Outras deduções</td></tr>
<tr><td rowspan="33">50. Gás natural</td><td>5001</td><td>Gás natural - Residencial</td></tr>
<tr><td>5002</td><td>Gás natural - Residencial - medição coletiva</td></tr>
<tr><td>5003</td><td>Gás natural - Comercial</td></tr>
<tr><td>5004</td><td>Gás natural - Industrial</td></tr>
<tr><td>5005</td><td>Gás natural veicular - GNV</td></tr>
<tr><td>5006</td><td>Gás natural - Transporte público</td></tr>
<tr><td>5007</td><td>Gás natural - Frotas</td></tr>
<tr><td>5008</td><td>Gás natural - Cogeração - revenda a distribuidor</td></tr>
<tr><td>5009</td><td>Gás natural - Cogeração - consumo próprio ou venda a consumidor final</td></tr>
<tr><td>5010</td><td>Gás natural - Termoelétricas - revenda a distribuidor</td></tr>
<tr><td>5011</td><td>Gás natural - Termoelétricas - consumo próprio ou venda a consumidor final</td></tr>
<tr><td>5012</td><td>Gás natural - Interruptível</td></tr>
<tr><td>5013</td><td>Gás natural - Matéria prima</td></tr>
<tr><td>5014</td><td>Gás natural - GNC</td></tr>
<tr><td>5015</td><td>Gás natural - GNL</td></tr>
<tr><td>5016</td><td>Gás natural - Alto fator de carga</td></tr>
<tr><td>5017</td><td>Gás natural - Refrigeração</td></tr>
<tr><td>5051</td><td>TUSD - Industrial - Usuário Livre</td></tr>
<tr><td>5052</td><td>TUSD - Gás natural veicular - Usuário Livre</td></tr>
<tr><td>5053</td><td>TUSD - transporte público - Usuário Livre</td></tr>
<tr><td>5054</td><td>TUSD - frotas - Usuário Livre</td></tr>
<tr><td>5055</td><td>TUSD - Cogeração - revenda a distribuidor - Usuário Livre</td></tr>
<tr><td>5056</td><td>TUSD - Cogeração - consumo próprio ou venda a consumidor final - Usuário Livre</td></tr>
<tr><td>5057</td><td>TUSD - Termelétricas - revenda a distribuidor - Usuário Livre</td></tr>
<tr><td>5058</td><td>TUSD - Termelétricas - consumo próprio ou venda consumidor final - Usuário Livre</td></tr>
<tr><td>5059</td><td>TUSD - Interruptível - Usuário Livre</td></tr>
<tr><td>5060</td><td>TUSD - Matéria prima - Usuário Livre</td></tr>
<tr><td>5061</td><td>TUSD - GNC - Usuário Livre</td></tr>
<tr><td>5062</td><td>TUSD - GNL - Usuário Livre</td></tr>
<tr><td>5063</td><td>TUSD - Alto fator de carga - Usuário Livre</td></tr>
<tr><td>5064</td><td>TUSD - Refrigeração - Usuário Livre</td></tr>
<tr><td>5081</td><td>Gás natural - Serviços (assistência técnica, conversão de fogão, ligação, troca de medidor, etc.)</td></tr>
<tr><td>5099</td><td>Gás natural - Outros</td></tr>
</table>

“;

**Cláusula segunda** Os dispositivos a seguir indicados ficam acrescidos ao Convênio ICMS 128/12, com as seguintes redações:

I - as alíneas “f” e “g” ao inciso I do parágrafo único da cláusula segunda:

“f) data de emissão;

g) CNPJ do emitente do documento fiscal.”;

II - do Anexo Único:

a) as alíneas “f” e “g” ao subitem 2.1.3.1.:

“f) Data de emissão;

g) CNPJ do emitente do documento fiscal.”;

b) os subitens:

“4.5.2.1.8. CNPJ (CCCCCCCCCCCCCC) - CNPJ do emitente dos documentos fiscais.

4.5.2.1.9. Modelo (MM) - modelo dos documentos fiscais;”;

“5.2.2.3.1: Os caracteres válidos para identificação da série de documentos fiscais são:

5.2.2.3.1.1: Algarismos (“1234567890”);

5.2.2.3.1.2: Letras não acentuadas (“abcdefghijklmnopqrstuvwxyz”, ou “ABCDEFGHIJKLMNOPQRSTUVWXYZ”);

5.2.2.3.1.3. Hífen, espaço em branco (“-“, “ “);

5.2.2.3.2. O primeiro caractere não pode ser hífen ou espaço em branco (“-“, “ “);

5.2.2.3.3. Utilizar a letra “U” para indicar a série única.”;

“5.2.4.1.1. “S”, em se tratando de documento fiscal cancelado dentro do mesmo período de apuração;

5.2.4.1.2. “R”, em se tratando de documento fiscal emitido em substituição a um documento fiscal cancelado dentro do mesmo período de apuração;

5.2.4.1.3. “C”, em se tratando de documento fiscal complementar;

5.2.4.1.4. “N”, nos demais casos.

5.2.4.1.5. Nas hipóteses de situação “R” ou “C”, deve ser preenchido o campo 34 - “Informações Adicionais” (item 5.2.5.13).”;

“5.2.5.1. Campo 25 - Preencher com zeros.

5.2.5.2. Campo 26 - Preencher com brancos

5.2.5.2. Campo 27 - Informar o CNPJ do emitente do documento fiscal.

5.2.5.3. Campo 28 - Informar o número ou o código da fatura comercial, atribuído pelo sistema de faturamento do emitente.

5.2.5.4. Campo 29 - Informar o valor total da fatura comercial, com 2 decimais.

5.2.5.5. Campo 30 - Preencher com zeros;

5.2.5.6. Campo 31 -Preencher com zeros;

5.2.5.7. Campo 32 - Campo reservado para uso futuro. Preencher com espaços em branco;

5.2.5.8. Campo 33 - Campo reservado para uso futuro. Preencher com zeros;

5.2.5.9. Campo 34 - Informar os dados dos documentos fiscais substituídos ou complementados nos casos de: a) documento fiscal emitido em substituição a outro que tenha sido objeto de estorno de débito (apenas para as unidades federadas que admitem esta hipótese) b) o campo 19 ter sido preenchido com “R” (documento fiscal emitido em substituição a um documento fiscal cancelado) ou com “C” (documento fiscal complementar). Devem ser informados: referência de apuração (4 algarismos), modelo (2 caracteres), série (3 caracteres), número (9 algarismos) e data de emissão (8 algarismos), totalizando 30 caracteres, no seguinte formato: “AAMM\_MO\_SSS\_NNNNNNNNN\_AAAAMMDD”. Exemplo: “0901\_22\_A \_000001234\_20090131“, para o documento fiscal da referência “0901”, modelo “22”, série “A”, número “000001234”, emitido em 31/01/2009. Nos demais casos, preencher com brancos;

5.2.5.10. Campo 35 - Campo reservado para uso futuro. Preencher com espaços em branco;

5.2.5.11. Campo 36 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.3) de 128 bits na cadeia de caracteres formada pelos campos 01 a 35;

5.2.6. Deverá ser criado um único registro fiscal mestre para cada documento fiscal emitido.”;

“6.2.7. Informações complementares aos itens 6.2.1, 6.2.2, 6.2.3, 6.2.4 e 6.2.5;

6.2.7.1. Campo 30 - Tarifa aplicada/preço médio efetivo. Preencher com zeros;

6.2.7.2. Campo 31 - Informar a alíquota do PIS/PASEP do item, com 4 decimais;

6.2.7.3. Campo 32 - Informar o valor do PIS/PASEP destacado no item, com 2 decimais;

6.2.7.4. Campo 33 - Informar a alíquota da COFINS do item, com 4 decimais;

6.2.7.5. Campo 34 - Informar o valor da COFINS destacado no item, com 2 decimais;

6.2.7.6. Campo 35 - Em se tratando de item de desconto, preencher com “J” quando o desconto informado foi concedido em cumprimento a determinação judicial. Nos demais casos, deixar em branco;

6.2.7.7. Campo 36 - Preencher com zeros;

6.2.7.8. Campo 37 - Campo reservado para uso futuro. Preencher com espaços em branco;

6.2.7.9. Campo 38 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.3) de 128 bits na cadeia de caracteres formada pelos campos 01 a 37.”;

“7.2.1.15. Campo 15 - Informar da data de emissão do documento fiscal no formato AAAAMMDD;

7.2.1.16. Campo 16 - Informar o modelo do documento fiscal, conforme código da tabela de documentos fiscais, do item 11.4.

7.2.1.17. Campo 17 - Informar a série do documento fiscal conforme informado no item 5.2.1.3, campo 11 do registro Mestre;

7.2.1.18. Campo 18 - Informar o número sequencial atribuído pelo sistema eletrônico de processamento de dados ao documento fiscal (vide item 2.1.2);

7.2.1.19. Campo 19 - Informar o código do município de acordo com a tabela de municípios elaborada pelo Instituto Brasileiro de Geografia e Estatística - IBGE.”;

**Cláusula terceira** Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de janeiro de 2017.
