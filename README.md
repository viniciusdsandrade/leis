# Legislação brasileira em Markdown

Normas brasileiras convertidas de fontes oficiais para Markdown, cada uma com cabeçalho
estruturado e link para a origem do texto: a Constituição Federal, a legislação federal,
estadual, distrital e municipal, atos de órgãos reguladores e jurisprudência vinculante, num
lugar só, em texto simples e de graça.

Mantido por **[Vinícius Andrade](https://github.com/viniciusdsandrade)** · [devandrade.tech](https://devandrade.tech)

[![progresso](progresso.svg)](PROGRESSO.md)

**[Consulta no navegador](https://viniciusdsandrade.github.io/leis/)**: busca por número, ano ou
palavras da ementa, navegação pelas pastas e leitura de cada norma, com sumário, link direto para
cada artigo, para as normas que o texto cita e para a fonte oficial. A Constituição, os códigos, as
leis federais desde 1988 e as normas mais citadas têm página própria, com endereço curto nos casos
mais procurados ([/leis/cdc](https://viniciusdsandrade.github.io/leis/cdc),
[/leis/clt](https://viniciusdsandrade.github.io/leis/clt)). As
[perguntas do dia a dia](https://viniciusdsandrade.github.io/leis/direitos) trazem uma resposta curta,
o trecho da lei e o link do artigo, e [Que lei nasceu com você?](https://viniciusdsandrade.github.io/leis/nasci)
mostra a norma federal do dia em que a pessoa nasceu, sem que a data saia do aparelho. Para agentes de IA, há o
[llms.txt](https://viniciusdsandrade.github.io/leis/llms.txt). A ementa que a fonte publica em
maiúsculas aparece no site em letras normais, por conversão automática
([`site/grafia.tsv`](site/grafia.tsv)); nos arquivos deste repositório ela fica como na fonte. O site
é refeito a cada atualização deste repositório. A página
[O que o acervo cobre](https://viniciusdsandrade.github.io/leis/#/cobertura) mostra os anos de cada
estado, município e órgão, e os anos sem nenhuma norma.

> [!IMPORTANT]
> Os textos têm caráter informativo e **não substituem a publicação oficial**. São conversões
> automáticas, parte delas por OCR de documentos escaneados. Confira sempre a fonte indicada no
> cabeçalho antes de citar.

---

## O acervo

Em 24/12/2026 eram **1.681.219 documentos**. As contagens por série, com meta, fonte e pasta,
são regeneradas a cada commit em **[PROGRESSO.md](PROGRESSO.md)**, a partir do escopo definido em
[`scripts/plano.py`](scripts/plano.py).

| Fase | Escopo | Documentos | Cobertura da meta |
| --- | --- | ---: | ---: |
| 1 | Legislação federal e leis estaduais | 549.273 | 92,4% |
| 2 | Infralegal e jurisprudência | 934.328 | 39,9% |
| 3 | Direito municipal | 197.618 | 1,8% |
| | **Total** | **1.681.219** | |

[COBERTURA.md](COBERTURA.md) traz os números por esfera e tipo, com as lacunas.
[estatisticas.html](estatisticas.html) reúne gráficos sobre o acervo num arquivo único, que abre
no navegador sem servidor.

---

## Progresso desde outubro de 2026

Desde 21/10/2026 o acervo cresce por pull requests neste repositório, cada lote auditado antes
do commit. Até 03/12/2026 foram 231 pull requests mesclados (#3 a #235), com **309.221 normas novas**
coletadas e conferidas aqui, além de 34.020 normas de colaboradores, revisadas e integradas
(veja [Contribuições integradas](#contribuições-integradas)).

| Frente | O que entrou | Pull requests |
| --- | --- | --- |
| **Campinas (SP)** | 45.951 normas, do SAPL da Câmara, da Biblioteca Jurídica da Prefeitura e do Diário Oficial do Município: 16.776 leis ordinárias (1893 a 2026), 598 leis complementares, a Lei Orgânica e 54 emendas, 21.168 decretos (1931 a 2026), 6.306 decretos legislativos (1967 a 2026), 1.042 resoluções da Câmara (1903 a 2026), plano diretor e código tributário | #6 a #28, #31, #32, #34, #35, #39 a #41, #58, #60, #62, #63, #67 a #69 |
| **Estado de São Paulo** | 69.835 normas da ALESP: 68.320 decretos (1889 a 2008 e 25 de 2026), 1.456 resoluções (1867 a 2007), 43 decretos legislativos, 8 leis (seis de 1948 a 1981 e duas de 2026), 6 constituições históricas e 2 emendas constitucionais históricas | #30, #33, #37, #38, #42, #45 a #54, #57 |
| **Paraná** | 125.083 normas líquidas no texto compilado da Casa Civil (`legislacao.pr.gov.br`): 24.478 leis ordinárias (1822 a 2026, já descontada 1 duplicata removida), 307 leis complementares (1972 a 2026), 54 emendas constitucionais (1993 a 2024; somam 61 com as 7 anteriores e 125.091 com a Constituição), 93.226 decretos (1988 a 2026 e os 10 anteriores que a fonte lista, de 1894 a 1987), 4.242 resoluções (1995 a 2026) e 2.776 portarias (1992 a 2026); o anexo em PDF com camada textual, em Word ou em LibreOffice entra transcrito no fim do ato, e o que não dá transcrição fiel (PDF escaneado ou com imagem, documento que só traz imagem, planilha, RTF, imagem solta) fica identificado no arquivo e no registro de pendências de integralidade, sem contar no progresso (12.675 atos); os 1.259 números que a fonte cadastra mais de uma vez estão agrupados em `estaduais/PR/cadastros-repetidos.json`; limite: 19 atos retidos com o motivo em `estaduais/PR/_falhas.jsonl`; o servidor bloqueia acima de cerca de 15 req/min | #59, #61, #64, #70 a #83, #85 a #88, #91, #94, #102, #107, #114, #119, #122 a #125, #135, #138, #142, #143, #145 a #147, #152, #156, #159, #160, #162, #165 a #187, #189 a #195, #200 a #207, #211 a #223, #226, #230 a #232 |
| **São Paulo (capital)** | 6.738 atos do Catálogo de Legislação Municipal da Prefeitura (`legislacao.prefeitura.sp.gov.br`), no texto compilado: 1.039 leis ordinárias e 5.699 decretos de 2021 a 2026; 88 entram sem o anexo ou a imagem do corpo, como pendência de integralidade; limite: 8 atos retidos em `municipais/SP/sao-paulo/_falhas.jsonl`, e os anos anteriores a 2021 ainda não foram coletados | #225, #227 a #229, #233, #235, #241, #253 |
| **Decretos federais** | 27.930 decretos do Executivo de 1889 a 2026, de `normas.leg.br`: 10.474 de 1889 a 1919, 6.120 de 1920 a 1939 e 1.143 de 1940 em diante nos primeiros lotes, 2.860 liberados por regra testada (1.196 pela epígrafe com defeito de grafia, 948 decretos de publicação, 452 com a data errada só na epígrafe e 264 publicados sem as imagens da página, como pendência de integralidade) e 7.333 que estavam retidos: 5.328 sem o anexo, que a página da fonte não traz (também pendência de integralidade), e 2.005 em que a ementa confirma o decreto apesar do erro de digitação no número, na data ou na epígrafe, com a divergência anotada no arquivo; limite: 2.129 normas federais que faltam, com o motivo em `federal/_falhas.jsonl` (1.885 não têm texto na base do Senado) | #126, #129, #131, #133, #136, #141, #148, #149, #154, #155, #375 |
| **Atos do Império e do Reino** | 14.642 atos de 1811 a 1888: 9.728 decretos do Executivo (`normas.leg.br`) e, da base do Senado (`legis.senado.leg.br`), que transcreve a Coleção das Leis do Império, 3.915 decretos do Poder Legislativo, 813 decretos não numerados e 186 alvarás, cartas, manifestos e proclamações; da mesma base vêm 426 decretos do Poder Legislativo de 1895 a 1944 e 22 resoluções do Senado de 2026; 346 entram sem um anexo ou uma imagem que a fonte não transcreve, como pendência de integralidade; limite: cerca de 1.650 atos do Império estão fora, em `federal/_falhas.jsonl` e `federal/_falhas_senado.jsonl`; de 1.469 deles a fonte só tem a ficha, sem o texto | #414 |
| **Banco Central e CMN** | 12.744 normativos do portal do Banco Central (`www.bcb.gov.br`): 4.825 resoluções (1965 a 2026), 3.752 circulares (1965 a 2020), 3.852 cartas circulares (1968 a 2020) e 315 instruções normativas (2020 a 2026); 485 entram sem o anexo em imagem, como pendência de integralidade; limite: 457 retidos em `reguladores/bcb/_falhas.jsonl` | #127, #130, #132, #144, #151, #153 |
| **CONFAZ** | 15.741 atos do portal do conselho (`www.confaz.fazenda.gov.br`): 6.628 convênios (1970 a 2026), 3.119 protocolos (1967 a 2026), 836 ajustes SINIEF (1971 a 2026), 3.871 despachos (1999 a 2026) e 1.287 atos COTEPE (1977 a 2026); 389 entram sem as imagens do corpo, como pendência de integralidade; limite: 493 retidos em `reguladores/confaz/_falhas.jsonl` | #150, #157, #158, #161, #164, #196, #198, #208, #209 |
| **CONAMA** | 471 resoluções de 1984 a 2016, do portal do conselho (`conama.mma.gov.br`), coletadas com a exceção ao `robots.txt` registrada no coletor; somam 497 com as 26 anteriores | #128, #134, #137, #139, #140 |
| **Paulínia, Valinhos e Vinhedo (SP)** | 10.019 atos dos diários oficiais dos três municípios: Paulínia, 4.260 (2.292 decretos, 1.304 leis ordinárias, 625 decretos legislativos, 38 leis complementares e a Lei Orgânica; 2011 a 2026); Valinhos, 4.685 (3.223 decretos, 1.313 leis ordinárias e 149 decretos legislativos; 2017 a 2026); Vinhedo, 1.074 (729 decretos legislativos, 204 decretos, 129 leis ordinárias e 12 leis complementares; 2021 a 2026) | #101, #104 a #106, #108, #113, #115 a #118, #121 |
| **Belo Horizonte (MG)** | 31.971 normas do SIL da Câmara Municipal: 12.165 leis ordinárias (1948 a 2026) e 19.806 decretos (1947 a 2026), com o arquivo de origem de cada uma em `municipais/_fonte`; 5.426 trazem no alto a nota da Câmara de que foram revogadas, repetida em `situacao`; limite: 11 leis e 59 dos 19.865 decretos numerados estão retidos (documento de outra norma, epígrafe sem data, imagem ou ficha que a fonte não entregou) | #290 a #307, #332 a #338, #357 a #369, #372, #377, #380, #384 |
| **Natal (RN)** | 8.546 leis do SAPL da Câmara Municipal, de maio de 1949 a dezembro de 2026: 8.023 ordinárias, 367 promulgadas pela Câmara e 156 complementares, entre elas os planos diretores de 1984, 1994 e 2022, os códigos tributários de 1961, 1968, 1969 e 1989 e o Código de Obras de 2024; 402 fichas do SAPL com o número, a data, a ementa, a situação ou o anexo trocado foram conferidas uma a uma, e o que mudou está dito em cada arquivo; em 972 leis a data é a do fecho do texto, porque a ficha traz outra, quase sempre a da publicação; limite: 51 fichas retidas, com o motivo em [`scripts/dados/sapl-fichas-conferidas.json`](scripts/dados/sapl-fichas-conferidas.json), 151 sem texto na fonte e 99 que o coletor não reconheceu; em 36 leis falta um anexo ou parte do texto está só como imagem no PDF | #378, #438 |
| **Manaus (AM)** | 6.305 leis do SAPL da Câmara Municipal, de fevereiro de 1948 a dezembro de 2026, entre elas 27 leis complementares, as promulgadas pela Câmara, os códigos e o plano diretor; 424 trazem a nota de que foram revogadas e 11 a de que foram declaradas inconstitucionais por inteiro; em 228 o texto riscado pela Câmara sai riscado também aqui; limite: 1.045 fichas sem texto na fonte (quase todas de leis promulgadas), 23 retidas para conferência, 198 leis com anexo em imagem ou ausente da transcrição, em [`AM.json`](scripts/dados/pendencias-integralidade-publicadas/municipais/AM.json), e os decretos, em coleta | #381 |
| **João Pessoa (PB)** | 6.379 leis do SAPL da Câmara Municipal: 6.206 leis ordinárias (2002 a 2026) e 173 leis complementares (1990 a 2026); quase todas são folhas digitalizadas, lidas por dois leitores de OCR que se conferem; 18 trazem a nota de que foram revogadas ou declaradas inconstitucionais; limite: 40 não têm anexo e cerca de 120 estão retidas, a maior parte por falta de artigo ou de trecho que o OCR não leu | #392, #396 |
| **Porto Alegre (RS)** | 5.757 leis ordinárias do SAPL da Procuradoria-Geral do Município, de dezembro de 1989 a dezembro de 2026, que se somam às 782 leis complementares, à Lei Orgânica, às emendas, aos códigos e ao plano diretor; em 2.451 normas o arquivo da fonte juntava palavras ("daFazenda"), separadas por programa, com aviso no alto; cerca de 70 fichas com a data ou o número diferente do texto foram conferidas; limite: 1.541 fichas de lei sem texto na fonte, as leis mais antigas ainda em coleta e cerca de 850 retidas (texto só em mapa ou imagem, folha digitalizada ilegível, anexo de outra norma) | #395 |
| **Pernambuco: normas revogadas e regulamentadas** | 2.351 normas que a lista da Assembleia marca como revogadas, regulamentadas, declaradas inconstitucionais ou à espera de atualização e que o coletor pulava, entre elas o regulamento do ICMS (Decreto 44.650/2017), o Estatuto dos Funcionários Públicos (Lei 6.123/1968) e a lei do processo administrativo-tributário (Lei 10.654/1991); 1.960 dizem no cabeçalho que foram revogadas, quase sempre com o ato que as revogou, e 12, que foram declaradas inconstitucionais; em 17, uma imagem ficou sem transcrição | #440 |
| **Bahia, Minas Gerais, Goiás e Mato Grosso** | 4.080 normas: 983 da Bahia (982 portarias de 2014 a 2026 e 1 instrução normativa), 2.851 de Minas Gerais pelos dados abertos da ALMG (1.357 decretos, 787 deliberações, 359 decretos não numerados, 188 resoluções, 150 portarias e 10 leis; 1947 a 2026), 159 de Goiás de 2026 e 87 de Mato Grosso (2017 a 2026) | #97, #98, #100, #103 |
| **Atos federais recentes** | 32 normas federais e resoluções da Câmara (lote de outubro e novembro de 2026) e 331 atos recentes da Receita Federal (Sijut) | #96, #99 |
| **CONTRAN** | Resoluções 1.032 e 1.033 de 2026, do Diário Oficial da União | #29 |
| **Nova Friburgo (RJ)** | Lei Orgânica e 29 emendas, do SAPL da Câmara, no lugar de uma versão colada sem cabeçalho nem fonte | |
| **Jarinu (SP)** | Resolução nº 2/2019 e 89 leis de 2023 a 2026 (85 ordinárias e 4 complementares), do SAPL da Câmara; as outras 331 normas coletadas ficaram retidas no fechamento do SAPL | #109 a #112, #120, #269 |
| **Tribunais superiores** | Regimentos internos do Superior Tribunal Militar (STM) e do Supremo Tribunal Federal (STF); somam 4 com TCU e TST | #89, #90 |
| **Qualidade** | auditoria do acervo, testes dos coletores estaduais e geração automática de relatórios no CI; correções de padrão nos lotes integrados (Word, Salvador, Nova Prata, Rio de Janeiro); trava para texto integral publicado fora do DOU; índice dos decretos de promulgação de tratados que já estão em `federal/decretos`, contados no progresso | #3 a #5, #29, #56, #66, #84, #92, #93, #197, #224 |

Como esse trabalho foi feito:

- **Coleta em frações.** O coletor do SAPL (`scripts/baixar_organicas_sapl.py`) coleta por ano
  e tipo (`--ano`, `--siglas`), retoma de onde parou e tira do texto o carimbo da Câmara de
  Campinas.
- **Texto que o SAPL não tem.** No SAPL de Campinas, 8.983 decretos e 443 leis anteriores a 1949
  são só ficha, sem o texto. [`scripts/baixar_bibjuri_campinas.py`](scripts/baixar_bibjuri_campinas.py)
  busca o texto original na Biblioteca Jurídica da Prefeitura, e a ficha do SAPL continua sendo a
  identidade da norma. Três travas barram texto de outro ato: a ementa da ficha precisa aparecer
  no texto, o ano de cadastro precisa ser coerente com a data e uma página não pode servir a duas
  normas.
- **Livros de leis digitalizados.** Nas páginas de livro com vários atos, o conversor recorta o
  ato próprio; nas páginas em duas colunas, o OCR lê coluna por coluna.
- **Nada entra sem passar nas travas.** O que falha fica fora do acervo, com o motivo registrado
  no `_falhas.jsonl` da pasta ou em
  [`scripts/dados/pendencias-integralidade-publicadas/`](scripts/dados/pendencias-integralidade-publicadas/).
- **Verificação de Campinas.** [`scripts/municipios/campinas/`](scripts/municipios/campinas/)
  confere cada arquivo contra a API do SAPL, procura carimbos residuais, regenera o corpo a partir
  do original em cache e mede a cobertura por ano.
- **Auditoria contínua.** Todo lote passa por `scripts/auditar.py --staged` antes do commit, e os
  municipais também por `scripts/auditar_municipal.py --staged`. O CI
  ([`.github/workflows/auditoria.yml`](.github/workflows/auditoria.yml)) repete a auditoria e os
  testes em cada pull request e em cada push na `main`.
- **Preservação das fontes.** Os originais em PDF e HTML ficam em `_fonte/`, fora do Git, e as
  fontes instáveis são capturadas de forma preventiva, com manifesto e SHA-256.

---

## Contribuições integradas

Contribuições de outras pessoas, revisadas, ajustadas ao padrão do acervo e integradas aqui em
30/10/2026:

| Conteúdo | Autoria |
| --- | --- |
| Salvador (BA): Lei Orgânica, emendas, PDDU, LOUOS, leis complementares e ordinárias, decretos, decretos legislativos e resoluções do DOM e do DOL, com o coletor `scripts/baixar_dioly.py` | Lucas Fuad |
| Rio de Janeiro (RJ): Lei Orgânica, 43 emendas, Plano Diretor, dois códigos, leis complementares e leis ordinárias de 1996 a 2026, da Câmara Municipal | Lucas Fuad |
| Belo Horizonte (MG): Lei Orgânica, 45 emendas, Plano Diretor, Código de Posturas, Código Tributário e leis ordinárias de 2024 a 2026, do SIL da Câmara | Lucas Fuad |
| Porto Alegre (RS): Lei Orgânica, 50 emendas, leis complementares, Plano Diretor e códigos, dos SAPL da PGM e da Câmara | Lucas Fuad |
| Nova Prata (RS): 4.040 leis ordinárias e 10 emendas, com o coletor `scripts/baixar_cittatec.py` | Paulo Junior |
| Uberlândia (MG): 17 normas do Diário Oficial do Município, com o coletor `scripts/baixar_uberlandia.py` | Wesley Viana |
| Texto integral da Lei 14.133/2021 e da LC 214/2025 | Alan Marcell |
| Guia de contribuição ([CONTRIBUTING.md](CONTRIBUTING.md)) | Michel Pinheiro |

---

## Estrutura

```
constituicao.md                      Constituição Federal de 1988 (texto compilado do Planalto)
federal/<tipo>/AAAA/*.md             legislação federal, de 1808 a hoje
federal/_relacoes/<tipo>/AAAA.jsonl  quem mudou, revogou ou regulamentou quem, por década, segundo a base do Senado
estaduais/_relacoes/<UF>.jsonl       quem mudou, revogou ou regulamentou quem, tirado do texto das próprias normas do estado
estaduais/UF/<tipo>/AAAA/*.md        legislação estadual e distrital
estaduais/PR/cadastros-repetidos.json  números do Paraná com mais de um registro na fonte (só os agrupa)
reguladores/<orgao>/<tipo>/          atos infralegais federais (CONTRAN, ANVISA, RFB, CMN...)
jurisprudencia/<tribunal>/           súmulas, temas, incidentes (IRDR, IAC e PUIL) e controle concentrado
tratados/                            tratados internacionais internalizados
tratados/decretos-de-promulgacao.json  índice dos decretos de promulgação que já estão em federal/decretos
municipais/UF/<municipio>/<tipo>/    legislação municipal
scripts/                             coletores, conversores, auditorias e testes
scripts/municipios/campinas/         verificação do acervo de Campinas
scripts/plano.py                     o escopo: todo tipo de norma que deve estar aqui
scripts/catalogo_site.py             catálogo e índice de busca do site de consulta, lidos do git
scripts/paginas_site.py              páginas das normas, capa, mapa do site e llms.txt
scripts/marcacao_site.py             o Markdown de uma norma em HTML, com as mesmas âncoras do leitor
site/                                o site de consulta, publicado no GitHub Pages
site/direitos.json                   as perguntas do dia a dia: se a lei muda, a pergunta sai do site, com
                                     um aviso na geração, até alguém rever a resposta e a data da conferência
.github/workflows/auditoria.yml      auditoria e testes no CI
.github/workflows/site.yml           gera o catálogo e publica o site a cada atualização da main
.githooks/pre-commit                 regenera PROGRESSO.md, progresso.svg e a tabela "O acervo" a cada commit
COBERTURA.md                         números por esfera e tipo, e as lacunas
PROGRESSO.md                         o plano medido contra o acervo, item a item
estatisticas.html                    gráficos sobre o acervo, num arquivo único
```

Os nomes de pasta são os mesmos em todas as esferas. Algumas unidades têm pastas a mais, porque
a fonte distingue instrumentos que as outras não têm: `leis-promulgadas` (AM, PB),
`decretos-lei-complementares` (SP), `leis-constitucionais` (MG), `constituicoes-historicas`
(BA, SP), `lei-organica` e `emendas-lei-organica` (DF e municípios).

Ficam fora do Git, porque os coletores os reproduzem, `_fonte/` (o HTML e os PDFs originais),
`_indice/` (os índices de cada fonte) e os logs. Os `_falhas.jsonl`, que registram linha por
linha o que não entrou e por quê, **estão** versionados. Fontes integrais, anexos e recibos
necessários para verificar uma inclusão podem ser versionados pontualmente, identificados por
origem, captura e SHA-256.

---

## Formato dos arquivos

Todo arquivo tem cabeçalho YAML e, no corpo, o título em `#` seguido do texto da norma. Exemplo
real, de um decreto de Campinas cujo texto veio da Biblioteca Jurídica da Prefeitura:

```markdown
---
titulo: "Decreto nº 4.599, de 08 de janeiro de 1975"
tipo: "Decreto"
tipo_na_fonte: "Decreto"
numero: "4599"
data: "1975-01-08"
municipio: "Campinas"
uf: "SP"
codigo_ibge: "3509502"
versao_texto: "texto original (não consolidado); texto da Biblioteca Jurídica da Prefeitura de Campinas (bibjuri), que não substitui o publicado no Diário Oficial do Município"
publicacao: "DOM 09/01/1975"
fonte: "https://sapl.campinas.sp.leg.br/norma/32732"
fonte_texto: "https://bibjuri.campinas.sp.gov.br/index/visualizaroriginal/id/100500"
sha256_fonte: "589846778d27dd834f3d5fbc69630c2b36ee9c3e0128e4306e4c20811adbec42"
sha256_texto: "a9cc2e34b54af2d5e2fdc26e49d49a9bebd379b39c280813b7bf5319e3a292d1"
baixado_em: "2026-11-01"
---

# Decreto nº 4.599, de 08 de janeiro de 1975

**DECRETO Nº 4.599 DE 08 DE JANEIRO DE 1975**
...
```

`titulo`, `tipo`, `numero`, `data`, `versao_texto`, `fonte` e `baixado_em` existem em **todos**
os arquivos; os demais aparecem quando a fonte os fornece, sempre na mesma ordem. Nas normas
federais e estaduais entram também, quando existem, `ementa`, `situacao`, `revogada`,
`publicacao`, `data_publicacao` e `urn`. Nas municipais, `municipio`, `uf` e `codigo_ibge`
identificam o município pelo cadastro do IBGE, e `tipo_na_fonte`, `fonte_texto`, `sha256_fonte`
e `sha256_texto` registram a proveniência do texto. Quando o texto vem de uma fonte diferente da
ficha, como no exemplo, `fonte` continua apontando para a ficha oficial, `fonte_texto` aponta para
a página do texto e `versao_texto` diz de onde ele veio.

O OCR do próprio escâner separa às vezes as palavras letra a letra ("S e c r e t a r i a"), e a busca não as acha.
`scripts/juntar_letras.py` junta essas letras quando elas formam palavras que os textos digitados da mesma pasta trazem; só os
espaços mudam. Rode-o depois de coletar atos digitalizados.

Várias fontes só dizem que a norma foi revogada numa nota no alto do texto. `scripts/situacao_da_nota.py` leva essa
nota para `situacao` e marca `revogada: true`; rode-o depois de cada coleta. `vigente_fonte: false` quer dizer que a
fonte dá a norma como sem vigor por outro motivo, como inconstitucionalidade, efeitos cessados ou, na medida provisória,
reedição, conversão em lei e rejeição.

Nas normas federais, `forca_legal_fonte` é a situação que a base do Senado dá: `NotInForce` é sem vigor, por qualquer motivo, e
`[]` quer dizer que a base não diz nada. Nesse caso `revogada` fica `null`, porque a falta da marca não prova que a norma vale.
`scripts/situacao_federal.py` escreve esses campos nas normas que ainda não os têm.

Quando a ficha da fonte traz a data da publicação em vez da data da norma, `data` segue a epígrafe e `data_da_ficha`
guarda a outra (`scripts/data_da_epigrafe.py`). Com `--pelo-fecho`, o script também corrige a data digitada errada na ficha,
quando a epígrafe e o fecho do texto concordam e a data cabe entre as das normas de número vizinho.

O campo `tipo` usa o vocabulário canônico de `CANONICO`, em `scripts/comum.py`, que
`scripts/normalizar.py` reaplica ao acervo gravado; por isso `lei-ordinaria` e
`leis-ordinarias`, ou `Lei` e `LEI ORDINARIA`, não coexistem.

Quando uma transcrição perderia conteúdo visual ou exigiria adivinhar uma leitura, a norma pode
trazer fac-símiles ou o PDF oficial integral como anexo local, identificado por caminho relativo e
SHA-256. Esses anexos compõem a mesma norma, sem contagem adicional. Uma referência externa sem o
conteúdo recuperado não resolve uma pendência de integralidade.

Duas exceções propositais: `constituicao.md`, na raiz, é o único arquivo sem cabeçalho, por ser
o documento único de topo; e cinco arquivos trazem só um aviso no lugar do texto, porque a fonte
oficial serve um documento vazio para eles. A Constituição é reproduzida por
`python3 -I scripts/converter_constituicao.py` (com `--check` para conferir sem gravar), a partir
do snapshot oficial em `fonte/constituicao-compilado.htm`. O conversor dela omite só redações
tachadas; os demais documentos mantêm as versões históricas e os tachados.

Numa norma federal, `versao_texto` diz se o corpo é o da publicação ("original") ou o que vale hoje ("compilada"). O texto compilado
que veio do Planalto traz a redação antiga entre `~~`, antes da nova; o site a esconde até que se peça. O campo `texto_conferido_em`
aparece no texto original que a base do Senado liga a uma norma mais nova, sem dizer o dispositivo, e cuja página no Planalto, naquele
dia, não mostrava mudança nenhuma.

---

## Fontes

| Esfera ou UF | Fonte | Texto |
| --- | --- | --- |
| Constituição | Planalto | texto compilado; edição e data no cabeçalho |
| Federal | Dados abertos do Senado (índice), normas.leg.br (texto e relações entre as normas), a página de legislação do Senado (atos institucionais e complementares, atos do Império e o que o normas.leg.br não tem) e Planalto (decretos até 2000 e texto compilado das normas mudadas depois da publicação) | compilado vigente quando existe; senão, a publicação original |
| AC, AL, AM, PB, PI, RO, RR, TO | SAPL das Assembleias (API REST); no AC, também o LEGIS (`legis.ac.gov.br`), única fonte de 2010 em diante e dos decretos; ele traz a redação revogada tachada e a situação de cada norma, e o anexo que só existe em PDF vem transcrito no fim do ato quando a transcrição é fiel; no TO, também o portal da Assembleia (`www.al.to.leg.br`), com as leis que o SAPL não tem ([`to_portal.py`](scripts/estados/to_portal.py)) | PDF anexado, com OCR quando escaneado. Na PB, 11.259 normas têm só o texto que o escâner reconheceu, e agora dizem isso no começo; as 1.646 mais estragadas foram lidas de novo da imagem; em RR são 2.814, com 997 relidas |
| AP | e-Legis da Assembleia | HTML do texto integral (em 1.118 atos, o do projeto ou da redação final, único que a fonte traz, como diz `versao_texto`); Constituição consolidada em PDF |
| BA | Portal de Legislação (Casa Civil); as leis e os decretos numerados que faltavam, no Diário Oficial do Estado (`dool.egba.ba.gov.br`), de 28/7/2015 em diante ([`ba_diario.py`](scripts/estados/ba_diario.py)) | HTML |
| CE | BELT (Banco Eletrônico de Leis Temáticas); as leis que ele não lista, de 1959 a 1968 ou avulsas, no sítio antigo da Assembleia (`www2.al.ce.gov.br/legislativo`) | HTML; PDF em duas leis cuja página não traz o texto |
| DF | SINJ-DF | texto compilado |
| ES, SE | sistema de legislação das Assembleias | HTML, compilado quando disponível; no ES, com a redação revogada tachada, e PDF ou Word quando o ato só existe assim (quase todos de 2018 em diante) |
| GO | Legisla Goiás (Casa Civil) | HTML |
| MA | GED da Assembleia | PDF |
| MG | Dados abertos da ALMG | texto atualizado quando existe |
| MS | Legislação da Governadoria (Lotus Notes) | HTML, com o texto revogado tachado; anexos em PDF, Word ou LibreOffice transcritos no fim do ato quando a transcrição é fiel |
| MT | Assembleia Legislativa | redação atual, PDF gerado pelo site |
| PA | Banco de Leis da ALEPA | PDF, com OCR quando escaneado |
| PE | Alepe Legis | texto atualizado quando existe; a revogação vem da lista da Assembleia e da nota no alto do texto |
| PR | Sistema Estadual de Legislação (Casa Civil, `legislacao.pr.gov.br`) | texto compilado; Constituição, leis ordinárias (1822 a 2026), leis complementares (1972 a 2026), emendas constitucionais (1993 a 2026), decretos (1988 a 2026 e 10 de 1894 a 1987), resoluções (1995 a 2026) e portarias (1992 a 2026) no acervo; o anexo em PDF com camada textual, em Word ou em LibreOffice entra transcrito no fim do ato |
| RJ | Legislação Estadual da ALERJ (Lotus Notes) | HTML: leis de 1975 a 2026, emendas, resoluções, decretos-lei, decretos legislativos e decretos, quase todos de 1994 a 2004 |
| RN | Assembleia Legislativa | PDF; leis ordinárias a partir de 1994 e complementares a partir de 1971 |
| RS | Sistema LEGIS da Assembleia; Constituição no portal do DAL | PDF nas recentes, HTML nas antigas |
| SC | Legislação SC (ALESC) | texto anotado, com a redação revogada tachada, ou compilado quando a ALESC o publica; a ementa e a data do Diário Oficial vêm da ficha |
| SE (decretos) | LegisOn, portal de legislação do Governo (PGE-SE) | PDF original de cada decreto; nos escaneados (quase todos até 2013), a camada de OCR que a fonte pôs no PDF ou, onde ela não se lê, o OCR da imagem ([`se_ocr.py`](scripts/estados/se_ocr.py)); em ambos com aviso, e o decreto fica fora do progresso até revisão |
| SP | ALESP (dados abertos, API e repositório de textos) | texto atualizado quando existe |

| Município ou órgão | Fonte |
| --- | --- |
| Campinas (SP) | SAPL da Câmara Municipal (API REST), com PDF anexado e OCR quando escaneado |
| Campinas (SP) | Biblioteca Jurídica da Prefeitura (bibjuri), para normas que o SAPL cadastra só como ficha |
| Paulínia (SP) | Diário Oficial do Município (portal da Prefeitura, PDF nascido digital): leis, decretos e decretos legislativos recortados das edições |
| Valinhos (SP) | Atos Oficiais, o Diário Oficial do Município (portal da Prefeitura, PDF nascido digital): leis, decretos e decretos legislativos recortados das edições |
| Vinhedo (SP) | Boletim Municipal, o Diário Oficial do Município (portal da Prefeitura, PDF gerado pelo sistema): leis, decretos e decretos legislativos publicados em texto; os reproduzidos como imagem do documento assinado ficam fora |
| Jarinu (SP) | SAPL da Câmara Municipal (API REST): só as normas com PDF nascido digital, com o texto integral conferido no fechamento do SAPL e sem imagem embutida além do brasão, do timbre e da logomarca do carimbo 1Doc, revistos imagem a imagem |
| São Paulo (SP) | Catálogo de Legislação Municipal da Prefeitura (`legislacao.prefeitura.sp.gov.br`, HTML): leis e decretos, no texto compilado que o catálogo mantém. A data é a da epígrafe; quando o título do catálogo traz outra (a da promulgação ou a da publicação), a diferença fica em `observacao_fonte`. A data de publicação que não pode ser a do ato (anterior a ele ou, como "12/04/4202", muito depois) fica só nessa observação. O anexo vem do documento do Diário Oficial da Cidade ligado no corpo, ou do próprio catálogo, e é transcrito quando o PDF tem camada textual e nenhuma imagem |
| Municípios com SAPL | SAPL das câmaras, para leis orgânicas e emendas |
| Salvador (BA) | Diário Oficial do Município e Diário Oficial do Legislativo, baixados do Dioly, que saiu do ar em dezembro de 2026. 18.002 normas têm agora o endereço do arquivo da prefeitura (`dom.salvador.ba.gov.br`); 3.361 guardam o antigo, porque o arquivo ainda não traz as edições de 2025, umas poucas de 2016 a 2020 nem o Diário do Legislativo ([`enderecos_dom_salvador.py`](scripts/enderecos_dom_salvador.py)). As leis e os decretos que a busca do Dioly não achava vêm agora direto das edições do arquivo, de 2011 em diante ([`dom_salvador.py`](scripts/dom_salvador.py)). Até 17 de maio de 2012 o arquivo só tem a imagem do Diário, lida por OCR e conferida por regras ([`salvador_ocr.py`](scripts/salvador_ocr.py)); esses arquivos levam o aviso de OCR, e o ato cuja leitura não passa nas conferências fica de fora, anotado em [`_falhas-ocr.jsonl`](municipais/BA/salvador/_falhas-ocr.jsonl) |
| Rio de Janeiro (RJ) | Câmara Municipal do Rio de Janeiro |
| Belo Horizonte (MG) | SIL da Câmara Municipal |
| Natal (RN) | SAPL da Câmara Municipal (API REST), com o anexo em PDF ou Word. A data é a da ficha, salvo nas leis de 1950 a 1989 assinadas pelo Prefeito e nas promulgadas pela Câmara em que ela é a da publicação: aí vale a do fecho, e a da ficha fica em `data_no_cadastro`. Quando o número, a data ou a ementa da ficha não é a do texto, vale o texto, com o motivo em `observacao_numero` ou `observacao_data` |
| Manaus (AM) | SAPL da Câmara Municipal (API REST), com o anexo em PDF. O texto é o da transcrição da Câmara, que abre o PDF; as páginas do Diário Oficial que vêm depois ficam fora, e `versao_texto` diz quantas são. O que a transcrição risca sai entre `~~`, e a lei que ela anota como revogada ou declarada inconstitucional por inteiro traz `situacao`. Quando a data da ficha não é a do texto, `observacao_data` diz qual vale e por quê |
| João Pessoa (PB) | SAPL da Câmara Municipal (API REST), com o anexo em PDF, quase sempre digitalizado. Cada página é lida duas vezes pelo OCR do macOS: o texto segue a posição das linhas na folha, a página de cabeça para baixo é virada e as folhas em ordem inversa são reordenadas. A lei em que os leitores discordam, falta um artigo ou sobra trecho sem leitura fica retida. Quando o número ou a data da ficha não é a do texto, `observacao_numero` ou `observacao_data` diz qual vale e por quê |
| Porto Alegre (RS) | SAPL da Procuradoria-Geral do Município (API REST) e da Câmara, com o anexo em PDF, Word ou no HTML do SIREL, o sistema antigo. O HTML do SIREL traz o documento repetido de três a cinco vezes, e aqui fica uma cópia; ele também junta palavras e às vezes perde a que ficava na quebra da linha: `separar_coladas.py` repõe os espaços, e a nota no alto avisa. Quando a data ou o número da ficha não é o do texto, `observacao_data` ou `observacao_numero` diz qual vale e por quê |
| Nova Prata (RS) | Portal Legislativo da Câmara |
| Uberlândia (MG) | Diário Oficial do Município |
| Banco Central do Brasil e CMN | Portal de normativos do Banco Central (API): resoluções do CMN e do BC, circulares, cartas circulares e instruções normativas, no texto que o BC mantém, com as alterações incorporadas; quando o portal só tem o texto em PDF, o PDF da versão original (`/pre/normativos/`), sem as alterações posteriores. A data é a do portal, salvo quando o texto traz um fecho só ("Brasília, 4 de maio de 1995") de 1 a 30 dias antes: aí a do portal é a da publicação, a do ato é a do fecho e a do portal fica no campo `data_no_portal` (237 normativos, listados em [`reguladores/bcb/_datas_do_fecho_20261123.json`](reguladores/bcb/_datas_do_fecho_20261123.json)) |
| CONAMA | Diário Oficial da União a partir de 2017; de 1984 a 2016, o portal do CONAMA (`conama.mma.gov.br`), com a exceção ao `robots.txt` descrita abaixo |
| CONFAZ | Portal do CONFAZ (`www.confaz.fazenda.gov.br/legislacao`, pelo mapa do site): convênios ICM/ICMS, protocolos, ajustes SINIEF, despachos e atos COTEPE, no texto que o portal mantém, com as notas de alteração, prorrogação e revogação; o ato que já veio pelo Diário Oficial da União (atos COTEPE e despachos publicados de 2018 em diante) não ganha segundo arquivo, e os atos que o portal não traz (atos COTEPE/PMPF e /MVA, atos declaratórios, resoluções), só pelo DOU |
| CONTRAN e demais reguladores | Diário Oficial da União, Seção 1 |

Cada coletor documenta no cabeçalho a API ou o caminho que usa. Todos limitam a taxa a 1 a 4
requisições por segundo, são retomáveis (pulam o que já existe) e guardam o original em
`_fonte/`. Os coletores do SAPL seguem também o `robots.txt` de cada host
([`scripts/robots_txt.py`](scripts/robots_txt.py)): não pedem caminho vedado e adotam o `Crawl-delay`, que nos SAPL
é de 60 segundos. **Bloqueios de acesso automatizado não são contornados.** As exceções registradas são duas, ambas
autorizadas expressamente pelo mantenedor do acervo, a uma requisição a cada cinco segundos:

- os PDFs do Diário Oficial no portal das Prefeituras de Paulínia, Valinhos e Vinhedo, que o `robots.txt` desses
  portais, conferido em novembro de 2026, veda: em Paulínia, as edições de 2012 (17/11/2026); em Valinhos e Vinhedo,
  todas as edições (18/11/2026, confirmada em 19/11/2026). As autorizações ficam em
  [`scripts/portal_diario_oficial.py`](scripts/portal_diario_oficial.py), que recusa a opção `--apesar-do-robots` em
  qualquer outro município ou ano;
- as resoluções do CONAMA de 1984 a 2016 no portal `conama.mma.gov.br`, cujo `robots.txt` traz `Disallow: /`
  (20/11/2026). Nenhuma fonte oficial sem bloqueio traz o texto delas: o Diário Oficial da União em texto começa em
  2/1/2017 (antes, só a imagem das páginas), e o acervo do IBAMA veda robôs no `robots.txt` e responde com desafio
  anti-bot. A autorização fica em [`scripts/baixar_conama.py`](scripts/baixar_conama.py), que exige
  `--apesar-do-robots` e recusa os anos de 2017 em diante, cobertos pelo DOU.

---

## O que ainda falta

O plano inteiro, com meta e fonte por tipo de norma, está em **[PROGRESSO.md](PROGRESSO.md)**. A
ordem é: na fase 1, fechar a esfera federal e as leis estaduais; na fase 2, o infralegal (CONTRAN,
NRs do trabalho, ANVISA, Receita, CMN e Banco Central, CONAMA, CNJ, TSE e os 27 RICMS) e a
jurisprudência vinculante; na fase 3, o direito municipal, começando pelas capitais e pelos
maiores municípios. Ficam de fora as normas cujo texto não existe na fonte ou não pôde ser
obtido; cada caso tem uma linha, com o motivo, no `_falhas.jsonl` da pasta.

### Pendências das frentes em andamento

| O quê | Situação |
| --- | --- |
| **Decretos federais**: 272 já publicados que remetem a suplemento próprio ausente da transcrição, 218 tratados "apensos por cópia" e 54 anexos de 1900 a 1943, mais 5.328 publicados em dezembro de 2026 sem o anexo que a página da fonte não traz (projetos, orçamentos, plantas, estatutos, tabelas) | registrados em [`scripts/dados/pendencias-integralidade-publicadas/federal/decretos.json`](scripts/dados/pendencias-integralidade-publicadas/federal/decretos.json), com o trecho de cada um em [`federal/_auditoria_trava_anexo_20261121.json`](federal/_auditoria_trava_anexo_20261121.json) e, os de dezembro, em [`federal/_anexo_pendente.jsonl`](federal/_anexo_pendente.jsonl); não contam no progresso até o suplemento vir de outra fonte (DOU, Coleção das Leis) |
| **Decretos federais**: 264 publicados sem as imagens da página da fonte | registrados em [`scripts/dados/pendencias-integralidade-publicadas/federal/decretos.json`](scripts/dados/pendencias-integralidade-publicadas/federal/decretos.json) e listados em [`federal/_conteudo_visual_pendente.jsonl`](federal/_conteudo_visual_pendente.jsonl): em 252 as imagens são só traços e chaves de tabela (menos de 2 KB cada), em 12 há figura ou quadro escaneado; o campo `imagens_nao_transcritas` do arquivo diz quantas ficaram de fora, e eles não contam no progresso |
| **Campinas**: cerca de 900 atos do SAPL | retidos por integridade (OCR ilegível, vários atos na mesma página, texto de outro ato), cada um com o motivo registrado |
| **Campinas**: 53 atos até 1948 | o bibjuri só tem a ementa ou não tem a norma |
| **Campinas**: 84 decretos no recorte do DOM | retidos por integridade em [`municipais/_indice/dom-campinas/retidos.json`](municipais/_indice/dom-campinas/retidos.json) (epígrafe ausente no jornal, falta de assinatura ou anexo posterior) |
| **Paulínia**: 702 atos de 2012 a 2026 no recorte do Diário Oficial (Semanário Oficial até agosto de 2020) | retidos por integridade em [`municipais/SP/paulinia/_falhas.jsonl`](municipais/SP/paulinia/_falhas.jsonl) (anexo depois das assinaturas, quadro lido como prosa ou fora de ordem, falta de assinatura, data do fecho diferente da epígrafe), mais 33 republicações a conferir; 11 edições ficam fora porque o número impresso no PDF não é o da listagem do portal (nº 968, 1029, 1052, 1184, 1272, 1988, 2086, 2262, 2353, 2657 e 2755). Nas nº 937 a 945, de janeiro e fevereiro de 2012, o número e a data só estão na capa, em imagem: a identidade dessas edições foi conferida por OCR da capa, com número e data iguais aos da listagem |
| **Valinhos**: 576 atos de 2017 a 2026 no recorte dos Atos Oficiais | retidos por integridade em [`municipais/SP/valinhos/_falhas.jsonl`](municipais/SP/valinhos/_falhas.jsonl) (republicação ou citação de ato antigo, anexo depois das assinaturas, quadro lido como prosa, epígrafe repetida, edição com a data de outra no título), mais 42 republicações a conferir; 48 edições ficam fora porque o número impresso no PDF falta ou não é o da listagem. Os Atos Oficiais começam em 2017: as edições anteriores, jornal com notícias e atos (2006 a 2016 e 71 de 2017), estão em cache, fora do leiaute lido |
| **Vinhedo**: 1.180 atos de 2021 a 2026 no recorte do Boletim Municipal | retidos em [`municipais/SP/vinhedo/_falhas.jsonl`](municipais/SP/vinhedo/_falhas.jsonl): 88 porque a página reproduz o documento escaneado, cujo texto é OCR da origem, e os demais por integridade (falta de artigo ou de assinatura, texto depois das assinaturas, quadro lido como prosa), em boa parte também documentos escaneados; 526 edições têm páginas em imagem sem texto, cujos atos não são lidos, e 4 ficam fora sem número no cabeçalho. O Boletim gerado pelo sistema começa em agosto de 2021: as edições anteriores, jornal composto no InDesign (2010 a julho de 2021), estão em cache, fora do leiaute lido |
| **Jarinu**: 331 das 421 normas coletadas do SAPL da Câmara | retidas no fechamento do SAPL (`auditar_integralidade_pdf_sapl.py`, `auditar_imagens_pdf_sapl.py` e `liberar_decorativos_sapl.py`): as de 1995 a 2020 são PDFs escaneados com o OCR da origem embutido e não entram como nascidas digitais (200 com imagem de página inteira, 106 com texto que diverge do PDF); das de 2021 a 2026, nascidas digitais, 17 têm texto que diverge do PDF (nome de quem assina, cabeçalho ou números de tabela e timbre fora do Markdown ou fora de ordem), 7 têm imagem que ocupa mais de 5% da página e 1 traz código QR, código de barras e assinatura manuscrita. Entram a Resolução nº 2/2019 e 89 leis de 2023 a 2026 ([lote](municipais/_lotes/20261206-jarinu-sapl-carimbo-1doc)) |
| **São Paulo (capital)**: 8 dos 6.746 atos de 2021 a 2026 do catálogo da Prefeitura | retidos em [`municipais/SP/sao-paulo/_falhas.jsonl`](municipais/SP/sao-paulo/_falhas.jsonl): as páginas dos Decretos 60.439, 63.633, 64.391 e 65.283 trazem o texto do 50.866/2009, do 63.631, do 64.392 e do 65.282, as do 61.214 e do 62.189 trazem os números 61.124 e 61.189, a do 63.668 traz a epígrafe sem número, e o Diário Oficial não entrega um dos anexos do 65.656 (HTTP 404); 19 números de decreto não estão no catálogo, nem pela busca por número (61.517, 61.930, 62.449, 62.575, 62.799, 63.335, 63.669, 63.929 a 63.931, 63.951 a 63.953, 64.109, 64.202, 64.536, 65.140, 65.510 e 65.650). As leis e os decretos anteriores a 2021 ainda não foram coletados |
| **Banco Central**: 457 dos 14.878 normativos do portal | retidos em [`reguladores/bcb/_falhas.jsonl`](reguladores/bcb/_falhas.jsonl): 285 com anexo próprio referido e ausente do texto (214 no texto do portal, 71 no PDF), 57 com imagem no texto, 36 com página em imagem no PDF que não dá para separar do texto (a primeira página é imagem, ou a página em imagem traz o OCR da origem), 26 números não utilizados, 25 de 2016 em diante cujo PDF só está em `/Lists/` (proibido pelo `robots.txt`), 15 com a data do PDF diferente da do portal, 11 com erro de digitação no número do PDF, 1 vazio e 1 sem a versão original listada. Estão publicados e no registro de pendências de integralidade, sem contar no progresso: 485 de 1974 a 1989 em que o PDF traz o anexo, a tabela ou o formulário em imagem (o arquivo tem só o texto das outras páginas e o campo `paginas_em_imagem` diz quais ficaram de fora; lista em [`reguladores/bcb/_paginas_em_imagem.jsonl`](reguladores/bcb/_paginas_em_imagem.jsonl)) e 213 que citam anexo que não está no texto; os 44.003 Comunicados ficam fora |
| **CONAMA**: 13 dos 484 registros de 1984 a 2016 na listagem do portal | retidos em [`reguladores/conama/_falhas.jsonl`](reguladores/conama/_falhas.jsonl): 6 sem arquivo, 2 registros com número repetido na listagem, 2 com a epígrafe que não confere com a listagem (a 21/1993 traz "N.º 2A"), 2 arquivos que não são PDF (página de erro e arquivo vazio) e 1 PDF escaneado, que pede OCR |
| **CONFAZ**: 67 dos 6.812 convênios, 120 dos 3.239 protocolos, 4 dos 840 ajustes SINIEF, 159 dos 4.090 despachos e 143 dos 2.155 atos COTEPE do portal | retidos em [`reguladores/confaz/_falhas.jsonl`](reguladores/confaz/_falhas.jsonl): 88 em que as datas do próprio texto não concordam (epígrafe ou fecho diferente do preâmbulo, sem um fecho que desempate), 56 sem data no texto (entre eles a série de protocolos de 1976 que só traz a data da publicação), 23 com a publicação no DOU anterior à data do ato, 12 com a epígrafe sem leitura (mês ou ano truncado, espécie ausente), 9 com a epígrafe de outro número ou de outra espécie que não a do endereço, 2 com tabela que o conversor recusa e 1 sem cláusula nem artigo; nos despachos e atos COTEPE, 195 com a epígrafe sem leitura (78 páginas de 1999 que só trazem o anexo de um ato), 32 sem a autoridade que assina, 29 com a epígrafe de outro número ou ano que não o do endereço, 24 com a epígrafe e o fecho em datas diferentes, 19 com a publicação no DOU anterior à data do ato e 3 sem data |
| **CONFAZ**: 389 atos do portal publicados sem as imagens do corpo (246 despachos, 107 atos COTEPE, 30 protocolos, 5 convênios e 1 ajuste SINIEF) | registrados em [`scripts/dados/pendencias-integralidade-publicadas/reguladores/confaz.json`](scripts/dados/pendencias-integralidade-publicadas/reguladores/confaz.json) e listados em [`reguladores/confaz/_imagens_pendentes.jsonl`](reguladores/confaz/_imagens_pendentes.jsonl): a imagem é o modelo de documento, o mapa ou a tabela escaneada que o ato anexa (nos despachos e atos COTEPE de ECF e PAF-ECF, em geral uma figura de menos de 2 KB, como o símbolo que o equipamento imprime no cupom); o campo `imagens_nao_transcritas` do arquivo diz quantas ficaram de fora, e eles não contam no progresso |
| **Paraná**: 12.675 atos publicados sem o anexo que não dá transcrição fiel (PDF com página escaneada, com imagem, de camada textual insuficiente ou sem o mapa de caracteres da fonte; documento do Word ou do LibreOffice que só traz imagem; planilha, RTF, JPEG, PNG ou TIFF) | registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/PR.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/PR.json) e listados em [`estaduais/PR/_anexos_pendentes.jsonl`](estaduais/PR/_anexos_pendentes.jsonl), com o endereço e o SHA-256 da página e de cada anexo; o arquivo traz o texto do ato e uma seção que identifica o anexo, o campo `anexos_nao_transcritos` diz quais ficaram de fora, e eles não contam no progresso |
| **São Paulo (capital)**: 88 atos de 2021 a 2026 publicados sem o anexo que não dá transcrição fiel (77: PDF com página escaneada, com imagem ou de fonte sem mapa de caracteres, documento do Office ou página HTML), sem a imagem do corpo (10) ou sem o anexo a que remetem, ausente da página (1) | registrados em [`scripts/dados/pendencias-integralidade-publicadas/municipais/SP.json`](scripts/dados/pendencias-integralidade-publicadas/municipais/SP.json) e listados em [`municipais/SP/sao-paulo/_anexos_pendentes.jsonl`](municipais/SP/sao-paulo/_anexos_pendentes.jsonl), com o endereço e o SHA-256 da página e de cada anexo; os campos `anexos_nao_transcritos` e `imagens_nao_transcritas` do arquivo dizem o que ficou de fora, e eles não contam no progresso |
| **45 documentos publicados com trecho ilegível** | registrados em [`scripts/dados/pendencias-integralidade-publicadas/`](scripts/dados/pendencias-integralidade-publicadas/) (estado `texto_ilegivel_na_transcricao`): em 33 atos de Salvador o PDF do Diário Oficial traz trechos, em geral do anexo, numa fonte sem mapa de caracteres, e o texto os marca; em 2 normas do Piauí o trecho sai como número de glifo, pelo mesmo motivo; em 10 (3 do Piauí, 2 de Santa Catarina, 1 da Paraíba, 1 do Tocantins, 1 de Montadas, 1 de Santa Lúcia e 1 de Paulínia) a própria fonte traz caracteres perdidos |
| **Amapá, Espírito Santo, Maranhão, Pernambuco, Rio Grande do Sul e Santa Catarina**: 76 atos publicados com o texto de outro | registrados em [`scripts/dados/pendencias-integralidade-publicadas/`](scripts/dados/pendencias-integralidade-publicadas/) (estado `texto_de_outro_ato_na_fonte`): as páginas da Assembleia para os Decretos 55.636, 57.255, 59.545, 60.465, 60.598, 60.648, 60.749 e 60.979 e para a Lei 13.588 trazem o texto dos Decretos 55.363, 56.255, 59.546, 60.645, 59.598, 60.548, 60.746 e 60.978 e da Lei 10.588, e as do LEGIS para as Leis 6.688/1974, 7.048/1976, 7.197/1978 e 7.539/1981 o das Leis 6.488, 7.748, 7.194 e 7.739; no Amapá, o e-Legis troca o texto de 13 decretos legislativos, quase todos de títulos de cidadania, e o das Leis 180/1994, 769/2003, 1.111/2007 e 1.734/2013, e não traz o da Lei 1.029/2006; no Espírito Santo, o sistema da Assembleia põe o texto de outro ato nas páginas das Leis 282/1949, 325/1950, 795/1954, 5.107, 5.128 e 5.162/1995, 6.507/2000, 6.916/2001, 7.875/2004, 9.403/2010, 11.784 e 11.837/2023, da Lei Delegada 4/1967, do Decreto Legislativo 4/1984 e das Resoluções 2.229/2005, 2.836/2010, 3.978/2015, 5.472/2018, 6.242, 6.244, 6.462, 6.656, 6.732 e 6.733/2019, 10.866/2024, 12.084/2025, 12.358, 13.139 e 13.203/2026; no Maranhão, o arquivo do GED para as Leis 2.994/1969, 3.110/1970, 4.808 e 4.823/1987, 7.070/1998, 9.133/2010, 9.668 e 9.669/2012, 12.215 e 12.293/2024 é o mesmo de outra lei; em Santa Catarina, as páginas da Assembleia para a Lei Complementar 332/2006 e as Leis 6.697/1985, 16.873/2016, 18.328/2022, 19.242, 19.301 e 19.302/2025 trazem o texto da LC 322 e das Leis 6.696, 16.673, 18.329, 19.241, 19.231 e 18.302; o campo `observacao_fonte` ou a pendência de cada arquivo diz isso |
| **CONTRAN**: resoluções 1.020 a 1.031 | não aparecem no DOU sob a hierarquia do CONTRAN |

### Pendências das fontes estaduais

| O quê | Por quê |
| --- | --- |
| **PR**: 19 atos retidos; leis ordinárias de junho de 1954 | o que o índice da fonte lista está no acervo: decretos (1988 a 2026 e os 10 anteriores, de 1894 a 1987), portarias, resoluções, leis ordinárias e complementares, emendas e a Constituição (ver a frente Paraná no balanço acima); `scripts/estados/pr.py` coleta a 0,2 req/s e para quando o servidor recusa (teto de cerca de 15 req/min); dos 19 retidos em `estaduais/PR/_falhas.jsonl`, 10 têm o anexo vazio na fonte e 2 não têm texto (os 12 pedidos de novo em 03/12/2026, com a mesma resposta), e 7 trazem a epígrafe desmentida pela publicação, pela listagem ou pelo fecho; a fonte não entrega a listagem de junho de 1954 das leis ordinárias, e os atos desse mês ficam fora do índice |
| **RJ**: 25.078 normas, com decretos quase só de 1994 a 2004 | a base da ALERJ, no Lotus Notes, não traz os outros; faltam os do Poder Executivo de 2005 em diante e a maior parte dos anteriores a 1994 |
| **RN**: leis ordinárias a partir de 1994, menos 1.401 atos | o acervo da Assembleia não tem PDF anterior, e o de 1.401 atos da listagem, quase todos de 1999 a 2010, dá 404 ([`_falhas.jsonl`](estaduais/RN/_falhas.jsonl)) |
| **RS**: 14.129 decretos, 9.182 decretos legislativos, 5.566 leis, 631 resoluções e 2 emendas antigas sem texto, e 50 atos retidos | os sem texto estão no índice, mas a página responde "NORMA SEM TEXTO": nunca foram digitalizados; dos retidos em `estaduais/RS/_falhas.jsonl`, 45 trazem o texto de outro ato, 3 não abrem e 2 têm o campo do texto sem fecho na página; 208 atos entraram sem as figuras, registradas como pendência |
| **ES**: 458 normas que a Assembleia lista ou listou (a listagem de hoje tem 28.673) | retidas em [`estaduais/ES/_falhas.jsonl`](estaduais/ES/_falhas.jsonl): 256 sem texto na fonte (202 decretos legislativos, 29 leis delegadas, 15 resoluções e 10 leis), 114 em que o texto ligado traz o número ou a espécie de outra norma, 51 que repetem o texto de outro código (49 com a mesma espécie, número e ano, e 2 com o número errado na listagem), 29 não emitidas, segundo a própria fonte, 6 em PDF que não se lê com segurança e 2 em arquivo `.mht` que o site não entrega |
| **ES**: 1.058 atos publicados com imagem no corpo sem transcrição | registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/ES.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/ES.json) e listados, com o endereço de cada imagem, em [`estaduais/ES/_anexos_pendentes.jsonl`](estaduais/ES/_anexos_pendentes.jsonl): são quadros, organogramas, mapas e anexos escaneados (618 dos atos estão revogados); em 104 o site serve o brasão do Estado no lugar da imagem do anexo, e em 2 a página só traz a figura em VML, que os navegadores de hoje não mostram. A Lei 641/1951 só tem a ficha do catálogo (estado `somente_ficha_do_catalogo`) |
| **SE**: 5 das 12.519 normas que a Assembleia lista | retidas em [`estaduais/SE/_falhas.jsonl`](estaduais/SE/_falhas.jsonl): a página do Decreto-Lei 436/1970 traz a epígrafe do 435, a da Resolução 17/1968 a da 12 e a da Resolução 2-A/1947 a da 2; a Lei 5.852/2006 e a Resolução 2/2003 têm no corpo imagem que o site não entrega |
| **SE**: 4.057 decretos escaneados, quase todos de 1970 a 2014 | retidos em [`estaduais/SE/_falhas-ocr.jsonl`](estaduais/SE/_falhas-ocr.jsonl), cada um com o motivo: em 2.129 o OCR da imagem também não se lê, em 844 ele não confirma o número, a data ou a ementa, e nos outros falta um artigo, sobra trecho sem leitura ou os dois leitores discordam |
| **SC**: 10.924 decretos só com a ficha do catálogo | a Assembleia não publica o texto deles, só a data, a publicação no Diário Oficial e a ementa (quase todos são da década de 1990, e muitos são aprovações de convênios): registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/SC.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/SC.json) (estado `somente_ficha_do_catalogo`) |
| **SC**: 215 atos publicados com imagem no corpo sem transcrição | registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/SC.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/SC.json) e listados, com o endereço ou o SHA-256 de cada imagem, em [`estaduais/SC/_anexos_pendentes.jsonl`](estaduais/SC/_anexos_pendentes.jsonl): são quadros, organogramas, medalhas, placas e manuais de identidade; em 69 a página só cita o arquivo do Word que ela não traz |
| **MS**: 708 atos publicados com anexo ou imagem sem transcrição (350 com imagem no corpo, 222 cujo anexo transcrito traz imagem e 141 com anexo em arquivo não transcrito; um ato pode estar em mais de um grupo) | registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/MS.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/MS.json) e listados, com o arquivo e o motivo de cada um, em [`estaduais/MS/_anexos_pendentes.jsonl`](estaduais/MS/_anexos_pendentes.jsonl): são mapas, organogramas, modelos de formulário e fórmulas em imagem, e anexos em PDF com imagem, documentos do Word com caixa de texto ou numeração automática e arquivos ZIP |
| **Acre**: 57 leis e decretos do LEGIS com imagem, página ou anexo em PDF que a transcrição não traz por inteiro | registrados em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/AC.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/AC.json), cada um com o nome do arquivo, o endereço e o motivo; entre eles há leis orçamentárias, com capas e gráficos |
| **AC e AL**: 14 leis publicadas com desenho ou imagem do Word sem transcrição (13 do Acre e 1 de Alagoas) | registradas em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/AC.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/AC.json) e [`scripts/dados/pendencias-integralidade-publicadas/estaduais/AL.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/AL.json): no Acre são organogramas (12 leis) e o esquema das promotorias por bacia hidrográfica (Lei Complementar 159/2006), de que o arquivo traz as palavras das caixas, no fim, sem as ligações do desenho; em Alagoas, a tabela do crédito da Lei 9.431/2024, que na fonte é uma imagem. O campo `imagens_nao_transcritas` do arquivo diz o que ficou de fora, e elas não contam no progresso |
| **MA**: a Lei Complementar 13/1991 (Ministério Público) só até o art. 53 | registrada em [`scripts/dados/pendencias-integralidade-publicadas/estaduais/MA.json`](scripts/dados/pendencias-integralidade-publicadas/estaduais/MA.json) (estado `texto_cortado_na_fonte`): o PDF do GED acaba no título da seção seguinte |
| **CE e MA**: só leis | o BELT do Ceará e o GED do Maranhão não carregam decreto nem ato infralegal; precisam das Casas Civis estaduais |
| **MG**: sem o índice anual em CSV | `dadosabertos.almg.gov.br/arquivo/legislacao-mineira/download`, o índice de `scripts/estados/mg.py`, passou a responder 204 sem conteúdo, e o `robots.txt` da fonte só libera `/api/v2/` e a documentação; a API v2 responde, e dela vieram as 2.851 normas do #98 (1947 a 2026). O acervo tem 87.690 |

---

## Qualidade e auditoria

| Verificação | Como |
| --- | --- |
| Cabeçalho, datas, pastas, tipos e estrutura | `scripts/auditar.py --staged`, sobre os arquivos exatamente como entrarão no commit |
| Texto ilegível (fonte do PDF sem mapa de caracteres, acento perdido) | `scripts/auditar.py` barra o documento com 20 ou mais caracteres de controle ou U+FFFD que não esteja registrado como pendência de integralidade |
| Identidade IBGE, rotas e duplicatas entre lotes municipais | `scripts/auditar_municipal.py --staged` |
| Identidade das normas de Campinas contra a API do SAPL | `scripts/municipios/campinas/campinas.py verificar` |
| Testes dos coletores e conversores | os testes listados em `.github/testes-ci.txt`, rodados no CI |
| Contagens e progresso | `.githooks/pre-commit` regenera `PROGRESSO.md`, `progresso.svg` e os números da seção "O acervo" deste README (ative com `git config core.hooksPath .githooks`) |

Os PDFs escaneados passam por OCR com o framework Vision do macOS (`scripts/ocr.swift`). Em
digitalizações de duas colunas, o OCR procura a calha vertical entre as colunas e lê a da
esquerda inteira antes da direita, só quando a calha é limpa e os dois lados são prosa;
`scripts/bin/ocr --diagnostico arquivo.pdf` relata, por página, se achou uma calha.
`scripts/corrigir_ocr.py` corrige ordinais confundidos (`Art. 19` por `Art. 1º`) só quando a
numeração resultante fica coerente. Ainda pode haver erros de reconhecimento, segmentação e ordem
de leitura.

---

## Histórico do git

A base do histórico tem 323.851 commits, um por norma, em ordem cronológica de 1822 em diante,
cada um assinado por quem promulgou a norma. A autoria sai do bloco de assinatura do próprio texto
(`scripts/signatarios.py`); quando a assinatura não está legível, o autor é a instituição, e a
mensagem do commit diz de onde a autoria saiu, na linha `Autoria:`. Os e-mails desses autores são
sintéticos, no formato `nome-sobrenome-NNNNN@exemplo.com`.

O git não representa datas anteriores a 1970, que viram timestamp negativo e são rejeitadas pelo
GitHub. Nesses commits, a data fica fixada em 01-01-1970 e a data real vai no fim do título,
depois de ` | `, repetida no corpo da mensagem.

As normas acrescentadas depois entram em commits de lote, um por pull request, no padrão
"Acrescenta 7356 decretos do Estado de São Paulo de 1980 a 1989". Para usar o acervo basta o
clone raso (`--depth 1`); a linha do tempo norma a norma exige o clone completo.

---

## Reproduzir e atualizar

**Requisitos:** Python 3 e `pdftotext` (poppler). O OCR usa o framework Vision do macOS,
compilado com `swiftc -O scripts/ocr.swift -o scripts/bin/ocr`; recompile-o quando o `ocr.swift` mudar: o OCR
recortado de João Pessoa pede a opção `--linhas`, que o binário anterior não conhece. O conversor deixa o binário aberto
(`--servidor`) e lê muitos arquivos no mesmo processo: cada processo do Vision prende uma porta do WindowServer até o
logout, e centenas de milhares derrubam a sessão. A reconstrução geométrica dos
diários municipais requer `pypdf`. Para JPEG, TIFF e PNG, o conversor pode usar Tesseract 5 com o
modelo português
[`tessdata_best/por.traineddata`](https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/main/por.traineddata)
em `scripts/bin/tessdata/por.traineddata`, com SHA-256
`711de9dbb8052067bd42f16b9119967f30bada80d57e2ef24f65d09f531adb04`.

```sh
# coletar: todos os coletores são retomáveis e pulam o que já existe
python3 -I scripts/baixar_federal.py
python3 -I scripts/coletar_relacoes_federais.py --saida /tmp/relacoes   # quem mudou quem, na base do Senado (~240 mil pedidos)
python3 -I scripts/relacoes_federais.py --brutos /tmp/relacoes          # grava federal/_relacoes
python3 -I scripts/situacao_federal.py --brutos /tmp/relacoes --gravar  # leva a situação da base ao cabeçalho
python3 -I scripts/relacoes_estaduais.py --gravar                       # grava estaduais/_relacoes, a partir do texto do acervo
python3 -I scripts/atualizar_compiladas.py                              # troca pelo compilado o texto das normas mudadas depois dele
python3 -I scripts/estados/sp.py                  # um estado por script
python3 -I scripts/estados/sapl.py baixar PB      # estados com SAPL
python3 -I scripts/baixar_organicas_sapl.py --modo legislacao --host sapl.campinas.sp.leg.br --siglas LEI --ano 1995 --rps 1
python3 -I scripts/baixar_bibjuri_campinas.py --tipo decreto --de 1970 --ate 1979
python3 -I scripts/baixar_senado_publicacoes.py --tipos DPL-n,DEC-sn,ALV --rps 1.5   # o texto que só a base do Senado tem
python3 -I scripts/baixar_dou.py --de 2026-10-01 --ate 2026-10-31 --orgaos contran

# diários municipais da SIGPUB: duas colunas por página; lê pela geometria e remonta todas as normas de cada edição
export SIGPUB_DIR=/tmp/sigpub                     # PDFs, páginas lidas e o plano da troca
python3 scripts/sigpub_baixar.py                  # a lista das edições e os PDFs
python3 scripts/sigpub_extrair.py                 # o texto de cada página (requer pypdf)
python3 scripts/sigpub_montar.py                  # as normas de cada edição, com cidade, número e ementa
python3 scripts/sigpub_trocar.py --gravar         # troca no acervo; sem --gravar, só relata

# conferir antes do commit
git add <arquivos do lote>
python3 -I scripts/auditar.py --staged
python3 -I scripts/auditar_municipal.py --staged --saida /tmp/auditoria-municipal.json
python3 -I scripts/municipios/campinas/campinas.py verificar --siglas LEI --anos 1995

# manter em ordem
python3 -I scripts/reconverter.py [UF ...]        # regenera os .md a partir de _fonte
python3 -I scripts/normalizar.py                  # pastas, tipos e cabeçalhos canônicos
python3 -I scripts/corrigir_ocr.py                # ordinais do OCR
python3 -I scripts/corrigir_datas_invalidas.py    # datas que não existem no calendário
python3 -I scripts/relatorio.py                   # atualiza COBERTURA.md
python3 -I scripts/progresso.py                   # atualiza PROGRESSO.md e progresso.svg
python3 -I scripts/estatisticas.py                # atualiza estatisticas.html
python3 -I scripts/catalogo_site.py --saida /tmp/site --estatico site   # site de consulta, que
python3 -m http.server -d /tmp/site 8000          # abre em http://localhost:8000/ (aqui, a página de
                                                  # uma norma pede ".html" no fim; no GitHub Pages, não)
```

Os quatro scripts de manutenção são **idempotentes** e rodam em simulação por padrão: só gravam
com `--aplicar`. Rodar de novo, depois de aplicado, relata zero mudanças.

---

## Como contribuir

O guia está em [CONTRIBUTING.md](CONTRIBUTING.md): clone raso ou sparse checkout para não baixar o
histórico inteiro, formato dos arquivos, regras para coletores e a validação obrigatória antes do
commit.

---

## Licença

Os textos das normas são **atos oficiais** e, pelo art. 8º, IV, da Lei nº 9.610/98, não são objeto
de proteção autoral. O código está sob a licença MIT; veja [LICENSE](LICENSE).
