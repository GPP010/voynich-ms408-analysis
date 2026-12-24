"""Seccion 18: ¿que ocupa el lugar de -edy? Palabra = raiz + terminacion; se compara a igual raiz e igual posicion en el renglon.
theta_e = parte del hueco de -edy que ocupa la terminacion e; gamma = 1 si las palabras en -edy desaparecen con su raiz, 0 si la raiz sigue ahi con otra terminacion."""
from escala17 import *
RX=re.compile(r'(e*o?dy|e*y|e*o[lrsm]?|e*[ao]i*[nrlm]|e*a[lrmy]?|e*[slrnmgd])?$')
GR=['edy','ey','eey','y','dy','ody','ol','eol','or','al','ar','ain','m','o','s','otro']
IG={g:i for i,g in enumerate(GR)};NG=len(GR)
def familia(t):
    e=len(t)-len(t.lstrip('e'));r=t[e:]
    if r=='dy':return 'edy' if e else 'dy'
    if r=='ody':return 'ody'
    if r=='y':return ['y','ey','eey'][min(e,2)]
    if r=='ol':return 'eol' if e else 'ol'
    if r=='or':return 'or'
    if r=='al':return 'al'
    if r=='ar':return 'ar'
    if r[-1:]=='m':return 'm'
    if re.fullmatch('[ao]i+n',r) or r=='an':return 'ain'
    if r=='o':return 'o'
    if r in('s','os'):return 's'
    return 'otro'
def parte(w):
    m=RX.search(w);s=w[:m.start()];return s,m[0]
_c={}
def rt(w):
    if w not in _c:s,t=parte(w);_c[w]=(s,IG[familia(t)])
    return _c[w]
def pals(L):
    """[(renglon, raiz, familia, posicion 0 primera/1 interior/2 ultima, palabra)]"""
    o=[]
    for j,l in enumerate(L):
        n=len(l['ws'])
        for k,w in enumerate(l['ws']):
            if ok(w):s,g=rt(w);o.append((j,s,g,0 if k==0 else 2 if k==n-1 else 1,w))
    return o
cl=lambda s:s[-1:]
class Ref:
    """perfil de terminaciones por raiz y posicion en las hojas de referencia, encogido: global -> clase (ultimo signo de la raiz) -> raiz -> raiz x posicion"""
    def __init__(s,P,k1=20,k2=6,k3=12,m0=8):
        C=defaultdict(lambda:np.zeros(NG));T=np.full(NG,.5);S=Counter()
        for _,r,g,p,_ in P:C[('c',cl(r))][g]+=1;C[('r',r)][g]+=1;C[('p',r,p)][g]+=1;T[g]+=1;S[r]+=1
        s.C,s.T,s.k=C,T/T.sum(),(k1,k2,k3);s.S={r for r in S if S[r]>=m0};s.f=Counter();s.q={};s.c={}
        for r,n in S.items():s.f[r if r in s.S else '*']+=n
        a=np.zeros(NG)
        for r in S:
            if r not in s.S:a+=C[('r',r)]
        for r in s.S:s.q[r]=(C[('r',r)][0]+s.p(r)[0]*2)/(S[r]+2)
        s.q['*']=(a[0]+.5)/(a.sum()+2)
        s.K=list(s.f);s.lf=np.log(np.array([s.f[r] for r in s.K])/sum(s.f.values()));s.qv=np.array([min(s.q[r],.95) for r in s.K]);s.ik={r:i for i,r in enumerate(s.K)}
    def p(s,r,pos=None):
        k=(r,pos)
        if k in s.c:return s.c[k]
        a,b,c=s.k;x=s.C.get(('c',cl(r)),0*s.T);v=(x+a*s.T)/(x.sum()+a);x=s.C.get(('r',r),0*s.T);v=(x+b*v)/(x.sum()+b)
        if pos is not None:x=s.C.get(('p',r,pos),0*s.T);v=(x+c*v)/(x.sum()+c)
        s.c[k]=v;return v
def theta(P,R,lam=1.,it=150):
    """EM. Devuelve theta (indice 0 = reparto proporcional: nadie en particular ocupa el hueco) y el hueco medio"""
    A=Counter((r,p,g) for _,r,g,p,_ in P if g);k=list(A);n=np.array([A[x] for x in k],float);B=np.array([R.p(r,p) for r,p,_ in k]);g=np.array([x[2] for x in k]);q=B[:,0]*lam;b=B[np.arange(len(k)),g];pr=b/(1-B[:,0]);base=pr*(1-q);th=np.full(NG,1/NG)
    nz=1-B[:,0]*(1-lam);
    for _ in range(it):
        x0=q*th[0]*pr;x1=q*th[g];z=b+x0+x1;a0=(n*x0/z).sum();a=np.bincount(g,n*x1/z,NG);a[0]=a0;th=(a+.02)/(a+.02).sum()
    return th,(n*q).sum()/n.sum(),-(n*np.log((b+q*th[0]*pr+q*th[g])/nz)).sum()/n.sum()
GA=np.linspace(-2,4,121)
def gama(P,R,lam=1.):
    """verosimilitud multinomial de las raices de las palabras que no acaban en -edy (si lam=1) o de todas"""
    n=np.zeros(len(R.K))
    for _,r,g,_,_ in P:
        if g or lam<1:n[R.ik[r if r in R.S else '*']]+=1
    X=R.lf[None]+GA[:,None]*np.log(1-lam*R.qv)[None];X=X-np.log(np.exp(X).sum(1))[:,None];L=X@n;i=L.argmax();return GA[i],-L[i]/n.sum()
def quita(P,como,rg,R=None):
    """imita f58 con una hoja de B: que se hace con cada -edy"""
    o=[]
    for j,s,g,p,w in P:
        if g:o.append((j,s,g,p,w));continue
        if como=='borra':continue
        if como=='sin d':g2=IG['ey'] if not re.search('eedy$',w) else IG['eey']
        elif como=='sin e':g2=IG['dy']
        elif como=='difusa':
            v=R.p(s,p).copy();v[0]=0;g2=rg.choice(NG,p=v/v.sum())
        else:g2=IG[como]
        o.append((j,s,g2,p,w))
    return o
def medida(P,R,lam=1.):
    th,h,d1=theta(P,R,lam);ga,d2=gama(P,R,lam);return dict(th=th,h=h,ga=ga,D=d1+d2)
def nombre():
    U=unidades();return {'f58':[u for u in U if u['blo']=='A:mano3'],'M3B':[u for u in U if u['blo'] in('B:Bot3','B:Rec3')],'Q2':[u for u in U if u['blo']=='B:Bot3'],'Rec':[u for u in U if u['blo']=='B:Rec3'],'A-G':[u for u in U if u['blo']=='A:A-G'],'O-S':[u for u in U if u['blo']=='A:O-S'],'Bot2':[u for u in U if u['blo']=='B:Bot2'],'Baln':[u for u in U if u['blo']=='B:Baln2']}
junta=lambda us:[l for u in us for l in u['L']]
