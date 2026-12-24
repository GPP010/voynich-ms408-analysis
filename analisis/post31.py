"""Seccion 31, posterior al sello: con mas texto, ¿los falsos positivos de S1 vienen de barajar por hoja? Mismos textos, por hoja y por pagina. Uso: post31.py K SEMILLA0 PROCESOS modelo:n ..."""
from puerta31 import *
def dos(a):
    m,s,k=a;x=grande(m,s,k);return a,[mide(*x,seed=s,ns=200,**{**ELEG,'ambito':q})['z']['palabras'] for q in('hoja','pagina')]
if __name__=='__main__':
    k,s0,n_=map(int,sys.argv[1:4]);J=[(m,s0+i,k) for x in sys.argv[4:] for m,n in [x.split(':')] for i in range(int(n))]
    with Pool(n_) as p:O=p.map(dos,J,chunksize=1)
    for x in sys.argv[4:]:
        m=x.split(':')[0];Z=[o for a,o in O if a[0]==m];print(f'tamano x{k} | {NOM29[m]:38} | '+' | '.join(f"por {q}: detecta {sum(z[i][1]<=.05 and min(z[i][2])>0 for z in Z)}/{len(Z)}, z {np.mean([z[i][0] for z in Z]):+.2f}" for i,q in enumerate(('hoja','pagina'))),flush=True)
