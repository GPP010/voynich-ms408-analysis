"""Seccion 14, parte 3: Naibbe encadenada frente a rejilla por secciones. Generacion renglon a renglon y ajuste cruzado por pliegos (3 partes)."""
import marcador13 as M13, modelos13 as Q13
from piezas14 import *
from modelos13 import _P,_S
from marcador13 import SUB,CLARO,SINTOPE,ver,INT,todo,media
import pickle,sys
SEC={'A':['H1','P1'],'B':['H2','B2','S3']}
def corpus(v,dud='espacio'): return [l for l in voynich(v,'todo',dud) if l['sec'] in SEC[v]]
def partes(seed=14):
    """cada pliego en una de 3 partes, repartido dentro de cada seccion y mano"""
    o={};r=random.Random(seed)
    for v in 'AB':
        for s in SEC[v]:
            f=sorted({l['fold'] for l in corpus(v) if l['sec']==s});r.shuffle(f)
            for i,x in enumerate(f):o[v,s,x]=i%3
    return o
PAR=partes()
def lados(v,k): L=corpus(v);return [l for l in L if PAR[v,l['sec'],l['fold']]!=k],[l for l in L if PAR[v,l['sec'],l['fold']]==k]
molde_=lambda L:[dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],n=len(l['ws'])) for l in L]
def pmi(ws): o,_=oe(Counter(p for w in ws for p in zip(w,w[1:])));return {k:v[0]/v[1] for k,v in o.items() if v[1]>=1}
def rara(T,a,b): return T.get((a,b),0.)<1      # pareja que dentro de palabra sale menos de lo esperado (o nunca)
# --- fuentes reales para Naibbe
LAT={'A':dict(H1='plinio',P1='celso5'),'B':dict(H2='celso2',B2='celso7',S3='celso4')};ORD=[('A','H1'),('A','P1'),('B','H2'),('B','B2'),('B','S3')]
def letras(lg,v,s,seed):
    if lg=='lat':t=''.join(obra(LAT[v][s]));d=seed*3001%len(t);return t[d:]+t[:d]
    t=''.join(obra('cocina'));n=[sum(len(l['ws']) for l in corpus(a) if l['sec']==b) for a,b in ORD];i=ORD.index((v,s));a=int(len(t)*sum(n[:i])/sum(n));b=int(len(t)*sum(n[:i+1])/sum(n));z=t[a:b];d=seed*701%len(z);return z[d:]+z[:d]
nrm=lambda t:re.sub('k','c',t.replace('w','uu').replace('j','i'))
def baraja(pesos,r):
    m=[]
    def f():
        nonlocal m
        if not m:m=[t for t,k in zip(TAB,pesos) for _ in range(k)];r.shuffle(m)
        return m.pop()
    return f
CLASE={'y':0,'n':1,'r':2,'l':3,'o':4,'s':5,'m':5}      # regla del puntero: el signo final dice que tabla toca (6 clases, 6 tablas)
def naibbe_cad(mo,txt,r,pesos,k=0,arr=0,c=0.,perm=None,T=None):
    """k: si la union con el final anterior es rara dentro de palabra, se saca otra carta, hasta k veces. arr: el renglon empieza siempre por la tabla alpha.
    c: en vez de carta, con probabilidad c la tabla la señala el signo final anterior. El mensaje no cambia: solo que homofono se usa."""
    txt=nrm(txt);carta=baraja(pesos,r);i=0;o=[];perm=perm or list(range(6))
    for l in mo:
        ws=[];pv=None
        for j in range(l['n']):
            if i>=len(txt)-2:i=0
            uno=r.random()<17/36;fija=None
            if j==0 and arr:fija='alpha'
            elif pv and c and r.random()<c:fija=TAB[perm[CLASE.get(pv,5)]]
            for q in range(1+k):
                for _ in range(200):
                    t=fija if fija and q==0 else carta()
                    if uno:w=COD[f'unigram_{t}_{txt[i]}'];break
                    w=_P[t,txt[i]]+_S[carta(),txt[i+1]]
                    if w not in UNI and CAT[w]==1:break
                    if fija:t=fija=None
                w=compact(w)
                if pv is None or not k or not rara(T,pv,w[0]):break
            i+=1 if uno else 2;ws.append(w);pv=w[-1]
        o.append(ws)
    return o
