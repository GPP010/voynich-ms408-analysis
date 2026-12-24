"""Seccion 25, comprobaciones POSTERIORES al sello. Uso: comprueba25.py orden | lista | pliego | dudosos"""
import sys
from textos25 import *
from multiprocessing import Pool
def parejas(t,W,g,ult=1,pri=1,gr=2,lag=1,listar=0):
    """3a general: ult/pri = signos que cuentan en el enlace; gr = grupo que fija las palabras esperadas (1 parrafo, 2 pagina); lag = distancia. Devuelve vistas y esperadas en el mismo orden, y en orden inverso"""
    r=g[0];q=(t[lag:]>=0)&(t[:-lag]>=0)&(r[lag:]==r[:-lag])&(t[lag:]!=t[:-lag]);i=np.flatnonzero(q);a=t[i];b=t[i+lag];p=g[gr][i];V={x:w for x,w in zip(t,W) if w};f=lambda x:V[x][-ult:];c=lambda x:V[x][:pri]
    pa=defaultdict(Counter);pb=defaultdict(Counter)
    for x,y,s in zip(a,b,p):pa[s][x]+=1;pb[s][y]+=1
    N={s:sum(k.values()) for s,k in pa.items()};O=Counter((f(x),c(y)) for x,y in zip(a,b));E=Counter()
    for s in pa:
        fa=Counter();cb=Counter();[fa.update({f(x):n}) for x,n in pa[s].items()];[cb.update({c(y):n}) for y,n in pb[s].items()]
        for x in fa:
            for y in cb:E[x,y]+=fa[x]*cb[y]/N[s]
    J={k:(O[k]+1)/(e+1) for k,e in E.items()};wa,wb=Counter(a),Counter(b);lam=Counter()
    for s in pa:
        for x,n in pa[s].items():
            if wa[x]<2 and wb[x]<2:continue
            fx=f(x)
            for y,m in pb[s].items():
                if x!=y:lam[x,y]+=n*m/N[s]*J[fx,c(y)]
    R=Counter(zip(a,b));o=sum(n*(n-1)/2 for n in R.values());e=sum(z*z/2 for z in lam.values());oi=sum(n*R.get((y,x),0) for (x,y),n in R.items())/2;ei=sum(z*lam.get((y,x),0) for (x,y),z in lam.items())/2
    if listar:return R,lam,V,(a,b,p)
    return np.array([o,e,oi,ei])
CAS=[('como en el sello',{}),('enlace con 2 + 2 signos',dict(ult=2,pri=2)),('palabras del parrafo',dict(gr=1)),('a distancia 2',dict(lag=2)),('a distancia 3',dict(lag=3))]
def fuente(m,v,s):return corpus(v) if m=='voynich' else haz25(m,v,s)
def orden1(a):
    m,v,s=a;B=[aplana(x) for x in por_bloque(fuente(m,v,s)).values()];o=[]
    for n,k in CAS:
        z=sum(parejas(t,W,g,**k) for t,g,_,W in B);o+=[math.log2((z[0]+1)/(z[1]+1)),math.log2((z[2]+1)/(z[3]+1))]
    return a,o
def orden():
    M=['voynich','piezas','pag','nbc','nbk','nbpc','timm','auto45','celso','cocina','hom3','desord']
    with Pool(8) as p:Z=p.map(orden1,[(m,v,s) for m in M for v in 'AB' for s in range(37,38 if m=='voynich' else 43)],chunksize=1)
    print('log2 vistas/esperadas de parejas repetidas: mismo orden / orden inverso (6 textos por modelo)');print(' '*42+' | '.join(f'{n:>24}' for n,_ in CAS))
    for v in 'AB':
        for m in M:
            x=np.array([o for (a,b,_),o in Z if a==m and b==v]);k=x.mean(0);d=x.std(0);print(v,f"{MODN.get(m,'VOYNICH'):38}",' | '.join(f'{k[2*i]:6.2f}±{d[2*i]:4.2f} / {k[2*i+1]:5.2f}   ' for i in range(len(CAS))))
def lista():
    for v in 'AB':
        T=Counter();hojas=defaultdict(set);ex=Counter();ob=es_=0
        for b,x in sorted(por_bloque(corpus(v)).items()):
            t,g,_,W=aplana(x);R,lam,V,(a,c,p)=parejas(t,W,g,listar=1);fo={};[fo.setdefault((y,z),set()).add(q) for y,z,q in zip(a,c,p)]
            for k,n in R.items():
                T[b,V[k[0]],V[k[1]]]=(n,lam[k],len(fo[k]));ex[b,V[k[0]],V[k[1]]]=n*(n-1)/2-lam[k]**2/2
        pos=sum(z for z in ex.values());print(f'== {v}: exceso total {pos:.0f} parejas de apariciones; las 10 mayores suman {sum(z for _,z in ex.most_common(10)):.0f}; frases con 3+ apariciones y el doble de lo esperado: {sum(1 for n,l,_ in T.values() if n>=3 and n>=2*l)}')
        for k,z in ex.most_common(22):print('  ',*k,'veces %d, esperadas %.1f, paginas %d'%T[k])
def pliego1(a):
    m,v,s=a;L=corpus(v);r=random.Random(f'pl{v}{s}');Mo={};o=[None]*len(L);G=defaultdict(list);B=defaultdict(list);[(G[l['fold']+blk(l)].append(i),B[blk(l)].extend(w for w in l['ws'] if ok(w))) for i,l in enumerate(L)]
    for b in B:Mo[b]=Comp(B[b])
    for p,I in G.items():
        M=Mo[blk(L[I[0]])];phi=M.pesos([w for i in I for w in L[i]['ws'] if ok(w)])
        for i in I:o[i]=[M.saca(r,phi) for _ in L[i]['ws']]
        M.m={k:x for k,x in M.m.items() if k[1]==id(None)}
    return a,mide25(viste(v,o),s,20)
def pliego():
    with Pool(8) as p:Z=p.map(pliego1,[('pl',v,s) for v in 'AB' for s in range(12)],chunksize=1)
    for v in 'AB':print(f'{v} Piezas con habitos de pliego:',{x[:16]:f'{np.mean([M[x] for a,M in Z if a[1]==v]):.2f}±{np.std([M[x] for a,M in Z if a[1]==v]):.2f}' for x in NOM})
def dudosos():
    for v in 'AB':
        L=[]
        for l in corpus(v):
            ws=[]
            for w,d in zip(l['ws'],l['du']):
                if d and ws:ws[-1]+=w
                else:ws.append(w)
            L.append({**l,'ws':ws})
        M=mide25(L,1,40);print(v,'uniendo los espacios dudosos:',{x[:16]:round(M[x],2) for x in NOM})
if __name__=='__main__':{'orden':orden,'lista':lista,'pliego':pliego,'dudosos':dudosos}[sys.argv[1]]()
