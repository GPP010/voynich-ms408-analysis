"""¿Que regla basta? Modelo que compone palabras signo a signo, aprendido en B; se le anade una regla estimada en media muestra de cada bloque y se puntua en la otra media.
Escala: 0 = modelo de B sin tocar, 100 = modelo aprendido en el propio bloque con el mismo texto."""
from termina18 import *
G=nombre();AB=None
def W_(L):return [w for l in L for w in l['ws'] if ok(w)]
class Mk:
    def __init__(s,W,base=None,k=4.):
        s.A=sorted(set(''.join(TODO))|{'$'});s.ia={a:i for i,a in enumerate(s.A)};n=len(s.A);s.c2=defaultdict(lambda:np.zeros(n));s.c1=defaultdict(lambda:np.zeros(n));s.base,s.k=base,k;s.phi=None
        for w in W:
            x='^^'+w+'$'
            for i in range(2,len(x)):s.c2[x[i-2:i]][s.ia[x[i]]]+=1;s.c1[x[i-1]][s.ia[x[i]]]+=1
        s.u=sum(s.c1.values())+.2;s.u=s.u/s.u.sum();s.m={}
    def p(s,c):
        if c in s.m:return s.m[c]
        if s.base is not None:v=s.base.p0(c);v=(s.c2.get(c,0*s.u)+s.k*3*v)/(s.c2.get(c,0*s.u).sum()+s.k*3)
        else:v=(s.c1.get(c[1],0*s.u)+s.k*s.u)/(s.c1.get(c[1],0*s.u).sum()+s.k);v=(s.c2.get(c,0*s.u)+s.k*v)/(s.c2.get(c,0*s.u).sum()+s.k)
        if s.phi:
            v=v.copy()
            for (a,b),f in s.phi.items():
                if c[1]==a:v[s.ia[b]]*=f
            v/=v.sum()
        s.m[c]=v;return v
    p0=p
    def lp(s,w):
        x='^^'+w+'$';return sum(math.log(s.p(x[i-2:i])[s.ia[x[i]]]) for i in range(2,len(x)))
    def tasa(s,W,a,b):
        """factor que iguala las veces esperadas de a->b con las vistas"""
        o=e=0;P=[]
        for w in W:
            x='^^'+w+'$'
            for i in range(2,len(x)):
                if x[i-1]==a:P.append(s.p(x[i-2:i])[s.ia[b]]);o+=x[i]==b
        P=np.array(P);f=1.
        for _ in range(60):q=P*f/(P*f+1-P);f*=(o+.3)/(q.sum()+.3)
        return f
TODO=[w for u in unidades() for w in W_(u['L'])]
def fam(W,s=.5):c=np.bincount([rt(w)[1] for w in W],minlength=NG)+s;return c/c.sum()
def una(a):
    t,s=a;rg=np.random.default_rng(s);B=[u for u in G['M3B']+G['Bot2']];src=W_(junta(B));L=junta(G[t]);q=rg.permutation(len(L));h=len(L)//2;X=W_([L[i] for i in q[:h]]);Y=W_([L[i] for i in q[h:]])
    m=Mk(src);l0=np.array([m.lp(w) for w in Y]);tope=Mk(X,base=m);l9=np.array([tope.lp(w) for w in Y])
    r=Mk(src);f=m.tasa(X,'e','d');r.phi={('e','d'):f};l1=np.array([r.lp(w) for w in Y])
    pb,pf=fam(src),fam(X);g=np.log(pf/pb);gi=np.array([rt(w)[1] for w in Y]);l2=l0+g[gi]
    e=np.log((pf[0]/pb[0],(1-pf[0])/(1-pb[0])));l3=l0+np.where(gi==0,e[0],e[1])
    # todos los pares de signos con peso propio
    r2=Mk(src);C=Counter();[C.update(zip('^'+w,w+'$')) for w in X];r2.phi={k:m.tasa(X,*k) for k,n in C.items() if n>=8} ;l4=np.array([r2.lp(w) for w in Y]);d=(l9-l0).mean()
    return t,[(x-l0).mean()/d for x in(l1,l3,l2,l4)]+[d/math.log(2),f]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:Z=p.map(una,[(t,s) for t in('f58','O-S','A-G','Baln') for s in range(8)])
    print('parte de la distancia a B que cubre cada regla (100 = aprender el bloque entero)')
    for t in('f58','O-S','A-G','Baln'):
        a=np.array([z[1] for z in Z if z[0]==t]);m=a.mean(0);print(f'  {t:5s} apagar/encender e->d {100*m[0]:.0f}%  | solo peso de -edy {100*m[1]:.0f}%  | pesos de 16 terminaciones {100*m[2]:.0f}%  | pesos de todos los pares {100*m[3]:.0f}%  | distancia {m[4]:.2f} bits/palabra; factor e->d {m[5]:.3f}')
