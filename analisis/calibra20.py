"""Potencia de la prueba del margen izquierdo con textos inventados a partir del interior del renglon. Solo usa del comienzo real los recuentos por zona, signo y clase. Guarda los textos de referencia."""
from margen20 import *
from multiprocessing import Pool
import pickle
T=tabla20();PT=partes20(T);MU=Mundo(T,PT)
def una(a):
    c,s=a;rg=np.random.default_rng(1000*'abcd'.index(c)+s);ob,ot=MU.crea(c,rg);o=prueba_resto(T,ob,rg,PT);return c,s,suma(o),o if s<20 else None,(parecido(T,rg,10,PT,'familia',ot)[0],parecido(T,rg,10,PT,'signo',ot)[0]) if s<20 else None
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(una,[(c,s) for c in 'abcd' for s in range(60)],chunksize=2)
    S={c:[z[2] for z in Z if z[0]==c and z[1]>=20] for c in 'abc'};pickle.dump(S,open('intermedios/sims20.pkl','wb'));rg=np.random.default_rng(1)
    for c in 'abcd':
        q=[z for z in Z if z[0]==c and z[1]<20];r=[indices(z[3],S,rg,nb=200) for z in q];f=lambda v:'%.2f (%.2f a %.2f)'%(np.mean(v),min(v),max(v));print(f'{CASOS[c]:38} n={r[0]["n"]} kW',f([x['W'] for x in r]),'ancho IC %.2f'%np.mean([np.ptp(x['icW']) for x in r]),'| kO',f([x['O'] for x in r]),'ancho %.2f'%np.mean([np.ptp(x['icO']) for x in r]),'| parecido familia',f([z[4][0] for z in q]),'signo',f([z[4][1] for z in q]),dict(Counter(dictamen20(x,z[4][0]) for x,z in zip(r,q))))
    print('separacion (en desviaciones) entre los dos mundos, por zona y por signo:',{z:round(indices([o for q in Z if q[0]=='a' and q[1]<1 for o in q[3]],S,rg,lambda k:k[0]==z,20)['sep'],1) for z in ZON},{x:round(indices([o for q in Z if q[0]=='a' and q[1]<1 for o in q[3]],S,rg,lambda k:k[1]==x,20)['sep'],1) for x in SG})
