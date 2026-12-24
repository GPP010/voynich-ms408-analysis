"""Pruebas selladas de la seccion 18: f58, control cruzado, atribucion de f58 y -m en Balnearia"""
from calibra18b import *
from multiprocessing import Pool
def vec(P,R,lam=None):
    if lam is None:
        e=sum(R.p(r,p)[0] for _,r,_,p,_ in P);lam=1-min(1,sum(g==0 for _,_,g,_,_ in P)/e)
    Q=[x for x in P if x[2]] if lam>=.9 else P
    m=medida(Q,R,1. if lam>=.9 else lam);return np.r_[m['th'],m['ga'],m['D'],m['h'],lam]
def renum(L,rg):return [L[k] for k in rg.integers(0,len(L),len(L))]
def hoja_boot(us,rg):return junta([us[k] for k in rg.integers(0,len(us),len(us))])
def boot(a):
    lo,hi,s=a;G=nombre();rg=np.random.default_rng(s)
    A=renum(junta(G[lo]),rg) if len(G[lo])==1 else hoja_boot(G[lo],rg);B=renum(junta(G[hi]),rg) if len(G[hi])==1 else hoja_boot(G[hi],rg)
    return a,vec(pals(A),Ref(pals(B)))
PAR=[('f58','M3B'),('f58','Q2'),('f58','Rec'),('A-G','Bot2'),('A-G','Rec'),('O-S','Bot2'),('O-S','Rec'),('Bot2','Baln')]
def muestra(v,B=None):
    j=np.r_[v[0],juntas(v[:NG])];n=['nadie']+NJ;o=j.argsort()[::-1][:7];f=lambda i:'' if B is None else ' (%.2f a %.2f)'%tuple(np.percentile(np.c_[B[:,:1],juntas(B[:,:NG])][:,i],(5,95)))
    return '  '.join(f'{n[i]} {j[i]:.2f}{f(i)}' for i in o)
# --- -m en Balnearia
def lin_m():
    G=nombre();o=[]
    for b in('Bot2','Baln'):
        for u in G[b]:
            for i,l in enumerate(u['L']):
                n=len(l['ws'])
                if n<3 or not ok(l['ws'][-1]):continue
                fin=i+1==len(u['L']) or u['L'][i+1]['page']!=l['page'] or u['L'][i+1]['ini']
                o.append(dict(b=b=='Baln',pg=l['page'],fol=l['fol'],hoja=u['u'][0],w=l['ws'][-1],n=n,g=sum(map(len,l['ws'][:-1])),dib='|' in l['sep'],fin=fin,ini=l['ini'],l=l))
    return o
def logit(X,y,R=.01):
    b=np.zeros(X.shape[1])
    for _ in range(30):p=1/(1+np.exp(-X@b));b+=np.clip(np.linalg.solve((X*(p*(1-p))[:,None]).T@X+R*np.eye(len(b)),X.T@(y-p)-R*b),-2,2)
    return b
FZ=['m','y','l','r','n','s','d','o','otro']
def fz(w):return FZ.index(w[-1]) if w[-1] in FZ else 8
def fits(O):
    b=np.array([x['b'] for x in O],float);y=np.array([x['w'][-1]=='m' for x in O],float);z=lambda v:(np.array(v,float)-np.mean(v))/(np.std(v)+1e-9)
    n,g=z([x['n'] for x in O]),z([x['g'] for x in O]);X=np.stack([np.ones(len(b)),b,n,n*n,g,g*g]+[np.array([x[k] for x in O],float) for k in('dib','fin','ini')],1);a=logit(X[:,:2],y)[1];c=logit(X,y)[1]
    F=np.zeros((2,9));I=np.zeros((2,9))
    for x in O:
        F[int(x['b']),fz(x['w'])]+=1
        for w in x['l']['ws'][1:-1]:
            if ok(w):I[int(x['b']),fz(w)]+=1
    F/=F.sum(1)[:,None];I/=I.sum(1)[:,None];E=F-I;dd=E[1]-E[0];return np.r_[a,c,1-c/a,F.ravel(),dd,dd/-dd[0]]
def bm(s):
    O=lin_m();rg=np.random.default_rng(s);g=defaultdict(list);[g[(x['b'],x['pg'])].append(x) for x in O];o=[]
    for b in(False,True):
        k=[q for q in g if q[0]==b];[o.extend(g[k[i]]) for i in rg.integers(0,len(k),len(k))]
    return fits(o)
if __name__=='__main__':
    G=nombre();u=umbrales();NB=400
    with Pool(8) as p:
        BB=defaultdict(list);[BB[a[:2]].append(v) for a,v in p.imap_unordered(boot,[(a,b,s) for a,b in PAR for s in range(NB)],chunksize=20)];MB=np.array(p.map(bm,range(NB),chunksize=10))
    print('== 1. Que ocupa el hueco de -edy (theta, IC90)')
    for a,b in PAR:
        v=vec(pals(junta(G[a])),Ref(pals(junta(G[b]))));B=np.array(BB[a,b]);q=lambda i:'%.2f (%.2f a %.2f)'%(v[i],*np.percentile(B[:,i],(5,95)))
        print(f'{a} frente a {b}: gamma {q(NG)}; D {v[NG+1]:.2f}; hueco {100*v[NG+2]:.1f} % de palabras; lambda {v[NG+3]:.2f}\n    {muestra(v,B)}')
        if (a,b)==('f58','M3B'):print('    VEREDICTO f58:',decide(v[:NG],v[NG],v[NG+1],u),'| remuestreos:',Counter(decide(x[:NG],x[NG],x[NG+1],u) for x in B).most_common(5))
    print('\n== 2. -m al cierre, mano 2 (Botanica B, Balnearia)');O=lin_m();f=fits(O);q=lambda i:'%.2f (%.2f a %.2f)'%(f[i],*np.percentile(MB[:,i],(5,95)))
    print('salto en log-razon sin ajustar',q(0),'; ajustado por maquetacion',q(1),'; parte explicada',q(2))
    F=f[3:21].reshape(2,9);print('ultimo signo del renglon, %');[print('  ',n,' '.join(f'{a}:{100*x:.1f}' for a,x in zip(FZ,F[i]))) for i,n in enumerate(('Bot2','Baln'))]
    print('cambio de (cierre - interior), puntos:',' '.join(f'{a}:{100*x:.1f}({100*l:.1f} a {100*h:.1f})' for a,x,l,h in zip(FZ,f[21:30],*np.percentile(MB[:,21:30],(5,95),0))));print('parte de la -m perdida que recoge cada final:',' '.join(f'{a}:{q(30+i)}' for i,a in enumerate(FZ) if i))
