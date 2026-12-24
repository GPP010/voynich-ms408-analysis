"""Seccion 28: lo que ven los mandos (cifras28) y la pregunta sellada (pregunta28)"""
from medidas27 import *
from modelo28 import *
from rimas28 import clases,cerca1,CL
from comprueba25 import parejas
from orden26 import indice
import functools
TRA=[(1,2),(3,5)]
def fila28(L):
    """vistas y esperadas dentro del renglon: [iguales, a un signo, rima, partida (en ese orden)] x [1-2, 3-5 palabras]. Esperado: misma pagina, otro renglon, mismos sitios. A un signo: solo entre palabras de 4 signos o mas, las unicas que varian los modelos"""
    o=np.zeros((2,4,2))
    for x in por_bloque(L).values():
        t,g,V,W=aplana(x);M=clases(V);co_=np.array([len(w)<4 for w in V]);M[(M==2)&(co_[:,None]|co_[None])]=0;ix={w:i for i,w in enumerate(V)};D=np.zeros_like(M,bool)
        for w in V:
            for k in range(1,len(w)):
                a,b=ix.get(w[:k]),ix.get(w[k:])
                if a is not None and b is not None:D[a,b]=1
        r=g[0];rm=zonas(x)[1];si=np.concatenate([[0 if j==0 and l['mi'] else 2 if j==len(l['ws'])-1 and l['md'] else 1 for j in range(len(l['ws']))] for l in x]).astype(int)
        for p in range(g[2].max()+1):
            I=np.flatnonzero(g[2]==p);u=t[I]>=0
            if u.sum()<15:continue
            tt=np.where(u,t[I],0);C=M[tt][:,tt].astype(int);P=D[tt][:,tt];s=si[I];ot=(rm[I][:,None]!=rm[I][None])&u[:,None]&u[None];co=(s[:,None]*3+s[None])[ot];nn=np.bincount(co*6+C[ot],minlength=54).reshape(9,6).astype(float);np_=np.bincount(co,weights=P[ot],minlength=9);nv=np.maximum(nn[:,:5].sum(1),1);nt=np.maximum(nn.sum(1),1)
            for d in range(1,6):
                i=np.arange(len(I)-d)
                if len(i)<1:continue
                i=i[u[i]&u[i+d]&(r[I][i]==r[I][i+d])];q=int(d>2);c=C[i,i+d];k=s[i]*3+s[i+d];v=c<5
                for f,cl in enumerate((1,2,3)):o[0,f,q]+=(c==cl).sum();o[1,f,q]+=(nn[k[v],cl]/nv[k[v]]).sum()
                o[0,3,q]+=P[i,i+d].sum();o[1,3,q]+=(np_[k]/nt[k]).sum()
    return o
OBJ=['agrupacion','iguales 1-2','iguales 3-5','a un signo 1-2','a un signo 3-5','rima 1-2','rima 3-5','partidas a 1-2']
def cifras28(L):
    o=fila28(L);z=[agrup(L)];e=[.15]
    for f,q in((0,0),(0,1),(1,0),(1,1),(2,0),(2,1),(3,0)):z.append(math.log2((o[0,f,q]+.5)/(o[1,f,q]+.5)));e.append(1/math.log(2)/math.sqrt(o[0,f,q]+.5))
    return np.array(z),np.array(e)
@functools.lru_cache(400000)
def dos(a,b):
    """a dos cambios o menos"""
    if abs(len(a)-len(b))>2:return False
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        if min(q)>2:return False
        p=q
    return p[-1]<=2
def sinpar(a,b,e=0):
    """sin parecido: ni los dos ultimos signos, ni los dos primeros, ni a un signo, ni a dos signos si tienen 4 o mas. e=1 (estricta): ademas, distinto primer y distinto ultimo signo"""
    if a[-2:]==b[-2:] or a[:2]==b[:2]:return False
    if e and(a[-1]==b[-1] or a[0]==b[0]):return False
    if min(len(a),len(b))>=4:return not dos(a,b)
    return abs(len(a)-len(b))>1 or not cambio1(a,b)
def cambio1(a,b):
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)>len(b):a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
FIL=['sin parecido','sin parecido, estricta','con parecido']
def _dos(V,M,Q):
    """marca en M (clase 0) las parejas de 4 signos o mas a dos signos, solo donde Q"""
    n=np.array([len(w) for w in V]);I,J=np.nonzero(np.triu(Q|Q.T)&(M==0)&(n[:,None]>=4)&(n[None]>=4))
    for a,b in zip(I.tolist(),J.tolist()):
        if dos(V[a],V[b]):M[a,b]=M[b,a]=6
