"""Seccion 27: ajuste de los 4 mandos por variedad y mitad, igual para S1 y S2: mismos candidatos, mismos intentos, mismo criterio (5 cifras de la mitad de ajuste)"""
from medidas27 import *
from multiprocessing import Pool
RA=[(0.,2.),(0.,.06),(0.,.25),(.2,.9)]
def prueba(a):
    m,v,h,s,P=a;return a,objetivo(genera27(m,v,h,s,P,'ajuste',bolsa=s%4,lg=('celso','cocina')[s%2] if m=='S2' else None))[0]
def _meta(a):return a,objetivo(mitad(*a))
if __name__=='__main__':
    r=random.Random(27);G=[(m,v,h) for m in('S1','S2') for v in 'AB' for h in(0,1)]
    for h in(0,1):
        for s in range(4):
            bolsa27(h,s);clave(h,s,('celso','cocina')[s%2])         # se heredan en los procesos
    import modelo27
    with Pool(8) as p:
        ME=dict(p.map(_meta,[(v,h) for v in 'AB' for h in(0,1)]));C0=[tuple(a+(b-a)*r.random() for a,b in RA) for _ in range(64)];D_={g:defaultdict(list) for g in G};pe=lambda g,P:float((((np.mean(D_[g][P],0)-ME[g[1:]][0])/ME[g[1:]][1])**2).sum())
        def corre(J):
            for (m,v,h,s,P),z in p.imap_unordered(prueba,J,chunksize=4):D_[m,v,h][P].append(z)
        corre([(*g,s,P) for g in G for P in C0 for s in(0,1)])
        U=lambda P:np.array([(x-lo)/(hi-lo) for x,(lo,hi) in zip(P,RA)]);Q=lambda X:np.column_stack([np.ones(len(X)),X]+[X[:,i]*X[:,j] for i in range(4) for j in range(i,4)])
        for vu in range(4):
            J=[]
            for g in G:
                # superficie cuadratica por cifra, con mas peso cerca de lo mejor; se prueban los 16 puntos que predice mejores entre 20000
                K=list(D_[g]);X=np.array([U(P) for P in K]);Y=np.array([np.mean(D_[g][P],0) for P in K]);e=np.array([pe(g,P) for P in K]);w=np.sqrt(np.array([len(D_[g][P]) for P in K])/(1+e/np.median(e)*(1+vu)));A=Q(X);be=np.linalg.solve((A*w[:,None]).T@(A*w[:,None])+1e-3*np.eye(A.shape[1]),(A*w[:,None]).T@(Y*w[:,None]));q=np.random.default_rng(vu);T=np.vstack([q.random((12000,4)),np.clip(X[np.argsort(e)[:8]].repeat(1000,0)+q.normal(0,.12/(1+vu),(8000,4)),0,1)]);me,er=ME[g[1:]];z=(((Q(T)@be-me)/er)**2).sum(1);o=[]
                for i in np.argsort(z):
                    if all(np.abs(T[i]-T[k]).max()>.04 for k in o):o.append(i)
                    if len(o)==16:break
                J+=[(*g,s,tuple(lo+(hi-lo)*float(t) for t,(lo,hi) in zip(T[i],RA))) for i in o for s in range(4)]
            corre(J)
        F={g:sorted((P for P in D_[g] if len(D_[g][P])>=4),key=lambda P:pe(g,P))[:8] for g in G};corre([(*g,s,P) for g in G for P in F[g] for s in range(10,22)])
        X={g:min(F[g],key=lambda P:pe(g,P)) for g in G}
    pickle.dump(X,open(INT+'mandos27.pkl','wb'))
    print('mandos por modelo, variedad y mitad de ajuste: '+', '.join(MANDOS)+' | intentos (textos) | desajuste | cifras del modelo | cifras del Voynich en la mitad de ajuste')
    for g in G:print(*g,np.round(X[g],3).tolist(),'|',len(D_[g]),f'({sum(map(len,D_[g].values()))})','|',round(pe(g,X[g]),2),'|',np.round(np.mean(D_[g][X[g]],0),2).tolist(),'|',np.round(ME[g[1:]][0],2).tolist())
