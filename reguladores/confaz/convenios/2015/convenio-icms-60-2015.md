---
titulo: "Convênio ICMS nº 60, de 27 de julho de 2015"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "60"
data: 2015-07-27
ementa: "Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 30.07.15, pelo Despacho 143/15."
data_publicacao: "2015-07-30"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2015/CV060_15"
sha256_html_fonte: "88648e1cc9eb192c51c33e11bc921adfd8b0cd1b3fd10ed513876f7f7be525fa"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 60, de 27 de julho de 2015

CONVÊNIO ICMS 60, DE 27 DE JULHO DE 2015

Publicado no DOU de 30.07.15, pelo Despacho 143/15.

Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica.

**O Conselho Nacional de Política Fazendária - CONFAZ**, na sua 244ª reunião extraordinária, realizada em Brasília, DF, no dia 27 de julho de 2015, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte:

C O N V Ê N I O

**Cláusula primeira** Ficam alterados os seguintes itens do Anexo Único do Convênio ICMS 115/03, de 12 de dezembro de 2003, que passam a vigorar com a seguinte redação:

2.1.3.1. O código de autenticação digital será obtido pela aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7), de domínio público, na cadeia de caracteres formada pelos seguintes dados constantes dos documentos fiscais, na seguinte ordem (conforme item 5.2.2.5):

4.1.3. Tamanho do registro: 425 bytes para o arquivo MESTRE DE DOCUMENTO FISCAL, 287 bytes para o arquivo de DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL, 331 bytes para o arquivo ITEM DE DOCUMENTO FISCAL e 797 bytes para o arquivo CONTROLE E IDENTIFICAÇÃO, acrescidos de CR/LF (Carriage Return/Line Feed) ao final de cada registro;

4.1.5. Codificação: ASCII - ISO 8859-1 (Latin-1).

4.4.1. Os arquivos deverão ser gerados mensalmente, contendo todas as informações constantes dos documentos fiscais emitidos no mês. Em razão da grande quantidade de informações a serem apresentadas, os arquivos deverão ser divididos em volumes contendo 100 (cem) mil documentos fiscais, caso sejam apresentados em CD-R ou volumes contendo 1 (um) milhão de documentos fiscais, caso sejam apresentados em DVD-R. Assim, se determinado contribuinte emitir 4.513.091 Contas de Energia Elétrica, modelo 6, em determinado mês, o contribuinte deverá apresentar as informações referentes aos documentos fiscais emitidos em DVD-R, conforme critério do item 4.1.1, devendo os arquivos, previstos no item 3.2, serem gerados em 5 volumes, com os quatro primeiros contendo informações de 1 milhão de documentos fiscais e o último contendo as informações dos 513.091 documentos fiscais restantes.

4.5.1. Os arquivos serão identificados no formato:

<table>
<tr><td colspan="8">Nome do Arquivo</td><td></td><td>Extensão</td></tr>
<tr><td>UU</td><td>CCCCCCCCCCCCCC</td><td>MM</td><td>SSS</td><td>AA</td><td>MM</td><td>Snn</td><td>T</td><td>.</td><td>VVV</td></tr>
<tr><td>UF</td><td>CNPJ</td><td>Modelo</td><td>Série</td><td>Ano</td><td>Mês</td><td>Status</td><td>Tipo</td><td></td><td>Volume</td></tr>
</table>

4.5.2.1.2. CNPJ (CCCCCCCCCCCCCC) - CNPJ do emitente dos documentos fiscais.

4.5.2.1.3. Modelo (MM) - modelo dos documentos fiscais;

4.5.2.1.4. Série (SSS) - série dos documentos fiscais;

4.5.2.1.5. Ano (AA) - ano do período de apuração dos documentos fiscais;

4.5.2.1.6. Mês (MM) - mês do período de apuração dos documentos fiscais;

