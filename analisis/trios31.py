"""Seccion 31: en tres palabras seguidas a b c del mismo renglon, ¿ayuda a a predecir c, de una mano a la otra, por encima de las parejas?
Azar: c se baraja entre trios de la MISMA pagina con la misma b. Conserva exactas las parejas a-b y b-c, y lo que cada pagina repite.
Uso: trios31.py textos SEMILLA0 | mide SEMILLA0 [variantes] | cuenta | voynich"""
import sys,time
from manos29 import *
CON31=[('celso',10),('cocina',6),('nbc',10),('S2',10),('S2d',8),('S1',10),('timm',8)]
NIV={'palabras':lambda w:w,'primero y ultimo':lambda w:w[0]+w[-1],'dos primeros y ultimo':lambda w:w[:2]+w[-1],'primero y dos ultimos':lambda w:w[0]+w[-2:],'dos primeros':lambda w:w[:2],'dos ultimos':lambda w:w[-2:]}
MED={'palabra':lambda w:w,'familia fina':lambda w:w[:2]+'.'+w[-2:],'familia':lambda w:w[0]+w[-1]}
KT=2.
def trios(L):
    t,g,V,W=aplana(L);r=g[0];i=np.flatnonzero((t[2:]>=0)&(t[1:-1]>=0)&(t[:-2]>=0)&(r[2:]==r[:-2]));return V,t[i],t[i+1],t[i+2],g[2][i]
def prepara(L,med,ambito='pagina'):
    """solo cuentan los trios cuya b se repite en su pagina: los demas no se pueden barajar"""
    V,a,b,c,p=trios(L);q=np.unique([MED[med](w) for w in V],return_inverse=True)[1][b]
    if ambito=='hoja':
        f=np.concatenate([[l['fold']]*len(l['ws']) for l in L]);t,g,_,_=aplana(L);r=g[0];i=np.flatnonzero((t[2:]>=0)&(t[1:-1]>=0)&(t[:-2]>=0)&(r[2:]==r[:-2]));p=np.unique(f,return_inverse=True)[1][i]
    s=np.unique(q*100000+p,return_inverse=True)[1];n=np.bincount(s);m=n[s]>1;return V,a[m],c[m],np.unique(s[m],return_inverse=True)[1],len(s),b[m]
