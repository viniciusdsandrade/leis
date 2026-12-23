"""2. Todas as normas de cada edição, com a cidade da seção e as que o próprio texto cita. Grava montagem.json; não toca no acervo."""
import sys,json,os,re,hashlib,collections,unicodedata,datetime as dt
from multiprocessing import get_context
D=os.environ.get('SIGPUB_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','municipais','_fonte','sigpub')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import baixar_municipal as b, hifen_de_linha as h
CHEIA='\x1e'
# letras cirílicas e gregas de desenho igual às nossas ("DECRETА") e ligaduras ("ﬁns"), que o autor do ato colou de outro programa
IGUAIS=str.maketrans({**dict(zip('АВЕЅІЈКМНОРСТУХаеорсухѕіј','ABESIJKMHOPCTYXaeopcyxsij')),**dict(zip('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧο','ABEZHIKMNOPTYXo')),'ﬀ':'ff','ﬁ':'fi','ﬂ':'fl','ﬃ':'ffi','ﬄ':'ffl','\uf0b0':'°'})
SOLTO={'˜':'\u0303','´':'\u0301','ˆ':'\u0302',"'":'\u0301','^':'\u0302'}
QUEBRA='(?: |'+CHEIA+'?\n)'
def sinais(t,solto=False):
    """O texto com a letra certa no lugar do sinal que só se parece com ela: a busca e a leitura dos artigos dependem disso."""
    t=t.translate(IGUAIS); t=re.sub('([áéíóúÁÉÍÓÚ])\u0301',r'\1',t); t=re.sub(r'(?i)\b(n) ?\u030a',r'\1º',t); t=re.sub('[A-Za-z][\u0300-\u0303\u0327]',lambda m:unicodedata.normalize('NFC',m[0]),t)
    t=re.sub(r'(?<=\d)˚(?=\s?\d)','°',t); t=re.sub(r'(?<=[\dNn.])[˚⁰]','º',t)
    if solto or acento_solto(t):   # "preservaça˜o", "realizara´", "pu´ blico", "a^ mbito"; o \0 marca onde o acento estava, para juntar só a palavra que ele partiu
        t=re.sub('([à-úÀ-Ú])[˜´ˆ]','\\1\0',t); t=re.sub("([aeiouAEIOU])([˜´ˆ]|['^](?="+QUEBRA+"?[a-z]))",lambda m:unicodedata.normalize('NFC',m[1]+SOLTO[m[2]])+'\0',t)
        t=re.sub(r'(?i)\b(p[úá]|m[íé]|[úíó]|t[éí]|[bcfglnrst]?[úí])\0 (?=[a-z]{3})',r'\1',t)
        t=re.sub('(?i)([a-z]â|[çs][ãõ])\0 (?=nic|(?:o|os|es)\\b)',r'\1',t)
        t=re.sub('\0'+QUEBRA+'(?=[b-df-hj-np-tv-z][b-df-gj-kmnp-qs-tv-z][a-zà-ÿ])','',t).replace('\0','')   # "E' tnico", "transpare^ ncia": nenhuma palavra começa por "tn" ou "nc"
    return t
def acento_solto(t): return len(re.findall('[aoAO]˜',t))>2
INICIO=re.compile(r"^(?:Art(?:igo)?s?\b\.? ?\d|§|Par[áa]grafo [úu]nico|[IVXLC]+ ?[-–—.)]|[a-z] ?[)]|[a-z] ?[-–] |\d+(?:\.\d+)* ?[-–).] |T[ÍI]TULO |CAP[ÍI]TULO |SE[ÇC][ÃA]O |SUBSE[ÇC]|LIVRO |ANEXO\b|CONSIDERANDO|RESOLVE|DECRETA|Publicado por|C[óo]digo Ident|Registre|REGISTRE)",re.I)
RODAPE=re.compile(r'^[^\n]{0,40}\d{1,2} de \w+ de \d{4} *• *Di[áa]rio Oficial dos Munic|^www\.diariomunicipal\.com\.br')
# a epígrafe inteira no começo da linha: num aviso que lista várias normas, cada uma abre um parágrafo
AVISO=re.compile(r"(?m)^((?i:(lei complementar|lei|decreto legislativo|decreto|resolu[çc][ãa]o)(?: municipal)? n[.ºo°ª ]{0,4}[\d.]+(?:-[a-z])?,? de \d{1,2}[.º°]{0,2} de [a-zç]+ de \d{4}))")
def paragrafos(bloco):
    """Junta a linha cheia com a seguinte; a que termina antes da margem fecha o parágrafo. Linha com vão de tabela fica como está."""
    out=[]; abre=False
    for l in bloco.replace('\f','').split('\n'):
        cheia=l.endswith(CHEIA); l=l.replace(CHEIA,'').strip()
        if not l or RODAPE.match(l): continue   # a troca de página ou de coluna não fecha parágrafo
        tab='   ' in l
        if out and re.fullmatch(r'(?i)publicado por:',out[-1]) and not tab: out[-1]+=' '+l
        elif out and abre and not tab and not INICIO.match(l) and not (AVISO.match(l) and re.search(r'[.;”"]$',out[-1])): out[-1]=h.unir(out[-1],l)
        else: out.append(l)
        abre=cheia and not tab and not re.match(r'(?i)publicado por',l)
    return out
