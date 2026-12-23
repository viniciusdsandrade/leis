"""3. Do montagem.json à troca no acervo. Sem --gravar só relata.

A norma remontada entra com o código do próprio ato; a antiga sai quando o código é de outro ato ou quando a mesma norma está remontada na
edição. A que não dá para conferir (página ambígua, código ausente) fica como está. O destino de cada arquivo que saiu vai para
municipais/_referencias/sigpub-remontagem.json."""
import sys,json,os,re,hashlib,collections,datetime as dt,random
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); D=os.environ.get('SIGPUB_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','municipais','_fonte','sigpub'); sys.path.insert(0,W+'/scripts')
import baixar_municipal as b, data_da_epigrafe as de
from comum import CANONICO,normalizar_chave,slugify,yaml_str
S=json.load(open(D+'/montagem.json')); GRAVAR='--gravar' in sys.argv; HOJE=dt.date.today().isoformat()
import subprocess
FED=set()
for x in subprocess.run(['git','-C',W,'ls-tree','-r','--name-only','HEAD','federal/leis-ordinarias','federal/leis-complementares','federal/decretos'],capture_output=True,text=True).stdout.split('\n'):
    m=re.search(r'/(lei|lcp|dec)-(\d+)-(\d{4}-\d\d-\d\d)',x)
    if m: FED|={(m[1][:1],m[2],m[3]),(m[1][:1],m[2],m[3][:4])}
MES='|'.join(de.MESES)+'|marco'
def ano_e_data(tit):
    tit=re.split(r'(?:\s[-–—]\s*|[-–—]\s)(?=[A-ZÀ-Ý]{4,})',tit)[0]   # o que vem depois é ementa: "DECRETO Nº 005 - ALTERA O DECRETO Nº 8 DE 5 DE JANEIRO DE 2024"
    m=re.search(rf'(?i)\b(\d{{1,2}})\s?[º°ª]?\.?\s*(?:DE\s+)?({MES})\s*,?\s*(?:DE\s+)?(\d\.?\d{{3}})(?!\d)',tit)
    if m: a=m[3].replace('.',''); return a,f"{a}-{de.MESES.index(m[2].lower().replace('marco','março'))+1:02d}-{int(m[1]):02d}"
    m=re.search(r'/\s*(?:[A-Z.-]+\s*/\s*)*((?:19|20)\d\d)\b',tit,re.I) or re.search(rf'(?i)(?:{MES})\s+DE\s+((?:19|20)\d\d)',tit)
    m=m or re.search(r'(?i)\d\.((?:19|20)\d\d)\b(?!\.)|\bDE\s+((?:19|20)\d\d)\W*$',tit)   # "Nº 642.2026", "Nº 001, DE 2026"
    return ((m[1] or m[2] if m.re.groups>1 else m[1]) if m else ''),''
# conferidos na página do diário: a data do ato não sai da epígrafe, e o texto é o da norma inteira
CONFERIDOS={'5BE49977':dict(ano='2003',data='',versao='texto compilado pelo município até a Lei 579-A/2025'),   # Carnaubeira da Penha, Lei 159/2003
    '68D690C5':dict(ano='1997',data='1997-10-09',versao='republicação'),   # Correntes, Lei 222/1997
    '6F6CA3C0':dict(ano='2026',data='2026-03-24',versao='publicação original',obs='ano_na_epigrafe: "2006"')}   # Sirinhaém, Decreto 10: a epígrafe diz 2006
from sigpub_montar import data_do_fecho,titulo_limpo
def do_commit(nomes):
    """{arquivo: texto} como estão no último commit: rodar de novo depois de gravar dá o mesmo plano."""
    p=subprocess.run(['git','-C',W,'cat-file','--batch'],input=''.join(f'HEAD:{f}\n' for f in nomes).encode(),capture_output=True).stdout; out={}; i=0
    for f in nomes:
        z=p.index(b'\n',i); q=p[i:z].split(); i=z+1
        if q[-1]!=b'missing': n=int(q[-1]); out[f]=p[i:i+n].decode(); i+=n+1
    return out
