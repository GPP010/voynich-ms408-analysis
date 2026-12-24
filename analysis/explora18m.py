"""Exploratorio: quien ocupa el sitio de -m al cierre en Balnearia, por clase de final, hoja y bloque"""
from corre18 import *
G=nombre();FN=['a+m','o+m','a+l','a+r','a+i+n','a+otro','o+l','o+r','edy','otra y','resto']
def cf(w):
    m=re.search(r'([ao])(m|l|r|i*n)$',w)
    if m:k=m[1]+'+'+('i+n' if m[2][-1]=='n' else m[2]);return k if k in FN else 'resto'
    return 'edy' if w.endswith('edy') else 'otra y' if w[-1]=='y' else 'resto'
def tab(L,dondef):
    c=Counter()
    for l in L:
        W=l['ws']
        if len(W)<3:continue
        for w in dondef(W):
            if ok(w):c[cf(w)]+=1
    n=sum(c.values());return n,{k:100*c[k]/n for k in FN}
print('clase del final, %: cierre / interior');BL=['Bot2','Baln','Q2','Rec','f58','O-S','A-G'];X={b:(tab(junta(G[b]),lambda W:W[-1:]),tab(junta(G[b]),lambda W:W[1:-1])) for b in BL};X['N1']=(lambda L:(tab(L,lambda W:W[-1:]),tab(L,lambda W:W[1:-1])))([l for u in unidades() if u['blo']=='B:Texto2' for l in u['L']])
print('        ',' '.join(f'{b:>11s}' for b in X));[print(f'{k:8s}',' '.join(f'{X[b][0][1][k]:5.1f}/{X[b][1][1][k]:5.1f}' for b in X)) for k in FN];print('n cierre',{b:X[b][0][0] for b in X})
def frac(L):
    A=[l['ws'][-1] for l in L if len(l['ws'])>=3 and ok(l['ws'][-1])];a=[w for w in A if re.search('a(m|l|r|i*n)$',w)];return len(a)/len(A),sum(w[-1]=='m' for w in a)/max(1,len(a))
rg=np.random.default_rng(1)
print('de las que cierran en a+consonante: parte con -m; y peso de esa clase')
for b in BL+['N1']:
    L=junta(G[b]) if b in G else [l for u in unidades() if u['blo']=='B:Texto2' for l in u['L']];pg=defaultdict(list);[pg[l['page']].append(l) for l in L];K=list(pg);f=frac(L);B=np.array([frac(sum((pg[K[i]] for i in rg.integers(0,len(K),len(K))),[])) for _ in range(300)]);print(f'  {b:5s} clase a+C {f[0]:.2f} ({np.percentile(B[:,0],5):.2f}-{np.percentile(B[:,0],95):.2f})  -m dentro {f[1]:.2f} ({np.percentile(B[:,1],5):.2f}-{np.percentile(B[:,1],95):.2f})')
print('por hoja, -m al cierre %:',' '.join(f"{u['u'][0]}:{100*np.mean([l['ws'][-1][-1:]=='m' for l in u['L'] if len(l['ws'])>=3]):.0f}" for b in('Bot2','Baln') for u in G[b]))
O=lin_m();y=np.array([x['w'][-1]=='m' for x in O]);b=np.array([x['b'] for x in O]);n=np.array([x['n'] for x in O]);g=np.array([x['g'] for x in O])
print('por largo del renglon (signos antes de la ultima): Bot2 / Baln');[print(f'  {lo}-{hi}: '+' / '.join(f'{100*y[k].mean():.0f}% (n={k.sum()})' for k in((~b)&(g>=lo)&(g<hi),b&(g>=lo)&(g<hi)))) for lo,hi in((0,25),(25,35),(35,45),(45,99))]
for k in('dib','fin','ini'):
    z=np.array([x[k] for x in O]);print(f'  {k}: '+' '.join(f'{nm} si {100*y[c&z].mean():.0f}% (n={(c&z).sum()}) no {100*y[c&~z].mean():.0f}%' for nm,c in(('Bot2',~b),('Baln',b))))
print('antes de un dibujo, -m %:',{bb:(lambda q:(round(100*np.mean(q),1),len(q)))([l['ws'][i-1][-1:]=='m' for l in junta(G[bb]) for i,s in enumerate(l['sep']) if s=='|' and i]) for bb in('Bot2','Baln','A-G')})
print('ultimas mas frecuentes',{bb:Counter(l['ws'][-1] for l in junta(G[bb]) if len(l['ws'])>=3).most_common(16) for bb in('Bot2','Baln')})
R=lambda bb:Counter(l['ws'][-1][:-1]+'*' for l in junta(G[bb]) if len(l['ws'])>=3 and l['ws'][-1][-1:]=='m').most_common(8);print('raices con -m',R('Bot2'),R('Baln'))
