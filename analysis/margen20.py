"""Seccion 20, parte 1: ¿d-, y-, s-, t- ante ch-, sh-, a- al empezar renglon son un signo añadido a una palabra corriente, o palabras distintas?"""
from marca19 import *
SG='dyst';HU='CSa';RXD=re.compile('([dyst])([CSa].*)$');OTR=re.compile('([^dyst])([CSa].*)$');SG_={x:i for i,x in enumerate(SG)}
def hoja_(z,l):return l['page'] if z=='f58' else l['fol'] if z in('N1','Q2') else l['hoja']       # N1, Q2 y f58 son una sola hoja doble: se separan folios o caras
def tipo(w):
    """('h',clase,resto) palabra corriente; ('x',signo,clase,resto) con signo delante; None"""
    if w[0] in HU:return 'h',None,w[0],w
    m=RXD.match(w)
    return ('x',m[1],m[2][0],m[2]) if m else None
def tabla20(Z=None):
    """una fila por palabra: zona, hoja, sitio (0 comienzo, 1 interior, 2 cierre, 3 primera de parrafo), palabra, signo de espacio anterior, renglon"""
    o=[]
    for z,L in (Z or zonas()).items():
        for j,l in enumerate(L):
            n=len(l['ws'])
            for k,w in enumerate(l['ws']):
                if ok(w):o.append((z,hoja_(z,l),(3 if l['ini'] else 0) if k==0 else 2 if k==n-1 else 1,w,l['sep'][k] if k else '^',(z,j)))
    return o
def partes20(T,K=5,seed=20):
    o={};r=__import__('random').Random(seed)
    for z in ZON:
        f=sorted({t[1] for t in T if t[0]==z});r.shuffle(f)
        for i,x in enumerate(f):o[z,x]=i%K
    return o
class Signos:
    """modelo de signos (orden 2) para palabras que no se han visto"""
    def __init__(s,C):
        s.a=defaultdict(Counter);s.b=defaultdict(Counter);s.V=len(set(''.join(C)))+1;s.m={}
        for w,n in C.items():
            x='^^'+w+'$'
            for i in range(2,len(x)):s.a[x[i-2:i]][x[i]]+=n;s.b[x[i-1]][x[i]]+=n
    def p(s,w):
        if w not in s.m:
            x='^^'+w+'$';g=1.
            for i in range(2,len(x)):B=s.b[x[i-1]];A=s.a[x[i-2:i]];q=(B[x[i]]+1/s.V)/(sum(B.values())+1);g*=(A[x[i]]+2*q)/(sum(A.values())+2)
            s.m[w]=g
        return s.m[w]
K1=10.
def capas(h,Cs,base):
    """probabilidad del resto h con recuentos encadenados, del mas general al mas particular"""
    p=base
    for C in Cs:n=C['#'];p=(C[h]+K1*p)/(n+K1)
    return p
def cuenta(it):
    C=Counter(it);C['#']=sum(C.values());return C
def igual_n(L,n,rg):return [L[i] for i in rg.permutation(len(L))[:n]] if len(L)>n else L
def tasas(T):
    """por zona: tasas al comienzo y en el interior de (signo,clase) y de (clase)"""
    F=defaultdict(Counter);I=defaultdict(Counter);nf,ni=Counter(),Counter()
    for z,_,s,w,sp,_ in T:
        if s not in(0,1) or sp=='|':continue
        (nf if s==0 else ni)[z]+=1;q=tipo(w)
        if q:(F if s==0 else I)[z][q[1],q[2]]+=1
    return F,I,nf,ni
