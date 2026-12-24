"""Seccion 27: medidas sobre media mitad de hojas"""
from modelo27 import *
from orden26 import indice
from pico26 import zonas,zona
def cerca(L):
    """vistas y esperadas al barajar cada pagina: [iguales, iguales raras y medias, parecidas] x [renglon d1, renglon d2, salto d1-2]"""
    o=np.zeros((2,3,3))
    for x in por_bloque(L).values():
        t,g,V,W=aplana(x);Z=zonas(x);u=t>=0;N=int(u.sum());cn=np.bincount(t[u],minlength=len(V));cap=max(4,int(CAP*N));ve={(a,b) for p in vecinas(V) for a,b in(p,p[::-1])};adj=defaultdict(list);[adj[a].append(b) for a,b in ve];pg=g[2];nP=pg.max()+1;pi=np.zeros(nP);pr=np.zeros(nP);pv=np.zeros(nP)
        for p in range(nP):
            c=Counter(t[u&(pg==p)].tolist());n=sum(c.values())
            if n<2:continue
            T=n*(n-1);pi[p]=sum(k*(k-1) for k in c.values())/T;pr[p]=sum(k*(k-1) for a,k in c.items() if cn[a]<=cap)/T;pv[p]=sum(k*c[b] for a,k in c.items() for b in adj.get(a,()) if b in c)/T
        for d in(1,2):
            i=np.arange(len(t)-d);i=i[u[i]&u[i+d]&(pg[i]==pg[i+d])];z=zona(Z,i,i+d)
            for q,k in((0,d-1),(2,2)):
                j=i[z==q];ig=t[j]==t[j+d];o[0,0,k]+=ig.sum();o[0,1,k]+=(ig&(cn[t[j]]<=cap)).sum();o[0,2,k]+=sum((a,b) in ve for a,b in zip(t[j].tolist(),t[j+d].tolist()));P=pg[j];o[1,0,k]+=pi[P].sum();o[1,1,k]+=pr[P].sum();o[1,2,k]+=pv[P].sum()
    return o
def agrup(L):
    """medida 1 de la seccion 25"""
    a=np.zeros(6);b=np.zeros(6)
    for x in por_bloque(L).values():
        t,g,V,W=aplana(x);u=t>=0;q=base_pares(g,u);i,j,w=pares_iguales(t,max(4,int(CAP*u.sum())));a+=np.bincount(nivel(g,i,j),weights=w,minlength=6);b+=w.sum()*q
    return math.log2(max(a[1:3].sum()/b[1:3].sum(),1e-3)/(a[5]/b[5]))
R2=lambda o,k,q:math.log2((o[0][k][:,q].sum()+.5)/(o[1][k][:,q].sum()+.5))
def objetivo(L):
    """las 5 cifras que ven los mandos, y su error aproximado"""
    o=cerca(L);z=[agrup(L)];e=[.15]
    for k in(0,2):
        for q in(0,1):z.append(math.log2((o[0,k,q]+.5)/(o[1,k,q]+.5)));e.append(1/math.log(2)/math.sqrt(o[0,k,q]+.5))
    return np.array(z),np.array(e)
CLV=['1 agrupacion en la pagina','2 parejas repetidas, sin partidas','3 orden propio de las parejas','4 distancia entre repeticiones','5 iguales cerca, en el renglon','6 a un signo cerca, en el renglon','7 renglon menos salto','8 palabras nuevas %']
BRU='_parejas con partidas'
def mide27(L,V,voc=None,seed=0):
    """L: texto en el molde de una mitad; V: palabras vistas en la mitad de ajuste (de la misma variedad). Devuelve las 8 claves y todo lo informativo"""
    M=mide25(L,seed,20);o=cerca(L);voc=voc or {w for l in L for w in l['ws']};ws=[w for l in L for w in l['ws'] if ok(w)];nu=[w for w in ws if w not in V];r=lambda k,q:R2(o,k,q);S=[0,2];I=indice(L,voc,'simetrico')
    m={CLV[0]:M[NOM[0]],CLV[1]:math.log2((I[1]+1)/(I[2]+1)),CLV[2]:I[0],CLV[3]:M[NOM[7]],CLV[4]:r([0],[0,1]),CLV[5]:r([2],[0,1]),CLV[6]:r(S,[0,1])-r(S,[2]),CLV[7]:100*len(nu)/len(ws)}
    m['_25']={k:x for k,x in M.items()};m[BRU]=M[NOM[3]];m['_cerca']=o;m['_nuevas']=set(nu);m['_orden']=indice(L,voc,'sin quitar')[0];return m