NOME=r"([A-ZÀ-Ý][\wÀ-ÿ'’-]*(?: (?:d[aeo]s? |D[AEO]S? |e )?[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,5})"
QUEM=re.compile(r"(?i:prefeit[oa]|prefeitura|munic[íi]pio|c[âa]mara|vereadores)(?i:\s+municipal)?(?i:\s+em exerc[íi]cio)?(?i:\s+d[eo]s? vereadores)?(?i:\s+do munic[íi]pio)?\s+(?i:d[aeo]s?)\s+"+NOME)
LUGAR=re.compile(r"(?m)^\W*(?:[^\n]{0,80}, )?"+NOME+r"\s?(?:[-/(] ?[A-Z]{2}\)?)?,? (?:em |aos )?\d{1,2}[º°]? (?:de|dias)")
def cidades(uf,corpo):
    """Quantas vezes o texto se diz de cada cidade da UF."""
    c=collections.Counter()
    for rx in (QUEM,LUGAR):
        for m in rx.finditer(corpo):
            n=b.municipio_oficial(uf,m[1],prefixo=True)
            if n: c[n]+=1
    return c
def data_do_fecho(cidade,uf,corpo):
    """A data ISO da linha de lugar e data que abre com o nome da própria cidade ou do gabinete ("Pelotas, 05/05/2026."), se for uma só."""
    nome=r"[\s'’´-]*".join(re.escape(x) for x in re.split(r"[\s'’´-]+",b.normalizar_chave(cidade)))
    datas=set()
    for l in re.split(r'\n|(?<=[a-zà-ÿ)]\.) (?=(?:Pal[áa]cio|Gabinete|Centro Adm|Prefeitura|Edif[íi]cio|Pa[çc]o|GABINETE|PAL[ÁA]CIO|PREFEITURA)\b)',corpo):
        s=b.normalizar_chave(l.replace('*',''))[:260]
        m=re.match(rf"(?:(?:(?:palacio|gabinete|centro administrativo|prefeitura|paco|camara|sala|municipio|edificio|casa(?! d))\b.{{0,150}}?)|{nome}\W*(?:{uf.lower()}\b)?(?:\W*(?:gabinete|palacio|paco|prefeitura)\b.{{0,80}}?)?)[\s,.()/–-]*(?:\b(?:em|aos)\b[\s,]*)?(\d{{1,2}})\s*[ºo°]?(?:\s+(?!de\b|do\b|dias\b)[a-z]+(?: e [a-z]+)?(?= dias| de))?(?:[ /](\d\d)[ /](\d{{4}})|\s*(?:dias\s+)?(?:do\s+mes\s+)?(?:de\s+)?({'|'.join(b.MESES)})\s*(?:do\s+ano\s+)?(?:de\s+)?(\d\.?\d{{3}}))(?!\d)",s)
        if m and not re.search(r"\b(?:lei|decreto|portaria|resolucao|publicad\w+|contar|partir|ate|desde)\b",s[:m.start(1)]):
            try: datas.add(dt.date(int((m[3] or m[5]).replace('.','')),int(m[2]) if m[2] else b.MESES[m[4]],int(m[1])).isoformat())
            except ValueError: pass
    return datas.pop() if len(datas)==1 else ''
