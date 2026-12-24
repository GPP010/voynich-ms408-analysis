"""Seccion 26, calibracion de las partes 2 y 3, sin medir el Voynich. Uso: calibra26.py orden | pico"""
import sys
from multiprocessing import Pool
if __name__=='__main__':
    if sys.argv[1]=='orden':
        from orden26 import *
        with Pool(8) as p:Z=p.map(uno26,[(m,v,s) for s in range(101,117) for m in MOD26 for v in 'ABU'],chunksize=1)
        pickle.dump(Z,open(INT+'cal26o.pkl','wb'));print('orden propio (mismo orden menos inverso), log2; 16 textos: media, 2,5 % a 97,5 %. U: parrafos de B sin usar,',sum(l['n'] for l in MO['U']),'palabras')
        for v in 'ABU':
            for m in MOD26:x=np.array([o for (a,b,_),o in Z if a==m and b==v]);print(v,f'{MODN[m]:36}',' | '.join(f'{k}: {x[:,i].mean():.2f} ({np.percentile(x[:,i],2.5):.2f} a {np.percentile(x[:,i],97.5):.2f})' for i,k in enumerate(MODOS)))
    else:
        from pico26 import *
        M=['piezas','pag','nbpc','timm','celso','cocina']
        with Pool(8) as p:Z=p.map(uno_p,[(m,v,s) for s in range(101,117) for m in M for v in 'AB'],chunksize=1)
        pickle.dump(Z,open(INT+'cal26p.pkl','wb'));T=[('todas',(0,),(0,)),('todas',(1,),(0,)),('todas',(0,1),(0,)),('todas',(0,1),(2,)),('corte','todas'),('raras 2-3',(0,1),(0,)),('frecuentes',(0,1),(0,)),('parecidas',(0,1),(0,)),('parecidas',(0,1),(2,)),('corte','parecidas')]
        print('log2 vistas/esperadas, 16 textos');print(T)
        for v in 'AB':
            for m in M:print(v,f'{MODN[m]:36}',' '.join(f'{np.mean([o[q] for (a,b,_),o in Z if a==m and b==v]):6.2f}±{np.std([o[q] for (a,b,_),o in Z if a==m and b==v]):.2f}' for q in T))
