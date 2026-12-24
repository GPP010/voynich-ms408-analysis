"""Solo el eje (piezas); no mira d- ni -m. Salida r60.txt"""
from escala17 import *
if __name__=='__main__':
    D_=Dat();NP=len(D_.part);Z=[D_.eje(t) for t in range(NP)];L=np.array([z[0] for z in Z]);N=np.array([z[1] for z in Z]);print('hojas',D_.nu,'piezas',D_.X.shape[1],'renglones',D_.nl)
    nv=N.mean(0);l=L.mean(0)
    for b in sorted(set(D_.b)):k=np.flatnonzero(D_.b==b);print(b,len(k),'media %.2f'%l[k].mean(),'desv. observada en media X %.3f'%L[:,k].std(1,ddof=1).mean() if len(k)>1 else '','ruido %.3f'%math.sqrt(nv[k].mean()),'real %.3f'%math.sqrt(max(0,(L[:,k].var(1,ddof=1).mean()-nv[k].mean()))) if len(k)>1 else '',' '.join(f"{D_.U[i]['u'][0]}:{l[i]:.2f}" for i in k[np.argsort(l[k])]))
    # direcciones: ¿O-S esta en la linea A-B? productos entre mitades independientes
    A=D_.b=='A:A-G';O=D_.b=='A:O-S';Bq=np.char.startswith(D_.b,'B:');X1=np.mean([D_.perfil(t,(0,1)) for t in range(1)],0);rg=np.random.default_rng(0)
    def cosn(ia,ig1,ig2,t0=20):
        o=[]
        for t in range(t0):
            P,Q=D_.perfil(t,(0,1)),D_.perfil(t,(2,));f=lambda M,i:M[i].mean(0);u1,u2=f(P,ig1)-f(P,ia[0]),f(Q,ig1)-f(Q,ia[0]);v1,v2=f(P,ig2)-f(P,ia[1]),f(Q,ig2)-f(Q,ia[1]);o.append(((u1@v2+u2@v1)/2,u1@u2,v1@v2))
        o=np.mean(o,0);return o[0]/math.sqrt(max(1e-9,o[1]*o[2])),math.sqrt(max(0,o[1])),math.sqrt(max(0,o[2]))
    a=np.flatnonzero(A);bs={'O-S':np.flatnonzero(O),'B todo':np.flatnonzero(Bq),'Bot B':np.flatnonzero(D_.b=='B:Bot2'),'Baln':np.flatnonzero(D_.b=='B:Baln2'),'Rec':np.flatnonzero(D_.b=='B:Rec3')}
    for x,y in(('O-S','B todo'),('O-S','Bot B'),('O-S','Baln'),('O-S','Rec'),('Bot B','Baln'),('Bot B','Rec'),('Baln','Rec')):
        def una(r=None):
            f=lambda i:i if r is None else r.choice(i,len(i));s=rg.permutation(a) if r is None else r.permutation(a);h=len(a)//2;return cosn((f(s[:h]),f(s[h:])),f(bs[x]),f(bs[y]),6)
        o=np.mean([una() for _ in range(8)],0);bo=[una(rg)[0] for _ in range(60)];print(f'coseno desde A-G hacia {x} y hacia {y}: {o[0]:.2f} ({np.percentile(bo,5):.2f} a {np.percentile(bo,95):.2f}); largos {o[1]:.2f} y {o[2]:.2f}')
