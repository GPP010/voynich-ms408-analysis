"""Seccion 13: las 7 huellas, definidas de forma generica (valen para cualquier alfabeto).
Un texto = lista de renglones dict(page,fold,sec,ini,ws,du). mide(L) -> dict; mide_ab(LA,LB) -> huella 6."""
import os;os.environ['SIN_CORTES']='1';[os.environ.setdefault(k,'1') for k in('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS')]
from textos import *
from a17_espacios import huecos,pred,pct
import json,numpy as np
RES=set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'reserva13.json')))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'reserva13.json')) else set()
def H(c): n=sum(c.values());return -sum(v/n*math.log2(v/n) for v in c.values() if v)
def limpia(L):
    o=[]
    for l in L:
        k=[i for i,w in enumerate(l['ws']) if w]
        if k:o.append({**l,'ws':[l['ws'][i] for i in k],'du':[l['du'][i] for i in k]})
    return o
def voynich(lang,parte,dud='espacio'):
    """parte: 'aj' ajuste, 're' reserva, 'todo'. dud='union': las palabras separadas por espacio dudoso se unen"""
    L=[l for l in voy_sin(lang) if l['sec'][0] in 'HPBS' and (parte=='todo' or ((lang+':'+l['fold']) in RES)==(parte=='re'))]
    if dud=='union':
        o=[]
        for l in L:
            ws=[]
            for w,d in zip(l['ws'],l['du']):
                if d and ws:ws[-1]+=w
                else:ws.append(w)
            o.append({**l,'ws':ws,'du':[False]*len(ws)})
        L=o
    return L
ok=lambda w:'?' not in w
def h2(L):
    U=Counter();B=Counter()
    for l in L:
        s=' '+' '.join(l['ws'])+' '
        for a,b in zip(s,s[1:]):
            if a!='?' and b!='?':B[a,b]+=1;U[a]+=1
    return H(B)-H(U)
def rigidez(L):
    j=Counter((c,'i' if i==0 else 'f' if i==len(w)-1 else 'm') for l in L for w in l['ws'] if len(w)>2 and ok(w) for i,c in enumerate(w));a=Counter();b=Counter()
    for (x,y),v in j.items():a[x]+=v;b[y]+=v
    return H(a)+H(b)-H(j)
def internos(L):
    C=Counter()
    for l in L:
        for w in l['ws']:
            if ok(w):C.update(zip(w,w[1:]))
    return C
def oe(C):
    a,b=Counter(),Counter()
    for (x,y),n in C.items():a[x]+=n;b[y]+=n
    N=sum(C.values());return {(x,y):(C.get((x,y),0),a[x]*b[y]/N) for x in a for y in b},N
def rk(x):
    x=np.asarray(x,float);u,i,c=np.unique(x,return_inverse=True,return_counts=True);e=np.cumsum(c);return ((e-c+1+e)/2)[i]
def rho(x,y): return float(np.corrcoef(rk(x),rk(y))[0,1]) if len(x)>4 else float('nan')
lo=lambda t:math.log2((t[0]+.5)/(t[1]+.5))
def externos(L):
    F=Counter()
    for l in L:
        for i in range(1,len(l['ws'])):
            if ok(l['ws'][i-1]) and ok(l['ws'][i]) and not l['du'][i]:F[l['ws'][i-1][-1],l['ws'][i][0]]+=1
    return F
def rho_io(L,m=5):
    f,_=oe(externos(L));i,_=oe(internos(L));k=[z for z in f if z in i and f[z][1]>=m and i[z][1]>=m];return rho([lo(f[z]) for z in k],[lo(i[z]) for z in k])
def prohibida(L):
    """masa esperada de los pares internos (esperado>=5) que casi no aparecen (obs < 10 % de lo esperado)"""
    o,N=oe(internos(L));k=[v for v in o.values() if v[1]>=5];return sum(e for n,e in k if n<.1*e)/sum(e for _,e in k)
