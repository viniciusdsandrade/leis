---
titulo: "Convênio ICMS nº 133, de 16 de dezembro de 2005"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "133"
data: 2005-12-16
ementa: "Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica e dá outras providências."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 21.12.05."
data_publicacao: "2005-12-21"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2005/CV133_05"
sha256_html_fonte: "ae17a0e41ff3a463541925e0146da11a6eb9615283fbf567ae8b0be7fe7988a1"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 133, de 16 de dezembro de 2005

**CONVÊNIO ICMS 133/05**

**Publicado no DOU de 21.12.05.**

**Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica e dá outras providências.**

**O Conselho Nacional de Política Fazendária - CONFAZ,**

na sua 120ª reunião ordinária, realizada em Mata de São João, BA, no dia 16 de dezembro de 2005, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte

C O N V Ê N I O

**Cláusula primeira**

Os dispositivos adiante indicados do Convênio ICMS 115/03 , de 12 de dezembro de 2003, passam a vigorar com a seguinte redação:

I - o inciso V da cláusula quinta:

"V - na coluna "Observações":

a) o nome do volume do arquivo Mestre de Documento Fiscal e a respectiva chave de codificação digital calculada com base em todas as informações dos documentos fiscais contidos no volume;

b) um resumo com os somatórios dos valores negativos agrupados por espécie, de natureza meramente financeira, que reduzem o valor contábil da prestação ou da operação e não tenham nenhuma repercussão tributária;

c) um resumo, por unidade federada, com o somatório dos valores de base de cálculo do ICMS e valores de ICMS retidos antecipadamente por substituição tributária.";

II - os itens e subitens do Manual de Orientação, Anexo Único:

a) o subitem 4.1.3:

"4.1.3. Tamanho do registro: 254 bytes para os arquivos MESTRE DE DOCUMENTO FISCAL, ITEM DE DOCUMENTO FISCAL e DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL e 797 bytes para arquivo CONTROLE E IDENTIFICAÇÃO, acrescidos de CR/LF (Carriage return/Line Feed) ao final de cada registro;";

b) o subitem 4.2.1:

"4.2.1. Numérico (N), sem sinal, não compactado, alinhado à direita, suprimidos quaisquer caracteres não numéricos, com as posições não significativas preenchidas com zeros. Os valores negativos serão representados com o sinal negativo na primeira posição do campo.";

c) o subitem 4.5:

"4.5. Identificação dos Arquivos

4.5.1. Os arquivos serão identificados no formato:

<table>
<tr><td colspan="11">Nome do Arquivo</td><td></td><td colspan="3">Extensão</td></tr>
<tr><td>U</td><td>F</td><td>S</td><td>S</td><td>S</td><td>A</td><td>A</td><td>M</td><td>M</td><td>ST</td><td>T</td><td>..</td><td>V</td><td>V</td><td>V</td></tr>
<tr><td colspan="2">UF</td><td colspan="3">série</td><td colspan="2">ano</td><td colspan="2">mês</td><td>Status</td><td>tipo</td><td></td><td colspan="3">volume</td></tr>
</table>

4.5.2. Observações:

4.5.2.1. O nome do arquivo é formado da seguinte maneira:

4.5.2.1.1. UF (UF) - sigla da unidade federada do emitente dos documentos fiscais;

4.5.2.1.2. Série (SSS) - série dos documentos fiscais;

4.5.2.1.3. Ano (AA) - ano do período de apuração dos documentos fiscais;

4.5.2.1.4. Mês (MM) - mês do período de apuração dos documentos fiscais;

4.5.2.1.5. Status (ST) - indica se o arquivo é normal (N) ou substituto (S);

4.5.2.1.6. Tipo (T) - inicial do tipo do arquivo, podendo assumir um dos seguintes valores:

a) ‘M’ - MESTRE DE DOCUMENTO FISCAL;

b) ‘I’ - ITEM DE DOCUMENTO FISCAL;

c) ‘D’ - DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL;

d) ‘C’ - CONTROLE E IDENTIFICAÇÃO.

