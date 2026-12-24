"""Seccion 23: potencia. Inventa los comienzos (y, si toca, el ancho) con efectos conocidos; no mira que comienzo real va con que ancho."""
from hueco23 import *
from multiprocessing import Pool
_Z=None
def base():
    global _Z
    if _Z is None:_Z=[q for q in espacios() if not q['dud']]
    return _Z
def inventa(tipo,beta,seed):
    """tipo 'lugar': el hueco (folio+renglon+ruido) se fija antes y la fuerza del enlace baja con el. 'pareja': fuerza 1 siempre, pero las parejas preferidas se escriben mas juntas. beta=0: enlace fijo"""
    rg=np.random.default_rng(seed);Z=base();y=np.array([q['y'] for q in Z]);n=len(Z);r=aditivo(Z,y,[FO_,IZ,DE]);r=r[rg.permutation(n)];re=sorted({q['n'] for q in Z});ef=dict(zip(re,rg.normal(0,.088,len(re))));fo=sorted({q['p'] for q in Z});ff=dict(zip(fo,rg.normal(0,.085,len(fo))));u=r*.97+np.array([ef[q['n']]+ff[q['p']] for q in Z])
    m=lambda f:(lambda g:{k:np.mean(v)-y.mean() for k,v in g.items()})((lambda g:([g[f(q)].append(q['y']) for q in Z],g)[1])(defaultdict(list)));ma,mb=m(IZ),m(DE);G=defaultdict(Counter);[G[q['p']].update([q['b']]) for q in Z];Gv=defaultdict(Counter);[Gv[q['v']].update([q['b']]) for q in Z];o=[]
    L={v:list(c) for v,c in Gv.items()};pr={p:np.array([G[p][b]+20*Gv[v][b]/sum(Gv[v].values()) for b in L[v]]) for p,v in {(q['p'],q['v']) for q in Z}}
    for i,q in enumerate(Z):
        K=L[q['v']];s=np.array([q['S'].get((q['a'],b),0.) for b in K]);l=max(0,1+beta*u[i]) if tipo=='lugar' else 1.;w=pr[q['p']]*np.exp(l*s);j=rg.choice(len(K),p=w/w.sum());o.append(dict(q,b=K[j],w='qo' if K[j]=='q' else K[j]+'x',y=float(np.clip(y.mean()+u[i]+ma[q['a']]+mb[K[j]]+(beta*.13*s[j] if tipo=='pareja' else 0),0,3))))
    return o
def uno(a):
    t,b,s=a;R=tres(inventa(t,b,s),np.random.default_rng(s+999),120);Zp=inventa(t,b,s);v=regla(R,pendiente_pareja(Zp,np.random.default_rng(s),300)[1]);return t,b,v,R['bruto'][0],R['limpio'][0],R['soltura'][0]
def uno_qo(a):
    b,s=a;F=[q for q in inventa('lugar',b,s) if q['v']=='B'];R=qo(F,np.random.default_rng(s),120);return b,R[0],regla({'limpio':R,'bruto':R,'soltura':R})[0]
if __name__=='__main__':
    import sys
    N=int(sys.argv[1]) if len(sys.argv)>1 else 24;C=[('lugar',0.),('lugar',-.35),('lugar',-.7),('pareja',-.35),('pareja',-.7)]
    with Pool(8) as p:X=p.map(uno,[(t,b,s) for t,b in C for s in range(N)],chunksize=1)
    for t,b in C:
        x=[z for z in X if z[:2]==(t,b)];print(f"\n{t} beta {b}:",dict(Counter(z[2][0] for z in x)),dict(Counter(z[2][1] for z in x)))
        for i,k in((3,'bruto'),(4,'limpio'),(5,'soltura')):a=np.array([z[i] for z in x]);print('  ',k,'fuerza por tramo',a.mean(0)[:-2].round(2),'pendiente %.2f (de %.2f a %.2f)'%(a[:,-1].mean(),*np.percentile(a[:,-1],(5,95))))
        print('   ancho del IC de la pendiente limpia %.2f, soltura %.2f; muy ancho/estrecho %.2f'%(np.mean([z[2][3][2]-z[2][3][1] for z in x]),np.mean([z[2][4][2]-z[2][4][1] for z in x]),np.mean([z[2][2][0] for z in x])))
    # controles: que diferencias se podrian ver
    Z=base();rg=np.random.default_rng(1);B_=[q for q in Z if q['v']=='B']
    o,B,n,_=o_horca([dict(q,y=y) for q,y in zip(B_,rg.permutation([q['y'] for q in B_]))],rg);print('\no- ante horca, B, anchos barajados: % por cuartil',o.round(1),'n',n,'error tipico de la diferencia %.1f puntos'%(B[:,-1]-B[:,0]).std())
    F=inventa('lugar',0.,5);l=rg.random(len(F))<.35;F=[dict(q,dud=bool(x)) for q,x in zip(F,l)];o,B,n,m=dudoso(F,rg);print('dudoso inventado (sin diferencia): fuerzas',o.round(2),'n',n,'anchos',np.round(m,2),'error tipico de la diferencia %.2f'%(B[:,0]-B[:,1]).std())
    with Pool(8) as p:X=p.map(uno_qo,[(b,s) for b in(0.,-.7) for s in range(24)],chunksize=1)
    for b in(0.,-.7):x=[z for z in X if z[0]==b];a=np.array([z[1] for z in x]);print('qo tras -y, inventado, beta',b,': log razon por tramo',a.mean(0)[:4].round(2),'pendiente %.2f (de %.2f a %.2f)'%(a[:,-1].mean(),*np.percentile(a[:,-1],(5,95))),dict(Counter(z[2] for z in x)))
