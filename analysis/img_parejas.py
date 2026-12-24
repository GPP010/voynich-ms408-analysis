"""Analisis EXPLORATORIOS (no prerregistrados): desglose por pareja y escriba, y control de la base intra-palabra."""
from img_resultado import *
import json
PA=['ol','lk','la','sa','ra'];GR={'f1v':'A-m1','f99r':'A-m1','f58v':'A-m3','f39v':'B-m2','f76v':'B-m2','f105v':'B-m3','f113v':'B-m3','f66r':'B-m5'};GO=['A-m1','A-m3','B-m2','B-m3','B-m5']
ok=[q for q in J if q['e']!=3 and '?' not in(q['a'],q['b']) and not q['malo'] and np.isfinite(q['Dmin'])]
for q in ok:q['g']=q['Dmin']/q['W'];q['gn']=q['Dnuc']/q['W'];q['h']=GR[q['p']]
ids=json.load(open(S+'base.json'))
MAL={id(J[ids['lk'][11]]):'lk 12: mal alineado',id(J[ids['sa'][24]]):'sa 25: lectura dudosa'}
# transcritos unidos pero con hueco evidente a la vista (juicio visual sin cifras; solo sensibilidad)
VIS={id(J[ids[k][n-1]]) for k,L in dict(ra=(6,12,23,27,34,39),sa=(1,11,23,35),lk=(8,23,27,34,36)).items() for n in L}
def bs(x,f=np.mean,nb=2000,key=None):
    """IC remuestreando renglones"""
    x=np.asarray(x,float);k=np.unique(key,return_inverse=True)[1] if key is not None else np.arange(len(x));gr=[np.flatnonzero(k==i) for i in range(k.max()+1)]
    return np.percentile([f(x[np.concatenate([gr[i] for i in rg.integers(0,len(gr),len(gr))])]) for _ in range(nb)],[2.5,97.5])