4.5.2.1.7. Status (Snn) - indica se o arquivo é normal (N) ou substituto (S). Em caso de arquivo substituto, deverá ser indicado o número sequencial com dois dígitos (“nn”) do arquivo substituto, iniciando em “01”. Caso se trate de arquivo normal, preencher com “01”;

4.6.1.2. ITEM DE DOCUMENTO FISCAL - conterá todos os itens que compõem o valor total de cada um dos documentos fiscais informados no arquivo MESTRE DE DOCUMENTO FISCAL. Deverá ser informado pelo menos um item para cada registro do arquivo MESTRE DE DOCUMENTO FISCAL;

4.7.2.1. O segundo CD, do total de 3 (três), contendo Arquivos Mestre de Documento Fiscal e Controle e Identificação das Notas Fiscais de Serviço de Telecomunicações, modelo 22, série 2, números 000.100.001 a 000.200.000, período de apuração: setembro de 1999, Status da apresentação: Normal, pelo contribuinte Nonononono S/A, inscrição estadual 111.111.111.111:

Registro Fiscal - Convênio ICMS XX/03

Contribuinte: Nonononono S/A

Insc.Estadual: 111.111.111.111

Arquivos: Mestre e Controle

Documento Fiscal: NFST, modelo 22, série 2

Numeração: 000.100.001 a 000.200.000

Período de apuração: 09/1999

Status da apresentação: Normal

CD: 002 de 003

5.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, classificadas pelo número do documento fiscal, em ordem crescente:

<table>
<tr><td>Nº</td><td>Conteúdo</td><td>Tam.</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td></td><td></td><td></td><td>Inicial</td><td>Final</td><td></td></tr>
<tr><td>01</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>02</td><td>IE</td><td>14</td><td>15</td><td>28</td><td>X</td></tr>
<tr><td>03</td><td>Razão Social</td><td>35</td><td>29</td><td>63</td><td>X</td></tr>
<tr><td>04</td><td>UF</td><td>2</td><td>64</td><td>65</td><td>X</td></tr>
<tr><td>05</td><td>Classe de Consumo</td><td>1</td><td>66</td><td>66</td><td>N</td></tr>
<tr><td>06</td><td>Fase ou Tipo de Utilização</td><td>1</td><td>67</td><td>67</td><td>N</td></tr>
<tr><td>07</td><td>Grupo de Tensão</td><td>2</td><td>68</td><td>69</td><td>N</td></tr>
<tr><td>08</td><td>Código de Identificação do consumidor ou assinante</td><td>12</td><td>70</td><td>81</td><td>X</td></tr>
<tr><td>09</td><td>Data de emissão</td><td>8</td><td>82</td><td>89</td><td>N</td></tr>
<tr><td>10</td><td>Modelo</td><td>2</td><td>90</td><td>91</td><td>N</td></tr>
<tr><td>11</td><td>Série</td><td>3</td><td>92</td><td>94</td><td>X</td></tr>
<tr><td>12</td><td>Número</td><td>9</td><td>95</td><td>103</td><td>N</td></tr>
<tr><td>13</td><td>Código de Autenticação Digital do documento fiscal</td><td>32</td><td>104</td><td>135</td><td>X</td></tr>
<tr><td>14</td><td>Valor Total (com 2 decimais)</td><td>12</td><td>136</td><td>147</td><td>N</td></tr>
<tr><td>15</td><td>BC ICMS (com 2 decimais)</td><td>12</td><td>148</td><td>159</td><td>N</td></tr>
<tr><td>16</td><td>ICMS destacado (com 2 decimais)</td><td>12</td><td>160</td><td>171</td><td>N</td></tr>
<tr><td>17</td><td>Operações isentas ou não tributadas (com 2 decimais)</td><td>12</td><td>172</td><td>183</td><td>N</td></tr>
<tr><td>18</td><td>Outros valores (com 2 decimais)</td><td>12</td><td>184</td><td>195</td><td>N</td></tr>
<tr><td>19</td><td>Situação do documento</td><td>1</td><td>196</td><td>196</td><td>X</td></tr>
<tr><td>20</td><td>Ano e Mês de referência de apuração</td><td>4</td><td>197</td><td>200</td><td>N</td></tr>
<tr><td>21</td><td>Referência ao item da NF</td><td>9</td><td>201</td><td>209</td><td>N</td></tr>
<tr><td>22</td><td>Número do terminal telefônico ou da unidade consumidora</td><td>12</td><td>210</td><td>221</td><td>X</td></tr>
<tr><td>23</td><td>Indicação do tipo de informação contida no campo 1</td><td>1</td><td>222</td><td>222</td><td>N</td></tr>
<tr><td>24</td><td>Tipo de cliente</td><td>2</td><td>223</td><td>224</td><td>N</td></tr>
<tr><td>25</td><td>Subclasse de consumo</td><td>2</td><td>225</td><td>226</td><td>N</td></tr>
<tr><td>26</td><td>Número do terminal telefônico principal</td><td>12</td><td>227</td><td>238</td><td>N</td></tr>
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
<tr><td></td><td><strong>Total</strong></td><td>425</td><td></td><td></td><td></td></tr>
</table>

