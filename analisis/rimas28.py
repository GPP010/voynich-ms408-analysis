"""Seccion 28, parte 1: radiografia de las rimas. Rima = dos palabras distintas, a mas de un signo de distancia, con los mismos dos ultimos signos.
Esperado: parejas de la misma pagina, de renglones distintos y con los mismos sitios (primera, media, ultima del renglon). No cuentan las parejas que juntas forman una palabra del texto (posibles palabras partidas).
Uso: rimas28.py controles | voynich"""
import sys
from calibra27 import *
from pico26 import zonas,zona,ZON
CL=['otras','iguales','a un signo','rima','mismo comienzo','fuera'];DM=6;BLO=['E','L','H2','B2','S3']
def cerca1(V):
    """parejas de tipos a un cambio, insercion o supresion, de cualquier longitud"""
    H=defaultdict(set);S=set()
    for a,w in enumerate(V):
        for i in range(len(w)):H[w[:i]+'_'+w[i+1:]].add(a)
        for i in range(len(w)+1):H[w[:i]+'_'+w[i:]].add(a)
    for s in H.values():
        if len(s)>1:S.update(itertools.combinations(sorted(s),2))
    return S
def clases(V):
    """matriz tipo x tipo con la clase de cada pareja"""
    n=len(V);ix={w:i for i,w in enumerate(V)};f=np.array([hash(w[-2:]) for w in V]);c=np.array([hash(w[:2]) for w in V]);M=np.zeros((n,n),np.uint8);M[c[:,None]==c[None]]=4;M[f[:,None]==f[None]]=3
    for a,b in cerca1(V):M[a,b]=M[b,a]=2
    for w in V:
        for k in range(1,len(w)):
            a,b=ix.get(w[:k]),ix.get(w[k:])
            if a is not None and b is not None:M[a,b]=M[b,a]=5
    np.fill_diagonal(M,1);return M
def rimas(L):
    """{hoja: [bloque x zona x distancia x clase x (vistas, esperadas)]}; zonas: dentro, dibujo, salto de renglon, salto de parrafo"""
    out=defaultdict(lambda:np.zeros((5,4,DM,6,2)))
    for b,x in por_bloque(L).items():
        kb=BLO.index(blk(x[0]));t,g,V,W=aplana(x);M=clases(V);Z=zonas(x);r=Z[1];si=np.concatenate([[0 if j==0 and l['mi'] else 2 if j==len(l['ws'])-1 and l['md'] else 1 for j in range(len(l['ws']))] for l in x]).astype(int);fo=np.concatenate([[l['fold']]*len(l['ws']) for l in x])
        for p in range(g[2].max()+1):
            I=np.flatnonzero(g[2]==p);u=t[I]>=0
            if u.sum()<15:continue
            tt=np.where(u,t[I],0);C=M[tt][:,tt];ot=(r[I][:,None]!=r[I][None])&u[:,None]&u[None];E=np.zeros((3,3,6))
            for a in range(3):
                for c in range(3):q=ot&(si[I][:,None]==a)&(si[I][None]==c);E[a,c]=np.bincount(C[q],minlength=6)
            E=E/np.maximum(E[:,:,:5].sum(2,keepdims=True),1);O=out[fo[I[0]]]
            for d in range(1,DM+1):
                i=np.arange(len(I)-d)
                if len(i)<1:continue
                i=i[u[i]&u[i+d]];z=zona(Z,I[i],I[i+d]);c=C[i,i+d];s=(si[I][i],si[I][i+d]);v=c<5
                for k in range(4):
                    q=(z==k);O[kb,k,d-1,:,0]+=np.bincount(c[q],minlength=6);O[kb,k,d-1,:5,1]+=E[s[0][q&v],s[1][q&v],:5].sum(0)
    return dict(out)
GRU={'A':[0,1],'B':[2,3,4],'A, botanica (mano 1)':[0],'A, botanica y farmacia (mano 1)':[1],'B, botanica (mano 2)':[2],'B, balnearia (mano 2)':[3],'B, estrellas (mano 3)':[4]}
def razon(o,g,z,D,c=3):
    s=o[GRU[g]][:,z][:,[d-1 for d in D],c].sum((0,1));return math.log2((s[0]+.5)/(s[1]+.5))
def remuestra(H,f,n=2000,seed=1):
    """f(suma de hojas) con hojas remuestreadas dentro de cada bloque"""
    r=np.random.default_rng(seed);K=[[h for h in sorted(H) if H[h][b].any()] for b in range(5)];A=[np.array([H[h][b] for h in k]) if k else np.zeros((1,)+(4,DM,6,2)) for b,k in enumerate(K)];o=[]
    for _ in range(n):o.append(f(np.array([a[r.integers(0,len(a),len(a))].sum(0) for a in A])))
    return np.array(o)
