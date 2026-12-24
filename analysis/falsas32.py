"""Seccion 32, nota: ¿por que S1 saltaba en el 15 % de los textos en la 31? Textos nuevos. Cada uno se mide con el azar de la 31 (misma hoja y misma b) y con otro que ademas respeta el sitio en el renglon (trios que lo abren, que lo cierran y los demas). Y S1 sin memoria de renglon, y sin palabras partidas.
Uso: falsas32.py K SEMILLA0 PROCESOS variante:n ...   (variantes: S1, sinmemoria, sinpartidas)"""
from puerta31 import *
import trios31,puerta31
V0=trios31.prepara
def sitio(L,med,ambito='hoja'):
    V,a,b,c,p=trios(L);t,g,_,_=aplana(L);r=g[0];i=np.flatnonzero((t[2:]>=0)&(t[1:-1]>=0)&(t[:-2]>=0)&(r[2:]==r[:-2]));ab=np.r_[True,r[1:]!=r[:-1]][i];ci=np.r_[r[1:]!=r[:-1],True][i+2]
    f=np.unique(np.concatenate([[l['fold']]*len(l['ws']) for l in L]),return_inverse=True)[1][i];s=np.unique((b.astype(np.int64)*1000+f)*4+ab*2+ci,return_inverse=True)[1];m=np.bincount(s)[s]>1;return V,a[m],c[m],np.unique(s[m],return_inverse=True)[1],len(s),b[m]
def uno(a):
    m,s,k=a;viejo=puerta31.MD8
    if m!='S1':puerta31.MD8={q:[0. if j in((1,2,3) if m=='sinmemoria' else (5,)) else y for j,y in enumerate(P)] for q,P in viejo.items()}
    x=grande('S1',s,k);puerta31.MD8=viejo;o=[]
    for f in(V0,sitio):trios31.prepara=f;o.append(mide(*x,seed=s,ns=200,**ELEG)['z']['palabras'])
    trios31.prepara=V0;return a,o
if __name__=='__main__':
    k,s0,np_=map(int,sys.argv[1:4]);J=[(m,s0+i,k) for x in sys.argv[4:] for m,n in [x.split(':')] for i in range(int(n))]
    with Pool(np_) as p:O=p.map(uno,J,chunksize=1)
    pickle.dump(O,open(INT+f'falsas32_{k}_{s0}.pkl','wb'))
    for x in sys.argv[4:]:
        m=x.split(':')[0];Z=[o for a,o in O if a[0]==m];d=np.array([z[0][0]-z[1][0] for z in Z]);print(f'tamano x{k}, {m} | '+' | '.join(f"{n}: salta {sum(z[i][1]<=.05 and min(z[i][2])>0 for z in Z)}/{len(Z)}, media {np.mean([z[i][0] for z in Z]):+.2f} (error {np.std([z[i][0] for z in Z],ddof=1)/len(Z)**.5:.2f})" for i,n in enumerate(('azar de la 31','y mismo sitio')))+f' | diferencia {d.mean():+.2f} (error {d.std(ddof=1)/len(d)**.5:.2f})',flush=True)