def pregunta28(L,enl=1,ajuste=0,listar=0):
    """por filtro: orden propio, parejas repetidas (log2 vistas/esperadas en el mismo orden) y en orden inverso. Siempre sin posibles palabras partidas ni trozos de un signo.
    enl: signos que cuentan a cada lado en el enlace que descuenta lo esperado.
    ajuste=1 (control): lo esperado se iguala, palabra a palabra, al numero de vecinas de esa clase que cada palabra tiene de verdad (12 pasadas), por si las rimas o las partidas quitan sitio a las demas parejas."""
    voc={w for l in L for w in l['ws']};S=np.zeros((3,4));lis=Counter()
    for b_,x in por_bloque(L).items():
        t,g,V,W=aplana(x);r=g[0];i=np.flatnonzero((t[1:]>=0)&(t[:-1]>=0)&(r[1:]==r[:-1])&(t[1:]!=t[:-1]));a=t[i];b=t[i+1];p=g[2][i];nV=len(V);fi=lambda z:np.unique(z,return_inverse=True);cu,cu_=fi([w[-enl:] for w in V]);cp,cp_=fi([w[:enl] for w in V]);nu,np2=len(cu),len(cp)
        wa=np.bincount(a,minlength=nV);wb=np.bincount(b,minlength=nV);K=np.flatnonzero(((wa>1)|(wb>1)|((wa>0)&(wb>0)))&np.array([len(w)>1 for w in V]));ix=np.full(nV,-1);ix[K]=np.arange(len(K));k=len(K);O=np.zeros((nu,np2));np.add.at(O,(cu_[a],cp_[b]),1);E=np.zeros((nu,np2));PG=[]
        for q in np.unique(p):
            m=p==q;A=np.bincount(a[m],minlength=nV);B=np.bincount(b[m],minlength=nV);N=m.sum();E+=np.outer(np.bincount(cu_,weights=A,minlength=nu),np.bincount(cp_,weights=B,minlength=np2))/N;PG.append((A[K],B[K],N))
        J=((O+1)/(E+1))[cu_[K]][:,cp_[K]];lam=np.zeros((k,k))
        for A,B,N in PG:u=np.flatnonzero(A);v=np.flatnonzero(B);lam[np.ix_(u,v)]+=np.outer(A[u],B[v])/N
        lam*=J;np.fill_diagonal(lam,0);R=np.zeros((k,k));m=(ix[a]>=0)&(ix[b]>=0);np.add.at(R,(ix[a[m]],ix[b[m]]),1);VK=[V[z] for z in K];M=clases(VK);y={w:z for z,w in enumerate(VK)}
        for w in voc:                       # tambien las palabras partidas cuya forma junta no esta en K
            for c in range(1,len(w)):
                c1,c2=y.get(w[:c]),y.get(w[c:])
                if c1 is not None and c2 is not None and c1!=c2:M[c1,c2]=M[c2,c1]=5
        _dos(VK,M,(lam>.03)|(R>0));u1=np.array([hash(w[-1]) for w in VK]);u2=np.array([hash(w[0]) for w in VK]);D0=M==0;D1=D0&(u1[:,None]!=u1[None])&(u2[:,None]!=u2[None]);D2=(M!=0)&(M!=5)&(M!=1)
        for q,D in enumerate((D0,D1,D2)):
            RR=R*D;LL=lam*D
            if ajuste:
                f,c=RR.sum(1),RR.sum(0)
                for _ in range(12):z=LL.sum(1);LL*=np.where(z>0,f/np.maximum(z,1e-9),0)[:,None];z=LL.sum(0);LL*=np.where(z>0,c/np.maximum(z,1e-9),0)[None]
            S[q]+=((RR*(RR-1)/2).sum(),(LL*LL/2).sum(),(RR*RR.T/2).sum(),(LL*LL.T/2).sum())
            if listar and q==0:
                T=RR*(RR-1)/2-LL*LL/2-RR*RR.T/2+LL*LL.T/2
                for c1,c2 in zip(*np.nonzero(np.abs(T)>.8)):lis[blk(x[0]),VK[c1],VK[c2]]+=T[c1,c2]
    o={}
    for q,n in enumerate(FIL):P=math.log2((S[q,0]+1)/(S[q,1]+1));I=math.log2((S[q,2]+1)/(S[q,3]+1));o[n]=(P-I,P,I)
    return (o,lis) if listar else o
def recorta(L):
    """sin la primera ni la ultima palabra de cada renglon"""
    return [{**l,'ws':l['ws'][1:-1],'du':l.get('du',[False]*len(l['ws']))[1:-1]} for l in L if len(l['ws'])>3]
def menos(L,s=0,n=6):
    """la pregunta menos lo que da el propio texto con las palabras barajadas dentro de cada pagina (media de n barajadas): quita el sesgo de la medida, que depende del vocabulario"""
    r=random.Random(f'baraja{s}');X=pregunta28(L);y=[]
    for _ in range(n):
        P=defaultdict(list);[P[l['page']].extend(l['ws']) for l in L]
        for p in sorted(P):r.shuffle(P[p])
        it={p:iter(w) for p,w in P.items()};y.append(pregunta28([{**l,'ws':[next(it[l['page']]) for _ in l['ws']]} for l in L]))
    return {k:tuple(X[k][i]-float(np.mean([z[k][i] for z in y])) for i in range(3)) for k in X}
