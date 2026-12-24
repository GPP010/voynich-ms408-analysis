"""Seccion 24, parte 2: ¿distancia o parejas habituales? Se predice el hueco que TOCARIA en cada sitio sin mirar ese hueco ni su pareja (compresion del renglon: huecos dentro de palabra, otros espacios, ancho de los signos, vecinos), y se mira si el enlace baja con ese hueco previsto."""
from hueco23 import *
def base24():
    """espacios seguros con su hueco (y), y para cada uno las senales de compresion de su renglon, sin usar el propio hueco"""
    Q=[];J=[]
    for f in('intermedios/','intermedios/l2/'):
        R,j,_,W=pickle.load(open(f+'hu.pkl','rb'));J+=[dict(q,med=W) for q in j];Q+=pickle.load(open(f+'alta.pkl','rb'))
    J=[q for q in J if not q['malo'] and q['Dnuc']==q['Dnuc'] and '?' not in(q['a'],q['b'])];Z=espacios();K=[q for q in Q if q['Dnuc']==q['Dnuc'] and ok(q['ant']) and ok(q['w'])];assert len(K)==len(Z)
    for z,q in zip(Z,K):assert z['w']==q['w'];z.update(tr=q['tr'],j=q['j'],pos=q['pos'],W=q['W'])
    return Z,J
def dentro(J):
    """huecos dentro de palabra, en anchos de signo, sin folio ni pareja exacta"""
    D_=[dict(p=q['p'],n=(q['p'],q['n']),tr=q['tr'],j=q['j'],a=q['a'],b=q['b'],y=min(q['Dnuc']/q['W'],2.),W=q['W']) for q in J if q['e']==0];r=aditivo(D_,np.array([q['y'] for q in D_]),[FO_,PA],1.);return D_,r
def senales(Z,J):
    """matriz de senales (una fila por espacio): 1 huecos dentro de palabra del renglon, 2 otros espacios del renglon, 3 ancho medio del signo en el renglon, 4 huecos de las dos palabras vecinas, 5 espacio anterior y siguiente, 6-7 sitio en el renglon"""
    D_,rd=dentro(J);y=np.array([q['y'] for q in Z]);re_=aditivo(Z,y,[FO_,PA],1.);L=defaultdict(list);[L[q['n']].append(i) for i,q in enumerate(D_)];E=defaultdict(list);[E[q['n']].append(i) for i,q in enumerate(Z)];fo=defaultdict(list);wr={q['n']:q['W'] for q in Z};[fo[n[0]].append(w) for n,w in wr.items()];X=np.zeros((len(Z),7))
    for i,q in enumerate(Z):
        I=L[q['n']];O=[k for k in E[q['n']] if k!=i];X[i,0]=rd[I].sum()/(len(I)+8.) if I else 0;X[i,1]=re_[O].sum()/(len(O)+8.);X[i,2]=math.log(q['W']/np.median(fo[q['p']]));v=[k for k in I if D_[k]['tr']==q['tr'] and abs(D_[k]['j']-q['j'])<=5];X[i,3]=rd[v].sum()/(len(v)+3.);w=sorted(O,key=lambda k:(Z[k]['tr']!=q['tr'],abs(Z[k]['j']-q['j'])))[:2];X[i,4]=re_[w].sum()/(len(w)+3.);X[i,5]=q['pos'];X[i,6]=q['pos']**2
    return X
def previsto(Z,X,cols=range(7),ri=3.):
    """hueco previsto dentro del folio: regresion del hueco limpio sobre las senales, aprendida en los OTROS folios. Devuelve prevision, hueco limpio y R2 fuera de muestra"""
    y=np.array([q['y'] for q in Z]);u=aditivo(Z,y,[FO_,IZ,DE]);p=np.array([q['p'] for q in Z]);X=X[:,list(cols)].copy()
    for f in set(p):I=p==f;X[I]-=X[I].mean(0)
    s=X.std(0);X/=s;o=np.zeros(len(Z))
    for f in set(p):I=p!=f;b=np.linalg.solve(X[I].T@X[I]+ri*np.eye(X.shape[1]),X[I].T@u[I]);o[~I]=X[~I]@b
    return o,u,1-((u-o)**2).sum()/(u**2).sum(),np.corrcoef(o,u)[0,1]
def trueques(Z,h,rg,tope=6000):
    """por folio, trueques de comienzo entre dos espacios i,j: d0 = ganancia de enlace; d1 = lo mismo pesado por el hueco h de cada sitio"""
    g=defaultdict(list);[g[q['p']].append(i) for i,q in enumerate(Z)];o={}
    for p,I in g.items():
        S=Z[I[0]]['S'];I=np.array(I);n=len(I);i,j=np.triu_indices(n,1);w=2/(n-1)
        if len(i)>tope:c=rg.choice(len(i),tope,replace=False);w*=len(i)/tope;i,j=i[c],j[c]
        a=[Z[k]['a'] for k in I];b=[Z[k]['b'] for k in I];A=sorted(set(a));B=sorted(set(b));M=np.array([[S.get((x,z),0.) for z in B] for x in A]);ai=np.array([A.index(x) for x in a]);bi=np.array([B.index(x) for x in b]);z=h[I];si=M[ai[i],bi[i]]-M[ai[i],bi[j]];sj=M[ai[j],bi[j]]-M[ai[j],bi[i]];d0=si+sj;d1=z[i]*si+z[j]*sj;k=(np.abs(d0)>1e-9)|(np.abs(d1)>1e-9);o[p]=(np.c_[d0[k],d1[k]],w)
    return o