5.2.1.5. Campo 05 - Em se tratando de nota fiscal modelo 6, informar o código da classe de consumo da energia elétrica, utilizando tabela de item 11.1.1. Nos demais casos, preencher com zeros;

5.2.2.3. Campo 11 - Informar a série do documento fiscal, que deverá conter, no mínimo, uma letra não acentuada, ou um algarismo de 1 a 9 e ter seu preenchimento iniciado a partir da esquerda (exemplo: “A “, e não “ A”), observando o seguinte:

5.2.2.5. Campo 13 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) de 128 bits na cadeia de caracteres formada pelos campos 01, 12, 14, 15, 16, 09 e 27, nessa ordem, respeitando o tamanho previsto do campo, assim como os brancos e zeros de preenchimento.

5.2.3.5. Campo 18 - Informar os outros valores constantes do documento fiscal, com 2 decimais. Neste campo devem ser informados multa e juros, tributos que não compõem a BC do ICMS, cobrança de terceiros, mercadorias ou serviços com ICMS diferido e quaisquer outros valores, ainda que estranhos à tributação do ICMS.

5.2.4.1. Campo 19 - Informar a situação do documento. Este campo deve ser preenchido com:

5.2.4.4. Campo 22 - Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, informar a localidade de registro e o número do terminal no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN”, o número de identificação do terminal. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”. Quando se tratar de Nota Fiscal/Conta de Energia Elétrica, modelo 6, informar o número da unidade consumidora. Nos demais casos, deixar em branco;

5.2.4.5. Campo 23 - Identificar o tipo de informação contida no campo 1, preenchendo com o dígito “1” se o conteúdo for um CNPJ ou com o dígito “2” se o conteúdo for um CPF. Em se tratando de pessoa jurídica não obrigada à inscrição no CNPJ, preencher com o dígito “3”, se for pessoa física não obrigada ao CPF, preencher com o dígito “4”;

5.2.4.6. Campo 24 - Em se tratando de nota fiscal modelo 6, informar o tipo de cliente, conforme a tabela 11.8.1. Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, informar o tipo de cliente, conforme a tabela 11.8.2.

5.2.5. Outras informações complementares aos itens 5.2.1, 5.2.2, 5.2.3 e 5.2.4:

6.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, classificadas pelo número do documento fiscal e número de item, em ordem crescente:

