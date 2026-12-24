"""Seccion 17: ¿una sola escala de Currier A a B? Unidad = hoja x mano x variedad. Mitad X de los renglones: piezas; mitad Y: habitos."""
from habitos16 import *
_l=None
def lineas17():
    """renglones de parrafo con la transcripcion cruda. sep[i] = signo delante de la palabra i: '.', ',' o '|' (dibujo)"""
    global _l
    if _l is not None:return _l
    _,meta=load();o=[];qb={}
    tx=open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1').read().split('\n')
    for l in tx:
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',l)
        if m:qb[m[1]]=re.search(r'\$B=(\w+)',m[2])
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[4]!='P' or not re.match(r'f\d',m[1]):continue
        pg,ln,_,_,_,t=m.groups();v=meta[pg]
        if v.get('I') not in list('HPBSTCAZ') or v.get('L','-') not in 'AB':continue
        ini='<%>' in t;t=re.sub(r'<->|<~>','|',t);t=re.sub(r'<[^>]*>','',t)
        while re.search(r'\[[^\[\]]*\]',t):t=re.sub(r'\[([^\[\]:]*)(:[^\[\]]*)?\]',r'\1',t)
        t=t.strip();P=re.split(r'([.,|]+)',t);ws=[];sp=[];s='^'
        for i,x in enumerate(P):
            x=x.strip()
            if i%2:s='|' if '|' in x else ',' if ',' in x else '.'
            elif x:ws.append(x);sp.append(s)
        f=re.match(r'f\d+',pg)[0];b=qb[pg]
        o.append(dict(page=pg,fol=f,cua=v['Q'],hoja=v['Q']+(b[1] if b else '?'),sec=v['I']+v.get('H','?'),lang=v['L'],ini=ini,raw=ws,ws=[limpia(w) for w in ws],sep=sp))
    for l in o:l['mano']=l['sec'][1];l['u']=(l['hoja'],l['mano'],l['lang'])
    _l=o;return o
MINP=140
def bloque(l):
    """bloques de comparacion"""
    v,s,m,c=l['lang'],l['sec'][0],l['mano'],l['cua']
    if v=='A':return 'A:A-G' if m=='1' and c in 'ABCDEFG' else 'A:O-S' if m=='1' and c in 'OQS' else 'A:mano'+m
    return 'B:'+{'H':'Bot','B':'Baln','S':'Rec'}.get(s,'Texto')+m
def unidades():
    """[{u,blo,cua,mano,lang,fol,L=[renglones]}] con >=140 palabras; bloque = el de la mayoria de sus palabras"""
    g=defaultdict(list);[g[l['u']].append(l) for l in lineas17()];o=[]
    for u,L in g.items():
        n=sum(ok(w) for l in L for w in l['ws'])
        if n<MINP:continue
        c=Counter();[c.update({bloque(l):len(l['ws'])}) for l in L];o.append(dict(u=u,blo=c.most_common(1)[0][0],cua=u[0][0],mano=u[1],lang=u[2],fol=sorted({l['fol'] for l in L},key=lambda f:orden()[f]),L=L,n=n,mez={k:v for k,v in c.items()}))
    return sorted(o,key=lambda x:(x['lang'],orden()[x['fol'][0]]))