suma=lambda H:sum(H.values())
def una(a):
    m,v,s=a
    if m=='voynich':L=corpus(v)
    elif m in('S1','S2'):L=haz27(m,v,0,s)+haz27(m,v,1,s)
    else:L=haz25(m,v,s)
    if m in('S1','S2'):
        G=defaultdict(list);[G[l['fold']].append(l) for l in L];L=[l for f in dict.fromkeys(l['fold'] for l in corpus(v)) for l in G[f]]
    return a,rimas(L)
def fila(H,g):
    o=suma(H);f=lambda o:[razon(o,g,0,[1]),razon(o,g,2,[1]),razon(o,g,0,[1])-razon(o,g,2,[1])]
    return np.array(f(o)),np.percentile(remuestra(H,f),[2.5,97.5],0)
def regla(x,q):
    """dentro, salto, diferencia y sus intervalos"""
    if q[0,0]<=0:return 'SIN RIMA DENTRO'
    if q[0,2]>0:return 'SE CORTA' if q[0,1]<=0 else 'BAJA PERO AGUANTA'
    return 'AGUANTA' if q[0,1]>0 else 'NO SE DECIDE'
if __name__=='__main__':
    if sys.argv[1]=='controles':
        J=[(m,v,s) for m in('S1','S2','celso','cocina','timm') for v in 'AB' for s in range(1000,1008)]
        with Pool(8) as p:Z=p.map(una,J,chunksize=1)
        pickle.dump(Z,open(INT+'rim28c.pkl','wb'));print('log2 vistas/esperadas de rimas a 1 palabra: media de 8 textos (desviacion) dentro | al saltar | y por distancia dentro; veredicto de la regla por texto')
        for v in 'AB':
            for m in('S1','S2','celso','cocina','timm'):
                H=[h for a,h in Z if a[:2]==(m,v)];X=np.array([[razon(suma(h),v,0,[d]) for d in range(1,7)]+[razon(suma(h),v,2,[1])] for h in H]);c=Counter(regla(*fila(h,v)) for h in H);print(v,f'{MODN27[m]:24} {X[:,0].mean():+.2f} ({X[:,0].std():.2f}) | {X[:,6].mean():+.2f} ({X[:,6].std():.2f}) |',np.round(X[:,:6].mean(0),2).tolist(),dict(c))
    else:
        H={}
        for v in 'AB':H.update(una(('voynich',v,0))[1])
        pickle.dump(H,open(INT+'rim28v.pkl','wb'));o=suma(H);print('grupo | rimas vistas/esperadas a 1 palabra dentro | al saltar de renglon | log2 dentro, salto, diferencia (95 %) | veredicto')
        for g in GRU:
            x,q=fila(H,g);s=o[GRU[g]].sum(0);print(f'{g:34} {s[0,0,3,0]:.0f}/{s[0,0,3,1]:.0f} | {s[2,0,3,0]:.0f}/{s[2,0,3,1]:.0f} | '+', '.join(f'{x[i]:+.2f} ({q[0,i]:+.2f} a {q[1,i]:+.2f})' for i in range(3))+' | '+regla(x,q))
        for n,(a,b) in {'B menos A':('B','A'),'balnearia menos botanica B (misma mano 2)':('B, balnearia (mano 2)','B, botanica (mano 2)'),'estrellas (mano 3) menos mano 2':('B, estrellas (mano 3)','B, balnearia (mano 2)'),'farmacia menos botanica en A (mano 1)':('A, botanica y farmacia (mano 1)','A, botanica (mano 1)')}.items():
            f=lambda o:[razon(o,a,0,[1])-razon(o,b,0,[1])];q=np.percentile(remuestra(H,f),[2.5,97.5]);print(f'{n:44} {f(o)[0]:+.2f} ({q[0]:+.2f} a {q[1]:+.2f})')
        for v in 'AB':
            for k,z in enumerate(ZON):print(v,f'{z:9} rimas por distancia 1 a 6:',' '.join(f'{razon(o,v,k,[d]):+.2f}' for d in range(1,7)),'| n a distancia 1',int(o[GRU[v]].sum(0)[k,0,:5,0].sum()))
            for c in(1,2,3,4):q=remuestra(H,lambda o:[razon(o,v,0,[1],c),razon(o,v,2,[1],c)],500);p=np.percentile(q,[2.5,97.5],0);print(v,f'{CL[c]:15} dentro {razon(o,v,0,[1],c):+.2f} ({p[0,0]:+.2f} a {p[1,0]:+.2f}) | al saltar {razon(o,v,2,[1],c):+.2f} ({p[0,1]:+.2f} a {p[1,1]:+.2f})')
