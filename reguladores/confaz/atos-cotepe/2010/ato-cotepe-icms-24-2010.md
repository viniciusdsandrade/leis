---
titulo: "Ato COTEPE/ICMS nº 24, de 21 de julho de 2010"
orgao: "Conselho Nacional de Política Fazendária (CONFAZ)"
tipo: "Ato COTEPE/ICMS"
numero: "24"
data: 2010-07-21
ementa: "Dispõe sobre as especificações técnicas para a geração de arquivo eletrônico contendo dados para identificar e comprovar o recolhimento indevido do imposto."
revogada: null
versao_texto: "texto do portal do CONFAZ (www.confaz.fazenda.gov.br), com as notas de alteração, prorrogação e revogação que o portal acrescenta ao ato; não substitui a publicação no Diário Oficial da União"
publicacao: "Publicado no DOU de 22.07.10."
data_publicacao: "2010-07-22"
fonte: "https://www.confaz.fazenda.gov.br/legislacao/atos/2010/ac024_10"
sha256_html_fonte: "34115bc4967e3464e136d83e36a8c3b2a30837098698f67bc760aacac11f14b1"
baixado_em: 2026-11-28
---
# Ato COTEPE/ICMS nº 24, de 21 de julho de 2010

ATO COTEPE/ICMS Nº 24, DE 21 DE JULHO DE 2010

· Publicado no DOU de 22.07.10.

· Alterado pelo Ato COTEPE/ICMS 22/13 .

Dispõe sobre as especificações técnicas para a geração de arquivo eletrônico contendo dados para identificar e comprovar o recolhimento indevido do imposto.

**O Secretário-Executivo do Conselho Nacional de Política Fazendária - CONFAZ** , no uso de suas atribuições que lhe confere o art. 12, XIII, do Regimento da Comissão Técnica Permanente do ICMS - COTEPE/ICMS, de 12 de dezembro de 1997, por este ato, torna público que a Comissão, na sua 141ª Reunião Ordinária, realizada nos dias 16 a 18 de Junho de 2010, em Brasília, DF, decidiu:

**Art. 1º** Fica instituído, nos termos do Anexo I deste ato, o Manual de Orientação e o leiaute dos arquivos eletrônicos nos termos do disposto no § 4º da cláusula terceira do Convênio ICMS 126/98 , de 11 de dezembro de 1998.

**Art. 2º** Fica instituído, nos termos do Anexo II deste ato, o Recibo de Entrega dos arquivos eletrônicos nos termos do disposto no § 4º da cláusula terceira do Convênio ICMS 126/98 .

**Art. 3º** Este ato entra em vigor na data de sua publicação no Diário Oficial da União.

MANUEL DOS ANJOS MARQUES TEIXEIRA

## ANEXO I — MANUAL DE ORIENTAÇÃO PARA GERAÇÃO DE ARQUIVO DE DADOS

1\. Apresentação:

1.1. Este manual visa estabelecer o procedimento relativo à prestação de informações em meio eletrônico, nos termos do § 3º da cláusula terceira do Convênio ICMS 126/98.

2\. Dados Técnicos da Geração dos Arquivos

2.1. Formato do Arquivo

2.1.1. Formatação: compatível com MS-DOS;

2.1.2. Tamanho do arquivo: 520 bytes, acrescidos de CR/LF (Carriage Return/Line Feed) ao final de cada registro;

2.1.3. Organização: seqüencial;

2.1.4. Codificação: ASCII.

2.2. Formato dos Campos

2.2.1. Numérico (N): sem sinal, não compactado, suprimido o ponto e a vírgula. Alinhado à direita, com zeros à esquerda. Datas devem ser preenchidas no formato ano, mês e dia (AAAAMMDD). Na ausência de informação, o campo deverá ser preenchido com zeros;

2.2.2. Alfanumérico (X): letras, números e caracteres especiais válidos. Alinhado à esquerda, com posições não significativas em branco. Na ausência de informação, o campo deverá ser preenchido com brancos.

2.3. Identificação do Arquivo

2.3.1. Os arquivos serão identificados no formato:

