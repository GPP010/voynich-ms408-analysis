"""Seccion 13: ceros, valores del Voynich, tolerancias, puntuacion y veredicto segun el protocolo sellado."""
from modelos13 import *
from multiprocessing import Pool
import pickle,sys
SUB={1:['h2','rig'],2:['esp','rho'],3:['uni','ini'],4:['proh'],5:['ren','cierre'],7:['sec']};CLARO=['h2','rig','esp','rho','uni','proh','cierre'];SINTOPE={'ren','cierre','div','sec'}
INT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'intermedios','')
def todo(LA,LB,seed=0): return dict(A=mide(LA,seed),B=mide(LB,seed),AB=mide_ab(LA,LB,seed))
def _boot(a):
    v,i=a;L=voynich(v,'aj');n=len({l['page'] for l in voynich(v,'re')});g=defaultdict(list);[g[l['page']].append(l) for l in L];r=random.Random(900+i);o=[]
    for j,p in enumerate(r.choices(sorted(g),k=n)):o+=[{**l,'page':f'{p}_{j}'} for l in g[p]]
    return v,i,mide(o,i),o
def _claro(a): lg,parte,s=a;return parte,todo(*genera('claro',lg,parte,s))
def _voy(a): p,d=a;return a,todo(voynich('A',p,d),voynich('B',p,d))
def prepara(nb=60):
    with Pool(8) as p:B=p.map(_boot,[(v,i) for v in 'AB' for i in range(nb)],chunksize=4);C=p.map(_claro,[(l,q,s) for l in('lat','ita') for q in('aj','re') for s in range(3)]);V=dict(p.map(_voy,[(q,d) for q in('aj','re') for d in('espacio','union')]))
    se={v:{k:float(np.nanstd([b[2][k] for b in B if b[0]==v])) for k in B[0][2] if k[0]!='_'} for v in 'AB'};o={v:{b[1]:b[3] for b in B if b[0]==v} for v in 'AB'};z=[mide_ab(o['A'][i],o['B'][i],i) for i in range(nb)];se['AB']={k:float(np.std([q[k] for q in z])) for k in z[0]}
    cero={q:{v:{k:(float(np.nanmedian([c[v][k] for p_,c in C if p_==q])) if k in CLARO else 0.) for k in se['A']} for v in 'AB'}|{'AB':dict(comun=0.,div=0.)} for q in('aj','re')}
    pickle.dump(dict(se=se,cero=cero,V=V,claro=C),open(INT+'ref13.pkl','wb'));return dict(se=se,cero=cero,V=V,claro=C)
def ref(): return pickle.load(open(INT+'ref13.pkl','rb'))
def puntua(M,R,parte,dud='espacio'):
    """M: medidas de un modelo. Devuelve puntos por submedida, por huella y ajuste medio"""
    V=R['V'][parte,dud];P={};D_={}
    for v,ks in(('A',[k for h in SUB for k in SUB[h]]),('B',[k for h in SUB for k in SUB[h]]),('AB',['comun','div'])):
        for k in ks:
            z=R['cero'][parte][v][k];t=V[v][k];x=M[v][k];d=t-z;tol=max(1.96*R['se'][v][k],.15*abs(d));p=(x-z)/d if d else float('nan')
            if x!=x or p!=p:P[v,k]=0. if x==x else float('nan');D_[v,k]=1.;continue
            P[v,k]=1. if abs(x-t)<=tol or (k in SINTOPE and p>=1) else .5 if .5<=p<=1.5 else 0.;D_[v,k]=min(abs(p-1),1) if not(k in SINTOPE and p>1) else 0.
    H_={h:float(np.nanmean([P[v,k] for v in 'AB' for k in SUB[h]])) for h in SUB};H_[6]=float(np.nanmean([P['AB','comun'],P['AB','div']]))
    return P,{h:H_[h] for h in range(1,8)},float(np.nanmean(list(D_.values())))
ver=lambda x:'cumple' if x>=.75 else 'parcial' if x>=.4 else 'falla'
def media(Ms):
    f=lambda v,k:(lambda q:float(np.nanmean(q)) if len(q) and not all(np.isnan(q)) else float('nan'))([m[v][k] for m in Ms]);return {v:{k:f(v,k) for k in Ms[0][v] if k!='_d'} for v in Ms[0]}
if __name__=='__main__':
    R=prepara();K=[k for h in SUB for k in SUB[h]]
    for v in 'AB':
        print(v,f"{'':12}"+' '.join(f'{k:>7}' for k in K))
        for n,q in(('ajuste',R['V']['aj','espacio'][v]),('RESERVA',R['V']['re','espacio'][v]),('res. union',R['V']['re','union'][v]),('cero re',R['cero']['re'][v]),('error tip.',R['se'][v])):print(f'{n:14}'+' '.join(f'{q[k]:7.2f}' for k in K),q.get('_d',''))
    print('AB',{n:{k:round(x,2) for k,x in R['V'][n]['AB'].items()} for n in R['V']},R['se']['AB'])
    P,H_,d=puntua(R['V']['aj','espacio'],R,'re');print('VALIDACION Voynich de ajuste contra reserva',{h:(round(x,2),ver(x)) for h,x in H_.items()},{k:v for k,v in P.items() if v<1});P,H_,d=puntua(R['V']['re','union'],R,'re');print('reserva con dudosos unidos',{h:round(x,2) for h,x in H_.items()})
