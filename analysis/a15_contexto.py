"""Predice la variante (y=1) con la misma raiz a partir de bloques de contexto separados.
SEC seccion+mano | POS maquetacion (posicion en linea y parrafo) | UNION signo pegado (fin de la anterior, inicio de la siguiente)
LEX resto de la palabra vecina | DIST palabras a distancia 2. Regresion logistica L2 fija, validacion cruzada por pliegos/bloques.
Unidad: % de la incertidumbre que queda tras conocer la raiz que elimina cada bloque, en datos no vistos."""
import os; os.environ['VECLIB_MAXIMUM_THREADS']='1'
from voy import *; from collections import Counter,defaultdict; from multiprocessing import Pool
import numpy as np, random, math, json, sys
BL=['SEC','POS','UNION','LEX','DIST']
# ---------- textos como lista de lineas: dict(page,fold,sec,par0,parN,ws)
def voy_lineas(lang='B'):
    t,meta=load(); L=[];last=None
    for x in t:
        if x.unit!='P' or x.lang!=lang: continue
        if (x.page,x.line)!=last:
            v=meta[x.page]; L.append(dict(page=x.page,fold=v['Q']+v.get('B','?'),sec=x.sec+x.hand,ini=x.parstart,ws=[])); last=(x.page,x.line)
        L[-1]['ws'].append(compact(x.w))
    for i,l in enumerate(L): l['fin']=i+1==len(L) or L[i+1]['ini'] or L[i+1]['page']!=l['page']
    return L
