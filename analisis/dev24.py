"""Seccion 24, desarrollo ANTES del sello, solo con el reparto 0 (el de siempre). Uso: dev24.py"""
import time
from modelo24 import *
C={'a+b':('P',dict(c=0,d=0)),'a+b, K 5':('P',dict(c=0,d=0,KS=5.)),'a+b+d':('P',dict(c=0)),'a+b+c+d':('P',dict()),'a+b+c2+d':('P',dict(c=2)),'barajado a+b+d':('V',dict(c=0)),'a+d (sin b)':('P',dict(b=0,c=0))}
if __name__=='__main__':
    t=time.time();J=[(0,s,m,o) for m,o in C.values() for s in range(8)]
    with Pool(8) as p:X=p.map(mide24,J,chunksize=1)
    for i,n in enumerate(C):
        t_,h,M,P=puntua24(X[8*i:8*i+8]);print(f'{n:28}',np.round(extra(X[8*i:8*i+8])[3],2),' '.join(f'{x:.2f}' for x in h),f'| {t_:.2f} | ini A {M["A"]["ini"]:.3f} B {M["B"]["ini"]:.3f} ren A {M["A"]["ren"]:.3f} B {M["B"]["ren"]:.3f} cierre {M["A"]["cierre"]:.2f} {M["B"]["cierre"]:.2f} rho A {M["A"]["rho"]:.2f} B {M["B"]["rho"]:.2f} uni B {M["B"]["uni"]:.3f}','| fallan',[(k,round(M[k[0]][k[1]],3),round(T[k[0]][k[1]],3)) for k,x in P.items() if x<1])
    print('Voynich',{(v,k):round(T[v][k],3) for v in 'AB' for k in('ini','ren','cierre','rho','uni')},'%.0f s'%(time.time()-t))
