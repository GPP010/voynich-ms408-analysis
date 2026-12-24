"""Potencia de la prueba de raices y+galaza (margen y dibujo) y de las cuatro predicciones en zonas virgenes. No usa las raices reales del margen ni las marcas reales de las zonas virgenes."""
from sust21 import *
from marcas21 import *
from multiprocessing import Pool
import pickle
T=tabla20();PT=partes20(T);SI={'margen':margen,'dibujo':dibujo};MU={k:MundoR(T,f) for k,f in SI.items()}
def una(a):s,c,i=a;rg=np.random.default_rng(100*i+'ONQB'.index(c)+7*(s=='dibujo'));return s,c,i,prueba_raiz(T,MU[s].crea(c,rg),rg,PT)
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(una,[(s,c,i) for s in SI for c in FU for i in range(50)],chunksize=2)
    S={s:{c:[z[3] for z in Z if z[0]==s and z[1]==c and z[2]>=12] for c in FU} for s in SI};pickle.dump(S,open('intermedios/sims21.pkl','wb'));rg=np.random.default_rng(2)
    for s in SI:
        for g,zs in (GRU.items() if s=='margen' else [('todo',ZON)]):
            for c in FU:
                R=[indices_r(z[3],S[s],rg,zs,150) for z in Z if z[0]==s and z[1]==c and z[2]<12];ok_=np.mean([r[0]['B'][0]>=.75 and r[0]['B'][1][0]>.5 for r in R]);no_=np.mean([r[0]['B'][0]<=.25 and r[0]['B'][1][1]<.5 for r in R]);print(f'{s:7}{g:10} verdad: raices de {FU[c] or "galaza sola":12} n={R[0][1]:3d}',' | '.join(f"frente a {FU[k] or 'galaza'}- {np.mean([r[0][k][0] for r in R]):+.2f} (sep {np.mean([r[0][k][2] for r in R]):.1f})" for k in 'NQB'),f'| dice "raiz de o-, no galaza sola" {100*ok_:.0f}%, dice "galaza sola" {100*no_:.0f}%')