<table>
<tr><td>Nº</td><td>Conteúdo</td><td>Tam.</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td></td><td></td><td></td><td>Inicial</td><td>Final</td><td></td></tr>
<tr><td>01</td><td>CNPJ ou CPF</td><td>14</td><td>1</td><td>14</td><td>N</td></tr>
<tr><td>02</td><td>UF</td><td>2</td><td>15</td><td>16</td><td>X</td></tr>
<tr><td>03</td><td>Classe do Consumo ou Tipo de Assinante</td><td>1</td><td>17</td><td>17</td><td>N</td></tr>
<tr><td>04</td><td>Fase ou Tipo de Utilização</td><td>1</td><td>18</td><td>18</td><td>N</td></tr>
<tr><td>05</td><td>Grupo de Tensão</td><td>2</td><td>19</td><td>20</td><td>N</td></tr>
<tr><td>06</td><td>Data de Emissão</td><td>8</td><td>21</td><td>28</td><td>N</td></tr>
<tr><td>07</td><td>Modelo</td><td>2</td><td>29</td><td>30</td><td>N</td></tr>
<tr><td>08</td><td>Série</td><td>3</td><td>31</td><td>33</td><td>X</td></tr>
<tr><td>09</td><td>Número</td><td>9</td><td>34</td><td>42</td><td>N</td></tr>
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

6.2.2.3. Campo 08 - Informar a série do documento fiscal conforme informado no item 5.2.2.3, campo 11, do registro Mestre;

6.2.3.2. Campo 11 - Informar o número de ordem do item do documento fiscal. A quantidade máxima de itens por documento fiscal é limitada em 990 (novecentos e noventa), devendo ser iniciada em 001 (um).

6.2.3.3. Campo 12 - Informar o código do item atribuído pelo contribuinte;

6.2.3.4. Campo 13 - Informar a descrição do item. A descrição deverá ser detalhada, clara e objetiva de forma que seja possível a correta e perfeita identificação do item, sendo vedadas descrições genéricas. Não detalhar os serviços medidos a fim de evitar a identificação individual das chamadas (telefone chamado, localidade, data, hora e duração), informar apenas o tipo de serviço (chamadas locais a cobrar, chamadas de longa distância, chamadas internacionais, etc.), a quantidade total e o valor total do item. Na conta de energia elétrica a base de cálculo e o valor do ICMS deverão ser informados de forma individualizada para cada item de fornecimento. Quaisquer redutores e descontos concedidos, bem como quaisquer cobranças realizadas no documento fiscal, tal como a cobrança de terceiros, juros e multas de mora, contas de meses anteriores, quaisquer outros valores, ainda que estranhos à tributação do ICMS e que constem do documento fiscal, deverão ser informados como itens distintos do documento fiscal;

6.2.3.7. Campo 16 - Em se tratando de nota fiscal modelo 6, informar a quantidade contratada, com 3 decimais. Nos demais casos, preencher com brancos.

6.2.3.8. Campo 17 - Em se tratando de nota fiscal modelo 6, informar a quantidade medida, com 3 decimais. Nos demais casos, preencher com brancos.

6.2.4.2. Campo 19 - Preencher com zeros. Os descontos concedidos e outros redutores devem ser lançados individualmente como itens distintos do documento fiscal, com a descrição clara de sua natureza, inclusive com menção a que item o desconto ou redutor se refere;

6.2.4.3. Campo 20 - Preencher com zeros. Os acréscimos e outras despesas acessórias devem ser lançados individualmente como itens distintos do documento fiscal, com descrição clara de sua natureza, inclusive com menção a que item o acréscimo ou despesa se refere, quando for o caso;

6.2.4.7. Campo 24 - Informar os outros valores do item, com 2 decimais. Neste campo devem ser informados as multas e juros, valores que não compõem a BC do ICMS, cobrança de terceiros, mercadorias ou serviços com ICMS diferido e quaisquer outros valores, ainda que estranhos à tributação do ICMS, constantes do documento fiscal.

6.2.5.1. Campo 26 - Informar a situação do item com a mesma situação informada no campo 19 do registro Mestre (item 5.2.4.1);

6.2.5.3. Campo 28 - Em se tratando de cessão de meios de rede, informar o número do contrato ou do relatório de tráfego ou de identificação do meio de rede. Nos demais casos, preencher com brancos;

6.2.5.4. Campo 29 - Em se tratando de nota fiscal modelo 6, informar a quantidade faturada, com 3 decimais. Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, informar a quantidade de serviço faturado do item (tais como, minutos de franquia; tempo de ligações; velocidade de internet em Mbps; número de canais de TV; etc.), com 3 decimais.