ART=re.compile(r'(?mi)^\W{0,3}Art(?:igo)?s?\b\.? ?(?:\d|[úu]nico)')
ART_1=re.compile(r'(?mi)^\W{0,3}Art(?:igo)?\b\.? ?(?:1(?!\d)|[úu]nico)')
MANDA=re.compile(r'(?i)\b(?:decreta|decretar|resolve|sanciono|promulgo|fa[çc]o saber|faz saber)\b|\bD ?E ?C ?R ?E ?T ?A\b')
PREAMBULO=re.compile(r"(?i)\W*(?:(?:o|a|os|as|n[óo]s,?)\s+(?:\w+\s+){0,3}?(?:prefeit|vice|president|mesa|c[âa]mara|vereador|secret[áa]ri|conselh|plen[áa]ri|povo|representant|diretor|munic[íi]pio|governo|superintend|gestor|comiss)"
    r"|[^\n]{0,140}\b(?:prefeit[oa]|vice-prefeit[oa]|president[ea]|secret[áa]ri[oa])\b[^\n]{0,40}(?:municipal|de |do |da |,|em exerc)|considerando|art(?:igo)?s?\b\.? ?\d|resolve|d ?e ?c ?r ?e ?t ?a\b|r ?e ?s ?o ?l ?v ?e\b|faz(?:em)? saber|fa[çc]o saber|usando d|no uso d|em cumprimento|"
    r"pre[âa]mbulo|t[íi]tulo\b|cap[íi]tulo\b|publicado por|observa[çc][ãa]o:|registre|lei:?$|torna p[úu]blico)")
def numero(tit):
    """O número só com os dígitos e a letra que o segue: "2354", "9-A"."""
    m=b.numero_da_epigrafe(tit)
    if not m: return ''
    letra=re.match(r'-?([A-Z])(?![\wÀ-ÿ/.º°])',tit[m.end():]); return re.sub(r'\.(?=(?:19|20)\d\d$)','/',m[1]).split('/')[0].replace('.','')+(f'-{letra[1]}' if letra else '')
def outro_numero(tit,t2):
    """t2 tem número inteiro e diferente do de tit. "02" e "002" são o mesmo; "3.04" (milhar truncado) e "332026" (o ano colado) são erro de digitação."""
    m=b.numero_da_epigrafe(t2); a,z=(re.sub(r'^0+','',numero(x)) for x in (tit,t2))
    return bool(m and z and a!=z and re.fullmatch(r'\d+|\d{1,3}(?:\.\d{3})+',m[1].rstrip('.')) and not (a and re.fullmatch(rf'{re.escape(a)}(?:19|20)\d\d',z)))
def epigrafe_do_ato(bloco):
    """(título, tipo, posição, título dado no diário) do próprio ato. A primeira linha com cara de epígrafe pode ser a norma citada na ementa do alto
    ("ALTERA O ART. 10 DA / LEI MUNICIPAL Nº 6.204…"), a lei do timbre ("LEI Nº 11.267 – 21/12/1995 CNPJ…") ou um título com outro número: vale a que
    vem depois, se for uma epígrafe inteira antes do preâmbulo."""
    tit,tipo,off=b.epigrafe(bloco)
    if not tit: return tit,tipo,off,''
    linhas=bloco[off:].split('\n'); antes=(bloco[:off].rstrip().split('\n') or [''])[-1].strip(); q=off+len(linhas[0])+1
    citada=bool(re.search(r"(?i)\b(?:d[aeo]s?|[aà]o?s?|n[ao]s?|pel[ao]s?|e)$",antes)); timbre='CNPJ' in tit.upper()
    pura=re.fullmatch(r"(?i)[A-ZÇÃ ]+?(?: N[.ºo°ª ]{0,4})?\s?[\d.]+(?:\s?/\s?\d{2,4})?(?:,? DE \d{1,2}[º°]? DE [A-ZÇ]+ DE \d{4})?\W*",tit.strip())
    for i,l in enumerate(linhas[1:14],1):
        s=l.strip()
        if s and PREAMBULO.match(s) and not re.match(r'(?i)(?:lei|decreto|resolu)',s): break
        t2,k2,o2=b.epigrafe('\n'.join(linhas[i:i+2]))
        anterior=next((x.strip() for x in reversed(linhas[:i]) if x.strip()),'')
        if t2 and o2==0 and outro_numero(tit,t2) and (b.DATA_EXTENSO.search(t2) or b.DATA_BARRA.search(t2)) and not re.search(r"(?i)\b(?:d[aeo]s?|[aà]o?s?|n[ao]s?|pel[ao]s?|e|altera|revoga)$",anterior):
            if citada or timbre: return t2,k2,q,''
            if pura and i==1 and k2==tipo: return t2,k2,q,tit
        q+=len(l)+1
    return tit,tipo,off,''
