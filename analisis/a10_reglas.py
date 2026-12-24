"""Reglas A->B. Regla = (tipo, X, Y, p): sufijo/prefijo/glifo X pasa a Y con probabilidad p. Seleccion voraz minimizando JSD
con B de entreno; n de reglas elegido por validacion interna; se mide en folios reservados."""
from voy import *; from a9_particion import grupos,partir
from collections import Counter,defaultdict; from multiprocessing import Pool; import random,math,json,sys
def phi(a,b):
    m=(a+b)/2; return (a*math.log2(a/m) if a>0 else 0)/2+(b*math.log2(b/m) if b>0 else 0)/2
def jsd(P,Q): return sum(phi(P.get(k,0),Q.get(k,0)) for k in set(P)|set(Q))
def norm(ws): n=len(ws); return {w:c/n for w,c in Counter(ws).items()}
def ap(w,k,X,Y):
    if k=='suf': return w[:len(w)-len(X)]+Y if w.endswith(X) else None
    if k=='pre': return Y+w[len(X):] if w.startswith(X) else None
    return w.replace(X,Y) if X in w else None
def cands(A,B):
    def top(D,f,n):
        c=Counter()
        for w,p in D.items():
            for x in f(w): c[x]+=p
        return [x for x,_ in c.most_common(n)]
    sf=lambda w:[w[-i:] for i in(1,2,3) if len(w)>i]; pf=lambda w:[w[:i] for i in(1,2) if len(w)>i]; gl=lambda w:set(w)
    return [('suf',top(A,sf,34),top(B,sf,34)+['']),('pre',top(A,pf,18)+[''],top(B,pf,18)+['']),('gli',top(A,gl,18),top(B,gl,18)+[''])]
def step(P,Q,C,minmass=.004,pen=0.0015):
    best=(0,None)
    for k,Xs,Ys in C:
        for X in Xs:
            src=[(w,p) for w,p in P.items() if (w.endswith(X) if k=='suf' else w.startswith(X) if k=='pre' else X in w)]
            if sum(p for _,p in src)<minmass: continue
            for Y in Ys:
                if X==Y: continue
                add=defaultdict(float); ok=[]
                for w,p in src:
                    v=ap(w,k,X,Y)
                    if v and v!=w: add[v]+=p; ok.append((w,p))
                for f in (.5,1.):
                    D=defaultdict(float)
                    for w,p in ok: D[w]-=f*p
                    for v,p in add.items(): D[v]+=f*p
                    d=sum(phi(max(0,P.get(w,0)+x),Q.get(w,0))-phi(P.get(w,0),Q.get(w,0)) for w,x in D.items())
                    if d<best[0]-0: best=(d,(k,X,Y,f))
    return best if best[0]<-pen else (0,None)
def fdist(P,r):
    k,X,Y,f=r; R=defaultdict(float)
    for w,p in P.items():
        v=ap(w,k,X,Y)
        if v and v!=w: R[w]+=p*(1-f); R[v]+=p*f
        else: R[w]+=p
    return dict(R)
def fit(A,B,n=12):
    P,Q=norm(A),norm(B); C=cands(P,Q); rs=[]
    for _ in range(n):
        d,r=step(P,Q,C)
        if not r: break
        rs.append(r); P=fdist(P,r)
    return rs
def toks(ws,rs,rng):
    for k,X,Y,f in rs:
        o=[]
        for w in ws:
            v=ap(w,k,X,Y); o.append(v if v and rng.random()<f else w)
        ws=o
    return ws
def reweight(A,B,it=25):   # mismas palabras de A, solo cambia la frecuencia segun 1er signo y 2 ultimos (IPF)
    P=norm(A);Q=norm(B)
    for _ in range(it):
        for f in (lambda w:w[0],lambda w:w[-2:]):
            m=Counter();q=Counter()
            for w,p in P.items(): m[f(w)]+=p
            for w,p in Q.items(): q[f(w)]+=p
            P={w:p*(q[f(w)]+.002)/(m[f(w)]+.002) for w,p in P.items()}; s=sum(P.values()); P={w:p/s for w,p in P.items()}
    a=norm(A); return lambda w,_a=a,_P=P,_Q=Q:(_P[w]/_a[w]) if w in _P else None
