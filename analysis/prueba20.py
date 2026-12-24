"""Calibracion de la prueba de que decide el signo: signos inventados con dependencia conocida, sobre los casos reales (no usa el signo real salvo sus proporciones)"""
from margen20 import *
from multiprocessing import Pool
R_=['clase','raiz','zona','parrafo','final_previo','signo_previo']
C0=[c for c in casos_signo() if c['parrafo']!='primera'];P0=np.array([.45,.2,.2,.15])
def una(a):
    s,q=a;rg=np.random.default_rng(s);T={};o=[]
    for c in C0:
        k=None if q=='azar' else c[q];v=T.setdefault(k,P0 if k is None else rg.dirichlet(P0*3));o.append({**c,'x':SG[rg.choice(4,p=v)]})
    H=np.mean([-(v*np.log2(v+1e-12)).sum() for v in [T[None if q=='azar' else c[q]] for c in o]]);n=np.bincount([SG_[c['x']] for c in o],minlength=4)/len(o);h0=-(n*np.log2(n+1e-12)).sum();f=lambda r:(lambda e:100*(1-e[:,0].sum()/e[:,1].sum()))(explica(o,r));return q,100*(1-H/h0),{r:f([r]) for r in R_},f(R_)
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(una,[(s,q) for q in('azar','clase','raiz','zona','final_previo') for s in range(8)])
    for q in('azar','clase','raiz','zona','final_previo'):S=[z for z in Z if z[0]==q];print(f"signo decidido por {q:13} verdad {np.mean([z[1] for z in S]):.0f} % | todos los motivos {np.mean([z[3] for z in S]):.1f} % |",' '.join(f'{r} {np.mean([z[2][r] for z in S]):.1f}' for r in R_))
