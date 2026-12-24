"""Seccion 26, POSTERIOR al sello: cadenas de palabras seguidas iguales o a un signo, en el mismo renglon, frente a barajar pagina y sitio; y composicion de lo que se repite a 1-2 palabras"""
from salto26 import *
def cad(X,r=None,lista=None):
    c=np.zeros(4)
    for t,Z,G,ve in X:
        if r is not None:
            t=t.copy()
            for i in G:t[i]=t[r.permutation(i)]
        i=np.arange(len(t)-1);z=zona(Z,i,i+1);u=[z[k]==0 and t[k]>=0 and t[k+1]>=0 and (t[k]==t[k+1] or (t[k],t[k+1]) in ve) for k in i];n=1
        for k,x in enumerate(u+[False]):
            if x:n+=1
            else:
                if n>1:c[min(n,5)-2]+=1
                if n>=4 and lista is not None:lista.append(tuple(t[k-n+1:k+1]))
                n=1
    return c
def tanda2(a):
    v,s=a;X=prepara(v);r=np.random.default_rng(s);return v,[cad(X,r) for _ in range(30)]
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(tanda2,[(v,s) for v in 'AB' for s in range(8)],chunksize=1)
    for v in 'AB':
        X=prepara(v);o=cad(X);E=np.array([c for w,x in Z if w==v for c in x]);print('==',v,'cadenas de 2, 3, 4 y 5 o mas palabras iguales o a un signo; vistas / esperadas (240 barajas)')
        print('  ',' | '.join(f'{n}: {o[i]:.0f}/{E[:,i].mean():.1f} ({np.percentile(E[:,i],2.5):.0f} a {np.percentile(E[:,i],97.5):.0f})' for i,n in enumerate(('2','3','4','5+'))),f'| parejas que caen en cadenas de 3 o mas: {100*(2*o[1]+3*o[2]+4*o[3])/(o@[1,2,3,4]):.0f} %')
        for (b,x),(t,Zz,G,ve) in zip(sorted(por_bloque(corpus(v)).items()),X):
            V=aplana(x)[2];L=[];cad([(t,Zz,G,ve)],None,L);print('  ',b,[' '.join(V[i] for i in c) for c in L][:10])
