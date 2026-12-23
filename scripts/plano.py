"""O plano do acervo: todo tipo de norma brasileira que deve estar aqui, onde fica e de onde vem.

Este arquivo é a única fonte de verdade sobre o escopo. `scripts/progresso.py` o lê, conta o que
já existe em disco e gera `progresso.svg` e `PROGRESSO.md`. Um tipo de norma que não está nesta
lista não é medido; um que está e tem zero arquivos aparece como lacuna aberta.

`meta=None` indica universo ainda desconhecido e fica fora dos percentuais.
O campo `meta` numérico passa por três estados, nesta ordem. Começa como **estimativa** do tamanho do
universo de cada tipo, montada a partir da numeração mais recente da série e da ordem de grandeza
que a fonte declara — serve para dimensionar a barra, não para afirmar um número oficial. Quando o
índice da fonte é baixado, vira o **tamanho real do índice**: é o caso das séries federais, todas
contadas em `federal/_indice/`. O fim de uma execução não reduz a meta ao volume coletado:
falhas e itens sem texto continuam sendo lacunas. Alterar a meta exige evidência do índice
oficial, com duplicatas e recortes identificados.

`caminho` é relativo à raiz do repositório, aceita `*` (um nível) para varrer as 27 unidades
federativas ou os municípios, e aceita vários caminhos separados por vírgula quando um mesmo item
reúne pastas que as fontes distinguem (lei promulgada e lei constitucional, por exemplo).

Um `caminho` terminado em `.json` é um índice (`{"decretos": [{"path": ...}, ...]}`) de arquivos que estão na pasta de
outro item: a linha do item e o setor dele contam esses arquivos, e os totais da fase e do acervo, que já os têm pelo
outro item, não os contam de novo.
"""
import collections

Item = collections.namedtuple("Item", "setor nome caminho meta fase fonte")


def por_indice(item):
    """O item conta, pelo índice, arquivos que ficam na pasta de outro item."""
    return item.caminho.endswith(".json")


# As fases organizam a coleta por escopo e fontes disponíveis.
FASES = {
    1: ("Fase 1 — legislação federal e leis estaduais", "Planalto, Senado, Câmara e assembleias"),
    2: ("Fase 2 — infralegal e jurisprudência", "diários oficiais e portais de órgãos e tribunais"),
    3: ("Fase 3 — direito municipal", "5.571 municípios no cadastro do IBGE, sem índice legislativo central"),
}

