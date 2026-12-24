"""Alineacion forzada CIEGA: recibe la cadena de signos sin espacios; entre dos signos cualesquiera hay el mismo blanco opcional."""
import numpy as np,cv2,pickle,sys,os
from multiprocessing import Pool
from img_lineas import *
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'intermedios','l2' if os.environ.get('LOTE')=='2' else '','')
ANCHO=dict(e=.6,i=.5,o=.85,a=.9,y=.9,d=.9,l=1,r=.85,s=.85,n=.9,m=1.3,q=1,k=1.5,t=1.5,p=1.6,f=1.6,C=1.5,S=1.5,T=2,K=2,P=2.2,F=2.2,g=1.1,x=1.1)
UP,DN,PASO=44,28,2;CEN=UP+40
# limites laterales a mano, solo donde un dibujo toca el renglon (px de la imagen): (folio,trozo,renglon):(izq,der)
LIM={('f58v',0,22):(1560,0),('f1v',0,1):(0,1115),('f1v',1,1):(1775,0),('f1v',1,2):(1708,0),('f1v',1,3):(1612,0),('f1v',1,4):(1560,0),('f1v',0,5):(0,1315),('f1v',0,6):(0,1435),
 **{('f1v',0,n):(0,1436) for n in (7,8,9,10)},**{('f1v',1,n):(1511,0) for n in range(5,10)},('f1v',1,10):(1511,2110),
 ('f39v',1,7):(1930,2335),('f76v',1,1):(2440,0),('f99r',0,1):(540,965),('f99r',1,1):(1110,0),('f99r',0,5):(540,0),('f99r',0,6):(505,0),('f99r',0,7):(480,0),('f99r',0,8):(492,1815),('f99r',0,9):(550,0),
 ('f99r',0,13):(0,830),('f99r',0,14):(0,1900),('f99r',0,15):(0,2080),('f99r',0,16):(0,1905),('f99r',0,17):(0,1900),('f99r',0,18):(0,1100)}
if os.environ.get('LOTE')=='2': from img_lote2 import LIM
def unidades():
    """un registro por trozo de renglon: signos, si hay espacio antes (0 no,1 seguro,2 dudoso), tira enderezada"""
    T=lineas_txt();R=[]
    for p,(im,b,L) in todas().items():
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);m=cv2.GaussianBlur(g,(0,0),30);D=m-g;D=np.clip(D/np.percentile(D[b],60),0,1.3);H,W=g.shape
        if p=='f99r': L=L+[(1,)+L[0][1:]] # agujero del pergamino en el renglon 1
        for tr,n,xs,ys,l,r in L:
            num,tz=T[p][n-1];
            if tr>=len(tz): continue
            ws=tz[tr];lm=LIM.get((p,tr,n),(0,0));x0,x1=int(lm[0] or max(0,l-25)),int(lm[1] or min(W-1,r+35));X=np.arange(x0,x1);Y=np.interp(X,xs,ys)
            rr=np.arange(-CEN,DN+40)[:,None];my=(Y[None]+rr).astype(np.float32);mx=np.broadcast_to(X[None],my.shape).astype(np.float32)
            st=cv2.remap(D,mx,my,cv2.INTER_LINEAR);bi=cv2.remap(b.astype(np.float32),mx,my,cv2.INTER_NEAREST)>.5
            G=[];E=[];B=0
            for w,d in ws:
                if w=='|': B=1;continue
                for j,c in enumerate(w): G.append(c if c in ANCHO else '?');E.append((3 if B or not G[1:] else 2 if d else 1) if j==0 else 0);B=0
            R.append(dict(p=p,n=n,tr=tr,num=num,G=G,E=E,x0=x0,Y=Y,st=st,bi=bi,ws=ws))
    return R
def extension(u):
    """primera y ultima columna de texto, por tinta en el cuerpo"""
    c=u['bi'][CEN-14:CEN+14].sum(0)>1;c=np.convolve(c,np.ones(90)/90,'same')>.18;i=np.flatnonzero(c)
    return (i[0],i[-1]) if len(i) else (0,len(c)-1)