<table><tr><td colspan="26">     <p>      Nome do Arquivo     </p>    </td>   </tr><tr><td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      I     </p>    </td>    <td>     <p>      A     </p>    </td>    <td>     <p>      A     </p>    </td>    <td>     <p>      A     </p>    </td>    <td>     <p>      A     </p>    </td>    <td>     <p>      M     </p>    </td>    <td>     <p>      M     </p>    </td>    <td>     <p>      T     </p>    </td>    <td>     <p>      S     </p>    </td>    <td>     <p>      .     </p>    </td>    <td>     <p>      T     </p>    </td>    <td>     <p>      X     </p>    </td>    <td>     <p>      T     </p>    </td>   </tr><tr><td colspan="14">     <p>      Identificação     </p>    </td>    <td colspan="4">     <p>      Ano     </p>    </td>    <td colspan="2">     <p>      Mês     </p>    </td>    <td>     <p>      Tipo     </p>    </td>    <td>     <p>      Situação     </p>    </td>    <td>     <p>             </p><p></p>         </td>    <td colspan="3">     <p>      Extensão     </p>    </td>   </tr></table>

2.3.1.1. Identificação - CNPJ do contribuinte;

2.3.1.2. Ano - ano do pedido ou da recuperação do imposto, conforme o caso;

2.3.1.3. Mês - mês do pedido ou da recuperação do imposto, conforme o caso;

2.3.1.4. Tipo - tipo do arquivo: “R” – ICMS recuperado diretamente em documento fiscal subseqüente, “E” – ICMS objeto de pedido para estorno de débito;

2.3.1.5. Situação - situação do arquivo: “N” – normal ou “S” – substituto;

2.3.1.6. Extensão - a extensão do arquivo deve ser TXT.

2.4. Tipos de Registros

2.4.1. Registro de Identificação e Controle, destinado à identificação do contribuinte e do responsável pelas informações;

2.4.2. Registro de Itens com ICMS recuperado ou a recuperar, contendo as informações dos itens do documento fiscal cujo imposto foi indevidamente recolhido.

2.4.3. O Registro de Identificação e Controle deverá ser o primeiro do arquivo, seguindo-se a ele os Registros de Itens com ICMS recuperado ou a recuperar classificados pelo modelo, número do documento fiscal, série e data de emissão, em ordem crescente.

3\. Apresentação dos Arquivos

3.1. Gravar o arquivo em mídia não regravável, conforme instruções contidas neste Manual de Orientação;

3.2. Apresentar os arquivos em conjunto com o pedido de autorização, ou em conjunto com os arquivos do Convênio 115/03 de 12 de dezembro de 2003, quando for o caso, ou na forma estabelecida em cada unidade federada;

3.3. Cada mídia deverá ser identificada com os dados do contribuinte e do pedido de autorização, quando for o caso;

3.4. Conservar o arquivo pelo prazo decadencial, para apresentação ao fisco quando exigido;

3.5. A apresentação do arquivo deve ser acompanhada do Recibo de Entrega, conforme modelo constante do Anexo II, preenchido em 2 (duas) vias pela empresa de comunicação, assinado pelo seu contador ou seu representante legal, sendo que uma das vias deve ser devolvida, como recibo de entrega, e deverá conter as mesmas informações prestadas no arquivo.

3.6 Deverá ser realizado controle da autenticidade e integridade do arquivo por meio da utilização do algoritmo MD5 (Message Digest 5, vide item 6.1.), de domínio público, o código gerado deverá constar do recibo de entrega.

