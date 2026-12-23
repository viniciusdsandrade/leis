"""1. O texto de cada página dos diários da SIGPUB (PDFs em $SIGPUB_DIR/pdf), lido pela geometria.

A linha cheia, que encosta na margem direita da coluna, termina em \\x1e, e só o vão largo entre palavras, o de tabela, fica com três espaços:
com isso sigpub_montar.py remonta os parágrafos sem adivinhar. A página ambígua ou girada fica marcada em vez de derrubar o PDF inteiro.

O Word 2010 grava errada a tabela que liga cada desenho da fonte à letra (ToUnicode): letras viram espaço e somem, e as aspas “ ” saem como ― ‖.
A tabela certa está na própria fonte embutida no PDF; letras_certas a usa numa cópia, sem mudar o original. O PDF que passou pelo iLovePDF perdeu
essa tabela, mas guardou a numeração dos desenhos da Times New Roman, que é conhecida."""
import sys,json,os,glob,hashlib,inspect,io,re,struct,subprocess,tempfile,time,statistics
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); D=os.environ.get('SIGPUB_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','municipais','_fonte','sigpub')
import extrair_diario_municipal as e
def layout_sem_giro(pdf):
    """O layout de cada página, lendo a girada como se não fosse, e os números das giradas, que ficam ambíguas."""
    import pypdf
    giradas={n for n,p in enumerate(pypdf.PdfReader(pdf).pages,1) if p.rotation%360}
    if not giradas: return e.layout_vetorial(pdf),giradas
    antes=pypdf.PageObject.rotation; pypdf.PageObject.rotation=property(lambda s:0)
    try: return e.layout_vetorial(pdf),giradas
    finally: pypdf.PageObject.rotation=antes
DESENHO=hashlib.sha256((inspect.getsource(e.layout_vetorial)+repr(e.LAYOUTS_VERIFICADOS)).encode()).hexdigest()
def layout(pdf):
    """O mesmo, guardado em $SIGPUB_DIR/layout: ler o desenho das páginas é quase todo o tempo da extração."""
    s=f'{D}/layout/{os.path.basename(pdf)[:-4]}.json'
    if os.path.exists(s):
        x=json.load(open(s))
        if x['extrator']==DESENHO: return x['paginas'],set(x['giradas'])
    P,g=layout_sem_giro(pdf); os.makedirs(D+'/layout',exist_ok=True)
    json.dump(dict(extrator=DESENHO,paginas=P,giradas=sorted(g)),open(s+'.tmp','w')); os.replace(s+'.tmp',s); return P,g
# ---- a letra de cada desenho
def cmap_da_fonte(b):
    """{desenho: letras} da tabela cmap de um TrueType (formato 4, Unicode)."""
    T={b[12+16*i:16+16*i]:struct.unpack('>II',b[20+16*i:28+16*i]) for i in range(struct.unpack('>H',b[4:6])[0])}; M={}
    if b'cmap' not in T: return M
    o=T[b'cmap'][0]
    for i in range(struct.unpack('>H',b[o+2:o+4])[0]):
        plat,enc,off=struct.unpack('>HHI',b[o+4+8*i:o+12+8*i]); s=o+off
        if (plat,enc) not in ((3,1),(0,3),(0,1),(0,0)) or struct.unpack('>H',b[s:s+2])[0]!=4: continue
        n=struct.unpack('>H',b[s+6:s+8])[0]//2; L=lambda p:struct.unpack('>%dH'%n,b[p:p+2*n]); fim,ini,delta,ro=L(s+14),L(s+16+2*n),L(s+16+4*n),s+16+6*n; salto=L(ro)
        for k in range(n):
            for c in range(ini[k],min(fim[k],0xFFFE)+1):
                g=c+delta[k]
                if salto[k]: p=ro+2*k+salto[k]+2*(c-ini[k]); g=struct.unpack('>H',b[p:p+2])[0]; g=g and g+delta[k]
                if g&0xFFFF: M.setdefault(g&0xFFFF,set()).add(c)
    return M
