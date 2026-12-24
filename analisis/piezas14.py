"""Seccion 14, parte 1: ¿el cambio de vocabulario entre secciones se explica por piezas (prefijo, centro, final) o sobran palabras enteras?
Informacion equilibrada (bits por palabra, 0-1) sobre la seccion en pliegos no vistos: I_p con piezas sumadas; I_t = piezas + palabra entera. Exceso E = I_t - I_p."""
from modelos13 import *
from multiprocessing import Pool
def tercios(w): n=len(w);k=-(-n//3);return (w[:k],w[k:n-k],w[n-k:]) if n>1 else (w,'','')
def mitades(w): n=len(w);k=-(-n//2);return (w[:k],'',w[k:])
def eva(w): m=re.match(r'^(qo|o|y|d|)(.*?)(y|dy|a?i*n|[ao][lr]|)$',w);return m.groups()
LAM=(.5,2.,8.);KAP=(5.,20.,80.)
def cod(W,corte):
    D_={};J=np.zeros((len(W),3),int)
    for i,w in enumerate(W):
        for j,p in enumerate(corte(w)):J[i,j]=D_.setdefault((j,p),len(D_))
    return J,len(D_)
def ajusta(J,m,y1,y0,lam,it=70):
    """logistica con piezas aditivas; y1,y0 = pesos por tipo en cada seccion (equilibrados). Majorante diagonal + Nesterov"""
    n=y1+y0;F=J.ravel();wf=np.bincount(F,np.repeat(n,3),m);P=1/(wf+lam);b=np.zeros(m);z=b;b0=z0=0.;t=1.;P0=1/max(n.sum(),1)
    for _ in range(it):
        e=z0+z[J].sum(1);g=y1-n/(1+np.exp(-e));G=np.bincount(F,np.repeat(g,3),m)-lam*z;nb=z+P*G;n0=z0+P0*g.sum();u=(1+math.sqrt(1+4*t*t))/2;z=nb+(t-1)/u*(nb-b);z0=n0+(t-1)/u*(n0-b0);b,b0,t=nb,n0,u
    return b,b0
def info(C1,C0,folds,J,m):
    """C1,C0: matrices tipo x pliego. folds: lista de (idx pliegos s1, idx pliegos s0) de prueba"""
    LP=np.zeros((len(LAM),2));LT=np.zeros((len(LAM),len(KAP),2));N=[0,0]
    for f1,f0 in folds:
        t1=C1[:,f1].sum(1);t0=C0[:,f0].sum(1);a1=C1.sum(1)-t1;a0=C0.sum(1)-t0;T=a1.sum()+a0.sum();y1=a1*T/2/a1.sum();y0=a0*T/2/a0.sum();N[0]+=t1.sum();N[1]+=t0.sum()
        for i,l in enumerate(LAM):
            b,b0=ajusta(J,m,y1,y0,l);q=np.clip(1/(1+np.exp(-(b0+b[J].sum(1)))),1e-4,1-1e-4);LP[i]+=[t1@np.log2(q),t0@np.log2(1-q)]
            for k,ka in enumerate(KAP):p=(y1+ka*q)/(y1+y0+ka);LT[i,k]+=[t1@np.log2(p),t0@np.log2(1-p)]
    N=np.array(N);return 1+(LP/N).mean(-1),1+(LT/N).mean(-1)
def pliegues(n1,n0,K,r):
    def r_(n):p=list(range(n));r.shuffle(p);return [p[i::K] for i in range(K)]
    return list(zip(r_(n1),r_(n0)))
def matriz(S1,S0):
    """S1,S0: dict pliego -> lista de palabras"""
    W=sorted({w for S in(S1,S0) for v in S.values() for w in v});ix={w:i for i,w in enumerate(W)};o=[]
    for S in(S1,S0):
        C=np.zeros((len(W),len(S)))
        for j,f in enumerate(sorted(S)):
            for w in S[f]:C[ix[w],j]+=1
        o.append(C)
    return W,o[0],o[1]
def exclusivas(C1,C0,m=4):
    """% de palabras corridas (media de ambas secciones) de tipos con >=m casos en >=2 pliegos y todos en una sola seccion"""
    o=[]
    for A,B in((C1,C0),(C0,C1)):k=(A.sum(1)>=m)&((A>0).sum(1)>=2)&(B.sum(1)==0);o.append(A[k].sum()/A.sum())
    return 100*float(np.mean(o))
def mide_exceso(S1,S0,corte=tercios,part=2,seed=0,mat=None):
    W,C1,C0=mat or matriz(S1,S0);J,m=cod(W,corte);r=random.Random(seed);K=min(5,C1.shape[1],C0.shape[1]);a=[info(C1,C0,pliegues(C1.shape[1],C0.shape[1],K,r),J,m) for _ in range(part)]
    P=np.mean([x[0] for x in a],0);T=np.mean([x[1] for x in a],0);i=int(P.argmax());return dict(Ip=float(P[i]),It=float(T.max()),E=float(T.max()-P[i]),exc=exclusivas(C1,C0),lam=LAM[i])
def nulo(C1,C0,W,corte,r,c=1.,lam=2.):
    """rejilla por secciones: cada palabra conserva su frecuencia comun; solo las piezas saben la seccion. c = escala de las piezas"""
    J,m=cod(W,corte);T=C1.sum()+C0.sum();y1=C1.sum(1)*T/2/C1.sum();y0=C0.sum(1)*T/2/C0.sum();b,b0=ajusta(J,m,y1,y0,lam,200);q=1/(1+np.exp(-c*(b0+b[J].sum(1))));M=(y1+y0)/T;o=[]
    for C,p in((C1,M*q),(C0,M*(1-q))):p=p/p.sum();o.append(np.array([r.multinomial(int(n),p) for n in C.sum(0)]).T.astype(float))
    return o
def _nul(a):
    C1,C0,W,cn,c,s=a;co=globals()[cn];N1,N0=nulo(C1,C0,W,co,np.random.default_rng(s),c);return mide_exceso(None,None,co,1,s,(W,N1,N0))
def prueba(S1,S0,cn='tercios',n=99,p=None,seed=0):
    """observado frente a n rejillas por secciones; la escala c se elige para que I_p simulada iguale a la real"""
    mapa=p.map if p else lambda f,x,chunksize=1:list(map(f,x));mt=matriz(S1,S0);W,C1,C0=mt;ob=mide_exceso(None,None,globals()[cn],2,seed,mt);best=None
    cs=(1.,1.3,1.6,2.);Z=mapa(_nul,[(C1,C0,W,cn,c,seed*1000+i) for c in cs for i in range(6)],chunksize=1)
    c=min(range(4),key=lambda i:abs(np.mean([z['Ip'] for z in Z[6*i:6*i+6]])-ob['Ip']));Z=mapa(_nul,[(C1,C0,W,cn,cs[c],seed*1000+100+i) for i in range(n)],chunksize=4);o={}
    for k in('E','exc'):v=np.array([z[k] for z in Z]);o[k]=(ob[k],v.mean(),v.std(),(1+(v>=ob[k]).sum())/(n+1))
    return dict(ob=ob,c=cs[c],Ip0=float(np.mean([z['Ip'] for z in Z])),**o)
# --- moldes de los contrastes con mano fija (solo tamanos)
def tam(v,sh):
    c=Counter()
    for l in voynich(v,'todo'):
        if l['sec']==sh:c[l['fold']]+=sum(map(ok,l['ws']))
    return [c[f] for f in sorted(c)]
CON={'A mano1 H/P':('A','H1','P1'),'B mano2 H/B':('B','H2','B2')}
def corta_en(ws,ns,d=0):
    o={};i=d
    for j,n in enumerate(ns):o[j]=[ws[(i+k)%len(ws)] for k in range(n)];i+=n
    return o