HB=('d_inicial','m_cierre','edy','ol')
class Dat:
    """todo lo necesario por renglon; sin_ = funcion que decide si una palabra entra en el eje"""
    def __init__(s,entra=lambda w:True,NP=100,semilla=17,fmin=.004,corte=tercios):
        s.U=U=unidades();s.nu=len(U);s.b=np.array([u['blo'] for u in U]);L=[(i,l) for i,u in enumerate(U) for l in u['L']];s.lu=np.array([i for i,_ in L]);nl=len(L);R=raices()
        T=[];C={h:[] for h in HB}
        for j,(i,l) in enumerate(L):
            ws,sp,n=l['ws'],l['sep'],len(l['ws'])
            for k,w in enumerate(ws):
                if not ok(w):continue
                if 0<k<n-1:
                    v=w[1:] if w[0]=='d' and len(w)>1 else w
                    if entra(v):T+=[(j,(c,p)) for c,p in enumerate(corte(v))]
                    C['edy'].append((j,0.,w.endswith('edy')));C['ol'].append((j,0.,w.endswith('ol')))
                if k and ok(ws[k-1]) and sp[k]=='.' and (k+1==n or sp[k+1]!=','):
                    r=w[1:] if w[0]=='d' and w[1:] in R else w if w in R else None
                    if r:C['d_inicial'].append((j,(ws[k-1][-1],r),w[0]=='d' and w[1:]==r))
            if n>=3 and ok(ws[-1]):C['m_cierre'].append((j,0.,ws[-1][-1]=='m'))
        # vectores de piezas por renglon, escala chi2 con frecuencias medias por hoja
        q=defaultdict(lambda:np.zeros(s.nu));tot=np.zeros(s.nu)
        for j,k in T:q[k][s.lu[j]]+=1
        for j,k in T:tot[s.lu[j]]+=k[0]==0
        pm={k:(v/tot).mean() for k,v in q.items()};K=[k for k,p in pm.items() if p>=fmin];s.K=K+[(c,'*') for c in range(3)];ix_={k:i for i,k in enumerate(s.K)};X=np.zeros((nl,len(s.K)))
        for j,k in T:X[j,ix_.get(k,ix_[(k[0],'*')])]+=1
        s.X=X;s.nw=X[:,[i for i,k in enumerate(s.K) if k[0]==0]].sum(1);pb=np.array([X[s.lu==i].sum(0)/tot[i] for i in range(s.nu)]).mean(0);s.sc=1/np.sqrt(np.maximum(pb,1e-6));s.nl=nl
        s.part=np.zeros((NP,nl),int);rg=np.random.default_rng(semilla)   # 0,1 = X1,X2 (eje); 2 = Y (habitos)
        for t in range(NP):
            for i in range(s.nu):
                k=rg.permutation(np.flatnonzero(s.lu==i));h=len(k)//2;s.part[t,k[:h]]=np.arange(h)%2;s.part[t,k[h:]]=2
        s.C={}
        for h in HB:
            j=np.array([c[0] for c in C[h]]);y=np.array([c[2] for c in C[h]],float)
            lo=s.cov(j,[c[1] for c in C[h]],y) if h=='d_inicial' else np.full(len(j),math.log(y.mean()/(1-y.mean())));s.C[h]=(j,lo,y)
    def cov(s,j,k,y):
        """d-: efecto comun del final anterior y de la raiz, con un nivel libre por hoja (el nivel no se usa)"""
        ix_={};col=[]
        for a,r in k:col.append((ix_.setdefault(('a',a),len(ix_)),ix_.setdefault(('r',r),len(ix_))))
        m=len(ix_);X=np.zeros((len(y),m+s.nu));n=np.arange(len(y));c=np.array(col);X[n,c[:,0]]=1;X[n,c[:,1]]=1;X[n,m+s.lu[j]]=1;R=np.diag(np.r_[np.full(m,.5),np.full(s.nu,.05)]);b=np.zeros(m+s.nu)
        for _ in range(25):p=1/(1+np.exp(-X@b));b+=np.clip(np.linalg.solve((X*(p*(1-p))[:,None]).T@X+R,X.T@(y-p)-R@b),-2,2)
        return X[:,:m]@b[:m]+np.mean(b[m:])
    def perfil(s,t,cual):
        """perfil de piezas por hoja con los renglones de la particion t en 'cual'"""
        k=np.isin(s.part[t],cual);P=np.zeros((s.nu,s.X.shape[1]));np.add.at(P,s.lu[k],s.X[k]);return P/np.bincount(s.lu[k],s.nw[k],s.nu)[:,None]*s.sc
    def eje(s,t,pA=None,pB=None):
        """posicion de cada hoja: 0 = Botanica A-G, 1 = media de B; la propia hoja nunca define los polos. Devuelve lambda y su varianza de ruido"""
        A=s.b=='A:A-G' if pA is None else pA;B=np.char.startswith(s.b,'B:') if pB is None else pB;X=s.perfil(t,(0,1));X1,X2=s.perfil(t,(0,)),s.perfil(t,(1,));sA,sB=X[A].sum(0),X[B].sum(0);o=np.zeros((3,s.nu))
        for i in range(s.nu):
            a=(sA-X[i]*A[i])/(A.sum()-A[i]);b=(sB-X[i]*B[i])/(B.sum()-B[i]);u=b-a;u=u/(u@u);o[:,i]=[(x[i]-a)@u for x in(X,X1,X2)]
        return o[0],(o[1]-o[2])**2/4
    def delta(s,h,y=None,cual=(2,),pr=.25):
        """nivel de cada hoja en log-razon, por particion: matrices (particion x hoja) de delta e informacion"""
        j,lo,y0=s.C[h];y=y0 if y is None else y;NP=len(s.part);D_=np.zeros((NP,s.nu));V=np.zeros((NP,s.nu))
        for t in range(NP):
            k=np.isin(s.part[t][j],cual);u=s.lu[j[k]];l=lo[k];yy=y[k];d=np.zeros(s.nu);sy=np.bincount(u,yy,s.nu)
            for _ in range(12):p=1/(1+np.exp(-(l+d[u])));v=np.bincount(u,p*(1-p),s.nu)+pr;d+=np.clip((sy-np.bincount(u,p,s.nu)-pr*d)/v,-1.5,1.5)
            D_[t],V[t]=d,v
        return D_,V
