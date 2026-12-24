"""Seccion 23, posterior al sello: ¿distingue las dos causas el control que quita el ancho propio de cada pareja (aprendido en otros pliegos)? Textos inventados de calibra23.py"""
from calibra23 import *
def propio(s,u,enc):
    h=np.array([q['h'] for q in s]);g=defaultdict(list);[g[PA(q)].append(i) for i,q in enumerate(s)];pe=np.zeros(len(s))
    for I in g.values():
        I=np.array(I)
        for x in set(h[I]):o=I[h[I]!=x];pe[I[h[I]==x]]=u[o].sum()/(len(o)+enc)
    return u-pe
def pend(s,rg):
    u=aditivo(s,np.array([q['y'] for q in s]),[FO_,IZ,DE]);o=[]
    for w in(u,propio(s,u,4),propio(s,u,40)):t=tramo(w,[q['p'] for q in s],NT);m=medias(w,t);l=recta(sum(hist(s,t,NT,rg).values()),m-w.mean());o+=[l[1],caida(l,m)[0]]
    return o
def f(a):t,b,sd=a;return t,b,pend(inventa(t,b,sd),np.random.default_rng(sd))
if __name__=='__main__':
    C=[('lugar',0.),('lugar',-.7),('pareja',-.7)]
    with Pool(4) as p:X=p.map(f,[(t,b,900+s) for t,b in C for s in range(24)],chunksize=1)
    print('real: pendiente y muy ancho/estrecho; limpio, sin ancho propio (4), (40)',np.round(pend(base(),np.random.default_rng(0)),2))
    for t,b in C:a=np.array([z[2] for z in X if z[:2]==(t,b)]);print(t,b,'media',a.mean(0).round(2),'| de',np.percentile(a,5,axis=0).round(2),'a',np.percentile(a,95,axis=0).round(2))
