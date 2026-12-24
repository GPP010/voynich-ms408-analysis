"""EXPLORATORIO, fuera del prerregistro: intentos de tumbar los contrastes. Salida: r31.txt"""
import warnings;warnings.filterwarnings('ignore')
from img_contrastes import *
rg=np.random.default_rng(31)
print('== 1. permutacion de etiquetas dentro de folio (3000 o 5000), dos colas, y peor caso al quitar un folio (IC99 superior)')
for c in list(CO)[:5]:
    for et,E in(('todos',esp),('seguros',[q for q in esp if q['e']==1])):
        a1,b1,a2,b2=CO[c];D=[(q['g']['Dnuc'],q['a'] in a1 and q['b'] in b1,PG.index(q['p'])) for q in E if ((q['a'] in a1 and q['b'] in b1) or (q['a'] in a2 and q['b'] in b2)) and np.isfinite(q['g']['Dnuc'])]
        y,g,p=(np.array(z) for z in zip(*D))
        def est(g):
            s=w=0
            for f in range(len(PG)):
                i=p==f;a=i&g;b=i&~g;n,m=a.sum(),b.sum()
                if n and m:k=n*m/(n+m);s+=k*(y[a].mean()-y[b].mean());w+=k
            return s/w
        o=est(g);k=0;idx=[np.flatnonzero(p==f) for f in range(len(PG))]
        for _ in range(3000 if len(y)>250 else 5000):
            h=g.copy()
            for i in idx:h[i]=g[rg.permutation(i)]
            k+=abs(est(h))>=abs(o)-1e-12
        N=3000 if len(y)>250 else 5000;l=max((ic(dif(c,'Dnuc',W0,E,pg=[x for x in PG if x!=q])[0],99)[1],q) for q in PG);print(f"{c:<18} {et:<8} {o:+.2f} p={(k+1)/(N+1):.4f} | peor IC99 superior {l[0]:+.3f} sin {l[1]}; con todos {ic(dif(c,'Dnuc',W0,E)[0],99)[1]:+.3f}")
print('\n== 2. ajuste por posicion en el renglon (cuadratica), letra izquierda, letra derecha, longitud de la palabra siguiente y RENGLON')
nx={};
for q in esp:
    u=R[q['u']];q['x_']=(q['j']/len(u['G']));q['ln']=q['nw']-q['j']
def reg(E,efr='L',W=None):
    E=[q for q in E if np.isfinite(q['g']['Dnuc'])];rs=sorted({q['b'] for q in E}-{'o'});ls=sorted({q['a'] for q in E});X=np.zeros((len(E),len(rs)+len(ls)+4));y=np.array([q['g']['Dnuc'] for q in E])
    for i,q in enumerate(E):
        if q['b']!='o':X[i,rs.index(q['b'])]=1
        X[i,len(rs)+ls.index(q['a'])]=1;X[i,-4:]=[q['x_'],q['x_']**2,q['ln'],q['ln']**2]
    g=np.array([q['L'] for q in E]);w=np.ones(len(y)) if W is None else W[g];n=np.maximum(np.bincount(g,w,nL),1e-9)
    X=X-np.stack([(np.bincount(g,w*X[:,j],nL)/n)[g] for j in range(X.shape[1])],1);y=y-(np.bincount(g,w*y,nL)/n)[g];s=np.sqrt(w)[:,None];b=np.linalg.lstsq(X*s,y*s[:,0],rcond=1e-9)[0];return {r:b[rs.index(r)] for r in 'klaqCS'}
