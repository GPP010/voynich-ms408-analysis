"""Hueco fisico en cada union de signos contiguos. No usa la categoria para nada: solo la copia a la salida."""
from img_alinea import *
def centra(u,tp):
    """correccion vertical suave: ajusta el perfil de filas de cada tramo al de la pagina"""
    b=u['bi'].astype(np.float32);W=b.shape[1];xs=np.arange(100,max(101,W-100),60);o=[]
    for x in xs:
        q=b[:,max(0,x-160):x+160].sum(1);c=[(q[CEN-26+k:CEN+27+k]*tp).sum()/np.sqrt((q[CEN-26+k:CEN+27+k]**2).sum()+1) for k in range(-10,11)];o.append(int(np.argmax(c))-10)
    o=cv2.blur(np.array(o,np.float32)[:,None],(1,3))[:,0];return np.round(np.interp(np.arange(W),xs,o)).astype(int)
def mide(R):
    J=[];ZON={}
    for p in FO:
        P=sum(u['bi'][CEN-26:CEN+27].mean(1) for u in R if u['p']==p);P=P/P.max();i=np.flatnonzero(P>.5);k=int(P.argmax());a=k
        while a>0 and P[a-1]>.5:a-=1
        z=k
        while z<52 and P[z+1]>.5:z+=1
        ZON[p]=(a-26,z-26,P-P.mean())
    for iu,u in enumerate(R):
        a,z,tp=ZON[u['p']];o=centra(u,tp);b=u['bi'];W=b.shape[1];rr=np.arange(a-3,z+1)  # -3 filas: mitad alta del cuerpo
        B=b[np.clip(CEN+rr[:,None]+o[None],0,b.shape[0]-1),np.arange(W)[None]];n=len(rr);hc=z-a+1;rt=np.arange(int(round(a-1.2*hc)),int(round(z+.8*hc))+1);BT=b[np.clip(CEN+rt[:,None]+o[None],0,b.shape[0]-1),np.arange(W)[None]];nuc=slice(n//4,n-n//4);col=B.sum(0);sg=u['seg'];ce=[(p+q)//2 for p,q in sg];sep=[]
        for j in range(1,len(sg)):
            l,r=ce[j-1],max(ce[j-1]+3,ce[j]);c=col[l:r+1];v=c==0
            if v.any():
                e=np.diff(np.r_[0,v.astype(int),0]);s0=np.flatnonzero(e==1);s1=np.flatnonzero(e==-1);k=(s1-s0).argmax();x=l+(s0[k]+s1[k]-1)//2;G=int((s1-s0)[k])
            else: x=l+int(np.flatnonzero(c==c.min()).mean());G=0
            sep.append((min(x,W-1),G))
        lim=[max(0,sg[0][0]-5)]+[x for x,_ in sep]+[min(W-1,sg[-1][1]+5)];an=[]
        for j in range(len(sg)):
            q=np.flatnonzero(B[:,lim[j]:lim[j+1]+1].sum(0));an.append(int(q[-1]-q[0]+1) if len(q) else 0)
        for j in range(1,len(sg)):
            x,G=sep[j-1];l,r=lim[j-1],lim[j+1];D=[]
            for y in range(n):
                L=np.flatnonzero(B[y,l:x+1]);Q=np.flatnonzero(B[y,x:r+1]);D.append(0 if B[y,x] else (x+Q[0])-(l+L[-1])-1 if len(L) and len(Q) else np.nan)
            D=np.array(D,float);ok=np.isfinite(D);dn=D[nuc]
            # altura completa del renglon: menor distancia fila a fila; 0 si un trazo cruza la columna de separacion
            if BT[:,x].any(): Dt=0.
            else:
                t=[(x+Q[0])-(l+L[-1])-1 for y in range(len(rt)) for L,Q in [(np.flatnonzero(BT[y,l:x+1]),np.flatnonzero(BT[y,x:r+1]))] if len(L) and len(Q)];Dt=float(max(0,min(t))) if t else np.nan
            J.append(dict(u=iu,p=u['p'],n=u['n'],tr=u['tr'],j=j,a=u['G'][j-1],b=u['G'][j],e=u['E'][j],x=x,G=G,Dtot=Dt,Dmin=float(D[ok].min()) if ok.any() else np.nan,Dnuc=float(np.median(dn[np.isfinite(dn)])) if np.isfinite(dn).any() else np.nan,sig=''.join(u['G'][j:j+5]),
              nw=next((i for i in range(j+1,len(u['E'])) if u['E'][i]),len(u['G']))))
        u['an']=an;u['oy']=o
    # ancho de referencia del renglon, corregido por composicion
    T={}
    for u in R:
        for c,w in zip(u['G'],u['an']):
            if w>2:T.setdefault(c,[]).append(w)
    md={c:np.median(v) for c,v in T.items()};med=float(np.mean([w for u in R for w in u['an'] if w>2]));ren={}
    for u in R: ren.setdefault((u['p'],u['n']),[]).extend(w/md[c] for c,w in zip(u['G'],u['an']) if w>2)
    for q in J:q['W']=float(np.median(ren[q['p'],q['n']])*med);q['H']=ZON[q['p']][1]-ZON[q['p']][0]+1
    sc=np.array([u['sc'] for u in R]);cor=np.quantile(sc,.05)
    for q in J:q['malo']=bool(R[q['u']]['sc']<cor)
    return J,{p:v[:2] for p,v in ZON.items()},med
if __name__=='__main__':
    R,M,f,Fs,Zs=pickle.load(open(S+'al.pkl','rb'));J,Z,med=mide(R);pickle.dump((R,J,Z,med),open(S+'hu.pkl','wb'));print('uniones',len(J),'cuerpo por folio',Z,'ancho medio de signo px',round(med,1),'sin medida',sum(np.isnan(q['Dmin']) for q in J),'en renglones excluidos',sum(q['malo'] for q in J))
