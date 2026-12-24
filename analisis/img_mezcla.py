"""EXPLORATORIO: una campana frente a mezcla, con control positivo; y comparacion directa por letra siguiente."""
from img_parejas import *
from math import lgamma
lse=lambda a:np.logaddexp.reduce(a,axis=0);N_=lambda x,m,s:-.5*((x-m)/s)**2-np.log(s)-.9189385
def una(x):return N_(x,x.mean(),x.std()).sum()
def gam(x,c=-.6):
    """gamma desplazada (una sola poblacion con cola): maximo por rejilla de forma"""
    y=x-c;y=np.maximum(y,1e-3);b=-1e18
    for k in np.exp(np.linspace(0,5,120)):
        t=y.mean()/k;b=max(b,((k-1)*np.log(y)-y/t-k*np.log(t)-lgamma(k)).sum())
    return b
def dos(x,it=150):
    b=(-1e18,None)
    for p in(.2,.4,.6,.8):
        c=np.quantile(x,p);m=np.array([x[x<=c].mean(),x[x>c].mean()]);s=np.array([x.std()*.6]*2);w=np.array([p,1-p])
        for _ in range(it):
            L=np.log(w)[:,None]+np.stack([N_(x,m[i],s[i]) for i in(0,1)]);t=np.exp(L-lse(L));n=t.sum(1)+1e-9;w=n/len(x);m=(t@x)/n;s=np.sqrt(np.maximum((t*(x[None]-m[:,None])**2).sum(1)/n,.05**2))
        l=lse(np.log(w)[:,None]+np.stack([N_(x,m[i],s[i]) for i in(0,1)])).sum()
        if l>b[0]:b=(l,(w,m,s))
    return b
def kde(r,x,h=None):
    h=h or .9*min(r.std(),(np.quantile(r,.75)-np.quantile(r,.25))/1.34)*len(r)**-.2;h=max(h,.05);return lse(N_(x[None],r[:,None],h))-np.log(len(r))
def refs(x,f0,f1):
    """mezcla de las dos poblaciones de referencia: p cerca de intra, 1-p cerca de firme"""
    a,b=kde(f0,x),kde(f1,x);P=np.linspace(.001,.999,200);l=[np.logaddexp(np.log(p)+a,np.log(1-p)+b).sum() for p in P];i=int(np.argmax(l));return l[i],P[i]
def desp(x,f1):
    D=np.linspace(-1,.3,66);l=[kde(f1+d,x).sum() for d in D];i=int(np.argmax(l));return l[i],D[i]
def picos(x,h):
    t=np.linspace(x.min()-3*h,x.max()+3*h,240);y=np.exp(-.5*((t[:,None]-x[None])/h)**2).sum(1);return int(((y[1:-1]>y[:-2])&(y[1:-1]>=y[2:])).sum())
def silver(x,nb=300):
    """Silverman: H0 una sola cresta; devuelve p"""
    lo,hi=.01,1.5
    for _ in range(18):
        m=(lo+hi)/2
        if picos(x,m)>1:lo=m
        else:hi=m
    h=hi;c=0;s=np.sqrt(1+h*h/x.var())
    for _ in range(nb):
        y=rg.choice(x,len(x));y=x.mean()+(y-x.mean()+h*rg.standard_normal(len(x)))/s;c+=picos(y,h)>1
    return (c+1)/(nb+1)
def ks(x,F):
    s=np.sort(x);g=F(s);n=len(s);return max((np.arange(1,n+1)/n-g).max(),(g-np.arange(n)/n).max())
