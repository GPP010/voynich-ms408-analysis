"""Comprobaciones de robustez de los hallazgos principales."""
from voy import *; from collections import Counter,defaultdict; import random,math
from a6_lineas import lines,MI
from a4_descifrado import *
t,_=load(); r=random.Random(7)
# 1. queda orden de palabras tras descontar la regla final->inicial?
for L in 'AB':
    ls=lines(L); P=lambda ls:[p for l in ls for p in zip(l,l[1:])]
    j=Counter((a[-1],b[0]) for a,b in P(ls)); f=Counter();g=Counter();n=sum(j.values())
    for (a,b),v in j.items(): f[a]+=v;g[b]+=v
    lw=lambda a,b: math.log((j[(a[-1],b[0])]+.5)*n/(f[a[-1]]*g[b[0]]+1)) if f[a[-1]] and g[b[0]] else -3
    J=lambda ls:MI([(a[-1],b[0]) for a,b in P(ls)])
    def surro(l,beta):
        l=r.sample(l,len(l)); e=lambda l:sum(lw(a,b) for a,b in zip(l,l[1:])); c=e(l)
        for _ in range(60):
            i,k=r.randrange(len(l)),r.randrange(len(l)); m=l[:]; m[i],m[k]=m[k],m[i]; d=e(m)
            if d>c or r.random()<math.exp(beta*(d-c)): l,c=m,d
        return l
    for beta in (1.0,1.35,1.7,2.1):
        S=[[surro(l,beta) for l in ls] for _ in range(5)]; w=[MI(P(s)) for s in S]; print(f'Voy {L} beta={beta}: union real {J(ls):.3f} / simulada {sum(map(J,S))/5:.3f}; MI palabra real {MI(P(ls)):.3f} / simulada {sum(w)/5:.3f}')
# 2. rotulos: control de tamano y longitud
P_=[x for x in t if x.unit=='P' and '?' not in x.w]; al=Counter(x.w for x in t)
lab=lambda s:[x.w for x in t if x.sec=='P' and x.unit=='L' and x.sub==s and len(x.w)>=4 and '?' not in x.w]
H=[x.w for x in P_ if x.sec=='H']; O=[x.w for x in P_ if x.sec in 'SB']
fr=lab('f'); print('rotulos planta: en Botanica',round(sum(w in set(H) for w in fr)/len(fr),3),'en muestra igual de Balnearia+Recetas',round(sum(sum(w in q for w in fr)/len(fr) for q in [set(r.sample(O,len(H))) for _ in range(50)])/50,3))
HA=[x.w for x in P_ if x.sec=='H' and x.lang=='A'];PA=[x.w for x in P_ if x.sec=='P']
for s in 'fc':
    l=lab(s); hs=[w for w in l if 5<=len(w)<=8]; print('rotulos',s,'n',len(l),'long',round(sum(map(len,l))/len(l),2),'unicos long 5-8:',round(sum(al[w]==1 for w in hs)/len(hs),2),len(hs))
q=[w for w in PA if 5<=len(w)<=8]; print('texto farm. long 5-8 unicos',round(sum(al[w]==1 for w in q)/len(q),2),'tipos:',round(sum(al[w]==1 for w in set(q))/len(set(q)),2)); print('recipientes:',lab('c'))
# 3. sensibilidad a espacios dudosos
for cm in (' ',''):
    T,_=load(cm); X=[compact(x.w) for x in T if x.unit=='P' and '?' not in x.w]; s=' '.join(X)
    h=lambda c:-sum(v/sum(c.values())*math.log2(v/sum(c.values())) for v in c.values()); print('coma=',repr(cm),'n',len(X),'h2',round(h(Counter(zip(s,s[1:])))-h(Counter(s)),3))
# 4. la clave es estable? dos arranques sobre dos mitades del texto deben dar la misma clave si hay cifra simple
B=[compact(x.w) for x in P_ if x.lang=='B' and x.sec in 'SB']
def key(cw,lm,seed):
    _,d=solve(cw,lm,np.random.default_rng(seed),0,restarts=5,iters=6000); return {a:b for w,v in zip(cw,d) for a,b in zip(w,v)}
for lang in ('Latin','Italiano'):
    c=control(lang); lm=LM(c[6000:]); rg=np.random.default_rng(1)
    X=cipher(c[:6000],rg)
    for nm,Y in (('cifra real',X),('Voynich B',B)):
        for rep in (0,):
            k1,k2=key(Y[:3000],lm,1),key(Y[3000:6000],lm,2); top=[s for s,_ in Counter(''.join(Y[:6000])).most_common(18)]
            print(lang,nm,'coincidencia de clave entre mitades',sum(k1.get(s)==k2.get(s) for s in top),'/18')