def ctl_lineas(name):
    t=open(os.path.join(D,FILES[name]),encoding='utf-8-sig').read(); a=re.search(r'\*\*\* ?START[^\n]*\n',t);b=re.search(r'\*\*\* ?END',t); t=t[a.end():b.start()]
    out=[];ini=True;n=0
    for ln in t.split('\n')[200:]:
        s=unicodedata.normalize('NFD',ln.lower());s=''.join(c for c in s if not unicodedata.combining(c))
        if name=='Latin': s=s.replace('j','i').replace('v','u')
        w=re.findall(r'[a-z]+',s)
        if not w: ini=True; 
        else: out.append(dict(page=n//30,fold=n//90,sec='x',ini=ini,ws=w)); ini=False;n+=1
    for i,l in enumerate(out): l['fin']=i+1==len(out) or out[i+1]['ini']
    return out
# ---------- pares: funcion palabra -> (raiz,y) o None
def suf(a,b): return lambda w:(w[:-len(a)],0) if w.endswith(a) and len(w)>len(a) else (w[:-len(b)],1) if w.endswith(b) and len(w)>len(b) else None
def dpre(w): return (w[1:],1) if w[0]=='d' and len(w)>1 else (w,0)
def en(st,f): return lambda w:(lambda r:r if r and r[0] in st else None)(f(w))
def eufon(w):   # e/ed, a/ad, o/od, ne/ned... italiano
    return (w[:-1],1) if w in('ed','ad','od','ched') else (w,0) if w in('e','a','o','che') else None
def apoc(w):    # amor/amore, son/sono, ben/bene
    return (w,0) if len(w)>2 and w[-1] in 'rln' else (w[:-1],1) if len(w)>3 and w[-1] in 'eo' and w[-2] in 'rln' else None
def latprep(w): return {'a':('ab',0),'ab':('ab',1),'e':('ex',0),'ex':('ex',1),'ac':('ac',0),'atque':('ac',1)}.get(w)
# ---------- cifra simulada sobre Dante: la terminacion -a se cifra con dos homofonos
def cifra(modo):
    r=random.Random(9);L=ctl_lineas('Italiano');k=0;o=[]
    for l in L:
        ws=[]
        for i,w in enumerate(l['ws']):
            if len(w)>2 and w[-1]=='a':
                if modo=='azar': y=r.random()<.5
                elif modo=='turno': k+=1;y=k%2
                else: y=(l['ws'][i+1][0] in 'aeioclmp' if i+1<len(l['ws']) else r.random()<.5) if r.random()<.75 else r.random()<.5
                w=w[:-1]+('9' if y else '8')
            ws.append(w)
        o.append({**l,'ws':ws})
    return o
# ---------- extraccion
def extrae(L,f,interior,maxn=None,minr=3):
    T=[]
    for i,l in enumerate(L):
        ws=l['ws'];n=len(ws)
        for j,w in enumerate(ws):
            if '?' in w: continue
            z=f(w)
            if z is None: continue
            if interior and not(0<j<n-1): continue
            g=lambda k:ws[k] if 0<=k<n else '#'
            p,q=g(j-1),g(j+1)
            T.append(dict(st=z[0],y=z[1],page=l['page'],fold=l['fold'],pc=(min(j,2),min(n-1-j,2)),pre=p,post=q,
              SEC=['s'+l['sec'],'S'+l['sec'][0]],POS=[f'j{min(j,3)}',f'f{min(n-1-j,3)}',f'r{int(4*j/max(1,n-1))}',f'I{l["ini"]}',f'F{l["fin"]}',f'I{l["ini"]}j{min(j,1)}',f'n{min(n//3,4)}'],
              V=(p,q,g(j-2),g(j+2))))
    def filt(T):
        c=defaultdict(Counter)
        for x in T:c[x['st']][x['y']]+=1
        return [x for x in T if min(c[x['st']][0],c[x['st']][1])>=minr]
    T=filt(T)
    if maxn and len(T)>maxn: T=filt(random.Random(3).sample(T,maxn))   # muestra al azar: no favorece las primeras paginas
    return T
def vec(V):
    p,q,p2,q2=V
    return dict(UNION=['a'+p[-1],'b'+q[0]],LEX=['c'+p[-2:],'d'+p[-3:],'e'+p,'g'+p[0],'h'+q[:2],'i'+q[-1],'k'+q[-2:],'l'+q[-3:],'m'+q],DIST=['n'+p2[-1],'o'+p2[-2:],'p'+q2[0],'q'+q2[-2:]])
def X(T,bl,V=None):
    F=[]
    for i,x in enumerate(T):
        v=vec(V[i] if V else x['V']); r=['R'+x['st']]
        for b in bl: r+=[b+u for u in (x[b] if b in('SEC','POS') else v[b])]
        F.append(r)
    c=Counter(u for r in F for u in r); ix={}
    for u,n in c.items():
        if n>=12 or u[0]=='R': ix[u]=len(ix)
    M=np.zeros((len(T),len(ix)+1)); M[:,-1]=1
    for i,r in enumerate(F):
        for u in r:
            if u in ix: M[i,ix[u]]=1
    lam=np.full(len(ix)+1,4.); 
    for u,i in ix.items():
        if u[0]=='R': lam[i]=1.
    lam[-1]=.01; return M,lam
def folds(T,k=6):
    c=Counter(x['fold'] for x in T); load_=[0]*k; a={}
    for f,n in c.most_common(): i=load_.index(min(load_)); a[f]=i; load_[i]+=n
    return np.array([a[x['fold']] for x in T])
def cv(T,bl,fo,V=None,ret=False):
    M,lam=X(T,bl,V); y=np.array([x['y'] for x in T],float); P=np.zeros(len(T))
    for k in range(fo.max()+1):
        tr=fo!=k; A=M[tr];b=np.zeros(M.shape[1])
        for _ in range(5):
            p=1/(1+np.exp(-A@b)); W=p*(1-p)+1e-4; g=A.T@(y[tr]-p)-lam*b; b=b+np.linalg.solve((A*W[:,None]).T@A+np.diag(lam),g)
        P[~tr]=1/(1+np.exp(-M[~tr]@b))
    P=np.clip(P,1e-4,1-1e-4); l=-np.mean(y*np.log2(P)+(1-y)*np.log2(1-P))
    return (l,P,y) if ret else l
def auc_raiz(T,P,y):  # dentro de la misma raiz: prob. de ordenar bien un par
    d=defaultdict(lambda:([],[]))
    for x,p,v in zip(T,P,y): d[x['st']][int(v)].append(p)
    a=n=0
    for z,o in d.values():
        z,o=np.array(z),np.array(o)
        if len(z) and len(o): a+=(o[:,None]>z[None]).sum()+.5*(o[:,None]==z[None]).sum(); n+=len(z)*len(o)
    return a/n
def perm(T,r):   # intercambia las vecinas entre fichas de la misma pagina y misma zona de linea
    d=defaultdict(list)
    for i,x in enumerate(T): d[x['page'],x['pc']].append(i)
    V=[None]*len(T)
    for ix in d.values():
        jx=ix[:];r.shuffle(jx)
        for i,j in zip(ix,jx): V[i]=T[j]['V']
    return V
def datos():
    B=voy_lineas(); I=ctl_lineas('Italiano'); La=ctl_lineas('Latin'); A=voy_lineas('A')
    return {'VOY B: raiz+ol / raiz+edy':(B,suf('ol','edy')),'VOY B: solo ch,sh (chol/chedy, shol/shedy)':(B,en(('C','S'),suf('ol','edy'))),
     'VOY B: X / dX (todas)':(B,dpre),'VOY B: aiin/daiin, ain/dain':(B,en(('aiin','ain'),dpre)),'VOY A: X / dX (todas)':(A,dpre),
     'ITAL gramatica: -o / -a':(I,suf('o','a')),'ITAL gramatica: -o / -i':(I,suf('o','i')),'ITAL union: e/ed a/ad o/od':(I,eufon),'ITAL union: amor/amore':(I,apoc),
     'LAT gramatica: -us / -um':(La,suf('us','um')),'LAT gramatica: -um / -o':(La,suf('um','o')),'LAT union: a/ab e/ex ac/atque':(La,latprep),
     'CIFRA homofonos al azar':(cifra('azar'),suf('8','9')),'CIFRA homofonos por turno':(cifra('turno'),suf('8','9')),'CIFRA homofonos segun signo sig.':(cifra('union'),suf('8','9'))}
def job(n):
    L,f=datos()[n]; N=1500; o={'n':n}
    F=extrae(L,f,False,2400); fo=folds(F); H0=cv(F,[],fo); g=lambda bl:100*(1-cv(F,bl,fo)/H0)
    o['full']=dict(n=len(F),SEC=g(['SEC']),POS=g(['POS']),SECPOS=g(['SEC','POS']))
    T=extrae(L,f,True,N); fo=folds(T); y=[x['y'] for x in T]; h0=cv(T,[],fo); o.update(N=len(T),raices=len({x['st'] for x in T}),p1=sum(y)/len(y),h0=h0)
    G=lambda bl,V=None:100*(1-cv(T,bl,fo,V)/h0)
    o['solo']={b:G([b]) for b in BL}; ac=[];pv=0;o['acum']={}
    for b in BL: ac=ac+[b]; v=G(ac); o['acum'][b]=v-pv; pv=v
    o['total']=pv; _,P,yy=cv(T,BL,fo,ret=True); o['auc']=auc_raiz(T,P,yy); _,P,yy=cv(T,['SEC','POS'],fo,ret=True); o['auc_maq']=auc_raiz(T,P,yy)
    o['pos_tras_vecinas']=pv-G(['SEC','UNION','LEX','DIST'])
    r=random.Random(1); base=['SEC','POS']; ob=G(base+['UNION','LEX','DIST'])-G(base); z=[]
    for _ in range(39): z.append(G(base+['UNION','LEX','DIST'],perm(T,r))-G(base))
    o['vecinas']=ob;o['vecinas_nulo']=(float(np.mean(z)),float(np.max(z)));o['p']=(1+sum(q>=ob for q in z))/40
    return o
if __name__=='__main__':
    ns=list(datos())
    R=[job(n) for n in ns]   # en serie: en paralelo la libreria de algebra se bloquea a si misma
    json.dump(R,open('r15.json','w'),indent=1)
    print('% de incertidumbre eliminada en datos no vistos. Interior de linea (con palabra a ambos lados); bloques acumulados en este orden')
    print(f"{'':46s} {'n':>5} {'raic':>4} {'%y':>3} |"+''.join(f'{b:>7}' for b in BL)+f" | {'total':>6} {'AUC':>5} {'AUCmaq':>6} | vecinas  nulo(max)     p | POS tras vecinas")
    for o in R: print(f"{o['n']:46s} {o['N']:5d} {o['raices']:4d} {100*o['p1']:3.0f} |"+''.join(f"{o['acum'][b]:7.1f}" for b in BL)+f" | {o['total']:6.1f} {o['auc']:5.2f} {o['auc_maq']:6.2f} | {o['vecinas']:6.1f}  {o['vecinas_nulo'][0]:5.1f}({o['vecinas_nulo'][1]:4.1f}) {o['p']:.3f} | {o['pos_tras_vecinas']:5.1f}")
    print('\nCada bloque por si solo (interior)'); 
    for o in R: print(f"{o['n']:46s}"+''.join(f"{b:>6}{o['solo'][b]:6.1f}" for b in BL))
    print('\nTodas las posiciones, incluidos bordes de linea: solo maquetacion y seccion')
    for o in R: print(f"{o['n']:46s} n={o['full']['n']:5d} SEC {o['full']['SEC']:5.1f}  POS {o['full']['POS']:5.1f}  SEC+POS {o['full']['SECPOS']:5.1f}")