6.2.6. Informações complementares aos itens 6.2.1, 6.2.2, 6.2.3, 6.2.4 e 6.2.5:

7.1. O arquivo deverá ser composto por registros que contenham as seguintes informações, devendo ser apresentado um registro para cada documento fiscal contido no Arquivo MESTRE DE DOCUMENTO FISCAL, classificados pelo número do documento fiscal, em ordem crescente:

<table>
<tr><td>Nº</td><td>Conteúdo</td><td>Tam.</td><td colspan="2">Posição</td><td>Formato</td></tr>
<tr><td></td><td></td><td></td><td>Inicial</td><td>Final</td><td></td></tr>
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
<tr><td>11</td><td>Telefone de contato</td><td>12</td><td>184</td><td>195</td><td>N</td></tr>
<tr><td>12</td><td>Código de identificação do consumidor ou assinante</td><td>12</td><td>196</td><td>207</td><td>X</td></tr>
<tr><td>13</td><td>Número do terminal telefônico ou da unidade consumidora</td><td>12</td><td>208</td><td>219</td><td>X</td></tr>
<tr><td>14</td><td>UF de habilitação do terminal telefônico</td><td>2</td><td>220</td><td>221</td><td>X</td></tr>
<tr><td>15</td><td>Data de emissão</td><td>8</td><td>222</td><td>229</td><td>N</td></tr>
<tr><td>16</td><td>Modelo</td><td>2</td><td>230</td><td>231</td><td>N</td></tr>
<tr><td>17</td><td>Série</td><td>3</td><td>232</td><td>234</td><td>X</td></tr>
<tr><td>18</td><td>Número</td><td>9</td><td>235</td><td>243</td><td>N</td></tr>
<tr><td>19</td><td>Código do Município</td><td>7</td><td>244</td><td>250</td><td>N</td></tr>
<tr><td>20</td><td>Brancos - reservado para uso futuro</td><td>5</td><td>251</td><td>255</td><td>X</td></tr>
<tr><td>21</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>256</td><td>287</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>287</td><td></td><td></td><td></td></tr>
</table>

7.2.1.9. Campo 09 - Informar o nome do Município do endereço, de acordo com a tabela de municípios elaborada pelo Instituto Brasileiro de Geografia e Estatística - IBGE.

7.2.1.13. Campo 13 - Preencher com o número do terminal telefônico ou da unidade consumidora informado no campo 22 do registro Mestre (item 5.2.4.4). Nos demais casos, deixar em branco;

7.2.2.1. Campo 15 - Informar a data de emissão do documento fiscal no formato AAAAMMDD;

7.2.2.2. Campo 16 - Informar o modelo do documento fiscal, conforme código da tabela de documentos fiscais, do item 11.4;

**Cláusula segunda** Ficam acrescidos os seguintes dispositivos ao Convênio ICMS 115/03, com a redação que segue:

I - as alíneas “f” e “g” ao inciso I do parágrafo único da cláusula segunda:

“f) data de emissão;

g) CNPJ do emitente do documento fiscal.”;

II - ao Anexo Único do Convênio 115/03:

a) as alíneas “f” e ”g” ao item 2.1.3.1:

“f) data de emissão;

g) CNPJ do emitente do documento fiscal”;

b) os seguintes itens:

“4.5.2.1.8. Tipo (T) - inicial do tipo do arquivo, podendo assumir um dos seguintes valores:

a) ‘M’ - MESTRE DE DOCUMENTO FISCAL;

b) ‘I’ - ITEM DE DOCUMENTO FISCAL;

c) ‘D’ - DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL;

d) ‘C’ - CONTROLE E IDENTIFICAÇÃO.

