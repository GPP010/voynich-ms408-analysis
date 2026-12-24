"""Seccion 29: ¿las parejas de vecinas de una mano predicen las de la otra? Uso: manos29.py controles | voynich | salto
Parejas: palabra y siguiente en el mismo renglon, SIN parecido (medidas28.sinpar), sin posibles partidas ni trozos de un signo.
Esperado (E): palabras de cada pagina en primer y en segundo lugar, por el enlace ultimo signo -> primer signo de esa mano, igualado palabra a palabra (12 pasadas)."""
import sys
from medidas28 import *
from posterior28 import fam
from multiprocessing import Pool
MANO={'2':'B2','3':'S3'};KF=5.;KP=2.;NS=400
FAMS={'principal: primer signo y ultimo':lambda w:w[0]+w[-1],
 'dos primeros y ultimo':lambda w:w[:2]+w[-1],'primero y dos ultimos':lambda w:w[0]+w[-2:],'solo los dos ultimos':lambda w:w[-2:],'solo los dos primeros':lambda w:w[:2],
 'la de la seccion 28':fam,'al azar (control)':lambda w:str(int(__import__('hashlib').md5(w.encode()).hexdigest(),16)%70)}
PRI=list(FAMS)[0]
# «lo ya visto» en la 28: una palabra en ch-/sh- acabada en -y y otra en qo-, en cualquier orden
def mano(L,voc):
    """parejas vistas y esperadas de un bloque, sobre todas sus palabras"""
    t,g,V,W=aplana(L);r=g[0];i=np.flatnonzero((t[1:]>=0)&(t[:-1]>=0)&(r[1:]==r[:-1]));a=t[i];b=t[i+1];p=g[2][i];n=len(V);R=np.zeros((n,n),np.float32);np.add.at(R,(a,b),1);lam=np.zeros((n,n),np.float32)
    for q in np.unique(p):
        m=p==q;A=np.bincount(a[m],minlength=n);B=np.bincount(b[m],minlength=n);u=np.flatnonzero(A);v=np.flatnonzero(B);lam[np.ix_(u,v)]+=np.outer(A[u],B[v])/m.sum()
    cu=np.unique([w[-1] for w in V],return_inverse=True)[1];cp=np.unique([w[0] for w in V],return_inverse=True)[1];Z=(cu.max()+1,cp.max()+1);O=np.zeros(Z);E=np.zeros(Z);X,Y=np.nonzero(R);np.add.at(O,(cu[X],cp[Y]),R[X,Y]);X,Y=np.nonzero(lam);np.add.at(E,(cu[X],cp[Y]),lam[X,Y]);lam*=((O+1)/(E+1))[cu][:,cp]
    # parejas que cuentan: solo se comprueba donde hay algo esperado o visto
    D=np.zeros((n,n),bool);X,Y=np.nonzero((lam>0)|(R>0));e2=np.array([w[-2:] for w in V]);s2=np.array([w[:2] for w in V]);q=(e2[X]!=e2[Y])&(s2[X]!=s2[Y]);X,Y=X[q],Y[q];ln=np.array([len(w) for w in V]);q=(ln[X]>1)&(ln[Y]>1);X,Y=X[q],Y[q];fu=(lam[X,Y]>.02)|(R[X,Y]>0)|(R[Y,X]>0)
    pa=set();[pa.add((w[:k],w[k:])) for w in voc for k in range(1,len(w))];V_=V
    for x,y,f in zip(X.tolist(),Y.tolist(),fu.tolist()):
        w,z=V_[x],V_[y]
        if (w,z) in pa or (z,w) in pa:continue
        if f and not sinpar(w,z):continue
        D[x,y]=1
    R*=D;lam*=D;f,c=R.sum(1),R.sum(0)
    for _ in range(12):z=lam.sum(1);lam*=np.where(z>0,f/np.maximum(z,1e-9),0)[:,None].astype(np.float32);z=lam.sum(0);lam*=np.where(z>0,c/np.maximum(z,1e-9),0)[None].astype(np.float32)
    return V,R,lam
