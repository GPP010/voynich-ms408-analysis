"""Seccion 28, POSTERIOR al sello. Uso: posterior28.py lista | rimas | bloques | nueces"""
import sys
from calibra28 import *
from juicio28 import *
import rimas28
def lista():
    """que parejas sin parecido llevan el exceso de orden del Voynich"""
    for v in 'AB':
        T=Counter()
        for h in(0,1):_,l=pregunta28(mitad(v,h),listar=1);T.update(l)
        # el exceso se reparte entre la pareja y su inversa
        D=Counter();pos=sum(x for x in T.values() if x>0);tot=sum(T.values());z=T.most_common(18);print(f'{v}: exceso de orden (parejas repetidas menos invertidas, vistas menos esperadas) {tot:.0f}; las 10 primeras parejas suman {sum(x for _,x in z[:10]):.0f} ({100*sum(x for _,x in z[:10])/pos:.0f} % de lo positivo)');print('   ',' | '.join(f'{b.replace("(","").replace(")","")}: {x} {y} {n:+.0f}' for (b,x,y),n in z))
def _ri(a):
    m,v,s=a;G=defaultdict(list);[G[l['fold']].append(l) for h in(0,1) for l in haz28(m,v,h,s)];return a,rimas28.suma(rimas28.rimas([l for f in dict.fromkeys(l['fold'] for l in corpus(v)) for l in G[f]]))
def rimas_():
    with Pool(8) as p:Z=p.map(_ri,[(m,v,s) for m in('S1','S2') for v in 'AB' for s in range(1000,1008)],chunksize=1)
    V=rimas28.suma(pickle.load(open(INT+'rim28v.pkl','rb')))
    for v in 'AB':
        f=lambda o:[rimas28.razon(o,v,0,[d]) for d in range(1,7)]+[rimas28.razon(o,v,2,[1])];print(v,'Voynich dentro 1 a 6',np.round(f(V)[:6],2).tolist(),'al saltar %+.2f'%f(V)[6])
        for m in('S1','S2'):X=np.array([f(o) for a,o in Z if a[:2]==(m,v)]).mean(0);print(v,m,'     dentro 1 a 6',np.round(X[:6],2).tolist(),'al saltar %+.2f'%X[6])
def _bl(a):
    m,v,h,s=a;L=mitad(v,1-h) if m=='voynich' else haz28(m,v,h,s);return a,{b:menos([l for l in L if blk(l)==b],s)[FIL[0]][:2] for b in BLK[v]}
def bloques():
    with Pool(8) as p:Z=dict(p.map(_bl,[('voynich',v,h,0) for v in 'AB' for h in(0,1)]+[('S1',v,h,s) for v in 'AB' for h in(0,1) for s in range(1000,1024)],chunksize=2))
    for v in 'AB':
        for b in BLK[v]:
            x=np.mean([Z['voynich',v,h,0][b] for h in(0,1)],0);X=np.array([np.mean([Z['S1',v,h,s][b] for h in(0,1)],0) for s in range(1000,1024)]);z=(x-X.mean(0))/X.std(0,ddof=1)/math.sqrt(1+1/24);print(f'{v} {b:3} orden Voynich {x[0]:+.2f} S1 {X[:,0].mean():+.2f} z {z[0]:+.1f} | parejas Voynich {x[1]:+.2f} S1 {X[:,1].mean():+.2f} z {z[1]:+.1f}')
def variante(ca,cb,lag=1):
    """la misma pregunta con otro enlace en lo esperado (ca, cb: lo que cuenta de cada palabra) o a otra distancia"""
    import medidas28
    s=open('medidas28.py').read();s=s.replace('w[-enl:] for w in V','CA_(w) for w in V').replace('w[:enl] for w in V','CB_(w) for w in V').replace('(t[1:]>=0)&(t[:-1]>=0)&(r[1:]==r[:-1])&(t[1:]!=t[:-1])','(t[LAG_:]>=0)&(t[:-LAG_]>=0)&(r[LAG_:]==r[:-LAG_])&(t[LAG_:]!=t[:-LAG_])').replace('b=t[i+1];p=g[2][i]','b=t[i+LAG_];p=g[2][i]');assert s.count('CA_')==1 and s.count('CB_')==1 and s.count('LAG_')==7,s.count('LAG_')
    n={'CA_':ca,'CB_':cb,'LAG_':lag,'__name__':'v'};exec(compile(s,'variante','exec'),n);return n['menos']
def fam(w):
    """familia: comienzo (qo-, ch-/sh-, d-, o- con t/k, otra o-, a-, y-, otras) y ultimo signo"""
    return ('q' if w[0]=='q' else 'C' if w[0] in 'CS' else 'ot' if w[0]=='o' and len(w)>1 and w[1] in 'tkpfTKPF' else w[0] if w[0] in 'oday' else 'x')+w[-1]
VARI={'como en el sello':(lambda w:w[-1],lambda w:w[0],1),'descontando familias (comienzo y final de las dos)':(fam,fam,1),'a 2 palabras':(lambda w:w[-1],lambda w:w[0],2),'a 3 palabras':(lambda w:w[-1],lambda w:w[0],3),'a 4 palabras':(lambda w:w[-1],lambda w:w[0],4)}
_mv={}
def _va(a):
    m,v,h,s=a;L=mitad(v,1-h) if m=='voynich' else haz28(m,v,h,s);o={}
    for k,x in VARI.items():
        if k not in _mv:_mv[k]=variante(*x)
        o[k]=_mv[k](L,s,4)[FIL[0]][:2]
    return a,o
def familias():
    with Pool(8) as p:Z=dict(p.map(_va,[('voynich',v,h,1) for v in 'AB' for h in(0,1)]+[(m,v,h,s) for m,n in(('S1',14),('S2',6)) for s in range(1000,1000+n) for h in(0,1) for v in 'AB'],chunksize=4))
    for k in VARI:
        T={m:np.array([[np.mean([Z[m,v,h,s][k] for h in(0,1)],0) for v in 'AB'] for s in R]) for m,R in(('voynich',[1]),('S1',range(1000,1014)),('S2',range(1000,1006)))};x=T['voynich'][0];z,c=zetas(x,T['S1']);print(f'{k:50} '+' | '.join(f'{n} {v} Voynich {x[i,j]:+.2f} S1 {T["S1"][:,i,j].mean():+.2f} (z {z[i,j]:+.1f}) S2 {T["S2"][:,i,j].mean():+.2f}' for j,n in enumerate(('orden','parejas')) for i,v in enumerate('AB')),'| juntas orden %+.1f parejas %+.1f'%tuple(c))
if __name__=='__main__':{'lista':lista,'rimas':rimas_,'bloques':bloques,'familias':familias}[sys.argv[1]]()
