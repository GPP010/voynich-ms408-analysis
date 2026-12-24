"""Seccion 14, parte 2: ¿los rotulos salen de la tabla de Farmaceutica? Palabras NUEVAS (ausentes del texto corrido) de 5-8 signos: rotulos frente a palabras nuevas de los parrafos."""
from piezas14 import *
class Tabla:
    """piezas independientes; a cada columna se le reserva para piezas no vistas la masa de Good-Turing, repartida con un bigrama de signos"""
    def __init__(s,ws,corte):
        s.corte=corte;P=[corte(w) for w in ws];s.C=[Counter(p[j] for p in P) for j in range(3)];s.N=len(ws);s.g=[max(1,sum(v==1 for v in c.values()))/s.N for c in s.C];s.B=[Counter() for _ in range(3)];s.U=[Counter() for _ in range(3)];s.al=len(set(''.join(ws)))+2
        for j in range(3):
            for x,n in s.C[j].items():
                q='^'+x+'$'
                for a,b in zip(q,q[1:]):s.B[j][a,b]+=n;s.U[j][a]+=n
    def col(s,w):
        o=[]
        for j,x in enumerate(s.corte(w)):
            q='^'+x+'$';e=sum(math.log2((s.B[j][a,b]+.1)/(s.U[j][a]+.1*s.al)) for a,b in zip(q,q[1:]));o.append(math.log2((1-s.g[j])*s.C[j][x]/s.N+s.g[j]*2**e))
        return o
    def __call__(s,w): return sum(s.col(w))
    def saca(s,r,n,lo_=5,hi=8,tope=10**6):
        L=[(list(c),list(np.cumsum(list(c.values())))) for c in s.C];o=[]
        while len(o)<n:
            w=''.join(r.choices(a,cum_weights=b)[0] for a,b in L)
            if lo_<=len(w)<=hi:o.append(w)
        return o
en=lambda w:5<=len(w)<=8
def analiza(T,resto,labs,corte,col=None):
    """T: {pliego: palabras} de los parrafos; resto: Counter del texto corrido fuera de T; labs: rotulos. Puntuacion = log2 P con la tabla de los otros pliegos, sin el efecto de la longitud (media de referencia por longitud)"""
    f=lambda t,w:t(w) if col is None else sum(t.col(w)[j] for j in col);todo=Counter(resto);[todo.update(v) for v in T.values()];tb={k:Tabla([w for q in T if q!=k for w in T[q]],corte) for k in T};R=[]
    for k in T:
        p=Counter(T[k])
        for w in p:
            if en(w) and todo[w]==p[w]:R.append((len(w),f(tb[k],w)))        # tipo nuevo: no sale fuera de su pliego
    N=[(len(w),np.mean([f(t,w) for t in tb.values()]),w) for w in labs if en(w) and w not in todo];b=np.polyfit([x[0] for x in R],[x[1] for x in R],1);a=lambda q:q[1]-np.polyval(b,q[0]);x=np.array([a(q) for q in R]);y=np.array([a(q) for q in N]);sd=x.std();return dict(ref=x/sd,lab=y/sd,d=float((y.mean()-x.mean())/sd),nuevas=[q[2] for q in N],n=sum(map(en,labs)))
def pval(x,y,r,n=2000):
    """una cola: ¿y mas baja que x? permutacion"""
    z=np.concatenate([x,y]);o=y.mean()-x.mean();g=np.random.default_rng(r.randrange(10**9));c=0
    for _ in range(n):
        g.shuffle(z);c+=z[:len(y)].mean()-z[len(y):].mean()<=o
    return (1+c)/(n+1)
def potencia(z,k,r,n=300):
    g=np.random.default_rng(r.randrange(10**9));c=0;x=z['ref'];x=g.choice(x,min(250,len(x)),replace=False);s=x.std()
    for _ in range(n):y=g.choice(z['lab'],k);c+=(y.mean()-x.mean())/(math.sqrt(y.var()/k+x.var()/len(x)))<-1.96
    return 100*c/n
