"""Seccion 25, POSTERIOR al sello: ¿son frases las parejas repetidas? a) quitando las que juntas forman una palabra que existe, o con un trozo de un signo; b) resta del orden inverso; c) errores quitando hojas."""
from comprueba25 import *
def cuenta(L,quita):
    z=np.zeros(4);tot=np.zeros(2)
    U={w for l in L for w in l['ws']}
    for x in por_bloque(L).values():
        t,g,_,W=aplana(x);R,lam,V,_=parejas(t,W,g,listar=1)
        ma=lambda k:quita and(V[k[0]]+V[k[1]] in U or min(len(V[k[0]]),len(V[k[1]]))<2)
        for k,n in R.items():
            m=ma(k);tot+=(n*(n-1)/2,m*n*(n-1)/2)
            if not m:z[0]+=n*(n-1)/2;z[2]+=n*R.get(k[::-1],0)/2
        for k,e in lam.items():
            if not ma(k):z[1]+=e*e/2;z[3]+=e*lam.get(k[::-1],0)/2
    a,b=math.log2((z[0]+1)/(z[1]+1)),math.log2((z[2]+1)/(z[3]+1));return a,b,a-b
def u1(a):
    m,v,s,h=a;L=fuente(m,v,s)
    if h:L=[l for l in L if l['fold']!=h]
    return a,cuenta(L,0)+cuenta(L,1)
if __name__=='__main__':
    M=['piezas','pag','nbc','nbpc','timm','celso','cocina'];J=[('voynich',v,0,h) for v in 'AB' for h in [None]+sorted({l['fold'] for l in corpus(v)})]+[(m,v,s,None) for m in M for v in 'AB' for s in range(37,45)]
    with Pool(8) as p:Z=p.map(u1,J,chunksize=1)
    print('log2: mismo orden, orden inverso, resta || lo mismo sin las parejas que juntas forman palabra o llevan un trozo de un signo')
    for v in 'AB':
        b=next(np.array(o) for (m,w,_,h),o in Z if m=='voynich' and w==v and not h);H=np.array([o for (m,w,_,h),o in Z if m=='voynich' and w==v and h]);n=len(H);e=np.sqrt((n-1)/n*((H-H.mean(0))**2).sum(0));print(v,f"{'VOYNICH (error, quitando hojas)':38}",' '.join(f'{x:6.2f}±{y:4.2f}' for x,y in zip(b,e)))
        for m in M:
            x=np.array([o for (q,w,_,_),o in Z if q==m and w==v]);print(v,f'{MODN[m]:38}',' '.join(f'{a:6.2f}±{c:4.2f}' for a,c in zip(x.mean(0),x.std(0))))
