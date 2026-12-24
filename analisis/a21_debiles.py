"""Espacios firmes y debiles. Debil = union con >=25% de espacios dudosos en la mitad de pliegos usada para definirla; se evalua en la otra mitad."""
from textos import *
for lang in 'BA':
    L=voy(lang);fs=sorted({l['fold'] for l in L});random.Random(8).shuffle(fs);h=set(fs[::2]);A=[l for l in L if l['fold'] in h];B=[l for l in L if l['fold'] not in h]
    def tasas(L,m):
        c=defaultdict(lambda:[0,0])
        for l in L:
            for i in range(1,len(l['ws'])): c[l['ws'][i-1][-1],l['ws'][i][0]][l['du'][i]]+=1
        return {k:(v[1]/sum(v),sum(v)) for k,v in c.items() if sum(v)>=m}
    a=tasas(A,20);D={k for k,v in a.items() if v[0]>=.25};b=tasas(B,1);w=lambda ks:sum(b[k][0]*b[k][1] for k in ks if k in b)/max(1,sum(b[k][1] for k in ks if k in b))
    tot=sum(v[1] for v in b.values());print(f'Currier {lang}: uniones debiles definidas con la mitad 1: {sorted(x+"|"+y for x,y in D)}')
    print(f'   en la mitad 2 son el {100*sum(b[k][1] for k in D if k in b)/tot:.0f}% de los espacios; dudosos {100*w(D):.0f}% frente a {100*w(set(b)-D):.0f}% en el resto')
    V=Counter(w for l in L for w in l['ws'] if '?' not in w);P=[(l['ws'][i-1],l['ws'][i]) for l in B for i in range(1,len(l['ws'])) if not l['du'][i] and '?' not in l['ws'][i-1]+l['ws'][i] and min(len(l['ws'][i-1]),len(l['ws'][i]))>1]
    r=random.Random(0)
    for nm,t in (('debiles',True),('firmes',False)):
        Q=[p for p in P if ((p[0][-1],p[1][0]) in D)==t];o=np.mean([V[x+y]>0 for x,y in Q]);g=defaultdict(list)
        for i,(x,y) in enumerate(Q): g[x[-1],y[0]].append(i)
        z=[]
        for _ in range(100):   # azar: recombina palabras con la MISMA union
            n=0
            for ix in g.values():
                j=ix[:];r.shuffle(j);n+=sum(V[Q[u][0]+Q[v][1]]>0 for u,v in zip(ix,j))
            z.append(n/len(Q))
        print(f'   {nm}: n={len(Q)} la fusion existe como palabra {100*o:.1f}% (misma union, otras palabras {100*np.mean(z):.1f}%, p={(1+sum(q>=o for q in z))/101:.2f})')
    n=[len(w) for l in L for w in l['ws']];J=[]
    for l in L:
        c=''
        for i,x in enumerate(l['ws']):
            if i and (l['ws'][i-1][-1],x[0]) in D:c+=x
            else:
                if c:J.append(c)
                c=x
        J.append(c)
    print(f'   longitud media {np.mean(n):.2f}±{np.std(n):.2f} -> uniendo debiles {np.mean([len(x) for x in J]):.2f}±{np.std([len(x) for x in J]):.2f}; palabras unicas/tipos {np.mean([v==1 for v in Counter(w for l in L for w in l["ws"]).values()]):.2f} -> {np.mean([v==1 for v in Counter(J).values()]):.2f}')
    f=lambda ok:(lambda q:f'{100*np.mean(q):.0f}% ({len(q)})')([bool(m[1]) for l in L for i in range(1,len(l['ws'])) for m in [re.fullmatch('(d?)(?:aiin|ain|air|ar|al|am|or|ol)',l['ws'][i])] if m and not l['du'][i] and ((l['ws'][i-1][-1] in 'rs')==ok)])
    print('   d- tras r,s:',f(True),'| tras cualquier otro signo:',f(False))