4.5.2.1.7. Volume (VVV) – número seqüencial do volume, a quantidade de registros do arquivo MESTRE DE DOCUMENTO FISCAL é limitado a 100 (cem) mil ou 1 (um) milhão de documentos fiscais, conforme determinado no item 4.4.1, sempre que alcançado o limite, deverão ser criados arquivos de continuação, cuja numeração será seqüencial e consecutiva, iniciada em 001;";

d) o subitem 5.2.4.1:

"5.2.4.1. Campo 19 – Informar a situação do documento. Este campo deve ser preenchido com "S", em se tratando de documento fiscal cancelado, com "R", em se tratando de documento fiscal emitido em substituição a um documento fiscal cancelado ou anulado, ou "N", caso contrário;";

e) o item 6.2.3.1:

"6.2.3.1. Campo 10 - Informar o CFOP do item do documento fiscal. Para os itens classificados nos grupos 08 e 09 da Tabela de classificação do item de documento fiscal do item 11.5 preencher o campo com zeros;";

f) o item 6.2.5.1:

"6.2.5.1. Campo 26 - Informar a situação do item de fornecimento de energia elétrica ou de prestação de serviços de comunicação/telecomunicação. Este campo deve ser preenchido com "S", em se tratando de documento fiscal cancelado, com "R", em se tratando de documento fiscal emitido em substituição a um documento fiscal cancelado ou anulado, ou "N", caso contrário;";

g) o item 8:

"8. Arquivo de CONTROLE E IDENTIFICAÇÃO

8.1. Para cada volume, deverá ser criado um arquivo de controle e identificação, o qual será composto por um único registro, com as seguintes informações:

