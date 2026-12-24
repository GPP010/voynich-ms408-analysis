"""Orden de palabras con lineas reales, sin bordes; dependencia entre final e inicio de palabras vecinas; Sukhotin; zodiaco."""
from voy import *; from collections import Counter,defaultdict; import random,math
t,_=load(); r=random.Random(0)
def H(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def MI(p): return H(Counter(a for a,_ in p))+H(Counter(b for _,b in p))-H(Counter(p))
def lines(l):
    d=defaultdict(list)
    for x in t:
        if x.unit=='P' and x.lang==l and '?' not in x.w and 0<x.pos<x.n-1 and not x.parstart: d[(x.page,x.line)].append(compact(x.w))
    return [v for v in d.values() if len(v)>2]
def test(ls,name,f,g):
    P=lambda ls:[(f(a),g(b)) for l in ls for a,b in zip(l,l[1:])]
    o=MI(P(ls)); z=[MI(P([r.sample(l,len(l)) for l in ls])) for _ in range(60)]; m=sum(z)/60; s=(sum((x-m)**2 for x in z)/60)**.5
    return f'{o-m:+.4f} bits (z={(o-m)/s:.1f})'
def suk(ws):
    al=sorted(set(''.join(ws)),key=lambda c:-sum(w.count(c) for w in ws))[:22]; R={a:Counter() for a in al}
    for w in ws:
        for a,b in zip(w,w[1:]):
            if a!=b and a in R and b in R: R[a][b]+=1;R[b][a]+=1
    S={a:sum(R[a].values()) for a in al};V=[]
    while True:
        a=max((x for x in al if x not in V),key=lambda x:S[x])
        if S[a]<=0:break
        V.append(a)
        for x in al: S[x]-=2*R[x][a]
    return V
if __name__=='__main__':
    src={'Voy A':lines('A'),'Voy B':lines('B')}
    for k in FILES:
        w=control(k)[:14000]; src[k]=[w[i:i+7] for i in range(0,len(w),7)]
    print('informacion por el ORDEN (real - barajado dentro de linea)')
    for k,ls in src.items(): print(f'{k:13s} n={sum(map(len,ls))} palabra->palabra {test(ls,k,str,str)} | letra final->inicial {test(ls,k,lambda w:w[-1],lambda w:w[0])}')
    B=src['Voy B']; c=Counter((a[-1],b[0]) for l in B for a,b in zip(l,l[1:])); fa=Counter();ib=Counter()
    for (a,b),v in c.items(): fa[a]+=v;ib[b]+=v
    n=sum(c.values()); s=sorted(((v/(fa[a]*ib[b]/n),v,a,b) for (a,b),v in c.items() if fa[a]*ib[b]/n>25),reverse=True)
    print('Voy B final->inicial, observado/esperado: altos',[(f'{a}->{b}',round(q,2),v) for q,v,a,b in s[:6]],'bajos',[(f'{a}->{b}',round(q,2),v) for q,v,a,b in s[-6:]])
    print('Sukhotin (vocales): VoyA',suk([w for l in src['Voy A'] for w in l]),'VoyB',suk([w for l in B for w in l]),{k:suk(control(k)[:10000]) for k in FILES})