4\. Registro de Controle e Identificação:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      CONTEÚDO     </p>    </td>    <td>     <p>      TAM     </p>    </td>    <td>     <p>      DE     </p>    </td>    <td>     <p>      ATÉ     </p>    </td>    <td>     <p>      TIPO     </p>    </td>   </tr><tr><td>     <p>      1     </p>    </td>    <td>     <p>      Tipo do registro     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      2     </p>    </td>    <td>     <p>      CNPJ     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      3     </p>    </td>    <td>     <p>      IE     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      29     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      4     </p>    </td>    <td>     <p>      Razão Social     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      79     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      5     </p>    </td>    <td>     <p>      Endereço     </p>    </td>    <td>     <p>      50     </p>    </td>    <td>     <p>      80     </p>    </td>    <td>     <p>      129     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      6     </p>    </td>    <td>     <p>      CEP     </p>    </td>    <td>     <p>      9     </p>    </td>    <td>     <p>      130     </p>    </td>    <td>     <p>      138     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      7     </p>    </td>    <td>     <p>      Bairro     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      139     </p>    </td>    <td>     <p>      168     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      8     </p>    </td>    <td>     <p>      Município     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      169     </p>    </td>    <td>     <p>      198     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      9     </p>    </td>    <td>     <p>      UF     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      199     </p>    </td>    <td>     <p>      200     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      10     </p>    </td>    <td>     <p>      Responsável pela apresentação     </p>    </td>    <td>     <p>      30     </p>    </td>    <td>     <p>      201     </p>    </td>    <td>     <p>      230     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      11     </p>    </td>    <td>     <p>      Cargo     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      231     </p>    </td>    <td>     <p>      250     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      12     </p>    </td>    <td>     <p>      Telefone     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      251     </p>    </td>    <td>     <p>      262     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      13     </p>    </td>    <td>     <p>      e-mail     </p>    </td>    <td>     <p>      40     </p>    </td>    <td>     <p>      263     </p>    </td>    <td>     <p>      302     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      14     </p>    </td>    <td>     <p>      Quantidade de registros de Itens com ICMS    recuperado ou a recuperar     </p>    </td>    <td>     <p>      7     </p>    </td>    <td>     <p>      303     </p>    </td>    <td>     <p>      309     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      15     </p>    </td>    <td>     <p>      Valor total     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      310     </p>    </td>    <td>     <p>      323     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      16     </p>    </td>    <td>     <p>      BC ICMS     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      324     </p>    </td>    <td>     <p>      337     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      17     </p>    </td>    <td>     <p>      ICMS     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      338     </p>    </td>    <td>     <p>      351     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      18     </p>    </td>    <td>     <p>      ICMS recuperado ou a recuperar     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      352     </p>    </td>    <td>     <p>      365     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      19     </p>    </td>    <td>     <p>      Situação     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      366     </p>    </td>    <td>     <p>      366     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      20     </p>    </td>    <td>     <p>      Brancos     </p>    </td>    <td>     <p>      154     </p>    </td>    <td>     <p>      367     </p>    </td>    <td>     <p>      520     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

4.2. preenchimento:

4.2.1. campo 01 - tipo do registro, preencher com “1”;

4.2.2. campo 02 - informar o CNPJ, sem formatação;

4.2.3. campo 03 - informar a inscrição estadual, sem formatação;

4.2.4. campo 04 - informar o razão social ou denominação;

4.2.5. campo 05 - informar o endereço completo;

4.2.6. campo 06 - informar o CEP, no formato 99999-999;

4.2.7. campo 07 - informar o bairro;

4.2.8. campo 08 - informar o município;

4.2.9. campo 09 - informar a UF, sigla da unidade da federação;

4.2.10. campo 10 - informar o nome do responsável pela apresentação das informações;

4.2.11. campo 11 - informar o cargo do responsável pela apresentação das informações;

4.2.12. campo 12 - informar o telefone de contato do responsável pela apresentação das informações;

4.2.13. campo 13 - informar o e-mail de contato do responsável pela apresentação das informações;

4.2.14. campo 14 - informar a quantidade de registros de Itens com ICMS recuperado ou a recuperar;

4.2.15. campo 15 - informar o somatório do valor total dos serviços, com 2 (dois) decimais;

4.2.16. campo 16 - informar o somatório da base de cálculo do ICMS dos serviços, com 2 (dois) decimais;

4.2.17. campo 17 - informar o somatório do ICMS dos serviços, com 2 (dois) decimais;

4.2.18. campo 18 - informar o somatório do ICMS recuperado ou a recuperar, com 2 (dois) decimais;

4.2.19. campo 19 - informar a situação do arquivo: “N” – normal ou “S” – substituto;

4.2.20. campo 20 - preencher com brancos.

5\. Registro de Itens com ICMS recuperado ou a recuperar:

