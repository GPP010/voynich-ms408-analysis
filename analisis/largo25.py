"""Seccion 25: seis medidas de largo alcance. Un texto = lista de renglones dict(page,fold,sec,ini,ws) en el molde de paginas del Voynich.
Todo se calcula dentro de bloque (seccion y mano) y se suma por variedad; la referencia es siempre el reparto al azar de las mismas palabras dentro del bloque."""
from modelo24 import *
NIV=['renglon','parrafo','pagina','folio','pliego','lejos']
def aplana(L):
    """un bloque -> vectores por palabra: tipo, y grupos anidados renglon < parrafo < pagina < folio (dos caras) < pliego"""
    W=[];G=[];par=-1;pg=None
    for i,l in enumerate(L):
        if l['ini'] or l['page']!=pg:par+=1
        pg=l['page'];h=re.match(r'f\w*?\d+',pg)[0]
        for w in l['ws']:W.append(w if ok(w) else None);G.append((i,par,pg,h,l['fold']))
    cod=[];
    for k in range(5):
        d={};cod.append([d.setdefault(g[k],len(d)) for g in G])
    v={};t=np.array([v.setdefault(w,len(v)) if w else -1 for w in W]);return t,np.array(cod),list(v),W
def base_pares(g,u):
    """fraccion de parejas de sitios (de los usados u) en cada nivel exclusivo"""
    n=u.sum();T=n*(n-1)/2;c=[(lambda b:(b*(b-1)/2).sum())(np.bincount(x[u])) for x in g];q=np.diff([0]+c+[T]);return q/T
def nivel(g,i,j):
    """nivel mas fino que comparten los sitios i, j"""
    o=np.full(len(i),5)
    for k in range(4,-1,-1):o[g[k][i]==g[k][j]]=k
    return o
def vecinas(V):
    """parejas de tipos (4 signos o mas) que distan un cambio, una insercion o una supresion"""
    H=defaultdict(set);S=set()
    for a,w in enumerate(V):
        if len(w)<4:continue
        for i in range(len(w)):H[w[:i]+'_'+w[i+1:]].add(a)
        for i in range(len(w)+1):H[w[:i]+'_'+w[i:]].add(a)
    ix={w:a for a,w in enumerate(V)}
    for s in H.values():
        if len(s)>1:
            for a,b in itertools.combinations(sorted(s),2):S.add((a,b))
    return S
import itertools
def pares_iguales(t,cap,V=None,lmin=0):
    I=[];J=[];P=[];o=np.argsort(t,kind='stable');s=t[o];c=np.flatnonzero(np.r_[True,s[1:]!=s[:-1],True])
    for a,b in zip(c,c[1:]):
        n=b-a
        if s[a]<0 or n<2 or n>cap or(lmin and len(V[s[a]])<lmin):continue
        x=o[a:b];i,j=np.triu_indices(n,1);I.append(x[i]);J.append(x[j]);P.append(np.full(len(i),1/(n-1)))
    return tuple(np.concatenate(z) if z else np.array([],int) for z in(I,J,P))
def pares_vecinas(t,cap,V):
    n=np.bincount(t[t>=0],minlength=len(V));pos=defaultdict(list);[pos[x].append(i) for i,x in enumerate(t) if x>=0];I=[];J=[];P=[]
    for a,b in vecinas(V):
        if n[a]>cap or n[b]>cap:continue
        i=np.repeat(pos[a],n[b]);j=np.tile(pos[b],n[a]);I.append(i);J.append(j);P.append(np.full(len(i),2/(n[a]+n[b])))
    return tuple(np.concatenate(z) if z else np.array([],int) for z in(I,J,P))
