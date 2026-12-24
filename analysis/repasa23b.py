"""Seccion 23, repaso de Currier A con los textos del modelo: comienzo, cierre y correlacion de los espacios. Sin criterio sellado. Uso: repasa23b.py"""
import explora22b as EXP,duelo22 as D
from explora22b import *
from corre22b import elige
from huella import externos,internos,oe,lo,rk,rho
from multiprocessing import Pool
def g(a):
    m,v,sd,par,ini=a;return a[:3],sum((EXP.haz(m,v,k,sd,par[v,k],ini) for k in range(3)),[])
def pares(E,I,m=5):
    f,_=oe(E);i,_=oe(I);return {z:(lo(f[z]),lo(i[z]),f[z][1]) for z in f if z in i and f[z][1]>=m and i[z][1]>=m}
R2=lambda d:rho([x[0] for x in d.values()],[x[1] for x in d.values()])
def sinb(L):return [dict(l,ws=l['ws'][1:-1],du=l['du'][1:-1]) for l in L if len(l['ws'])>3]
if __name__=='__main__':
    P=elige()['Pt libre']
    with Pool(6) as p:Z=p.map(g,[('P',v,s,P,'dos') for v in 'AB' for s in range(6)],chunksize=1)
    for v in 'AB':
        V=corpus(v);M=[x for q,x in Z if q[1]==v];eV,iV=externos(V),internos(V);dV=pares(eV,iV);print(f'\n== {v}: correlacion de los espacios (parejas raras entre palabras frente a raras dentro)')
        h=sorted({l['fold'] for l in V});r=random.Random(3);B=[]
        por={x:[l for l in V if l['fold']==x] for x in h}
        for _ in range(200):J=[l for x in r.choices(h,k=len(h)) for l in por[x]];B.append(R2(pares(externos(J),internos(J))))
        print('  Voynich %.2f (%.2f a %.2f) parejas %d | sin la primera ni la ultima palabra %.2f'%(R2(dV),*np.percentile(B,(2.5,97.5)),len(dV),R2(pares(externos(sinb(V)),iV))));f=lambda F:np.mean([F(x) for x in M]);print('  modelo %.2f | sin bordes %.2f | espacios del modelo con interiores reales %.2f | espacios reales con interiores del modelo %.2f'%(f(lambda x:R2(pares(externos(x),internos(x)))),f(lambda x:R2(pares(externos(sinb(x)),internos(x)))),f(lambda x:R2(pares(externos(x),iV))),f(lambda x:R2(pares(eV,internos(x))))))
        me=defaultdict(list);mi_=defaultdict(list)
        for x in M:
            for z,t in pares(externos(x),internos(x)).items():me[z].append(t[0]);mi_[z].append(t[1])
        K=[z for z in dV if len(me[z])==len(M)];print('  tablas: entre palabras, modelo frente a real %.2f | dentro, modelo frente a real %.2f (%d parejas comunes)'%(rho([dV[z][0] for z in K],[np.mean(me[z]) for z in K]),rho([dV[z][1] for z in K],[np.mean(mi_[z]) for z in K]),len(K)));print('  correlacion en las comunes: real %.2f, modelo %.2f'%(R2({z:dV[z] for z in K}),rho([np.mean(me[z]) for z in K],[np.mean(mi_[z]) for z in K])))
        a=[rk([dV[z][0] for z in K]),rk([dV[z][1] for z in K]),rk([np.mean(me[z]) for z in K]),rk([np.mean(mi_[z]) for z in K])];n=len(K);zz=[(x-x.mean())/x.std() for x in a];c=zz[0]*zz[1]-zz[2]*zz[3];o=np.argsort(-c);print('  parejas que mas correlacion quitan al modelo (pareja, log2 obs/esp entre palabras real y modelo, dentro real y modelo):');[print('   ','|'.join(K[i]),f'{dV[K[i]][0]:+.2f} {np.mean(me[K[i]]):+.2f} | {dV[K[i]][1]:+.2f} {np.mean(mi_[K[i]]):+.2f} | esperados {dV[K[i]][2]:.0f} | {c[i]/n:+.3f}') for i in o[:12]]
        # cierre y comienzo
        SF=['l','r','o','n','y','m','d','s']
        def fin(L,modo):
            F,I=Counter(),Counter()
            for l in L:
                w=l['ws']
                if len(w)<4:continue
                if ok(w[-1]):F[w[-1][-1]]+=1
                I.update(x[-1] for x in (w[:-1] if modo else w[1:-1]) if ok(x))
            return np.array([100*(F[c]/sum(F.values())-I[c]/sum(I.values())) for c in SF])
        print('  ultimo signo al acabar renglon frente al interior',SF,'\n    Voynich',fin(V,0).round(1),'| con la primera palabra en el interior',fin(V,1).round(1),'\n    modelo ',np.mean([fin(x,0) for x in M],0).round(1))
        def com(L):
            F,I=Counter(),Counter()
            for l in L:
                w=l['ws']
                if len(w)<4 or l['ini']:continue
                if ok(w[0]):F[fina(w[0])]+=1
                I.update(fina(x) for x in w[1:-1] if ok(x))
            return {k:100*(F[k]/sum(F.values())-I[k]/sum(I.values())) for k in KF}
        a=com(V);b=[com(x) for x in M];print('  comienzo: clase, Voynich, modelo:',' | '.join(f'{k} {a[k]:+.1f} {np.mean([x[k] for x in b]):+.1f}' for k in sorted(KF,key=lambda k:-abs(a[k]-np.mean([x[k] for x in b])))[:9]))
