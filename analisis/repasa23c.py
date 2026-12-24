"""Seccion 23, posterior al sello: que palabras cierran renglon en A y en B (comienzo d- y final), y limite exacto del control dudoso sellado."""
from hueco23 import *
import sys;sys.argv=["","no"]
from repasa23 import lin
P=parrafos();rg=np.random.default_rng(5)
C=[('empieza por d-',lambda w:w[0]=='d'),('d- y acaba en l,r,n,m',lambda w:w[0]=='d' and w[-1] in 'lrnm'),('dy',lambda w:w=='dy'),('ch-,sh- y acaba en l,r',lambda w:w[0] in 'CS' and w[-1] in 'lr'),('acaba en l,r sin ch-,sh- ni d-',lambda w:w[0] not in 'CSd' and w[-1] in 'lr'),('acaba en -m',lambda w:w[-1]=='m')]
for v in 'AB':
    h=defaultdict(lambda:np.zeros((len(C)+1,2)))
    for p,l in lin(lambda p:p['lang']==v):
        ws=l['ws'];sp=l['sep'];M=h[p['hoja']]
        for i,w in enumerate(ws):
            j=0 if 0<i<len(ws)-1 and sp[i]!='|' and sp[i+1]!='|' else 1 if i==len(ws)-1 and not l['fin'] else None
            if j is None or not ok(w):continue
            M[-1,j]+=1
            for k,(_,f) in enumerate(C):M[k,j]+=f(w)
    T=np.array(list(h.values()));J=rg.integers(0,len(T),(2000,len(T)));g=lambda S:100*S[...,:-1,:]/S[...,-1:,:];o=g(T.sum(0));B=g(T[J].sum(1));print('==',v,'hojas',len(T),'finales',int(T.sum(0)[-1,1]))
    for k,(n,_) in enumerate(C):d=B[:,k,1]-B[:,k,0];print(f'  {n}: interior {o[k,0]:.1f} %, fin de renglon {o[k,1]:.1f} % | cambio {o[k,1]-o[k,0]:+.1f} ({np.percentile(d,2.5):+.1f} a {np.percentile(d,97.5):+.1f})')
o,B,n,m=dudoso(espacios(),np.random.default_rng(2323));print('control dudoso sellado: diferencia %.4f, IC 95 %% de %.4f a %.4f'%(o[0]-o[1],*np.percentile(B[:,0]-B[:,1],(2.5,97.5))))