def o_que_e(bloco,off):
    """'' se o bloco é a própria norma; senão, extrato, anexo ou retificação. Osório publica o decreto inteiro sob o título "EXTRATO DE DECRETO", e a errata
    que traz a norma inteira de novo também vale."""
    c=b.cobertura_bloco(bloco); corpo=bloco[off:]
    inteira=MANDA.search(corpo) and ART_1.search(corpo) and not re.search(r'(?i)onde\s+se\s+l[êe]|leia-?\s?se|art\. ?\d+[^\n\w]{0,3}\.{6,}',corpo)
    return '' if inteira and c.startswith(('extrato','retificação')) else c
SO_AVISO=re.compile(r'(?i)torna\s+p[úu]blico\s+que\s+fo(?:i|ram)\s+(?:sancionad|expedid|promulgad)|inteiro\s+teor\s+das\s+leis\s+e\s+decretos')
def avisos(corpo):
    """As normas de um aviso que só dá epígrafe e ementa de cada uma: [(título, tipo, parágrafos)]; o fecho do aviso vai em todas."""
    junto=[]
    for p in corpo:   # "… – Permite, a" / "título precário, o uso de bens móveis": a frase continua na linha de baixo
        if junto and re.match(r'[a-zà-ÿ]',p) and not re.search(r'[.;:”"]$',junto[-1]): junto[-1]=h.unir(junto[-1],p)
        else: junto.append(p)
    corpo=junto; onde=[(i,m) for i,p in enumerate(corpo) if (m:=AVISO.match(p))]; out=[]
    if not onde: return []
    i,m=onde[-1]; fecho=i+(1 if len(corpo[i])>m.end()+12 else 2)
    for k,(i,m) in enumerate(onde):
        fim=onde[k+1][0] if k+1<len(onde) else fecho
        out.append((m[1],{'lei':'lei ordinaria','resolução':'resolucao'}.get(m[2].lower(),b.normalizar_chave(m[2])),[p for p in corpo[i:fim] if not re.fullmatch(r'(?i)(?:leis|decretos)(?: municipais)?',p)]+corpo[fecho:]))
    return out
VERBO=(r"(?:abr[ei]|acresce|acrescenta|adequa|adere|adia|adita|admite|adota|altera|amplia|antecipa|anula|aplica|apresenta|aprova|atribui|atualiza|autoriza|autorga|cancela|cede|complementa|concede|condecora|confere|consolida|constitui|contrata|convoca|credencia|cria|d[áa]|declara|decreta|defere"
    r"|define|delega|delimita|denomina|desafeta|desapropria|designa|destina|determina|disciplina|dispensa|disp[õo]em?|disponibiliza|divulga|efetiva|eleva|encerra|enquadra|estabelece|estende|estima|estipula|exclui|exonera|extingue|faculta|fica|fixa|homenageia|homologa|implanta|implementa"
    r"|inclui|incorpora|insere|institu[ia]|isenta|lota|majora|mant[ée]m|modifica|muda|nome[ia]|nomeia|normatiza|obriga|oficializa|orienta|outorga|parcela|permite|permuta|proclama|pro[íi]be|promove|promulga|prop[õo]e|prorroga|qualifica|ratifica|readequa|reajusta|realiza|recepciona|recomp[õo]e"
    r"|reconduz|reconhece|recria|redefine|reduz|reestrutura|reformula|regula|regulamenta|remaneja|remove|renova|reorganiza|republica|requisita|rescinde|reserva|restabelece|retifica|reverte|revisa|revoga|submete|substitui|suplementa|suprime|suspende|susta|torna|transfere|transforma|unifica|veda|vincula)"
    r"(?:m|r|-se)?\b")