o=reg(esp);B=[reg(esp,W=W0[:,j]) for j in range(1,301)];[print(f"  x|{r} - x|o: {o[r]:+.2f} [{np.percentile([b[r] for b in B],2.5):+.2f},{np.percentile([b[r] for b in B],97.5):+.2f}]") for r in 'klaqCS']
print('\n== 3. seleccion del transcriptor: todas las uniones y-X / o-l, con y sin espacio transcrito (D_nuc)')
for k in('yo','yk','yl','ya','ol','no','na'):
    z=[q for q in Q if q['a']+q['b']==k and np.isfinite(q['g']['Dnuc'])];v=lambda e:np.array([q['g']['Dnuc'] for q in z if q['e']==e]);a,b,c_=v(0),v(2),v(1);T=np.r_[b,c_];al=np.array([q['g']['Dnuc'] for q in z])
    f=lambda x:f"{len(x)}: {x.mean():.2f}" if len(x) else '0';print(f"{k} sin espacio {f(a)} | dudoso {f(b)} | seguro {f(c_)} | espacios por debajo de 0,6: {np.mean(T<.6):.0%}; de 0,8: {np.mean(T<.8):.0%} | sin espacio con hueco >0,6: {(a>.6).sum()} >0,8: {(a>.8).sum()} | histograma de todas (0 a 2,4 de 0,2) {np.histogram(al,np.arange(0,2.5,.2))[0].tolist()}")
print('  C con umbral comun: solo uniones con hueco > u, haya o no espacio transcrito')
for u in(.6,.8):
    E=[q for q in Q if np.isfinite(q['g']['Dnuc']) and q['g']['Dnuc']>u];print('  u',u,' '.join(f"{c[:8]} {t(dif(c,'Dnuc',W0,E)[0])} n {dif(c,'Dnuc',W0[:,:1],E)[1]}" for c in list(CO)[:5]))
print('\n== 4. por mano (D_nuc)');MA={'1 (A)':['f1r','f56r','f8r','f21v','f99v'],'3 (A)':['f58r'],'2 (B)':['f76r','f75r'],'3 (B)':['f104r','f108r','f111r'],'5 (B)':['f48v']}
for c in list(CO)[:5]: print(c,' | '.join(f"mano {m}: {t(r)} ({a}/{b})" for m,p in MA.items() for r,a,b in [dif(c,'Dnuc',W0,pg=p)] if a and b and np.isfinite(r[0])))
print('\n== 5. o-l dentro de palabra frente a otras izquierdas ante l');[print(' ',a+'l',len(x),round(np.mean(x),2)) for a in 'oyrla' for x in [[q['g']['Dnuc'] for q in intra if q['a']==a and q['b']=='l' and np.isfinite(q['g']['Dnuc'])]] if x]
print('\n== 6. o|l y y|k: ¿espacios o cola ancha de los huecos internos? proporcion de uniones de cada pareja con hueco grande, haya o no espacio transcrito')
P=defaultdict(list)
for q in Q:
    if np.isfinite(q['g']['Dnuc']):P[q['a']+q['b']].append((q['g']['Dnuc'],q['e']))
sinesp=[k for k,v in P.items() if len(v)>=150 and np.mean([e>0 for _,e in v])<.01]
f=lambda v,u:np.mean([g>u for g,_ in v])
print('  parejas (n>=150) con menos del 1 % de espacios:',len(sinesp),'; proporcion >0,6 / >0,8 / >1,0:',*[f"{np.mean([g>u for k in sinesp for g,_ in P[k]]):.1%}" for u in(.6,.8,1.)],'| por pareja >0,8: mediana %.1f%%, max %.1f%%'%(100*np.median([f(P[k],.8) for k in sinesp]),100*max(f(P[k],.8) for k in sinesp)))
o_=sorted(sinesp,key=lambda k:-f(P[k],.8))[:6];print('  las de cola mas larga:',{k:(len(P[k]),round(f(P[k],.8),3)) for k in o_})
for k in('ol','yk'): print(' ',k,'n',len(P[k]),*[f"{f(P[k],u):.1%}" for u in(.6,.8,1.)],'por folio >0,8:',{p:f"{sum(q['g']['Dnuc']>.8 for q in z)}/{len(z)}" for p in PG for z in [[q for q in Q if q['a']+q['b']==k and q['p']==p and np.isfinite(q['g']['Dnuc'])]] if z})