def ce(train,test,lam=.8):   # bits por palabra de prueba: vocabulario + modelo de trigramas de signos
    P=norm(train); T=defaultdict(Counter);U=defaultdict(Counter);A=Counter()
    for w in train:
        q='^^'+w+'$'
        for i in range(2,len(q)): T[q[i-2:i]][q[i]]+=1;U[q[i-1]][q[i]]+=1;A[q[i]]+=1
    nA=sum(A.values())
    def g(w):
        q='^^'+w+'$';r=1.
        for i in range(2,len(q)):
            a=(A[q[i]]+.5)/(nA+25);u=U[q[i-1]];b=(u[q[i]]+5*a)/(sum(u.values())+5);t=T[q[i-2:i]];r*=(t[q[i]]+3*b)/(sum(t.values())+3)
        return r
    return -sum(math.log2(lam*P.get(w,0)+(1-lam)*g(w)) for w in test)/len(test)
def evalua(Atr,Btr,Ate,Bte,seed,inner):
    """inner = lista de (Afit,Bfit,Aval,Bval) para elegir n de reglas"""
    rng=random.Random(seed); cur=[0.]*13
    for a,b,av,bv in inner:
        rs=fit(a,b); Q=norm(bv);P=norm(av); c=[jsd(P,Q)]
        for r in rs: P=fdist(P,r); c.append(jsd(P,Q))
        c+= [c[-1]]*(13-len(c)); cur=[x+y for x,y in zip(cur,c)]
    k=min(range(13),key=lambda i:cur[i]); rs=fit(Atr,Btr); full=rs; rs=rs[:k]
    n=min(len(Ate),len(Btr)); M=defaultdict(list); rw=reweight(Atr,Btr)
    for _ in range(6):
        a=rng.sample(Ate,n); b=rng.sample(Btr,n); w=[rw(x) or 1. for x in a]
        S={'identidad':a,'solo frecuencias':rng.choices(a,w,k=n),'reglas':toks(a,rs,rng),'techo B':b}
        tr=toks(a,rs,rng); r2=reweight(toks(Atr,rs,rng),Btr); S['reglas+frec']=rng.choices(tr,[r2(x) or 1. for x in tr],k=n)
        Q=norm(Bte)
        for m,v in S.items(): M[m].append((jsd(norm(v),Q),ce(v,Bte)))
    R={m:[sum(x[i] for x in v)/len(v) for i in(0,1)] for m,v in M.items()}
    g=lambda m,i:(R['identidad'][i]-R[m][i])/(R['identidad'][i]-R['techo B'][i])
    # ajuste en entreno, para medir sobreajuste
    P=norm(Atr);Q=norm(Btr);j0=jsd(P,Q)
    for r in rs:P=fdist(P,r)
    return dict(k=k,reglas=rs,todas=full,R=R,gap={m:[g(m,0),g(m,1)] for m in R},train=(j0,jsd(P,Q)))
