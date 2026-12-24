"""Seccion 24: potencia del desempate. Anchos y senales reales; comienzos inventados. 'distancia': la fuerza baja .7 por ancho de signo con el hueco real de cada sitio. 'habito': fuerza 1 en todas partes. No mira que comienzo real va en que sitio. Uso: calibra24.py i n"""
import sys
from prensa24 import *
from multiprocessing import Pool
_G=None
def pre():
    global _G
    Z,J=base24();s=[q for q in Z if not q['dud']];X=senales(s,J);_G=(s,X,previsto(s,X)[:2],previsto(s,X,range(5))[0])
def inventa24(Z,u,be,rg):
    G=defaultdict(Counter);Gv=defaultdict(Counter)
    for q in Z:G[q['p']][q['b']]+=1;Gv[q['v']][q['b']]+=1
    L={v:list(c) for v,c in Gv.items()};pr={p:np.array([G[p][b]+20*Gv[v][b]/sum(Gv[v].values()) for b in L[v]]) for p,v in {(q['p'],q['v']) for q in Z}};o=[]
    for q,x in zip(Z,u):K=L[q['v']];w=pr[q['p']]*np.exp(max(0,1+be*x)*np.array([q['S'].get((q['a'],b),0.) for b in K]));o.append(dict(q,b=K[rg.choice(len(K),p=w/w.sum())]))
    return o
def uno(a):
    if _G is None:pre()
    be,s=a;Z,X,(o,u),o5=_G;rg=np.random.default_rng(s);W=inventa24(Z,u,be,rg);bo=-.7;r=contraste(W,o,rg,100);r5=pend24(trueques(W,o5,rg,2500),sorted({q['p'] for q in Z}));return be,r[0],r[1][:,1].std(),regla24(*r,bo)[0],bo,r5[1]
if __name__=='__main__':
    n=int(sys.argv[1]);J=[(b,s) for b in(0.,-.35,-.7) for s in range(n)]
    with Pool(6,initializer=pre) as p:R=p.map(uno,J,chunksize=1)
    for b in(0.,-.35,-.7):x=[r for r in R if r[0]==b];a=np.array([r[1][1] for r in x]);print(f'verdad {b}: pendiente con el hueco previsto {a.mean():.2f} (de {np.percentile(a,5):.2f} a {np.percentile(a,95):.2f}), error tipico {np.mean([r[2] for r in x]):.2f}; sin sitio {np.mean([r[5] for r in x]):.2f}',dict(Counter(r[3] for r in x)),flush=True)