T2={'d_inicial':.25,'m_cierre':.25,'edy':.25,'ol':.1}
def pend(L,N,D_,V,g,t2,mult=None):
    """pendiente dentro de grupos g (g<0 = fuera), corregida por el ruido del eje. Promedia particiones. Devuelve pendiente, r observada, dispersion real del eje"""
    k=g>=0;m=np.ones(k.sum()) if mult is None else mult[k];L,N,D_,V,g=L[:,k],N[:,k],D_[:,k],V[:,k],g[k];w=m*V/(1+t2*V);G=(g[:,None]==np.unique(g)[None,:]).astype(float);W=np.maximum(w@G,1e-12);c=lambda x:x-((w*x)@G/W)@G.T
    l,d=c(L),c(D_);xy=(w*l*d).sum(1).mean();xx=(w*l*l).sum(1).mean();yy=(w*d*d).sum(1).mean();no=(w*(1-w/(W@G.T))*N).sum(1).mean();re=xx-no;return xy/re if re>0 else float('nan'),xy/math.sqrt(xx*yy) if xx*yy>0 else 0,re/w.sum(1).mean(),xy
# --- pruebas selladas
def grupos(b,modo):
    """estrato -> vector de grupos (se compara solo dentro de cada grupo); -1 = fuera"""
    A=np.char.startswith(b,'A:');u=np.unique(b,return_inverse=True)[1];f=lambda k,g=0:np.where(k,g,-1)
    return {'todo':f(A|~A),'A':f(A),'A-G':f(b=='A:A-G'),'O-S':f(b=='A:O-S'),'B':f(~A),'bloques':u,'bloques A':f(A,u),'bloques B':f(~A,u),'mano1':f((b=='A:A-G')|(b=='A:O-S')),'mano2':f(np.isin(b,['B:Bot2','B:Baln2','B:Texto2'])),'mano3':f(np.isin(b,['A:mano3','B:Bot3','B:Rec3'])),'Recetas':f(b=='B:Rec3'),'Balnearia':f(b=='B:Baln2'),'Bot2':f(b=='B:Bot2')}[modo]
def salto_ab(L,D_,V,b,t2):
    """cambio del habito por unidad de escala entre la Botanica A-G y la media de B: la vara de medir"""
    A=b=='A:A-G';B=np.char.startswith(b,'B:');w=V/(1+t2*V);m=lambda M,k:(M[:,k]*w[:,k]).sum(1)/w[:,k].sum(1);return ((m(D_,B)-m(D_,A))/(L[:,B].mean(1)-L[:,A].mean(1))).mean()
