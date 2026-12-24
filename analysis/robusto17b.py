"""EXPLORATORIO: ¿podria una escala unica dar por azar la ventaja de los bloques? Y ¿hay hojas con -edy intermedio? Salida r64.txt"""
import calibra17b as K
from escala17 import *
DD=K.DD;b=K.b;L=K.L;A=np.char.startswith(b,'A:');BL=np.array([b==x for x in('A:A-G','A:O-S','B:Bot2','B:Baln2','B:Rec3')]+[np.isin(b,['A:mano3','B:Bot3','B:Bot5','B:Texto2','B:Texto5','B:Rec?'])],float).T;TT=range(0,24,3)
def loo(x,y,w):
    H=(x*w[:,None]).T@x+1e-4*np.eye(x.shape[1]);I=np.linalg.inv(H);f=x@(I@(x.T@(w*y)));h=(x@I*x).sum(1)*w;return (w*((y-f)/(1-h))**2).sum()
def venta(D2,V,h):
    """variacion explicada por bloques menos la explicada por la escala, prediciendo cada hoja sin usarla"""
    o=np.zeros(4)
    for t in TT:
        w=V[t]/(1+T2[h]*V[t]);y=D2[t];u=np.ones(len(y));o+=[loo(u[:,None],y,w),loo(np.stack([u,L[t],L[t]**2],1),y,w),loo(BL,y,w),(w/V[t]).sum()]
    return (o[1]-o[2])/(o[0]-o[3]),(o[1]-o[2])
def s_(a):
    h,s=a;r=np.random.default_rng([s,5]);D0,V0=DD.delta(h,cual=(0,1,2));w=V0[0]/(1+T2[h]*V0[0]);X=np.stack([np.ones(len(b)),K.LT,K.LT**2],1);be=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@D0[0]);f=X@be;t2=max(.02,(w*(D0[0]-f)**2).sum()/w.sum()-np.average(1/V0[0],weights=w))
    X2=np.stack([np.ones(len(b)),K.LT+np.array([r.normal(0,K.Vb[x]) for x in b])],1);d=np.c_[X2,X2[:,1]**2]@be+r.normal(0,math.sqrt(t2),len(b));j,lo,_=DD.C[h];y=(r.random(len(j))<1/(1+np.exp(-(lo+d[DD.lu[j]])))).astype(float);return h,venta(*DD.delta(h,y),h)[1]
if __name__=='__main__':
    with Pool(9) as p:Q=p.map(s_,[(h,s) for h in('d_inicial','m_cierre') for s in range(400)],chunksize=5)
    for h in('d_inicial','m_cierre'):o=venta(*DD.delta(h),h);z=np.array([q[1] for q in Q if q[0]==h]);print(f"{h}: ventaja real de los bloques sobre la mejor escala (con curva) {100*o[0]:.0f} puntos; con escala unica simulada (misma dispersion entre hojas) la igualan {(z>=o[1]).sum()} de {len(z)}, p={(1+(z>=o[1]).sum())/(1+len(z)):.4f}")
    # -edy: hojas y medias hojas (folios) por tramos
    j,_,y=DD.C['edy'];r=[100*y[DD.lu[j]==i].mean() for i in range(DD.nu)];print('-edy por hoja, %%: maximo en A %.1f, minimo en B %.1f'%(max(np.array(r)[A]),min(np.array(r)[~A])))
    F=defaultdict(list)
    for i,u in enumerate(DD.U):
        for l in u['L']:F[l['fol'],u['lang'],u['mano']]+=[w for w in l['ws'][1:-1] if ok(w)]
    q=sorted((100*np.mean([w.endswith('edy') for w in v]),k) for k,v in F.items() if len(v)>=60);print('-edy % por folio, los mas altos de A:',[(round(a,1),k) for a,k in q if k[1]=='A'][-5:],'| los mas bajos de B:',[(round(a,1),k) for a,k in q if k[1]=='B'][:8]);print('f58, terminaciones:',Counter(w[-2:] for k,v in F.items() if k[0]=='f58' for w in v).most_common(12))
    # el mismo eje sin ninguna palabra en -edy: ¿sigue lleno el camino?
    from corre17 import nedy
    D1=Dat(entra=nedy,NP=30);l=np.array([D1.eje(t)[0] for t in range(30)]).mean(0);print('eje sin palabras en -edy, por bloque: '+' | '.join(f"{x} {l[b==x].mean():+.2f} ({l[b==x].min():+.2f} a {l[b==x].max():+.2f})" for x in('A:A-G','A:O-S','A:mano3','B:Bot2','B:Bot3','B:Texto2','B:Rec3','B:Baln2')));o=np.sort(l);k=np.argsort(l);i=np.argmax(np.diff(o));print('mayor hueco del eje sin -edy: %.2f, entre %s y %s'%(np.diff(o)[i],D1.U[k[i]]['u'][0],D1.U[k[i+1]]['u'][0]));o=np.sort(L.mean(0));k=np.argsort(L.mean(0));i=np.argmax(np.diff(o));print('mayor hueco del eje completo: %.2f, entre %s y %s'%(np.diff(o)[i],DD.U[k[i]]['u'][0],DD.U[k[i+1]]['u'][0]))