CAP=.005
TR=[1,3,6,11,21,51,101,201,501,1001,2001]      # tramos de distancia, en palabras
def secuencias(t,W,g):
    """parejas y trios de palabras seguidas (mismo renglon) repetidos en el bloque: veces vistas y esperadas segun las palabras de cada pagina y el enlace entre ultimo y primer signo"""
    r,_,pg=g[0],g[1],g[2];ok2=(t[1:]>=0)&(t[:-1]>=0)&(r[1:]==r[:-1])&(t[1:]!=t[:-1]);i=np.flatnonzero(ok2);a=t[i];b=t[i+1];p=pg[i];nP=pg.max()+1;nV=t.max()+1
    A=Counter(zip(p,a));B=Counter(zip(p,b));N=np.bincount(p,minlength=nP);V={x:w for x,w in zip(t,W) if w};f=lambda x:V[x][-1];c=lambda x:V[x][0]
    O=Counter((f(x),c(y)) for x,y in zip(a,b));E=Counter();pa=defaultdict(Counter);pb=defaultdict(Counter)
    for (q,x),n in A.items():pa[q][x]=n
    for (q,x),n in B.items():pb[q][x]=n
    for q in pa:
        fa=Counter();cb=Counter()
        for x,n in pa[q].items():fa[f(x)]+=n
        for x,n in pb[q].items():cb[c(x)]+=n
        for x in fa:
            for y in cb:E[x,y]+=fa[x]*cb[y]/N[q]
    J={k:(O[k]+1)/(e+1) for k,e in E.items()}
    lam=Counter()
    wa=Counter(a);wb=Counter(b)
    for q in pa:
        xa=[(x,n) for x,n in pa[q].items() if wa[x]>1];xb=[(y,n) for y,n in pb[q].items() if wb[y]>1]
        for x,n in xa:
            jx=f(x)
            for y,m in xb:
                if x!=y:lam[x,y]+=n*m/N[q]*J[jx,c(y)]
    R=Counter(zip(a,b));o2=sum(n*(n-1)/2 for n in R.values());e2=sum(z*z/2 for z in lam.values())
    # trios: dado que la pareja (a,b) se repite, cuantas veces coincide tambien la tercera
    i3=np.flatnonzero(ok2[:-1]&ok2[1:]);T3=Counter(zip(t[i3],t[i3+1],t[i3+2]));o3=sum(n*(n-1)/2 for n in T3.values())
    sig=defaultdict(list);[sig[t[k],t[k+1]].append(k+2) for k in i3];PB={q:sum(pb[q].values()) for q in pb};e3=0.
    for K in sig.values():
        if len(K)<2:continue
        for k,m in itertools.combinations(K,2):
            y=t[k-1];q,s=pg[k],pg[m];jx=f(y);zq=sum(n*J[jx,c(x)] for x,n in pb[q].items());zs=zq if q==s else sum(n*J[jx,c(x)] for x,n in pb[s].items());D=pb[q] if len(pb[q])<len(pb[s]) else pb[s];e3+=sum(pb[q][x]*pb[s][x]*J[jx,c(x)]**2 for x in D if x in pb[q] and x in pb[s])/(zq*zs)
    return o2,e2,o3,e3
def claves(t,g,cap):
    """palabras propias de una pagina: 3 o mas veces en ella y al menos el 60 % de todas las del bloque"""
    pg=g[2];C=Counter(zip(t,pg));n=np.bincount(t[t>=0]);return sum(1 for (x,_),k in C.items() if x>=0 and k>=3 and k>=.6*n[x])
def curva(t):
    """tipos distintos segun se avanza"""
    s=t[t>=0];_,i=np.unique(s,return_index=True);z=np.zeros(len(s));z[i]=1;return z.cumsum()