<table><tr><td>     <p>      Nº     </p>    </td>    <td>     <p>      DESCRICAO     </p>    </td>    <td>     <p>      TAM     </p>    </td>    <td>     <p>      DE     </p>    </td>    <td>     <p>      ATE     </p>    </td>    <td>     <p>      TIPO     </p>    </td>   </tr><tr><td>     <p>      01     </p>    </td>    <td>     <p>      Tipo do registro     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      1     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      02     </p>    </td>    <td>     <p>      Modelo da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      03     </p>    </td>    <td>     <p>      Série da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      4     </p>    </td>    <td>     <p>      6     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      04     </p>    </td>    <td>     <p>      Número da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      9     </p>    </td>    <td>     <p>      7     </p>    </td>    <td>     <p>      15     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      05     </p>    </td>    <td>     <p>      Data de emissão da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      8     </p>    </td>    <td>     <p>      16     </p>    </td>    <td>     <p>      23     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      06     </p>    </td>    <td>     <p>      Código de Autenticação Digital do documento    fiscal     </p>    </td>    <td>     <p>      32     </p>    </td>    <td>     <p>      24     </p>    </td>    <td>     <p>      55     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      07     </p>    </td>    <td>     <p>      CNPJ ou CPF do tomador do serviço     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      56     </p>    </td>    <td>     <p>      69     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      08     </p>    </td>    <td>     <p>      IE do tomador do serviço     </p>    </td>    <td>     <p>      14     </p>    </td>    <td>     <p>      70     </p>    </td>    <td>     <p>      83     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      09     </p>    </td>    <td>     <p>      Nome ou Razão Social do tomador do serviço     </p>    </td>    <td>     <p>      35     </p>    </td>    <td>     <p>      84     </p>    </td>    <td>     <p>      118     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      10     </p>    </td>    <td>     <p>      Número do terminal telefônico do tomador de    serviço     </p>    </td>    <td>     <p>      10     </p>    </td>    <td>     <p>      119     </p>    </td>    <td>     <p>      128     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      11     </p>    </td>    <td>     <p>      Valor Total             da Nota Fiscal    objeto do estorno           </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      129     </p>    </td>    <td>     <p>      140     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      12     </p>    </td>    <td>     <p>      Valor Base de Cálculo do ICMS da Nota Fiscal    objeto do estorno     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      141     </p>    </td>    <td>     <p>      152     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      13     </p>    </td>    <td>     <p>      Valor do ICMS destacado na Nota Fiscal objeto do    estorno     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      153     </p>    </td>    <td>     <p>      164     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      14     </p>    </td>    <td>     <p>      Número do item da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      165     </p>    </td>    <td>     <p>      167     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      15     </p>    </td>    <td>     <p>      Código do item de serviço da Nota Fiscal objeto    do estorno     </p>    </td>    <td>     <p>      10     </p>    </td>    <td>     <p>      168     </p>    </td>    <td>     <p>      177     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      16     </p>    </td>    <td>     <p>      Descrição do item de serviço             da    Nota Fiscal objeto do estorno           </p>    </td>    <td>     <p>      40     </p>    </td>    <td>     <p>      178     </p>    </td>    <td>     <p>      217     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      17     </p>    </td>    <td>     <p>      Valor total do item da Nota Fiscal objeto do    estorno     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      218     </p>    </td>    <td>     <p>      229     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      18     </p>    </td>    <td>     <p>      Base de calculo do ICMS do item da Nota Fiscal    objeto do estorno     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      230     </p>    </td>    <td>     <p>      241     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      19     </p>    </td>    <td>     <p>      ICMS do item da Nota Fiscal objeto do estorno     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      242     </p>    </td>    <td>     <p>      253     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      20     </p>    </td>    <td>     <p>      ICMS recuperado ou a recuperar     </p>    </td>    <td>     <p>      12     </p>    </td>    <td>     <p>      254     </p>    </td>    <td>     <p>      265     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      21     </p>    </td>    <td>     <p>      Descrição do Motivo     </p>    </td>    <td>     <p>      200     </p>    </td>    <td>     <p>      266     </p>    </td>    <td>     <p>      465     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      22     </p>    </td>    <td>     <p>      Número de protocolo de atendimento da reclamação     </p>    </td>    <td>     <p>      20     </p>    </td>    <td>     <p>      466     </p>    </td>    <td>     <p>      485     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      23     </p>    </td>    <td>     <p>      Modelo da nota fiscal com ressarcimento ao    cliente     </p>    </td>    <td>     <p>      2     </p>    </td>    <td>     <p>      486     </p>    </td>    <td>     <p>      487     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      24     </p>    </td>    <td>     <p>      Série da nota fiscal com ressarcimento ao    cliente     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      488     </p>    </td>    <td>     <p>      490     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td>     <p>      25     </p>    </td>    <td>     <p>      Número da nota fiscal com ressarcimento ao    cliente     </p>    </td>    <td>     <p>      9     </p>    </td>    <td>     <p>      491     </p>    </td>    <td>     <p>      499     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td>     <p>      26     </p>    </td>    <td>     <p>      Data de emissão da nota fiscal com ressarcimento    ao cliente     </p>    </td>    <td>     <p>      8     </p>    </td>    <td>     <p>      500     </p>    </td>    <td>     <p>      507     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td colspan="6">     <p>      Nova redação dada ao nº 27 do item 5 do Anexo I pelo Ato    COTEPE/ICMS 22/13, efeitos a partir de 24.06.13.     </p>    </td>   </tr><tr><td>     <p>      27     </p>    </td>    <td>     <p>      Número do item da Nota Fiscal de ressarcimento ao    cliente     </p>    </td>    <td>     <p>      3     </p>    </td>    <td>     <p>      508     </p>    </td>    <td>     <p>      511     </p>    </td>    <td>     <p>      N     </p>    </td>   </tr><tr><td colspan="6">     <p>      Redação original, efeitos até 23.06.13.     </p>    </td>   </tr><tr><td>     <p>      27     </p>    </td>    <td>     <p>      Brancos     </p>    </td>    <td>     <p>      13     </p>    </td>    <td>     <p>             508       </p><p></p>               </td>    <td>     <p>             520       </p><p></p>               </td>    <td>     <p>      X     </p>    </td>   </tr><tr><td colspan="6">     <p>      Acrescido o nº 28 ao item 5 do Anexo I pelo Ato    COTEPE/ICMS 22/13, efeitos a partir de 24.06.13.     </p>    </td>   </tr><tr><td>     <p>      28     </p>    </td>    <td>     <p>      Brancos     </p>    </td>    <td>     <p>      10     </p>    </td>    <td>     <p>      512     </p>    </td>    <td>     <p>      520     </p>    </td>    <td>     <p>      X     </p>    </td>   </tr></table>

