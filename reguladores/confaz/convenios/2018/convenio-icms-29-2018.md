---
titulo: "Convênio ICMS nº 29, de 3 de abril de 2018"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Convênio ICMS"
numero: "29"
data: 2018-04-03
ementa: "Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 04.04.18, pelo Despacho 51/18."
data_publicacao: "2018-04-04"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/convenios/2018/CV029_18"
sha256_html_fonte: "b256192cf12569d7f8c5af6dffc7ac85fc1ffda4b34373f40f2aa5b4f273a9d9"
baixado_em: 2026-11-23
---
# Convênio ICMS nº 29, de 3 de abril de 2018

CONVÊNIO ICMS 29/18, DE 3 DE ABRIL DE 2018

Publicado no DOU de 04.04.18, pelo Despacho 51/18.

Altera o Convênio ICMS 115/03, que dispõe sobre a uniformização e disciplina a emissão, escrituração, manutenção e prestação das informações dos documentos fiscais emitidos em via única por sistema eletrônico de processamento de dados para contribuintes prestadores de serviços de comunicação e fornecedores de energia elétrica.

**O Conselho Nacional de Política Fazendária - CONFAZ,** na sua 168ª Reunião Ordinária, realizada em Brasília, DF, no dia 3 de abril de 2018, tendo em vista o disposto no art. 199 do Código Tributário Nacional (Lei nº 5.172, de 25 de outubro de 1966), resolve celebrar o seguinte

C O N V Ê N I O

**Cláusula primeira** Os dispositivos adiante indicados do Convênio ICMS 115/03, de 12 de dezembro de 2003, passam a vigorar com as seguintes redações:

I - o item 2.1.2 do Anexo Único:

“2.1.2 Numerar os documentos fiscais em ordem crescente e consecutiva de 000.000.001 a 999.999.999, de forma contínua, sem intervalo ou quebra de sequência de numeração, devendo ser reiniciada a numeração, em novo volume de mesmo modelo, série e período de apuração, quando atingido este limite;”

II - o item 4.1.3 do Anexo Único:

“4.1.3. Tamanho do registro: 425 bytes para o arquivo MESTRE DE DOCUMENTO FISCAL, 287 bytes para o arquivo de DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL, 331 bytes para o arquivo ITEM DE DOCUMENTO FISCAL e 1.335 bytes para o arquivo CONTROLE E IDENTIFICAÇÃO, acrescidos de CR/LF (Carriage Return/Line Feed) ao final de cada registro;”;

III - o item 5.2.4.1.5 do Anexo Único:

“5.2.4.1.5. Nas hipóteses de situação “R” ou “C”, deve ser preenchido o campo 34 - “Informações Adicionais” (item 5.2.5.10).”

IV - o item 5.2.5.2 do Anexo Único:

“5.2.5.2. Campo 26 - Em se tratando de plano de prestação de serviço telefônico corporativo, familiar ou similares, informar o número do terminal telefônico principal do plano. Informar a localidade de registro e o número no formato “LLNNNNNNNN”, onde “LL” é o código da localidade e “NNNNNNNN”, o número de identificação do terminal telefônico principal. No caso de número de identificação do terminal com 9 (nove) dígitos, utilizar o formato “LLNNNNNNNNN”. Para planos individuais e nota fiscal modelo 6, o campo deve ser preenchido com brancos. A seguir, exemplo hipotético de preenchimento dos campos dos registros mestre referentes a um plano corporativo composto por 4 terminais telefônicos, sendo que o primeiro é o terminal principal e os demais terminais vinculados. O quinto registro refere-se a um terminal telefônico de plano individual, não relacionado com os anteriores:

| **TERMINAL** | **CAMPO 22 DO REGISTRO MESTRE** | **CAMPO 26 DO REGISTRO MESTRE** |
| --- | --- | --- |
| (11)95555-0001 | 11955550001 | 11955550001 |
| (11)95555-0002 | 11955550002 | 11955550001 |
| (11)95555-0003 | 19555550003 | 11955550001 |
| (11)95555-0004 | 11955550004 | 11955550001 |
| (11)99999-1234 | 11999991234 |  |

V - o item 8.1 do Anexo Único:

“8.1. Para cada volume, o Programa Validador de Arquivos criará um arquivo de controle e identificação, que será composto por um único registro, com as seguintes informações:

