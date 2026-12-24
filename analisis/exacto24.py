"""Seccion 24, posterior al sello: el desempate con TODOS los trueques (la medida sellada sorteaba 6000 por folio, y la razon cambiaba con el sorteo). Uso: exacto24.py sorteo | exacto"""
import sys
from prensa24 import *
from multiprocessing import Pool
def prep():
    Z,J=base24();s=[q for q in Z if not q['dud']];o,u,_,_=previsto(s,senales(s,J));return s,o,u
def lr(b,bo,e):return math.exp((b*b-(b-bo)**2)/(2*e*e))
def uno(sd):
    s,o,u=prep();rg=np.random.default_rng(sd);ps=sorted({q['p'] for q in s});b=pend24(trueques(s,o,rg),ps)[1];bo=pend24(trueques(s,u,rg),ps)[1];return b,bo,lr(b,bo,.33)
if __name__=='__main__':
    if sys.argv[1]=='sorteo':
        with Pool(4) as p:x=np.array(p.map(uno,range(40)))
        print('40 sorteos de 6000: pendiente prevista %.2f (%.2f a %.2f), razon mediana %.2f (%.2f a %.2f); indicio de habito en %d, sin decidir en %d'%(x[:,0].mean(),x[:,0].min(),x[:,0].max(),np.median(x[:,2]),x[:,2].min(),x[:,2].max(),(x[:,2]<=1/3).sum(),(x[:,2]>1/3).sum()))
    else:
        s,o,u=prep();rg=np.random.default_rng(1);ps=sorted({q['p'] for q in s});T=trueques(s,o,rg,10**9);bo=pend24(trueques(s,u,rg,10**9),ps)[1];b=pend24(T,ps)[1];hp=defaultdict(set);[hp[q['v'],q['h']].add(q['p']) for q in s];B=[]
        # estadisticos por hoja en una rejilla: verosimilitud exacta con menos memoria
        for _ in range(60):
            P=[]
            for v in 'AB':K=[k for k in hp if k[0]==v];P+=[p for i in rg.integers(0,len(K),len(K)) for p in hp[K[i]]]
            B.append(pend24(T,P)[1])
        e=np.std(B);print('todos los trueques (%d): pendiente prevista %.3f (%.2f a %.2f), error %.2f, propia %.2f, razon distancia/habito %.2f (con el error sellado .33: %.2f)'%(sum(len(x[0]) for x in T.values()),b,*np.percentile(B,(2.5,97.5)),e,bo,lr(b,bo,e),lr(b,bo,.33)))