PLANO = [
    # ----------------------------------------------------------------- Constituição e leis federais
    Item("Constituição Federal", "Constituição de 1988 (texto compilado; edição no cabeçalho)", "constituicao.md", 1, 1,
         "https://www.planalto.gov.br"),
    Item("Constituição Federal", "Constituições históricas (1824, 1891, 1934, 1937, 1946, 1967, 1969)",
         "federal/constituicoes-historicas", 7, 1, "https://www.planalto.gov.br"),
    Item("Constituição Federal", "Emendas constitucionais e de revisão (desde a de 1926)", "federal/emendas-constitucionais", 198, 1,
         "https://normas.leg.br"),

    Item("Constituição Federal", "Atos institucionais e do Comando Supremo da Revolução (1964–1969)", "federal/atos-institucionais", 26, 1,
         "Senado (legis.senado.leg.br)"),

    Item("Leis federais", "Leis ordinárias, numeradas e não numeradas (1822–hoje)", "federal/leis-ordinarias", 16883, 1,
         "Senado (índice) + normas.leg.br (texto)"),
    Item("Leis federais", "Leis complementares", "federal/leis-complementares", 244, 1, "normas.leg.br"),
    Item("Leis federais", "Atos complementares (1965–1978)", "federal/atos-complementares", 105, 1, "Senado (legis.senado.leg.br)"),
    Item("Leis federais", "Leis delegadas (série encerrada)", "federal/leis-delegadas", 13, 1, "normas.leg.br"),
    Item("Leis federais", "Leis constitucionais da Carta de 1937 (1938–1946)", "federal/leis-constitucionais", 21, 1,
         "https://www.planalto.gov.br/ccivil_03/LEIS/LCT/Quadro_Lct.htm"),
    Item("Leis federais", "Decretos-leis (série encerrada em 1988)", "federal/decretos-lei", 12378, 1,
         "normas.leg.br"),

    # ------------------------------------------------------------------------- Atos do Congresso
    Item("Atos do Congresso", "Decretos legislativos (os do Poder Legislativo desde 1828)", "federal/decretos-legislativos", 26011, 1,
         "normas.leg.br + Senado"),
    Item("Atos do Congresso", "Medidas provisórias (originais e reedições)", "federal/medidas-provisorias", 7497, 1,
         "Planalto + normas.leg.br"),
    Item("Atos do Congresso", "Resoluções do Senado Federal", "federal/resolucoes-senado", 6578, 1,
         "normas.leg.br"),
    Item("Atos do Congresso", "Resoluções da Câmara dos Deputados", "federal/resolucoes-camara", 2300, 1,
         "camara.leg.br"),
    Item("Atos do Congresso", "Resoluções do Congresso Nacional e da Revisão Constitucional",
         "federal/resolucoes-congresso", 95, 1,
         "normas.leg.br"),
    Item("Atos do Congresso", "Regimentos internos (Senado, Câmara, Congresso)", "federal/regimentos", 3, 1,
         "senado.leg.br, camara.leg.br"),

    # ---------------------------------------------------------- Decretos do Executivo federal
    Item("Decretos do Executivo federal", "Decretos numerados (1834–hoje, todas as séries)",
         "federal/decretos", 149346, 1, "normas.leg.br + Planalto"),
    Item("Decretos do Executivo federal", "Decretos não numerados (1808–hoje)", "federal/decretos-nao-numerados", 16049, 1,
         "Planalto + Senado"),
    Item("Decretos do Executivo federal", "Alvarás, cartas, manifestos e proclamações da Corte (1808–1837)", "federal/alvaras-e-cartas", 508, 1,
         "Senado (legis.senado.leg.br)"),
    Item("Decretos do Executivo federal", "Regulamentos consolidados (RIR, RIPI, Aduaneiro, RPS, PAF)",
         "federal/regulamentos", 20, 1, "Planalto"),

    # ------------------------------------------------------------------ Tratados internacionais
    # os decretos de promulgação ficam em federal/decretos; o índice (scripts/indice_promulgacoes.py) os aponta
    Item("Tratados internacionais", "Decretos de promulgação de tratados", "tratados/decretos-de-promulgacao.json", 4000, 1,
         "normas.leg.br + Planalto"),
    Item("Tratados internacionais", "Tratados de direitos humanos (status constitucional/supralegal)",
         "tratados/direitos-humanos", 40, 1, "MRE + Planalto"),
    Item("Tratados internacionais", "Convenções da OIT ratificadas", "tratados/oit", 100, 1, "ilo.org + MTE"),
    Item("Tratados internacionais", "Acordos de bitributação", "tratados/bitributacao", 40, 1, "RFB"),
    Item("Tratados internacionais", "Normas do Mercosul internalizadas", "tratados/mercosul", 1500, 1,
         "mercosur.int"),

    # ---------------------------------------------------------------------------- Tributário
    Item("Infralegal — tributário", "Receita Federal: instruções normativas, portarias, atos declaratórios, soluções de consulta e pareceres normativos",
         "reguladores/rfb", 115238, 2, "RFB — Sijut (23 espécies normativas) e Diário Oficial da União"),
    # meta: os 17.136 atos das cinco seções do mapa do site do portal no recorte (6.812 convênios, 3.239 protocolos,
    # 840 ajustes SINIEF, 4.090 despachos e 2.155 atos COTEPE; o que o mapa repete, retifica à parte ou só anexa fica
    # fora) mais os 679 atos que só vieram pelo DOU (atos declaratórios, atos COTEPE/PMPF, /MVA e 37 /ICMS que o portal
    # não tem, resoluções, retificações e 1 portaria)
    Item("Infralegal — tributário", "CONFAZ: convênios, protocolos, ajustes SINIEF, despachos e atos COTEPE",
         "reguladores/confaz", 17815, 2, "portal oficial CONFAZ e Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — tributário", "Tesouro Nacional: portarias e instruções",
         "reguladores/stn", 2000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — tributário", "Procuradoria-Geral da Fazenda Nacional",
         "reguladores/pgfn", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — tributário", "CARF: súmulas e resoluções",
         "reguladores/carf", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — tributário", "Ministério da Fazenda: demais atos normativos",
         "reguladores/fazenda", 3000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — tributário", "Ministério da Economia (denominação histórica)",
         "reguladores/ministerio-da-economia", None, 2, "Diário Oficial da União (órgão literal da publicação)"),

    # ---------------------------------------------------------------- Trânsito e transportes
    Item("Infralegal — trânsito e transportes", "CONTRAN: resoluções, deliberações e o Manual Brasileiro de Sinalização",
         "reguladores/contran", 1357, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "SENATRAN/DENATRAN: portarias",
         "reguladores/senatran", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "ANTT: resoluções",
         "reguladores/antt", 6000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "ANTAQ: resoluções",
         "reguladores/antaq", 500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "ANAC: resoluções e RBAC",
         "reguladores/anac", 700, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "Ministério dos Transportes: demais atos normativos",
         "reguladores/transportes", 2000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "Ministério de Portos e Aeroportos",
         "reguladores/portos-aeroportos", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trânsito e transportes", "Ministério da Infraestrutura (denominação histórica)",
         "reguladores/ministerio-da-infraestrutura", None, 2, "Diário Oficial da União (órgão literal da publicação)"),

    # --------------------------------------------------------------------------------- Saúde
    Item("Infralegal — saúde", "ANVISA: RDC, instruções normativas e portarias",
         "reguladores/anvisa", 3100, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — saúde", "Ministério da Saúde: portarias GM/MS e consolidadas",
         "reguladores/ms", 30000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — saúde", "Conselho Nacional de Saúde: resoluções",
         "reguladores/cns", 700, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — saúde", "ANS: resoluções normativas",
         "reguladores/ans", 600, 2, "Diário Oficial da União (in.gov.br)"),

    # ---------------------------------------------------------------- Trabalho e previdência
    Item("Infralegal — trabalho e previdência", "Ministério do Trabalho: normas regulamentadoras (NR-1 a NR-38) e portarias",
         "reguladores/mte", 3038, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trabalho e previdência", "INSS: instruções normativas",
         "reguladores/inss", 160, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trabalho e previdência", "Secretaria de Previdência: instruções normativas e portarias",
         "reguladores/sprev", 900, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — trabalho e previdência", "PREVIC: resoluções e instruções",
         "reguladores/previc", 400, 2, "Diário Oficial da União (in.gov.br)"),

    # ------------------------------------------------------------------------- Meio ambiente
    Item("Infralegal — meio ambiente", "CONAMA: resoluções",
         "reguladores/conama", 520, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "IBAMA: instruções normativas e portarias",
         "reguladores/ibama", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "ICMBio: instruções normativas",
         "reguladores/icmbio", 400, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "ANA e CNRH: resoluções",
         "reguladores/ana", 3000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "Serviço Florestal Brasileiro: instruções normativas",
         "reguladores/sfb", 200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "Ministério da Agricultura: instruções normativas",
         "reguladores/mapa", 3000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "Ministério do Meio Ambiente: demais atos normativos",
         "reguladores/mma", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — meio ambiente", "Ministério da Pesca e Aquicultura",
         "reguladores/pesca", 600, 2, "Diário Oficial da União (in.gov.br)"),

    # ---------------------------------------------------------------------------- Financeiro
    # Meta pelo índice do portal de normativos do BC (20/11/2026, baixar_bcb.py): 4.838 Resoluções (CMN, até 2020), 510
    # Resoluções CMN, 607 Resoluções BCB, 21 Resoluções Conjuntas, 4.038 Circulares, 4.076 Cartas Circulares e 788
    # Instruções Normativas BCB, cada número uma vez por tipo. Os Comunicados (44.003) ficam fora.
    Item("Infralegal — financeiro", "Banco Central e CMN: resoluções, circulares, cartas circulares e instruções normativas",
         "reguladores/bcb", 14878, 2, "Portal de normativos do Banco Central (API) e Diário Oficial da União"),
    Item("Infralegal — financeiro", "CVM: instruções e resoluções",
         "reguladores/cvm", 500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "SUSEP e CNSP: circulares e resoluções",
         "reguladores/susep", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "CADE: resoluções",
         "reguladores/cade", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "COAF: resoluções",
         "reguladores/coaf", 150, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "Conselho Federal de Contabilidade: resoluções",
         "reguladores/cfc", 1800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "INMETRO: resoluções e instruções",
         "reguladores/inmetro", 2000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "Ministério do Desenvolvimento, Indústria, Comércio e Serviços",
         "reguladores/mdic", 3000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — financeiro", "Ministério da Indústria, Comércio Exterior e Serviços (denominação histórica)",
         "reguladores/ministerio-da-industria-comercio-exterio", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — financeiro", "Ministério do Empreendedorismo e da Microempresa",
         "reguladores/empreendedorismo", 400, 2, "Diário Oficial da União (in.gov.br)"),

    # -------------------------------------------------------------- Infraestrutura e energia
    Item("Infralegal — infraestrutura e energia", "ANEEL: resoluções normativas e homologatórias",
         "reguladores/aneel", 2000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "ANP: resoluções",
         "reguladores/anp", 1000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "ANATEL: resoluções e atos",
         "reguladores/anatel", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "ANM: resoluções (mineração)",
         "reguladores/anm", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "Ministério de Minas e Energia, CNPE e CMSE",
         "reguladores/mme", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "Ministério das Comunicações",
         "reguladores/comunicacoes", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "Ministério das Cidades",
         "reguladores/cidades", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — infraestrutura e energia", "Ministério da Integração e do Desenvolvimento Regional",
         "reguladores/integracao", 800, 2, "Diário Oficial da União (in.gov.br)"),
    # Os universos históricos ainda não têm índice completo. Não preenchem
    # artificialmente as metas estimadas de ministérios atuais/sucessores.
    Item("Infralegal — infraestrutura e energia", "Ministério do Desenvolvimento Regional (denominação histórica)",
         "reguladores/ministerio-do-desenvolvimento-regional", None, 2, "Diário Oficial da União (órgão literal da publicação)"),

    # -------------------------------------------------------------------- Educação e cultura
    Item("Infralegal — educação e cultura", "Conselho Nacional de Educação: resoluções e pareceres",
         "reguladores/cne", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "Ministério da Educação: portarias",
         "reguladores/mec", 4000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "INEP: portarias e instruções normativas",
         "reguladores/inep", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "CAPES: instruções normativas e portarias",
         "reguladores/capes", 1000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "ANCINE: instruções normativas",
         "reguladores/ancine", 500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "IPHAN: portarias e instruções normativas",
         "reguladores/iphan", 400, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "Ministério da Cultura",
         "reguladores/cultura", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "Secretaria Especial da Cultura (denominação histórica)",
         "reguladores/secretaria-especial-da-cultura", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — educação e cultura", "Ministério do Esporte",
         "reguladores/esporte", 400, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "Ministério do Turismo",
         "reguladores/turismo", 600, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — educação e cultura", "Ministério da Ciência, Tecnologia e Inovação",
         "reguladores/mcti", 1500, 2, "Diário Oficial da União (in.gov.br)"),

    # -------------------------------------------------------------------- Justiça e controle
    Item("Infralegal — justiça e controle", "Ministério da Justiça e Segurança Pública",
         "reguladores/mj", 3000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério da Segurança Pública (denominação histórica)",
         "reguladores/ministerio-da-seguranca-publica", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — justiça e controle", "Ministério Extraordinário da Segurança Pública (denominação histórica)",
         "reguladores/ministerio-extraordinario-da-seguranca-p", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — justiça e controle", "Controladoria-Geral da União: instruções normativas e portarias",
         "reguladores/cgu", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Advocacia-Geral da União: atos normativos",
         "reguladores/agu", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério Público da União: resoluções e portarias",
         "reguladores/mpu", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "CNMP: resoluções e recomendações",
         "reguladores/cnmp", 400, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Defensoria Pública da União",
         "reguladores/dpu", 400, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Tribunal de Contas da União: instruções normativas e resoluções",
         "reguladores/tcu", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Conselhos federais de fiscalização profissional (CFM, COFEN, CONFEA/CREA e demais)",
         "reguladores/conselhos-profissionais", 7000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Atos em rubricas gerais do DOU (órgão discriminado nos metadados)",
         "reguladores/editais-e-avisos,reguladores/entidades-de-fiscalizacao-dos-profission,reguladores/atos-do-poder-executivo", None, 2,
         "Diário Oficial da União; rubrica e órgão preservados sem atribuir meta de outra série"),
    Item("Infralegal — justiça e controle", "Presidência da República: atos normativos",
         "reguladores/presidencia", 2000, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério da Gestão e da Inovação em Serviços Públicos",
         "reguladores/gestao", 2500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério do Planejamento e Orçamento",
         "reguladores/planejamento", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério da Defesa e comandos militares",
         "reguladores/defesa", 2500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Ministério das Relações Exteriores",
         "reguladores/mre", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Atos administrativos normativos do Poder Judiciário publicados no DOU",
         "reguladores/poder-judiciario", 1500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "Atos administrativos normativos do Poder Legislativo publicados no DOU",
         "reguladores/poder-legislativo", 600, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — justiça e controle", "BNDES e demais estatais com poder normativo",
         "reguladores/bndes", 400, 2, "Diário Oficial da União (in.gov.br)"),

    # ----------------------------------------------------- Direitos e desenvolvimento social
    Item("Infralegal — direitos e desenvolvimento social", "Ministério do Desenvolvimento e Assistência Social",
         "reguladores/mds", 2500, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério dos Direitos Humanos e da Cidadania",
         "reguladores/mdh", 800, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério das Mulheres",
         "reguladores/mulheres", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério da Mulher, da Família e dos Direitos Humanos (denominação histórica)",
         "reguladores/ministerio-da-mulher-da-familia-e-dos-di", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério da Cidadania (denominação histórica)",
         "reguladores/ministerio-da-cidadania", None, 2, "Diário Oficial da União (órgão literal da publicação)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério da Igualdade Racial",
         "reguladores/igualdade-racial", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério dos Povos Indígenas",
         "reguladores/mpi", 300, 2, "Diário Oficial da União (in.gov.br)"),
    Item("Infralegal — direitos e desenvolvimento social", "Ministério do Desenvolvimento Agrário e Agricultura Familiar",
         "reguladores/mda", 1200, 2, "Diário Oficial da União (in.gov.br)"),
    # ----------------------------------------------------------------- Jurisprudência vinculante
    Item("Jurisprudência vinculante", "Súmulas vinculantes do STF", "jurisprudencia/stf/sumulas-vinculantes", 62, 2,
         "CNJ — Pangea/BNP (precedentes do STF)"),
    Item("Jurisprudência vinculante", "Súmulas do STF", "jurisprudencia/stf/sumulas", 736, 2, "stf.jus.br"),
    Item("Jurisprudência vinculante", "Temas de repercussão geral", "jurisprudencia/stf/repercussao-geral", 1510, 2,
         "CNJ — Pangea/BNP (precedentes do STF)"),
    Item("Jurisprudência vinculante", "Controle concentrado com eficácia erga omnes (ADI, ADC, ADPF, ADO)",
         "jurisprudencia/stf/controle-concentrado", 8000, 2, "CNJ — Pangea/BNP (ações do STF com decisão cadastrada)"),
    Item("Jurisprudência vinculante", "Súmulas do STJ", "jurisprudencia/stj/sumulas", 676, 2,
         "stj.jus.br (caderno, até a 649) e CNJ — Pangea/BNP"),
    Item("Jurisprudência vinculante", "Temas de recursos repetitivos (STJ)", "jurisprudencia/stj/repetitivos", 1474, 2,
         "STJ — dados abertos, Temas.csv (números únicos)"),
    Item("Jurisprudência vinculante", "Temas de relevância da questão federal (STJ)", "jurisprudencia/stj/relevancia", 28, 2,
         "STJ — dados abertos, Temas.csv (números únicos)"),
    Item("Jurisprudência vinculante", "Assunção de competência e uniformização de interpretação de lei (STJ)",
         "jurisprudencia/stj/assuncao-de-competencia, jurisprudencia/stj/uniformizacao", 49, 2,
         "STJ — dados abertos, Temas.csv (números únicos)"),
    Item("Jurisprudência vinculante", "Súmulas, orientações jurisprudenciais e precedentes normativos do TST",
         "jurisprudencia/tst/sumulas, jurisprudencia/tst/orientacoes-jurisprudenciais, jurisprudencia/tst/precedentes-normativos", 1292, 2,
         "tst.jus.br (livro de setembro de 2025)"),
    Item("Jurisprudência vinculante", "Recursos repetitivos, IAC e IRDR do TST",
         "jurisprudencia/tst/repetitivos, jurisprudencia/tst/assuncao-de-competencia, jurisprudencia/tst/irdr", 327, 2,
         "CNJ — Pangea/BNP (precedentes do TST)"),
    Item("Jurisprudência vinculante", "Súmulas do TCU, TNU, STM e TSE", "jurisprudencia/outros-tribunais, jurisprudencia/tnu/sumulas", 700, 2,
         "tcu.gov.br, cjf.jus.br, stm.jus.br, tse.jus.br"),
    Item("Jurisprudência vinculante", "Regimentos internos dos tribunais superiores",
         "jurisprudencia/regimentos", 6, 2, "portais dos tribunais"),
    Item("Jurisprudência vinculante", "Temas de uniformização da TNU, incluindo cancelados",
         "jurisprudencia/tnu/uniformizacao", 394, 2, "CNJ — Pangea/BNP (precedentes da TNU)"),
    Item("Precedentes dos tribunais regionais e estaduais", "Súmulas do TRF4, incluindo canceladas", "jurisprudencia/trf4/sumulas", 136, 2,
         "https://www.trf4.jus.br/trf4/controlador.php?acao=sumulas_trf4"),
    Item("Precedentes dos tribunais regionais e estaduais", "IRDR, IAC e súmulas dos tribunais regionais federais",
         "jurisprudencia/trf*/irdr, jurisprudencia/trf*/assuncao-de-competencia, jurisprudencia/trf3/sumulas", 285, 2,
         "CNJ — Pangea/BNP (o que cada tribunal cadastra)"),
    Item("Precedentes dos tribunais regionais e estaduais", "IRDR, IAC, súmulas e orientações dos tribunais de justiça",
         "jurisprudencia/tj*", 1683, 2, "CNJ — Pangea/BNP (o que cada tribunal cadastra)"),
    Item("Precedentes dos tribunais regionais e estaduais", "IRDR, IAC, súmulas e orientações dos tribunais regionais do trabalho",
         "jurisprudencia/trt*", 930, 2, "CNJ — Pangea/BNP (o que cada tribunal cadastra)"),

    # ----------------------------------------------------------- Estadual: leis (já coletado)
    Item("Leis estaduais e distritais", "Constituições estaduais e Lei Orgânica do DF", "estaduais/*/constituicao, estaduais/*/lei-organica", 27,
         1, "Assembleias e Casas Civis"),
    Item("Leis estaduais e distritais", "Constituições estaduais históricas", "estaduais/*/constituicoes-historicas",
         40, 1, "Assembleias"),
    Item("Leis estaduais e distritais", "Emendas constitucionais estaduais", "estaduais/*/emendas-constitucionais",
         2200, 1, "Assembleias"),
    Item("Leis estaduais e distritais", "Leis ordinárias estaduais", "estaduais/*/leis-ordinarias", 330000, 1,
         "19 scripts, uma fonte por UF"),
    Item("Leis estaduais e distritais", "Leis complementares estaduais", "estaduais/*/leis-complementares", 14000, 1,
         "19 scripts, uma fonte por UF"),
    Item("Leis estaduais e distritais", "Decretos-leis e leis delegadas estaduais",
         "estaduais/*/decretos-lei, estaduais/*/leis-delegadas, estaduais/*/decretos-lei-complementares", 600, 1,
         "Assembleias"),
    Item("Leis estaduais e distritais", "Leis promulgadas, constitucionais e emendas à Lei Orgânica",
         "estaduais/*/leis-promulgadas, estaduais/*/leis-constitucionais, estaduais/*/emendas-lei-organica",
         600, 1, "Assembleias"),

    # --------------------------------------------- Estadual: decretos dos governadores, um item por UF
    # A meta de cada UF estima, pela numeração, quantos decretos numerados o governador já assinou: numa série contínua,
    # o último número; quando a numeração recomeça (a cada ano ou mandato), o último número de cada período, somados;
    # mais o último número de cada série encerrada, quando se sabe. Nas UFs com coleta, a numeração vem dos decretos do
    # acervo; nas outras, das fontes oficiais sondadas em 6/12/2026 (o último número foi conferido no diário ou na base;
    # os marcos antigos às vezes vêm de agregador). Uma série paralela de pessoal entra quando o número dela é conhecido.
    # Antes, uma só meta de 400.000 para as 27 UF: as 11 com coleta já passavam dela, e as outras 16 não apareciam.
    # 5.972 (2007-2010), ao menos 7.977 (2011-2014) e 2.716 (2015-2018), 11.873 (2019-2026) e 12.914 da série -P, de
    # pessoal, desde 2023
    Item("Decretos dos governadores", "Acre (AC)", "estaduais/AC/decretos", 41452, 2,
         "LEGIS, da Casa Civil (só os normativos, desde 2020), e Diário Oficial"),
    # série desde 2001 até 114.149 (3/12/2026) e a anterior até 38.306 (2000)
    Item("Decretos dos governadores", "Alagoas (AL)", "estaduais/AL/decretos", 152455, 2, "Diário Oficial"),
    # série contínua, até 56.487 (27/11/2026)
    Item("Decretos dos governadores", "Amazonas (AM)", "estaduais/AM/decretos", 56487, 2,
         "Diário Oficial (por matéria desde 2020) e SILT, da SEFAZ (tributários e concessivos)"),
    # a numeração recomeça a cada ano, com 4 mil a 10 mil decretos por ano desde 1991: ordem de grandeza
    Item("Decretos dos governadores", "Amapá (AP)", "estaduais/AP/decretos", 150000, 2, "Diário Oficial"),
    # série desde 1991 até 24.879, a de 1987 a 1991 até 4.409 e a encerrada em 1987 até 34.425
    Item("Decretos dos governadores", "Bahia (BA)", "estaduais/BA/decretos", 63713, 2, "Legisla Bahia, da Casa Civil"),
    # série contínua, até 37.635 (4/12/2026)
    Item("Decretos dos governadores", "Ceará (CE)", "estaduais/CE/decretos", 37635, 2, "Diário Oficial"),
    # série desde 1960, até 49.556
    Item("Decretos dos governadores", "Distrito Federal (DF)", "estaduais/DF/decretos", 49556, 2, "SINJ-DF"),
    # série -N até 4.566 (1999, pelas leis do acervo), -R desde 2000 até 6.518 e -S, de pessoal, que recomeça a cada
    # ano: 2.500 por ano de 2017, o ano mais antigo citado, a 2026
    Item("Decretos dos governadores", "Espírito Santo (ES)", "estaduais/ES/decretos", 36084, 2,
         "Diário Oficial (por matéria)"),
    # série desde 1974 até 11.002, as anuais de 1961 a 1973 (2.696 nos anos com decreto no acervo), a dos anos 1930 até
    # 5.557 e as anuais dos decretos orçamentários de 2004 a 2019 (6.838)
    Item("Decretos dos governadores", "Goiás (GO)", "estaduais/GO/decretos", 26093, 2, "Legisla Goiás, da Casa Civil"),
    # série contínua (3.905 em 1969), até 43.038 (4/12/2026)
    Item("Decretos dos governadores", "Maranhão (MA)", "estaduais/MA/decretos", 43038, 2,
         "Legisla, da Secretaria de Transparência, e Diário Oficial"),
    # DEC até 49.309, DNE (numeração especial, anual desde 2012) 11.062 e os 7.207 sem número que a ALMG lista
    Item("Decretos dos governadores", "Minas Gerais (MG)", "estaduais/MG/decretos, estaduais/MG/decretos-nao-numerados",
         67578, 2, "ALMG (dados abertos)"),
    # série desde 1979, até 16.806
    Item("Decretos dos governadores", "Mato Grosso do Sul (MS)", "estaduais/MS/decretos", 16806, 2,
         "Legislação da Governadoria"),
    # a numeração recomeça a cada mandato: 11 mil a 13 mil de 2007 a 2026 e uns 8 mil de 2003 a 2006; ordem de grandeza
    Item("Decretos dos governadores", "Mato Grosso (MT)", "estaduais/MT/decretos", 20000, 2,
         "IOMAT (módulo Legislação do Diário Oficial)"),
    # a numeração recomeça a cada mandato desde 1991: 3.178, 5.796 (1995-2002), 2.758, 2.715, 2.314 (2011-2018) e
    # 5.826 (2019-2026); antes, 7.120 (1979-1990) e 10.776 (até 1978)
    Item("Decretos dos governadores", "Pará (PA)", "estaduais/PA/decretos", 40483, 2, "Banco de Leis da ALEPA"),
    # série contínua, até 49.220 (3/12/2026)
    Item("Decretos dos governadores", "Paraíba (PB)", "estaduais/PB/decretos", 49220, 2,
         "DonaVera (desde 2023) e Diário Oficial"),
    # série contínua, até 61.462
    Item("Decretos dos governadores", "Pernambuco (PE)", "estaduais/PE/decretos", 61462, 2, "Alepe Legis"),
    # série contínua, até 24.870 (4/12/2026)
    Item("Decretos dos governadores", "Piauí (PI)", "estaduais/PI/decretos", 24870, 2, "Diário Oficial"),
    # a numeração recomeça a cada mandato desde 1987: 7.759, 4.542, 5.112, 6.807, 7.719, 9.203, 12.926, 12.184, 12.906
    # e 15.767
    Item("Decretos dos governadores", "Paraná (PR)", "estaduais/PR/decretos", 94925, 2,
         "Sistema Estadual de Legislação, da Casa Civil"),
    # série contínua desde 1975, até 50.564
    Item("Decretos dos governadores", "Rio de Janeiro (RJ)", "estaduais/RJ/decretos", 50564, 2,
         "ALERJ (1994 a 2009) e Diário Oficial (desde 2010)"),
    # série contínua, até 36.087 (3/12/2026)
    Item("Decretos dos governadores", "Rio Grande do Norte (RN)", "estaduais/RN/decretos", 36087, 2, "Diário Oficial"),
    # série contínua desde 1981, até 32.330
    Item("Decretos dos governadores", "Rondônia (RO)", "estaduais/RO/decretos", 32330, 2, "Consulegis, da Casa Civil"),
    # série -E, contínua desde os anos 1990, até 42.004; a -P, de pessoal, fica fora até ser contada
    Item("Decretos dos governadores", "Roraima (RR)", "estaduais/RR/decretos", 42004, 2, "Diário Oficial"),
    # série desde 1940 até 59.102 e a anterior até 7.858
    Item("Decretos dos governadores", "Rio Grande do Sul (RS)", "estaduais/RS/decretos", 66960, 2, "LEGIS da Assembleia"),
    # a numeração recomeça a cada mandato desde 1975: 31.773, 7.976, 5.117, 3.684, 6.241, 5.032, 3.774, 2.525, 1.875,
    # 2.400 e 1.745; antes de 1975, 22.755, estimativa grosseira pelos poucos decretos que a base tem
    Item("Decretos dos governadores", "Santa Catarina (SC)", "estaduais/SC/decretos", 94897, 2,
         "Legislação SC, da ALESC"),
    # série antiga até 41.078 (2021), menos os 9 mil números saltados em 2018, e a nova, desde 2022, até 1.622; o
    # LegisOn conta 29.519
    Item("Decretos dos governadores", "Sergipe (SE)", "estaduais/SE/decretos", 33700, 2, "LegisOn, da PGE"),
    # a série encerrada em 1972, até 52.969, e a desde 1973, até 70.950
    Item("Decretos dos governadores", "São Paulo (SP)", "estaduais/SP/decretos", 123919, 2, "ALESP (dados abertos)"),
    # série contínua desde 1989, até 7.270
    Item("Decretos dos governadores", "Tocantins (TO)", "estaduais/TO/decretos", 7270, 2, "Diário Oficial"),

    # ----------------------------------------------------------- Estadual: infralegal (lacuna)
    Item("Infralegal estadual", "Regulamentos do ICMS (RICMS das 27 UF)", "estaduais/*/regulamentos", 27, 2,
         "Secretarias de Fazenda"),
    Item("Infralegal estadual", "Instruções normativas e portarias das SEFAZ", "estaduais/*/instrucoes-normativas",
         50000, 2, "Secretarias de Fazenda"),
    Item("Infralegal estadual", "Resoluções e decisões normativas dos TCE", "estaduais/*/resolucoes-tce", 10000, 2,
         "Tribunais de Contas estaduais"),
    Item("Infralegal estadual", "Resoluções e provimentos dos TJ e das Corregedorias",
         "estaduais/*/resolucoes-tj", 8000, 2, "Tribunais de Justiça"),
    Item("Infralegal estadual", "Regimentos internos das Assembleias", "estaduais/*/regimentos", 27, 2,
         "Assembleias"),
    Item("Infralegal estadual", "Decretos legislativos estaduais", "estaduais/*/decretos-legislativos", 20000, 2,
         "Assembleias (SAPL e sistemas próprios)"),
    Item("Infralegal estadual", "Resoluções das Assembleias", "estaduais/*/resolucoes", 25000, 2,
         "Assembleias (SAPL e sistemas próprios)"),
    Item("Infralegal estadual", "Portarias das administrações estaduais e distrital",
         "estaduais/*/portarias", 60000, 2, "SINJ-DF, Legisla Goiás e sistemas equivalentes"),
    Item("Infralegal estadual", "Deliberações, súmulas administrativas, provimentos e pareceres normativos",
         "estaduais/*/deliberacoes, estaduais/*/sumulas, estaduais/*/provimentos,"
         " estaduais/*/pareceres-normativos", 4000, 2,
         "SINJ-DF, Legisla Goiás e sistemas equivalentes"),

    # --------------------------------------------------------------------------- Municipal
    Item("Legislação municipal", "Leis orgânicas municipais e suas emendas",
         "municipais/*/*/lei-organica, municipais/*/*/emendas-lei-organica", 5571, 3,
         "diários das associações estaduais de municípios"),
    Item("Legislação municipal", "Planos diretores", "municipais/*/*/plano-diretor", 5571, 3, "portais municipais"),
    Item("Legislação municipal", "Códigos tributários municipais", "municipais/*/*/codigo-tributario", 5571, 3,
         "portais municipais"),
    Item("Legislação municipal", "Códigos de obras, posturas e zoneamento", "municipais/*/*/codigos", 16000, 3,
         "portais municipais"),
    Item("Legislação municipal", "Leis ordinárias e complementares municipais (27 capitais primeiro)",
         "municipais/*/*/leis-ordinarias, municipais/*/*/leis-complementares", 8300000, 3,
         "Câmaras municipais"),
    Item("Legislação municipal", "Decretos legislativos municipais", "municipais/*/*/decretos-legislativos", None, 3,
         "SAPL/Interlegis; universo nacional ainda desconhecido"),
    Item("Legislação municipal", "Resoluções municipais", "municipais/*/*/resolucoes", None, 3,
         "SAPL/Interlegis; universo nacional ainda desconhecido"),
    Item("Legislação municipal", "Decretos municipais", "municipais/*/*/decretos", 2000000, 3,
         "prefeituras e diários oficiais"),
]


def por_setor():
    """Agrupa o plano por setor, preservando a ordem em que os setores aparecem."""
    setores = collections.OrderedDict()
    for item in PLANO:
        setores.setdefault(item.setor, []).append(item)
    return setores