def prueba_resto(T,obs=None,rg=None,PT=None):
    """obs: [(zona,hoja,signo,clase,resto)] palabras con signo al comienzo. Para cada una, verosimilitud del resto dado signo y clase, con todo lo demas aprendido en otras hojas:
    N = palabras que ya llevan el signo en el interior; P = palabras corrientes del interior (las tres muestras, del mismo tamaño); O = restos que quedan al quitar otro signo cualquiera (o-, k-, l-, q-...).
    Devuelve (zona,hoja,signo,clase,resto,log2 P/N,log2 P/O)"""
    rg=rg or np.random.default_rng(0);PT=PT or partes20(T)
    if obs is None:obs=[(z,f,q[1],q[2],q[3]) for z,f,s,w,sp,_ in T if s==0 for q in [tipo(w)] if q and q[0]=='x']
    out=[]
    for k in range(5):
        O_=[o for o in obs if PT[o[0],o[1]]==k]
        if not O_:continue
        tr=[t for t in T if PT[t[0],t[1]]!=k];I=[t for t in tr if t[2]==1 and t[4]!='|'];F_,I_,nf,ni=tasas(tr);N=defaultdict(list);P=defaultdict(list);Q=defaultdict(list)
        for z,_,_,w,_,_ in I:
            q=tipo(w)
            if q and q[0]=='h':P[q[2]].append((z,w))
            elif q:N[q[1],q[2]].append((z,q[3]))
            else:
                m=OTR.match(w)
                if m:Q[m[2][0]].append((z,m[2]))
        G=Signos(Counter(w[1] for L in P.values() for w in L)+Counter(w[1] for L in Q.values() for w in L)+Counter(w[1] for L in N.values() for w in L));base=lambda c,h,n={}:G.p(h)/G.p0[c]
        G.p0={c:sum((G.b['^'][c]+0.,)) /sum(G.b['^'].values()) for c in HU};D={}
        for x in SG:
            for c in HU:
                n=min(len(P[c]),len(Q[c]),sum(len(N[y,c]) for y in SG))
                for nom,S,S0 in(('N',N[x,c],sum((N[y,c] for y in SG),[])),('P',igual_n(P[c],n,rg),[]),('O',igual_n(Q[c],n,rg),[])):
                    D[nom,x,c]=(cuenta(h for _,h in S0),cuenta(h for _,h in S),{z:cuenta(h for y,h in S if y==z) for z in ZON})
        for z,f,x,c,h in O_:
            b=base(c,h);n_,p_,o_=[capas(h,(D[n,x,c][0],D[n,x,c][1],D[n,x,c][2][z]),b) for n in 'NPO'];out.append((z,f,x,c,h,math.log2(p_/n_),math.log2(p_/o_)))
    return out
CASOS={'a':'signo añadido a palabras corrientes','b':'palabras que ya llevaban el signo','c':'restos de otros signos','d':'mitad y mitad'}
class Mundo:
    """textos inventados con los recuentos reales de signo y clase al comienzo; lo que cambia es de donde sale el resto de la palabra. La parte que ya llevaria el signo segun el interior es siempre nativa"""
    def __init__(s,T,PT):
        s.T,s.PT=T,PT;s.F,s.I,s.nf,s.ni=tasas(T);s.H=defaultdict(list);s.X=defaultdict(list);s.Q=defaultdict(list);s.f0={z:sorted({t[1] for t in T if t[0]==z})[0] for z in ZON}
        for z,f,q,w,sp,_ in T:
            if q!=1 or sp=='|':continue
            t=tipo(w);m=OTR.match(w)
            if t and t[0]=='h':s.H[z,t[2]].append((f,w))
            elif t:s.X[z,t[1],t[2]].append((f,t[3]));s.X['*',t[1],t[2]].append((z,f,t[3]))
            elif m:s.Q[z,m[2][0]].append((f,m[2]))
    def crea(s,caso,rg):
        ob=[];ot={z:[[] for _ in range(5)] for z in ZON}
        for z in ZON:
            for x in SG:
                for c in HU:
                    n=s.F[z][x,c];la=max(0,1-s.I[z][x,c]/s.ni[z]/(n/s.nf[z])) if n else 0
                    for _ in range(n):
                        tip='b' if rg.random()>la else 'ab'[rg.integers(2)] if caso=='d' else caso;S=s.X[z,x,c] if tip=='b' else s.H[z,c] if tip=='a' else s.Q[z,c]
                        if not S and tip=='b':S=[(f if y==z else s.f0[z],h) for y,f,h in s.X['*',x,c]]
                        if not S:continue
                        f,h=S[rg.integers(len(S))];ob.append((z,f,x,c,h));ot[z][s.PT[z,f]].append(('x',x,c,h))
            for c in HU:
                for _ in range(s.F[z][None,c]):f,h=s.H[z,c][rg.integers(len(s.H[z,c]))];ot[z][s.PT[z,f]].append(('h',None,c,h))
        return ob,ot
def suma(o):
    """{(zona,signo): (n, suma log2 P/N, suma log2 P/O)}"""
    d=defaultdict(lambda:np.zeros(3))
    for z,_,x,_,_,a,b in o:d[z,x]+=[1,a,b]
    return dict(d)
