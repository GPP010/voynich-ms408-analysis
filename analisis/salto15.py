"""Seccion 15: ¿las piezas saltan con el dibujo o derivan con el orden? Unidad = folio; hoja = bifolio.
Producto interno insesgado entre perfiles de piezas (chi2 sobre frecuencias): el ruido de muestreo no cuenta como distancia y nunca se comparan folios de la misma hoja."""
from piezas14 import *
import itertools
_o=None
def orden():
    global _o
    if _o is None:
        _o={}
        for p in re.findall(r'^<(f\d[^>.]*)>\s+<!',open(os.path.join(D,'ZL3b-n.txt'),encoding='utf-8',errors='ignore').read(),flags=re.M):_o.setdefault(re.match(r'f\d+',p)[0],len(_o))
    return _o
def folios(v,secs,dud='espacio',interior=False):
    """[{fol,hoja,cua,pos,sec,ws}] en orden de encuadernacion. interior: sin primera linea de parrafo ni primera/ultima palabra del renglon"""
    g={}
    for l in voynich(v,'todo',dud):
        if l['sec'] in secs:
            f=re.match(r'f\d+',l['page'])[0];u=g.setdefault((f,l['sec']),dict(fol=f,hoja=l['fold'],cua=l['fold'][0],pos=orden()[f],sec=l['sec'],ws=[]))
            if interior and l['ini']:continue
            u['ws']+=[w for w in(l['ws'][1:-1] if interior else l['ws']) if ok(w)]
    return sorted((u for u in g.values() if len(u['ws'])>=20),key=lambda u:u['pos'])
def gram(U,corte=tercios,fmin=.005):
    """G[i,j] = suma ponderada de p_i p_j por pieza (insesgado, tambien en la diagonal). Piezas raras juntas en 'otras' """
    n=np.array([len(u['ws']) for u in U],float);G=np.zeros((len(U),)*2)
    for c in range(3):
        C=[Counter(corte(w)[c] for w in u['ws']) for u in U];T=sum(C,Counter());N=sum(T.values());K=[k for k,x in T.items() if x>=fmin*N];X_=np.array([[q[k] for k in K]+[sum(q.values())-sum(q[k] for k in K)] for q in C],float);p=X_.sum(0)/N;k=p>0;X_=X_[:,k];w=1/p[k];A=(X_*w)@X_.T/np.outer(n,n);np.fill_diagonal(A,((X_**2-X_)*w).sum(1)/(n*(n-1)));G+=A
    return G,n
class Med:
    def __init__(s,U,corte=tercios,G=None):
        s.U=U;s.G,s.n=G if G is not None else gram(U,corte);h=np.array([u['hoja'] for u in U]);s.h=h;s.M=(h[:,None]!=h[None,:])*np.outer(s.n,s.n)
    def pi(s,a,b,m=None):
        """media de G entre los folios a y b, solo hojas distintas"""
        W=s.M[np.ix_(a,b)];t=W.sum();return (W*s.G[np.ix_(a,b)]).sum()/t if t else float('nan')
    def d2(s,a,b): return s.pi(a,a)+s.pi(b,b)-2*s.pi(a,b)
    def lam(s,L,E,P): 
        """posicion de L en el eje E(0) -> P(1)"""
        ee,pp,ep=s.pi(E,E),s.pi(P,P),s.pi(E,P);return (s.pi(L,P)-s.pi(L,E)-ep+ee)/(pp-2*ep+ee)
    def notas(s,E,P):
        """nota de cada folio sin usar su propia hoja en el eje"""
        o=[]
        for i in E+P:e=[j for j in E if s.h[j]!=s.h[i]];p=[j for j in P if s.h[j]!=s.h[i]];o.append(s.lam([i],e,p))
        return np.array(o)
ix=lambda U,f:[i for i,u in enumerate(U) if f(u)]
def dist(x): return math.copysign(math.sqrt(abs(x)),x)
# --- contrastes
TARD=('O','Q')      # cuadernos donde la Botanica de la mano 1 convive con Farmaceutica
def salto_A(M,placebos=None):
    U=M.U;H=ix(U,lambda u:u['sec'][0]=='H');P=ix(U,lambda u:u['sec'][0]=='P');E=[i for i in H if U[i]['cua'] not in TARD];L=[i for i in H if U[i]['cua'] in TARD];return H,P,E,L
def placebo(M,E,P,k=2):
    """nota de cada pareja de hojas de la Botanica temprana, tratada como si fuera la tardia"""
    hs=sorted({M.h[i] for i in E});o=[]
    for c in itertools.combinations(hs,k):L=[i for i in E if M.h[i] in c];e=[i for i in E if M.h[i] not in c];o.append(M.lam(L,e,P))
    return np.array(o)