ANTES=do_commit([f for v in S.values() if v for f,_,_ in v['itens']]); HEAD=set(subprocess.run(['git','-C',W,'-c','core.quotepath=off','ls-tree','-r','--name-only','HEAD','municipais'],capture_output=True,text=True).stdout.split('\n'))
K=collections.Counter(); EX=collections.defaultdict(list); novos={}; saem=[]; guarda=[]
campo=lambda y,k: (re.search(rf'(?m)^{k}: "?([^"\n]*)',y) or [0,''])[1]
for u,v in S.items():
    if not v: K['edição sem extração']+=1; continue
    velhos={}
    for f,cod,geo in v['itens']:
        t=ANTES[f]; velhos[f]=(cod,geo,t.split('\n---\n',1))
    pub=collections.Counter(campo(y[0],'data_publicacao') for _,_,y in velhos.values()).most_common(1)[0][0]; dpub=dt.date.fromisoformat(pub)
    pdf=hashlib.sha256(u.encode()).hexdigest()[:20]; sha=hashlib.sha256(open(f'{D}/pdf/{pdf}.pdf','rb').read()).hexdigest(); destino={}; porque={}
    for n in v['normas']:
        corpo='\n\n'.join(n['corpo']); ano,data=ano_e_data(n['tit']); obs=[]; de_onde=''; versao='publicação original'
        if not data and n['num']:
            data=de.data_da_epigrafe(corpo,n['num']) or ''
            if ano and data[:4]!=ano: data=''   # "Resolução nº 001/2023 de 03/06/2023", citada pela Resolução 001/2026
            ano=data[:4] or ano; de_onde='epígrafe' if data else ''
        ok=CONFERIDOS.get(n['cod'])
        if ok: ano,data,versao=ok['ano'],ok['data'],ok['versao']; obs+=[ok['obs']] if 'obs' in ok else []
        try: ruim=data and not dt.date(1889,1,1)<=dt.date.fromisoformat(data)<=dpub
        except ValueError: ruim=True
        if ruim: ano=ano if ano and int(ano)<=dpub.year else ''; obs=[f'data_na_epigrafe: {yaml_str(data)}']; data=de_onde=''
        barra=re.search(r'\d/((?:19|20)\d\d)\b',n['tit'])
        if data and not ok and barra and int(barra[1])==dpub.year==int(data[:4])+1:   # "LEI Nº 1.973/2026 DE 12 DE MARÇO DE 2.025", publicada em março de 2026
            K['ano velho na data da epígrafe']+=1; ano=barra[1]; obs=[f'data_na_epigrafe: {yaml_str(data)}']; data=de_onde=''
        curto=re.search(r'\d/(\d\d)\b(?!/)',n['tit'])
        if n['tipo'] in ('lei ordinaria','lei complementar','decreto') and int(re.sub(r'\D','',n['num']) or 0)>7000 and any((n['tipo'][:1],n['num'],q) in FED and int(q[:4])<dpub.year for q in ([data or ano] if data or ano else ['20'+curto[1]] if curto else [])):
            K['cita lei federal: não é norma local']+=1; porque[n['cod']]='cita'; continue
        so=[c for c,q in n['cid'].items() if q>=2]
        if 'assina' not in n and n['cid'] and n['mun'] not in n['cid'] and len(n['cid'])==1 and so and not normalizar_chave(n['mun']).startswith(normalizar_chave(so[0])): K['município pelo texto, contra a seção']+=1; n['mun']=so[0]
        if not data:
            F=[x for x in de.datas_do_fecho_isolado(corpo) if (not ano or x[:4]==ano)]
            if len(F)==1:
                try:
                    if 0<=(dpub-dt.date.fromisoformat(F[0])).days<=60: data=F[0]; de_onde='fecho'
                except ValueError: pass
            if not data:
                f=data_do_fecho(n['mun'],n['uf'],corpo)
                if f and f<=pub and (f[:4]==ano or not ano and (dpub-dt.date.fromisoformat(f)).days<=400): data=f; de_onde='fecho'   # o ano do número e o do fecho conferem
        ano=data[:4] if data else ano
        if ano and int(ano)<dpub.year-1 and not ok:
            f=data_do_fecho(n['mun'],n['uf'],corpo)
            if f[:4]>str(int(ano)+1) or re.search(r'(?i)\besta portaria\b|\bPORTARIA N[ºo°.]',corpo): K['ato recente que cita norma antiga']+=1; porque[n['cod']]='cita'; EX['antiga'].append((n['mun'],n['tit'],n['cod'],corpo[-160:])); continue
        if not ano:
            A={x[:4] for x in de.datas_do_fecho(corpo)|de.datas_do_fecho_isolado(corpo)}
            if len(A)==1 and 0<=dpub.year-int(min(A))<=1: ano=min(A); K['ano pelo fecho']+=1
        if not ano and curto and 0<=dpub.year-2000-int(curto[1])<=1: ano='20'+curto[1]
        if not ano and dpub.month>1 and n['num']: ano=str(dpub.year); obs.append('ano_obtido_de: "publicação"'); K['ano pela publicação']+=1
        if not ano and n['tipo']=='lei organica': K['citação da lei orgânica: não é norma']+=1; porque[n['cod']]='cita'; continue
        if not ano: K['sem ano: fica de fora']+=1; EX['sem ano'].append((n['mun'],n['tit'],n['cod'])); continue
        outra=[x for x in re.findall(r'(?m)^(?:PREFEITURA MUNICIPAL|MUNIC[ÍI]PIO|PREFEITURA|C[ÂA]MARA MUNICIPAL) D[AEO]S? ([^\n,.;:/–-]{3,40})$',corpo) if b.municipio_oficial(n['uf'],x) not in (None,n['mun'])]
        if outra: K['cita outra prefeitura em linha própria']+=1; EX['outra'].append((n['mun'],n['tit'],n['cod'],outra))
        arts=len(re.findall(r'(?m)^\W{0,3}Art(?:igo)?s?\b\.? ?\d',corpo)); manda=re.search(r'(?i)\b(?:decreta|resolve|promulg\w+|sancion\w+|fa[çc]o\s+saber|faz\s+saber|fa[çc]o\s+ciente|atribui[çc][õo]es|nome(?:ia|ar)|exoner\w+|conced\w+|design\w+|autoriza\w*|revog\w+|abr(?:e|ir)|aprova\w*|declara\w*|alter\w+|disp[õo]e|institu\w+|den[ou]m\w+|reconduz|homologa\w*|prorroga\w*|cria|regulament\w+|estabelec\w+|torna|convoca|inclui|acrescenta|fixa|aprovou|entrar[áa] em vigor)\b|D ?E ?C ?R ?E ?T ?A',corpo[len(n['tit']):])
        if n['tipo']=='lei organica' and arts<30: K['citação da lei orgânica: não é norma']+=1; porque[n['cod']]='cita'; continue
        so_ementa=re.search(r'(?i)afixad[oa] na [íi]ntegra',corpo)
        if so_ementa: obs.append('observacao_fonte: "O diário traz só a epígrafe e a ementa; diz que a íntegra está afixada na prefeitura."'); K['só a ementa na fonte']+=1
        if n.get('aviso') or not arts and not manda and re.search(r'(?i)[-–]\s*(?:abre|altera|institui|disp[õo]e|autoriza)\b',corpo[:200]) or not arts and n.get('ementa') and len(corpo)<len(n['tit'])+len(n['ementa'])+160:
            so_ementa=so_ementa or True
            if not any(x.startswith('observacao_fonte') for x in obs): obs.append('observacao_fonte: "O diário traz só a epígrafe e a ementa'+('; diz que o inteiro teor está no site do município."' if re.search(r'(?i)inteiro teor',corpo) else '."')); K['só a ementa no diário']+=1
        if not arts and not manda and not so_ementa and len(corpo)<700 and re.search(r'(?i)\bd[áa] outras provid[êe]ncias\b',corpo):   # "ltera a Lei nº 4.462, … e dá outras providências.", sem a primeira letra no próprio diário
            so_ementa=True; obs.append('observacao_fonte: "O diário traz só a epígrafe e a ementa."'); K['só a ementa no diário']+=1
        if not arts and not manda and not so_ementa: K['sem artigo nem comando: não é norma']+=1; porque[n['cod']]='cita'; EX['sem comando'].append((n['mun'],n['tit'],n['cod'],corpo[:160])); continue
        titulo=titulo_limpo(n['tit'],n['corpo'][0],n.get('ementa',''))
        if titulo!=n['tit']: K['título sem o pedaço cortado']+=1; EX['título'].append((n['tit'],titulo))
        pasta,nome=CANONICO[n['tipo']]; slug=slugify(f"{slugify(n['tipo'])}-{n['num'] or n['cod']}-{ano}-{n['cod']}")[:110]
        md=f"municipais/{n['uf']}/{slugify(normalizar_chave(n['mun']))[:60]}/{pasta}/{ano}/{slug}.md"
        cab=['---',f"titulo: {yaml_str(titulo)}",f"uf: {yaml_str(n['uf'])}",f"municipio: {yaml_str(n['mun'])}",f"tipo: {yaml_str(nome)}",f"numero: {yaml_str(n['num'])}",f"data: {data or yaml_str('')}"]
        if n.get('ementa'): obs.append(f"ementa: {yaml_str(n['ementa'])}"); K['com ementa']+=1
        if n.get('rotulo'): obs.append(f"publicado_como: {yaml_str(n['rotulo'])}"); K['publicada como '+n['rotulo']]+=1
        if n.get('no_diario'): obs.append(f"titulo_no_diario: {yaml_str(n['no_diario'])}"); K['epígrafe diferente do título do diário']+=1
        cab+=([f'data_obtida_de: "{de_onde}"'] if de_onde else [])+obs+[f"ano: {yaml_str(ano)}",'revogada: null',f'versao_texto: {yaml_str(versao)}','extrator: "geometria-colunas-v3"',f"sha256_pdf: {yaml_str(sha)}",
             f"publicacao: {yaml_str('Diário Oficial de '+dpub.strftime('%d/%m/%Y'))}",f"data_publicacao: {pub}",f"codigo_identificador: {yaml_str(n['cod'])}",f"fonte: {yaml_str(u)}",f"baixado_em: {HOJE}",'---','']
        destino[md]=('\n'.join(cab)+f"# {titulo}\n\n{corpo}\n",n)
    ident=collections.defaultdict(list)
    for md,(t,n) in destino.items(): ident[(n['tipo'],n['num'])].append(md)
    cods=v['codigos']
    for md,(t,n) in destino.items():
        K['atualiza no lugar' if md in velhos else 'caminho novo' if any(c==n['cod'] for c,_,_ in velhos.values()) else 'norma nova']+=1
        if md not in velhos and md in HEAD: K['COLISÃO']+=1
    for f,(cod,geo,(y,c)) in velhos.items():
        if f in destino: continue
        p=f.split('/'); tipo=[k for k,(pp,_) in CANONICO.items() if pp==p[3]]; num=campo(y,'numero').replace('.',''); mun=campo(y,'municipio')
        ig=[m for t in tipo for m in ident.get((t,num),[])]; mesmo=[m for m in ig if m.split('/')[2]==p[2]]; a=cods.get(cod)
        if any(n['cod']==cod for _,n in destino.values()): r='sai: o código é de outra norma, remontada'
        elif mesmo: r='sai: a mesma norma está remontada com outro código'
        elif a is None: r='fica: código ausente'
        elif a[4]: r='fica: página ambígua'
        elif geo: r='fica: já refeita pela geometria'
        elif ig: r='sai: a norma é de outra cidade, remontada nela'
        elif not a[2]: r='sai: o código é de ato que não é norma'
        elif a[5]=='consórcio': r='sai: ato de consórcio, que não é do município'
        elif a[5]: r='sai: extrato, anexo ou retificação'
        elif porque.get(cod): r='sai: o ato só cita a norma'
        else: r='?: outro motivo'
        K[r]+=1; EX[r].append((f,campo(y,'titulo'),a and a[:4],ig[:2])); (saem if r.startswith('sai') else guarda).append((f,r,mesmo or ig or [m for m,(_,n) in destino.items() if n['cod']==cod]))
    novos.update({m:t for m,(t,_) in destino.items()})
for k,n in K.most_common(): print(n,k)
random.seed(int(os.environ.get('SEM','1')))
for k in EX:
    if k.startswith('?') or k in ('antiga','outra','sem ano','sem comando','título') or 'não é norma' in k: print('---',k,len(EX[k])); print(*random.sample(EX[k],min(7,len(EX[k]))),sep='\n')
json.dump(dict(novos=novos,saem=saem,guarda=guarda),open(D+'/plano.json','w'),ensure_ascii=False)
if GRAVAR:
    for f,r,_ in saem:
        if os.path.exists(W+'/'+f): os.remove(W+'/'+f)
    for f,t in novos.items(): os.makedirs(os.path.dirname(W+'/'+f),exist_ok=True); open(W+'/'+f,'w',encoding='utf-8').write(t)
    R=[dict(arquivo=f,motivo=r[5:],destino=sorted(d)) for f,r,d in sorted(saem)]
    json.dump(R,open(W+'/municipais/_referencias/sigpub-remontagem.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('gravadas',len(novos),'retiradas',len(saem))