def tounicode(t):
    """{código: texto} de um ToUnicode."""
    H=lambda x:int(x,16); X=lambda x:bytes.fromhex(x).decode('utf-16-be','replace'); M={}
    for bl in re.findall(r'beginbfchar(.*?)endbfchar',t,re.S): M.update({H(a):X(z) for a,z in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>',bl)})
    for bl in re.findall(r'beginbfrange(.*?)endbfrange',t,re.S):
        for a,z,l,u in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(?:\[(.*?)\]|<([0-9A-Fa-f]+)>)',bl,re.S):
            M.update({c:chr(H(u)+c-H(a)) for c in range(H(a),H(z)+1)} if u else {H(a)+i:X(x) for i,x in enumerate(re.findall(r'<([0-9A-Fa-f]+)>',l))})
    return M
ASPAS='―‖‗‘’„‟'
# os desenhos da Times New Roman da Microsoft seguem a ordem do Mac Roman, a partir do 3, sem o espaço inseparável
TIMES={n:{ord(c)} for n,c in enumerate(bytes([*range(0x20,0x7f),*range(0x80,0xca),*range(0xcb,0xd6)]).decode('mac_roman'),3)}
def sem_tabela(nome,U):
    """A tabela da Times New Roman, para a fonte embutida sem cmap, se a numeração dos desenhos é mesmo a dela."""
    iguais=sum(len(u)==1 and ord(u) in TIMES.get(c,()) for c,u in U.items())
    return {c:TIMES[c] for c in U if c in TIMES} if re.match(r'/(?:[A-Z]{6}\+)?Times New Roman',nome) and iguais>=.8*sum(c in TIMES for c in U) else {}
def tabela_certa(U,M):
    """O ToUnicode refeito com a fonte embutida, ou None se já está certo. Só valem duas correções: a letra que virou espaço e as aspas trocadas; se a
    fonte embutida discorda do ToUnicode em outra letra, a tabela dela é que foi mexida, e fica tudo como está."""
    certa=dict(U)
    for c,letras in M.items():
        u=U.get(c,' ')
        if len(u)>1 or ord(u) in letras: continue
        if u in ' \xa0' or u in ASPAS and min(letras) in (0x2018,0x2019,0x201c,0x201d): certa[c]=chr(min(letras))
        else: return None
    return certa if certa!=U else None
def letras_certas(pdf,copia):
    """O caminho do PDF a ler: o original ou, se alguma fonte tem a tabela errada, a cópia com as tabelas refeitas no fim (atualização incremental)."""
    import pypdf
    b=open(pdf,'rb').read(); r=pypdf.PdfReader(io.BytesIO(b)); novas={}; vistas=set()
    for p in r.pages:
        for f in fontes(p):
            if f.idnum in vistas: continue
            vistas.add(f.idnum); f=f.get_object()
            if f.get('/Subtype')!='/Type0' or f.get('/Encoding')!='/Identity-H' or '/ToUnicode' not in f: continue
            d=f['/DescendantFonts'][0].get_object(); fd=d['/FontDescriptor'].get_object()
            if d.get('/CIDToGIDMap')!='/Identity' or '/FontFile2' not in fd: continue
            U=tounicode(f['/ToUnicode'].get_object().get_data().decode('latin1')); M=cmap_da_fonte(fd['/FontFile2'].get_object().get_data()) or sem_tabela(str(f['/BaseFont']),U)
            T=tabela_certa(U,M) if M else None
            if T: novas[f.raw_get('/ToUnicode').idnum]=T
    if not novas: return pdf
    out=[b,b'\n']; pos=len(b)+1; xref=[]
    for i,T in sorted(novas.items()):
        L=[f"<{c:04X}> <{u.encode('utf-16-be').hex().upper()}>" for c,u in sorted(T.items())]
        s=('/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n'
           +''.join(f"{len(L[k:k+100])} beginbfchar\n"+'\n'.join(L[k:k+100])+'\nendbfchar\n' for k in range(0,len(L),100))+'endcmap\nend\nend').encode()
        o=b'%d 0 obj\n<</Length %d>>\nstream\n%s\nendstream\nendobj\n'%(i,len(s),s); xref.append(b'%d 1\n%010d 00000 n \n'%(i,pos)); pos+=len(o); out.append(o)
    raiz=r.trailer.raw_get('/Root'); antes=int(re.findall(rb'startxref\s+(\d+)',b)[-1])
    out.append(b'xref\n'+b''.join(xref)+b'trailer\n<</Size %d/Root %d %d R/Prev %d>>\nstartxref\n%d\n%%%%EOF\n'%(int(r.trailer['/Size']),raiz.idnum,raiz.generation,antes,pos))
    open(copia,'wb').write(b''.join(out)); return copia
def fontes(p):
    """As referências das fontes de uma página, também as dos formulários que ela desenha."""
    pilha=[p.get('/Resources')]; F=[]; vistos=set()
    while pilha:
        R=pilha.pop(); R=R.get_object() if R else {}
        if '/Font' in R: X=R['/Font'].get_object(); F+=[X.raw_get(k) for k in X if hasattr(X.raw_get(k),'idnum')]
        for k,x in (R['/XObject'].get_object().items() if '/XObject' in R else ()):
            i=getattr(R['/XObject'].get_object().raw_get(k),'idnum',None); x=x.get_object()
            if i not in vistos and x.get('/Subtype')=='/Form': vistos.add(i); pilha.append(x.get('/Resources'))
    return F
# ---- as linhas
NS='{http://www.w3.org/1999/xhtml}'; MARGEM={}
def mesma_linha(a,b):
    """a e b, dois pedaços, estão na mesma linha da página? A altura da palavra depende da fonte ("LEI N.º 7.809, … -" em negrito e "Institui o “Dia" ao
    lado começam a 1,9 ponto uma da outra), mas as duas se cobrem quase inteiras, e nenhuma palavra cai sobre outra."""
    A,B=((statistics.median(w[1] for w in l),statistics.median(w[3] for w in l)) for l in (a,b))
    if min(A[1],B[1])-max(A[0],B[0])<.6*min(A[1]-A[0],B[1]-B[0]): return False
    return all(p[2]<=q[0]+1 or q[2]<=p[0]+1 for p in a for q in b)
def linhas_palavras(palavras):
    linhas=[]
    for w in sorted(palavras,key=lambda w:(w[1],w[0])):
        if linhas and abs(linhas[-1][0]-w[1])<1.5: linhas[-1][1].append(w)
        else: linhas.append([w[1],[w]])
    juntas=[]
    for l in linhas:
        dona=next((x for x in reversed(juntas[-4:]) if mesma_linha(x[1],l[1])),None)
        if dona: dona[1].extend(l[1])
        else: juntas.append(l)
    linhas=juntas
    # sinal solto noutra fonte ("REDENTORA –") tem outra altura: volta à linha que o contém
    texto=[l for l in linhas if any(c.isalnum() for w in l[1] for c in w[4])]
    for l in linhas:
        if any(l is x for x in texto): continue
        meio_y=(l[1][0][1]+l[1][0][3])/2
        dona=next((x for x in texto if min(w[1] for w in x[1])<=meio_y<=max(w[3] for w in x[1])),None)
        if dona: dona[1].extend(l[1])
        else: texto.append(l)
    linhas=sorted(texto,key=lambda l:l[0]); out=[]
    for _,ws in linhas:
        ws.sort(key=lambda w:w[0]); vaos=[b[0]-a[2] for a,b in zip(ws,ws[1:])]; med=statistics.median(vaos) if vaos else 0
        t=ws[0][4]
        for a,b,v in zip(ws,ws[1:],vaos): t+=('   ' if v>14 and v>2.5*max(med,2) or v>45 else ' ')+b[4]
        largura=ws[-1][2]-ws[0][0]; meio=MARGEM['meio']
        lado='e' if ws[-1][2]<meio+5 else 'd' if ws[0][0]>meio-5 else 'i'
        out.append(t.strip()+('\x1e' if ws[-1][2]>=MARGEM[lado]-7 and largura>40 else ''))
    return '\n'.join(out)
e.linhas_palavras=linhas_palavras
def margens(el,largura):
    X={'e':[],'d':[],'i':[]}; meio=largura/2
    for l in el.iter(NS+'line'):
        a,b=float(l.attrib['xMin']),float(l.attrib['xMax']); X['e' if b<meio+5 else 'd' if a>meio-5 else 'i'].append(b)
    # a margem é o ponto onde mais linhas terminam
    m={'meio':meio}
    for k,v in X.items(): m[k]=max(v,key=lambda b:(sum(abs(b-c)<2 for c in v),b)) if v else largura
    return m
def um(pdf):
    s=f'{D}/paginas/{os.path.basename(pdf)[:-4]}.json'
    if os.path.exists(s): return None
    try: paginas,giradas=layout(pdf)
    except Exception as x: return pdf+' LAYOUT '+str(x)[:160]
    P=[]
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftotext','-bbox-layout','-enc','UTF-8',letras_certas(pdf,d+'/c.pdf'),d+'/t.html'],check=True,stderr=subprocess.DEVNULL); n=0
        for _,el in ET.iterparse(d+'/t.html',events=('end',)):
            if el.tag.endswith('}page'):
                n+=1
                try:
                    if n in giradas: raise RuntimeError('página girada')
                    MARGEM.clear(); MARGEM.update(margens(el,paginas[n-1]['largura'])); tx,da=e.texto_da_pagina(el,paginas[n-1]); P.append([tx,da['colunas'],None])
                except RuntimeError as x: P.append([' '.join(w.text or '' for w in el.iter(NS+'word')),0,str(x)])
                el.clear()
    json.dump(P,open(s+'.tmp','w'),ensure_ascii=False); os.replace(s+'.tmp',s)
if __name__=='__main__':
    L=sorted(glob.glob(D+'/pdf/*.pdf')); t=time.time(); os.makedirs(D+'/paginas',exist_ok=True)
    if len(sys.argv)>1: L=L[:int(sys.argv[1])]
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(um,L):
            if r: print(r,flush=True)
    print('FIM-EXTRAIR',len(glob.glob(D+'/paginas/*.json')),f'{time.time()-t:.0f}s',flush=True)