def mi(P): return H(Counter(a for a,_ in P))+H(Counter(b for _,b in P))-H(Counter(P))
def mi_net(P,g,r,n=6):
    """informacion mutua menos la de barajar el segundo elemento dentro de grupo"""
    G=defaultdict(list);[G[x].append(i) for i,x in enumerate(g)];o=mi(P);z=[]
    for _ in range(n):
        b=[q[1] for q in P]
        for ix in G.values():
            v=[b[i] for i in ix];r.shuffle(v)
            for i,x in zip(ix,v):b[i]=x
        z.append(mi([(a,x) for (a,_),x in zip(P,b)]))
    return o-sum(z)/n
def union(L,r): # final de palabra -> inicio de la siguiente, bits netos
    P=[];g=[]
    for l in L:
        for i in range(1,len(l['ws'])):
            if ok(l['ws'][i-1]) and ok(l['ws'][i]) and not l['du'][i]:P.append((l['ws'][i-1][-1],l['ws'][i][0]));g.append(l['page'])
    return mi_net(P,g,r)
def opcional(L,nmin=40):
    """signos iniciales optativos: todas las parejas xw / w que existen (>=5 cada una). % de incertidumbre de 'lleva x-' que quita el final de la palabra anterior, corregido por grados de libertad, media ponderada por casos"""
    V=Counter(w for l in L for w in l['ws'] if ok(w));num=den=0;h=lambda v:0 if min(v)==0 else H(Counter({0:v[0],1:v[1]}))
    P=[(l['ws'][i-1][-1],l['ws'][i]) for l in L for i in range(1,len(l['ws'])) if ok(l['ws'][i-1]) and ok(l['ws'][i]) and not l['du'][i]]
    for x in sorted({w[0] for w in V}):
        T={w for w in V if len(w)>=2 and V[w]>=5 and V.get(x+w,0)>=5};I=defaultdict(lambda:[0,0])
        if not T:continue
        for f,w in P:
            if w[0]==x and w[1:] in T:I[f][1]+=1
            elif w in T:I[f][0]+=1
        n=sum(map(sum,I.values()));t=[sum(v[0] for v in I.values()),sum(v[1] for v in I.values())]
        if n<nmin or min(t)<10:continue
        k=len(I);num+=n*h(t)-sum(sum(v)*h(v) for v in I.values())-(k-1)/(2*math.log(2));den+=n*h(t)
    return 100*num/den if den else 0.
def inicio(L,r): # primer signo ~ (primera del renglon / interior), bits netos; sin renglones que abren parrafo
    P=[];g=[]
    for l in L:
        if len(l['ws'])<4 or l['ini']:continue
        for i,w in enumerate(l['ws'][:-1]):
            if ok(w):P.append((i==0,w[0]));g.append(l['page'])
    return mi_net(P,g,r)
def daiin(L): # solo EVA: % con d- ante aiin,ain,... en interior y a comienzo de renglon
    R_={0:[0,0],1:[0,0]}
    for l in L:
        for i,w in enumerate(l['ws']):
            m=re.fullmatch('(d?)(?:aiin|ain|air|ar|al|am|or|ol)',w)
            if m and not(i and l['du'][i]):R_[i==0][m[1]=='d']+=1
    return tuple(round(100*v[1]/sum(v)) if sum(v)>=8 else None for v in(R_[0],R_[1]))
def predice(L,k=6,al=3.):
    """igual que a17 (conteos con retroceso 1+0,1+1,2+1,2+2,3+3; validacion por pliegos), vectorizado"""
    G=huecos(L);c=Counter(g[0] for g in G);lo_=[0]*k;A={}
    for f,n in c.most_common():i=lo_.index(min(lo_));A[f]=i;lo_[i]+=n
    t=np.array([A[g[0]] for g in G]);y=np.array([g[3] for g in G],float);n0=np.bincount(t,minlength=k);y0=np.bincount(t,y,k);p=((y.sum()-y0)/(len(y)-n0))[t]
    for a_,b_ in((1,0),(1,1),(2,1),(2,2),(3,3)):
        d={};q=np.array([d.setdefault((g[1][3-a_:],g[2][:b_]),len(d)) for g in G]);m=len(d);z=q*k+t;N=np.bincount(z,minlength=m*k).reshape(m,k);Y=np.bincount(z,y,m*k).reshape(m,k);n_=(N.sum(1)[:,None]-N)[q,t];y_=(Y.sum(1)[:,None]-Y)[q,t];p=(y_+al*p)/(n_+al)
    return pct(p,y)
