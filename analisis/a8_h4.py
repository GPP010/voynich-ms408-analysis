"""H4: p/f como variantes de t/k. Al sustituir, aparecen palabras ya conocidas mas que con otros signos?"""
from voy import *; from collections import Counter
t,_=load(); P=[x for x in t if x.unit=='P' and '?' not in x.w]
known=Counter(compact(x.w) for x in P if not x.parstart)
for a,A_ in (('p','P'),('f','F')):
    W=[compact(x.w) for x in P if x.parstart and (a in compact(x.w) or A_ in compact(x.w))]
    print(a,'n',len(W),'sin cambiar',round(sum(known[w]>0 for w in W)/len(W),3),end=' | ')
    for b,B in (('t','T'),('k','K'),('d','d'),('s','s'),('l','l'),('r','r'),('C','C'),('','')):
        S=[w.replace(a,b).replace(A_,B) for w in W]; print((b or 'borrar'),round(sum(known[w]>0 for w in S)/len(W),3),end='  ')
    print()
# referencia: palabras con t o k en lineas normales, intercambiadas entre si
for a,b in (('t','k'),('k','t')):
    W=[compact(x.w) for x in P if x.parstart and a in compact(x.w)]; S=[w.replace(a,b) for w in W]
    print('ref',a,'sin cambiar',round(sum(known[w]>0 for w in W)/len(W),3),'->',b,round(sum(known[w]>0 for w in S)/len(W),3))
