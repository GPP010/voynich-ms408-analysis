"""Seccion 27, duelo sellado en las mitades de prueba. Uso: corre27.py claves | bruto | nueve | palabras"""
import sys
from calibra27 import *
from juicio27 import *
def _voy(a):
    v,h,q=a;return a,mide27([l for l in mitad(v,1-h) if l['fold']!=q],VIS[v,h],{w for l in mitad(v,1-h) for w in l['ws']},1)
def claves(CLV=CLV):
    J=[(v,h,q) for v in 'AB' for h in(0,1) for q in [None]+sorted({l['fold'] for l in mitad(v,1-h)})]
    with Pool(8) as p:Z=dict(p.map(_voy,J,chunksize=1))
    M,B,sim=tabla27(CLV,CLV[1]!=BRU);x={v:np.array([np.mean([Z[v,h,None][k] for h in(0,1)]) for k in CLV]) for v in 'AB'};se={}
    for v in 'AB':
        t=0
        for h in(0,1):H=np.array([[m[k] for k in CLV] for (a,b,q),m in Z.items() if (a,b)==(v,h) and q]);n=len(H);t=t+(n-1)/n*((H-H.mean(0))**2).sum(0)/4
        se[v]=np.sqrt(t)
    r=juzga27(x,B);ver,p1,p2=veredicto(r['total'],sim);print('\n######## VOYNICH, mitades de prueba')
    for v in 'AB':
        print(f'== {v}')
        for k,n in enumerate(CLV):print(f'  {n:36} Voynich {x[v][k]:7.2f} (±{se[v][k]:.2f}; mitades {Z[v,0,None][n]:.2f} y {Z[v,1,None][n]:.2f}) | '+' | '.join(f"{m} {B[m,v][0][k]:.2f} (z {r['z'][m,v][k]:+.1f}{' FALLA' if abs(r['z'][m,v][k])>TOPE else ''})" for m in('S1','S2')),f"| ventaja {r['d'][v][k]:+.2f}")
    for b,K in BAT.items():print(f'  bateria {b:22} ventaja de S1: A {r["d"]["A"][K].sum():+.2f}, B {r["d"]["B"][K].sum():+.2f}')
    print(f"VENTAJA TOTAL {r['total']:+.2f} -> {ver} (p si fuera S1 {p1:.3f}; p si fuera S2 {p2:.3f})");[print(f"{m}: {'CAE' if r['cae'][m][0] else 'AGUANTA'} | falla en las dos variedades: {[CLV[k] for k in r['cae'][m][1]]} | por variedad {({v:[k+1 for k in K] for v,K in r['cae'][m][2].items()})}") for m in('S1','S2')]
    for h in(0,1):
        t={}
        for m in('S1','S2'):
            for v in 'AB':t[m,v]=bandas27(np.array([[carga27(m)[m,v,h,s][k] for k in CLV] for s in range(1000,1000+NT)]))
        y={v:np.array([Z[v,h,None][k] for k in CLV]) for v in 'AB'};q=juzga27(y,t);print(f'solo la mitad {1-h} como prueba: ventaja {q["total"]:+.2f} | caen',{m:q['cae'][m][0] for m in('S1','S2')})
    pickle.dump((Z,x,se,r,ver,B),open(INT+('voy27.pkl' if CLV[1]!=BRU else 'voy27b.pkl'),'wb'))
def pruebas9():
    from corre22b import T,R,extra,puntos,med
    G=defaultdict(list);[G[a[0]].append(M) for a,M in pickle.load(open(INT+'cal27_9.pkl','rb'))];S={}
    print('9 pruebas locales (libro entero; cada mitad, escrita sin haberla visto)')
    for m,L in G.items():
        t,h,M,P=puntua24(L);ind=[puntua24([x])[0] for x in L];_,_,p8,p9=extra(L);S[m]=np.array([sum(puntos(M,b,R)[1].values()) for b in R['B']])+p8+float(np.mean(p9));print(f'  {MODN27[m]:30} total {t:.2f} | '+' '.join(f'{x:.2f}' for x in h)+f' | textos sueltos {np.mean(ind):.2f} ({min(ind):.2f} a {max(ind):.2f})');print('     sin nota entera:',{k:(round(M[k[0]][k[1]],3),round(T[k[0]][k[1]],3)) for k,p in P.items() if p<1})
    d=S['S1']-S['S2'];print(f'  S1 menos S2 {d.mean():+.2f}; S1 gana en el {100*np.mean(d>1e-9):.0f} % de 200 remuestreos del Voynich, S2 en el {100*np.mean(d<-1e-9):.0f} %');pickle.dump({m:puntua24(L)[:2] for m,L in G.items()},open(INT+'nueve27.pkl','wb'))