4.5.2.1.9. Volume (VVV) - número sequencial do volume, a quantidade de registros do arquivo MESTRE DE DOCUMENTO FISCAL é limitado a 100 (cem) mil ou 1 (um) milhão de documentos fiscais, conforme determinado no item 4.4.1, sempre que alcançado o limite, deverão ser criados arquivos de continuação, cuja numeração será sequencial e consecutiva, iniciada em 001;

5.2.2.3.1. Os caracteres válidos para identificação da série dos documentos fiscais são:

5.2.2.3.1.1. Algarismos (“1234567890”);

5.2.2.3.1.2. Letras não acentuadas (“abcdefghijklmnopqrstuvwxyz”, ou “ABCDEFGHIJKLMNOPQRSTUVWXYZ”);

5.2.2.3.1.3. Hífen, espaço em branco (“-“, “ “);

5.2.2.3.2. O primeiro caractere não pode ser hífen ou espaço em branco (“-“, “ “);

5.2.2.3.3. Utilizar a letra “U” para indicar a série única.

5.2.4.1.1. “S”, em se tratando de documento fiscal cancelado dentro do mesmo período de apuração;

5.2.4.1.2. “R”, em se tratando de documento fiscal emitido em substituição a um documento fiscal cancelado dentro do mesmo período de apuração;

5.2.4.1.3. “C”, em se tratando de documento fiscal complementar;

5.2.4.1.4. “N”, nos demais casos.

5.2.4.1.5. Nas hipóteses de situação “R” ou “C”, deve ser preenchido o campo 34 - “Informações Adicionais” (item 5.2.5.13).

5.2.5.1. Campo 25 - Em se tratando de nota fiscal modelo 6, informar a subclasse de consumo, conforme a tabela 11.9. Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, preencher com zeros.

5.2.5.2. Campo 26 - Em se tratando de plano de prestação de serviço telefônico corporativo, familiar ou similares, informar o número do terminal telefônico principal do plano. Informar a localidade de registro e o número no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN”, o número de identificação do terminal telefônico principal. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”. Para planos individuais e nota fiscal modelo 6, o campo deve ser preenchido com zeros. A seguir, exemplo hipotético de preenchimento dos campos dos registros mestre referentes a um plano corporativo composto por 4 terminais telefônicos, sendo que o primeiro é o terminal principal. O quinto registro refere-se a um terminal telefônico de plano individual, não relacionado com os anteriores:

| Terminal | Campo 22 do registro Mestre | Campo 26 do registro Mestre |
| --- | --- | --- |
| (11)95555-0001 | 11955550001 | 11955550001 |
| (11)95555-0002 | 11955550002 | 11955550001 |
| (11)95555-0003 | 11955550003 | 11955550001 |
| (11)95555-0004 | 11955550004 | 11955550001 |
| (11)99999-1234 | 11999991234 | 00000000000 |

5.2.5.3. Campo 27 - Informar o CNPJ do emitente do documento fiscal.

5.2.5.4. Campo 28 - Informar o número ou o código da fatura comercial, atribuído pelo sistema de faturamento do emitente.

5.2.5.5. Campo 29 - Informar o valor total da fatura comercial, com 2 decimais.

5.2.5.6. Campo 30 - Em se tratando de nota fiscal modelo 6, informar a data da leitura anterior, no formato AAAAMMDD. Nos demais casos, preencher com zeros;

5.2.5.7. Campo 31 - Em se tratando de nota fiscal modelo 6, informar a data de leitura atual, no formato AAAAMMDD. Nos demais casos, preencher com zeros;

5.2.5.8. Campo 32 - Campo reservado para uso futuro. Preencher com espaços em branco;

5.2.5.9. Campo 33 - Campo reservado para uso futuro. Preencher com zeros;