def pesos_sec(ws,txt):
    """EM: peso de las 6 tablas que mejor explica las palabras de una seccion que Naibbe puede escribir (6 numeros por seccion)"""
    txt=nrm(txt)[:20000];f=Counter(txt);g=Counter(zip(txt,txt[1:]));n=len(txt);A=defaultdict(list)
    for t in range(6):
        for a in f:A[compact(COD[f'unigram_{TAB[t]}_{a}'])].append((t,-1,17/36*f[a]/n))
    pre=[[(compact(_P[TAB[t],a]) if 0 else _P[TAB[t],a]) for a in 'abcdefghijklmnopqrstuvwxyz'] for t in range(6)];al='abcdefghijklmnopqrstuvwxyz'
    for (a,b),m in g.items():
        for t in range(6):
            for u in range(6):A[compact((_P[TAB[t],a] or '')+(_S[TAB[u],b] or ''))].append((t,u,19/36*m/n))
    C=[(A[w],k) for w,k in Counter(ws).items() if w in A];p=np.ones(6)/6
    for _ in range(40):
        z=np.zeros(6)
        for L,k in C:
            q=[p[t]*(p[u] if u>=0 else 1)*x for t,u,x in L];s=sum(q)
            for (t,u,_),y in zip(L,q):
                z[t]+=k*y/s
                if u>=0:z[u]+=k*y/s
        p=z/z.sum()
    c=np.maximum(1,np.round(78*p)).astype(int);return list(c),sum(k for _,k in C)/len(ws)
def rejilla_cad(mo,ws,r,fil=300,tramo=20,k=0,arr=0,top=20):
    """tabla de prefijo, centro y final con filas sacadas de ws; la rejilla baja fila a fila y se recoloca cada `tramo`. k: si la union es rara, se salta a la fila siguiente, hasta k veces. arr: el renglon empieza en una de las `top` primeras filas"""
    P=[eva(w) for w in r.sample(ws,min(fil,len(ws)))];n=len(P);T=pmi([''.join(p) for p in P]);d1=d2=i=u=0;o=[];u=tramo
    for l in mo:
        x=[];pv=None
        for j in range(l['n']):
            if u>=tramo:d1,d2,i=(r.randrange(n) for _ in range(3));u=0
            a=r.randrange(min(top,n)) if j==0 and arr else i
            for q in range(1+k):
                w=''
                while not w:w=P[a%n][0]+P[(a+d1)%n][1]+P[(a+d2)%n][2];a+=1
                if pv is None or not k or not rara(T,pv,w[0]):break
            if not(j==0 and arr):i=a
            u+=1;x.append(w);pv=w[-1]
        o.append(x)
    return o
def bolsa(mo,ws,r,k=0):
    T=pmi(ws);o=[]
    for l in mo:
        x=[];pv=None
        for j in range(l['n']):
            for q in range(1+k):
                w=r.choice(ws)
                if pv is None or not k or not rara(T,pv,w[0]):break
            x.append(w);pv=w[-1]
        o.append(x)
    return o
def hazp(m,lg,v,k_,seed,donde='prueba',**par):
    """texto del modelo m para la parte k_ (parametros y tablas sacados de las otras dos). donde='ajuste': sobre los propios pliegos de ajuste"""
    tr,te=lados(v,k_);L=te if donde=='prueba' else tr;r=random.Random(f'{m}{lg}{v}{k_}{seed}{donde}');mo=molde_(L);o=[None]*len(mo);todas=[w for l in tr for w in l['ws'] if ok(w)]
    for s in SEC[v]:
        ix=[i for i,l in enumerate(mo) if l['sec']==s];ms=[mo[i] for i in ix];ws=[w for l in tr if l['sec']==s for w in l['ws'] if ok(w)]
        if m[0]=='N':
            tx=letras(lg,v,s,seed);n=len(tx)*k_//3;tx=tx[n:]+tx[:n];pe=pesos_sec(ws,tx)[0] if m.endswith('s') else BAR[v];T=pmi(naibbe_orig(tx[:9000],random.Random(1),v));z=naibbe_cad(ms,tx,r,pe,T=T,**par)
        elif m[0]=='R':
            if m.endswith('s'):z=rejilla_cad(ms,ws,r,**par)
            else:
                if s==SEC[v][0]:fij=r.sample(todas,min(par.get('fil',300),len(todas)))
                z=rejilla_cad(ms,fij,r,**par)
        elif m[0]=='V':z=bolsa(ms,ws if m.endswith('s') else todas,r,**par)
        for i,x in zip(ix,z):o[i]=x
    return [dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=x,du=[False]*len(x)) for l,x in zip(mo,o)],tr