def renglon(L,r):
    """final de palabra ~ (ultima del renglon / interior): bits netos, y razon del signo final mas favorecido al cerrar renglon"""
    P=[];g=[];F=Counter();I=Counter()
    for l in L:
        if len(l['ws'])<4:continue
        for i,w in enumerate(l['ws']):
            if i and ok(w):
                f=i==len(l['ws'])-1;P.append((f,w[-1]));g.append(l['page']);(F if f else I)[w[-1]]+=1
    nf,ni=sum(F.values()),sum(I.values());z=[(math.log2(((F[c]+.5)/nf)/((I[c]+.5)/ni)),c) for c in F if F[c]>=max(8,.02*nf)];return mi_net(P,g,r),max(z)[0] if z else 0.
def seccion(L,r,k=60,nr=12):
    """vocabulario: parecido (Hellinger) entre paginas de la misma seccion frente a distinta, en bifolios distintos, con k palabras por pagina; exceso relativo"""
    pg=defaultdict(list);inf={}
    for l in L:pg[l['page']]+=[w for w in l['ws'] if ok(w)];inf[l['page']]=(l['fold'],l['sec'][0])
    ps=[p for p in pg if len(pg[p])>=k];V={w:i for i,w in enumerate({w for p in ps for w in pg[p]})};a=[];b=[]
    if len({inf[p][1] for p in ps})<2:return float('nan')
    for _ in range(nr):
        M=np.zeros((len(ps),len(V)))
        for i,p in enumerate(ps):
            for w in r.sample(pg[p],k):M[i,V[w]]+=1/k
        S=np.sqrt(M)@np.sqrt(M).T
        for i in range(len(ps)):
            for j in range(i):
                if inf[ps[i]][0]!=inf[ps[j]][0]:(a if inf[ps[i]][1]==inf[ps[j]][1] else b).append(S[i,j])
    return float(np.mean(a)/np.mean(b)-1) if a and b else float('nan')
def mide(L,seed=0):
    r=random.Random(seed);re_=renglon(L,r);ws=[w for l in L for w in l['ws'] if ok(w)];c=Counter(ws);le=np.array([len(w) for w in ws])
    pa=[(p,q) for l in L for p,q in zip(l['ws'],l['ws'][1:]) if ok(p) and ok(q)];z=np.mean([np.mean([p==q for l2 in L for m in [r.sample(l2['ws'],len(l2['ws']))] for p,q in zip(m,m[1:])]) for _ in range(6)])
    return dict(h2=h2(L),rig=rigidez(L),esp=predice(L),rho=rho_io(L),uni=union(L,r),opt=opcional(L),ini=inicio(L,r),proh=prohibida(L),ren=re_[0],cierre=re_[1],sec=seccion(L,r),
      _d=daiin(L),_n=len(ws),_tipos=len(c)/len(ws),_long=le.mean(),_sd=le.std(),_rep=float(np.mean([p==q for p,q in pa])/z) if z else float('nan'),_alf=len(set(''.join(ws))))
def final2(L): return Counter(w[-2:] for l in L for w in l['ws'] if ok(w))
def jsd(a,b):
    na,nb=sum(a.values()),sum(b.values());return sum(.5*(p*math.log2(2*p/(p+q)) if p else 0)+.5*(q*math.log2(2*q/(p+q)) if q else 0) for k in set(a)|set(b) for p,q in [(a[k]/na,b[k]/nb)])