<table>
<tr><td rowspan="2"><strong>Campo</strong><br><strong>nº</strong></td><td rowspan="2"><strong>Conteúdo</strong></td><td rowspan="2"><strong>Tamanho</strong></td><td colspan="2"><strong>Posição</strong></td><td rowspan="2"><strong>Formato</strong></td></tr>
<tr><td><strong>Inicial</strong></td><td><strong>Final</strong></td></tr>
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
<tr><td>11</td><td>Telefone</td><td>12</td><td>255</td><td>266</td><td>X</td></tr>
<tr><td>12</td><td>E-mail</td><td>40</td><td>267</td><td>306</td><td>X</td></tr>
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
<tr><td>24</td><td>Nome do Arquivo Mestre do Documento Fiscal</td><td>40</td><td>425</td><td>464</td><td>X</td></tr>
<tr><td>25</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>465</td><td>465</td><td>X</td></tr>
<tr><td>26</td><td>Código de Autenticação Digital do arquivo Mestre do Documento Fiscal</td><td>32</td><td>466</td><td>497</td><td>X</td></tr>
<tr><td>27</td><td>Quantidade de registros do arquivo Item de Documento Fiscal</td><td>9</td><td>498</td><td>506</td><td>N</td></tr>
<tr><td>28</td><td>Quantidade de itens cancelados</td><td>7</td><td>507</td><td>513</td><td>N</td></tr>
<tr><td>29</td><td>Data de emissão do primeiro documento fiscal</td><td>8</td><td>514</td><td>521</td><td>N</td></tr>
<tr><td>30</td><td>Data de emissão do último documento fiscal</td><td>8</td><td>522</td><td>529</td><td>N</td></tr>
<tr><td>31</td><td>Número do primeiro documento fiscal</td><td>9</td><td>530</td><td>538</td><td>N</td></tr>
<tr><td>32</td><td>Número do último documento fiscal</td><td>9</td><td>539</td><td>547</td><td>N</td></tr>
<tr><td>33</td><td>Total (com 2 decimais)</td><td>14</td><td>548</td><td>561</td><td>N</td></tr>
<tr><td>34</td><td>Descontos (com 2 decimais)</td><td>14</td><td>562</td><td>575</td><td>N</td></tr>
<tr><td>35</td><td>Acréscimos e Despesas Acessórias (com 2 decimais)</td><td>14</td><td>576</td><td>589</td><td>N</td></tr>
<tr><td>36</td><td>BC ICMS (com 2 decimais)</td><td>14</td><td>590</td><td>603</td><td>N</td></tr>
<tr><td>37</td><td>ICMS (com 2 decimais)</td><td>14</td><td>604</td><td>617</td><td>N</td></tr>
<tr><td>38</td><td>Operações Isentas ou não tributadas (com 2 decimais)</td><td>14</td><td>618</td><td>631</td><td>N</td></tr>
<tr><td>39</td><td>Outros valores que não compõem a BC do ICMS (com 2 decimais)</td><td>14</td><td>632</td><td>645</td><td>N</td></tr>
<tr><td>40</td><td>Nome do Arquivo Item do Documento Fiscal</td><td>40</td><td>646</td><td>685</td><td>X</td></tr>
<tr><td>41</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>686</td><td>686</td><td>X</td></tr>
<tr><td>42</td><td>Código de Autenticação Digital do arquivo Item de Documento Fiscal</td><td>32</td><td>687</td><td>718</td><td>X</td></tr>
<tr><td>43</td><td>Quantidade de registros do arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>7</td><td>719</td><td>725</td><td>N</td></tr>
<tr><td>44</td><td>Nome do Arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>40</td><td>726</td><td>765</td><td>X</td></tr>
<tr><td>45</td><td>Status de retificação ou substituição do arquivo</td><td>1</td><td>766</td><td>766</td><td>X</td></tr>
<tr><td>46</td><td>Código de Autenticação Digital do arquivo Dados Cadastrais do Destinatário do Documento Fiscal</td><td>32</td><td>767</td><td>798</td><td>X</td></tr>
<tr><td>47</td><td>Versão do programa Validador utilizado na validação</td><td>3</td><td>799</td><td>801</td><td>N</td></tr>
<tr><td>48</td><td>Chave de Controle do Recibo de Entrega</td><td>6</td><td>802</td><td>807</td><td>X</td></tr>
<tr><td>49</td><td>Quantidade de Advertências encontradas</td><td>9</td><td>808</td><td>816</td><td>N</td></tr>
<tr><td>50</td><td>Referência</td><td>4</td><td>817</td><td>820</td><td>N</td></tr>
<tr><td>51</td><td>Modelo</td><td>2</td><td>821</td><td>822</td><td>N</td></tr>
<tr><td>52</td><td>Série</td><td>3</td><td>823</td><td>825</td><td>X</td></tr>
<tr><td>53</td><td>Volume</td><td>3</td><td>826</td><td>828</td><td>X</td></tr>
<tr><td>54</td><td>Situação Versão</td><td>3</td><td>829</td><td>831</td><td>X</td></tr>
<tr><td>55</td><td>Nome do arquivo compactado</td><td>60</td><td>832</td><td>891</td><td>X</td></tr>
<tr><td>56</td><td>Brancos - reservado para uso futuro</td><td>9</td><td>892</td><td>900</td><td>N</td></tr>
<tr><td>57</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>901</td><td>914</td><td>N</td></tr>
<tr><td>58</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>915</td><td>928</td><td>N</td></tr>
<tr><td>59</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>929</td><td>942</td><td>N</td></tr>
<tr><td>60</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>943</td><td>956</td><td>N</td></tr>
<tr><td>61</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>957</td><td>970</td><td>N</td></tr>
<tr><td>62</td><td>Brancos - reservado para uso futuro</td><td>9</td><td>971</td><td>979</td><td>N</td></tr>
<tr><td>63</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>980</td><td>993</td><td>N</td></tr>
<tr><td>64</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>994</td><td>1007</td><td>N</td></tr>
<tr><td>65</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1008</td><td>1021</td><td>N</td></tr>
<tr><td>66</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1022</td><td>1035</td><td>N</td></tr>
<tr><td>67</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1036</td><td>1049</td><td>N</td></tr>
<tr><td>68</td><td>Brancos - reservado para uso futuro</td><td>9</td><td>1050</td><td>1058</td><td>N</td></tr>
<tr><td>69</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1059</td><td>1072</td><td>N</td></tr>
<tr><td>70</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1073</td><td>1086</td><td>N</td></tr>
<tr><td>71</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1087</td><td>1100</td><td>N</td></tr>
<tr><td>72</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1101</td><td>1114</td><td>N</td></tr>
<tr><td>73</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1115</td><td>1128</td><td>N</td></tr>
<tr><td>74</td><td>Brancos - reservado para uso futuro</td><td>9</td><td>1129</td><td>1137</td><td>N</td></tr>
<tr><td>75</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1138</td><td>1151</td><td>N</td></tr>
<tr><td>76</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1152</td><td>1165</td><td>N</td></tr>
<tr><td>77</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1166</td><td>1179</td><td>N</td></tr>
<tr><td>78</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1180</td><td>1193</td><td>N</td></tr>
<tr><td>79</td><td>Brancos - reservado para uso futuro</td><td>14</td><td>1194</td><td>1207</td><td>N</td></tr>
<tr><td>80</td><td>Brancos - reservado para uso futuro</td><td>32</td><td>1208</td><td>1239</td><td>X</td></tr>
<tr><td>81</td><td>Brancos - reservado para uso futuro</td><td>64</td><td>1240</td><td>1303</td><td>X</td></tr>
<tr><td>82</td><td>Código de Autenticação Digital do registro</td><td>32</td><td>1304</td><td>1335</td><td>X</td></tr>
<tr><td></td><td><strong>Total</strong></td><td><strong>1335</strong></td><td></td><td></td><td></td></tr>
</table>

