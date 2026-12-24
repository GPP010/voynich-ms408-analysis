"""Seccion 22, parte 1: ¿se enlaza un renglon con el siguiente? Fuerza del enlace (final de una palabra -> comienzo de la otra) con la misma vara dentro del renglon, a traves de un dibujo y entre renglones"""
from lineas22 import *
MR=re.compile('[dyst](?=[CSa])');K_=2.
CL=['dentro','a dos palabras','dudoso','dibujo','entre renglones']
def dos(a,b,limpio):
    """(ultimo signo, primer signo). limpio: sin las marcas de margen (quita d-,y-,s-,t- ante ch-,sh-,a-; descarta finales en -m, -ly, -ldy)"""
    if limpio:
        if a[-1]=='m' or LY.search(a):return None
        b=MR.sub('',b,1) if MR.match(b) else b
    return a[-1],b[0]
def parejas(P,limpio=False):
    """clase -> lista (parrafo, a, b)"""
    o={}
    for k,X in pares(P).items():o[k]=[(q,)+z for q,a,b in X for z in [dos(a,b,limpio)] if z]
    return o
def tabla_enlace(X):
    """log de visto/esperado de cada pareja (ultimo signo, primer signo), encogido hacia 0"""
    O=Counter(X);A=Counter(a for a,_ in X);B=Counter(b for _,b in X);n=len(X);return {(a,b):math.log((O[a,b]+K_)/(A[a]*B[b]/n+K_)) for a in A for b in B}
def cuadros(X,S,rg,tope=1500):
    """cada dos parejas del mismo parrafo: cuanto mejor casan como estan que intercambiadas, segun la tabla S. Devuelve {parrafo: (d, peso)}"""
    g=defaultdict(list);[g[q].append((a,b)) for q,a,b in X];o={}
    for q,L in g.items():
        n=len(L)
        if n<2:continue
        i,j=np.triu_indices(n,1)
        if len(i)>tope:k=rg.choice(len(i),tope,replace=False);i,j=i[k],j[k]
        s=S[q];ia={a:x for x,a in enumerate(sorted({a for a,_ in L}))};ib={b:x for x,b in enumerate(sorted({b for _,b in L}))};M=np.array([[s.get((a,b),0.) for b in ib] for a in ia]);a=np.array([ia[x] for x,_ in L]);b=np.array([ib[y] for _,y in L]);d=M[a[i],b[i]]+M[a[j],b[j]]-M[a[i],b[j]]-M[a[j],b[i]];d=d[np.abs(d)>1e-9]
        if len(d):o[q]=(d,2/(n-1)*n*(n-1)/2/max(len(i),1)*np.ones(len(d)))
    return o
def fuerza(d,w):
    """lambda de maxima verosimilitud: P(como esta | las dos posibilidades) = 1/(1+exp(-lambda d)). 1 = enlace como el de la tabla; 0 = ninguno"""
    l=0.
    for _ in range(25):
        p=1/(1+np.exp(-np.clip(l*d,-30,30)));g=(w*d*(1-p)).sum();h=(w*d*d*p*(1-p)).sum()+1e-9;e=np.clip(g/h,-1,1);l=float(np.clip(l+e,-4,6))
        if abs(e)<1e-5:break
    return l
def compacta(Q,hoja):
    """por hoja: histograma fino de d, para remuestrear deprisa"""
    B=np.arange(-9,9.01,.06);c=(B[1:]+B[:-1])/2;o={}
    for q,(d,w) in Q.items():h=np.histogram(np.clip(d,-8.9,8.9),B,weights=w)[0];o[hoja[q]]=o.get(hoja[q],0)+h
    return c,o
def tablas_cv(P,E,K=5,seed=22):
    """una tabla por parrafo, aprendida dentro del renglon en hojas de otras partes y la misma variedad"""
    r=__import__('random').Random(seed);pa={}
    for v in 'AB':
        f=sorted({p['hoja'] for p in P if p['lang']==v});r.shuffle(f)
        for i,x in enumerate(f):pa[v,x]=i%K
    T_={(v,k):tabla_enlace([(a,b) for q,a,b in E['dentro'] if P[q]['lang']==v and pa[v,P[q]['hoja']]!=k]) for v in 'AB' for k in range(K)}
    return [T_[p['lang'],pa[p['lang'],p['hoja']]] for p in P],pa
def mide(P,E,S,rg,sel=lambda p:True,nb=400,clases=CL):
    """fuerza por clase y razon con la de dentro, remuestreando hojas (las mismas para todas las clases)"""
    hj=[(p['lang'],p['hoja']) for p in P];C={};c=None
    for k in clases:c,C[k]=compacta({q:x for q,x in cuadros(E[k],S,rg).items() if sel(P[q])},hj)
    H=sorted({h for k in C for h in C[k]});M={k:np.array([C[k].get(h,np.zeros(len(c))) for h in H]) for k in C};v0=np.array([h[0]=='A' for h in H]);o={k:fuerza(c,M[k].sum(0)) for k in C};B={k:[] for k in C}
    for _ in range(nb):
        J=np.concatenate([rg.choice(np.where(v0==v)[0],(v0==v).sum()) for v in(True,False) if (v0==v).any()])
        for k in C:B[k].append(fuerza(c,M[k][J].sum(0)))
    return o,{k:np.array(v) for k,v in B.items()},{k:sum(1 for q,_,_ in E[k] if sel(P[q])) for k in C}