def prueba17(L,N,D_,V,b,modo,t2,sg,np_=2000,nb=600,seed=0):
    """sg = signo esperado (el del salto A-B). Devuelve R = pendiente dentro / pendiente A-B, IC90 por remuestreo de hojas, p por permutacion de hojas dentro de grupo (una cola)"""
    g=grupos(b,modo);be=salto_ab(L,D_,V,b,t2);p0,r,re,xy=pend(L,N,D_,V,g,t2);rg=np.random.default_rng(seed);k=np.flatnonzero(g>=0);G=[k[g[k]==x] for x in np.unique(g[k]) if (g[k]==x).sum()>1];n=0
    for _ in range(np_):
        q=np.arange(len(b))
        for i in G:q[i]=rg.permutation(i)
        n+=sg*pend(L,N,D_[:,q],V[:,q],g,t2)[3]>=sg*xy
    B=[]
    for _ in range(nb):
        m=np.zeros(len(b));[np.add.at(m,rg.choice(i,len(i)),1) for i in G];x=pend(L,N,D_,V,g,t2,m)[0];B.append(x/be)
    B=np.array(B);B=B[np.isfinite(B)];return dict(R=p0/be,ic=(np.percentile(B,5),np.percentile(B,95)) if len(B) else (np.nan,)*2,p=(n+1)/(np_+1),r=r,disp=math.sqrt(max(0,re)),pend=p0,be=be,n=int(sum(map(len,G))))
def segunda(L,D_,V,b,t2,F,nsim=400,seed=0,N=None,ruido=.0):
    """¿queda algo del habito que la escala no explique y un segundo eje F (particion x hoja) si? Correlacion parcial ponderada, descontando L y L^2; p por permutacion de residuos de hoja"""
    w=V/(1+t2*V);rg=np.random.default_rng(seed)
    def res(y,t):X=np.stack([np.ones(len(b)),L[t],L[t]**2],1);W=w[t][:,None];return y-X@np.linalg.lstsq((X*W).T@X,(X*W).T@y,rcond=None)[0]
    T_=range(0,len(L),2);A=np.array([res(D_[t],t) for t in T_]);C=np.array([res(F[t],t) for t in T_]);W=w[::2];f=lambda A,W:((W*A*C).sum(1)/np.sqrt((W*A*A).sum(1)*(W*C*C).sum(1))).mean();o=f(A,W);z=[]
    for _ in range(nsim):q=rg.permutation(len(b));z.append(f(A[:,q],W[:,q]))
    return o,(1+(abs(np.array(z))>=abs(o)).sum())/(nsim+1)
def ejes2(s,t):
    """segundo eje: la direccion A-G -> O-S sin la parte que va hacia B; la propia hoja no define nada. Y primer componente de lo que queda en todas las hojas"""
    X=s.perfil(t,(0,1));A=s.b=='A:A-G';O=s.b=='A:O-S';B=np.char.startswith(s.b,'B:');o=np.zeros(s.nu)
    for i in range(s.nu):
        n=np.arange(s.nu)!=i;a,q,c=(X[k&n].mean(0) for k in(A,O,B));u=(c-a)/np.linalg.norm(c-a);v=q-a;v=v-(v@u)*u;o[i]=(X[i]-a)@v/(v@v)
    return o
if __name__=='__main__':
    U=unidades();print(len(U));C=defaultdict(list)
    for u in U:C[u['blo']].append(u)
    for b,x in sorted(C.items()):print(b,len(x),' '.join(f"{q['u'][0]}/{q['mano']}({'-'.join(f[1:] for f in q['fol'])};{q['n']}p,{len(q['L'])}r{';MEZCLA'+str(q['mez']) if len(q['mez'])>1 else ''})" for q in x))
    g=defaultdict(int)
    for l in lineas17():g[l['u']]+=sum(ok(w) for w in l['ws'])
    print('descartadas',{k:v for k,v in g.items() if v<MINP})