def informe(t,x,f0,f1,gof=True):
    n=len(x);l1,lg=una(x),gam(x);l2,(w,m,s)=dos(x);lr,p=refs(x,f0,f1);ld,de=desp(x,f1);b=lambda l,k:k*np.log(n)-2*l;B=dict(normal=b(l1,2),gamma=b(lg,2),dos=b(l2,5),refs=b(lr,1),firme_despl=b(ld,1));mi=min(B.values())
    print(f"{t} n={n} media {x.mean():.2f} | dBIC",{k:round(v-mi,1) for k,v in B.items()},f"| dos campanas: {w[0]:.0%} en {m[0]:.2f}±{s[0]:.2f}, {w[1]:.0%} en {m[1]:.2f}±{s[1]:.2f} | refs: {p:.0%} intra | firme desplazado {de:+.2f} | Silverman p {silver(x):.3f}",end='')
    if gof:
        sim=np.where(rg.random(20000)<p,rg.choice(f0,20000)+rg.normal(0,.05,20000),rg.choice(f1,20000)+rg.normal(0,.05,20000));sim.sort();F=lambda z:np.searchsorted(sim,z)/len(sim);o=ks(x,F);q=np.mean([ks(rg.choice(sim,n),F)>=o for _ in range(500)]);print(f" | ajuste a la mezcla de referencias: KS {o:.2f} p {q:.3f}")
    else: print()