# o preâmbulo no mesmo parágrafo da ementa: "…no valor de R$ 10.000,00. SERGIO LUÍS NEUBERGER, PREFEITO MUNICIPAL DE…, no uso de suas atribuições"
NO_MEIO=re.compile(r"\s+(?:(?:[A-ZÀ-Ý][A-ZÀ-Ý'’]+|D[AEO]S?|E)\s+){1,7}?[A-ZÀ-Ý][A-ZÀ-Ý'’]+\s*,\s+(?:PREFEIT|Prefeit)[OAoa]\b|(?<=[.”\"’‖])\s+(?:[A-ZÀ-Ý][a-zà-ÿ]+\s+(?:d[aeo]s?\s+)?){2,6}[A-ZÀ-Ý][a-zà-ÿ]+,\s+Prefeit[oa]\b|\s+[OA]\s+(?:PREFEIT|Prefeit)[OAoa]\b(?=[^\n]{0,260}\b(?:no uso|NO USO|usando|FA[ÇZ]|fa[çz]))")
# a epígrafe no começo do parágrafo; o que sobra pode ser a ementa: "LEI MUNICIPAL Nº 2.807/2026 DE 14 DE JANEIRO DE 2026 ATUALIZA O VALOR…"
EPIGRAFE=re.compile(r"(?i)^\W*(?:projeto de )?(?:lei|decreto|resolu[çc][ãa]o|emenda)\b[^\n\d]{0,60}?\d[\d.]*(?:-?[a-z]\b)?(?:\s?-\d\d\b)?(?:\s*/\s*\d{2,4})?(?:\s?[-/]\s?[A-Z]{2,6}\b(?=[\s,.]))?"
    r"(?:\s*,?\s*(?:de\s+)?\d{1,2}[º°.]{0,2}\s+(?:de\s+)?[a-zç]+\s*,?\s+(?:de\s+)?\d\.?\d{3}\b)?(?:\s+(?:do|da)\s+[A-Z]{3,9}(?=\s))?[\s.,:;–—-]*(?:gabinete d[oa] prefeit[oa]\s+)?")
MARCA=re.compile(r"(?i)(?:^\W*(?:ementa|s[úu]mula|assunto)\b|\b(?:ementa|s[úu]mula)\s*[:.–—-])\s*[:.–—-]*\s*")
COMECA=re.compile(rf"(?i)\W*(?:que\s+)?(?:{VERBO})")
INACABADA=re.compile(r"(?i)(?:\b(?:d[aeo]s?|e|a|o|os|as|à|às|aos?|para|com|em|n[ao]s?|que|pel[ao]s?|por|sobre|sob|seu|sua|art|inciso|lei|decreto|municipal|n[º°.]*)|,|^\W*\w+)$")
FIM_DA_EMENTA=re.compile(r"(?i)^(.{20,}?outras\s+provid[êe]ncias(?:\s+correlatas)?)[.”\"’‖\s]*\s(?=(?-i:[A-ZÀ-Ý]))")
def ementa(corpo):
    """A ementa, se vem entre a epígrafe e o preâmbulo; quebrada em várias linhas curtas, sai junta. Quando o diário repete a epígrafe, vale a última."""
    trechos=[[]]
    for p in corpo[:18]:
        if trechos[-1] and INACABADA.search(trechos[-1][-1]) and not re.match(r'(?i)\W*(?:[oa] prefeit|considerando|publicado por)',p):   # continua a linha de cima: "ALTERA O CAPUT DO" / "ART. 75 DA LEI…"
            junto=NO_MEIO.search(p); trechos[-1].append(p[:junto.start()] if junto else p)
            if junto: break
            continue
        resto=p.strip()
        while (menos:=EPIGRAFE.sub('',resto,count=1).strip())!=resto: resto=menos   # às vezes vem duas vezes na mesma linha
        if resto!=p.strip(): trechos.append([])
        if not resto: continue
        serve=COMECA.match(resto) and not re.match(r'(?i)\W*decreta\s*(?::|$)',resto) or MARCA.search(resto[:400])
        junto=NO_MEIO.search(resto) if serve else None
        if junto: trechos[-1].append(resto[:junto.start()]); break
        if not serve and PREAMBULO.match(resto): break
        trechos[-1].append(resto)
    for T in reversed(trechos):
        i=next((i for i,p in enumerate(T) if MARCA.search(p[:400])),None)
        if i is not None: P=[MARCA.split(T[i],maxsplit=1)[1]]+T[i+1:]
        else:
            i=next((i for i,p in enumerate(T) if COMECA.match(p)),None)
            if i is None: continue
            P=T[i:]
        e=''
        for p in P:
            if p.strip(): e=h.unir(e,p.strip()) if e else p.strip()
        e=re.sub(r'(?i)\s*a (?:lei|norma) acima est[áa] afixad.*','',re.sub(r'\s+',' ',e)); corte=FIM_DA_EMENTA.match(e) or re.match(r'(?i)(.{20,}?)[\s.;]*\sconsiderando\b',e); e=corte[1] if corte else e
        if re.search(r'(?i)\bno uso d|\batribui[çc][õo]es (?:legais|que lhe)|faz(?:er)? saber|fa[çc]o saber',e):   # o preâmbulo veio junto: fica até a frase de antes
            antes=re.match(r'(.{20,}?[a-zà-ÿA-ZÀ-Ý)]{3})\.\s+(?=[^.]*(?:no uso d|atribui|saber|NO USO D|ATRIBUI|SABER))',e)
            if not antes: continue
            e=antes[1]
        e=e.strip(' "“”\'‘’―‖«»*_'); e=re.sub(r'\s*["”’‖»]\.?$','',e) if not re.search(r'["“‘―«].*["”’‖»]\.?$',e) else e
        if 12<=len(e)<=1500 and not INACABADA.search(e): return e
    return ''