”

VI - o item 8.2 do Anexo Único:

“8.2. Observações

8.2.1. Identificação do Estabelecimento Informante:

8.2.1.1. Campo 01 - CPNJ, no formato 99.999.999/9999-99;

8.2.1.2. Campo 02 - Inscrição Estadual, no formato utilizado pela unidade federada;

8.2.1.3. Campo 03 - Razão Social ou Denominação;

8.2.1.4. Campo 04 - Endereço completo;

8.2.1.5. Campo 05 - CEP, no formato 99999-999;

8.2.1.6. Campo 06 - Bairro;

8.2.1.7. Campo 07 - Município;

8.2.1.8. Campo 08 - Sigla da unidade da federação;

8.2.2. Identificação da pessoa responsável pelas informações;

8.2.2.1. Campo 09 - Nome;

8.2.2.2. Campo 10 - Cargo;

8.2.2.3. Campo 11 - Telefone de contato, no formato LL-NNNNNNNNN, totalizando 12 posições, podendo conter 1 (um) espaço em branco à direita quando o telefone for de 8 dígitos;

8.2.2.4. Campo 12 - E-mail de contato;

8.2.3. Informações relativas ao Arquivo MESTRE DE DOCUMENTO FISCAL;

8.2.3.1. Campo 13 - Quantidade de registros do arquivo MESTRE DE DOCUMENTO FISCAL;

