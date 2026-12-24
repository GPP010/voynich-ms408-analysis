"""Seccion 26, POSTERIOR al sello: repeticiones a 1-2 palabras por encima de barajar cada pagina con los sitios fijos, en el Voynich y en los competidores; todas las palabras y solo las raras y medias. Uso: limpio26.py"""
import salto26
from salto26 import *
from textos25 import MODN
def cuenta2(X,r=None):
    """[iguales, iguales raras y medias, parecidas] x [dentro 1, dentro 2, salto 1-2]"""
    c=np.zeros((3,3))
    for t,Z,G,ve,raro in X:
        if r is not None:
            t=t.copy()
            for i in G:t[i]=t[r.permutation(i)]
        for d in(1,2):
            i=np.arange(len(t)-d);i=i[(t[i]>=0)&(t[i+d]>=0)];z=zona(Z,i,i+d)
            for k,q in((d-1,0),(2,2)):
                j=i[z==q];e=t[j]==t[j+d];c[0,k]+=e.sum();c[1,k]+=(e&raro[t[j]]).sum();c[2,k]+=sum((a,b) in ve for a,b in zip(t[j],t[j+d]))
    return c
def uno(a):
    m,v,s=a;nb=60 if m=='voynich' else 40;salto26.corpus=(lambda v,L=None:corpus(v)) if m=='voynich' else (lambda _,L=haz25(m,v,s):L);X=[]
    for t,Z,G,ve in salto26.prepara(v):n=np.bincount(t[t>=0]);X.append((t,Z,G,ve,n<=max(4,int(CAP*(t>=0).sum()))))
    r=np.random.default_rng(s);return a,cuenta2(X),np.array([cuenta2(X,r) for _ in range(nb)])
if __name__=='__main__':
    M=['pag','piezas','nbpc','timm','celso','cocina']
    with Pool(8) as p:Z=p.map(uno,[('voynich',v,s) for v in 'AB' for s in range(5)]+[(m,v,s) for m in M for v in 'AB' for s in range(301,305)],chunksize=1)
    N=['iguales','iguales raras y medias','parecidas']
    for v in 'AB':
        o=next(o for a,o,_ in Z if a[:2]==('voynich',v));E=np.concatenate([e for a,_,e in Z if a[:2]==('voynich',v)]);print('==',v,'VOYNICH: vistas / esperadas (seguidas; una en medio; al salto) y % de 300 barajas con tantas o mas')
        for i,n in enumerate(N):print(f'  {n:24}',' | '.join(f'{o[i,j]:.0f}/{E[:,i,j].mean():.1f} = ×{o[i,j]/E[:,i,j].mean():.2f} ({100*np.mean(E[:,i,j]>=o[i,j]):.1f} %)' for j in range(3)))
        for m in M:
            O=sum(o for a,o,_ in Z if a[:2]==(m,v));F=sum(e.mean(0) for a,_,e in Z if a[:2]==(m,v));print(f'  {MODN[m]:36}',' || '.join(n+' '+' '.join(f'×{O[i,j]/F[i,j]:.2f}' for j in range(3)) for i,n in enumerate(N)))