_MES='janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro'
_SO_EPIGRAFE=re.compile(rf'(?i)^.*?\d[\d.]*(?:[A-Z]\b|\s?[-–]\s?[A-Z]\b)?(?:\s*/\s*(?:[A-Z.-]+\s*/?\s*)*(?:\d{{4}}|\d\d)?)*(?:[\s,.–-]*(?:de\s+)?\d{{1,2}}\s?[º°ª]?\.?\s*(?:de\s+)?(?:{_MES})\s*,?\s*(?:de\s+)?\d\.?\d{{3}})?')
def titulo_limpo(tit,linha,ementa):
    """O título sem o pedaço de ementa que a linha do diário cortou no meio ("LEI 2.045/2026 - DENOMINADA DE CENTRO MUNICIPAL") e com o ano que ficou
    na linha de baixo. A sigla do conselho ("- CMAS"), a lei autorizadora ("- LEI N.942") e a data ficam. No texto, a linha continua como está."""
    if re.search(rf'(?i)\bde\s+\d{{1,2}}[º°]?\s+de\s+(?:{_MES})\W*$',tit):
        m=re.match(re.escape(tit.rstrip(' .,'))+r'\W*de\s+\d{4}\b',linha,re.I)
        return m[0] if m else tit
    m=_SO_EPIGRAFE.match(tit); resto=tit[m.end():] if m else ''; so=lambda s:re.sub(r'\W+','',b.normalizar_chave(s)); r=re.sub('^ementa','',so(resto))
    if not so(resto) or re.search(r'(?i)\d{4}\W*$|\d[/.]\d\d\W*$|republicad|retificad|\bLEI\s*N',resto): return tit
    corta=ementa and so(ementa).startswith(r) or resto.count('(')>resto.count(')') or len(re.findall(r'\w+',resto))>1 and not re.fullmatch(r'\W*[A-ZÀ-Ý]{2,12}(?:[/–-][A-ZÀ-Ý]+)*\W*',resto)
    return m[0].rstrip(' -–,;:(') if corta and numero(m[0])==numero(tit) else tit