5.2.5.10. Campo 34 - Informar os dados dos documentos fiscais substituídos ou complementados nos casos de: a) documento fiscal emitido em substituição a outro que tenha sido objeto de estorno de débito (apenas para as unidades federadas que admitem esta hipótese) b) o campo 19 ter sido preenchido com “R” (documento fiscal emitido em substituição a um documento fiscal cancelado) ou com “C” (documento fiscal complementar). Devem ser informados: referência de apuração (4 algarismos), modelo (2 caracteres), série (3 caracteres), número (9 algarismos) e data de emissão (8 algarismos), totalizando 30 caracteres, no seguinte formato: “AAMM\_MO\_SSS\_NNNNNNNNN\_AAAAMMDD”. Exemplo: “0901\_22\_A \_000001234\_20090131“, para o documento fiscal da referência “0901”, modelo “22”, série “A “, número “000001234”, emitido em 31/01/2009. Nos demais casos, preencher com brancos;

5.2.5.11. Campo 35 - Campo reservado para uso futuro. Preencher com espaços em branco;

5.2.5.12. Campo 36 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) de 128 bits na cadeia de caracteres formada pelos campos 01 a 35;

5.2.6. Deverá ser criado um único registro fiscal mestre para cada documento fiscal emitido.

6.2.6.1. Campo 30 - Tarifa aplicada/preço médio efetivo. Em se tratando de nota fiscal modelo 6, informar a tarifa aplicada ao fornecimento, com 6 decimais. Em se tratando de destinatário adquirente de energia elétrica no Ambiente de Contratação Livre, informar o preço médio efetivo relativo ao consumo ativo do período, quando aplicáveis os termos do inciso I da Cláusula Primeira do Convênio ICMS 77/2011. Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, preencher com zeros;

6.2.6.2. Campo 31 - Informar a alíquota do PIS/PASEP do item, com 4 decimais;

6.2.6.3. Campo 32 - Informar o valor do PIS/PASEP destacado no item, com 2 decimais;

6.2.6.4. Campo 33 - Informar a alíquota da COFINS do item, com 4 decimais;

6.2.6.5. Campo 34 - Informar o valor da COFINS destacado no item, com 2 decimais;

6.2.6.6. Campo 35 - Em se tratando de item de desconto, preencher com “J” quando o desconto informado foi concedido em cumprimento a determinação judicial. Nos demais casos, deixar em branco;

6.2.6.7. Campo 36 - Em se tratando de Nota Fiscal de Serviço de Comunicação, modelo 21, ou Nota Fiscal de Serviço de Telecomunicação, modelo 22, preencher conforme tabela 11.10. Se não houver isenção ou redução de base de cálculo, preencher com zeros. Em se tratando de nota fiscal modelo 6, preencher com zeros;

6.2.6.8. Campo 37 - Campo reservado para uso futuro. Preencher com espaços em branco;

6.2.6.9. Campo 38 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) de 128 bits na cadeia de caracteres formada pelos campos 01 a 37.

6.2.7. Deverão ser criados tantos registros quantos forem os itens de cada documento fiscal emitido, sendo criado, no mínimo, um registro fiscal de item de documento fiscal para cada documento fiscal emitido.

7.2.2.3. Campo 17 - Informar a série do documento fiscal conforme informado no item 5.2.2.3, campo 11 do registro Mestre;

7.2.2.4. Campo 18 - Informar o número sequencial atribuído pelo sistema eletrônico de processamento de dados ao documento fiscal (vide item 2.1.2);

7.2.2.5. Campo 19 - Informar o código do município de acordo com a tabela de municípios elaborada pelo Instituto Brasileiro de Geografia e Estatística - IBGE;

7.2.2.6. Campo 20 - Brancos, reservado para uso futuro;

7.2.2.7. Campo 21 - Informar o código de autenticação digital obtido por meio da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) de 128 bits na cadeia de caracteres formada pelos campos 01 a 20.

11.8. Tabela de Tipos de Clientes

11.8.1. Tabela de Tipos de Clientes no Fornecimento de Energia Elétrica:

| Tipo de Cliente | Código |
| --- | --- |
| Consumidor Cativo | 13 |
| Consumidor Livre | 21 |
| Consumidor Especial | 22 |
| Consumidor Parcialmente Livre | 23 |

11.8.2. Tipo de Cliente de Serviços de Comunicação

