"""Sensibilidades selladas y, despues, exploracion: perillas, -edy, mano 2. Salida r62.txt"""
import escala17 as E
from escala17 import *
from corre17 import nedy,nol
_u=E.unidades
def prep2(nm):
    kw={};E.unidades=_u
    if nm=='mitades':kw=dict(corte=mitades)
    if nm=='rejilla EVA':kw=dict(corte=eva)
    if nm=='sin primeras lineas':
        def f():
            U=_u()
            for u in U:u['L']=[l for l in u['L'] if not l['ini']]
            return U
        E.unidades=f
    D_=Dat(**kw);E.unidades=_u;pB=D_.b=='B:Bot2' if nm=='polo Botanica B' else None;Z=[D_.eje(t,None,pB) for t in range(len(D_.part))];return D_,np.array([z[0] for z in Z]),np.array([z[1] for z in Z]).mean(0)[None].repeat(len(Z),0)
def sens(a):
    nm,h,m=a;D_,L,N=prep2(nm);D2,V=D_.delta(h);b=D_.b.copy();q=np.array([u['u'][0] for u in D_.U]);sg=np.sign(salto_ab(L,D2,V,b,T2[h]));k=np.ones(len(b),bool)
    if nm=='sin G3':k=q!='G3'
    if nm=='sin O-S':k=b!='A:O-S'
    return nm,h,m,prueba17(L[:,k],N[:,k],D2[:,k],V[:,k],b[k],m,T2[h],sg,600,300)
def quita(a):
    h,m,i=a;D_,L,N=prep2('');D2,V=D_.delta(h);k=np.arange(D_.nu)!=i;sg=np.sign(salto_ab(L,D2,V,D_.b,T2[h]));return h,m,D_.U[i]['u'][0],prueba17(L[:,k],N[:,k],D2[:,k],V[:,k],D_.b[k],m,T2[h],sg,300,20)
def dimensiones(sel,nm,NP=40):
    """componentes de las piezas sacados con una mitad de los renglones y comprobados en la otra: % de la variacion real que recoge cada uno. Azar: signos de hoja permutados en la segunda mitad"""
    D_=Dat(NP=NP);k=np.flatnonzero(sel(D_.b));rg=np.random.default_rng(1);R=[];Z=[]
    for t in range(NP):
        P,Q=D_.perfil(t,(0,1))[k],D_.perfil(t,(2,))[k];P=P-P.mean(0);Q=Q-Q.mean(0);U,S,Vt=np.linalg.svd(P,full_matrices=False);f=lambda Q:np.array([(P@v)@(Q@v) for v in Vt[:8]]);R.append(np.r_[f(Q),(P*Q).sum()]);Z.append(f(Q[rg.permutation(len(k))]))
    R=np.mean(R,0);z=np.percentile(Z,97.5,0)/math.sqrt(1);print(f"{nm:22} n={len(k)} % de la variacion real por componente:",' '.join(f"{100*x/R[-1]:.0f}{'*' if x>c else ''}" for x,c in zip(R[:8],z)))
def modelos(h):
    """prediccion de cada hoja sin usarla: error cuadratico ponderado, % de la variacion entre hojas que se acierta (descontado el muestreo)"""
    D_,L,N=prep2('');D2,V=D_.delta(h,cual=(2,));b=D_.b;A=np.char.startswith(b,'A:');o=defaultdict(list)
    for t in range(0,100,4):
        w=V[t]/(1+T2[h]*V[t]);y=D2[t];X=D_.perfil(t,(0,1));X=X-X.mean(0);U_,S_,Vt=np.linalg.svd(X,full_matrices=False);pc=U_[:,:4]*S_[:4]/S_[0];un=np.ones(len(y));l=L[t];bal=(b=='B:Baln2')*1.
        M={'media':[un],'A o B':[un,A],'escala':[un,l],'escala curva':[un,l,l**2],'bloques':[b==x for x in('A:A-G','A:O-S','B:Bot2','B:Baln2','B:Rec3')]+[np.isin(b,['A:mano3','B:Bot3','B:Bot5','B:Texto2','B:Texto5','B:Rec?'])],'2 componentes':[un,*pc[:,:2].T],'3 componentes':[un,*pc[:,:3].T],'4 componentes':[un,*pc.T]};M['bloques + escala']=M['bloques']+[l]
        for nm,x in M.items():
            x=np.array(x,float).T;e=0
            for i in range(len(y)):k=np.arange(len(y))!=i;W=w[k][:,None];B=np.linalg.solve((x[k]*W).T@x[k]+1e-4*np.eye(x.shape[1]),(x[k]*W).T@y[k]);e+=w[i]*(y[i]-x[i]@B)**2
            o[nm].append(e)
        o['ruido'].append((w/V[t]).sum())
    m0,ru=np.mean(o['media']),np.mean(o['ruido']);return h,{k:round(100*(1-(np.mean(v)-ru)/(m0-ru))) for k,v in o.items() if k!='ruido'}
