"""As palavras com hífen do acervo que não têm forma corrente sem ele: é o que separa "pós-graduação" de "publi-cação"
quando a palavra quebra no fim da linha. Tiradas da contagem de palavras dos atos publicados."""
COMPOSTAS = frozenset("""
abaixo-assinados abatendo-se aben-athar abi-ackel abonando-se abonar-se abono-família abre-se abrindo-se abrir-se abstendo-se abster-se accrescente-se
accrescentem-se aceitando-os aceitando-se aceitá-la acha-se acham-se achando-se achar-se acharem-se acompanhando-os acompanhá-la acompanhá-lo
acompanhá-los acordo-quadro acrescendo-se acrescenta-lhe acrescenta-se acrescentando-lhe acrescentando-se acrescente-se acrescentem-se acrescer-se
ad-dgs ad-diper ad-hoc ad-referendum ad-valorem adaptando-as adaptando-os adaptando-se adaptar-se adaptá-la adaptá-las adaptá-lo adaptá-los
adequando-as adequando-os adequando-se adequar-se adequá-la adequá-las adequá-lo adequá-los adicionando-se adicione-se administrativo-disciplinar
administrativo-disciplinares administrativo-financeira administrativo-financeiro administrativo-fiscais administrativo-fiscal
administrativo-operacionais administrativo-tributário administrativo-tributários administração-geral admite-se admitindo-se admitir-se adota-se
adotam-se adotando-se adotar-se adquiri-lo adquirir-lhe advocacia-geral advogado-geral afastando-se afastar-se afro-brasileira afro-brasileiras
afro-brasileiro afro-brasileiros agrupar-se agrária-incra ajustando-os ajustando-se ajustar-se ajustá-las ajustá-lo ajustá-los al-das aliená-las
aliená-los alinhar-se alistar-se almirante-de altera-se alterando-se altere-se alterá-las alterá-lo alterá-los alto-falante alto-falantes alto-relevo
aluno-oficial aluno-soldado alunos-oficiais am-se amarelo-ouro amontada-ce ampliando-se ampliá-las amplo-ipca analisando-os anexando-se ano-base
ano-calendário anos-calendário anotando-se anotar-se anote-se antecipando-se antecipar-se anti-horário anulando-se anular-se anulá-la anápolis-go
aplica-se aplicam-se aplicando-se aplicar-lhes aplicar-se aplicá-la aplicá-las apoiando-se aposentar-se applica-se applicam-se applicando-se
applicar-se approximar-se apreciá-la apreciá-lo aprendizes-marinheiros apresenta-se apresentam-se apresentando-as apresentando-os apresentando-se
apresentar-lhe apresentar-se apresentarem-se apresentá-la apresentá-las apresentá-lo apresentá-los apropriar-se aproveitando-se aproveitar-se
aprová-los aproximar-se apurando-se apurar-se ar-condicionado aracaju-se araçáju-se armazém-geral arquivando-se arquive-se arquivem-se arrecadar-se
arredondando-se arsae-mg articulando-se articular-se artístico-culturais artístico-cultural assegura-se assegurando-lhe assegurando-lhes
assegurando-se assegurar-lhe assegurar-lhes assegurar-se assembléia-geral assembléias-gerais assessor-chefe assessor-geral assessorá-lo assignal-os
assinar-se assisti-lo assisti-los associar-se atendendo-se atender-se atendê-la atendê-las atentando-se ater-se atinge-se atividade-fim
atividade-legislativa atividade-meio atividades-fim atividades-fins atividades-meio ato-normativo atrasar-se atribuem-se atribuindo-lhe
atribuindo-lhes atribuindo-se atribuir-lhe atribuir-se atribuição-semderivações attendendo-se atualizando-os atualizando-se atualizá-lo atualizá-los
auditor-chefe auditor-fiscal auditor-geral auditores-fiscais auditoria-fiscal auditoria-geral ausentar-se ausentarem-se auto-caminhões auto-escola
auto-estrada auto-estradas auto-falantes auto-organização auto-suficiência auto-sustentação auto-ônibus autoriza-se autorizando-se autorizá-las
auxiliando-os auxilio-funeral auxiliá-lo auxiliá-los auxílio-alimentação auxílio-creche auxílio-doença auxílio-educação auxílio-fardamento
auxílio-funeral auxílio-invalidez auxílio-moradia auxílio-natalidade auxílio-reclusão auxílio-saúde auxílio-transporte avisando-se aw-import
baquirivu-guaçu barriga-verde baseando-se basear-se baseia-se batata-doce batata-semente bc-tr beija-flor belém-brasília bem-estar beneficiar-se
benefício-alimentação bi-pgdf bibliotecário-auxiliar bicho-da biritiba-mirim boa-fé body-law bolsa-atleta bolsa-auxílio bolsa-escola bolsa-estágio bolsas-auxílio
bombeiro-militar bombeiros-militares border-bottom border-collapse border-left border-right border-top bota-fora branco-acre brasil-bolívia
brasil-estados brasileiro-boliviana brasília-df buco-maxilo buritis-mg buscando-se bx-sk cabe-lhe cabendo-lhe cabendo-lhes caber-lhe cacs-fundeb
cad-icms cadastrar-se calcula-se calculando-se calcular-se call-center camada-textual caminhão-trator caminhões-tratores campinas-sp campinas-unicamp
campo-largo cana-de cancelando-se candidatar-se canedo-go capacitando-os capacitá-los capital-acções capital-sp capitães-de capitães-tenentes
capitão-de capitão-tenente caracteriza-se caracterizam-se caracterizando-se caracterizar-se carga-horária carro-forte carros-pipas carta-consulta
carta-contrato carta-convite carta-patente cartas-consulta cartão-resposta casa-sp castanha-do causa-mortis cc-atl cce-dd cce-ddg cd-rom cd-sp
cdas-unitários cdca-df cdi-mg ceará-mirim cedê-la cedê-lo cehab-rj celebrar-se centro-oeste centro-sul certificando-se certificar-se chamar-se
chancellaria-mór chefe-adjunto chega-se chegando-se chegou-se cidadania-seju cientificando-se científico-tecnológica científico-tecnológico cingir-se
circunscreve-se cirurgião-dentista cirurgiões-dentistas civil-cc civil-no classe-ref classe-referência classifica-se classificam-se classificando-os
classificando-se classificar-se clientes-cidadãos cnae-fiscal co-participação co-proprietários co-responsabilidade co-responsáveis co-responsável
cobra-se cobrando-se cobrar-se cofins-importação cohab-campinas cohab-mg colhendo-se collocar-se colocando-as colocá-las colocá-lo colocá-los
comandante-geral comandantes-gerais comando-geral comemora-se comparando-as comparando-os comparando-se compatibilizando-as compatibilizando-os
compatibilizar-se compatibilizá-la compatibilizá-los compensando-se compete-lhe compete-lhes competindo-lhe competindo-lhes completar-se completá-lo
compondo-se compor-se comportar-se compreende-se compreendem-se compreendendo-se comprehende-se comprehendem-se compromete-se comprometem-se
comprometendo-se comprometer-se compromettendo-se comprovando-se computando-se computar-se compôr-se compõe-se compõem-se comunicando-se comunicar-lhe
comunicar-se comunicação-icms comunicá-la comunique-se concede-se concedendo-lhe concedendo-se conceder-lhe conceder-lhes conceder-se concedê-la
concentrar-se conclui-se concluindo-se concluir-se condiciona-se condicionam-se condicionando-se condicionar-se conduzi-los conduzindo-os conen-df
conferindo-lhe conferindo-lhes conferir-lhe conferir-se configura-se confirma-se conformando-se conformar-se confronta-se confrontando-as
confrontando-se conhecer-se consea-mg conserval-os conservando-se conservar-se conservá-la conservá-lo conservá-los considera-se consideram-se
considerando-se considerar-se considerou-se considerá-la considerá-lo considerá-los consignando-se consolidando-as consolidar-se consorciar-se
constata-se constatando-se constituem-se constitui-se constituindo-se constituir-se constituirem-se consubstancia-se consulado-geral consultar-se
consultor-chefe consultor-geral consultoria-geral conta-corrente conta-se contabilidade-geral contabilizando-se contador-chefe contador-geral
contadoria-geral contam-se contando-se contar-se contas-correntes contra-almirante contra-fé contra-indicações contra-informação contra-informações
contra-razões contra-referência contribuinte-substituto controlador-geral controladora-geral controladoria-geral contábil-financeira
contábil-financeiro contínuo-servente convalidando-se convenção-quadro convertendo-se converter-se convidando-os convocando-se convocar-se
coordenador-adjunto coordenador-geral coordenadores-gerais coordenadoria-geral coordenação-geral copasa-mg corneta-mór corregedor-geral
corregedoria-geral corresponder-se corrigi-las corrigindo-se corta-circuitos corumbá-ms cota-parte cotas-partes couve-flor cravou-se credenciar-se
creditando-se creditar-se creto-lei cria-se criar-se crédito-reserva crônico-degenerativas cuida-se cumberlandamt-bold cumpra-se cumpre-lhe cumpre-me
cumpre-se cumpri-las cumprindo-lhe cumprindo-lhes cumprindo-se cumprir-se cumular-se curitiba-pr custeá-la custo-benefício cutrim-secretário
câmaras-de cão-guia cívico-militares dad-unitário dai-nm dai-ns dai-unitário dando-lhe dando-lhes dando-se dar-lhe dar-lhes dar-se data-base
data-limite datilografou-se datilógrafo-mecanógrafo de-obra decidindo-se declara-se declarando-se declarar-se declará-lo decreto-federal
decreto-financeiro decreto-iei decreto-ipam decreto-legislativo decreto-lei decreto-lel decreto-no decreto-numerado decreto-sempog decretos-lei
decretos-leis decréto-lêi dedicar-se deduzindo-se deduzir-se defender-se defendê-lo defensor-geral deferindo-lhes define-se definem-se definindo-lhes
definir-se deflete-se del-rei delegacia-geral delegado-chefe delegado-geral deliberar-se delimita-se demittil-os demonstrando-se denomina-se
denominam-se denominar-se denunciá-lo deparando-se depositá-lo der-df der-mg der-pe der-rj der-se desconsiderando-se descontando-se descontar-se
descrevendo-se desdobra-se desdobrando-se desdobrar-se desenvolve-se desenvolvendo-se desenvolver-se designando-se designar-lhes designar-se
desincompatibilizar-se desincumbir-se deslocar-se desobrigar-se desprezando-se destaca-se destacam-se destacando-se destina-se destinam-se
destinando-se destinar-se destinarem-se destituí-la determina-se determinando-se determinar-se detran-df detran-go detran-mg detran-ms detran-pe
detran-pr detran-rj detran-se deu-se deve-se devem-se devendo-se dever-se devolvendo-lhe devolvendo-se devolvê-la devolvê-las devolvê-lo devolvê-los
di-amônio diario-oficial didático-científica didático-escolar didático-pedagógica didático-pedagógicas didático-pedagógico didático-pedagógicos
difere-se diga-se dioly-raw diper-sefaz director-geral director-gerente director-presidente director-secretario director-thesoureiro diretor-adjunto
diretor-administrativo diretor-chefe diretor-executivo diretor-geral diretor-presidente diretor-substituto diretor-superintendente diretora-geral
diretora-presidente diretores-adjuntos diretores-gerais diretores-presidentes diretoria-executiva diretoria-geral direção-executiva direção-geral
dirigindo-se dirigir-me dirigir-se dirleg-al dispensa-se dispensando-se dispensá-la disponibilizando-os disponibilizá-lo disponibilizá-los
disque-denúncia dissolvendo-se dissolver-se distinguindo-se distribuem-se distribui-se distribuindo-os distribuindo-se distribuir-se distribuí-los
distrito-sede divide-se dividem-se dividindo-se dividir-se divulgá-los diz-se diárias-civil diárias-militar diárias-pessoal do-alen do-governador
dobrando-se doe-tcdf doeal-mt dotando-os dourados-ms doá-lo dpl-ano drive-in drive-thru dá-lhe dá-se décimo-terceiro dê-se ecf-if ecf-mr ecf-pdv
ecológico-econômico econômica-financeira econômico-financeira econômico-financeiras econômico-financeiro econômico-financeiros econômico-fiscais
econômico-fiscal econômico-sociais econômico-social edifício-sede edifícios-garagem educação-seed efetivando-se efetivar-se efetua-se efetuando-se
efetuar-se efetuá-lo effectuar-se ege-secretaria egm-sefaz egm-smfa eia-rima elaborando-se elegendo-se eletropaulo-eletricidade eleva-se elevando-se
elevar-se eliminando-se elétrica-daee emater-df emater-mg emater-rio embaraçar-lhes embu-guaçu emitindo-se emitir-se empenhar-se empossar-se
empregando-se empregar-se encaminha-las encaminha-lo encaminhado-os encaminhando-as encaminhando-lhe encaminhando-os encaminhando-se encaminhe-se
encaminhá-la encaminhá-las encaminhá-lo encaminhá-los encarregando-se encarregar-se encerra-se encerram-se encerrando-se encerrar-se encontra-se
encontram-se encontrando-se encontrar-se encontre-se encontrem-se engajar-se engenheiro-agrônomo engenheiro-chefe engenheiro-fiscal
engenheiros-agrônomos enquadra-se enquadram-se enquadrando-se enquadrar-se ensinando-lhes ensino-aprendizagem entenda-se entende-se entendem-se
entendendo-se entender-se entre-rios entregal-as entregal-os entregando-as entregando-lhe entregando-os entregando-se entregá-la entregá-lo
entregá-los entrosar-se enviando-os enviá-lo enviá-los equipara-se equiparam-se equiparando-se equiparar-se equivalem-se erva-cidreira erva-de
erva-doce erva-mate escala-padrão escola-comunidade escola-fundescola escolar-transferência escoltá-los escrevendo-se escrevente-dactilógrafo
escrevente-datilógrafo escriturá-lo escriturário-assistente escriturário-datilógrafo escusar-se esforçar-se esgotar-se especificando-se espera-se
espirito-santo espírito-santense esquivar-se estabelece-se estabelecem-se estabelecendo-se estabelecer-se estabelecerem-se estado-chefe estado-cre
estado-maior estado-membro estado-menor estado-pge estado-recursos estados-maiores estados-membros estende-se estendem-se estendendo-se estender-se
estima-se estipulando-se estrutura-se evidenciando-se evitando-se evitar-se evitá-las evitá-lo evitá-los ex-alunos ex-autarquia ex-collector
ex-colônia ex-combatente ex-combatentes ex-companheiro ex-cônjuge ex-deputado ex-deputados ex-diretor ex-empregados ex-funcionário ex-governador
ex-governadores ex-integrantes ex-membros ex-ministro ex-ocupante ex-officio ex-offício ex-oficio ex-ofício ex-prefeito ex-presidente ex-presidentes
ex-servidor ex-servidores ex-soldado ex-território ex-territórios ex-titulares ex-vereador ex-vi excepciona-se exceptua-se exceptuam-se exceptuando-se
excetua-se excetuam-se excetuando-se excluem-se exclui-se excluindo-se excluir-se executando-as executando-se executar-se executivo-pmepf
executivo-qppe executá-la executá-las executá-lo executá-los exercer-se exercê-la exercê-las exercê-lo exercê-los exibi-los exige-se exigi-lo
exigindo-se exigir-se eximir-se expedindo-se expedir-se expeça-se expeçam-se expirar-se explorá-lo expressar-se extende-se extingue-se extinguem-se
extinguindo-se extinguir-se extra-escolar extraindo-se extranumerario-mensalista extranumerário-diarista extranumerário-mensalista
extranumerário-mensalistas extranumerários-mensalistas extranumérario-mensalista exu-pe fac-simile fac-símile facilitando-lhe facilitando-lhes
facilitar-lhe faculta-se facultando-lhe facultando-se facultar-se far-se farmacêutico-bioquímico faz-se faze-lo fazel-as fazel-os fazenda-encargos
fazendo-as fazendo-os fazendo-se fazer-lhe fazer-lhes fazer-se fazê-la fazê-las fazê-lo fazê-los fechal-as fechal-os fechando-se fepasa-ferrovia
ferro-velho ferry-boats fes-pe fesp-rj fg-pj fgd-unitário fica-lhe ficando-lhe ficando-lhes ficha-registro filho-ba filiar-se financeiro-fiscais
financeiro-orçamentária findar-se fio-máquina firmou-se fiscais-faturas fiscal-fatura fiscalizar-lhes fita-detalhe fixando-lhe fixando-lhes fixando-se
fixar-lhe fixar-lhes fixar-se fixas-pessoal fixá-lo font-family font-size font-weight fora-de formosa-go fornecendo-lhe fornecendo-lhes fornecendo-se
fornecer-lhe fornecer-lhes fornecê-las fornecê-los força-tarefa fppc-bh front-end fs-da funcional-programática fundamenta-se fundamentar-se fundar-se
fundesp-pj fundopem-rs função-atividade funções-atividade funções-atividades furtar-se fá-lo férias-prêmio físico-financeira físico-financeiro
físico-financeiros físico-química físico-químicas físico-químico físico-químicos físico-territoriais físico-territorial garantindo-lhe garantindo-lhes
garantindo-se garantir-lhe garantir-lhes general-de geo-econômicas geometria-colunas gep-das gerais-vigilância geral-sepl geral-substituto
gerente-geral gerência-geral gia-st goianésia-go goiás-go goiânia-go governadoria-cc gozá-las gr-pr grande-mg grande-ms grupo-atividades grupo-das
grupo-defesa grupo-direção grupo-outras grupo-serviços grupo-tributação grã-bretanha grã-cruz grão-mestre gs-cat gte-unitário gted-unitário
guajará-mirim guarda-fios guarda-livros guarda-marinha guarda-mor guarda-pó guarda-sol guarda-vidas guarda-volumes guardando-se guardar-se guedes-mato
guias-intérpretes habeas-corpus habilitando-os habilitar-se habite-se havendo-se higiênico-sanitária higiênico-sanitárias histórico-culturais
histórico-cultural hora-atividade hora-aula horas-atividade horas-aula horas-aulas horas-extras html-nativo hídricos-sema ia-iid iapar-emater ib-iie
ibero-americana ic-iif icms-ipi icms-st icp-brasil idade-limite idades-limite ideflor-bio identificando-se identificar-se identificá-las igarapé-açu
igp-di imitir-se imitirem-se impondo-se impor-lhe impugná-la impõe-me impõe-se incentivo-redução incentivá-las inclua-se incluam-se inclue-se
incluem-se inclui-se incluindo-se incluir-se incluí-lo incluí-los incorpora-se incorporam-se incorporando-os incorporando-se incorporar-se
incorporá-los incumbe-lhe incumbe-se incumbem-se incumbindo-lhe incumbindo-se incumbir-se indicando-lhe indicando-lhes indicando-se infanto-juvenil
infere-se informando-se informar-se informá-lo informá-los inicia-se iniciam-se iniciando-se iniciar-se iniciá-las inscrevendo-os inscrevendo-se
inscrever-se insere-se inspetor-chefe inspetor-geral inspetoria-geral instalar-se instaurar-se institui-se instituto-geral instruí-los integra-se
integram-se integrando-os integrando-se integrar-se integrá-la integrá-las integrá-lo integrá-los inteirar-se inter-hospitalar inter-regionais
inter-regional inter-relacionamento inter-relação inter-relações inter-vivos interessar-se intermat-pro interrompe-se interrompendo-se
intra-orçamentário intra-regionais investir-se ipem-pe ipem-rj iprev-df ir-fonte irh-pe itumbiara-go iva-st ji-paraná jiu-jitsu jucis-df julgar-se
julgá-lo juntando-se juntar-se jurídico-administrativa jurídico-administrativas jurídico-administrativo jurídico-legislativa jurídico-social
jurídico-tributária jurídico-tributário justifica-se justificando-se justificar-se justificá-la juventude-secj know-how lançando-se lançar-se
latino-americana latino-americano latino-americanos lava-jato lavrando-se lavrar-se lavrou-se lazer-fundo ld-no legis-ac legislativa-pl
legislativo-cmc lei-cmc lei-delegada lei-df lei-no lei-organica leia-se leitos-dia leste-oeste levando-os levando-se levantar-se levar-se levá-la
levá-las lhe-ão licenciar-se licença-maternidade licença-paternidade licença-prêmio licenças-prêmio limita-se limitam-se limitando-se limitar-se
line-height linha-tronco livro-caixa localiza-se localizam-se localizar-se lt-ad lt-art lt-dai lt-das lt-nm lt-ns lt-sa lt-tp ltda-me luso-brasileira
luís-ma lápis-tinta macapá-ap macro-objetivos madeira-mamoré maior-detalhe major-brigadeiro manifestando-se manifestar-se manifestou-se mantendo-as
mantendo-os mantendo-se manter-se mantém-se mantê-la mantê-las mantê-lo mantê-los mantêm-se marcando-lhes marcar-lhes marcar-se margin-bottom
margin-left margin-right margin-top materias-primas materno-infantil mato-grossense mato-grossenses matricular-se matéria-prima matérias-primas
maus-tratos mde-rp mede-se medico-legal medindo-se mediu-se meia-entrada meia-noite meio-ambiente meio-dia meio-fio meio-mastro meios-fios
mencionando-se mencioná-los menor-febem mercedes-benz mercosul-seim metrô-df minas-mg mineira-colonização ministro-chefe minuta-padrão minutas-padrão
modifical-os modificando-se modificá-lo modifique-se mogi-guaçu mogi-mirim mogy-mirim moji-guaçu moji-mirim mono-amônio monta-cargas monte-mór
mostrando-se mostrar-se multiplicando-se município-sede municípios-sede murad-governadora má-fé máquinas-ferramentas mão-de médico-ambulatorial
médico-chefe médico-cirúrgica médico-cirúrgico médico-hospitalar médico-hospitalares médico-legais médico-legal médico-legista médico-odontológica
médico-odontológico médico-odontológicos médico-periciais médico-pericial médico-sanitária médico-sociais médico-social médico-veterinária
médico-veterinário médicos-veterinários mês-calendário natureza-pl nbm-sh negar-se neo-latinas nipo-brasileira nominativa-transferível norma-pe
norma-pl norte-americana norte-americano norte-americanos norte-rio norte-riograndense norte-sul notificando-se nu-proprietário numerando-se
não-apresentação não-atendimento não-comparecimento não-contribuinte não-cumprimento não-cumulativo não-exclusivas não-ferrosos não-financeiras
não-financeiros não-fiscais não-fiscal não-formais não-formal não-fruição não-governamentais não-governamental não-incidência não-inscrito
não-lucrativa não-manutenção não-metálicos não-observância não-pagamento não-prestação não-profissional não-reembolsável não-remunerada não-renováveis
não-residencial não-sujeição não-tarifárias não-tributadas não-tributária não-tributários não-universitárias número-base obedecendo-se obedecer-se
obriga-se obrigam-se obrigando-se obrigar-se observa-se observando-se observar-se obtendo-se obter-se obtém-se obtê-la occupar-se ocupando-se
ocupar-se odonto-legal oeste-leste oferecendo-lhes official-maior oficiais-generais oficiais-superiores oficial-general oficial-superior omitir-se
onerosa-fmhis opera-se operac-feasp operando-se operar-se opor-se ordinária-cmc ordinária-gpref ordinária-mun ordinária-pmepf ordinária-pref
organiza-se organizando-os organizar-se organizarem-se orgânico-administrativa orienta-se orientando-as orientando-os orientando-se orientar-lhes
orientar-se orientá-la orientá-las orientá-lo orientá-los originam-se orçamento-geral orçamento-programa orçamentária-financeira
orçamentário-financeira orçamentário-financeiro oto-rino outorgando-se ouvidor-geral ouvidora-geral ouvidoria-geral ouvindo-se pad-df pagando-lhes
pagando-se pagar-se pague-se pagá-la pagá-las palavras-chaves pan-americano pan-americanos papel-moeda para-choque para-hospitalares para-raios
paraná-isep paraná-santa pariquera-açu parte-se partindo-se pasep-importação passa-quatro passa-se passando-se passar-se paulista-pe paulo-paraná
paulo-rio paulo-sabesp paulo-sp paulo-usp pautando-se pautar-se pays-bas países-membros peixe-boi percorre-se perfazendo-se permite-se permitindo-lhes
permitindo-se permitir-se período-base períodos-base pesagro-rio pesquisar-legislacao pessoa-pb pick-ups pis-pasep pj-dai pj-das pl-tp planejamento-em
pode-se podendo-se poder-se policiais-militares policial-militar poluidor-pagador político-administrativa político-administrativas
político-administrativo político-institucional político-parlamentar político-parlamentares político-partidária político-partidárias
político-partidário político-pedagógico político-pedagógicos político-social pondo-os porta-chapéus porta-documentos porta-malas porta-voz portal-adm
portal-api portal-legislativo portar-se portaria-casa portaria-conjunta portaria-gabinete porto-feliz português-francês português-inglês porã-ms
posicionar-se possibilitar-lhe post-mix post-mortem postal-telegráfica povoação-sede praticá-lo praticá-los pre-escolar preenchendo-se preenchê-la
prefeitura-bairro prefeituras-bairro preferindo-se preferir-se preformatada-pdf preparar-se prepará-lo prepará-los preservando-se preservar-lhes
preservá-lo preservá-los presidi-las prestando-lhe prestando-lhes prestar-lhe prestar-lhes prestar-se prestá-la prestá-las presume-se presumem-se
presumindo-se presumir-se pretende-se preto-usp prevalecer-se prevendo-se previdência-spprev prevê-se primeira-secretaria primeiro-sargento
primeiro-secretário primeiro-tenente primeiros-sargentos primeiros-tenentes priorizando-se privativa-policial pro-labore pro-rata procede-se
procedendo-se proceder-se procedeu-se procedência-dep processando-se processar-se processo-crime procurador-chefe procurador-corregedor
procurador-geral procuradora-geral procuradores-chefes procuradoria-geral procurando-se procurar-se prodetur-pe projeto-atividade projeto-padrão
prolongando-se prolongar-se promovendo-lhes promovendo-se promover-lhe promover-se promovê-la promovê-los pronto-socorro pronunciando-se pronunciar-se
proporcionando-lhe proporcionando-lhes proporcionar-lhes propõe-se prorogal-os prorrogando-se prorrogar-se prosseguindo-se prosseguir-se proto-alepi
provar-se provendo-os provendo-se provincia-estevam provê-la provê-los prático-orais pré-admissionais pré-conferências pré-determinados pré-escola
pré-escolar pré-escolas pré-estabelecida pré-estabelecidas pré-estabelecido pré-estabelecidos pré-executividade pré-existente pré-existentes
pré-fabricadas pré-fixados pré-formatado pré-hospitalar pré-hospitalares pré-medidos pré-mix pré-moldados pré-natal pré-normal pré-operacionais
pré-pagos pré-parto pré-primária pré-primário pré-produção pré-qualificados pré-qualificação pré-requisito pré-requisitos pré-seleção pró-brumadinho
pró-cultura pró-desenvolvimento pró-df pró-emprego pró-gestão pró-guaíba pró-inovação pró-jurídico pró-labore pró-luz pró-melhoramento pró-reitor
pró-reitores pró-reitoria pró-saneamento pró-sangue pró-segurança própria-ct psico-social pt-br publica-fórma publica-se publicacoes-dom publicando-as
publicando-se publicar-se publicá-la publicá-lo publique-se publiquem-se puro-sangue pára-brisa pára-brisas pára-quedas pára-raios pé-direito
pós-consumo pós-doutorado pós-graduado pós-graduados pós-graduação pós-larva pós-operatório pós-parto pública-geral pública-sesp públicas-dvop
públicas-seop público-alvo público-geral público-pasep público-privada público-privadas qe-pp qg-pp qj-pp qr-code qsa-pp qsa-ps qse-pp qse-ps
qsspas-pp qsspas-ps quadro-geral quadro-resumo qualificar-se quarta-feira quartas-feiras quartel-mestre quebra-mares queixa-crime questionar-lhe
questionar-lhes quimico-farmaceutica quinta-feira quintas-feiras quota-parte quotas-partes químico-farmacêutica ra-ix ra-viii ra-xii ra-xvi raiz-forte
re-ratificação re-refinador realiza-se realizam-se realizando-se realizar-se realizarem-se realizou-se realizá-la realizá-las realizá-lo realizá-los
recebel-as recebê-la recebê-las recebê-lo recebê-los recife-pe recolhendo-as recolhendo-se recolher-se recolhê-la recolhê-lo recomenda-se
recorrendo-se recorrer-se recusando-se recusar-se recém-criado recém-nascido recém-nascidos recém-nomeado reduzindo-se refere-se referem-se
referindo-se referir-se referência-base refiram-se rege-se regem-se regendo-se reger-se registra-se registrando-se registrar-se registre-se
registrá-la registrá-lo registrá-los registá-la regula-se regulam-se regulando-se regular-se reiniciando-se reintegrar-se reiterar-lhe rejeitando-os
relacionam-se relacionar-se remetendo-os remetendo-se remeter-lhe remettel-as remettel-os remetê-la remetê-lo remetê-los remover-se remunerando-se
renovando-se renumera-se renumerando-se repartindo-se repassá-las repassá-los repetindo-se repetir-se reportando-se reportar-se representa-lo
representá-la representá-lo representá-los republica-se reputa-se reputam-se reputando-se reputar-se requerê-la requerê-lo requisitá-los reserva-se
reservando-se resguardando-se residência-trabalho resolve-se resolver-se resolvê-las respeitando-se respeitar-se responsabiliza-se
responsabilizando-se responsabilizar-se ressalte-se ressalva-se ressalvam-se ressalvando-se restabelecendo-se restaurando-se restituindo-os
restituindo-se restituir-se restituí-la restringe-se restringem-se restringindo-se restringir-se retifica-se retificando-se retifique-se retiral-os
retirar-se retirá-la retirá-los retomando-se retorna-se retribuição-base reune-se reunindo-se reunir-se reuniram-se revertendo-se reverter-se
reveste-se revestir-se revoga-se revogam-se revogan-se revogando-se revogar-se revogara-se revogá-los revogão-se revê-las reúne-se ricms-pa rio-bahia
rio-claro rio-são rodagem-der rpps-df rs-ipergs rádio-comunicação rádio-comunicações rádio-difusão sabe-se salario-educacao salva-vidas salvador-ba
salvo-conduto salário-base salário-de salário-educação salário-esposa salário-familia salário-família salário-maternidade salário-mínimo salários-base
salários-de salários-mínimos sanasa-campinas sans-serif santa-maria saná-las sapucaí-mirim sar-londrina sargento-ajudante sars-cov se-ão seagri-df
seapa-df secretaria-adjunta secretaria-executiva secretaria-geral secretarias-executivas secretario-adjunto secretario-entidades secretária-adjunta
secretária-chefe secretária-executiva secretária-geral secretário-adjunto secretário-chefe secretário-executivo secretário-geral secretários-adjuntos
secretários-executivos segov-pi segue-se seguem-se seguindo-se seguir-se segunda-feira segundas-feiras segundo-sargento segundo-tenente
segundos-sargentos segundos-tenentes seguro-desemprego seguro-garantia sei-gdf semi-acabados semi-arido semi-eixo semi-elaborados semi-integral
semi-reboque semi-reboques sendo-lhe sendo-lhes seplad-ad seplad-pl seplan-mg seq-sf ser-lhe ser-lhes servente-continuo servente-contínuo servindo-se
servir-se serviços-meio ses-df setec-serviços sexta-feira sexta-parte sextas-feiras sf-br sh-ncm shi-sul siafi-mg sigcon-mg sinj-df siofi-net situa-se
situando-se situar-se sobrestando-se social-setp solicitando-lhe solicitando-lhes solicitá-la solucioná-las solucioná-los somam-se somando-se somar-se
souza-secretário ssp-pi ssp-se sub-adutora sub-bacia sub-bacias sub-base sub-contador sub-director sub-directoria sub-inspector sub-inspetores
sub-officiaes sub-prefeitos sub-productos sub-regionais sub-rogado sub-rogados sub-rogará sub-rogação sub-total subchefe-executivo subcomandante-geral
subcomando-geral subcorregedor-geral subdivide-se subdividem-se subdividir-se submete-se submetem-se submetendo-as submetendo-os submetendo-se
submeter-se submette-se submettendo-as submettendo-os submettendo-se submetter-se submetê-la submetê-las submetê-lo submetê-los subordina-se
subordinam-se subordinando-se subordinar-se subprocurador-geral subprocuradoria-geral subscrevendo-me subsecretaria-adjunta subsecretaria-geral
subsecretário-geral subsecretários-gerais subsidiá-lo substitua-se substituam-se substitui-lo substitui-los substituil-os substituindo-se
substituir-se substituí-la substituí-las substituí-lo substituí-los subvencioná-los suceder-lhe sucedê-lo sugerindo-lhe sugerir-lhe sujeita-se
sujeitam-se sujeitando-as sujeitando-os sujeitando-se sujeitar-se sul-mato sul-matogrossense sul-norte sul-rs superintendente-geral
superintendência-geral superior-seti supprima-se supprimam-se supprimindo-se suprima-se suprimindo-se surdos-mudos sus-assist sus-vigilancia
suspende-se suspendendo-se suspender-se suspendê-la sócio-ambientais sócio-ambiental sócio-culturais sócio-cultural sócio-econômica sócio-econômicas
sócio-econômico sócio-econômicos sócio-educativa sócio-educativas sócio-educativo sócio-educativos sócio-familiar sócio-funcional sócio-gerente
sócio-políticos tambor-corneteiro tce-pe tce-ro tecnico-legislativa tem-se tendo-se tenente-brigadeiro tenente-coronel tenentes-coronéis ter-se
terceiro-sargento terceiros-pessoa terceiros-sargentos teresina-pi terça-feira terças-feiras tesoureiro-auxiliar tesoureiro-geral
tesouro-contrapartida tesouro-livres tesouro-vinculados text-align text-indent texto-integral teórico-prático tico-tico tirar-se tolerando-se toma-se
tomando-se tomar-se tomou-se tomé-açu torna-se tornam-se tornando-as tornando-os tornando-se tornar-se tornarem-se tornou-se torná-la torná-las
torná-lo torná-los trabalho-trabalho transfere-se transferi-la transferi-las transferi-lo transferi-los transferindo-se transferir-se transformando-se
transformar-se transformá-la transformá-los transmiti-la transmiti-las transmiti-lo transmitindo-lhes transportar-se transportes-setr trata-se
tratando-os tratando-se tratar-se trazel-os trazê-lo trimestre-calendário trânsito-detran turismo-setu tático-operacional tão-somente
técnico-administrativa técnico-administrativas técnico-administrativo técnico-administrativos técnico-agrícola técnico-assistencial técnico-cientifica
técnico-cientifico técnico-científica técnico-científicas técnico-científico técnico-científicos técnico-consultiva técnico-consultivo
técnico-cultural técnico-econômica técnico-econômico técnico-econômicos técnico-especializada técnico-especializadas técnico-especializado
técnico-financeira técnico-financeiro técnico-gerenciais técnico-gerencial técnico-jurídica técnico-jurídicas técnico-jurídico técnico-jurídicos
técnico-legislativa técnico-legislativo técnico-normativa técnico-operacionais técnico-operacional técnico-pedagógica técnico-pedagógicas
técnico-pedagógico técnico-pedagógicos técnico-profissionais técnico-profissional técnicos-administrativos tê-la tê-lo ufir-rj ufirs-rj ufr-pb
união-recursos upf-pa upf-rs urb-rp urbano-sedu usando-se usá-la usá-lo usá-los utiliza-se utilizando-os utilizando-se utilizar-se utilizarem-se
utilizou-se utilizá-la utilizá-las utilizá-lo utilizá-los vale-alimentação vale-refeição vale-transporte valendo-se valer-se vales-transporte
valor-base valor-hora valor-rs valor-unitário vapt-vupt variáveis-pessoal vedando-se veino-ro veja-se velho-ro vencendo-se vencimento-base
vencimentos-base verifica-se verificando-se verificar-se verificou-se vetá-lo vice-almirante vice-chefe vice-consul vice-consulado vice-coordenador
vice-cônsules vice-director vice-diretor vice-diretores vice-diretoria vice-direção vice-governador vice-governadora vice-governadores
vice-governadoria vice-líder vice-líderes vice-prefeita vice-prefeito vice-prefeitos vice-presidente vice-presidentes vice-presidência
vice-presidências vice-reitor vice-reitores vice-reitoria vice-versa vilas-boas vincula-se vinculam-se vinculando-se vincular-se vira-se vista-rr
vitória-es voltar-se vê-se wan-dall wi-fi wp-content www-storage xexéo-secretário xique-xique zidovudina-azt ético-profissional étnico-raciais
étnico-racial
""".split())