def veredicto(o,B,k='entre renglones'):
    R=B[k]/B['dentro'];lo,hi=np.percentile(R,(2.5,97.5));r=o[k]/o['dentro'];p=np.percentile(B[k],2.5);v='SIN ENLACE' if hi<.25 and p<=0 else 'ENLACE DEBIL' if hi<.5 else 'ENLACE COMO DENTRO' if lo>.6 else 'SIN DECIDIR';return r,(lo,hi),v
def finge(P,E,S,lam,rg,k='entre renglones'):
    """comienzos de renglon inventados con un enlace de fuerza lam, con los finales de verdad y la frecuencia de comienzos de su grupo"""
    G=defaultdict(Counter);gr=lambda p:(p['lang'],p['sec'],p['mano']);[G[gr(P[q])].update([b]) for q,_,b in E[k]];o=[]
    for q,a,b in E[k]:
        g=G[gr(P[q])];K=list(g);w=np.array([g[x]*math.exp(lam*S[q].get((a,x),0.)) for x in K]);o.append((q,a,K[rg.choice(len(K),p=w/w.sum())]))
    return {**E,k:o}
# --- control sin tabla: renglones barajados dentro del parrafo
def ed1(a,b):
    if a==b:return 1.
    n,m=len(a),len(b);D=list(range(m+1))
    for i in range(n):
        p=D[:];D[0]=i+1
        for j in range(m):D[j+1]=min(p[j+1]+1,D[j]+1,p[j]+(a[i]!=b[j]))
    return 1-D[m]/max(n,m)
def baraja_renglones(X,rg,n=499):
    """X: [(parrafo, palabra anterior, palabra siguiente)]. Informacion mutua entre signos y parecido entre palabras, frente a barajar que renglon sigue a cual dentro del parrafo"""
    g=defaultdict(list);[g[x[0]].append(i) for i,x in enumerate(X)];G=[np.array(v) for v in g.values() if len(v)>1];I=np.concatenate(G);A=[X[i][1] for i in range(len(X))];B=[X[i][2] for i in range(len(X))];cod=lambda S:np.unique(S,return_inverse=True)[1];Q={'ultimo signo > primer signo':(cod([a[-1] for a in A]),cod([b[0] for b in B])),'primer signo > primer signo':(cod([a[0] for a in A]),cod([b[0] for b in B])),'ultimo signo > ultimo signo':(cod([a[-1] for a in A]),cod([b[-1] for b in B]))};wa,ia=np.unique(A,return_inverse=True);wb,ib=np.unique(B,return_inverse=True);par=lambda i,j,m={}:m.setdefault((i,j),ed1(wa[i],wb[j]))
    def imut(x,y):
        t=np.zeros((x.max()+1,y.max()+1));np.add.at(t,(x,y),1);n=t.sum();e=t.sum(1)[:,None]*t.sum(0)/n;k=t>0;return float((t[k]*np.log2(t[k]/e[k])).sum()/n)
    def est(J):o=[imut(x[I],y[J]) for x,y in Q.values()];o.append(float(np.mean([par(i,j) for i,j in zip(ia[I],ib[J])])));return o
    o=np.array(est(I));Z=np.array([est(np.concatenate([rg.permutation(v) for v in G])) for _ in range(n)]);return {k:(o[i]-Z[:,i].mean(),(1+(Z[:,i]>=o[i]).sum())/(n+1),o[i],Z[:,i].std()) for i,k in enumerate([*Q,'parecido entre las dos palabras'])},len(I)
def vecinos(P,rg,n=299):
    """palabras compartidas entre renglones segun su distancia dentro del parrafo; nulo: orden de renglones al azar"""
    L=[[frozenset(w for w in l['ws'] if ok(w)) for l in p['L'][1:-1]] for p in P];L=[x for x in L if len(x)>=4];M=[]
    for x in L:k=len(x);M.append(np.array([[len(a&b)/math.sqrt(max(len(a),1)*max(len(b),1)) for b in x] for a in x]))
    def f(orden):
        s=np.zeros((3,2))
        for m,o in zip(M,orden):
            k=len(m);m=m[np.ix_(o,o)]
            for d in range(1,k):v=np.diag(m,d);s[min(d,3)-1]+=[v.sum(),len(v)]
        r=s[:,0]/s[:,1];return np.array([r[0],r[1],r[2],r[0]-r[2]])
    o=f([np.arange(len(m)) for m in M]);Z=np.array([f([rg.permutation(len(m)) for m in M]) for _ in range(n)]);return o,Z.mean(0),(1+(Z[:,3]>=o[3]).sum())/(n+1),len(M)
