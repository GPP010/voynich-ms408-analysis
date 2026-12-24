"""Exploratorio: ¿que pasa al comienzo del renglon? Signos y formas que cambian, por zona, y si dependen del final del renglon anterior o de su cierre"""
from marca19 import *
Z=zonas();print('signo inicial: comienzo de renglon / interior (sin primeras de parrafo), %')
for z in ZON:
    L=[l for l in Z[z] if not l['ini']];F=Counter(l['ws'][0][0] for l in L if ok(l['ws'][0]));I=Counter(w[0] for l in L for w in l['ws'][1:] if ok(w));nf,ni=sum(F.values()),sum(I.values());o=sorted(((100*F[c]/nf,100*I[c]/ni,c) for c in I if I[c]/ni>.01 or F[c]/nf>.02),key=lambda x:-abs(x[0]-x[1]));print(f'  {z:5s} n={nf}',' '.join(f'{c}:{a:.0f}/{b:.0f}' for a,b,c in o[:8]))
print('d-/y-/s- + forma conocida al comienzo: % de primeras palabras que, al quitar el signo inicial, dejan una palabra existente; interior entre parentesis')
V=Counter(w for z in ZON for l in Z[z] for w in l['ws'][1:] if ok(w))
for z in ZON:
    L=[l for l in Z[z] if not l['ini']];o=[]
    for c in 'dysqo':
        f=[w for w in(l['ws'][0] for l in L) if ok(w)];i=[w for l in L for w in l['ws'][1:] if ok(w)];g=lambda S:100*np.mean([w[0]==c and V[w[1:]]>=5 for w in S]);o.append(f'{c}- {g(f):.0f} ({g(i):.0f})')
    print(f'  {z:5s}',' '.join(o))
rg=np.random.default_rng(0);P=[]
for z in ZON:
    for a,b in zip(Z[z],Z[z][1:]):
        if a['page']==b['page'] and not b['ini'] and ok(a['ws'][-1]) and ok(b['ws'][0]):P.append((z,a['ws'][-1][-1],b['ws'][0][0]))
def mi(P):
    A=Counter(p[1:] for p in P);x,y=Counter(p[1] for p in P),Counter(p[2] for p in P);n=len(P);return sum(v/n*math.log2(v*n/x[a]/y[b]) for (a,b),v in A.items())
o=mi(P);z=[]
for _ in range(200):
    g=defaultdict(list);[g[p[0]].append(p[2]) for p in P];[rg.shuffle(v) for v in g.values()];it={k:iter(v) for k,v in g.items()};z.append(mi([(p[0],p[1],next(it[p[0]])) for p in P]))
print('enlace final de renglon -> comienzo del siguiente: %.3f bits netos, p=%.3f (n=%d); dentro del renglon es 0,11 en A y 0,22 en B'%(o-np.mean(z),(1+sum(x>=o for x in z))/201,len(P)))