def media_(d,sel=lambda k:True):v=sum((x for k,x in d.items() if sel(k)),np.zeros(3));return v[1:]/max(v[0],1),v[0]
def indices(o,sims,rg,sel=lambda k:True,nb=1000):
    """kW: 0 = como si solo subieran palabras que ya llevaban el signo, 1 = como si se añadiera a palabras corrientes. kO: igual, con 0 = restos de otros signos. IC 90 % con remuestreo de hojas y de textos inventados"""
    o=[x for x in o if sel((x[0],x[2]))]
    if len(o)<15:return None
    M={c:np.array([media_(d,sel)[0] for d in sims[c]]) for c in 'abc'};g=defaultdict(list);[g[x[0],x[1]].append((1,x[5],x[6])) for x in o];K=np.array([np.sum(v,0) for v in g.values()]);f=lambda v,A,B,C:((v[1]/v[0]-B[0])/(A[0]-B[0]),(v[2]/v[0]-C[1])/(A[1]-C[1]));m={c:M[c].mean(0) for c in M};k=f(K.sum(0),m['a'],m['b'],m['c'])
    R=np.array([f(K[rg.integers(0,len(K),len(K))].sum(0),*(M[c][rg.integers(0,len(M[c]),len(M[c]))].mean(0) for c in 'abc')) for _ in range(nb)]);return dict(n=len(o),W=k[0],O=k[1],icW=np.percentile(R[:,0],(5,95)),icO=np.percentile(R[:,1],(5,95)),sep=(m['a'][0]-m['b'][0])/np.sqrt((M['a'].var(0)[0]+M['b'].var(0)[0])/2))
def af(a,b):
    A,B=Counter(a),Counter(b);n,m=len(a),len(b);return sum(math.sqrt(A[k]*B[k]/n/m) for k in A if k in B) if n and m else np.nan
def parecido(T,rg,nb=60,PT=None,quien='familia',otra=None):
    """afinidad entre los restos al comienzo y en el interior de hojas distintas, dividida por la de una muestra igual de grande del interior (techo). quien: 'familia' = con o sin signo; 'signo' = solo las que lo llevan"""
    PT=PT or partes20(T);num=defaultdict(float);den=defaultdict(float);tot={}
    for z in ZON:
        a=b=0.
        for k in range(5):
            f=lambda S:[q for q in map(tipo,S) if q];st=f([t[3] for t in T if t[0]==z and t[2]==0 and PT[z,t[1]]==k]) if otra is None else otra[z][k];ii=f([t[3] for t in T if t[0]==z and t[2]==1 and t[4]!='|' and PT[z,t[1]]==k]);io=f([t[3] for t in T if t[0]==z and t[2]==1 and t[4]!='|' and PT[z,t[1]]!=k])
            if quien=='signo':st=[q for q in st if q[0]=='x'];ii=[q for q in ii if q[0]=='h'];io=[q for q in io if q[0]=='h']
            s=[q[3] for q in st];i1=[q[3] for q in ii];i0=[q[3] for q in io]
            if len(s)<4 or len(i1)<4:continue
            n=min(len(s),len(i1));w=n;a+=w*np.mean([af(igual_n(s,n,rg),i0) for _ in range(nb if len(s)>n else 1)]);b+=w*np.mean([af(igual_n(i1,n,rg),i0) for _ in range(nb)])
        num[z],den[z]=a,b;tot[z]=a/b if b else np.nan
    return sum(num.values())/sum(den.values()),tot
def dictamen20(r,par):
    """criterio sellado"""
    if r['W']>=.75 and r['icW'][0]>.5 and r['O']>=.75 and r['icO'][0]>.5 and par>=.92:return 'PREFIJO'
    if r['W']<=.25 and r['icW'][1]<.5:return 'PALABRAS DISTINTAS'
    if r['W']>=.75 and r['icW'][0]>.5 and r['O']<=.25 and r['icO'][1]<.5:return 'SIGNO ANTE UN RESTO CUALQUIERA'
    return 'SIN DECIDIR'
def tasa_sitio(T,f,donde,zs=ZON):
    """{zona:(si,n)} de las palabras que cumplen f en los casos que cumplen donde"""
    o={}
    for z in zs:S=[f(t[3]) for t in T if t[0]==z and donde(t)];o[z]=(sum(S),len(S))
    return o
# --- que decide el signo
def casos_signo(Z=None):
    """una fila por comienzo de renglon con signo: zona, hoja, pagina, y los posibles motivos"""
    o=[]
    for z,L in (Z or zonas()).items():
        an=None
        for l in L:
            w=l['ws'][0];q=tipo(w) if ok(w) else None
            if q and q[0]=='x':
                a=an if an and an['page']==l['page'] else None;f=a['ws'][-1][-1] if a and ok(a['ws'][-1]) else '-';i=a['ws'][0][0] if a and ok(a['ws'][0]) else '-'
                o.append(dict(z=z,h=hoja_(z,l),p=l['page'],x=q[1],clase=q[2],raiz=q[3],zona=z,parrafo='primera' if l['ini'] else 'ultima' if l['fin'] else 'media',final_previo=f,signo_previo=i,resto=q[3][1:3] or '$',largo=str(min(len(q[3]),7)),sigue=l['ws'][1][0] if ok(l['ws'][1]) else '-'))
            an=l
    return o
