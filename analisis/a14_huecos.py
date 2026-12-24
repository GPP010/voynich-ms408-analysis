"""Por que dol no da dedy: hueco de una raiz o restriccion general sobre que signo puede ir antes de e?"""
from voy import *; from collections import Counter; import math
def pois0(l): return math.exp(-l)
if __name__=='__main__':
    t,_=load(); W={L:Counter(compact(x.w) for x in t if x.unit=='P' and x.lang==L and '?' not in x.w) for L in 'AB'}
    B=W['B']; nB=sum(B.values()); print('B',nB,'A',sum(W['A'].values()))
    def tab(E):
        c=Counter()
        for w,n in B.items():
            if w.endswith(E) and len(w)>len(E): c[w[:-len(E)]]+=n
        return c
    ol,ed=tab('ol'),tab('edy'); print('raices con ambos (>=3,>=3):',[(s,ol[s],ed[s]) for s in sorted(set(ol)&set(ed),key=lambda s:-(ol[s]+ed[s])) if min(ol[s],ed[s])>=3])
    r=sum(ed.values())/sum(ol.values())
    print('\n1) raices frecuentes con -ol y cuantos -edy se esperarian si la raiz diera igual (x%.2f)'%r)
    for s,n in ol.most_common(26): print(f'  {s:5s} ol={n:4d} edy={ed[s]:4d} esperado={n*r:6.1f}'+('   <- hueco' if ed[s]==0 and n*r>3 else ''))
    print('\n2) que signo precede a e / a o en B: total de pares, observado/esperado')
    bi=Counter();f=Counter();g=Counter()
    for w,n in B.items():
        q='^'+w
        for a,b in zip(q,q[1:]): bi[a,b]+=n;f[a]+=n;g[b]+=n
    N=sum(bi.values())
    for a in sorted(f,key=lambda a:-f[a])[:20]: print(f'  {a}: {f[a]:6d}  +e {bi[a,"e"]:5d} O/E {bi[a,"e"]*N/(f[a]*g["e"]):5.2f} | +o {bi[a,"o"]:5d} O/E {bi[a,"o"]*N/(f[a]*g["o"]):5.2f}')
    print('\n3) finales segun el ultimo signo de la raiz (B, fichas)')
    E=['edy','eedy','ey','eey','eol','ol','or','ar','al','aiin','ain','y','dy']
    print('     '+' '.join(f'{e:>5}' for e in E))
    for s in 'CSktTKpfPFdslroye':
        print(f'  -{s}  '+' '.join(f'{sum(n for w,n in B.items() if w.endswith(s+e)):5d}' for e in E))
    print('\n4) d + banco: ',{w:B[w] for w in ('dedy','deey','dey','dol','dCol','dCedy','dSedy','dCey','dSey','dCy','dCdy','lol','ledy','lCedy','lSedy','sol','sedy','rol','redy','lkedy','lkeedy')})
    print('   mismas en A:',{w:W['A'][w] for w in ('dedy','deey','dey','dol','dCol','dCy','dCey','dCor','sol','sey','lol')})
    print('   todas las palabras con "de" en B:',[(w,n) for w,n in B.most_common() if 'de' in w][:25], sum(n for w,n in B.items() if 'de' in w))
    d=Counter()
    for w,n in B.items():
        if w[0]=='d' and len(w)>1: d[w[1:]]+=n
    print('\n5) pares d-/sin d (>=3,>=3):',[(s,B[s],d[s]) for s in sorted(d,key=lambda s:-(d[s]+B[s])) if min(d[s],B[s])>=3])
