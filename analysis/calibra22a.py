"""Potencia de la prueba de enlace. No calcula nada con los comienzos reales de renglon frente al final del anterior"""
from enlace22 import *
from multiprocessing import Pool
P=parrafos()
def una(a):
    li,lam,i=a;rg=np.random.default_rng(1000*i+int(100*lam)+7*li);E=parejas(P,li);S,_=tablas_cv(P,E);F=finge(P,E,S,lam,rg);return a,mide(P,F,S,rg,nb=100,clases=['dentro','entre renglones'])
if __name__=='__main__':
    rg=np.random.default_rng(1)
    for li in(False,True):
        E=parejas(P,li);S,_=tablas_cv(P,E);o,B,n=mide(P,E,S,rg,clases=CL[:-1]);print('LIMPIO' if li else 'TAL CUAL',{k:f"{o[k]:.2f} ({np.percentile(B[k],2.5):.2f} a {np.percentile(B[k],97.5):.2f}) n={n[k]}" for k in o})
    with Pool(8) as p:Z=p.map(una,[(li,l,i) for li in(False,True) for l in(0.,.25,.5,1.) for i in range(10)],chunksize=1)
    for li in(False,True):
        for l in(0.,.25,.5,1.):V=[veredicto(z[1][0],z[1][1]) for z in Z if z[0][:2]==(li,l)];print('limpio' if li else 'tal cual',f'verdad {l}: razon con dentro {np.mean([v[0] for v in V]):.2f}; ancho del IC {np.mean([v[1][1]-v[1][0] for v in V]):.2f}',dict(Counter(v[2] for v in V)))