5.1. preenchimento:

5.1.1. campo 01 - tipo do registro: preencher com “2”;

5.1.2. campo 02 - informar o modelo do documento fiscal objeto do estorno;

5.1.3. campo 03 - informar a série do documento fiscal objeto do estorno ;

5.1.4. campo 04 - informar o número do documento fiscal objeto do estorno;

5.1.5. campo 05 - informar a data de emissão do documento fiscal objeto do estorno, no formato "AAAAMMDD”;

5.1.6. campo 06 - informar o código de autenticação digital do documento fiscal objeto do estorno ;

5.1.7. campo 07 - informar o CNPJ ou CPF do tomador do serviço, sem formatação;

5.1.8. campo 08 - informar a Inscrição Estadual, sem formatação. Em se tratando de pessoa não obrigada à inscrição estadual, preencher o campo com a expressão: “ISENTO”;

5.1.9. campo 09 - informar a razão social, denominação ou nome do tomador do serviço;

5.1.10. campo 10 - informar o número do terminal telefônico do tomador do serviço;

5.1.11. campo 11 - informar o valor total do documento fiscal objeto do estorno, com 2 (dois) decimais;

5.1.12. campo 12 - informar a base de cálculo do ICMS destacado no documento fiscal objeto do estorno, com 2 (dois) decimais;

5.1.13. campo 13 - informar o valor do ICMS destacado no documento fiscal objeto do estorno , com 2 (dois) decimais;

5.1.14. campo 14 - informar o número de ordem do item da Nota Fiscal objeto do estorno;

5.1.15. campo 15 - informar o código do serviço da Nota Fiscal objeto do estorno;

5.1.16. campo 16 - informar a descrição do serviço da Nota Fiscal objeto do estorno;