if __name__=='__main__':
    SE=('sin G3','sin O-S','mitades','rejilla EVA','sin primeras lineas','polo Botanica B')
    with Pool(9) as p:
        A=p.map_async(sens,[(n,h,m) for n in SE for h in('d_inicial','m_cierre') for m in('bloques','A-G','mano2')],chunksize=1);B=p.map_async(quita,[(h,'bloques',i) for h in('d_inicial','m_cierre') for i in range(49)]+[('m_cierre','A-G',i) for i in range(22)],chunksize=2);C=p.map_async(modelos,HB);A,B,C=A.get(),B.get(),C.get()
    for n,h,m,q in A:print(f"{n:20} {h:10} {m:8} R={q['R']:+.2f} ({q['ic'][0]:+.2f} a {q['ic'][1]:+.2f}) p={q['p']:.3f}")
    for h,m in(('d_inicial','bloques'),('m_cierre','bloques'),('m_cierre','A-G')):z=[(q['p'],q['R'],n) for a,c,n,q in B if (a,c)==(h,m)];print('quitando una hoja:',h,m,'p entre %.3f (sin %s) y %.3f (sin %s); R de %.2f a %.2f'%(min(z)[0],min(z)[2],max(z)[0],max(z)[2],min(x[1] for x in z),max(x[1] for x in z)))
    print('\nPERILLAS. Prediccion de cada hoja sin usarla, % de la variacion real entre hojas');[print('  ',h,m) for h,m in C]
    dimensiones(lambda b:np.ones(len(b),bool),'todas');dimensiones(lambda b:np.char.startswith(b,'A:'),'A');dimensiones(lambda b:b=='A:A-G','A-G');dimensiones(lambda b:np.char.startswith(b,'B:'),'B')
    D_,L,N=prep2('');b=D_.b;print('\nmedias por bloque: eje, d-, -m, % -edy, % -ol')
    Y={h:D_.delta(h,cual=(0,1,2)) for h in HB}
    for x in('A:A-G','A:O-S','A:mano3','B:Bot2','B:Bot3','B:Bot5','B:Texto2','B:Texto5','B:Rec3','B:Rec?','B:Baln2'):
        k=b==x;r=[]
        for h in('edy','ol'):j,_,y=D_.C[h];r.append(100*y[k[D_.lu[j]]].mean())
        print(f"  {x:9} {L.mean(0)[k].mean():+.2f} d- {np.average(Y['d_inicial'][0][0][k],weights=Y['d_inicial'][1][0][k]):+.2f} -m {np.average(Y['m_cierre'][0][0][k],weights=Y['m_cierre'][1][0][k]):+.2f} edy {r[0]:.1f} ol {r[1]:.1f}")
    j,_,y=D_.C['edy'];print('  % -edy por hoja en orden del eje:',' '.join(f"{D_.U[i]['u'][0]}:{100*y[D_.lu[j]==i].mean():.0f}" for i in np.argsort(L.mean(0))))
    # d- y -m entre si dentro de bloques, y -m en A-G descontando palabras por renglon
    g=grupos(b,'bloques');rg=np.random.default_rng(0)
    def cr(a,c,g,W):
        s=lambda v:v-np.array([np.average(v[g==x],weights=W[g==x]) if x>=0 else 0 for x in g]);a,c=s(a),s(c);k=g>=0;return (W*a*c)[k].sum()/math.sqrt((W*a*a)[k].sum()*(W*c*c)[k].sum())
    for nm,mo in(('bloques','bloques'),('A-G','A-G'),('bloques B','bloques B')):
        g=grupos(b,mo);W=1/(1/Y['d_inicial'][1][0]+1/Y['m_cierre'][1][0]+.5);a,c=Y['d_inicial'][0][0],Y['m_cierre'][0][0];o=cr(a,c,g,W);z=[]
        for _ in range(3000):
            q=np.arange(len(b))
            for x in set(g[g>=0]):i=np.flatnonzero(g==x);q[i]=rg.permutation(i)
            z.append(cr(a,c[q],g,W))
        print(f'd- frente a -m dentro de {nm}: r={o:+.2f} p(dos colas)={np.mean(abs(np.array(z))>=abs(o)):.3f}')
    k=b=='A:A-G';pr=np.array([np.mean([len(l['ws']) for l in u['L']]) for u in D_.U]);po=np.array([orden()[u['fol'][0]] for u in D_.U],float);l=L.mean(0);y=Y['m_cierre'][0][0];w=Y['m_cierre'][1][0];w=w/(1+.25*w)
    def par(cs):
        X=np.stack([np.ones(k.sum())]+[c[k] for c in cs],1);W=w[k][:,None];rs=lambda v:v-X@np.linalg.lstsq((X*W).T@X,(X*W).T@v,rcond=None)[0];a,c=rs(l[k]),rs(y[k]);r=lambda c:(w[k]*a*c).sum()/math.sqrt((w[k]*a*a).sum()*(w[k]*c*c).sum());o=r(c);return o,np.mean([r(c[rg.permutation(len(c))])>=o for _ in range(3000)])
    print('-m y eje dentro de A-G, todos los renglones: r=%+.2f p=%.4f; descontando palabras por renglon r=%+.2f p=%.4f; y orden en el libro r=%+.2f p=%.4f'%(*par([]),*par([pr]),*par([pr,po])))