def capa_cv(L,tr,v,r):
    a=Q13.voynich;Q13._cp.pop(v,None);Q13.voynich=lambda *_:tr
    try:return Q13.capa(L,v,r,True)
    finally:Q13.voynich=a;Q13._cp.pop(v,None)
def cruzado(m,lg,seed,par,capa=False):
    """par: {parte: parametros}. Une las tres partes de prueba en un texto completo"""
    o=[]
    for v in 'AB':
        z=[]
        for k in range(3):
            L,tr=hazp(m,lg,v,k,seed,**par[k]);z+=capa_cv(L,tr,v,random.Random(f'c{m}{seed}{k}')) if capa else L
        o.append(z)
    return o
def secB2(LB,seed=0): return seccion([l for l in LB if l['sec']!='S3'],random.Random(seed))
def mide14(LA,LB,seed=0): m=todo(LA,LB,seed);m['B']['_secm2']=secB2(LB,seed);return m
# --- referencia: objetivo, cero y tolerancia por remuestreo de pliegos dentro de seccion
def remuestra(v,i):
    r=random.Random(1400+i);g=defaultdict(lambda:defaultdict(list));[g[l['sec']][l['fold']].append(l) for l in corpus(v)];o=[]
    for s in g:
        for j,f in enumerate(r.choices(sorted(g[s]),k=len(g[s]))):o+=[{**l,'page':f"{l['page']}_{j}",'fold':f'{f}_{j}'} for l in g[s][f]]
    return o
def claro14(lg,seed):
    o=[]
    for v in 'AB':
        mo=[{**l,'n':l['n']} for l in molde_(corpus(v))]
        def fl(s,v=v):
            n={'H':'H','P':'P','B':'B','S':'S'}[s];t=obra(next(LAT[v][q] for q in SEC[v] if q[0]==s)) if lg=='lat' else claro('ita',v,seed)(n);d=seed*701%len(t);return t[d:]+t[:d]
        o.append(rellena(mo,fl))
    return o
def puntos(M,V,R):
    """huellas 1-7 segun el protocolo 13, sin las submedidas que no distinguen al Voynich de su cero"""
    P={};
    for v,ks in(('A',[k for h in SUB for k in SUB[h]]),('B',[k for h in SUB for k in SUB[h]]),('AB',['comun','div'])):
        for k in ks:
            z=R['cero'][v][k];d=V[v][k]-z;tol=max(1.96*R['se'][v][k],.15*abs(d));x=M[v][k]
            if (v,k) not in R['inf']:continue
            p=(x-z)/d if d else float('nan');P[v,k]=float('nan') if x!=x else 1. if abs(x-V[v][k])<=tol or(k in SINTOPE and p>=1) else .5 if .5<=p<=1.5 else 0.
    H_={h:[P[v,k] for v in 'AB' for k in SUB[h] if (v,k) in P] for h in SUB};H_[6]=[P['AB',k] for k in('comun','div') if ('AB',k) in P];return P,{h:float(np.nanmean(H_[h])) if H_[h] else float('nan') for h in range(1,8)}
def desajuste(M,V,R):
    z=[]
    for (v,k) in R['inf']:
        d=V[v][k]-R['cero'][v][k];p=(M[v][k]-R['cero'][v][k])/d;z.append(1. if p!=p else 0. if k in SINTOPE and p>1 else min(abs(p-1),1))
    return float(np.mean(z))
