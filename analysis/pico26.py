"""Seccion 26, parte 3: de que esta hecho el pico a 1-2 palabras. Igual medida que la 5 de la seccion 25 (peso 1/(n-1), palabras hasta el 0,5 % del bloque), partida por distancia, lugar y clase de palabra"""
from textos25 import *
ZON=['dentro','dibujo','renglon','parrafo']      # sin corte; cruza un dibujo; cruza un salto de renglon; cruza un parrafo o pagina
DIS=[(1,1),(2,2),(3,5),(6,10),(11,20)]
def zonas(L):
    """por palabra: trozo, renglon del margen, parrafo"""
    a=[];b=[];c=[];r=p=-1;pg=None
    for i,l in enumerate(L):
        if l['mi'] or l['page']!=pg:r+=1
        if l['ini'] or l['page']!=pg:p+=1
        pg=l['page'];n=len(l['ws']);a+=[i]*n;b+=[r]*n;c+=[p]*n
    return np.array(a),np.array(b),np.array(c)
def zona(Z,i,j):
    a,b,c=Z;return np.where(a[i]==a[j],0,np.where(b[i]==b[j],1,np.where(c[i]==c[j],2,3)))
def desglosa(L,lista=0):
    """{(clase,d,zona): [vistas, esperadas]} con pesos"""
    o=defaultdict(lambda:np.zeros(2));ev=[]
    for b,x in sorted(por_bloque(L).items()):
        t,g,V,W=aplana(x);Z=zonas(x);u=t>=0;N=int(u.sum());cap=max(4,int(CAP*N));cn=np.bincount(t[u],minlength=len(V));tot=N*(N-1)/2;base={}
        for k,(d0,d1) in enumerate(DIS):
            c=np.zeros(4)
            for d in range(d0,d1+1):
                i=np.arange(len(t)-d);i=i[u[i]&u[i+d]];c+=np.bincount(zona(Z,i,i+d),minlength=4)
            base[k]=c/tot
        S={'todas':pares_iguales(t,cap),'parecidas':pares_vecinas(t,cap,V)}
        i,j,w=S['todas'];n=cn[t[i]]
        for nom,q in(('raras 2-3',n<=3),('4 a 9',(n>3)&(n<10)),('10 o mas',n>=10)):S[nom]=(i[q],j[q],w[q])
        gi,gj,gw=[],[],[]
        q=np.isin(t,np.flatnonzero(cn>cap));f=np.where(q,t,-1);S['frecuentes']=pares_iguales(f,10**9)
        for nom,(i,j,w) in S.items():
            if not len(i):continue
            i,j=np.minimum(i,j),np.maximum(i,j);d=j-i;zz=zona(Z,i,j)
            for k,(d0,d1) in enumerate(DIS):
                q=(d>=d0)&(d<=d1);ob=np.bincount(zz[q],weights=w[q],minlength=4)
                for z in range(4):o[nom,k,z]+=(ob[z],w.sum()*base[k][z])
                if lista and k<2 and nom in('todas','parecidas','frecuentes'):
                    for a,c_,z in zip(i[q],j[q],zz[q]):ev.append((nom,b,k+1,ZON[z],W[a],W[a+1] if k else '',W[c_],int(cn[t[a]]),x[0]['page'] if 0 else g[2][a]))
    return (dict(o),ev) if lista else dict(o)
CLA=['todas','raras 2-3','4 a 9','10 o mas','frecuentes','parecidas']
def l2(o,c,K,Z):
    s=sum((o[c,k,z] for k in K for z in Z if (c,k,z) in o),np.zeros(2));return math.log2((s[0]+.25)/(s[1]+.25))
MED=[(c,K,Z) for c in CLA for K in((0,),(1,),(0,1)) for Z in((0,),(2,),(0,1,2,3))]+[('todas',(2,),(0,)),('todas',(2,),(2,)),('parecidas',(2,),(0,)),('parecidas',(2,),(2,))]
def mide26(L):
    o=desglosa(L);m={q:l2(o,*q) for q in MED}
    for c in CLA:m['corte',c]=m[c,(0,1),(0,)]-m[c,(0,1),(2,)]
    m['_n']={q:sum((o[q[0],k,z] for k in q[1] for z in q[2] if (q[0],k,z) in o),np.zeros(2)).round(1).tolist() for q in MED};return m
def uno_p(a):return a,mide26(haz25(*a))