def rasgos(u,f):
    st=u['st'];w=int(st.shape[1]*f/PASO);st=.4*st+.6*u['bi'].astype(np.float32);a=cv2.resize(cv2.GaussianBlur(st,(0,0),1.),(w,int(st.shape[0]*f)),interpolation=cv2.INTER_AREA);c=int(CEN*f);assert c>=UP;a=a[c-UP:c+DN]
    if a.shape[0]<UP+DN: a=np.pad(a,((0,UP+DN-a.shape[0]),(0,0)))
    k=a[:(UP+DN)//4*4].reshape((UP+DN)//4,4,w).mean(1);k=np.sqrt(k+.01);z=np.pad(k,((0,0),(3,3)),mode='edge');return np.concatenate([z[:,:-6],z[:,3:-3],z[:,6:]]).T
NE=lambda c:max(3,int(round(ANCHO.get(c,1)*7)))
def vacias(u,f):
    """por columna reducida: filas con tinta en el cuerpo y en cuerpo+astas"""
    w=int(u['st'].shape[1]*f/PASO);c=CEN;b=u['bi'].astype(np.float32);z=lambda a:cv2.resize(a[None],(w,1),interpolation=cv2.INTER_AREA)[0]
    return np.stack([z(b[c-15:c+16].sum(0)),z(b[c-44:c+16].sum(0))],1)
def viterbi(F,G,M,Z):
    """estados: basura, (signo, blanco)*, basura"""
    mu,iv,ld=M['mu'],M['iv'],M['ld'];ix=M['ix'];seq=[ix['#'][0],ix['_'][0]];ini=[];tipo=[-1,-2]
    for j,c in enumerate(G):
        ini.append(len(seq));seq+=ix[c];tipo+=[j]*len(ix[c]);seq.append(ix['_'][0]);tipo.append(-2)
    seq.append(ix['#'][0]);tipo.append(-1);seq=np.array(seq);N=len(seq);T=len(F)
    U,inv=np.unique(seq,return_inverse=True);L=-.5*(((F[:,None]-mu[U][None])**2*iv[U][None]).sum(2)+ld[U][None]);L[:,U==0]-=8;L[:,U==1]-=2.*np.minimum(Z[:,:1],6);L[:,U>1]-=(5.*(Z[:,1:]<.5)+1.*(Z[:,:1]<.5));L=L[:,inv]
    # saltos: del ultimo estado de un signo al primero del siguiente (sin blanco)
    sk=np.full(N,-1);
    for j in ini[1:]: sk[j]=j-2
    hs=np.flatnonzero(sk>=0);dur=np.where(seq>1,1.2,.35);dur[[0,1,N-2,N-1]]=0 # blancos interiores: mismo coste por columna en todas las uniones
    d=np.full(N,-1e9);d[0]=L[0,0];d[1]=L[0,1];d[ini[0]]=L[0,ini[0]];B=np.zeros((T,N),np.int8);pb=np.log(.5)
    for t in range(1,T):
        a=d-dur;b=np.r_[-1e9,d[:-1]];c=np.full(N,-1e9);c[hs]=d[sk[hs]]
        q=np.stack([a,b,c]);k=q.argmax(0);d=q[k,np.arange(N)]+L[t];B[t]=k
    fin=[N-1,N-2,N-3];s=max(fin,key=lambda i:d[i]);sc=d[s];P=np.zeros(T,int)
    for t in range(T-1,-1,-1): P[t]=s;k=B[t,s];s=s if k==0 else s-1 if k==1 else sk[s]
    return sc,P,seq,np.array(tipo)
def _v(a):
    F,G,M,Z=a;sc,P,seq,tp=viterbi(F,G,M,Z);return sc,seq[P],tp[P]
def entrena(R,it=14,verb=True):
    f={};
    for p in FO:
        a=[(e[1]-e[0])/sum(ANCHO.get(c,1) for c in u['G']) for u in R if u['p']==p and len(u['G'])>12 for e in [extension(u)]];f[p]=30/np.median(a)
    Fs=[rasgos(u,f[u['p']]) for u in R];Zs=[vacias(u,f[u['p']]) for u in R];A=np.concatenate(Fs);m0=A.mean(0);C=np.cov((A-m0).T);w,V=np.linalg.eigh(C);V=V[:,::-1][:,:22]/np.sqrt(w[::-1][:22]+1e-3);V*=np.sqrt(w[::-1][:22]/w[::-1][0])**.5
    Fs=[(x-m0)@V for x in Fs];G0=np.concatenate(Fs);vg=G0.var(0)
    al=sorted({c for u in R for c in u['G']});ix={'#':[0],'_':[1]};k=2
    for c in al: ix[c]=list(range(k,k+NE(c)));k+=NE(c)
    # arranque plano: reparto proporcional de la extension con tinta
    asg=[]
    for u,F in zip(R,Fs):
        Zu=Zs[len(asg)];a,b=[int(e*f[u['p']]/PASO) for e in extension(u)];ti=np.flatnonzero((Zu[:,0]>.5)&(np.arange(len(F))>=a)&(np.arange(len(F))<=b+3))
        if len(ti)<2*len(u['G']): ti=np.arange(len(F))
        w=np.array([ANCHO.get(c,1) for c in u['G']]);t=np.r_[0,np.cumsum(w)]/w.sum()*len(ti);q=np.ones(len(F),int)
        for j,c in enumerate(u['G']):
            for z in range(int(t[j]),min(len(ti),int(t[j+1]))): q[ti[z]]=ix[c][min(NE(c)-1,int((z-t[j])/(t[j+1]-t[j])*NE(c)))]
        asg.append(q)
    M=dict(ix=ix,pb=0.)
    with Pool(8) as Po:
        for n in range(it):
            Q=np.concatenate(asg);cnt=np.bincount(Q,minlength=k).astype(float)
            mu=np.stack([np.bincount(Q,G0[:,j],minlength=k) for j in range(G0.shape[1])],1);v=np.stack([np.bincount(Q,G0[:,j]**2,minlength=k) for j in range(G0.shape[1])],1)
            mm=mu/np.maximum(cnt,1)[:,None];va=(v-cnt[:,None]*mm**2).sum(0)/cnt.sum();t=12.;mu=(mu+2*G0.mean(0))/(cnt+2)[:,None];vv=(np.maximum(v-cnt[:,None]*mm**2,0)+t*va)/(cnt+t)[:,None];vv=np.maximum(.4*vv+.6*va,.7*va)
            Zt=np.concatenate(Zs)
            if 1: # el blanco se inicia con columnas sin tinta
                q=G0[Zt[:,1]<.3];mu[1]=q.mean(0);vv[1]=np.maximum(.4*q.var(0)+.6*va,.7*va);mu[0]=G0.mean(0);vv[0]=vg*1.5
            M.update(mu=mu,iv=1/vv,ld=np.log(vv).sum(1),pb=1.5)
            r=Po.map(_v,[(F,u['G'],M,Z) for F,u,Z in zip(Fs,R,Zs)],8);asg=[x[1] for x in r]
            if verb: print(n,round(sum(x[0] for x in r)/len(G0),3),flush=True)
        # verificacion automatica: cada transcripcion contra las tiras de los renglones vecinos del mismo bloque
    for u,x,F in zip(R,r,Fs):
        sc,q,tp=x;fp=f[u['p']];u['seg']=[(int(np.flatnonzero(tp==j)[0]*PASO/fp),int((np.flatnonzero(tp==j)[-1]+1)*PASO/fp)) for j in range(len(u['G']))];u['sc']=sc/len(F)
        L=-.5*(((F-M['mu'][q])**2*M['iv'][q]).sum(1)+M['ld'][q]);u['gs']=[float(L[tp==j].mean()) for j in range(len(u['G']))]
    return M,f,Fs,Zs
if __name__=='__main__':
    R=unidades();print(len(R),'trozos',sum(len(u['G']) for u in R),'signos');M,f,Fs,Zs=entrena(R);print({k:round(v,2) for k,v in f.items()})
    pickle.dump((R,M,f,Fs,Zs),open(S+'al.pkl','wb'))
