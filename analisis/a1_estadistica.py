from voy import *; from collections import Counter; import math,random
random.seed(1)
t,meta=load(); V=[compact(x.w) for x in t if x.unit=='P' and '?' not in x.w]
def H(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def h2(ws):
    s=' '.join(ws); return H(Counter(zip(s,s[1:])))-H(Counter(s))
def pos_rigidity(ws):
    # informacion mutua simbolo-posicion (inicio/medio/fin), palabras >=3
    j=Counter()
    for w in ws:
        if len(w)<3: continue
        for i,c in enumerate(w): j[(c,'i' if i==0 else 'f' if i==len(w)-1 else 'm')]+=1
    a=Counter();b=Counter()
    for (x,y),v in j.items(): a[x]+=v;b[y]+=v
    return H(a)+H(b)-H(j)
def ed1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def adj(ws):
    n=len(ws)-1
    return sum(a==b for a,b in zip(ws,ws[1:]))/n, sum(ed1(a,b) for a,b in zip(ws,ws[1:]))/n
def rep(ws,k): 
    c=Counter(zip(*[ws[i:] for i in range(k)])); return sum(v for v in c.values() if v>1)/ (len(ws)-k+1)
def row(name,ws):
    N=19000; ws=ws[:N]; c=Counter(ws); L=[len(w) for w in ws]; mu=sum(L)/len(L)
    sd=(sum((x-mu)**2 for x in L)/len(L))**.5
    s=ws[:];random.shuffle(s); a=adj(ws);b=adj(s)
    # H de palabra siguiente dado anterior: bits de info entre vecinas, corregido por barajado
    mi=lambda q: 2*H(Counter(q))-H(Counter(zip(q,q[1:])))
    print(f"{name:14s} n={len(ws)} tipos={len(c)} hapax={sum(v==1 for v in c.values())/len(c):.2f} top10={sum(v for _,v in c.most_common(10))/len(ws):.2f} long={mu:.2f}±{sd:.2f} "
     f"alf={len(set(''.join(ws)))} h1={H(Counter(' '.join(ws))):.2f} h2={h2(ws):.2f} rigidez={pos_rigidity(ws):.3f} "
     f"ident={a[0]*100:.2f}%({b[0]*100:.2f}) casi={a[1]*100:.2f}%({b[1]*100:.2f}) rep2={rep(ws,2):.3f}({rep(s,2):.3f}) rep3={rep(ws,3):.4f}({rep(s,3):.4f}) MIvec={mi(ws)-mi(s):.3f}")
A=[compact(x.w) for x in t if x.unit=='P' and x.lang=='A' and '?' not in x.w]
B=[compact(x.w) for x in t if x.unit=='P' and x.lang=='B' and '?' not in x.w]
row('Voynich todo',V); row('Voy A',A); row('Voy B',B); row('Voy B (EVA)',[x.w for x in t if x.unit=='P' and x.lang=='B' and '?' not in x.w])
row('Voy B compact2',[compact2(x.w) for x in t if x.unit=='P' and x.lang=='B' and '?' not in x.w])
for k in FILES: row(k,control(k))
print('\n-- igualado a n=10000'); 
for n,w in [('Voy A',A[:10000]),('Voy B',B[:10000])]+[(k,control(k)[:10000]) for k in FILES]: row(n,w)
# posicion en palabra
P=Counter();I=Counter();F=Counter()
for w in V:
    I[w[0]]+=1;F[w[-1]]+=1
    for c in w:P[c]+=1
print('\nsimbolo: total, %inicial, %final'); 
for c,n in P.most_common(22): print(c,n,round(I[c]/n*100),round(F[c]/n*100))
# efectos de linea
par=[x for x in t if x.unit=='P' and '?' not in x.w]
def share(f,sel): s=[x for x in par if sel(x)]; return round(100*sum(f(x) for x in s)/len(s),1)
first=lambda x:x.pos==0; last=lambda x:x.pos==x.n-1; mid=lambda x:0<x.pos<x.n-1
print('\nefectos de linea (inicio/medio/fin)')
for nm,f in [('acaba en m',lambda x:x.w[-1]=='m'),('empieza por ch/sh',lambda x:x.w[:2] in('ch','sh')),('empieza por qo',lambda x:x.w[:2]=='qo'),('empieza por y/d/s',lambda x:x.w[0] in 'yds'and x.w[:2]!='sh'),('contiene p/f',lambda x:'p'in x.w or 'f' in x.w)]:
    print(nm,share(f,first),share(f,mid),share(f,last))
pf=lambda x:'p'in x.w or 'f' in x.w
print('p/f en 1a linea de parrafo',share(pf,lambda x:x.parstart),'resto',share(pf,lambda x:not x.parstart))
print('gallows al iniciar parrafo',share(lambda x:x.w[0] in 'ptkf',lambda x:x.parstart and x.pos==0),'otras lineas',share(lambda x:x.w[0] in 'ptkf',lambda x:not x.parstart and x.pos==0))
import re
g=re.compile(r'^(q?o|[ydslr]|o[lr]|a[lr]|)?[ktpfTKPF]?(C|S|T|K|P|F)?(e{0,3})(o|a|)?(d|k|t)?(C|S)?(e{0,3})(y|o|a|)?(i{0,3}[nrlmsd]|[lrmsd])?(y)?$')
print('gramatica de casillas: tokens',sum(bool(g.match(w)) for w in V)/len(V),'tipos',sum(bool(g.match(w)) for w in set(V))/len(set(V)))