def _par(w,z):return w==z or w[:2]==z[:2] or w[-2:]==z[-2:] or not sinpar(w,z)
def mide(L2,L3,med='palabra',ambito='pagina',niv=None,ns=400,seed=0,trio=0):
    r=np.random.default_rng(seed);H=[prepara(L,med,ambito) for L in(L2,L3)];o={'n':[len(h[1]) for h in H],'tot':[h[4] for h in H]};P=[]
    for V,a,c,s,_,_b in H:
        C=np.empty((ns+1,len(c)),np.int32);C[0]=c;ord0=np.argsort(s,kind='stable')
        for k in range(1,ns+1):C[k,ord0]=c[np.lexsort((r.random(len(c)),s))]
        P.append(C)
    # celdas a-c parecidas: fuera
    ok=[]
    for (V,a,c,s,_,_b),C in zip(H,P):
        n=len(V);k=a[None].astype(np.int64)*n+C;u,iv=np.unique(k,return_inverse=True);g=np.array([not _par(V[x//n],V[x%n]) for x in u.tolist()]);ok.append(g[iv].reshape(k.shape))
    o['z']={};o['raw']={}
    for nm in(niv or NIV):
        f=NIV[nm];ix={};K=[]
        for V,a,c,s,_,_b in H:F=np.array([ix.setdefault(f(w),len(ix)) for w in V]);K.append(F)
        N=len(ix);U=[F[h[1]][None].astype(np.int64)*N+F[C] for F,h,C in zip(K,H,P)]
        if trio:
            ib={};B=[np.array([ib.setdefault(h[0][x],len(ib)) for x in h[5]]) for h in H];U=[u*len(ib)+b[None] for u,b in zip(U,B)]
        co=np.intersect1d(U[0][ok[0]],U[1][ok[1]])
        if not len(co):o['z'][nm]=(0,1.);o['raw'][nm]=np.zeros(ns+1);continue
        M=[]
        for u,g in zip(U,ok):
            j=np.searchsorted(co,u);j[j==len(co)]=0;v=g&(co[j]==u);R=np.zeros((ns+1,len(co)),np.float32);R[:]=np.array([np.bincount(j[x][v[x]],minlength=len(co)) for x in range(ns+1)]);M.append(R)
        E=[m[1:].mean(0) for m in M];G=[(m+KT)/(e+KT) for m,e in zip(M,E)];g=lambda t,u:(M[u]*np.log2(G[t])).sum(1)-(E[u]*(G[t]-1)).sum(1)/math.log(2);A=np.array([g(0,1),g(1,0)]);T=A.sum(0);s=T[1:].std() or 1;o['z'][nm]=((T[0]-T[1:].mean())/s,(1+(T[1:]>=T[0]-1e-9).sum())/(ns+1),(A[:,0]-A[:,1:].mean(1)).tolist());o['raw'][nm]=(T-T[1:].mean())/s
    return o
def junta(o,N):
    """varios niveles en una sola p: suma de desviaciones, con las mismas barajadas"""
    T=sum(o['raw'][n] for n in N);return (T[0]-T[1:].mean())/T[1:].std(),(1+(T[1:]>=T[0]-1e-9).sum())/len(T)
def _tx(a):t=time.time();x=texto29(*a);return a,x,time.time()-t
def _me(z):
    (a,x),(med,amb),kw=z;return a,(med,amb),mide(*x,med,amb,seed=a[1],**kw)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='textos':
        s0=int(sys.argv[2])
        with Pool(8) as p:Z=p.map(_tx,[(m,s0+i) for m,n in CON31 for i in range(n)],chunksize=1)
        pickle.dump([z[:2] for z in Z],open(INT+f'textos31_{s0}.pkl','wb'));print({m:round(np.mean([z[2] for z in Z if z[0][0]==m]),1) for m,_ in CON31})
    elif m=='cuenta':
        for med in MED:
            for amb in('pagina','hoja'):print('Voynich',med,amb,[(len(h[1]),h[4]) for h in (prepara(bloqueB(b),med,amb) for b in('B2','S3'))])
    elif m=='mide':
        s0=int(sys.argv[2]);v=sys.argv[3].split('/');med,amb=v[:2];ns=int(sys.argv[4]);Z=pickle.load(open(INT+f'textos31_{s0}.pkl','rb'))
        with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 8) as p:O=p.map(_me,[(z,(med,amb),dict(ns=ns,trio=len(v)>2)) for z in Z],chunksize=1)
        pickle.dump(O,open(INT+f'mide31_{s0}_{med.replace(" ","")}_{"_".join(v[1:])}.pkl','wb'));print(f'--- misma b: {med}, por {amb}{", trio entero" if len(v)>2 else ""}. Textos con p<=0,05 (y z media) en cada nivel; el ultimo, todos juntos')
        for q,_ in CON31:
            X=[o for a,_,o in O if a[0]==q];print(f'{q:7} trios {np.mean([o["n"] for o in X],0).round().astype(int).tolist()} de {np.mean([o["tot"] for o in X],0).round().astype(int).tolist()} | '+' | '.join(f'{n}: {sum(o["z"][n][1]<=.05 for o in X)}/{len(X)} ({np.mean([o["z"][n][0] for o in X]):+.1f})' for n in NIV)+f' | juntos: {sum(junta(o,NIV)[1]<=.05 for o in X)}/{len(X)} ({np.mean([junta(o,NIV)[0] for o in X]):+.1f})',flush=True)
