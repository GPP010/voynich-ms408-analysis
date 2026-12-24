"""Seccion 21, parte 1: al empezar renglon, ¿y- ocupa el sitio de o- ante galaza (okeedy -> ykeedy)?"""
from margen20 import *
G='ktpfKTPF';RG=re.compile('(qo|o|y|)(['+G+'].*)$');SO=re.compile('([dst])(o.*)$')
def par_(w):
    """(inicio, raiz con galaza) si la palabra es galaza..., o+galaza..., y+galaza... o qo+galaza..."""
    m=RG.match(w);return (m[1],m[2]) if m else None
GRU={'todo':ZON,'Currier A':('f58','O-S','A-G'),'Currier B':('Bot2','Baln','N1','Q2','Rec'),'mano 1':('O-S','A-G'),'mano 2':('Bot2','Baln','N1'),'mano 3':('Q2','Rec','f58')}
CLS={'o+galaza':lambda w:bool(re.match('o['+G+']',w)),'y+galaza':lambda w:bool(re.match('y['+G+']',w)),'qo+galaza':lambda w:bool(re.match('qo['+G+']',w)),'galaza sola':lambda w:w[0] in G,'d,s,t+o':lambda w:bool(SO.match(w)),'o+otra':lambda w:w[0]=='o' and not(len(w)>1 and w[1] in G),'otras':None}
def clase(w):
    for n,f in CLS.items():
        if f is None or f(w):return n
KC=list(CLS);IK={k:i for i,k in enumerate(KC)}
margen=lambda t:t[2]==0
dibujo=lambda t:t[2]==1 and t[4]=='|'
interior_=lambda t:t[2]==1 and t[4]!='|'
def cubos(T,sitio):
    """(zona,hoja) -> [cuentas por clase en el sitio | en el interior]"""
    U=defaultdict(lambda:np.zeros((2,len(KC))))
    for t in T:
        k=0 if sitio(t) else 1 if interior_(t) else None
        if k is not None:U[t[0],t[1]][k,IK[clase(t[3])]]+=1
    return U
def cambio(U,zs,J=None):
    """puntos de cambio (sitio - interior) por clase; cada zona pesa por sus casos en el sitio"""
    a=np.zeros(len(KC));n=0
    for z in zs:
        s=sum((U[k]*(1 if J is None else J.get(k,0)) for k in U if k[0]==z),np.zeros((2,len(KC))))
        if s[0].sum() and s[1].sum():m=s[0].sum();a+=m*(s[0]/m-s[1]/s[1].sum());n+=m
    return 100*a/max(n,1),n
def balance(T,sitio,zs,rg,nb=600):
    U=cubos(T,sitio);K=defaultdict(list)
    for k in U:
        if k[0] in zs:K[k[0]].append(k)
    o,n=cambio(U,zs);B=[]
    for _ in range(nb):
        J=Counter(K[z][i] for z in K for i in rg.integers(0,len(K[z]),len(K[z])));B.append(cambio(U,zs,J)[0])
    return o,np.array(B),int(n)
def regla_bal(o,B):
    """¿lo que gana y- es lo que pierde o-?"""
    y,p=o[IK['y+galaza']],-o[IK['o+galaza']];by,bp=B[:,IK['y+galaza']],-B[:,IK['o+galaza']];q=lambda v:np.percentile(v,(5,95));S=by-bp;r=by/np.where(abs(bp)<1e-9,1e-9,bp)
    v='SIN GANANCIA DE y-' if q(by)[0]<=0 else 'y- SUBE SIN QUE BAJE o-' if q(bp)[0]<=0 else 'CUADRA' if q(S)[0]<=0<=q(S)[1] and 2/3<=y/p<=1.5 else 'CUADRA EN PARTE'
    return dict(y=y,o=p,icy=q(by),ico=q(bp),dif=y-p,icd=q(S),raz=y/p if p>0 else np.nan,icr=q(r),v=v)
