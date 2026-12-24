"""¿A quien se parece f58, quitando -edy de todos? ¿Y son iguales f58r y f58v? Referencias del mismo tamano; las hojas de control nunca estan en su propia referencia."""
from termina18 import *
from multiprocessing import Pool
RE=('M3B','Bot2','Baln','A-G','O-S');NW=1100
RAS={'raices':lambda r,g,w:r,'terminacion a igual raiz':None,'piezas':None}
def punt(P,refs):
    """log-verosimilitud por palabra bajo cada referencia: raices, y terminacion dada la raiz"""
    o=np.zeros((len(refs),2))
    for i,R in enumerate(refs):
        for _,r,g,p,_ in P:
            k=r if r in R.S else '*';v=R.p(r);o[i]+=R.lf[R.ik[k]]-(math.log(500) if k=='*' else 0),math.log(v[g]/(1-v[0]))
    return o/len(P)
sin=lambda P:[x for x in P if x[2]]
def tarea(s):
    G=nombre();rg=np.random.default_rng(s);T={'f58':G['f58'][0]['L'],'f58r':[l for l in G['f58'][0]['L'] if l['page']=='f58r'],'f58v':[l for l in G['f58'][0]['L'] if l['page']=='f58v']}
    for b in RE:u=G[b][rg.integers(len(G[b]))];T['ctrl '+b]=(u,[u['L'][k] for k in rg.permutation(len(u['L']))[:80]])
    o={}
    for n,x in T.items():
        u,L=x if isinstance(x,tuple) else (None,x);refs=[]
        for b in RE:
            P=[q for y in G[b] if y is not u for q in sin(pals(y['L']))];refs.append(Ref([P[k] for k in rg.permutation(len(P))[:NW]]))
        o[n]=punt(sin(pals(L)),refs)
    return o
def dist(P1,P2):
    """distancia ji2 entre dos listas en familias de terminacion + raices frecuentes"""
    o=0
    for f in(lambda x:x[2],lambda x:x[1]):
        a,b=Counter(map(f,P1)),Counter(map(f,P2));N1,N2=len(P1),len(P2)
        for k in a.keys()|b.keys():
            e=(a[k]+b[k])/(N1+N2)
            if a[k]+b[k]>=5:o+=((a[k]/N1-b[k]/N2)**2)/e/(1/N1+1/N2)
    return o
def caras(args):
    n,L1,L2=args;rg=np.random.default_rng(0);a,b=sin(pals(L1)),sin(pals(L2));d=dist(a,b);L=L1+L2;z=[]
    for _ in range(500):q=rg.permutation(len(L));z.append(dist(sin(pals([L[k] for k in q[:len(L1)]])),sin(pals([L[k] for k in q[len(L1):]]))))
    return n,d/np.mean(z),(1+sum(x>=d for x in z))/501
if __name__=='__main__':
    G=nombre();J=[]
    for b in('f58','Rec','Baln','Bot2'):
        for u in G[b]:
            pg=defaultdict(list);[pg[l['page']].append(l) for l in u['L']];K=[k for k in pg if len(pg[k])>=8]
            J+=[(f'{b} {x}/{y}',pg[x][:41],pg[y][:41]) for x in K for y in K if x<y and re.match(r'f\d+',x)[0]==re.match(r'f\d+',y)[0]]
    with Pool(8) as p:Z=p.map(tarea,range(160),chunksize=5);C=p.map(caras,J)
    print('== Parecido (bits por palabra respecto a la mejor referencia; % de veces que gana)')
    for n in Z[0]:
        A=np.array([z[n] for z in Z])/math.log(2);A=np.concatenate([A,A.sum(2)[...,None]],2)
        for k,t in enumerate(('raices','terminacion a igual raiz','las dos')):m=A[:,:,k].mean(0);w=np.bincount(A[:,:,k].argmax(1),minlength=5)/len(A);print(f'{n:10s}{t:26s}',' '.join(f'{b}:{x-m.max():.2f}({100*y:.0f}%)' for b,x,y in zip(RE,m,w)))
    print('\n== Recto frente a vuelto (1 = lo que da mezclar los renglones)');[print(f'{n} {d:.2f} p={q:.3f}') for n,d,q in C]
