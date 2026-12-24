"""Seccion 19, parte 1: ¿son -m y -ly/-ldy el mismo cierre de renglon, y que terminacion sustituyen?"""
from termina18 import *
LY=re.compile('ld?y$');EM=re.compile('m$');ZON=['Bot2','Baln','N1','Q2','Rec','f58','O-S','A-G']
def zonas():
    g=nombre();g['N1']=[u for u in unidades() if u['blo']=='B:Texto2'];o={}
    for z in ZON:
        L=[]
        for u in g[z]:
            for i,l in enumerate(u['L']):
                if len(l['ws'])>=3:L.append(dict(l,fin=i+1==len(u['L']) or u['L'][i+1]['page']!=l['page'] or u['L'][i+1]['ini']))
        o[z]=L
    return o
def cola(w):
    """prefijo hasta la ultima a/o, y lo que le sigue"""
    i=max(w.rfind('a'),w.rfind('o'));
    if i<0:return None,'sin a/o'
    t=w[i+1:];return w[:i+1],{'l':'l','r':'r','m':'m','ly':'ly','ldy':'ly','s':'s','':'nada','dy':'dy','y':'y'}.get(t,'in' if re.fullmatch('i*n',t) else 'otro')
CO=['l','r','in','s','nada','dy','y','otro','m','ly'];IC={c:i for i,c in enumerate(CO)}
def raiz(w):
    """lo que queda al quitar el cierre: (vocal, huesped)"""
    p=LY.sub('',w) if LY.search(w) else w[:-1];return (p[-1],p[:-1]) if p[-1:] in('a','o') else ('-',p)
def casos(L):
    """[(renglon, palabra, es cierre, fin de parrafo, posicion desde el final, signo que sigue)]"""
    return [(j,w,k==len(l['ws'])-1,l['fin'],len(l['ws'])-1-k,l['sep'][k+1] if k+1<len(l['ws']) else '$') for j,l in enumerate(L) for k,w in enumerate(l['ws']) if ok(w) and k]
def afin(a,b):
    A,B=Counter(a),Counter(b);n,m=len(a),len(b);return sum(math.sqrt(A[k]*B[k]/n/m) for k in A if k in B)
def raices_iguales(a,b,rg,n=999):
    """afinidad entre las raices de dos cierres, frente a repartir las etiquetas al azar. Devuelve afinidad/techo y p (cola baja)"""
    o=afin(a,b);T=list(a)+list(b);z=[]
    for _ in range(n):q=rg.permutation(len(T));z.append(afin([T[i] for i in q[:len(a)]],[T[i] for i in q[len(a):]]))
    z=np.array(z);return o/z.mean(),(1+(z<=o+1e-12).sum())/(n+1)
def razon(a,n,b,m):return math.log((a+.5)/(n-a+.5))-math.log((b+.5)/(m-b+.5))
def cierre(C,rx):
    F=[bool(rx.search(c[1])) for c in C if c[2]];I=[bool(rx.search(c[1])) for c in C if not c[2]];return razon(sum(F),len(F),sum(I),len(I)),100*np.mean(F),100*np.mean(I)
def fuente(L,k1=20,k2=4):
    """a igual prefijo, cuanto baja cada cola al cierre y cuanto suben m y ly. Devuelve cambio por renglon (puntos) de cada cola"""
    I=defaultdict(lambda:np.zeros(len(CO)));T=np.full(len(CO),.1);F=[]
    for _,w,f,_,_,_ in casos(L):
        p,c=cola(w)
        if p is None:continue
        if f:F.append((p,IC[c]))
        else:
            for q in(p,p[-2:],p[-1]):I[q][IC[c]]+=1
            T[IC[c]]+=1
    g=T/T.sum();o=np.zeros(len(CO));nr=len(L)
    for p,c in F:
        v=g
        for q,k in((p[-1],k1),(p[-2:],k1),(p,k2)):x=I.get(q) if q in I else 0*g;v=(x+k*v)/(x.sum()+k)
        o[c]+=1;o-=v
    return 100*o/nr
def remues(L,rg):
    g=defaultdict(list);[g[l['page']].append(l) for l in L];K=list(g);return sum((g[K[i]] for i in rg.integers(0,len(K),len(K))),[])
def conjunta(P,rg,n=999):
    """P: [(raices de -m, raices de -ly)] por zona. Afinidad media ponderada por el menor de los dos recuentos, con las etiquetas permutadas dentro de cada zona"""
    P=[(a,b) for a,b in P if min(len(a),len(b))>=5];w=np.array([min(len(a),len(b)) for a,b in P],float);w/=w.sum();o=sum(x*afin(a,b) for x,(a,b) in zip(w,P));z=np.zeros(n)
    for x,(a,b) in zip(w,P):
        T=list(a)+list(b)
        for i in range(n):q=rg.permutation(len(T));z[i]+=x*afin([T[j] for j in q[:len(a)]],[T[j] for j in q[len(a):]])
    return o/z.mean(),(1+(z<=o+1e-12).sum())/(n+1)
def dictamen(r,p):return 'mismas' if r>=.85 and p>=.01 else 'distintas' if r<.85 and p<.01 else 'sin decidir'
