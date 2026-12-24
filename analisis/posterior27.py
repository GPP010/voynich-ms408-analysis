"""Seccion 27, POSTERIOR al sello. Uso: posterior27.py bits | parejas | hojas | fuerza"""
import sys
from calibra27 import *
from juicio27 import *
def bits():
    """probabilidad exacta de la cadena de signos, sin el limite de la bolsa"""
    from palabras21 import Escape,UnCambio,PPiezas
    F=[]
    for v in 'AB':
        for h in(0,1):
            tr=mitad(v,h);ot=mitad('B' if v=='A' else 'A',h);VT=VIS[v,h]|VIS['B' if v=='A' else 'A',h];E=Escape([w for l in tr for w in l['ws'] if ok(w)]);M=Comp(LIM(tr)+LIM(ot))
            for b in BLK[v]:
                W=LIM([l for l in tr if blk(l)==b]);P=PPiezas(M,pesos_n(M,W,None));U=UnCambio([w for l in tr if blk(l)==b for w in l['ws'] if ok(w)])
                F+=[(v,w,*[-math.log2(.95*p(w)+.05*E(w)) for p in(P,U)]) for l in mitad(v,1-h) if blk(l)==b for w in l['ws'] if ok(w) and w not in VT]
    for v in 'AB':X=np.array([f[2:] for f in F if f[0]==v]);print(v,len(X),'palabras nuevas: cadena de signos (S1 y S2) %.2f bits | palabra conocida con un signo cambiado %.2f'%tuple(X.mean(0)))
def dist(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
CLP=['a un signo','a dos signos','mismo final (2)','mismo comienzo (2)','sin parecido']
def clase(a,b):
    d=dist(a,b)
    return 0 if d==1 else 1 if d==2 and min(len(a),len(b))>=4 else 2 if a[-2:]==b[-2:] else 3 if a[:2]==b[:2] else 4
import functools
clase=functools.lru_cache(None)(clase)
def _pa(a):
    from comprueba25 import parejas
    m,v,h,s=a;L=mitad(v,1-h) if m=='voynich' else haz27(m,v,h,s);voc={w for l in L for w in l['ws']};o=np.zeros((5,2))
    for x in por_bloque(L).values():
        t,g,_,W=aplana(x);R,lam,V,_=parejas(t,W,g,listar=1);q=lambda k:(lambda a,b:a+b in voc or b+a in voc or min(len(a),len(b))<2)(V[k[0]],V[k[1]])
        # se juntan los dos ordenes; las parejas con menos de 0,1 veces esperadas aportan casi nada y se saltan
        for S,j in((R,0),(lam,1)):
            U=defaultdict(float)
            for (y,z),n in S.items():U[(y,z) if y<z else (z,y)]+=n
            for k,z in U.items():
                if z>=(2 if j==0 else .1) and not q(k):o[clase(*sorted((V[k[0]],V[k[1]]))),j]+=z*(z-1)/2 if j==0 else z*z/2
    return a,o
def parejas_():
    """parejas vecinas repetidas en cualquier orden, sin partidas, segun lo que se parecen las dos palabras"""
    J=[('voynich',v,h,0) for v in 'AB' for h in(0,1)]+[(m,v,h,s) for m in('S1','S2') for v in 'AB' for h in(0,1) for s in range(1000,1006)]
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 8) as p:Z=p.map(_pa,J,chunksize=2)
    print('vistas/esperadas y log2; media de las dos mitades')
    for v in 'AB':
        for m in('voynich','S1','S2'):
            T=defaultdict(lambda:np.zeros((5,2)));[T[a[3]].__iadd__(o) for a,o in Z if a[0]==m and a[1]==v];X=np.array(list(T.values()));l=np.log2((X[:,:,0]+1)/(X[:,:,1]+1));print(v,f'{m:8}',' | '.join(f'{c}: {X[:,i,0].mean():.0f}/{X[:,i,1].mean():.0f} {l[:,i].mean():+.2f}'+(f' (±{l[:,i].std():.2f})' if len(l)>1 else '') for i,c in enumerate(CLP)))
def hojas():
    """la ventaja al quitar cada hoja de prueba, con las dos formas de contar parejas"""
    for f,K in(('voy27.pkl',CLV),('voy27b.pkl',CLB)):
        Z,x,se,r,ver,B=pickle.load(open(INT+f,'rb'));o=[]
        for (v,h,q),m in Z.items():
            if q is None:continue
            y={w:x[w].copy() for w in 'AB'};y[v]=np.array([(m[k]+Z[v,1-h,None][k])/2 for k in K]);o.append((juzga27(y,B)['total'],q))
        print(K[1],'ventaja total',round(r['total'],2),'| quitando cada hoja:',f'{min(o)[0]:+.2f} ({min(o)[1]}) a {max(o)[0]:+.2f} ({max(o)[1]}); positiva en {sum(a>0 for a,_ in o)} de {len(o)}');g=np.random.default_rng(1);d=[juzga27({v:x[v]+se[v]*g.normal(size=8) for v in 'AB'},B)['total'] for _ in range(4000)];print('   con el error del Voynich: 95 %% entre %+.1f y %+.1f; a favor de S1 en el %.0f %%'%(*np.percentile(d,[2.5,97.5]),100*np.mean(np.array(d)>0)))
def refuerza(g):
    """S2 (o S1) con el enlace y los margenes elevados a g: mas empeño del escriba al elegir homofono"""
    import modelo27
    o=modelo27.bolsa27
    def f(h,s):
        BB=o(h,s)
        for B in BB.values():
            if getattr(B,'_g',1)!=g:
                e=1e-300;B._g=g;B.enl={k:x**g for k,x in B.enl.items()};r=lambda x,b:np.where(b>0,b*np.minimum((x/np.maximum(b,e)),1e6)**g,0);B.ini={k:r(x,B.f) for k,x in B.ini.items()};B.ab=r(B.ab,B.f);B.fin={k:r(x,B.ff) for k,x in B.fin.items()}
        return BB
    modelo27.bolsa27=f
def _fu(a):
    g,s=a;import modelo27
    if not hasattr(modelo27,'_orig'):modelo27._orig=modelo27.bolsa27
    modelo27.bolsa27=modelo27._orig;modelo27._bl.clear();modelo27._cl.clear();refuerza(g);_,M=nueve(('S2',s));k=[]
    for v in 'AB':k.append(np.mean([(lambda L:[indice(L,{w for l in L for w in l['ws']},'simetrico')[i] for i in(0,1,2)])(haz27('S2',v,h,s)) for h in(0,1)],0))
    return a,M,k
def fuerza():
    G=(1.,1.5,2.,3.)
    with Pool(8) as p:Z=p.map(_fu,[(g,s) for g in G for s in range(1000,1008)],chunksize=2)
    for g in G:t,h,_,_=puntua24([M for a,M,_ in Z if a[0]==g]);k=np.mean([k for a,_,k in Z if a[0]==g],0);print(f'S2 con enlace y margenes a la {g}: 9 pruebas {t:.2f} |',' '.join(f'{x:.2f}' for x in h),'| orden propio A %.2f B %.2f | parejas sin partidas (log2) A %.2f B %.2f'%(k[0][0],k[1][0],math.log2(k[0][1]/k[0][2]),math.log2(k[1][1]/k[1][2])))
if __name__=='__main__':{'bits':bits,'parejas':parejas_,'hojas':hojas,'fuerza':fuerza}[sys.argv[1]]()
