"""0. A lista dos diários da SIGPUB que deram as normas municipais do último commit ($SIGPUB_DIR/lista.json) e os PDFs deles ($SIGPUB_DIR/pdf).

Retomável: o PDF já baixado não é pedido de novo. Segue o robots.txt do host, com um pedido por segundo. Depois, na ordem: sigpub_extrair.py,
sigpub_montar.py e sigpub_trocar.py (este só relata; grava com --gravar)."""
import collections,hashlib,json,os,re,subprocess,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); D=os.environ.get('SIGPUB_DIR') or os.path.join(W,'municipais','_fonte','sigpub'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from robots_txt import RedeConformeRobots
def git(*a,**k): return subprocess.run(['git','-C',W,*a],capture_output=True,**k).stdout
def lista():
    """{endereço do diário: [(arquivo, código identificador, já lido pela geometria)]}"""
    L=[x[5:] for x in git('-c','core.quotepath=off','grep','-l','voxtecnologia','HEAD','--','municipais/*.md').decode().split('\n') if x and '/_' not in x]
    b=git('cat-file','--batch',input=''.join(f'HEAD:{x}\n' for x in L).encode()); i=0; P=collections.defaultdict(list)
    for f in L:
        j=b.index(b'\n',i); n=int(b[i:j].split()[-1]); y=b[j+1:j+1+n].decode().split('\n---\n')[0]; i=j+2+n; campo=lambda k:(re.search(rf'\n{k}: "?([^"\n]*)',y) or [0,''])[1]
        P[campo('fonte')].append((f,campo('codigo_identificador'),'extrator:' in y))
    return P
if __name__=='__main__':
    os.makedirs(D+'/pdf',exist_ok=True); P=lista(); json.dump(P,open(D+'/lista.json','w'),ensure_ascii=False,indent=0); print(sum(map(len,P.values())),'normas em',len(P),'diários')
    rede,ok=RedeConformeRobots(1),0
    for n,u in enumerate(sorted(P),1):
        p=f'{D}/pdf/{hashlib.sha256(u.encode()).hexdigest()[:20]}.pdf'
        if not os.path.exists(p):
            try: st,b,_=rede.get(u,timeout=200)
            except Exception as e: print('ERRO',repr(e)[:160],u,flush=True); continue
            if st!=200 or not b.startswith(b'%PDF'): print('FALHA',st,len(b),u,flush=True); continue
            open(p+'.tmp','wb').write(b); os.replace(p+'.tmp',p)
        ok+=1
        if n%25==0: print(n,'de',len(P),flush=True)
    print('PDFs prontos',ok,'de',len(P))