def _bolsa(a):
    h,s,lg=a;BB=bolsa27(h,s);gr,K,mi,m,q=clave(h,s,lg);o={}
    for k,x in enumerate(TODOS):B=BB[x];f=.85*B.f+.15*B.ff;g=np.array([K[w] for w in B.W]);z=f*(q/np.maximum(m[:,k],1e-9))[g];o[x]=(dict(zip(B.W,f)),dict(zip(B.W,z/z.sum())))
    return a,o
def palabras():
    from palabras21 import Escape,UnCambio
    with Pool(8) as p:PB=p.map(_bolsa,[(h,s,lgs(s)) for h in(0,1) for s in range(1000,1016)],chunksize=1)
    C={m:carga27(m) for m in('S1','S2')};F=[];ac={}
    for v in 'AB':
        for h in(0,1):
            te=mitad(v,1-h);tr=mitad(v,h);VT=VIS[v,h]|VIS['B' if v=='A' else 'A',h];E=Escape([w for l in tr for w in l['ws'] if ok(w)]);real={w for l in te for w in l['ws'] if ok(w)}-VT
            for b in BLK[v]:
                q=[o[v,b] for (g,_,_),o in PB if g==h];U=UnCambio([w for l in tr if blk(l)==b for w in l['ws'] if ok(w)])
                for l in te:
                    if blk(l)!=b:continue
                    for w in l['ws']:
                        if ok(w) and w not in VT:
                            e=E(w);p=[np.mean([o[i].get(w,0.) for o in q]) for i in(0,1)]+[U(w)];F.append((v,l['fold'],w,*[-math.log2(.95*x+.05*e) for x in p],p[0]>0))
            for m in C:
                for s in range(1000,1000+NT):N_={w for w in C[m][m,v,h,s]['_nuevas'] if w not in VT};ac.setdefault((m,v),{}).setdefault(s,[0,0,0]);z=ac[m,v][s];z[0]+=len(N_&real);z[1]+=len(N_);z[2]+=len(real)
    print('bits por palabra nunca vista en la mitad de ajuste (de ninguna variedad): S1 | S2 | palabra conocida con un signo cambiado')
    for v in 'AB':
        X=[f for f in F if f[0]==v];H=sorted({f[1] for f in X});g=np.random.default_rng(1);A=np.array([f[3:6] for f in X]);fo=np.array([f[1] for f in X]);bo=[]
        for _ in range(500):
            i=np.concatenate([np.flatnonzero(fo==q) for q in g.choice(H,len(H))]);bo.append([A[i,1].mean()-A[i,0].mean(),A[i,2].mean()-A[i,0].mean()])
        bo=np.array(bo);print(f'  {v}: {len(X)} palabras | '+' | '.join(f'{x:.2f}' for x in A.mean(0))+f' | S2 menos S1 {A[:,1].mean()-A[:,0].mean():+.2f} ({np.percentile(bo[:,0],2.5):+.2f} a {np.percentile(bo[:,0],97.5):+.2f}); un signo menos S1 {A[:,2].mean()-A[:,0].mean():+.2f} ({np.percentile(bo[:,1],2.5):+.2f} a {np.percentile(bo[:,1],97.5):+.2f}) | en la bolsa {100*np.mean([f[6] for f in X]):.0f} %')
        a=[np.array(list(ac[m,v].values())) for m in('S1','S2')];print(f'  {v}: aciertos por texto (palabras nuevas distintas que el modelo escribe y el Voynich tambien, de {a[0][0,2]}): '+' | '.join(f'{m} {x[:,0].mean():.0f} ± {x[:,0].std():.0f} de {x[:,1].mean():.0f} escritas ({100*x[:,0].sum()/x[:,1].sum():.1f} %)' for m,x in zip(('S1','S2'),a)))
    pickle.dump((F,ac),open(INT+'pal27.pkl','wb'))
if __name__=='__main__':{'claves':claves,'bruto':lambda:claves(CLB),'nueve':pruebas9,'palabras':palabras}[sys.argv[1]]()
