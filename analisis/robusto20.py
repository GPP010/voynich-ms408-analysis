"""Sensibilidad de la prueba del margen izquierdo: otro reparto de hojas, solo ch-/sh-, solo a-, sin comas (espacio dudoso) y suavizado distinto"""
import margen20 as Mg
from margen20 import *
from multiprocessing import Pool
Z0=zonas();T0=tabla20(Z0);V={'otro reparto de hojas (1)':(T0,21,10.),'otro reparto de hojas (2)':(T0,22,10.),'solo ch-, sh-':([t for t in T0 if not((q:=tipo(t[3])) and q[2]=='a')],20,10.),'solo a-':([t for t in T0 if not((q:=tipo(t[3])) and q[2]!='a')],20,10.),'sin renglones con espacio dudoso junto a la primera palabra':([t for t in T0 if not(t[2]==0 and Z0[t[0]][t[5][1]]['sep'][1]==',')],20,10.),'suavizado 3':(T0,20,3.),'suavizado 30':(T0,20,30.)}
def una(a):
    n,c,s=a;T,sd,k=V[n];Mg.K1=k;PT=partes20(T,seed=sd);rg=np.random.default_rng(100*s+7);ob=Mundo(T,PT).crea(c,rg)[0] if c!='real' else None;o=prueba_resto(T,ob,rg,PT);return n,c,suma(o) if c!='real' else (o,parecido(T,rg,20,PT)[0])
if __name__=='__main__':
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as p:R=p.map(una,[(n,'real',0) for n in V]+[(n,c,s) for n in V for c in 'abc' for s in range(14)],chunksize=2)
    for n in V:
        S={c:[d for m,k,d in R if m==n and k==c] for c in 'abc'};o,pa=[d for m,k,d in R if m==n and k=='real'][0];rg=np.random.default_rng(1);t=''
        for z,s in(('todo',lambda k:True),('mano 2',lambda k:k[0] in('Bot2','Baln','N1')),('mano 3',lambda k:k[0] in('Q2','Rec','f58'))):r=indices(o,S,rg,s,300);t+=f" | {z} kW {r['W']:.2f} ({r['icW'][0]:.2f} a {r['icW'][1]:.2f}) kO {r['O']:.2f} ({r['icO'][0]:.2f} a {r['icO'][1]:.2f})"
        print(f'{n}: parecido {pa:.2f}',t)