def inner_from(ga,gb,tra,trb,seed,n=2):
    o=[]; f=lambda g,ks:[w for k in ks for _,w in g[k]]
    for s in range(n):
        r=random.Random(seed*10+s); a=tra[:];b=trb[:]; r.shuffle(a);r.shuffle(b); i,j=max(1,len(a)//3),max(1,len(b)//3); o.append((f(ga,a[i:]),f(gb,b[j:]),f(ga,a[:i]),f(gb,b[:j])))
    return o
def tarea(arg):
    name,ga,gb,seed=arg; tra,tea=partir(ga,seed);trb,teb=partir(gb,seed); f=lambda g,ks:[w for k in ks for _,w in g[k]]
    return name,seed,evalua(f(ga,tra),f(gb,trb),f(ga,tea),f(gb,teb),seed,inner_from(ga,gb,tra,trb,seed))
def bloques(ws,nb,size): return {f'{i:02d}':[(i,w) for w in ws[i*size:(i+1)*size]] for i in range(nb)}
VERD=[('suf','ol','edy',.5),('pre','C','qok',.5),('gli','o','a',.5),('suf','y','ar',.5)]
if __name__=='__main__':
    t,meta=load(); HA=grupos(t,meta,'H','A');HB=grupos(t,meta,'H','B')
    J=[('Voynich A->B',HA,HB,s) for s in [408]+list(range(1,12))]
    # control +: B inventada con reglas conocidas sobre la mitad de A
    for s in range(1,5):
        ks=sorted(HA);random.Random(s).shuffle(ks);r=random.Random(s);h=len(ks)//2
        J.append(('(pos) A->A con 4 reglas ocultas',{k:HA[k] for k in ks[:h]},{k:list(zip([p for p,_ in HA[k]],toks([w for _,w in HA[k]],VERD,r))) for k in ks[h:]},s))
        J.append(('(nulo) A->A misma variedad',{k:HA[k] for k in ks[:h]},{k:HA[k] for k in ks[h:]},s))
    C={k:control(k) for k in FILES}
    for a,b,n in (('Italiano','Espanol','Italiano->Espanol (emparentadas)'),('Latin','Italiano','Latin->Italiano (madre-hija)'),('Ingles medio','Espanol','Ingles medio->Espanol (lejanas)')):
        for s in range(1,5): J.append((n,bloques(C[a][s*300:],20,390),bloques(C[b][s*300:],8,430),s))
    with Pool(8) as p: R=p.map(tarea,J,chunksize=1)
    json.dump([(n,s,r) for n,s,r in R],open('r10.json','w'))
    G=defaultdict(list)
    for n,s,r in R: G[n].append((s,r))
    x=G['Voynich A->B'][0][1]
    print('=== PARTICION PRINCIPAL (semilla 408) ==='); print('reglas elegidas por validacion interna:',x['k'],'de',len(x['todas']))
    for i,r in enumerate(x['todas']): print('  ','*' if i<x['k'] else ' ',r)
    print('entreno: JSD %.3f -> %.3f'%tuple(x['train'])); 
    for m,v in x['R'].items(): print(f"  {m:18s} JSD={v[0]:.3f} ({100*x['gap'][m][0]:4.0f}% del hueco)  bits/palabra={v[1]:.2f} ({100*x['gap'][m][1]:4.0f}%)")
    print('\n=== TODAS LAS PARTICIONES: % del hueco A-B cerrado en folios reservados, media [min,max] ===')
    for n,l in G.items():
        q=lambda m,i:(lambda v:f'{100*sum(v)/len(v):4.0f} [{100*min(v):.0f},{100*max(v):.0f}]')([r['gap'][m][i] for _,r in l]); av=lambda m,i:sum(r['R'][m][i] for _,r in l)/len(l)
        print(f"{n} (n={len(l)}) k={[r['k'] for _,r in l]}\n   JSD ident {av('identidad',0):.3f} techo {av('techo B',0):.3f} | frec {q('solo frecuencias',0)} reglas {q('reglas',0)} ambas {q('reglas+frec',0)}\n   bits ident {av('identidad',1):.2f} techo {av('techo B',1):.2f} | frec {q('solo frecuencias',1)} reglas {q('reglas',1)} ambas {q('reglas+frec',1)}")
    c=Counter(tuple(q[:3]) for _,r in G['Voynich A->B'] for q in r['reglas']); print('\nestabilidad de reglas (de 12 particiones):',c.most_common(16))
    print('control + recuperadas:',[[tuple(q[:3]) for q in r['reglas']] for _,r in G['(pos) A->A con 4 reglas ocultas']])