<table>
<tr><td>n.º</td><td>Conteúdo</td><td>Tam.</td><td colspan="2">posição</td><td>formato</td></tr>
<tr><td></td><td></td><td></td><td>Inicial</td><td>Final</td><td></td></tr>
<tr><td>1</td><td>CNPJ</td><td>18</td><td>1</td><td>18</td><td>X</td></tr>
<tr><td>2</td><td>IE</td><td>15</td><td>19</td><td>33</td><td>X</td></tr>
<tr><td>3</td><td>Razão Social</td><td>50</td><td>34</td><td>83</td><td>X</td></tr>
<tr><td>4</td><td>Endereço</td><td>50</td><td>84</td><td>133</td><td>X</td></tr>
<tr><td>5</td><td>CEP</td><td>9</td><td>134</td><td>142</td><td>X</td></tr>
<tr><td>6</td><td>Bairro</td><td>30</td><td>143</td><td>172</td><td>X</td></tr>
<tr><td>7</td><td>Município</td><td>30</td><td>173</td><td>202</td><td>X</td></tr>
<tr><td>8</td><td>UF</td><td>2</td><td>203</td><td>204</td><td>X</td></tr>
<tr><td>9</td><td>Responsável pela apresentação</td><td>30</td><td>205</td><td>234</td><td>X</td></tr>
<tr><td>10</td><td>Cargo</td><td>20</td><td>235</td><td>254</td><td>X</td></tr>
<tr><td>11</td><td>Telefone</td><td>12</td><td>255</td><td>266</td><td>N</td></tr>
<tr><td>12</td><td>e-mail</td><td>40</td><td>267</td><td>306</td><td>X</td></tr>
<tr><td>13</td><td>Quantidade de registros do arquivo Mestre do Documento Fiscal</td><td>7</td><td>307</td><td>313</td><td>N</td></tr>
<tr><td>14</td><td>Quantidade de notas fiscais canceladas</td><td>7</td><td>314</td><td>320</td><td>N</td></tr>
<tr><td>15</td><td>Data de emissão do primeiro documento fiscal</td><td>8</td><td>321</td><td>328</td><td>N</td></tr>
<tr><td>16</td><td>Data de emissão do último documento fiscal</td><td>8</td><td>329</td><td>336</td><td>N</td></tr>
<tr><td>17</td><td>Número do primeiro documento fiscal</td><td>9</td><td>337</td><td>345</td><td>N</td></tr>
<tr><td>18</td><td>Número do último documento fiscal</td><td>9</td><td>346</td><td>354</td><td>N</td></tr>
<tr><td>19</td><td>Valor Total (com 2 decimais)</td><td>14</td><td>355</td><td>368</td><td>N</td></tr>
<tr><td>20</td><td>BC ICMS (com 2 decimais)</td><td>14</td><td>369</td><td>382</td><td>N</td></tr>
<tr><td>21</td><td>ICMS (com 2 decimais)</td><td>14</td><td>383</td><td>396</td><td>N</td></tr>
<tr><td>22</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>14</td><td>397</td><td>410</td><td>N</td></tr>
<tr><td>23</td><td>Outros valores que não compõe a BC do ICMS (com 2 decimais)</td><td>14</td><td>411</td><td>424</td><td>N</td></tr>
<tr><td>24</td><td>Nome do Arquivo Mestre do Documento Fiscal</td><td>15</td><td>425</td><td>439</td><td>X</td></tr>
<tr><td>25</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>440</td><td>440</td><td>X</td></tr>
<tr><td>26</td><td>Código de Autenticação Digital do arquivo Mestre do Documento Fiscal</td><td>32</td><td>441</td><td>472</td><td>X</td></tr>
<tr><td>27</td><td>Quantidade de registros do arquivo Item de Documento Fiscal</td><td>9</td><td>473</td><td>481</td><td>N</td></tr>
<tr><td>28</td><td>Quantidade de itens cancelados</td><td>7</td><td>482</td><td>488</td><td>N</td></tr>
<tr><td>29</td><td>Data de emissão do primeiro documento fiscal</td><td>8</td><td>489</td><td>496</td><td>N</td></tr>
<tr><td>30</td><td>Data de emissão do último documento fiscal</td><td>8</td><td>497</td><td>504</td><td>N</td></tr>
<tr><td>31</td><td>Número do primeiro documento fiscal</td><td>9</td><td>505</td><td>513</td><td>N</td></tr>
<tr><td>32</td><td>Número do último documento fiscal</td><td>9</td><td>514</td><td>522</td><td>N</td></tr>
<tr><td>33</td><td>Total (com 2 decimais)</td><td>14</td><td>523</td><td>536</td><td>N</td></tr>
<tr><td>34</td><td>Descontos (com 2 decimais)</td><td>14</td><td>537</td><td>550</td><td>N</td></tr>
<tr><td>35</td><td>Acréscimos e Despesas Acessórias (com 2 decimais)</td><td>14</td><td>551</td><td>564</td><td>N</td></tr>
<tr><td>36</td><td>BC ICMS (com 2 decimais)</td><td>14</td><td>565</td><td>578</td><td>N</td></tr>
<tr><td>37</td><td>ICMS (com 2 decimais)</td><td>14</td><td>579</td><td>592</td><td>N</td></tr>
<tr><td>38</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>14</td><td>593</td><td>606</td><td>N</td></tr>
<tr><td>39</td><td>Outros valores que não compõe a BC do ICMS (com 2 decimais)</td><td>14</td><td>607</td><td>620</td><td>N</td></tr>
<tr><td>40</td><td>Nome do Arquivo Item do Documento Fiscal</td><td>15</td><td>621</td><td>635</td><td>X</td></tr>
<tr><td>41</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>636</td><td>636</td><td>X</td></tr>
<tr><td>42</td><td>Código de Autenticação Digital do arquivo Item de Documento Fiscal</td><td>32</td><td>637</td><td>668</td><td>X</td></tr>
<tr><td>43</td><td>Quantidade de registros do arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>7</td><td>669</td><td>675</td><td>N</td></tr>
<tr><td>44</td><td>Nome do Arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>15</td><td>676</td><td>690</td><td>X</td></tr>
<tr><td>45</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>691</td><td>691</td><td>X</td></tr>
<tr><td>46</td><td>Código de Autenticação Digital do arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>32</td><td>692</td><td>723</td><td>X</td></tr>
<tr><td>47</td><td>Versão do programa Validador utilizado na validação</td><td>3</td><td>724</td><td>726</td><td>N</td></tr>
<tr><td>48</td><td>Chave de Controle do Recibo de Entrega</td><td>9</td><td>727</td><td>732</td><td>X</td></tr>
<tr><td>49</td><td>Quantidade de Advertências encontradas</td><td>9</td><td>733</td><td>741</td><td>N</td></tr>
<tr><td>50</td><td>Brancos - reservado para uso futuro</td><td>24</td><td>742</td><td>765</td><td>X</td></tr>
<tr><td>51</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>766</td><td>797</td><td>X</td></tr>
<tr><td></td><td>Total</td><td>797</td><td></td><td></td><td></td></tr>
</table>

