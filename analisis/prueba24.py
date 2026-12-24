"""Ensayo ANTES del sello: comprueba que corre24.tabla funciona, con el reparto 0 (el de desarrollo) repetido en el lugar de los diez nuevos. Las cifras no significan nada."""
import corre24,modelo24,pickle,os
from multiprocessing import Pool
def f(a):return modelo24.mide24(a)
if __name__=='__main__':
    C=corre24.variantes()
    with Pool(5) as p:X=p.map(f,[(0,1,*C[n]) for n in C])
    N=[modelo24.INT+f'fin24_{k}.pkl' for k in range(5)];assert not any(map(os.path.exists,N))
    for k in range(5):pickle.dump([(n,d,0,x) for d in(1+2*k,2+2*k) for n,x in zip(C,X)],open(N[k],'wb'))
    try:corre24.tabla()
    finally:[os.remove(n) for n in N]