def pend24(T,ps):
    """fuerza = l0 + b*h, por verosimilitud de los trueques"""
    X=np.vstack([T[p][0] for p in ps]);w=np.concatenate([np.full(len(T[p][0]),T[p][1]) for p in ps]);l=np.array([1.,0.])
    for _ in range(25):
        q=1/(1+np.exp(-np.clip(X@l,-30,30)));e=np.linalg.solve((X*(w*q*(1-q))[:,None]).T@X+1e-6*np.eye(2),X.T@(w*(1-q)));l+=np.clip(e,-2,2)
        if np.abs(e).max()<1e-5:break
    return l
def contraste(Z,h,rg,nb=300):
    """pendiente e IC por remuestreo de pliegos dentro de variedad"""
    T=trueques(Z,h,rg);hp=defaultdict(set);[hp[q['v'],q['h']].add(q['p']) for q in Z];o=pend24(T,list(T));B=[]
    for _ in range(nb):
        ps=[]
        for v in 'AB':
            K=[k for k in hp if k[0]==v]
            if K:ps+=[p for i in rg.integers(0,len(K),len(K)) for p in hp[K[i]]]
        B.append(pend24(T,ps))
    return o,np.array(B)
def regla24(o,B,bo):
    """razon de verosimilitud entre 'todo es distancia' (pendiente bo, la que da el hueco propio) y 'todo es habito' (pendiente 0). 10 o mas: apunta; de 3 a 10: indicio; menos: sin decidir"""
    e=B[:,1].std();L=math.exp(min(50,max(-50,(o[1]**2-(o[1]-bo)**2)/(2*e*e))));v='LA DISTANCIA' if L>1 else 'PAREJAS HABITUALES';x=max(L,1/L);return ('APUNTA A '+v if x>=10 else 'INDICIO DE '+v if x>=3 else 'SIN DECIDIR'),L,np.percentile(B[:,1],(2.5,97.5)),e
def habito_dentro(J,rg,nb=1000):
    """¿tambien DENTRO de palabra van mas juntas las parejas preferidas? hueco ~ folio + letra + letra + c*log(visto/esperado de la pareja, en los otros folios). Remuestrea parejas"""
    D_=[dict(p=q['p'],a=q['a'],b=q['b'],y=min(q['Dnuc']/q['W'],2.)) for q in J if q['e']==0];C=defaultdict(Counter);[C[q['p']].update([(q['a'],q['b'])]) for q in D_];T=sum(C.values(),Counter());s=[];M={}
    for p in C:
        O=T-C[p];A=Counter();B=Counter()
        for (a,b),n in O.items():A[a]+=n;B[b]+=n
        N=sum(O.values());M[p]={(a,b):math.log((O.get((a,b),0)+2)/(A[a]*B[b]/N+2)) for a in A for b in B}
    s=np.array([M[q['p']].get((q['a'],q['b']),0.) for q in D_]);y=np.array([q['y'] for q in D_]);ry=aditivo(D_,y,[FO_,IZ,DE],1e-3);rs=aditivo(D_,s,[FO_,IZ,DE],1e-3);k,i=np.unique([PA(q) for q in D_],return_inverse=True);n=np.bincount(i,ry*rs,len(k));d=np.bincount(i,rs*rs,len(k));J_=rg.integers(0,len(k),(nb,len(k)));b=n[J_].sum(1)/d[J_].sum(1);return n.sum()/d.sum(),np.percentile(b,(2.5,97.5)),len(D_),len(k)
if __name__=='__main__':
    Z,J=base24();s=[q for q in Z if not q['dud']];X=senales(s,J);D_,rd=dentro(J);print(len(s),'espacios seguros;',len(D_),'huecos dentro de palabra;',len({q['n'] for q in s}),'renglones')
    N=['dentro de palabra','otros espacios','ancho del signo','palabras vecinas','espacios vecinos','sitio','sitio2'];o,u,R2,c=previsto(s,X);print('todas: R2 fuera de muestra %.3f, corr %.2f, desv. del hueco previsto %.3f (del limpio %.3f)'%(R2,c,o.std(),u.std()))
    for i,n in enumerate(N[:5]):o_,_,r,c=previsto(s,X,[i]);print('  solo',n,'R2 %.4f corr %.3f'%(r,c))
    t=tramo(o,[q['p'] for q in s],3);y=np.array([q['y'] for q in s]);print('hueco real medio en sitios apretados, medios y holgados:',[round(y[t==k].mean(),2) for k in range(3)],'limpio',[round(u[t==k].mean(),3) for k in range(3)])