R_=lambda q:q['p']+'.'+str(q['n'])
if __name__=='__main__':
    for i,t in MAL.items(): q=[q for q in ok if id(q)==i];print('caso malo',t,q[0]['p'],q[0]['n'],round(q[0]['g'],2) if q else '')
    print('== 1. por pareja: hueco bruto, base e incremento (media [IC], mediana)');T={}
    for k in PA:
        d=[q for q in ok if q['k']==k and q['e']>0];b=[q for q in ok if q['k']==k and q['e']==0 and id(q) not in MAL];x=[q['g'] for q in d];y=[q['g'] for q in b];kx=[R_(q) for q in d];ky=[R_(q) for q in b];a,c=bs(x,key=kx),bs(y,key=ky)
        xs,ys=np.array(x),np.array(y);D=xs.mean()-ys.mean();di=np.percentile([rg.choice(xs,len(xs)).mean()-rg.choice(ys,len(ys)).mean() for _ in range(2000)],[2.5,97.5]);T[k]=(D,xs,ys)
        print(f"{k}: espacio n={len(x)} (dudosos {sum(q['e']==2 for q in d)}) {xs.mean():.2f} [{a[0]:.2f},{a[1]:.2f}] med {np.median(xs):.2f} p10-90 {np.quantile(xs,.1):.2f}-{np.quantile(xs,.9):.2f} | base n={len(y)} {ys.mean():.2f} [{c[0]:.2f},{c[1]:.2f}] med {np.median(ys):.2f} | incr {D:.2f} [{di[0]:.2f},{di[1]:.2f}] indice {D/1.11:.2f} | prop espacio {len(x)/(len(x)+len(y)):.2f} | espacios sobre mediana firme {np.mean(xs>1.22):.2f}, base >0,51 {np.mean(ys>.51):.2f}")
    # heterogeneidad entre parejas, permutando dentro de folio
    def het(Q,val):
        v=np.array(val);k=np.array([q['k'] for q in Q]);p=np.array([q['p'] for q in Q]);ss=lambda v:sum((k==z).sum()*(v[k==z].mean()-v.mean())**2 for z in PA if (k==z).any());o=ss(v);c=0
        for _ in range(4000):
            w=v.copy()
            for z in sorted(set(p)): i=np.flatnonzero(p==z);w[i]=w[rg.permutation(i)]
            c+=ss(w)>=o-1e-12
        return o/((v-v.mean())**2).sum(),(c+1)/4001
    d=[q for q in ok if q['k'] in PA and q['e']>0];B={k:T[k][2].mean() for k in PA};print('entre parejas, hueco bruto: eta2 %.3f p %.4f'%het(d,[q['g'] for q in d]),'| incremento: eta2 %.3f p %.4f'%het(d,[q['g']-B[q['k']] for q in d]),'| incremento solo seguros: eta2 %.3f p %.4f'%het([q for q in d if q['e']==1],[q['g']-B[q['k']] for q in d if q['e']==1]))
    print('== 1b. por grupo (n espacio / media ; n base / media)')
    for k in PA+['*']: print(k,' | '.join(f"{h} {len(x)}: {np.mean(x) if x else float('nan'):.2f} ; {len(y)}: {np.mean(y) if y else float('nan'):.2f}" for h in GO for x,y in [([q['g'] for q in d if q['h']==h and k in('*',q['k'])],[q['g'] for q in ok if q['e']==0 and q['k'] in PA and q['h']==h and k in('*',q['k']) and id(q) not in MAL])]))
    print('composicion',{h:{k:sum(q['h']==h and q['k']==k for q in d) for k in PA} for h in GO});print('firme bruto',{h:round(np.mean([q['g'] for q in ok if q['c']=='firme' and q['h']==h]),2) for h in GO},'dudosos entre debiles',{h:round(np.mean([q['e']==2 for q in d if q['h']==h]),2) for h in GO})
    # mano 3: A frente a B a igual pareja y duda; remuestreo de renglones
    m=[q for q in d if q['h'] in('A-m3','B-m3')]
    def dif(Q,adj=True):
        s=w=0
        for k in PA:
            a=[q['g'] for q in Q if q['k']==k and q['h']=='A-m3'];b=[q['g'] for q in Q if q['k']==k and q['h']=='B-m3']
            if a and b: n=len(a)*len(b)/(len(a)+len(b));s+=n*(np.mean(a)-np.mean(b));w+=n
        return s/w
    by={};[by.setdefault(q['h'],{}).setdefault(R_(q),[]).append(q) for q in m];o=[]
    for _ in range(2000):
        z=[q for h,L in by.items() for i in rg.integers(0,len(L),len(L)) for q in list(L.values())[i]]
        o.append(dif(z))
    print('mano 3, A menos B, a igual pareja: %.2f [%.2f,%.2f]'%(dif(m),*np.percentile(o,[2.5,97.5])))
    print('== 3. base: efecto en el indice')
    J2=[q for q in J if id(q) not in MAL];fila('sin los 2 casos malos',indice(J2,'Dmin'));fila('idem Dnuc',indice(J2,'Dnuc'));fila('y sin 15 unidos con hueco visible (extremo)',indice([q for q in J2 if id(q) not in VIS],'Dmin'))
    kk=[q for q in ok if q['e']==0]
    print('base por signo derecho',{c:(sum(q['b']==c for q in kk),round(np.mean([q['g'] for q in kk if q['b']==c]),2)) for c in 'oqCSakl'},'| base por signo izquierdo',{c:(sum(q['a']==c for q in kk),round(np.mean([q['g'] for q in kk if q['a']==c]),2)) for c in 'rslonyda'})
    firm=[q for q in ok if q['c']=='firme'];print('peso de firmes por derecho',Counter(q['b'] for q in firm))
    # control independiente: modelo aditivo izquierda+derecha ajustado SOLO en espacios seguros o dudosos no debiles
    def adit(Q,w=1.):
        l=sorted({q['a'] for q in Q});r=sorted({q['b'] for q in Q});A=np.zeros((len(Q)+len(l)+len(r),1+len(l)+len(r)));y=np.zeros(len(A));mu=np.mean([q['g'] for q in Q])
        for i,q in enumerate(Q):A[i,0]=1;A[i,1+l.index(q['a'])]=1;A[i,1+len(l)+r.index(q['b'])]=1;y[i]=q['g']-mu
        for i in range(len(l)+len(r)):A[len(Q)+i,1+i]=w
        c=np.linalg.lstsq(A,y,rcond=None)[0];return lambda a,b:mu+c[0]+(c[1+l.index(a)] if a in l else 0)+(c[1+len(l)+r.index(b)] if b in r else 0)
    esp=[q for q in ok if q['e']>0 and q['k'] not in PA];f=adit(esp);print('== espacios de otras parejas con las mismas letras: n izq',{c:sum(q['a']==c for q in esp) for c in 'rslo'},'n der',{c:sum(q['b']==c for q in esp) for c in 'akl'})
    lins=sorted({R_(q) for q in ok});gi={l:i for i,l in enumerate(lins)}
    byl={};[byl.setdefault(R_(q),[]).append(q) for q in esp+d];K=list(byl);bo={k:[] for k in PA+['*']}
    for _ in range(300):
        z=[q for i in rg.integers(0,len(K),len(K)) for q in byl[K[i]]];e=[q for q in z if q['k'] not in PA];g=adit(e);w=[(q['k'],q['g']-g(q['a'],q['b'])) for q in z if q['k'] in PA]
        for k in bo:bo[k].append(np.mean([v for a,v in w if k in('*',a)]) if any(k in('*',a) for a,_ in w) else np.nan)
    for k in PA+['*']:
        x=[q['g'] for q in d if k in('*',q['k'])];e=[f(q['a'],q['b']) for q in d if k in('*',q['k'])];print(f"{k}: observado {np.mean(x):.2f}, esperado como espacio corriente de esas letras {np.mean(e):.2f}, dif {np.mean(x)-np.mean(e):.2f} [{np.nanpercentile(bo[k],2.5):.2f},{np.nanpercentile(bo[k],97.5):.2f}]")
    for nom,sel in (('r|x',lambda q:q['a']=='r'),('s|x',lambda q:q['a']=='s'),('l|x',lambda q:q['a']=='l'),('o|x',lambda q:q['a']=='o'),('x|a',lambda q:q['b']=='a'),('x|k',lambda q:q['b']=='k'),('x|l',lambda q:q['b']=='l')):
        c=Counter(q['k'] for q in esp+d if sel(q));print(nom,{k:(n,round(np.mean([q['g'] for q in esp+d if q['k']==k]),2)) for k,n in c.most_common(9)})