# como o próprio diário escreve o nome da cidade no título da seção: {UF: {chave: nome no IBGE}}
NO_DIARIO={'RN':{'boa saude':'JANUÁRIO CICCO'},'PE':{'sao bento do uma':'SÃO BENTO DO UNA','sao caetano':'SÃO CAITANO','veretente do lerio':'VERTENTE DO LÉRIO'}}
CONSORCIO=re.compile(r'(?i)^\W*(?:o|a)\s+(?:presidente|assembl[ée]ia\s+geral|diretor\w*)\b.{0,60}?\bcons[óo]rcio')
def prefeitos(corpo):
    """Quem assina o ato como prefeito: o nome colado ao cargo, nas últimas linhas."""
    P=[p.strip(' .,*–-') for p in corpo[-14:]]; nome=r"[A-ZÀ-Ý][A-Za-zÀ-ÿ'’. ]{7,60}"; Q=set()
    for i,p in enumerate(P):
        m=re.match(rf'({nome}?)\s*[-–,]?\s*\b(?:[Vv]ice-?\s?)?(?:[Pp]refeit[oa]|PREFEIT[OA])\b[^.]{{0,40}}$',p)
        if m: Q.add(m[1])
        elif re.match(r'(?i)(?:vice-?\s?)?prefeit[oa]\b[^.]{0,40}$',p): Q|={q for q in P[max(0,i-1):i] if re.fullmatch(nome,q)}
    return {b.normalizar_chave(q) for q in Q if len(q.split())>1}
def cidade_de_quem_assina(S):
    """O prefeito prova a cidade: o ato sem título de seção, ou cuja seção foi lida de uma cidade citada na ementa, vai para a cidade em que o mesmo
    nome assina todos os outros. Sem prova, o ato sem cidade fica de fora."""
    Q=collections.defaultdict(collections.Counter); N=[(n,prefeitos(n['corpo'])) for v in S.values() if v for n in v['normas']]; K=collections.Counter(); trocas=[]
    for n,qs in N:
        for q in qs:
            if n['mun']: Q[n['uf'],q][n['mun']]+=1
    for n,qs in N:
        for q in qs:
            if not (c:=Q[n['uf'],q]): continue
            m,x=c.most_common(1)[0]; outras=sum(c.values())-x
            if x<5 or outras*8>x: continue   # poucos atos, ou o mesmo nome governa duas cidades
            if m!=n['mun']: trocas.append((n['cod'],n['mun'],m,q,x,outras,n['tit'])); n['mun']=m
            n['assina']=q; break
        K['com prova' if 'assina' in n else 'sem prova']+=1
    for v in S.values():
        if v: v['normas']=[n for n in v['normas'] if n['mun']]
    return K,trocas