5.1.17. campo 17 - informar o valor total do serviço da Nota Fiscal objeto do estorno, com 2 (dois) decimais;

5.1.18. campo 18 - informar a BC do ICMS do serviço da Nota Fiscal objeto do estorno, com 2 (dois) decimais;

5.1.19. campo 19 - informar o valor do ICMS do serviço da Nota Fiscal objeto do estorno, com 2 (dois) decimais;

5.1.20. campo 20 - informar o valor do ICMS recuperado ou a recuperar, com 2 (dois) decimais;

5.1.21. campo 21 - informar a descrição do motivo da recuperação do ICMS indevidamente destacado para o item específico. A descrição deve ser sucinta e clara de forma que seja possível confirmar que ocorreu um recolhimento indevido do imposto.

5.1.22. campo 22 - informar o número de protocolo de atendimento da reclamação, se houver;

5.1.23. campo 23 - informar o modelo do documento fiscal em que ocorreu o ressarcimento ao cliente,se aplicável

5.1.24. campo 24 informar a série do documento fiscal em que ocorreu o ressarcimento ao cliente,se aplicável

5.1.25. campo 25 informar o número do documento fiscal em que ocorreu o ressarcimento ao cliente,se aplicável

5.1.26. campo 26 informar a data de emissão do documento fiscal em que ocorreu o ressarcimento ao cliente,se aplicável, no formato "AAAAMMDD”;

5.1.27. campo 27 – brancos

6\. MD5 - “Message Digest" 5:

6.1. o MD5 é um algoritmo projetado por "Ron Rivest" da "RSA Data Security" e é de domínio público. A função do algoritmo é produzir uma chave de codificação digital (hash code) de 128 bits, para uma mensagem (cadeia de caracteres) de entrada de qualquer tamanho. A chave de codificação digital é utilizada basicamente para a validação da integridade dos dados e assinaturas digitais.

## Anexo II — Recibo de Entrega

Governo do Estado de XXXXXX

Secretaria da Fazenda

Recibo de Entrega de Arquivo - Convênio ICMS 126/98 - Ato Cotepe XX/XX

A. EMPRESA PRESTADORA DE SERVIÇO DE TELECOMUNICAÇÃO

<table><tr><td colspan="2">     <p>      Razão Social     </p>     <p>             </p><p></p>         </td>   </tr><tr><td>     <p>      Inscrição Estadual     </p>     <p>             </p><p></p>         </td>    <td>     <p>      CNPJ     </p>    </td>   </tr></table>

B. DADOS DO ARQUIVO

<table><tr><td colspan="2">     <p>      Nome do Arquivo             </p><p></p>                <p>                    </p><p></p>               </td>   </tr><tr><td colspan="2">     <p>      Código de Autenticação Digital do arquivo     </p>    </td>   </tr><tr><td>     <p>      Somatório do Valor Total dos Serviços     </p>    </td>    <td>     <p>             </p><p></p>         </td>   </tr><tr><td>     <p>      Somatório do Valor da Base de Cálculo do ICMS    dos Serviços     </p>    </td>    <td>     <p>             </p><p></p>         </td>   </tr><tr><td>     <p>      Somatório do Valor do ICMS dos Serviços     </p>    </td>    <td>     <p>             </p><p></p>         </td>   </tr><tr><td>     <p>      Somatório do Valor do ICMS Recuperado ou a    Recuperar     </p>    </td>    <td>     <p>             </p><p></p>         </td>   </tr></table>

<table><tr><td>     <p>      Nome do Responsável pelas Informações     </p>     <p>             </p><p></p>         </td>    <td>     <p>      Cargo     </p>    </td>    <td>     <p>      Assinatura     </p>    </td>   </tr><tr><td>     <p>      Telefone     </p>     <p>             </p><p></p>         </td>    <td>     <p>      E-mail     </p>    </td>    <td>     <p>      Data     </p>    </td>   </tr></table>

D. RECEBIMENTO

<table><tr><td>     <p>      Local e Data     </p>     <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>         </td>    <td>     <p>      Assinatura e Carimbo     </p>     <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>          <p>             </p><p></p>         </td>   </tr></table>
