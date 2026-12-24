"""Seccion 24, desarrollo antes del sello. Uniones sd, rk, rt y perfil de comienzo en A segun la variante"""
from modelo24 import *
import huella as H
def f(a):
    n,m,o,s=a;L=texto(m,s,**o)[0];i,_=H.oe(H.internos(L));e,_=H.oe(H.externos(L));return n,[H.lo(i[p]) if p in i else np.nan for p in PP],np.array(perfil22(L+[dict(l) for l in corpus('B')])[0]),H.inicio(L,random.Random(s))
PP=[('s','d'),('r','k'),('r','t'),('l','l'),('y','r')]
if __name__=='__main__':
    V=corpus('A');i,_=H.oe(H.internos(V));print('Voynich',[round(H.lo(i[p]),2) for p in PP]);VP=perfil22(V+corpus('B'))[0]
    J=[(n,'P',o,s) for n,o in(('abd',dict(c=0)),('abcd',{}),('abc2d',dict(c=2))) for s in range(4)]
    with Pool(6) as p:X=p.map(f,J)
    for n in('abd','abcd','abc2d'):
        x=[z for z in X if z[0]==n];print(n,np.nanmean([z[1] for z in x],0).round(2),'ini',np.mean([z[3] for z in x]).round(3));P=np.mean([z[2] for z in x],0);print('   ',' | '.join(f'{KF[i]} {VP[i]:+.1f} {P[i]:+.1f}' for i in np.argsort(-abs(VP-P))[:8]))
