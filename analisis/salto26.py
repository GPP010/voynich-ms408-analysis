"""Seccion 26, POSTERIOR al sello: a) repeticiones a 1-2 palabras frente a barajar cada pagina respetando el sitio (primera, ultima, interior), dentro del renglon y al cruzar el salto; b) rotulos firmes con azar dentro del mismo cuaderno"""
import sys
from pico26 import *
from multiprocessing import Pool
def prepara(v):
    o=[]
    for b,x in sorted(por_bloque(corpus(v)).items()):
        t,g,V,W=aplana(x);Z=zonas(x);cl=[]
        for l in x:n=len(l['ws']);cl+=[(l['page'],'a' if l['ini'] and k==0 else 'm' if k==0 and l['mi'] else 'i' if k==0 else 'f' if k==n-1 and l['md'] else 'g' if k==n-1 else '-') for k in range(n)]
        G=defaultdict(list);[G[c].append(i) for i,c in enumerate(cl) if t[i]>=0]
        ve=vecinas(V);ve={(a,b) for a,b in ve}|{(b,a) for a,b in ve};o.append((t,Z,list(map(np.array,G.values())),ve))
    return o
def cuenta(X,r=None):
    """[iguales, parecidas] x [dentro 1, dentro 2, salto 1, salto 2]"""
    c=np.zeros((2,4))
    for t,Z,G,ve in X:
        if r is not None:
            t=t.copy()
            for i in G:t[i]=t[r.permutation(i)]
        for d in(1,2):
            i=np.arange(len(t)-d);i=i[(t[i]>=0)&(t[i+d]>=0)];z=zona(Z,i,i+d)
            for k,q in((0,0),(1,2)):
                j=i[z==q];c[0,2*k+d-1]+=(t[j]==t[j+d]).sum();c[1,2*k+d-1]+=sum((a,b) in ve for a,b in zip(t[j],t[j+d]))
    return c
def tanda(a):
    v,s=a;X=prepara(v);r=np.random.default_rng(s);return v,[cuenta(X,r) for _ in range(40)]
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(tanda,[(v,s) for v in 'AB' for s in range(8)],chunksize=1)
    for v in 'AB':
        o=cuenta(prepara(v));E=np.array([c for w,x in Z if w==v for c in x]);print('==',v,'todas las palabras, 320 barajas dentro de pagina y sitio')
        for i,n in enumerate(('iguales','parecidas a un signo')):
            for j,m in enumerate(('seguidas, mismo renglon','una en medio, mismo renglon','seguidas, cruzan el salto','una en medio, cruzan el salto')):e=E[:,i,j];print(f'  {n:21} {m:30} vistas {o[i,j]:.0f}, esperadas {e.mean():.1f} ({np.percentile(e,2.5):.0f} a {np.percentile(e,97.5):.0f}), razon {o[i,j]/e.mean():.2f}')
            a,b=o[i,:2].sum(),o[i,2:].sum();ea,eb=E[:,i,:2].sum(1),E[:,i,2:].sum(1);print(f'  {n}: 1-2 dentro {a:.0f}/{ea.mean():.0f} = {a/ea.mean():.2f}; salto {b:.0f}/{eb.mean():.0f} = {b/eb.mean():.2f}; barajas con tan pocas al salto {100*np.mean(eb<=b):.1f} %, con tantas dentro {100*np.mean(ea>=a):.1f} %')
    from plantas26 import *
    B_,F_,EST=paginas();R,_=rotulos();T=tabla_rot(R,B_);f={l['page']:l['fold'][0]+EST[l['page']] for l in corpus('A') if l['page'] in EST};P=[('f18v',212),('f19r',240),('f23r',213)];g=np.random.default_rng(3);print('rotulos firmes, azar en el mismo cuaderno:',prueba_rot(T,P,f,g,20000),'paginas del cuaderno C',sum(x=='CE' for x in f.values()),'| puesto en el cuaderno',{h:1+sum(T[k][x]>T[k][h] for x in B_ if f[x]==f[h]) for h,k in P})