if __name__=='__main__':
    ba={k:np.mean([q['g'] for q in ok if q['k']==k and q['e']==0 and id(q) not in MAL]) for k in PA};br={c:np.mean([q['g'] for q in ok if q['b']==c and q['e']==0]) for c in 'oCS'}
    d=[q for q in ok if q['k'] in PA and q['e']>0];iw=[q for q in ok if q['k'] in PA and q['e']==0 and id(q) not in MAL];nd=Counter(q['k'] for q in d);ni=Counter(q['k'] for q in iw)
    X=np.array([q['g']-ba[q['k']] for q in d]);w=np.array([nd[q['k']]/ni[q['k']] for q in iw]);f0=rg.choice([q['g']-ba[q['k']] for q in iw],600,p=w/w.sum());f1=np.array([q['g']-br[q['b']] for q in ok if q['c']=='firme' and q['b'] in br])
    print('referencias: intra 0 ±%.2f | firme %.2f ±%.2f'%(f0.std(),f1.mean(),f1.std()))
    informe('DEBILES (incremento)',X,f0,f1);informe('  solo seguros',np.array([q['g']-ba[q['k']] for q in d if q['e']==1]),f0,f1);informe('  solo r|a',np.array([q['g']-ba['ra'] for q in d if q['k']=='ra']),f0,f1);informe('  sin r|a',np.array([q['g']-ba[q['k']] for q in d if q['k']!='ra']),f0,f1)
    informe('FIRMES (contraste)',f1,f0,f1,False)
    al=[q for q in ok if q['k'] in PA and id(q) not in MAL]
    informe('r.a y s.a, con y sin espacio transcrito',np.array([q['g'] for q in al if q['k'] in('ra','sa')]),f0+.42,f1+.42,False);informe('l.a y l.k, idem',np.array([q['g'] for q in al if q['k'] in('la','lk')]),f0+.3,f1+.3,False)
    # control positivo: mezcla autentica con la misma n
    r={k:0 for k in('silver','dos<normal,gamma','refs mejor')};M=100
    for _ in range(M):
        x=np.r_[rg.choice(f0,97),rg.choice(f1,108)]+rg.normal(0,.03,205);n=205;b=lambda l,k:k*np.log(n)-2*l;u=min(b(una(x),2),b(gam(x),2),b(desp(x,f1)[0],1));r['silver']+=silver(x,60)<.05;r['dos<normal,gamma']+=b(dos(x,60)[0],5)<u;r['refs mejor']+=b(refs(x,f0,f1)[0],1)<u
    print('control positivo, mezcla real 47/53 con n=205: deteccion',{k:v/M for k,v in r.items()})
    for fr in(.1,.2,.3): print('potencia con',fr,'de intra:',np.mean([(lambda x:(1*np.log(205)-2*refs(x,f0,f1)[0])<min(2*np.log(205)-2*una(x),2*np.log(205)-2*gam(x)))(np.r_[rg.choice(f0,int(205*fr)),rg.choice(f1,205-int(205*fr))]+rg.normal(0,.03,205)) for _ in range(60)]).round(2))
    print('== comparacion directa: misma letra siguiente');G=lambda ks,s=ok:[q for q in s if q['e']>0 and q['k'] in ks]
    def cmp(t,A,B):
        by={};[by.setdefault(q['p'],{}).setdefault(q['n'],[]).append((q['g'],i)) for i,Q in enumerate((A,B)) for q in Q];o=[]
        for _ in range(2000):
            z=[v for L in by.values() for i in rg.integers(0,len(L),len(L)) for v in list(L.values())[i]];a=[g for g,i in z if i==0];b=[g for g,i in z if i==1]
            if a and b:o.append(np.mean(a)-np.mean(b))
        a,b=[np.array([q['g'] for q in Q]) for Q in(A,B)];print(f"{t}: {a.mean():.2f} (n {len(a)}, dudosos {np.mean([q['e']==2 for q in A]):.0%}) frente a {b.mean():.2f} (n {len(b)}, dudosos {np.mean([q['e']==2 for q in B]):.0%}) dif {a.mean()-b.mean():+.2f} [{np.percentile(o,2.5):+.2f},{np.percentile(o,97.5):+.2f}]")
    A1,A2=['ra','sa','la'],['na','ya','da'];se=[q for q in ok if q['e']==1]
    cmp('r,s,l|a frente a n,y,d|a',G(A1),G(A2));cmp('  solo seguros',G(A1,se),G(A2,se));cmp('l|k frente a y,r,n|k',G(['lk']),G(['yk','rk','nk']));cmp('  solo seguros',G(['lk'],se),G(['yk','rk','nk'],se));cmp('o|l frente a y,l,r|l',G(['ol']),G(['yl','ll','rl']))
    cmp('n,y|a frente a n,y|o',G(['na','ya']),G(['no','yo']));cmp('r,s,l|a frente a r,s,l|o',G(A1),G(['ro','so','lo']));cmp('y|k frente a y|o',G(['yk']),G(['yo']));cmp('r,s,l|a frente a firmes',G(A1),[q for q in ok if q['c']=='firme'])
    # base aditiva (izquierda+derecha) para debil y firme: corrige que la base firme ignoraba la letra izquierda
    I=[q for q in ok if q['e']==0 and id(q) not in MAL and q['g']<1];l=sorted({q['a'] for q in I});r=sorted({q['b'] for q in I});c=Counter((q['a'],q['b']) for q in I);AA=np.zeros((len(I)+len(l)+len(r),1+len(l)+len(r)));y=np.zeros(len(AA));mu=np.mean([q['g'] for q in I])
    for i,q in enumerate(I):AA[i,0]=AA[i,1+l.index(q['a'])]=AA[i,1+len(l)+r.index(q['b'])]=1;y[i]=q['g']-mu
    for i in range(len(l)+len(r)):AA[len(I)+i,1+i]=2
    co=np.linalg.lstsq(AA,y,rcond=None)[0];b=lambda q:mu+co[0]+co[1+l.index(q['a'])]+co[1+len(l)+r.index(q['b'])];fi=[q for q in ok if q['c']=='firme'];bd,bf=np.mean([b(q) for q in d]),np.mean([b(q) for q in fi]);D,F=np.mean([q['g']-b(q) for q in d]),np.mean([q['g']-b(q) for q in fi]);print(f'base aditiva: debil {bd:.2f}, firme {bf:.2f}; incrementos {D:.2f} y {F:.2f}; indice {D/F:.2f}; n intra con y a la izquierda',sum(q['a']=='y' for q in I),'con n',sum(q['a']=='n' for q in I))
    pickle.dump(dict(X=X,f0=f0,f1=f1),open(S+'mz.pkl','wb'))
