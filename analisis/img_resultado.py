"""Fase 2: aplica el prerregistro a los huecos medidos."""
import pickle,numpy as np
from collections import Counter
from img_alinea import S
from img_audita import cat,DEB,FIR
R,J,Z,med=pickle.load(open(S+'hu.pkl','rb'));rg=np.random.default_rng(408);NB=2000
LEN={p:v for p,v in dict(f1v='A',f99r='A',f58v='A',f39v='B',f76v='B',f105v='B',f113v='B',f66r='B').items()}
MANO=dict(f1v=1,f99r=1,f58v=3,f39v=2,f76v=2,f105v=3,f113v=3,f66r=5)
for q in J: q['c']=cat(q);q['k']=q['a']+q['b']
def indice(Q,m,norm='W',boot='renglon',modo='par',nb=NB):
    """devuelve dict con medias, deltas, indice e IC. modo 'par': debil contra el mismo par; 'der': debil contra intra ante el mismo signo derecho, como el firme"""
    Q=[q for q in Q if q['c'] in('intra','debil','firme') and not q['malo'] and np.isfinite(q[m])];v=np.array([q[m]/q[norm] for q in Q])
    li=sorted({(q['p'],q['n']) for q in Q});ix={l:i for i,l in enumerate(li)};L=np.array([ix[q['p'],q['n']] for q in Q]);nL=len(li)
    pares=[a+b for a,b in sorted(DEB)];der=sorted({b for a,b in FIR}|{b for a,b in DEB})
    cols=[];T=lambda f:(np.bincount(L,v*f,nL),np.bincount(L,f.astype(float),nL))
    c=np.array([q['c'] for q in Q]);k=np.array([q['k'] for q in Q]);b=np.array([q['b'] for q in Q])
    kw=pares if modo=='par' else der;ref=k if modo=='par' else b
    A=[T((c=='debil')&(ref==z)) for z in kw]+[T((c=='intra')&(ref==z)) for z in kw]+[T((c=='firme')&(b==z)) for z in der]+[T((c=='intra')&(b==z)) for z in der]+[T(c=='intra')]
    X=np.array([a[0] for a in A]);N=np.array([a[1] for a in A]);pg=np.array([l[0] for l in li]);n1,n2=len(kw),len(der)
    def est(w):
        s=X@w;n=N@w;mu=s/np.maximum(n,1e-9);i=0
        dw,iw,fw,jw=slice(0,n1),slice(n1,2*n1),slice(2*n1,2*n1+n2),slice(2*n1+n2,2*n1+2*n2)
        nd,nf=n[dw].sum(0),n[fw].sum(0);D=s[dw].sum(0)/nd-(n[dw]*mu[iw]).sum(0)/nd;F=s[fw].sum(0)/nf-(n[fw]*mu[jw]).sum(0)/nf
        return np.array([s[-1]/n[-1],s[dw].sum(0)/nd,s[fw].sum(0)/nf,D,F,D/F])
    W=np.zeros((nL,nb))
    if boot=='renglon':
        for p in sorted(set(pg)): i=np.flatnonzero(pg==p);W[i]=rg.multinomial(len(i),np.ones(len(i))/len(i),nb).T
    else:
        P=sorted(set(pg));w=rg.multinomial(len(P),np.ones(len(P))/len(P),nb).T
        for j,p in enumerate(P): W[pg==p]=w[j]
    e=est(np.ones((nL,1)))[:,0];B=est(W);ic=np.nanpercentile(B,[2.5,97.5],axis=1).T;return e,ic,{z:int(((c=='intra')&(ref==z)).sum()) for z in kw},{z:int(((c=='intra')&(b==z)).sum()) for z in der},Counter(c)
