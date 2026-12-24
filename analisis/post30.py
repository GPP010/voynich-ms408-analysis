"""Seccion 30, despues del cruce: potencia del agua con el reparto real de colores (barajado dentro de cada pliego) y bandas de azar para la figura"""
from cruce30 import *
from cruce30 import _tro
from extra30 import base
E=json.load(open('etiquetas30.json'))
def agua():
    U,bi,pg,_=D['pag'];c,b=binaria(casan(*E['agua']));return U,[b[p] for p in pg],bi
def sim(a):
    q,modo,s=a;r=np.random.default_rng(zlib.crc32(f'ag{round(q*1000)}{modo}{s}'.encode()));U,lab,bi=agua();lab=revuelve(lab,bi,r);voc=Counter(w for u in U for w in u);return a[:2],regla30(KS(inyecta(U,lab,q,modo,r,voc)),permuta(lab,bi,r,NP),bi)
def banda(U,lab,est):
    T=np.array(_tro((KS(U),lab,est,77,20000)));T=(T-T.mean(1,keepdims=True))/T.std(1,keepdims=True);m=T.max(0);return dict(obs=float(m[0]),q=[float(np.quantile(m[1:],x)) for x in(.025,.5,.95,1-CORTE)])
if __name__=='__main__':
    Q=[0,.1,.15,.2,.25,.3,.4,.5];R=defaultdict(list)
    with Pool(8) as P:[R[k].append(v) for k,v in P.imap_unordered(sim,[(q,m,s) for q in Q for m in('palabras','familias') for s in range(200)],chunksize=20)]
    for m in('palabras','familias'):print(f'agua, reparto real barajado, potencia, {m}:',' '.join(f'{100*q:.0f}%:{np.mean(R[q,m]):.2f}' for q in Q))
    z=rotulos();b=base();o={'agua':banda(*agua()),'anillo':banda([x[1] for x in z],[x[3] for x in z],[x[2] for x in z]),'tocado':banda([x[0] for x in b],[x[1] for x in b],[x[2] for x in b])};json.dump(o,open('post30.json','w'));print(o)
