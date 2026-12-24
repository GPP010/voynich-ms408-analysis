"""Seccion 24, desarrollo antes del sello. Techos con palabras reales barajadas por sitio, y correlacion de los espacios con el enlace de todo el libro"""
from modelo24 import *
import huella as H
def techo(sep,s,v='A'):
    V=corpus(v);r=random.Random(s);g=defaultdict(list)
    def pos(l,i,n):
        mi=l['mi'] if 'm' in sep else 0;md=l['md'] if 'm' in sep else 0;c=(n>=4) if 'c' in sep else 0
        return ('ab',) if i==0 and l['ini'] else ('ini',mi,c) if i==0 else ('fin',md,c) if i==n-1 else ('int',c)
    k=(lambda l:l['page']) if 'p' in sep else blk
    for l in V:
        for i,w in enumerate(l['ws']):g[k(l),pos(l,i,len(l['ws']))].append(w)
    for x in g.values():r.shuffle(x)
    L=[dict(l,ws=[g[k(l),pos(l,i,len(l['ws']))].pop() for i in range(len(l['ws']))]) for l in V];return H.inicio(L,random.Random(s)),H.renglon(L,random.Random(s))[0]
def link(s,K,ipf,W=None):
    """barajado real por sitio y bloque, con el enlace de todo el libro: ¿que tabla devuelve el rho real?"""
    V=corpus('A');r=random.Random(s);X=[(a,b) for a,b,_ in pares_tr(V)];O=Counter(X);A=Counter(a for a,_ in X);B=Counter(b for _,b in X);n=len(X);S={(a,b):math.log((O[a,b]+K)/(A[a]*B[b]/n+K)) for a in A for b in B};W=defaultdict(list);[W[blk(l)].extend(w for w in l['ws'] if ok(w)) for l in V];out=[]
    for l in V:
        x=[r.choice(W[blk(l)])]
        for j in range(1,len(l['ws'])):
            for _ in range(80):
                w=r.choice(W[blk(l)])
                if r.random()*math.exp(max(S.get((x[-1][-1],b),0) for b in B))<math.exp(S.get((x[-1][-1],w[0]),0)):break
            x.append(w)
        out.append(dict(l,ws=x,du=[False]*len(x)))
    return H.rho_io(out),H.union(out,random.Random(0))
def f(a):
    k=a[0]
    if k=='t':return a,techo(a[1],a[2])
    if k=='l':return a,link(a[2],a[1],0)
    return a,None
if __name__=='__main__':
    J=[('t',s,i) for s in('','m','mc','p','pm','pmc') for i in range(4)]+[('l',K,i) for K in(2,.5,.1) for i in range(6)]
    with Pool(8) as p:X=p.map(f,J)
    g=defaultdict(list);[g[a[:2]].append(o) for a,o in X];[print(k,np.mean(o,0).round(3),np.std(o,0).round(3)) for k,o in g.items()]
    print('error tipico del Voynich',{(v,k):round(R['se'][v][k],3) for v in 'AB' for k in('rho','ini','ren')})
