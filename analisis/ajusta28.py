"""Seccion 28: ajuste de los 6 mandos por variedad y mitad, igual para S1 y S2: mismos candidatos, mismos intentos, mismo criterio (8 cifras de la mitad de ajuste). Ninguna cifra mira el orden ni las parejas repetidas."""
from medidas28 import *
from multiprocessing import Pool
RA=[(0.,2.),(0.,.08),(0.,.2),(0.,.12),(.4,2.5),(0.,.25)];ND=6
def prueba(a):
    m,v,h,s,P=a;return a,cifras28(genera28(m,v,h,s,P,'ajuste',bolsa=s%4,lg=('celso','cocina')[s%2] if m=='S2' else None))[0]
def _meta(a):return a,cifras28(mitad(*a))
if __name__=='__main__':
    r=random.Random(28);G=[(m,v,h) for m in('S1','S2') for v in 'AB' for h in(0,1)]
    with Pool(8) as p:
        ME=dict(p.map(_meta,[(v,h) for v in 'AB' for h in(0,1)]));C0=[tuple(a+(b-a)*r.random() for a,b in RA) for _ in range(112)];D_={g:defaultdict(list) for g in G};pe=lambda g,P:float((((np.mean(D_[g][P],0)-ME[g[1:]][0])/ME[g[1:]][1])**2).sum())
        def corre(J):
            J.sort(key=lambda a:(a[3]%4,a[2]))
            for (m,v,h,s,P),z in p.imap_unordered(prueba,J,chunksize=6):D_[m,v,h][P].append(z)
        corre([(*g,s,P) for g in G for P in C0 for s in(0,1)])
        U=lambda P:np.array([(x-lo)/(hi-lo) for x,(lo,hi) in zip(P,RA)]);Q=lambda X:np.column_stack([np.ones(len(X)),X]+[X[:,i]*X[:,j] for i in range(ND) for j in range(i,ND)])
        for vu in range(4):
            J=[]
            for g in G:
                K=list(D_[g]);X=np.array([U(P) for P in K]);Y=np.array([np.mean(D_[g][P],0) for P in K]);e=np.array([pe(g,P) for P in K]);w=np.sqrt(np.array([len(D_[g][P]) for P in K])/(1+e/np.median(e)*(1+vu)));A=Q(X);be=np.linalg.solve((A*w[:,None]).T@(A*w[:,None])+1e-3*np.eye(A.shape[1]),(A*w[:,None]).T@(Y*w[:,None]));q=np.random.default_rng(vu);T=np.vstack([q.random((12000,ND)),np.clip(X[np.argsort(e)[:8]].repeat(1000,0)+q.normal(0,.12/(1+vu),(8000,ND)),0,1)]);me,er=ME[g[1:]];z=(((Q(T)@be-me)/er)**2).sum(1);o=[]
                for i in np.argsort(z):
                    if all(np.abs(T[i]-T[k]).max()>.05 for k in o):o.append(i)
                    if len(o)==20:break
                J+=[(*g,s,tuple(lo+(hi-lo)*float(t) for t,(lo,hi) in zip(T[i],RA))) for i in o for s in range(4)]
            corre(J)
        F={g:sorted((P for P in D_[g] if len(D_[g][P])>=4),key=lambda P:pe(g,P))[:8] for g in G};corre([(*g,s,P) for g in G for P in F[g] for s in range(10,22)]);X={g:min(F[g],key=lambda P:pe(g,P)) for g in G}
    pickle.dump(X,open(INT+'mandos28.pkl','wb'))
    print('mandos: '+', '.join(MANDOS28)+' | candidatos (textos) | desajuste | cifras del modelo | cifras del Voynich en la mitad de ajuste ('+', '.join(OBJ)+')')
    for g in G:print(*g,np.round(X[g],3).tolist(),'|',len(D_[g]),f'({sum(map(len,D_[g].values()))})','|',round(pe(g,X[g]),2),'|',np.round(np.mean(D_[g][X[g]],0),2).tolist(),'|',np.round(ME[g[1:]][0],2).tolist())
