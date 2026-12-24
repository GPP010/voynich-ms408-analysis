"""Valores del Voynich y tolerancias de las pruebas 8 y 9 (no genera ningun modelo)"""
from duelo19 import *
def _b(i): L=[remuestra(v,i) for v in 'AB'];return rasgos(L[0]+L[1]),plano(L) if i<48 else None
if __name__=='__main__':
    V=[corpus(v) for v in 'AB'];T,P=rasgos(V[0]+V[1]),plano(V)
    with Pool(8) as p:Z=p.map(_b,range(200),chunksize=4)
    se={b:tuple(float(np.nanstd([z[0][b][j] for z in Z if b in z[0]])) for j in range(4)) for b in BLO};pickle.dump(dict(T=T,P=P,se=se,B=Z),open(INT+'ref19.pkl','wb'))
    print('Voynich por bloque',RAS);[print(f'  {b:3s}',' '.join(f'{x:6.1f} (±{s:.1f})' for x,s in zip(T[b],se[b]))) for b in BLO];print('plano',P);h=[punt9(z[0],T,se) for z in Z if all(b in z[0] for b in BLO)];print('Voynich remuestreado: prueba 9 por rasgo',np.mean(h,0).round(2),'media %.2f; cumple %.0f%%'%(np.mean(h),100*np.mean(np.mean(h,1)>=.75)));q=[punt8(z[1],P) for z in Z if z[1]];print('prueba 8, media %.2f; cumple %.0f%%'%(np.mean(q),100*np.mean(np.array(q)>=.75)))