def mitades_orden(M,I,clave=lambda u:u['pos']):
    s=sorted(I,key=lambda i:clave(M.U[i]));t=np.cumsum(M.n[s]);k=int(np.searchsorted(t,t[-1]/2))+1;return s[:k],s[k:]
def tendencia(M,H,x,y,n=2000,seed=0):
    """pendiente de la nota y (por folio) con el orden x (0-1), permutando hojas enteras entre posiciones"""
    r=np.random.default_rng(seed);w=M.n[H];f=lambda x:np.sum(w*(x-np.average(x,weights=w))*y)/np.sum(w*(x-np.average(x,weights=w))**2);o=f(x);hs=sorted({M.h[i] for i in H});pos={h:np.mean([x[j] for j,i in enumerate(H) if M.h[i]==h]) for h in hs};xh=np.array([pos[M.h[i]] for i in H]);o=f(xh);z=[]
    for _ in range(n):q=dict(zip(hs,r.permutation([pos[h] for h in hs])));z.append(f(np.array([q[M.h[i]] for i in H])))
    z=np.array(z);return o,z.std(),(1+(abs(z)>=abs(o)).sum())/(n+1)
def dentro(M,I,n=2000,seed=0):
    """nivel (a): dentro de cada cuaderno, ¿crece la distancia con la separacion de folios? Permuta hojas entre profundidades y les da la vuelta. Devuelve pendiente por folio en unidades de d2"""
    U=M.U;r=random.Random(seed);Q=defaultdict(list);[Q[U[i]['cua']].append(i) for i in I];B=[]
    dg=np.diag(M.G);D2=dg[:,None]+dg[None,:]-2*M.G
    for c,J in Q.items():
        hs=defaultdict(list);[hs[M.h[i]].append(i) for i in J]
        if len(hs)<2:continue
        B.append((list(hs.values()),{i:U[i]['pos'] for i in J}))
    def par(asig):
        a=[];b=[];w=[];g=[]
        for q,(H_,_) in enumerate(B):
            for x,y in itertools.combinations(range(len(H_)),2):
                for i in H_[x]:
                    for j in H_[y]:a.append(abs(asig[i]-asig[j]));b.append(D2[i,j]);w.append(M.n[i]*M.n[j]);g.append(q)
        a,b,w,g=map(np.array,(a,b,w,g));a=a.astype(float)
        for q in set(g):k=g==q;a[k]-=np.average(a[k],weights=w[k]);b[k]-=np.average(b[k],weights=w[k])
        return (w*a*b).sum()/(w*a*a).sum()
    ob=par({i:p for _,P in B for i,p in P.items()});z=[]
    for _ in range(n):
        s={}
        for H_,P in B:
            sl=[sorted(P[i] for i in h) for h in H_];k=[t for t in range(len(H_))];r.shuffle(k)
            for h,t in zip(H_,k):
                v=sl[t][:];r.shuffle(v)
                for a_,i in enumerate(h):s[i]=v[a_%len(v)]
        z.append(par(s))
    z=np.array(z);return ob,z.std(),(1+(z>=ob).sum())/(n+1),len(B)
def misma_hoja(M,I):
    """distancia media entre los dos folios de una hoja frente a folios de hojas distintas del mismo cuaderno"""
    U=M.U;dg=np.diag(M.G);a=[];b=[]
    for i,j in itertools.combinations(I,2):
        if U[i]['cua']==U[j]['cua']:(a if M.h[i]==M.h[j] else b).append((dg[i]+dg[j]-2*M.G[i,j],M.n[i]*M.n[j]))
    f=lambda z:np.average([q[0] for q in z],weights=[q[1] for q in z]);return f(a),f(b)
def rellena_f(U,t,d=0):
    """vierte un texto seguido en los folios, en orden de encuadernacion"""
    o=[];i=d
    for u in U:n=len(u['ws']);o.append({**u,'ws':[t[(i+k)%len(t)] for k in range(n)]});i+=n
    return o
def plano(U1,U0,s=0,nul=0,part=2):
    """(Ip, E) del plano de la seccion 14, con folios como unidad y sin folios de una misma hoja repartidos entre ajuste y prueba dentro de cada grupo"""
    S=[defaultdict(list),defaultdict(list)]
    for q,U in enumerate((U1,U0)):
        for u in U:S[q][u['hoja']]+=u['ws']
    return mide_exceso(S[0],S[1],tercios,part,s)
