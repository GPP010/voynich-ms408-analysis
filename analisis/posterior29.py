"""Seccion 29, POSTERIOR al sello: que parejas llevan la prediccion entre manos, otras familias, sin margenes y comparacion con S2"""
import sys
from manos29 import *
import manos29
def raiz(w):
    g=[c for c in w if c in 'tkpfTKPF'];return g[0] if g else '-'
EXTRA={'primero, ultimo y largo':lambda w:w[0]+w[-1]+str(min(len(w),7)),'primero, horca y ultimo':lambda w:w[0]+raiz(w)+w[-1],'dos primeros y dos ultimos':lambda w:w[:2]+'.'+w[-2:]}
def caso(c):
    L=[bloqueB('B2'),bloqueB('S3')]
    if c=='sin las dos primeras ni las dos ultimas del renglon':L=[[{**l,'ws':l['ws'][2:-2]} for l in x if len(l['ws'])>5] for x in L]
    elif c=='sin ch-/sh-...y con qo-':
        # se quitan esas celdas de lo visto y de lo esperado, en las tres preguntas
        viejo=manos29.mano
        def sin(L,voc):
            V,R,E=viejo(L,voc);A=np.array([w[0] in 'CS' and w[-1]=='y' for w in V]);B=np.array([w[:2]=='qo' for w in V]);m=~(np.outer(A,B)|np.outer(B,A));return V,R*m,E*m
        manos29.mano=sin
    elif c=='esperado segun el sitio en el renglon':
        # cada pagina se divide en tres: parejas que abren renglon, que lo cierran y las demas
        va=manos29.aplana
        def ap(L):
            t,g,V,W=va(L);r=g[0];n=len(r);ab=np.r_[True,r[1:]!=r[:-1]];ci=np.r_[r[1:]!=r[:-1],True];k=np.where(ab,0,np.where(np.r_[ci[1:],True],2,1));g=list(g);g[2]=g[2]*3+k;return t,g,V,W
        manos29.aplana=ap
    elif c[:5]=='menos':
        # mismos tamanos que al quitar los margenes, pero quitando renglones al azar
        r=random.Random(c);M=[]
        for x,n in zip(L,(1529,3554)):
            q=n/len([1 for l in x for _ in l['ws'][1:]])/{1529:3395/5456,3554:6350/9393}[n];M.append([l for l in x if r.random()<q])
        L=M
    elif c in EXTRA:manos29.FAMS[PRI]=EXTRA[c]
    o=duelo(*L,seed=1,ns=2000,barrido=0);return c,o
def lista():
    L=[bloqueB('B2'),bloqueB('S3')];voc={w for x in L for l in x for w in l['ws']};H=[mano(x,voc) for x in L];W,X,Y,k,n,R,E=comun(*H,FAMS[PRI]);l=[]
    for r,e in zip(R,E):F=(np.bincount(k,weights=r,minlength=n)+.5)/(np.bincount(k,weights=e,minlength=n)+.5);l.append(e*F[k])
    s=(R[0]-l[0])*(R[1]-l[1])/np.sqrt((l[0]+.5)*(l[1]+.5));ix={(x,y):i for i,(x,y) in enumerate(zip(X,Y))};q=(R[0]>l[0])&(R[1]>l[1]);print('parejas que sobran en las dos manos (vistas/esperadas con su familia) mano 2 | mano 3 | al reves mano 2 | mano 3')
    for i in np.argsort(-s*q)[:18]:j=ix.get((Y[i],X[i]));print(f'  {W[X[i]]:9}{W[Y[i]]:9} {R[0][i]:.0f}/{l[0][i]:.1f} | {R[1][i]:.0f}/{l[1][i]:.1f} | '+(f'{R[0][j]:.0f}/{l[0][j]:.1f} | {R[1][j]:.0f}/{l[1][j]:.1f}' if j is not None else '-'))
    T=[tabla(h,FAMS[PRI]) for h in H];K=[(a,b) for a,b in T[0] if (a,b) in T[1] and T[0][a,b][1]>12 and T[1][a,b][1]>12];K.sort(key=lambda z:-min(T[0][z][0]/T[0][z][1],T[1][z][0]/T[1][z][1]));print('familias que se buscan en las dos manos:',' | '.join(f'{a[0]}-{a[1]} {b[0]}-{b[1]} {T[0][a,b][0]:.0f}/{T[0][a,b][1]:.0f} {T[1][a,b][0]:.0f}/{T[1][a,b][1]:.0f}' for a,b in K[:9]));K.sort(key=lambda z:max(T[0][z][0]/T[0][z][1],T[1][z][0]/T[1][z][1]));print('familias que se evitan en las dos:',' | '.join(f'{a[0]}-{a[1]} {b[0]}-{b[1]} {T[0][a,b][0]:.0f}/{T[0][a,b][1]:.0f} {T[1][a,b][0]:.0f}/{T[1][a,b][1]:.0f}' for a,b in K[:9]))
def situa():
    Z=pickle.load(open(INT+'manos29c.pkl','rb'));o=pickle.load(open(INT+'manos29v.pkl','rb'))['manos',None]
    for n,q in(('familias',('1',PRI)),('parejas','2'),('sentido','3')):
        f=lambda o:sum(o[q]['g'])/sum(o['n'])*1000;x=f(o);print(f'{n}: bits por 1000 parejas, Voynich {x:.1f} |',' | '.join(f"{m} {np.mean(v):.1f} ({min(v):.1f} a {max(v):.1f}), por debajo del Voynich {sum(a<x for a in v)}/{len(v)}" for m,_ in CON for v in [[f(b) for a,b in Z if a[0]==m]]))
def control(a):
    m,s_=a;manos29.FAMS[PRI]=EXTRA['dos primeros y dos ultimos'];return a,duelo(*texto29(m,s_),seed=s_,ns=200,barrido=0)
if __name__=='__main__':
    if sys.argv[1]=='control':
        with Pool(8) as p:Z=p.map(control,[(sys.argv[2],1000+i) for i in range(8)],chunksize=1)
        print(f'familia mas fina (dos primeros y dos ultimos), {NOM29[sys.argv[2]]}:',' | '.join(f"{n}: SI {sum(si(o[q]) for a,o in Z)}/8, z {np.mean([o[q]['z'] for a,o in Z]):+.1f}, bits por 1000 {np.mean([sum(o[q]['g'])/sum(o['n'])*1000 for a,o in Z]):.1f}" for n,q in(('parejas','2'),('sentido','3'))));sys.exit()
    situa();lista()
    with Pool(8,maxtasksperchild=1) as p:
        for c,o in p.map(caso,list(EXTRA)+['sin las dos primeras ni las dos ultimas del renglon','sin ch-/sh-...y con qo-','esperado segun el sitio en el renglon']+[f'menos renglones, azar {k}' for k in range(8)],chunksize=1):print(f'{c}: parejas {o["n"]} |',' | '.join(f"{n}: {o[q]['g'][0]:+.0f} y {o[q]['g'][1]:+.0f} bits, z {o[q]['z']:+.1f}, p {o[q]['p']:.4f}" for n,q in(('familias',('1',PRI)),('parejas','2'),('sentido','3'))))