8.2.3.2. Campo 14 - Quantidade de documentos fiscais cancelados;

8.2.3.3. Campo 15 - Data de emissão do primeiro documento fiscal;

8.2.3.4. Campo 16 - Data de emissão do último documento fiscal;

8.2.3.5. Campo 17 - Número do primeiro documento fiscal;

8.2.3.6. Campo 18 - Número do último documento fiscal;

8.2.3.7. Campo 19 - Somatório do Valor Total (campo 14 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.8. Campo 20 - Somatório da BC ICMS (campo 15 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.9. Campo 21 - Somatório do ICMS (campo 16 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.10. Campo 22 - Somatório das Operações isentas ou não tributadas (campo 17 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.11. Campo 23 - Somatório dos Outros valores que não compõem a BC do ICMS (campo 18 do arquivo MESTRE DE DOCUMENTO FISCAL), não incluir os valores dos documentos fiscais cancelados;

8.2.3.12. Campo 24 - Nome do arquivo MESTRE DE DOCUMENTO FISCAL;

8.2.3.13. Campo 25 - Indicador do Status do arquivo: normal (N) ou substituto (S);

8.2.3.14. Campo 26 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5) no arquivo MESTRE DE DOCUMENTO FISCAL;

8.2.4. Informações relativas ao arquivo ITEM DE DOCUMENTO FISCAL:

8.2.4.1. Campo 27 - Quantidade de registros do arquivo ITEM DE DOCUMENTO FISCAL;

8.2.4.2. Campo 28 - Quantidade de registro de Item de Documento Fiscal cancelados;

8.2.4.3. Campo 29 - Data de emissão do primeiro documento fiscal;

8.2.4.4. Campo 30 - Data de emissão do último documento fiscal;

8.2.4.5. Campo 31 - Número do primeiro documento fiscal;

8.2.4.6. Campo 32 - Número do último documento fiscal;

8.2.4.7. Campo 33 - Somatório do Total (campo 18 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.8. Campo 34 - Somatório dos Descontos (campo 19 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.9. Campo 35 - Somatório dos Acréscimos e Despesas Acessórias (campo 20 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.10. Campo 36 - Somatório da BC ICMS (campo 21 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.11. Campo 37 - Somatório do ICMS (campo 22 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.12. Campo 38 - Somatório das Operações isentas ou não tributadas (campo 23 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.13. Campo 39 - Somatório dos Outros valores que não compõem a BC do ICMS (campo 24 do arquivo ITEM DE DOCUMENTO FISCAL), não incluir os valores dos itens cancelados;

8.2.4.14. Campo 40 - Nome do arquivo ITEM DE DOCUMENTO FISCAL;

8.2.4.15. Campo 41 - Indicador do Status do arquivo: normal (N) ou substituto (S);

8.2.4.16. Campo 42 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5) no arquivo ITEM DE DOCUMENTO FISCAL;

8.2.5. Informações relativas ao arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL;

8.2.5.1. Campo 43 - Quantidade de registros do arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL;

8.2.5.2. Campo 44 - Nome do arquivo Dados Cadastrais do Destinatário do Documento Fiscal;

8.2.5.3. Campo 45 - Indicador do Status do arquivo: normal (N) ou substituto (S);

8.2.5.4. Campo 46 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5) no arquivo DADOS CADASTRAIS DO DESTINATÁRIO DO DOCUMENTO FISCAL;

8.2.6. Informações de Controle:

8.2.6.1. Campo 47 - Versão do programa Validador utilizado para gerar o arquivo de CONTROLE E IDENTIFICAÇÃO;

8.2.6.2. Campo 48 - Chave de Controle do Recibo de Entrega;

8.2.6.3. Campo 49 - Quantidade de Advertências encontradas na validação;

8.2.6.4. Campo 50 - Ano e mês da referência de apuração do ICMS, no formato AAMM;

8.2.6.5. Campo 51 - Modelo do documento fiscal;

8.2.6.6. Campo 52 - Série do documento fiscal;

8.2.6.7. Campo 53 - Número sequencial do volume do arquivo Mestre;

8.2.6.8. Campo 54 - Situação e versão do arquivo (N01 = Normal, S01 = 1º substituto, S02 = 2º substituto, ...);

8.2.6.9. Campo 55 - Nome do arquivo compactado, para transmissão via TED;

8.2.6.10. Campo 56 - Brancos - reservado para uso futuro;

8.2.6.11. Campo 57 - Brancos - reservado para uso futuro;

8.2.6.12. Campo 58 - Brancos - reservado para uso futuro;

8.2.6.13. Campo 59 - Brancos - reservado para uso futuro;

8.2.6.14. Campo 60 - Brancos - reservado para uso futuro;

8.2.6.15. Campo 61 - Brancos - reservado para uso futuro;

8.2.6.16. Campo 62 - Brancos - reservado para uso futuro;

8.2.6.17. Campo 63 - Brancos - reservado para uso futuro;

8.2.6.18. Campo 64 - Brancos - reservado para uso futuro;

8.2.6.19. Campo 65 - Brancos - reservado para uso futuro;

8.2.6.20. Campo 66 - Brancos - reservado para uso futuro;

8.2.6.21. Campo 67 - Brancos - reservado para uso futuro;

8.2.6.22. Campo 68 - Brancos - reservado para uso futuro;

8.2.6.23. Campo 69 - Brancos - reservado para uso futuro;

8.2.6.24. Campo 70 - Brancos - reservado para uso futuro;

8.2.6.25. Campo 71 - Brancos - reservado para uso futuro;

8.2.6.26. Campo 72 - Brancos - reservado para uso futuro;

8.2.6.27. Campo 73 - Brancos - reservado para uso futuro;

8.2.6.28. Campo 74 - Brancos - reservado para uso futuro;

8.2.6.29. Campo 75 - Brancos - reservado para uso futuro;

8.2.6.30. Campo 76 - Brancos - reservado para uso futuro;

8.2.6.31. Campo 77 - Brancos - reservado para uso futuro;

8.2.6.32. Campo 78 - Brancos - reservado para uso futuro;

8.2.6.33. Campo 79 - Brancos - reservado para uso futuro;

8.2.6.34. Campo 80 - Brancos - reservado para uso futuro;

8.2.6.35. Campo 81 - Brancos - reservado para uso futuro;

8.2.6.36. Campo 82 - Código de autenticação digital obtido através da aplicação do algoritmo MD5 (Message Digest 5) de 128 bits na cadeia de caracteres formada pelos campos 01 a 81.”

**Cláusula segunda** O item 5.2.5.2.1 fica acrescentado ao Anexo Único do Convênio ICMS 115/03, de 12 de dezembro de 2003, com a seguinte redação:

“5.2.5.2.1 Nos casos de planos de prestação de serviço telefônico corporativo, familiar ou similares, em substituição ao procedimento estabelecido no item 5.2.5.2 para emissão de um documento fiscal para cada terminal desse plano, a prestadora de serviço poderá emitir um único documento fiscal para o terminal principal englobando o valor total do plano (corporativo, familiar ou similar), desde que as demais informações inerentes aos terminais vinculados ao terminal principal sejam apresentadas em arquivo distinto, conforme leiaute estabelecido no Ato Cotepe 74/2017.”.

**Cláusula terceira** Fica revogado inciso VI da cláusula segunda do Convênio ICMS 115/03.

**Cláusula quarta** Ficam convalidados os procedimentos relativos à entrega dos arquivos de que trata o Manual de Orientação, Anexo Único, do Convênio ICMS 115/03, com as alterações introduzidas por este convênio, no período de 1º de janeiro de 2017 até a data de início de vigência deste convênio.

**Cláusula quinta** Este convênio entra em vigor na data de sua publicação no Diário Oficial da União, produzindo efeitos a partir do primeiro dia do segundo mês subsequente ao da sua publicação.
