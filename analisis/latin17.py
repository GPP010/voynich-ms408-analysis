"""EXPLORATORIO: habitos ortograficos realistas del latin, de uno, dos y tres a la vez. Mismos tamanos que Botanica A-G / Farmaceutica. Salida r63.txt"""
from cambios16 import *
RG={'-m → raya':('m$','~'),'-us → 9':('us$','9'),'-s → s larga/redonda':('s$','z'),'-i → -j':('i$','j'),'u- → v-':('^u','v'),'-que → q3':('que$','q3'),'ae → e':('ae','e'),'con-/com- → 9':('^co[nm]','9'),'-ur/-er → gancho':('[ue]r$','2'),'-t → signo de -t':('t$','4'),'i- → y-':('^i','y'),'per/pro → p barrada':('^p(er|ro)','P'),'-is → signo de -is':('is$','&')}
RX={k:(re.compile(a),b) for k,(a,b) in RG.items()}
def aplica(ws,K,q,r):
    o=[]
    for w in ws:
        for k in K:
            if len(w)>1 and r.random()<q:w=RX[k][0].sub(RX[k][1],w)
        o.append(w)
    return o
def prue(a):
    K,q0,q1,s=a;r=random.Random(s);h=HS[:];r.shuffle(h);k=t=0
    while t<2250:t+=len(HJ[h[k]]);k+=1
    S1=junta({x:HJ[x] for x in h[:k]},r);S0={x:HJ[x] for x in h[k:]};t=obra('celso5' if s%2 else 'celso7');B=[t[37*j:37*j+37] for j in range(len(t)//37)];r.shuffle(B);t=[w for b in B for w in b];j=0
    for S,q in((S1,q1),(S0,q0)):
        for x in S:m=len(S[x]);S[x]=aplica([t[(j+z)%len(t)] for z in range(m)],K,q,r);j+=m
    e=mide_exceso(S1,S0,tercios,1,s);return (K,q0,q1),(e['Ip'],e['E'])
if __name__=='__main__':
    T=obra('celso5')+obra('celso7');fr={k:100*np.mean([bool(RX[k][0].search(w)) for w in T]) for k in RG};print('% de palabras que toca cada habito:',{k:round(v,1) for k,v in fr.items()})
    cs=[(k,) for k in RG]+list(itertools.combinations(RG,2))+list(itertools.combinations(RG,3))
    with Pool(9) as p:
        Z=p.map(prue,[(K,.1,.9,s) for K in cs for s in range(2)],chunksize=4);G=defaultdict(list);[G[a].append(m) for a,m in Z];M={a[0]:np.mean(v,0) for a,v in G.items()}
        for n in(1,2,3):
            q=sorted(((M[K][0],M[K][1],K) for K in M if len(K)==n),reverse=True);print(f"\n{n} habitos, proporcion 10 % -> 90 %: {len(q)} combinaciones; llegan a 0,115 bits {sum(x[0]>=.115 for x in q)}; de ellas con exceso <=0,004: {sum(x[0]>=.115 and x[1]<=.004 for x in q)}; mediana {np.median([x[0] for x in q]):.3f}");[print(f"   {a:+.3f} {b:+.4f} {' + '.join(K)}") for a,b,K in q[:4]]
        top=sorted((K for K in M if len(K)==3),key=lambda K:-M[K][0])[:3]+sorted((K for K in M if len(K)==2),key=lambda K:-M[K][0])[:2];Z=p.map(prue,[(K,a,b,s) for K in top for a,b in((.3,.7),(.2,.8),(.1,.9),(0.,1.)) for s in range(12)],chunksize=2)
    G=defaultdict(list);[G[a].append(m) for a,m in Z];print('\nmejores, 12 repeticiones:');CU={}
    for K in top:
        c=[(np.mean(G[K,a,b],0),np.max(np.array(G[K,a,b])[:,1])) for a,b in((.3,.7),(.2,.8),(.1,.9),(0.,1.))];CU[K]=[x[0] for x in c];print('  ',' + '.join(K),'|',' '.join(f"{n}: ({m[0]:+.3f},{m[1]:+.4f}; max {x:+.4f})" for n,(m,x) in zip(('30-70','20-80','10-90','0-100'),c)))
    pickle.dump(CU,open('intermedios/lat17.pkl','wb'))
