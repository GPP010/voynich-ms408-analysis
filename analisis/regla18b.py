"""Imitacion conjunta: se generan los renglones de cada bloque con el modelo de piezas de B mas reglas de bloque, y se mira si salen los tres rasgos. Parametros de media muestra; comparacion con la otra media."""
from regla18 import *
LY=lambda w:bool(re.search('ld?y$',w))
def saca(m,rg,n):
    o=[]
    while len(o)<n:
        x='^^'
        while len(x)<22:
            a=m.A[rg.choice(len(m.A),p=m.p(x[-2:]))]
            if a=='$':break
            x+=a
        if len(x)>2:o.append(x[2:])
    return o
def rasgos(L):
    L=[l for l in L if len(l)>=3];W=[w for l in L for w in l];I=[w for l in L for w in l[1:-1]];F=[l[-1] for l in L];p=lambda q,S:100*np.mean([bool(q(w)) for w in S])
    return np.array([p(lambda w:w.endswith('edy'),W),p(lambda w:'ed' in re.sub('e+dy$','',w),W),p(lambda w:w.endswith('al'),W),p(lambda w:w[-1]=='m',F),p(LY,F)])
def una2(a):
    t,s=a;rg=np.random.default_rng(100+s);src=W_(junta(G['M3B']+G['Bot2']));L=[[w for w in l['ws'] if ok(w)] for l in junta(G[t])];q=rg.permutation(len(L));h=len(L)//2;X=[L[i] for i in q[:h]];Y=[L[i] for i in q[h:]];WX=[w for l in X for w in l];o=[rasgos(Y)]
    for modo in(0,1,2):
        m=Mk(src);base=Mk(src)
        if modo==1:m.phi={('e','d'):base.tasa(WX,'e','d')}
        if modo==2:C=Counter();[C.update(zip('^'+w,w+'$')) for w in WX];m.phi={k:base.tasa(WX,*k) for k,n in C.items() if n>=8}|{('e','d'):base.tasa(WX,'e','d')}
        S=saca(m,rg,sum(map(len,Y)));i=0;Z=[]
        for l in Y:Z.append(S[i:i+len(l)]);i+=len(l)
        if modo:
            f=rasgos(X);pm,pl=f[3]/100,f[4]/100;fm=[w for w in TODO if w[-1]=='m'];fl=[w for w in TODO if LY(w)]
            for l in Z:
                if len(l)<3:continue
                u=rg.random()
                if u<pm:l[-1]=re.sub('.$','m',l[-1]) if re.search('[ao][lrn]$',l[-1]) else fm[rg.integers(len(fm))]
                elif u<pm+pl:l[-1]=re.sub('[lr]$','ly',l[-1]) if re.search('[ao][lr]$',l[-1]) else fl[rg.integers(len(fl))]
        o.append(rasgos(Z))
    return t,np.array(o)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(t,s) for t in('f58','O-S','A-G','Bot2','Baln') for s in range(8)]
    with Pool(8) as p:Z=p.map(una2,J)
    print('                               -edy   ed fuera   -al   cierre -m   cierre -l(d)y')
    for t in('f58','O-S','A-G','Bot2','Baln'):
        a=np.mean([z for k,z in Z if k==t],0)
        for n,r in zip(('real','modelo de B','B + e->d + cierre','B + pesos + e->d + cierre'),a):print(f'{t:5s}{n:26s}'+'  '.join(f'{x:6.1f}' for x in r))
