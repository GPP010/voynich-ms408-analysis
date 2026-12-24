"""EXPLORATORIO (seccion 12). Medidas nuevas en cada espacio: franja alta, voladizo, distancia entre tintas y entre centros de cuerpo.
Uso: LOTE= / LOTE=2. Escribe alta.pkl y una lamina de control au_alta.png"""
from img_alinea import *
from voy import load
R,J,Z,med=pickle.load(open(S+'hu.pkl','rb'));ME={k.page:(k.lang,k.hand) for k in load()[0]}
JU={}
for q in J:JU.setdefault(q['u'],[]).append(q)
def medidas(iu,vis=None):
    u=R[iu];a,z=Z[u['p']];b=u['bi'];H,W=b.shape;hc=z-a+1;o=u['oy'];cols=np.arange(W)
    rr=np.arange(-CEN+6,H-CEN-6);T=b[np.clip(CEN+rr[:,None]+o[None],0,H-1),cols[None]];r0=int(np.flatnonzero(rr==a)[0]);r1=r0+hc           # tira enderezada, cuerpo = [r0,r1)
    al=slice(max(0,int(r0-2.6*hc)),int(round(r0-.35*hc)));baja=int(r1+.9*hc)
    n,L=cv2.connectedComponents(cv2.morphologyEx(T.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),connectivity=8)
    qs=JU[iu];xs=[q['x'] for q in qs];sg=u['seg'];lim=[max(0,sg[0][0]-5)]+xs+[min(W-1,sg[-1][1]+5)];out=[]
    for q in qs:
        if q['e'] not in(1,2) or q['malo'] or '?' in(q['a'],q['b']):continue
        j=q['j'];x=q['x'];l,r=lim[j-1],lim[j+1];l3=lim[max(0,j-3)];B=T[r0:r1];nu=slice(r0+hc//4,r1-hc//4)
        ex=lambda s,e,f=slice(r0,r1):(lambda k:(s+k[0],s+k[-1]) if len(k) else (np.nan,np.nan))(np.flatnonzero(T[f,s:e].any(0)))
        P=ex(l,x);N=ex(x+1,r+1)
        # tinta unida al cuerpo de la letra siguiente / de las tres letras anteriores (descarta las colas del renglon de arriba)
        de=np.setdiff1d(np.unique(L[r0:r1,x+1:r+1][T[r0:r1,x+1:r+1]]),[0]);iz=np.setdiff1d(np.unique(L[r0:r1,l3:x+1][T[r0:r1,l3:x+1]]),[0])
        ambos=np.intersect1d(de,iz);c0=max(0,x-int(1.5*q['W']));c1=min(W,r+1)
        D=np.zeros_like(T);D[:,c0:c1]=np.isin(L[:,c0:c1],np.setdiff1d(de,ambos))&T[:,c0:c1];I=np.zeros_like(T);I[:,l3:c1]=np.isin(L[:,l3:c1],np.setdiff1d(iz,ambos))&T[:,l3:c1]
        if len(ambos): D[:,x+1:c1]|=(np.isin(L[:,x+1:c1],ambos)&T[:,x+1:c1]);I[:,l3:x+1]|=(np.isin(L[:,l3:x+1],ambos)&T[:,l3:x+1])
        h=np.flatnonzero(D[al].any(0));alto=np.flatnonzero(D[:r0].any(1));NH=h[0] if len(h) and D[al].sum()>=12 else np.nan;sube=(r0-alto[0])/hc if len(alto) else 0.
        # colas del renglon de arriba pegadas a la horca: se corta donde la tinta alta se aleja del asta mas de lo que permite un signo
        if NH==NH:
            nb0=np.flatnonzero(D[nu].any(0));
            if len(nb0) and (nb0[0]-NH)/q['W']>1.05:
                D2=D.copy();D2[:max(0,int(r0-1.55*hc))]=False;L2=cv2.connectedComponents(D2.astype(np.uint8),connectivity=8)[1];k2=np.setdiff1d(np.unique(L2[r0:r1]),[0]);D2&=np.isin(L2,k2);h=np.flatnonzero(D2[al].any(0));NH=h[0] if len(h) else np.nan;D=D2
                if NH==NH and (nb0[0]-NH)/q['W']>1.05:NH=np.nan
        nb=np.flatnonzero(D[nu].any(0));NB=nb[0] if len(nb) else np.nan;pi=np.flatnonzero(I[r0:r1].any(0));PB=pi[-1] if len(pi) else np.nan
        ph=np.flatnonzero(I[al].any(0));PH=ph[-1] if len(ph) else np.nan
        g=[]                                                                        # franja alta fila a fila, tinta de las tres letras anteriores
        for y in range(al.start,al.stop):
            A=np.flatnonzero(I[y]);C=np.flatnonzero(D[y])
            if len(A) and len(C):g.append(C[0]-A[-1]-1)
        if I.any() and D.any():
            f=slice(al.start,baja);dt=cv2.distanceTransform((~I[f,l3:c1]).astype(np.uint8),cv2.DIST_L2,5);eu=float(dt[D[f,l3:c1]].min()) if D[f,l3:c1].any() else np.nan
        else: eu=np.nan
        w=''.join(u['G'][j:q['nw']]);k=q['W'];pw=j-1
        while pw>0 and u['E'][pw]==0:pw-=1
        out.append(dict(p=q['p'],n=q['n'],tr=q['tr'],u=iu,j=j,a=q['a'],b=q['b'],e=q['e'],x=x,W=k,w=w,ant=''.join(u['G'][pw:j]),lang=ME[q['p']][0],mano=ME[q['p']][1],pos=j/len(u['G']),
          Dnuc=q['Dnuc']/k,Dmin=q['Dmin']/k,Dtot=q.get('Dtot',np.nan)/k,alta_f=(max(0,min(g))/k if g else np.nan),alta_p=(NH-PB-1)/k,vol=(NB-NH)/k,euc=max(0,eu-1)/k,cen=((N[0]+N[1])/2-(P[0]+P[1])/2)/k,anP=(P[1]-P[0]+1)/k,anN=(N[1]-N[0]+1)/k,caja=(NB-PB-1)/k,sube=sube,altoP=len(ph)>0 and I[al][:,l:x+1].sum()>=12))
        if vis is not None and (iu,j) in vis:
            v=np.full(T.shape+(3,),255,np.uint8);v[T]=(205,205,205);v[I]=(200,110,30);v[D]=(40,40,200)
            for y in(r0,r1-1,al.start,al.stop):v[y,::3]=(120,170,120) if y in(r0,r1-1) else (0,160,230)
            for c,cc in((NH,(0,140,255)),(NB,(180,0,180)),(PB,(0,120,0))):
                if c==c:v[:,int(c)]=cc
            c=v[:,max(0,x-85):x+85];c=cv2.copyMakeBorder(c,0,0,0,170-c.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255));c=cv2.resize(c,None,fx=1.7,fy=1.7,interpolation=cv2.INTER_NEAREST);t=np.full((24,c.shape[1],3),255,np.uint8);cv2.putText(t,f"{q['p']} r{q['n']} {out[-1]['ant'][-3:]}|{w[:4]} nuc{out[-1]['Dnuc']:.2f} alt{out[-1]['alta_p']:.2f} vol{out[-1]['vol']:.2f}",(2,17),0,.42,(0,0,0),1,cv2.LINE_AA);vis[iu,j]=np.vstack([t,c])
    return out
