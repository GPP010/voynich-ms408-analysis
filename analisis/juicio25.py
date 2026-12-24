"""Seccion 25: bandas sacadas de la calibracion y regla de decision (selladas)."""
import pickle,numpy as np
from collections import Counter,defaultdict
from calibra25 import PRI,SEC_,NC
INT='intermedios/'
from largo25 import NOM
from textos25 import MODN
TEMA=[NOM[k] for k in(0,1,2,5,6,7)];ORD=[NOM[3],NOM[4]]
CONT=('celso','cocina');BLO=('nbc','nbk','nboc','nbpc')
def carga():return {a:M for k in range(4) for a,M in pickle.load(open(INT+f'cal25_{k}.pkl','rb'))}
def bandas(Z):
    B={}
    for v in 'AB':
        g=lambda ms,x:[M[x] for (m,w,s),M in Z.items() if m in ms and w==v and s<=NC and M[x]==M[x]]
        for x in NOM:p=np.percentile;B[v,x]=dict(plano=tuple(p(g(('piezas',),x),(2.5,97.5))),suelo=float(p(g(CONT,x),2.5)),bloque=tuple(p(g(BLO,x),(2.5,97.5))))
    return B
def juzga(M,v,B,se=None):
    """T: PLANO si no supera con claridad (1,96 errores) a Piezas; ALTO si llega al 2,5 % inferior de Celso y el recetario; si no, MEDIO"""
    se=se or defaultdict(float);T={x:'PLANO' if M[x]-1.96*se[x]<=B[v,x]['plano'][1] else 'ALTO' if M[x]>=B[v,x]['suelo'] else 'MEDIO' for x in TEMA};c=Counter(T.values());t='plana' if c['PLANO']>=4 else 'alta' if c['ALTO']>=4 else 'intermedia'
    a,b=(M[x] for x in ORD);A,B_=(B[v,x] for x in ORD)
    s='texto' if a>=A['suelo'] and b>=B_['suelo'] else 'nada' if a-1.96*se[ORD[0]]<=A['plano'][1] else 'debil'
    r={('plana','nada'):'INDISTINGUIBLE DEL GENERADOR',('plana','debil'):'BLOQUES CORTOS',('plana','texto'):'ORDEN SIN AGRUPACION'}.get((t,s)) or {'texto':'CONTENIDO DIRECTO','nada':'HABITOS O MEMORIA LOCAL, SIN FRASES','debil':'AGRUPACION CON ORDEN DEBIL'}[s]
    return r,t,s,T
def tabla():
    Z=carga();B=bandas(Z)
    for v in 'AB':
        print(f'== {v}: media ± desviacion entre textos');print(' '*38+' '.join(f'{x[:12]:>13}' for x in NOM)+'   iguales / parecidas')
        for m in PRI+SEC_:
            G=[M for (a,b,_),M in Z.items() if a==m and b==v];print(f'{MODN[m]:38}'+' '.join(f'{np.nanmean([g[x] for g in G]):7.2f}±{np.nanstd([g[x] for g in G]):<5.2f}' for x in NOM),'  %.2f / %.2f'%(np.mean([g['_ig4'] for g in G]),np.mean([g['_ve4'] for g in G])))
        print('bandas:');[print(f"   {x:34} Piezas {B[v,x]['plano'][0]:.2f} a {B[v,x]['plano'][1]:.2f} | suelo del texto con mensaje {B[v,x]['suelo']:.2f} | bloques {B[v,x]['bloque'][0]:.2f} a {B[v,x]['bloque'][1]:.2f}") for x in NOM]
        print('regla sobre textos no usados para las bandas:')
        for m in PRI+SEC_:print(f'   {MODN[m]:38}',dict(Counter(juzga(M,v,B)[0] for (a,b,s),M in Z.items() if a==m and b==v and s>NC)))