def mide_ab(LA,LB,seed=0,m=5):
    """reglas internas comunes (rho de las tablas O/E internas) y divergencia de terminaciones A/B frente a mitades de la misma variedad (por paginas), razon log2"""
    r=random.Random(seed);a,_=oe(internos(LA));b,_=oe(internos(LB));k=[z for z in a if z in b and a[z][1]>=m and b[z][1]>=m];R=rho([lo(a[z]) for z in k],[lo(b[z]) for z in k]) if k else float('nan');w=[]
    for L in(LA,LB):
        ps=sorted({l['page'] for l in L})
        for _ in range(8):
            h=set(r.sample(ps,len(ps)//2));w.append(jsd(final2([l for l in L if l['page'] in h]),final2([l for l in L if l['page'] not in h])))
    return dict(comun=R,div=math.log2(jsd(final2(LA),final2(LB))/np.mean(w)))
# ---- textos claros
def _norm(t,lat=True):
    t=''.join({'æ':'ae','œ':'oe'}.get(c,c) for c in t.lower());t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c));t=t.replace('j','i').replace('v','u') if lat else t;return re.findall(r'[a-z]+',t)
X=os.path.join(D,'seccion13','')
def celso():
    import xml.etree.ElementTree as E
    t=open(X+'celso_lat6.xml',encoding='utf-8').read();t=re.sub(r'<teiHeader.*?</teiHeader>','',t,flags=re.S);t=re.sub(r'<(note|bibl|foreign|head)\b[^>]*>.*?</\1>',' ',t,flags=re.S);b=re.split(r'<div[^>]*subtype="book"[^>]*>',t);return [_norm(re.sub(r'&[^;]+;',' ',re.sub(r'<[^>]+>',' ',re.sub(r'-\s*<[lp]b[^>]*>\s*','',z)))) for z in b[1:]]
def plinio(): return _norm(open(X+'plinio16.txt',encoding='utf-8').read())
def cocina():
    t=open(X+'pg33954.txt',encoding='utf-8-sig').read();t=t[re.search(r'\*\*\* ?START[^\n]*\n',t).end():re.search(r'\*\*\* ?END',t).start()];return t
_cache={}
def obra(n):
    if n not in _cache:
        if n=='cocina':v=_norm(cocina()[45574:109756],False)
        elif n=='dante':v=control('Italiano')
        elif n=='cesar':v=control('Latin')
        elif n=='plinio':v=plinio()
        elif n.startswith('celso'):v=[w for i in n[5:] for w in celso()[int(i)-1]]
        _cache[n]=v
    return _cache[n]
# obras por variedad y seccion (paginas del Voynich): la fuente natural de A/B y de tema
FUENTE={'lat':{'A':dict(H='plinio',P='celso5',S='celso5'),'B':dict(H='celso2',B='celso7',S='cesar')},
        'ita':{'A':dict(H='cocina',P='dante',S='dante'),'B':dict(H='cocina',B='dante',S='dante')}}
def molde(lang,parte): return [dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],n=len(l['ws'])) for l in voynich(lang,parte)]
def rellena(m,flujo):
    """m: molde de renglones; flujo(sec) -> lista de palabras del modelo. Respeta numero de palabras por renglon."""
    ix=Counter();F={};o=[]
    for l in m:
        s=l['sec'][0];F.setdefault(s,None)
        if F[s] is None:F[s]=flujo(s)
        i=ix[s];w=[F[s][(i+k)%len(F[s])] for k in range(l['n'])];ix[s]+=l['n'];o.append({k:v for k,v in l.items() if k!='n'}|{'ws':w,'du':[False]*len(w)} if False else dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=w,du=[False]*len(w)))
    return o
DESF={'A':0,'B':5200}
def claro(lg,v,seed=0):
    """texto claro por seccion; en italiano la segunda mitad de cada obra sirve a B para no repetir texto"""
    def f(s):
        n=FUENTE[lg][v][s];t=obra(n);d=0
        if n=='cocina':h=len(t)//2;t=t[:h] if v=='A' else t[h:]
        if n=='dante':d={'P':0,'S':12000 if v=='A' else 50000,'B':30000}[s]
        d=(d+seed*701)%len(t);return t[d:]+t[:d]
    return f
