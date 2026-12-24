"""Seccion 26, parte 2: orden propio de las parejas repetidas, sin palabras partidas. Muestras: A y B (ya vistas en la 25) y U = parrafos de B nunca usados en las secciones 24 y 25"""
from textos25 import *
from comprueba25 import parejas
_enB={l['page'] for l in corpus('B')}
def texto_U():
    L=[{**l,'sec':'U'} for l in voy_marg('B') if l['page'] not in _enB];n=Counter()
    for l in L:n[l['page']]+=len(l['ws'])
    return [l for l in L if n[l['page']]>=40]
LU=texto_U();MO['U']=[{**{k:l[k] for k in('page','fold','sec','ini','mi','md')},'n':len(l['ws']),'mal':[not ok(w) for w in l['ws']]} for l in LU];BAR['U']=BAR['B']
_vo=Q13.voynich if 'Q13' in globals() else None
import modelos13
_v0=modelos13.voynich;modelos13.voynich=lambda v,p:_v0('B' if v=='U' else v,p)      # la semilla de la autocopia
def hace(m,v,s):
    if m=='voynich':return LU if v=='U' else corpus(v)
    if m=='pag' and v=='U':return pieza_pagina('U',s,LU)
    return haz25(m,v,s)
MODOS=['simetrico','sin quitar','como en la 25','solo si juntas existen','solo trozos de un signo']
def indice(L,voc,modo):
    """log2(vistas/esperadas) de las parejas repetidas en su orden, menos lo mismo con la segunda aparicion en orden inverso"""
    z=np.zeros(4)
    for x in por_bloque(L).values():
        t,g,_,W=aplana(x);R,lam,V,_=parejas(t,W,g,listar=1)
        def q(k):
            a,b=V[k[0]],V[k[1]];j=a+b in voc;i=b+a in voc;c=min(len(a),len(b))<2
            return {'simetrico':j or i or c,'sin quitar':False,'como en la 25':j or c,'solo si juntas existen':j or i,'solo trozos de un signo':c}[modo]
        for k,n in R.items():
            if not q(k):z[0]+=n*(n-1)/2;z[2]+=n*R.get(k[::-1],0)/2
        for k,e in lam.items():
            if not q(k):z[1]+=e*e/2;z[3]+=e*lam.get(k[::-1],0)/2
    return math.log2((z[0]+1)/(z[1]+1))-math.log2((z[2]+1)/(z[3]+1)),*z
def vocab(m,v,s,L):
    o={w for l in L for w in l['ws']}
    if v=='U':o|={w for l in hace(m,'B',s) for w in l['ws']}
    return o
def uno26(a):
    m,v,s=a;L=hace(m,v,s);voc=vocab(m,v,s,L);return a,[indice(L,voc,k)[0] for k in MODOS]
MOD26=['pag','nbc','nbpc','timm','celso','cocina']