def tabla(H,f,quita=0):
    """vistas y esperadas por pareja ordenada de familias"""
    V,R,E=H;F=[f(w) for w in V];X,Y=np.nonzero(E>0);o=defaultdict(lambda:np.zeros(2))
    ix={};c=np.array([ix.setdefault(k,len(ix)) for k in F]);n=len(ix);k=c[X]*n+c[Y]
    if quita:A_=np.array([w[0] in 'CS' and w[-1]=='y' for w in V]);B_=np.array([w[:2]=='qo' for w in V]);q=~((A_[X]&B_[Y])|(B_[X]&A_[Y]));X,Y,k=X[q],Y[q],k[q]
    O=np.bincount(k,weights=R[X,Y],minlength=n*n);Q=np.bincount(k,weights=E[X,Y],minlength=n*n);N=list(ix);return {(N[j//n],N[j%n]):(O[j],Q[j]) for j in np.flatnonzero(Q>0)}
def gana_fam(T,U,r=None,ns=NS):
    """bits que gana U si se le aplican las afinidades entre familias de T; y lo mismo con U simulado sin afinidades. Se informa la diferencia"""
    K=list(U);o=np.array([U[k][0] for k in K]);e=np.array([U[k][1] for k in K]);t=np.array([T.get(k,(0,0)) for k in K]);F=(t[:,0]+KF)/(t[:,1]+KF);g=lambda o:(o*np.log2(F)).sum(-1)-(e*(F-1)).sum()/math.log(2)
    return g(o),(g(r.poisson(e,(ns,len(e)))) if ns else None)
def comun(H2,H3,f):
    """celdas comunes: palabras que estan en las dos manos"""
    V2,R2_,E2=H2;V3,R3,E3=H3;i3={w:i for i,w in enumerate(V3)};K=[(i,i3[w]) for i,w in enumerate(V2) if w in i3];a=np.array([k[0] for k in K]);b=np.array([k[1] for k in K]);W=[V2[i] for i in a];R=[R2_[np.ix_(a,a)],R3[np.ix_(b,b)]];E=[E2[np.ix_(a,a)],E3[np.ix_(b,b)]];q=(E[0]>.002)&(E[1]>.002);X,Y=np.nonzero(q);ix={};c=np.array([ix.setdefault(f(w),len(ix)) for w in W]);return W,X,Y,c[X]*len(ix)+c[Y],len(ix)**2,[r[X,Y].astype(float) for r in R],[e[X,Y].astype(float) for e in E]
def palabras_(k,n,R,E,inv,arr):
    """preguntas 2 y 3 sobre las celdas comunes. Las afinidades de familia se ajustan en cada mano por separado y se descuentan. Devuelve bits: parejas 2->3, 3->2; sentido 2->3, 3->2"""
    L=[]
    for r,e in zip(R,E):F=(np.bincount(k,weights=r,minlength=n)+.5)/(np.bincount(k,weights=e,minlength=n)+.5);L.append(e*F[k])
    o=[]
    for t,u in((0,1),(1,0)):
        G=(R[t]+KP)/(L[t]+KP);o.append((R[u]*np.log2(G)).sum()-(L[u]*(G-1)).sum()/math.log(2))
    a,b=arr,inv
    for t,u in((0,1),(1,0)):
        nt=R[t][a]+R[t][b];pt=L[t][a]/(L[t][a]+L[t][b]+1e-9);pu=L[u][a]/(L[u][a]+L[u][b]+1e-9);q=(nt>0)&(R[u][a]+R[u][b]>0)&(pu>.01)&(pu<.99)&(pt>.01)&(pt<.99);pt,pu,nt=pt[q],pu[q],nt[q];ra=R[t][a][q];lo=lambda x:np.log(x/(1-x));h=(ra+KP*pt)/(nt+KP);w=1/(1+np.exp(-(lo(pu)+lo(h)-lo(pt))));o.append((R[u][a][q]*np.log2(w/pu)+R[u][b][q]*np.log2((1-w)/(1-pu))).sum())
    return np.array(o)
FINAS=['dos primeros y ultimo','primero y dos ultimos'];KS_=2.
def duelo(L2,L3,seed=0,ns=NS,barrido=1,finas=0):
    voc={w for l in L2+L3 for w in l['ws']};H=[mano(L2,voc),mano(L3,voc)];r=np.random.default_rng(seed);o={'n':[int(h[1].sum()) for h in H]}
    def p1(f,quita):
        T=[tabla(h,f,quita) for h in H];z=[gana_fam(T[0],T[1],r),gana_fam(T[1],T[0],r)];s=z[0][1]+z[1][1];x=z[0][0]+z[1][0];return dict(g=[z[0][0]-z[0][1].mean(),z[1][0]-z[1][1].mean()],p=(1+(s>=x).sum())/(1+len(s)),z=(x-s.mean())/s.std(),pd=[(1+(q[1]>=q[0]).sum())/(1+ns) for q in z])
    for k,f in FAMS.items():
        if barrido or k==PRI:o['1',k]=p1(f,0)
    o['1','sin lo visto']=p1(FAMS[PRI],1)
    for f in [PRI]+(FINAS if finas else []):
        W,X,Y,k,n,R,E=comun(H[0],H[1],FAMS[f]);ix=np.full((len(W),len(W)),-1);ix[X,Y]=np.arange(len(X));j=ix[Y,X];arr=np.flatnonzero((X<Y)&(j>=0));inv=j[arr];x=palabras_(k,n,R,E,inv,arr)
        # verdad simulada: solo familias, las mismas en las dos manos
        F=(np.bincount(k,weights=R[0]+R[1],minlength=n)+KS_)/(np.bincount(k,weights=E[0]+E[1],minlength=n)+KS_);l=[e*F[k] for e in E];S=np.array([palabras_(k,n,[r.poisson(q).astype(float) for q in l],E,inv,arr) for _ in range(ns)])
        for q,(a,b) in(('2',(0,1)),('3',(2,3))):s=S[:,a]+S[:,b];y=x[a]+x[b];o[q if f==PRI else (q,f)]=dict(g=[x[a]-S[:,a].mean(),x[b]-S[:,b].mean()],p=(1+(s>=y).sum())/(1+ns),z=(y-s.mean())/s.std(),pd=[(1+(S[:,c]>=x[c]).sum())/(1+ns) for c in(a,b)])
    o['comunes']=len(W);return o
CORTE=.0167
def si(q):return q['p']<=CORTE and min(q['g'])>0
def veredicto29(o):
    """las tres respuestas"""
    a=si(o['1',PRI]) and si(o['1','sin lo visto']) and sum(si(o['1',k]) for k in list(FAMS)[1:6])>=3;return 'SI' if a else 'NO','SI' if si(o['2']) else 'NO','SI' if si(o['3']) else 'NO'
def salto():
    """ch-/sh-...-y junto a qo- (en cualquier orden): vecinas dentro del renglon y al saltar (ultima y primera, mismo parrafo). Esperado: misma pagina, otro renglon, mismos sitios, como las rimas de la 28. Ademas, la afinidad general: bits por pareja segun la tabla de familias aprendida en la OTRA mano"""
    from pico26 import zonas,zona
    L={k:bloqueB(b) for k,b in MANO.items()};voc={w for x in L.values() for l in x for w in l['ws']};T={k:tabla(mano(x,voc),FAMS[PRI]) for k,x in L.items()};H={}
    for b,k in(('H2','3'),('B2','3'),('S3','2')):
        x=bloqueB(b);t,g,V,W=aplana(x);Z=zonas(x);si_=np.concatenate([[0 if j==0 and l['mi'] else 2 if j==len(l['ws'])-1 and l['md'] else 1 for j in range(len(l['ws']))] for l in x]).astype(int);fo=np.concatenate([[l['fold']]*len(l['ws']) for l in x]);ch=np.array([w[0] in 'CS' and w[-1]=='y' for w in V]);qo=np.array([w[:2]=='qo' for w in V]);f=[FAMS[PRI](w) for w in V];Sc=np.array([[math.log2((T[k].get((a,c),(0,0))[0]+KF)/(T[k].get((a,c),(0,0))[1]+KF)) for c in f] for a in f]);Q=[ch[:,None]&qo[None],qo[:,None]&ch[None],Sc]
        for p in range(g[2].max()+1):
            I=np.flatnonzero(g[2]==p);u=t[I]>=0
            if u.sum()<15:continue
            tt=np.where(u,t[I],0);ot=(Z[1][I][:,None]!=Z[1][I][None])&u[:,None]&u[None];co=(si_[I][:,None]*3+si_[I][None])[ot];n=np.maximum(np.bincount(co,minlength=9),1);i=np.arange(len(I)-1);i=i[u[i]&u[i+1]];z=zona(Z,I[i],I[i+1]);O=H.setdefault(fo[I[0]],np.zeros((3,2,4,2)));kb=['H2','B2','S3'].index(b)
            for c,q in enumerate(Q):
                C=q[tt][:,tt].astype(float);e=np.bincount(co,weights=C[ot],minlength=9)/n
                for zz,s in((0,0),(2,1)):m=z==zz;O[kb,s,c]+=(C[i[m],i[m]+1].sum(),e[si_[I][i[m]]*3+si_[I][i[m]+1]].sum())
            for zz,s in((0,0),(2,1)):O[kb,s,3]+=(z==zz).sum()
    r=np.random.default_rng(1);K=[[h for h in sorted(H) if H[h][b].any()] for b in range(3)];pickle.dump(H,open(INT+'salto29.pkl','wb'))
    for n,B in(('B, las tres secciones',(0,1,2)),('Balnearia, mano 2',(1,)),('Estrellas, mano 3',(2,)),('Botanica B, mano 2',(0,))):
        def f(X):
            a=X[list(B)].sum(0);v=a[:,0]+a[:,1];l=[math.log2((v[s,0]+.5)/(v[s,1]+.5)) for s in(0,1)];g=[(a[s,2,0]-a[s,2,1])/max(a[s,3,0],1) for s in(0,1)];return l+[l[0]-l[1]]+g+[g[0]-g[1]]
        S=sum(H.values());x=f(S);bo=np.array([f(np.array([sum(H[k[i]][b] for i in r.integers(0,len(k),len(k))) for b,k in enumerate(K)])) for _ in range(2000)]);q=np.percentile(bo,[2.5,97.5],0);a=S[list(B)].sum(0)
        from rimas28 import regla
        print(f"{n}: dentro {a[0,:2,0].sum():.0f}/{a[0,:2,1].sum():.0f} (ch-/sh- primero {a[0,0,0]:.0f}/{a[0,0,1]:.0f}; qo- primero {a[0,1,0]:.0f}/{a[0,1,1]:.0f}) | al saltar {a[1,:2,0].sum():.0f}/{a[1,:2,1].sum():.0f} | log2 dentro, salto, diferencia "+', '.join(f'{x[i]:+.2f} ({q[0,i]:+.2f} a {q[1,i]:+.2f})' for i in range(3))+' | '+regla(np.array(x[:3]),q[:,:3]).replace('RIMA','EXCESO')+' || afinidad general, bits por pareja: '+', '.join(f'{x[i]:+.3f} ({q[0,i]:+.3f} a {q[1,i]:+.3f})' for i in(3,4,5))+' | '+regla(np.array(x[3:]),q[:,3:]).replace('RIMA','AFINIDAD'))
def bloqueB(b):return [l for l in corpus('B') if blk(l)==b]
def viste29(L,t):
    o=[];i=0
    for l in L:n=len(l['ws']);o.append({**{k:l[k] for k in('page','fold','sec','ini','mi','md')},'ws':t[i:i+n],'du':[False]*n});i+=n
    return o
def texto29(m,s):
    """control: texto para el molde de Balnearia y el de Estrellas. Celso: dos libros distintos. Recetario y autocopia de Timm: primera y segunda mitad. Los modelos de la 28, con un solo aprendizaje y una sola clave para las dos manos"""
    M=[bloqueB(MANO[k]) for k in '23'];N=[sum(len(l['ws']) for l in L) for L in M];r=random.Random(f'29{m}{s}')
    if m in('celso','cocina','timm'):
        if m=='celso':
            B=[b for b in LIB if len(obra(b))>N[1]];y=r.choice(B);x=r.choice([b for b in LIB if b!=y and len(obra(b))>N[0]]);T=[obra(x),obra(y)]
        else:t=obra('cocina') if m=='cocina' else [w for L in timm() for l in L for w in l['ws']];c=int(len(t)*N[0]/sum(N));T=[t[:c],t[c:]]
        o=[]
        for L,t,n in zip(M,T,N):d=r.randrange(max(1,len(t)-n+1));t=(t[d:]+t[:d])[:n];o.append(viste29(L,(t*3)[:n]))
        return o
    if m in('S1','S2','S2d'):
        from calibra28 import MD8,lgs
        h=s%2;P=MD8[m[:2],'B',h];L=sum((genera28(m[:2],'B',h,s,P,d,bolsa=s,lg=lgs(s) if m!='S1' else None,desord=m=='S2d') for d in('prueba','ajuste')),[])
    else:
        import textos25
        usa=[];viejo=textos25.trozo
        def otro(r,n,fuente):
            c=[b for b in LIB if len(obra(b))>=n and b not in usa];b=r.choice(c);usa.append(b);t=obra(b);d=r.randrange(len(t)-n+1);return t[d:d+n]
        textos25.trozo=otro          # cada seccion, de un libro distinto
        try:L=haz25(m,'B',s)
        finally:textos25.trozo=viejo
    G=defaultdict(list);[G[l['fold'],l['page']].append(l) for l in L];return [[l for k in dict.fromkeys((l['fold'],l['page']) for l in x) for l in G[k]] for x in M]
def corre29(a):
    m,s=a;return a,duelo(*texto29(m,s),seed=s,ns=200,barrido=m!='S2d')
CON=[('celso',12),('cocina',8),('nbc',8),('S2',16),('S2d',8),('S1',16),('timm',8)]
NOM29={'celso':'Celso en claro, dos libros','cocina':'Recetario en claro, dos mitades','nbc':'Celso cifrado, tablas fijas (Naibbe)','S2':'S2, con mensaje','S2d':'S2 desordenado','S1':'S1, sin mensaje','timm':'Autocopia de Timm'}
def linea(o):return ' | '.join(f"{n}: {q['g'][0]:+.0f} y {q['g'][1]:+.0f} bits, z {q['z']:+.1f}, p {q['p']:.4f}" for n,q in(('1 familias',o['1',PRI]),('1 sin lo visto',o['1','sin lo visto']),('2 parejas',o['2']),('3 sentido',o['3'])))
def corre29b(a):
    m,s=a;return a,duelo(*texto29(m,s),seed=s,ns=200,barrido=0,finas=1)
def mitades(b):
    F=defaultdict(int);[F.__setitem__(l['fold'],F[l['fold']]+len(l['ws'])) for l in bloqueB(b)];K=sorted(F);best=min((abs(sum(F[f] for f in c)-sum(F.values())/2),c) for n in(2,3) for c in itertools.combinations(K,n))[1];L=bloqueB(b);return [l for l in L if l['fold'] in best],[l for l in L if l['fold'] not in best]
def _vo(a):
    n,x=a;L=dict(manos=lambda:(bloqueB('B2'),bloqueB('S3')),bot=lambda:(bloqueB('H2'),bloqueB('B2')),bot3=lambda:(bloqueB('H2'),bloqueB('S3')),d2=lambda:mitades('B2'),d3=lambda:mitades('S3'))
    if n=='hoja':P=[[l for l in bloqueB(b) if l['fold']!=x] for b in('B2','S3')];return a,duelo(*P,seed=1,ns=200,barrido=0)
    return a,duelo(*L[n](),seed=1,ns=4000 if n=='manos' else 1000,finas=n=='manos')
if __name__=='__main__':
    if sys.argv[1]=='controles':
        with Pool(8) as p:Z=p.map(corre29,[(m,1000+s) for m,n in CON for s in range(n)],chunksize=1)
        pickle.dump(Z,open(INT+'manos29c.pkl','wb'));print('bits que gana cada mano con lo aprendido en la otra (2->3 y 3->2), media de los textos; z media; y cuantos textos dan SI en cada pregunta')
        for m,n in CON:
            O=[o for a,o in Z if a[0]==m];v=[veredicto29(o) for o in O] if m!='S2d' else [('-',)+tuple('SI' if si(o[q]) else 'NO' for q in '23') for o in O];print(f'{NOM29[m]:38} parejas {np.mean([o["n"] for o in O],0).round().tolist()} | '+' | '.join(f"{k}: {np.mean([o[q]['g'][0] for o in O]):+.0f} y {np.mean([o[q]['g'][1] for o in O]):+.0f}, z {np.mean([o[q]['z'] for o in O]):+.1f}, SI {sum(x[i]=='SI' for x in v)}/{n}" for i,(k,q) in enumerate((('1 familias',('1',PRI)),('2 parejas','2'),('3 sentido','3')))))
        print('barrido de familias, textos con p <= corte:');[print(f'  {k:36}',{m:f"{sum(si(o['1',k]) for a,o in Z if a[0]==m)}/{n}" for m,n in CON if m!='S2d'}) for k in list(FAMS)+['sin lo visto']]
    elif sys.argv[1]=='voynich':
        J=[(n,None) for n in('manos','bot','bot3','d2','d3')]+[('hoja',f) for f in sorted({l['fold'] for b in('B2','S3') for l in bloqueB(b)})]
        with Pool(8) as p:Z=dict(p.map(_vo,J,chunksize=1))
        pickle.dump(Z,open(INT+'manos29v.pkl','wb'));o=Z['manos',None];print('MANO 2 (Balnearia) y MANO 3 (Estrellas). Parejas:',o['n'],'| palabras comunes',o['comunes']);print(linea(o));print('por sentido de la prediccion, p 2->3 y 3->2:',{k:np.round(q['pd'],4).tolist() for k,q in(('familias',o['1',PRI]),('parejas',o['2']),('sentido',o['3']))});print('RESPUESTAS (familias, parejas, sentido):',veredicto29(o));[print(f'descontando familias mas finas ({f}), pregunta {q}: {o[q,f]["g"][0]:+.0f} y {o[q,f]["g"][1]:+.0f} bits, z {o[q,f]["z"]:+.1f}, p {o[q,f]["p"]:.4f} {"SI" if si(o[q,f]) else "no"}') for q in '23' for f in FINAS];print('barrido:');[print(f"  {k:36} {o['1',k]['g'][0]:+.0f} y {o['1',k]['g'][1]:+.0f} bits, z {o['1',k]['z']:+.1f}, p {o['1',k]['p']:.4f} {'SI' if si(o['1',k]) else 'no'}") for k in list(FAMS)+['sin lo visto']]
        for q,n in((('1',PRI),'familias'),('2','parejas'),('3','sentido')):z=[(x[q]['z'],a[1]) for a,x in Z.items() if a[0]=='hoja'];print(f'quitando una hoja, {n}: z de {min(z)[0]:+.1f} ({min(z)[1]}) a {max(z)[0]:+.1f}; SI en {sum(si(x[q]) for a,x in Z.items() if a[0]=="hoja")} de {len(z)}')
        for n,t in(('bot','misma mano 2: Botanica B y Balnearia'),('bot3','Botanica B (mano 2) y Estrellas (mano 3)'),('d2','dentro de Balnearia, dos mitades'),('d3','dentro de Estrellas, dos mitades')):print(f'informa, {t}: parejas {Z[n,None]["n"]} |',linea(Z[n,None]))
    elif sys.argv[1]=='finas':
        C2=[('celso',4),('nbc',4),('S2',12),('S1',8)]
        with Pool(8) as p:Z=p.map(corre29b,[(m,1000+s) for m,n in C2 for s in range(n)],chunksize=1)
        for m,n in C2:print(f'{NOM29[m]:38}',' | '.join(f"pregunta {q}, descontando {f}: SI {sum(si(o[q,f]) for a,o in Z if a[0]==m)}/{n}, z {np.mean([o[q,f]['z'] for a,o in Z if a[0]==m]):+.1f}" for q in '23' for f in FINAS))
    elif sys.argv[1]=='salto':salto()