def edicao(args):
    for uf,x in NO_DIARIO.items():
        for k,v in x.items():
            if v in b.municipios_ibge()[uf].values(): b.municipios_ibge()[uf].setdefault(k,v)
    u,itens=args; hh=hashlib.sha256(u.encode()).hexdigest()[:20]; p=f'{D}/paginas/{hh}.json'
    if not os.path.exists(p): return u,None
    P=json.load(open(p)); T=''; marcas=[]
    solto=[acento_solto(t) for t,c,erro in P]
    for k,(t,c,erro) in enumerate(P): t=sinais(t,any(solto[max(0,k-1):k+2])); marcas.append((len(T),len(T)+len(t),bool(erro))); T+=t+'\n\f\n'
    # as funções do repositório leem linhas limpas; a marca volta pela posição da linha
    limpo=T.replace(CHEIA,''); cheias=T.split('\n'); pos=[0]
    for l in cheias: pos.append(pos[-1]+len(l.replace(CHEIA,''))+1)
    import bisect
    mar=[]; q=0
    for a,z,e in marcas: mar.append((a-T.count(CHEIA,0,a),z-T.count(CHEIA,0,z),e))
    fins=[(m.start(),m.end()) for m in b.CODIGO.finditer(limpo)]; ini=0; N=[]; fora=collections.Counter(); cod2={}
    for (uf,mun,bloco,cod),(fs,fe) in zip(b.atos(limpo),fins):
        i0=ini; ini=fe
        tit,tipo,off,no_diario=epigrafe_do_ato(bloco); amb=any(e and a<fs and z>i0 for a,z,e in mar); rotulo=''
        aviso=AVISO.search(bloco) if not ART.search(bloco) and SO_AVISO.search(bloco) else None
        if aviso: tit,tipo,off=aviso[1],'lei ordinaria',aviso.start()
        cob=o_que_e(bloco,off) if tit else b.cobertura_bloco(bloco)
        cod2[cod]=(uf,mun,tit,tipo,amb,cob)
        if not tit: fora['sem epígrafe']+=1; continue
        if not cob: rotulo=b.cobertura_bloco(bloco).split(';')[0]
        if cob: fora[cob[:12]]+=1; continue
        if amb: fora['ambígua']+=1; continue
        l0=bisect.bisect_right(pos,i0+off)-1; l1=bisect.bisect_left(pos,fs)
        corpo=paragrafos('\n'.join(cheias[l0:l1]))
        cid=cidades(uf,'\n'.join(corpo)) if uf else {}
        if not mun and len(cid)==1: mun=next(iter(cid)); fora['+ município pelo texto']+=1
        if not uf: fora['sem estado']+=1; continue
        if any(CONSORCIO.match(p) for p in corpo[:9]): fora['consórcio']+=1; cod2[cod]=(uf,mun,tit,tipo,amb,'consórcio'); continue
        if aviso:
            for t2,k2,c2 in avisos(corpo): N.append(dict(cid=dict(cid),uf=uf,mun=mun,tit=t2,tipo=k2,num=numero(t2),cod=cod,corpo=c2,ementa=re.sub(r'\s+',' ',' '.join([c2[0][len(t2):]]+c2[1:2]*(len(c2[0])<=len(t2)+12))).strip(' .,–—-'),aviso=True))
            continue
        num=numero(tit)
        if not num and re.search(r'(?i)\bN[.º°ª˚⁰ ]{1,3}$',tit) and len(corpo)>1 and re.match(r'\d',corpo[1]):   # o número quebrou para a linha de baixo
            tit=corpo[0]=f'{corpo[0]} {corpo.pop(1)}'; num=numero(tit)
        if len(corpo)>1 and re.sub(r'\W','',corpo[0]+corpo[1])==re.sub(r'\W','',tit): corpo[:2]=[tit]   # a epígrafe em duas linhas
        if not num and tipo=='emenda a lei organica':   # "EMENDA À LEI ORGÂNICA DO MUNICÍPIO DE LIMOEIRO / Nº 032/2022."
            if len(corpo)>1 and re.match(r'(?i)N[.ºo°ª ]{1,4}\d',corpo[1]): corpo[0]+=' '+corpo.pop(1)
            num=numero(corpo[0][:160]); tit=corpo[0].strip(' .') if num and len(corpo[0])<160 else tit
        if not num and 'orgânica' not in tit.lower(): fora['sem número']+=1; continue   # "RESOLUÇÃO NATIVA - FULL HD (1080P)", de uma licitação
        N.append(dict(cid=dict(cid),uf=uf,mun=mun,tit=tit,tipo=tipo,num=num,cod=cod,corpo=corpo,ementa=ementa(corpo),rotulo=rotulo,no_diario=no_diario))
    return u,dict(normas=N,fora=dict(fora),codigos=cod2,itens=itens)
if __name__=='__main__':
    L=json.load(open(D+'/lista.json')); b.municipios_ibge()
    with get_context('spawn').Pool(6) as p: S=dict(p.imap_unordered(edicao,list(L.items())))
    K,trocas=cidade_de_quem_assina(S); print('cidade provada pela assinatura do prefeito',dict(K),'corrigidas',len(trocas)); print(*trocas,sep='\n')
    json.dump(S,open(D+'/montagem.json','w'),ensure_ascii=False)
    print('edições',len(S),'sem extração',sum(v is None for v in S.values())); S={k:v for k,v in S.items() if v}
    print('normas remontadas',sum(len(v['normas']) for v in S.values())); c=collections.Counter()
    for v in S.values(): c.update(v['fora'])
    print(c)
    A=[(n['cod'],n['mun'],n['tit'],n['cid']) for v in S.values() for n in v['normas']]; print('texto cita a cidade',sum(m in c for _,m,_,c in A),'não cita nenhuma',sum(not c for *_,c in A))
    R=[a for a in A if a[3] and a[1] not in a[3]]; import random; random.seed(1); print('só cita outra',len(R)); print(*random.sample(R,min(25,len(R))),sep='\n')