def casilla(ic): lo,hi=ic;return 'ACCIDENTAL' if hi<.5 else 'REAL' if lo>.8 else 'INTERMEDIA' if lo>=.5 and hi<=.8 else 'NO CONCLUYENTE'
def fila(t,r):
    e,ic,*_=r;n=r[4];print(f"{t:<44} n {n['debil']:>3}/{n['firme']:>3} intra {e[0]:.2f} debil {e[1]:.2f} firme {e[2]:.2f} | Dd {e[3]:.2f} [{ic[3][0]:.2f},{ic[3][1]:.2f}] Df {e[4]:.2f} [{ic[4][0]:.2f},{ic[4][1]:.2f}] | I {e[5]:.2f} [{ic[5][0]:.2f},{ic[5][1]:.2f}] {casilla(ic[5])}")
if __name__=='__main__':
    print('uniones',Counter(q['c'] for q in J),'sin medida por categoria',Counter(q['c'] for q in J if not np.isfinite(q['Dmin'])))
    r=indice(J,'Dmin');print('intra de referencia por par',r[2],'por signo derecho',r[3]);fila('PRINCIPAL Dmin',r);fila('control remates Dnuc',indice(J,'Dnuc'));fila('secundaria G',indice(J,'G'))
    print('--- sensibilidad (Dmin)');fila('normalizado por altura',indice(J,'Dmin','H'));fila('IC por folios enteros',indice(J,'Dmin',boot='folio'));fila('Dnuc, IC por folios',indice(J,'Dnuc',boot='folio'))
    fila('misma vara (signo derecho) en ambos',indice(J,'Dmin',modo='der'))
    fila('sin espacios dudosos',indice([q for q in J if q['e']!=2],'Dmin'));fila('solo dudosos en debil',indice([q for q in J if not(q['c']=='debil' and q['e']!=2)],'Dmin'))
    for x in 'AB': fila('Currier '+x,indice([q for q in J if LEN[q['p']]==x],'Dmin'))
    fila('mano 3 en A (58v)',indice([q for q in J if q['p']=='f58v'],'Dmin'));fila('mano 3 en B (105v,113v)',indice([q for q in J if q['p'] in('f105v','f113v')],'Dmin'))
    for p in MANO: fila('sin '+p,indice([q for q in J if q['p']!=p],'Dmin',nb=500))
    for z in sorted(DEB): fila('solo par '+''.join(z),indice([q for q in J if q['c']!='debil' or (q['a'],q['b'])==z],'Dmin',nb=1000))
    # umbral y distribuciones
    ok=[q for q in J if q['c'] and not q['malo'] and np.isfinite(q['Dmin'])];g=lambda c:np.array([q['Dmin']/q['W'] for q in ok if q['c']==c]);I,D,F=g('intra'),g('debil'),g('firme');t=np.linspace(0,2,401);e=[((I>x).mean()+(F<=x).mean())/2 for x in t];u=t[int(np.argmin(e))]
    print(f'umbral {u:.2f}: intra por encima {(I>u).mean():.1%}, firme por debajo {(F<=u).mean():.1%}, debil por debajo {(D<=u).mean():.1%}');
    for n,x in (('intra',I),('debil',D),('firme',F)): print(n,len(x),'sd',x.std().round(3),'cuantiles 5,25,50,75,95',np.quantile(x,[.05,.25,.5,.75,.95]).round(2))
    auc=lambda a,b:float(((b[:,None]>a[None]).mean()+.5*(b[:,None]==a[None]).mean()));print('AUC debil>intra',round(auc(I,D),3),'firme>debil',round(auc(D,F),3),'firme>intra',round(auc(I,F),3))
    P={''.join(z) for z in DEB};al=[q for q in ok if q['k'] in P]
    print('--- todos los pares debiles, con y sin espacio transcrito')
    for z in sorted(P)+['*']:
        s=[q for q in al if z in('*',q['k'])];o=[np.array([q['Dmin']/q['W'] for q in s if (q['e']==1,q['e']==2,q['e']==0)[i]]) for i in range(3)];print(z,*[f"{n} {len(x)}: {x.mean():.2f}±{x.std():.2f}" for n,x in zip(('seguro','dudoso','sin espacio'),o) if len(x)],'| AUC espacio>sin',round(auc(o[2],np.r_[o[0],o[1]]),3) if len(o[2]) else '')
    x=np.array([q['Dmin']/q['W'] for q in al]);h,b=np.histogram(x,np.arange(0,2.01,.1));print('histograma conjunto',h.tolist())
    x=np.array([q['Dmin']/q['W'] for q in ok if q['e'] in(0,1,2) and (q['b'] in 'oqCS') and (q['a'] in 'yn')]);print('histograma y/n + o,q,ch,sh',np.histogram(x,np.arange(0,2.01,.1))[0].tolist())
    # aiin / daiin
    print('--- aiin/daiin');AI=('aiin','ain','aiiin');v=lambda q,m:q[m]/q['W']
    def pal(q): u=R[q['u']];return ''.join(u['G'][q['j']:q['nw']])
    a=[q for q in ok if q['e'] in(1,2) and q['a'] in 'rs' and pal(q) in AI];d=[q for q in ok if q['e'] in(1,2) and q['a']=='y' and pal(q) in tuple('d'+x for x in AI)]
    for m in ('Dmin','Dnuc'):
        ra={k:[v(q,m) for q in ok if q['c']=='intra' and q['k']==k and np.isfinite(q[m])] for k in('ra','sa')};rd=[v(q,m) for q in ok if q['c']=='intra' and q['b']=='d' and np.isfinite(q[m])];yd=[v(q,m) for q in ok if q['c']=='intra' and q['k']=='yd' and np.isfinite(q[m])]
        xa=np.array([v(q,m)-np.mean(ra[q['k']]) for q in a if np.isfinite(q[m])]);xd=np.array([v(q,m)-np.mean(rd) for q in d if np.isfinite(q[m])])
        B=np.array([rg.choice(xa,len(xa)).mean()-rg.choice(xd,len(xd)).mean() for _ in range(NB)]);sd=np.sqrt((xa.var(ddof=1)+xd.var(ddof=1))/2);se=sd*np.sqrt(1/len(xa)+1/len(xd));lo,hi=np.percentile(B,[2.5,97.5])
        print(m,f"(a) aiin tras r,s n={len(xa)} bruto {np.mean([v(q,m) for q in a if np.isfinite(q[m])]):.2f} incr {xa.mean():.2f} | (b) daiin tras y n={len(xd)} bruto {np.mean([v(q,m) for q in d if np.isfinite(q[m])]):.2f} incr {xd.mean():.2f} (intra antes de d n={len(rd)}, yd n={len(yd)}) | dif {xa.mean()-xd.mean():.2f} [{lo:.2f},{hi:.2f}] sd {sd:.2f} min detectable 80% {2.8*se:.2f} ({2.8*se/sd:.2f} sd); dif en sd {(xa.mean()-xd.mean())/sd:.2f}")
    # (c) margen
    M=[]
    for p in MANO:
        us=[u for u in R if u['p']==p and u['tr']==0 and len(u['G'])>8];y=np.array([u['Y'][0] for u in us]);x=np.array([u['x0']+u['seg'][0][0] for u in us],float);w=np.ones(len(x),bool)
        for _ in range(5): c=np.polyfit(y[w],x[w],1);r=x-np.polyval(c,y);w=abs(r)<2.5*1.4826*np.median(abs(r[w]))+1
        W={q['n']:q['W'] for q in J if q['p']==p}
        M+=[(''.join(u['G'][:next((i for i in range(1,len(u['E'])) if u['E'][i]),99)]),r[i]/W[u['n']]) for i,u in enumerate(us) if w[i]]
    dd=np.array([b for a,b in M if a in('daiin','dain','daiiin')]);o=np.array([b for a,b in M if a not in('daiin','dain','daiiin')]);B=[rg.choice(dd,len(dd)).mean()-rg.choice(o,len(o)).mean() for _ in range(NB)];print(f"(c) sangria daiin inicial n={len(dd)} {dd.mean():.2f}, resto n={len(o)} {o.mean():.2f}, dif [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] anchos de signo")
