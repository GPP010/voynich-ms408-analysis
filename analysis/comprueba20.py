"""Antes de sellar: ¿Naibbe con reglas de margen y tablas cambiadas por bloque se sigue descifrando? ¿Cuantas casillas cambian? Solo pliegos de ajuste."""
from duelo20 import *
tr=bloquea(lados('B',0)[0]);tr.update(bloquea(lados('A',0)[0]));RI=regla_izq(lados('A',0)[0]+lados('B',0)[0]);print('regla comun',{c:(round(p,2),dict(zip(SG,q.round(2)))) for c,(p,q) in RI.items()})
for x,v in(('E','A'),('L','A'),('H2','B'),('B2','B'),('S3','B')):
    W=interior(tr[x]);tx=letras('ita',v,{'E':'H1','L':'P1'}.get(x,x),0);print(x,'palabras que Naibbe puede escribir %.0f%%'%(100*escribibles(W)[1]),end=' ')
    for n in(0,20,60,None):
        Tb,h=cambia_tablas(W,tx,BAR[v],n);mo=[dict(n=8,ini=0) for _ in range(250)];w0=nrm(tx);o=naibbe20(mo,tx,random.Random(3),BAR[v],Tb,pmi(W),ta=(.2,.05),ed=np.mean(['ed' in w for w in W]),mi=np.mean([w[-1]=='m' for w in W]),RI=RI);i=mal=amb=0;U1=None
        for l in o:
            c,U1=lee(l,0,Tb,U1)
            for q in c:
                amb+=len(q)>1;g=[y for y in q if w0.startswith(y,i)]
                if not g:mal+=1;continue
                i+=len(max(g,key=len))
        A=[w for l in o for w in l[1:-1]];J=lambda f:sum(abs(Counter(map(f,A))[q]/len(A)-Counter(map(f,W))[q]/len(W)) for q in set(map(f,A))|set(map(f,W)))/2
        print(f'| {h} cambios: errores {mal}, ambiguas {100*amb/2000:.1f}%, distancia de finales {J(lambda w:w[-2:]):.2f}, comienzo con signo {100*np.mean([bool(DH.match(l[0])) for l in o]):.0f}%',end=' ')
    print()