def logit(X,Y,lam=2.,it=80):
    """multinomial con encogimiento; X: listas de indices de rasgos; paso de Newton diagonal acelerado"""
    n,m=len(X),X.max()+1;W=np.zeros((m,Y.shape[1]));b=np.log(Y.mean(0)+1e-3);cn=np.bincount(X.ravel(),minlength=m)[:,None];Zt=W.copy();t=1.
    for _ in range(it):
        E=b+Zt[X].sum(1);E-=E.max(1)[:,None];P=np.exp(E);P/=P.sum(1)[:,None];G=np.zeros_like(W);np.add.at(G,X,(Y-P)[:,None,:]);N=Zt+(G-lam*Zt)/(cn*X.shape[1]*.5+lam);u=(1+math.sqrt(1+4*t*t))/2;Zt=N+(t-1)/u*(N-W);W=N;t=u
    return W,b
def explica(C,rasgos_,K=5,seed=0,grupo='h',nmin=3):
    """perdida (bits) por caso en hojas no vistas, con los rasgos dados y con solo las proporciones generales"""
    r=np.random.default_rng(seed);H=sorted({(c['z'],c[grupo]) for c in C});q=r.permutation(len(H));pt={H[i]:j%K for j,i in enumerate(q)};k_=np.array([pt[c['z'],c[grupo]] for c in C]);Y=np.eye(4)[[SG_[c['x']] for c in C]];o=np.zeros((len(C),2))
    for k in range(K):
        tr,te=np.where(k_!=k)[0],np.where(k_==k)[0]
        if not len(te):continue
        D={};n=Counter((f,C[i][f]) for i in tr for f in rasgos_);ix=lambda c,f:D.setdefault((f,c[f]) if n[f,c[f]]>=nmin else (f,'*'),len(D));A=np.array([[ix(C[i],f) for f in rasgos_] for i in tr]).reshape(len(tr),-1);p0=Y[tr].mean(0);o[te,1]=-np.log2((Y[te]*p0).sum(1))
        if not rasgos_:o[te,0]=o[te,1];continue
        W,b=logit(A,Y[tr],1.+len(rasgos_));m=len(W);B=np.array([[D.get((f,C[i][f]) if n[f,C[i][f]]>=nmin else (f,'*'),-1) for f in rasgos_] for i in te]);W=np.vstack([W,np.zeros(4)]);E=b+W[np.where(B<0,m,B)].sum(1);E-=E.max(1)[:,None];P=np.exp(E);P/=P.sum(1)[:,None];o[te,0]=-np.log2((Y[te]*P).sum(1))
    return o
def parte_explicada(C,o,rg,nb=500):
    g=defaultdict(list);[g[c['z'],c['h']].append(i) for i,c in enumerate(C)];S=np.array([o[v].sum(0) for v in g.values()]);f=lambda s:100*(1-s[0]/s[1]);R=[f(S[rg.integers(0,len(S),len(S))].sum(0)) for _ in range(nb)];return f(S.sum(0)),np.percentile(R,(5,95))
# --- despues de un dibujo
def indice_corte(T,f,extremo,junto,rg,nb=500,zs=('Bot2','Baln','Q2','O-S','A-G')):
    """0 = junto al dibujo todo es como en el interior; 1 = como en el margen. extremo(t), junto(t): que filas son del margen y del dibujo. Zonas ponderadas por los casos junto al dibujo"""
    U=defaultdict(lambda:np.zeros((3,2)))
    for t in T:
        if t[0] not in zs:continue
        k=0 if extremo(t) else 1 if junto(t) else 2 if t[2]==1 else None
        if k is not None:U[t[0],t[1]][k]+=[f(t[3]),1]
    K={z:[k for k in U if k[0]==z] for z in zs}
    def g(J):
        a=b=0.;R=np.zeros(3)
        for z in zs:
            s=sum((U[k] for k in J[z]),np.zeros((3,2)));w=s[1,1]
            if not w or not s[0,1]:continue
            r=s[:,0]/np.maximum(s[:,1],1);a+=w*(r[1]-r[2]);b+=w*(r[0]-r[2]);R+=w*r
        n=sum(sum(U[k][1,1] for k in J[z]) for z in zs);return a/b,100*R/n,n
    o=g(K);B=[g({z:[K[z][i] for i in rg.integers(0,len(K[z]),len(K[z]))] for z in zs})[0] for _ in range(nb)];return o,np.percentile(B,(5,95))
