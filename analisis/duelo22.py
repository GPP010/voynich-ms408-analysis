"""Seccion 22, parte 3: generador con enlace aprendido (tabla final -> comienzo) y comienzo de renglon sin palabra delante. Todo se aprende en los pliegos de ajuste."""
from duelo21 import *
from corre20b import desv,puntos
from comienzo22 import fina,KF
CONS='lrnm'
def pares_tr(L):return [(l['ws'][i-1][-1],l['ws'][i][0],l['ws'][i]) for l in L for i in range(1,len(l['ws'])) if ok(l['ws'][i-1]) and ok(l['ws'][i]) and not l['du'][i]]
def tabla22(L,ncel=None,K=2.):
    """log visto/esperado de cada pareja (final, comienzo) dentro del renglon, y la fila 'C' (tras consonante). ncel: solo las casillas que mas falta hacen (la fila 'C' cuesta aparte)"""
    X=[(a,b) for a,b,_ in pares_tr(L)];O=Counter(X);A=Counter(a for a,_ in X);B=Counter(b for _,b in X);n=len(X);E={(a,b):A[a]*B[b]/n for a in A for b in B};S={k:math.log((O[k]+K)/(e+K)) for k,e in E.items()}
    if ncel is not None:q=lambda k:2*(O[k]*math.log((O[k]+1e-9)/(E[k]+1e-9))-(O[k]-E[k]));V=set(sorted(S,key=q,reverse=True)[:ncel]);S={k:s for k,s in S.items() if k in V}
    c=sum(A[a] for a in CONS);filaC={b:math.log((sum(O[a,b] for a in CONS)+K)/(c*B[b]/n+K)) for b in B};return S,filaC,len(S)
def regla22(L,base):
    """regla izquierda ampliada doble; base 'todo' = palabras interiores; 'cons' = solo las que siguen a l, r, n, m"""
    if base=='todo':return regla_amp(L,True)
    W=[l['ws'][i] for l in L for i in range(1,len(l['ws'])-1) if ok(l['ws'][i-1]) and ok(l['ws'][i]) and l['ws'][i-1][-1] in CONS]
    return regla_amp([dict(ini=False,ws=[l['ws'][0]]) for l in L if not l['ini']]+[dict(ini=True,ws=['x']+W+['x'])],True)
def pesos_ini(L):
    """tope: un peso por clase fina de comienzo (29 por bloque)"""
    f=Counter(fina(l['ws'][0]) for l in L if not l['ini'] and ok(l['ws'][0]));i=Counter(fina(w) for l in L for w in l['ws'][1:-1] if ok(w));a,b=sum(f.values()),sum(i.values());return {k:((f[k]+.5)/(a+14))/((i[k]+.5)/(b+14)) for k in KF}
def haz22(m,v,k_,seed,donde='prueba',npar=None,ncel=None,s=1.,ini='cons',lam=0.):
    """m: 'P' o 'V'. ini: 'libre' (comienzo sin mas que la regla izquierda), 'cons' (como tras consonante, y regla izquierda medida sobre esa base), 'tabla' (tope). lam: fuerza del enlace con el final del renglon anterior del mismo parrafo"""
    tr,te=lados(v,k_);ot=lados('B' if v=='A' else 'A',k_)[0];L=te if donde=='prueba' else tr;r=random.Random(f'22{m}{v}{k_}{seed}{donde}');b=bloquea(tr);S,FC,_=tabla22(tr,ncel);out=[None]*len(L);FI=interior(tr)
    if m=='P':M=Comp(interior(tr)+interior(ot))
    G={}
    for x in b:
        W=interior(b[x])
        if m=='P':phi=pesos_n(M,W,npar) if npar!=0 else None;uno=lambda phi=phi:M.saca(r,phi)
        else:uno=lambda W=W:r.choice(W)
        G[x]=(uno,None if ini=='tabla' else regla22(b[x],'cons' if ini=='cons' else 'todo'),pesos_ini(b[x]) if ini=='tabla' else None)
    def saca(uno,g,mx):
        for _ in range(80):
            w=uno()
            if r.random()*mx<g(w):return w
        return w
    B_={c for _,c in S}|set(FC);mxa={}
    def tras(a,q):
        if (a,q) not in mxa:mxa[a,q]=max([math.exp(q*S.get((a,c),0.)) for c in B_]+[1e-9])
        return (lambda w:math.exp(q*S.get((a,w[0]),0.))),mxa[a,q]
    mxC=max(math.exp(s*z) for z in FC.values());ant=None
    for i,l in enumerate(L):
        uno,RI,PI=G[blk(l)];x=[]
        for j in range(len(l['ws'])):
            if j:g,mx=tras(x[-1][-1],s);w=saca(uno,g,mx)
            elif l['ini']:w=uno()
            else:
                pa=ant[1] if lam and ant and ant[0]==l['page'] else None;h,hm=tras(pa,lam) if pa else ((lambda w:1.),1.)
                if ini=='tabla':w=saca(uno,lambda w:PI[fina(w)]*h(w),max(PI.values())*hm)
                elif ini=='cons':w=saca(uno,lambda w:math.exp(s*FC.get(w[0],0.))*h(w),mxC*hm)
                else:w=saca(uno,h,hm)
                if RI:w=pon_amp(w,RI,r)
            x.append(w)
        out[i]=dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=x,du=[False]*len(x));ant=(l['page'],x[-1][-1])
    for x in b:cierra([a for a,l in zip(out,L) if blk(l)==x],tasas_cierre(b[x]),r,1)
    return out
REJ=(0.,.5,.75,1.,1.25,1.5)
FAM22={'Pt libre':dict(m='P',ini='libre'),'Pt cons':dict(m='P'),'Pt tabla':dict(m='P',ini='tabla'),'P20 cons':dict(m='P',npar=20,ncel=20),'V libre':dict(m='V',ini='libre'),'V cons':dict(m='V')}
NOM22={'Pt libre':'Piezas: enlace aprendido, comienzo libre','Pt cons':'Piezas: enlace + comienzo sin palabra delante','Pt tabla':'Piezas: enlace + pesos de comienzo por clase (tope)','P20 cons':'Piezas parca: 20 pesos + 20 casillas de enlace','V libre':'Barajado: enlace aprendido, comienzo libre','V cons':'Barajado: enlace + comienzo sin palabra delante'}
def perfil22(L):
    """puntos de cambio de cada clase fina al comienzo de renglon frente al interior, en A y B"""
    o=[]
    for v in(('H1','P1'),('H2','B2','S3')):S=[l for l in L if l['sec'] in v and len(l['ws'])>=4];f=Counter(fina(l['ws'][0]) for l in S if not l['ini'] and ok(l['ws'][0]));i=Counter(fina(w) for l in S for w in l['ws'][1:-1] if ok(w));a,b=sum(f.values()),sum(i.values());o.append([100*(f[k]/a-i[k]/b) for k in KF])
    return np.array(o)
def _aj(a):
    n,v,k,s=a;p=dict(FAM22[n]);m=p.pop('m');L=haz22(m,v,k,0,'ajuste',s=s,**p);o=haz22(m,'B' if v=='A' else 'A',k,0,'ajuste',s=s,**p);Z=[L,o] if v=='A' else [o,L];return a,todo(*Z,0)
def _fi(a):
    n,sd,par,lam=a;p=dict(FAM22[n]);m=p.pop('m');Z=[sum((haz22(m,v,k,sd,s=par[v,k],lam=lam,**p) for k in range(3)),[]) for v in 'AB'];M=medir20(Z,sd);M['_perfil']=perfil22(Z[0]+Z[1]);return n,sd,M