# --- raices
FU={'O':'o','N':'y','Q':'qo','B':''}
def fuentes(tr):
    D_=defaultdict(list)
    for t in tr:
        if interior_(t):
            q=par_(t[3])
            if q:D_[q[0]].append((t[0],q[1]))
    return D_
def prueba_raiz(T,obs,rg,PT):
    """obs: [(zona,hoja,raiz)] de las palabras y+galaza en el sitio. log2 de O (raices de o-) frente a N (y- que ya habia), Q (qo-) y B (galaza sola), aprendidas en otras hojas y con muestras iguales"""
    out=[]
    for k in range(5):
        O_=[o for o in obs if PT[o[0],o[1]]==k]
        if not O_:continue
        F=fuentes([t for t in T if PT[t[0],t[1]]!=k]);n=min(len(F[v]) for v in FU.values());LM=Signos(Counter(r for L in F.values() for _,r in L));D={}
        for a,v in FU.items():S=igual_n(F[v],n,rg);D[a]=(cuenta(r for _,r in S),{z:cuenta(r for y,r in S if y==z) for z in ZON})
        for z,f,r in O_:p={a:math.log2(capas(r,(D[a][0],D[a][1][z]),LM.p(r))) for a in FU};out.append((z,f,r,p['O']-p['N'],p['O']-p['Q'],p['O']-p['B']))
    return out
class MundoR:
    """raices inventadas para las y+galaza del sitio, con las cuentas reales por zona: 'O' = raices de o-, 'N' = de y- ya existente, 'Q' = de qo-, 'B' = de galaza sola. La parte que ya habia en el interior es siempre N"""
    def __init__(s,T,sitio):
        s.S=defaultdict(list);s.n=Counter();n1,n0,i0=Counter(),Counter(),Counter()
        for t in T:
            q=par_(t[3])
            if interior_(t):
                n0[t[0]]+=1
                if q:s.S[t[0],q[0]].append((t[1],q[1]));s.S['*',q[0]].append((None,q[1]));i0[t[0]]+=q[0]=='y'
            elif sitio(t):n1[t[0]]+=1;s.n[t[0]]+=bool(q and q[0]=='y')
        s.la={z:max(0.,1-(i0[z]/n0[z])/(s.n[z]/n1[z])) for z in s.n if s.n[z]};s.h0={t[0]:t[1] for t in T}
    def crea(s,c,rg):
        o=[]
        for z in s.la:
            for _ in range(s.n[z]):
                v=FU[c] if rg.random()<s.la[z] else 'y';L=s.S[z,v] or s.S['*',v];f,r=L[rg.integers(len(L))];o.append((z,f or s.h0[z],r))
        return o
def suma_r(o,sel=lambda z:True):
    v=np.array([x[3:6] for x in o if sel(x[0])]);return v.mean(0) if len(v) else np.full(3,np.nan)
def indices_r(o,sims,rg,zs=ZON,nb=600):
    """por rival (N,Q,B): 0 = raices del rival, 1 = raices de o-. sims[c] = lista de listas de casos"""
    s=lambda z:z in zs;o=[x for x in o if s(x[0])];g=defaultdict(list);[g[x[0],x[1]].append(x[3:6]) for x in o];K=np.array([np.r_[np.sum(v,0),len(v)] for v in g.values()]);M={c:np.array([suma_r(d,s) for d in sims[c]]) for c in FU};R={}
    for j,c in enumerate('NQB'):
        f=lambda k,a,b:(k[j]/k[3]-b)/(a-b);a,b=M['O'][:,j],M[c][:,j];B=[f(K[rg.integers(0,len(K),len(K))].sum(0),a[rg.integers(0,len(a),len(a))].mean(),b[rg.integers(0,len(b),len(b))].mean()) for _ in range(nb)];R[c]=(f(K.sum(0),a.mean(),b.mean()),np.percentile(B,(5,95)),(a.mean()-b.mean())/math.sqrt((a.var()+b.var())/2))
    return R,len(o)
def observadas(T,sitio):return [(t[0],t[1],q[1]) for t in T if sitio(t) for q in [par_(t[3])] if q and q[0]=='y']
