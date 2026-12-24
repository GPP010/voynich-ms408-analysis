"""EXPLORATORIO, segunda tanda: Botanica B de otras manos, eje A->B, control de 'misma hoja' y barajas intermedias. Salida r54.txt"""
from salto15 import *
import naibbe15 as N15
def ejes():
    V=folios('A',('H1','P1'))+folios('B',('H2','B2','S3','H3','H5'));m=Med(V);g=lambda f:ix(V,f);t=lambda u:u['cua'] in TARD
    E=g(lambda u:u['sec']=='H1' and not t(u));L=g(lambda u:u['sec']=='H1' and t(u));P=g(lambda u:u['sec']=='P1');H2=g(lambda u:u['sec']=='H2');B2=g(lambda u:u['sec']=='B2');S3=g(lambda u:u['sec']=='S3');H3=g(lambda u:u['sec']=='H3');H5=g(lambda u:u['sec']=='H5')
    pl=placebo(m,E,H2);p1=placebo(m,E,H2,1);print('EJE Botanica A temprana (0) -> Botanica B mano 2 (1), piezas en tercios');print(f"  Botanica O,Q {m.lam(L,E,H2):+.2f} (O1 {m.lam([i for i in L if m.h[i]=='O1'],E,H2):+.2f}, Q1 {m.lam([i for i in L if m.h[i]=='Q1'],E,H2):+.2f}) | Farmaceutica {m.lam(P,E,H2):+.2f} "+' '.join(f"{h} {m.lam([i for i in P if m.h[i]==h],E,H2):+.2f}" for h in('O2','S1','S2'))+f" | placebo 2 hojas ±{pl.std():.2f} (max {pl.max():.2f}), 1 hoja ±{p1.std():.2f} | Balnearia {m.lam(B2,E,H2):+.2f} Recetas {m.lam(S3,E,H2):+.2f}")
    for nm,X_ in(('Balnearia mano 2',B2),('Recetas mano 3',S3)):
        z=[]
        for h in sorted({m.h[i] for i in H2}):I=[i for i in H2 if m.h[i]==h];z.append(m.lam(I,[i for i in H2 if m.h[i]!=h],X_))
        y=[m.lam([i for i in X_ if m.h[i]==h],H2,[i for i in X_ if m.h[i]!=h]) for h in sorted({m.h[i] for i in X_})]
        print(f"EJE Botanica B mano 2 (0) -> {nm} (1): Botanica mano 3 (Q2) {m.lam(H3,H2,X_):+.2f} | Botanica mano 5 {m.lam(H5,H2,X_):+.2f} | cada hoja de Botanica mano 2 "+' '.join(f'{q:+.2f}' for q in z)+' | cada hoja de la otra '+' '.join(f'{q:+.2f}' for q in y))
    d=lambda a,b:dist(m.d2(a,b));print('distancias: Bot.B mano 2-mano 5 %.2f | mano 5-Balnearia %.2f | mano 5-Recetas %.2f | mano 2-Balnearia %.2f | mano 2-Recetas %.2f | Balnearia-Recetas %.2f'%(d(H2,H5),d(H5,B2),d(H5,S3),d(H2,B2),d(H2,S3),d(B2,S3)))
def hoja_celso(a):
    l,s=a;U=[u for u in folios('A',('H1',)) if u['cua'] not in TARD];V=rellena_f(U,obra(l),s*997);m=Med(V);x=misma_hoja(m,list(range(len(V))));dg=np.diag(m.G);ad=[dg[i]+dg[i+1]-2*m.G[i,i+1] for i in range(len(V)-1) if V[i]['cua']==V[i+1]['cua'] and m.h[i]!=m.h[i+1]];return l,x,float(np.mean(ad))
if __name__=='__main__':
    ejes();N15.FOR=[('una tabla con %d de 78 cartas'%x,('x',x)) for x in(20,28,36,44)]
    src=open('naibbe15.py').read();ns={'__name__':'x'};src=src.replace("        if f and f[0]=='l' and q:","        if f and f[0]=='x':k=f[1];o_=(78-k)/5;p=[k]+[round(o_)]*5 if q else [round(o_)]*4+[k,round(o_)]\n        if f and f[0]=='l' and q:").replace("FOR=[('igual',None)]","FOR=[('una tabla con %d de 78 cartas'%x,('x',x)) for x in(20,28,36,44)];_z=[('igual',None)]");open('intermedios/naibbe15x.py','w').write(src)
    sys.path.insert(0,'intermedios');import naibbe15x as X5
    with Pool(9) as p:C=p.map(hoja_celso,[(l,s) for l in('celso2','celso5','celso7') for s in range(3)],chunksize=1);Z=p.map(X5.uno,[(c,l,i,s) for c in CON for l in('lat','ita') for i in range(4) for s in range(5)],chunksize=1)
    print('\nCelso vertido folio a folio en Botanica A: misma hoja %.2f, otra hoja %.2f, contiguos de hojas distintas %.2f (dist^2)'%(np.mean([c[1][0] for c in C]),np.mean([c[1][1] for c in C]),np.mean([c[2] for c in C])))
    G=defaultdict(list);[G[a[0],a[2]].append(m) for a,m in Z if m]
    for c in CON:
        for i in range(4):m=np.array(G[c,i]);print(f"{c:12} tabla principal distinta en cada seccion, {X5.FOR[i][1][1]} de 78 cartas: Ip {m[:,0].mean():+.3f} E {m[:,1].mean():+.4f} ({m[:,1].min():+.4f} a {m[:,1].max():+.4f}) seccion {m[:,6].mean():.2f}")