8.2. Observações

8.2.1. Identificação do Estabelecimento Informante

8.2.1.1. Campo 01 - CPNJ, no formato 99.999.999/9999-99

8.2.1.2. Campo 02 - Inscrição Estadual, no formato utilizado pela unidade federada

8.2.1.3. Campo 03 - Razão Social ou Denominação

8.2.1.4. Campo 04 - Endereço completo

8.2.1.5. Campo 05 - CEP, no formato 99999-999

8.2.1.6. Campo 06 - Bairro

8.2.1.7. Campo 07 - Município

8.2.1.8. Campo 08 - Sigla da unidade da federação

8.2.2. Identificação da pessoa responsável pelas informações

8.2.2.1. Campo 09 - Nome

8.2.2.2. Campo 10 - Cargo

8.2.2.3. Campo 11 - Telefone de contato

8.2.2.4. Campo 12 - e-mail de contato

8.2.3. Informações relativas ao Arquivo MESTRE DE DOCUMENTO FISCAL

8.2.3.1. Campo 13 - Quantidade de registros do arquivo MESTRE DE DOCUMENTO FISCAL

8.2.3.2. Campo 14 - Quantidade de documentos fiscais cancelados

8.2.3.3. Campo 15 - Data de emissão do primeiro documento fiscal

8.2.3.4. Campo 16 - Data de emissão do último documento fiscal

8.2.3.5. Campo 17 - Número do primeiro documento fiscal

8.2.3.6. Campo 18 - Número do último documento fiscal