if __name__=='__main__':
    O=[z for iu in sorted(JU) for z in medidas(iu)];pickle.dump(O,open(S+'alta.pkl','wb'));print(len(O),'espacios; sin voladizo medible en k,t,p,f:',sum(z['vol']!=z['vol'] for z in O if z['b'] in 'ktpf'),'de',sum(z['b'] in 'ktpf' for z in O))
    for b in 'ktpfTKPFlqdoaCSysr':
        z=[q for q in O if q['b']==b]
        if z:print(b,len(z),'con tinta alta %.0f%%'%(100*np.mean([q['vol']==q['vol'] for q in z])),'sube (cuerpos) mediana %.2f'%np.median([q['sube'] for q in z]),*[f"{m} {np.nanmedian([q[m] for q in z]):.2f}" for m in('Dnuc','caja','alta_p','vol','cen','anN')])
    rg=np.random.default_rng(12);V={}
    for g,n in(('k',6),('t',4),('pf',3),('TKPF',3),('l',4),('d',3),('q',3),('o',2),('CS',2)):
        z=[q for q in O if q['b'] in g and q['a'] in 'ynr'];[V.__setitem__((z[i]['u'],z[i]['j']),None) for i in rg.choice(len(z),n,replace=False)]
    for iu in {k[0] for k in V}:medidas(iu,V)
    c=list(V.values());c=[x for x in c if x is not None];h=max(x.shape[0] for x in c);f=[np.hstack([cv2.copyMakeBorder(x,0,8,0,8,cv2.BORDER_CONSTANT,value=(255,255,255)) for x in c[i:i+6]]) for i in range(0,len(c)//6*6,6)];cv2.imwrite(S+'au_alta.png',np.vstack(f));print(np.vstack(f).shape)