def bloque25(L,seed=0,nb=60):
    t,g,V,W=aplana(L);u=t>=0;N=int(u.sum());cap=max(4,int(CAP*N));q=base_pares(g,u);o={'N':N,'q':q}
    for nom,(i,j,w) in(('ig',pares_iguales(t,cap)),('ig4',pares_iguales(t,cap,V,4)),('ve4',pares_vecinas(t,cap,V))):
        o[nom]=(np.bincount(nivel(g,i,j),weights=w,minlength=6),w.sum()*q) if len(i) else (np.zeros(6),np.zeros(6))
    i,j,w=pares_iguales(t,cap);d=np.abs(i-j);k=np.digitize(d,TR);ob=np.bincount(k,weights=w,minlength=len(TR)+1)
    x=np.arange(1,len(t));pr=(len(t)-x);m=np.bincount(np.digitize(x,TR),weights=pr,minlength=len(TR)+1);o['dist']=(ob,w.sum()*m/m.sum())
    o['seq']=secuencias(t,W,g);r=np.random.default_rng(seed);K=claves(t,g,cap);c=curva(t);ks=[];cs=[];lg=[];hu=np.flatnonzero(u)
    def huecos_(s):
        """media por palabra del logaritmo de la distancia entre apariciones seguidas; palabras de 4 a cap veces"""
        o_=np.argsort(s,kind='stable');v=s[o_];same=(v[1:]==v[:-1])&(v[1:]>=0);n=np.bincount(s[s>=0]);nn=n[v[1:]*(v[1:]>=0)];z=same&(nn>=4)&(nn<=cap);return float(np.sum(np.log(np.diff(o_)[z])/(nn[z]-1))/np.sum(1/(nn[z]-1))) if z.any() else float('nan'),float(np.sum(1/(nn[z]-1))) if z.any() else 0.
    a,pes=huecos_(t)
    for _ in range(nb):
        s=t.copy();s[hu]=r.permutation(t[hu]);ks.append(claves(s,g,cap));cs.append(curva(s));lg.append(huecos_(s)[0])
    M=np.mean(cs,0);o['cla']=(K,float(np.mean(ks)),len(set(g[2])));o['cur']=(float(np.sum(M-c)),float(np.sum(M)));o['hue']=(pes*(np.mean(lg)-a),pes);o['heaps']=float(np.polyfit(np.log(np.arange(100,N)+1),np.log(c[100:N]),1)[0]);o['tipos']=len(V);o['hapax']=float(np.mean(np.bincount(t[u])==1));return o
def por_bloque(L):
    G=defaultdict(list);[G[blk(l)].append(l) for l in L];return G
NOM=['1 agrupacion en la pagina','2a otro parrafo, misma pagina','2b otra cara o folio del pliego','3a parejas repetidas','3b trios repetidos','4a palabras clave por 100 pag.','4b freno del vocabulario %','5 distancia entre repeticiones','6 iguales frente a parecidas']
def resume(B):
    """B: lista de salidas de bloque25 -> las medidas, sumando bloques"""
    S=lambda k,z:np.sum([b[k][z] for b in B],0);R=lambda k,n:(lambda o,e:o[n].sum()/e[n].sum() if e[n].sum() else float('nan'))(S(k,0),S(k,1));lj=[5]
    l2=lambda k,n:math.log2(max(R(k,n),1e-3)/R(k,lj));m={};m[NOM[0]]=l2('ig',[1,2]);m[NOM[1]]=l2('ig',[2]);m[NOM[2]]=l2('ig',[3,4]);s=[sum(b['seq'][k] for b in B) for k in range(4)];m[NOM[3]]=math.log2((s[0]+1)/(s[1]+1));m[NOM[4]]=math.log2((s[2]+1)/(s[3]+1))
    k=[sum(b['cla'][i] for b in B) for i in range(3)];m[NOM[5]]=100*(k[0]-k[1])/k[2];c=[sum(b['cur'][i] for b in B) for i in(0,1)];m[NOM[6]]=100*c[0]/c[1];h=[sum(b['hue'][i] for b in B) for i in(0,1)];m[NOM[7]]=h[0]/h[1]
    m[NOM[8]]=l2('ig4',[1,2])-l2('ve4',[1,2]);m['_ig4']=l2('ig4',[1,2]);m['_ve4']=l2('ve4',[1,2]);m['_perfil']=[l2('ig',[z]) for z in range(5)];m['_dist']=(S('dist',0)/np.maximum(S('dist',1),1e-9)).tolist();m['_heaps']=[b['heaps'] for b in B];m['_tipos']=[b['tipos'] for b in B];m['_hapax']=[b['hapax'] for b in B];m['_seq']=s;m['_cla']=k;return m
def mide25(L,seed=0,nb=60):return resume([bloque25(x,seed,nb) for _,x in sorted(por_bloque(L).items())])