| Tipo de Cliente | Código |
| --- | --- |
| Comercial | 01 |
| Industrial | 02 |
| Residencial/Pessoa Física | 03 |
| Produtor Rural | 04 |
| Órgão da administração pública estadual direta e suas fundações e autarquias, quando mantidas pelo poder público estadual e regidas por normas de direito público, nos termos do Convênio ICMS 107/95 | 05 |
| Prestador de serviço de telecomunicação responsável pelo recolhimento do imposto incidente sobre a cessão dos meios de rede do prestador do serviço ao usuário final, nos termos do Convênio ICMS 17/13 | 06 |
| Missões Diplomáticas, Repartições Consulares e Organismos Internacionais, nos termos do Convênio ICMS 158/94 | 07 |
| Igrejas e Templos de qualquer natureza | 08 |
| Outros não especificados anteriormente | 99 |

11.9. Tabela de Subclasses no Fornecimento de Energia Elétrica:

| Descrição Subclasses | Código |
| --- | --- |
| Residencial | 01 |
| Residencial baixa renda | 02 |
| Residencial baixa renda indígena | 03 |
| Residencial baixa renda quilombola | 04 |
| Residencial baixa renda benefício de prestação continuada da assistência social | 05 |
| Residencial baixa renda multifamiliar | 06 |
| Comercial | 07 |
| Serviços de transporte, exceto tração elétrica | 08 |
| Serviços de comunicação e telecomunicação | 09 |
| Associação e entidades filantrópicas | 10 |
| Templos religiosos | 11 |
| Administração condominial: iluminação e instalações de uso comum de prédio ou conjunto de edificações | 12 |
| Iluminação em rodovias: solicitada por quem detenha concessão ou autorização para administração em rodovias | 13 |
| Semáforos, radares e câmeras de monitoramento de trânsito, solicitados por quem detenha concessão ou autorização para controle de trânsito | 14 |
| Outros serviços e outras atividades da classe comercial | 15 |
| Agropecuária rural | 16 |
| Agropecuária urbana | 17 |
| Residencial rural | 18 |
| Cooperativa de eletrificação rural | 19 |
| Agroindustrial | 20 |
| Serviço público de irrigação rural | 21 |
| Escola agrotécnica | 22 |
| Aquicultura | 23 |
| Poder público Federal | 24 |
| Poder Público Estadual ou Distrital | 25 |
| Poder público Municipal | 26 |
| Tração Elétrica | 27 |
| Água esgoto ou saneamento | 28 |
| Outros | 99 |

11.10. Tabela de Isenções/Reduções de Base de Cálculo na Prestação de Serviço de Comunicação

| Tipo de Isenção/Redução de Base de Cálculo | Código |
| --- | --- |
| Programa Governo Eletrônico - Serviço de Atendimento ao Cidadão - GESAC (Convênio ICMS 141/07) | 01 |
| Programa Internet Popular (Convênio ICMS 38/09) | 02 |
| Programa Internet destinado à escolas públicas federais, estaduais, distritais e municipais (Convênio ICMS 47/08) | 03 |
| Programa Acesso Individual Classe Especial - AICE (Convênio ICMS 16/12) | 04 |
| Prestação de Serviço de Televisão por Assinatura (Convênio ICMS 57/99) | 05 |
| Prestação de serviço de monitoramento e rastreamento de veículo e carga (Convênio ICMS 139/06) | 06 |
| Prestação de serviço de provimento de acesso à internet (Convênio 78/01) | 07 |
| Outras | 99 |

III - o item 0907 à Tabela de Classificação do Item de Documento Fiscal, do Anexo Único do Convênio 115/03, com a seguinte redação:

| 09. Deduções | 0907 | Dedução relativa à parcela do valor da operação correspondente ao valor da energia elétrica adquirida de terceiros, quando aplicáveis os termos do Convênio ICMS 77/11. |
| --- | --- | --- |

**Cláusula terceira** Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir de 1º de janeiro de 2017.