8.2.3.7. Campo 19 - Somatório do Valor Total (campo 14 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados

8.2.3.8. Campo 20 - Somatório da BC ICMS (campo 15 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.9. Campo 21 - Somatório do ICMS (campo 16 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados

8.2.3.10. Campo 22 - Somatório das Operações isentas ou não tributadas (campo 17 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados

8.2.3.11. Campo 23 - Somatório dos Outros valores que não compõe a BC do ICMS (campo 18 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados

8.2.3.12. Campo 24 - Nome do arquivo MESTRE DE DOCUMENTO FISCAL

8.2.3.13. Campo 25 - Indicador do Status do arquivo: normal (N) ou substituto (S)

8.2.3.14. Campo 26 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) no arquivo MESTRE DE DOCUMENTO FISCAL

8.2.4. Informações relativas ao arquivo ITEM DE DOCUMENTO FISCAL

8.2.4.1. Campo 27 - Quantidade de registros do arquivo ITEM DE DOCUMENTO FISCAL

8.2.4.2. Campo 28 - Quantidade de registro de Item de Documento Fiscal cancelados

8.2.4.3. Campo 29 - Data de emissão do primeiro documento fiscal

8.2.4.4. Campo 30 - Data de emissão do último documento fiscal

8.2.4.5. Campo 31 - Número do primeiro documento fiscal

8.2.4.6. Campo 32 - Número do último documento fiscal

8.2.4.7. Campo 33 - Somatório do Total (campo 18 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.8. Campo 34 - Somatório dos Descontos (campo 19 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.9. Campo 35 - Somatório dos Acréscimos e Despesas Acessórias (campo 20 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.10. Campo 36 - Somatório da BC ICMS (campo 21 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.11. Campo 37 - Somatório do ICMS (campo 22 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.12. Campo 38 - Somatório das Operações isentas ou não tributadas (campo 23 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.13. Campo 39 - Somatório dos Outros valores que não compõe a BC do ICMS (campo 24 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados

8.2.4.14. Campo 40 - Nome do arquivo ITEM DE DOCUMENTO FISCAL

8.2.4.15. Campo 41 - Indicador do Status do arquivo: normal (N) ou substituto (S)

8.2.4.16. Campo 42 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) no arquivo ITEM DE DOCUMENTO FISCAL

8.2.5. Informações relativas ao arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL

8.2.5.1. Campo 43 - Quantidade de registros do arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL

8.2.5.2. Campo 44 - Nome do arquivo Dados Cadastrais do Destinatário do Documento Fiscal

8.2.5.3. Campo 45 - Indicador do Status do arquivo: normal (N) ou substituto (S)

8.2.5.4. Campo 46 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5) no arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL

8.2.6. Informações de Controle

8.2.6.1. Campo 47 - Versão do programa Validador utilizado para gerar o arquivo de CONTROLE E IDENTIFICAÇÃO

8.2.6.2. Campo 48 - Chave de Controle do Recibo de Entrega

8.2.6.3. Campo 49 - Quantidade de Advertências encontradas na validação

8.2.6.4. Campo 50 - brancos - reservado para uso futuro

8.2.6.5. Campo 51 - Informar o Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5, vide item 11.7) de 128 bits na cadeia de caracteres formado pelos campos 01 a 51.";

h) o subitem 11.5:

"11.5. Tabela de Classificação do Item de Documento Fiscal:

<table>
<tr><td>Grupo</td><td>Código</td><td>Descrição</td></tr>
<tr><td>01. Assinatura</td><td>0101</td><td>Assinatura de serviços de telefonia</td></tr>
<tr><td></td><td>0102</td><td>Assinatura de serviços de comunicação de dados</td></tr>
<tr><td></td><td>0103</td><td>Assinatura de serviços de TV por Assinatura</td></tr>
<tr><td></td><td>0104</td><td>Assinatura de serviços de provimento à internet</td></tr>
<tr><td></td><td>0105</td><td>Assinatura de outros serviços de multimídia</td></tr>
<tr><td></td><td>0199</td><td>Assinatura de outros serviços</td></tr>
<tr><td>02. Habilitação</td><td>0201</td><td>Habilitação de serviços de telefonia</td></tr>
<tr><td></td><td>0202</td><td>Habilitação de serviços de comunicação de dados</td></tr>
<tr><td></td><td>0203</td><td>Habilitação de TV por Assinatura</td></tr>
<tr><td></td><td>0204</td><td>Habilitação de serviços de provimento à internet</td></tr>
<tr><td></td><td>0205</td><td>Habilitação de outros serviços multimídia</td></tr>
<tr><td></td><td>0299</td><td>Habilitação de outros serviços</td></tr>
<tr><td rowspan="16">03. Serviço Medido</td><td>0301</td><td>Serviço Medido - chamadas locais</td></tr>
<tr><td>0302</td><td>Serviço Medido - chamadas interurbanas no Estado</td></tr>
<tr><td>0303</td><td>Serviço Medido - chamadas interurbanas para fora do Estado</td></tr>
<tr><td>0304</td><td>Serviço Medido - chamadas internacionais</td></tr>
<tr><td>0305</td><td>Serviço Medido - Números Especiais (0300/0500/0600/0800/etc.)</td></tr>
<tr><td>0306</td><td>Serviço Medido - comunicação de dados</td></tr>
<tr><td>0307</td><td>Serviço Medido - chamadas originadas em Roaming</td></tr>
<tr><td>0308</td><td>Serviço Medido - chamadas recebidas em Roaming</td></tr>
<tr><td>0309</td><td>Serviço Medido - adicional de chamada</td></tr>
<tr><td>0310</td><td>Serviço Medido - provimento de acesso à Internet</td></tr>
<tr><td>0311</td><td>Serviço Medido - pay-per-view (programação TV)</td></tr>
<tr><td>0312</td><td>Serviço Medido - Mensagem SMS</td></tr>
<tr><td>0313</td><td>Serviço Medido - Mensagem MMS</td></tr>
<tr><td>0314</td><td>Serviço Medido - outros mensagens</td></tr>
<tr><td>0315</td><td>Serviço Medido - serviço multimídia</td></tr>
<tr><td>0399</td><td>Serviço Medido - outros serviços</td></tr>
<tr><td rowspan="8">04. Serviço pré-pago</td><td>0401</td><td>Cartão Telefônico - Telefonia Fixa</td></tr>
<tr><td>0402</td><td>Cartão Telefônico - Telefonia Móvel</td></tr>
<tr><td>0403</td><td>Cartão de Provimento de acesso à internet</td></tr>
<tr><td>0404</td><td>Ficha Telefônica</td></tr>
<tr><td>0405</td><td>Recarga de Créditos - Telefonia Fixa</td></tr>
<tr><td>0406</td><td>Recarga de Créditos - Telefonia Móvel</td></tr>
<tr><td>0407</td><td>Recarga de Créditos - Provimento de acesso à Internet</td></tr>
<tr><td>0499</td><td>Outras cobranças realizadas de assinantes de plano serviço pré-pago</td></tr>
<tr><td>05. Outros Serviços</td><td>0501</td><td>Serviço Adicional (substituição de número, troca de aparelho, emissão de 2ª via de conta, conta detalhada, etc.)</td></tr>
<tr><td></td><td>0502</td><td>Serviço Facilidades (identificador de chamadas, caixa postal, transferência temporária, não-perturbe, etc.)</td></tr>
<tr><td></td><td>0599</td><td>Outros Serviços</td></tr>
<tr><td rowspan="11">06. Energia Elétrica</td><td>0601</td><td>Energia Elétrica - Consumo</td></tr>
<tr><td>0602</td><td>Energia Elétrica - Demanda</td></tr>
<tr><td>0603</td><td>Energia Elétrica - Serviços (Vistoria de unidade consumidora, Aferição de Medidor, Ligação, Religação, Troca de medidor, etc.)</td></tr>
<tr><td>0604</td><td>Energia Elétrica - Encargos Emergenciais</td></tr>
<tr><td>0605</td><td>Tarifa de Uso dos Sistemas de Distribuição de Energia Elétrica - TUSD - Consumidor Cativo</td></tr>
<tr><td>0606</td><td>Tarifa de Uso dos Sistemas de Distribuição de Energia Elétrica - TUSD - Consumidor Livre</td></tr>
<tr><td>0607</td><td>Encargos de Conexão</td></tr>
<tr><td>0608</td><td>Tarifa de Uso dos Sistemas de Transmissão de Energia Elétrica - TUST - Consumidor Cativo</td></tr>
<tr><td>0609</td><td>Tarifa de Uso dos Sistemas de Transmissão de Energia Elétrica - TUST - Consumidor Livre</td></tr>
<tr><td>0610</td><td>Subvenção econômica para consumidores da subclasse "baixa renda"</td></tr>
<tr><td>0699</td><td>Energia Elétrica - Outros</td></tr>
<tr><td rowspan="10">07. Disponibilização de meios ou equipamentos</td><td>0701</td><td>de Aparelho Telefônico</td></tr>
<tr><td>0702</td><td>de Aparelho Identificador de chamadas</td></tr>
<tr><td>0703</td><td>de Modem</td></tr>
<tr><td>0704</td><td>de Rack</td></tr>
<tr><td>0705</td><td>de Sala/Recinto</td></tr>
<tr><td>0706</td><td>de Roteador</td></tr>
<tr><td>0707</td><td>de Servidor</td></tr>
<tr><td>0708</td><td>de Multiplexador</td></tr>
<tr><td>0709</td><td>de Decodificador/Conversor</td></tr>
<tr><td>0799</td><td>Outras disponibilizações</td></tr>
<tr><td>08. Cobranças</td><td>0801</td><td>Cobrança de Serviços de Terceiros</td></tr>
<tr><td></td><td>0802</td><td>Cobrança de Seguros</td></tr>
<tr><td></td><td>0803</td><td>Cobrança de Financiamento de Aparelho/Serviços</td></tr>
<tr><td></td><td>0804</td><td>Cobrança de Juros de Mora</td></tr>
<tr><td></td><td>0805</td><td>Cobrança de Multa de Mora</td></tr>
<tr><td></td><td>0806</td><td>Cobrança de Conta de meses anteriores</td></tr>
<tr><td></td><td>0807</td><td>Cobrança de Taxa Iluminação Pública</td></tr>
<tr><td></td><td>0808</td><td>Retenção de ICMS-ST</td></tr>
<tr><td></td><td>0899</td><td>Outras Cobranças</td></tr>
<tr><td>09. Deduções</td><td>0901</td><td>Dedução relativa a impugnação de serviços</td></tr>
<tr><td></td><td>0902</td><td>Dedução referente ajuste de conta</td></tr>
<tr><td></td><td>0903</td><td>Redutor – Energia Elétrica - In Nº 306/2003<br>(PIS/COFINS/IRPJ/CSLL)</td></tr>
<tr><td></td><td>0904</td><td>Dedução relativa à multa pela interrupção de fornecimento</td></tr>
<tr><td></td><td>0905</td><td>Dedução relativa à distribuição de dividendos Eletrobrás</td></tr>
<tr><td></td><td>0906</td><td>Dedução relativa à subvenção econômica para consumidores da subclasse "baixa renda"</td></tr>
<tr><td></td><td>0999</td><td>Outras deduções</td></tr>
<tr><td>10. Serviço não medido</td><td>1001</td><td>Serviço não medido de serviços de telefonia</td></tr>
<tr><td></td><td>1002</td><td>Serviço não medido de serviços de comunicação de dados</td></tr>
<tr><td></td><td>1003</td><td>Serviço não medido de serviços de TV por Assinatura</td></tr>
<tr><td></td><td>1004</td><td>Serviço não medido de serviços de provimento à internet</td></tr>
<tr><td></td><td>1005</td><td>Serviço não medido de outros serviços de multimídia</td></tr>
<tr><td></td><td>1099</td><td>Serviço não medido de outros serviços"</td></tr>
</table>

**Cláusula segunda**

Fica acrescentado o parágrafo único à cláusula oitava do Convênio ICMS 115/03 , com a seguinte redação:

"Parágrafo Único. A unidade federada que adotar o Leiaute Fiscal de Processamento de Dados aprovado pelo Ato Cotepe nº 34/05 poderá, a seu critério, dispensar a geração dos registros C500, C510, C520, C530, C540, D200, D210, D220, D230 e D240 para os documentos fiscais emitidos em via única, nos termos deste convênio.".

Cláusula terceira

Ficam acrescentados os subitens a seguir indicados ao Manual de Orientação, Anexo Único do Convênio ICMS 115/03 , com as seguintes redações:

I - o subitem 4.4.3:

"4.4.3. O conjunto de arquivos MESTRE DE DOCUMENTO FISCAL, ITEM DE DOCUMENTO FISCAL, DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL e CONTROLE E IDENTIFICAÇÃO pertencentes ao mesmo volume devem ser gravados em um único CD-R ou DVD-R, ficando a critério do contribuinte a gravação de mais de um conjunto de arquivos na mesma mídia.";

II - o subitem 4.4. 4:

"4.4.4. A versão atual do programa de consulta de notas fiscais eNotaFiscal.exe deverá ser gravada em cada CD-R ou DVD-R utilizado na geração dos arquivos.".

Cláusula quarta

A classificação prevista no Grupo 10 da Tabela de Classificação de Item de Documento Fiscal, exceto em relação ao código 1002, do Manual de Orientação, Anexo Único do Convênio ICMS 115/03 , não se aplica aos Estados do Amazonas, Goiás, Mato Grosso, Mato Grosso do Sul e Tocantins e ao Distrito Federal.

Cláusula quinta

Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, e a gravação dos arquivos magnéticos na forma estabelecida por este convênio será obrigatória em relação aos fatos geradores ocorridos a partir de:

I - 1 º de julho de 2006, para o Estado do Espírito Santo;

II - 1 º de janeiro de 2006, para os demais Estados.

Mata de São João, BA, 16 de dezembro de 2005.
