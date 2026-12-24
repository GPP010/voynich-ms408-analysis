"""Seccion 23, medidas selladas. Uso: corre23.py enlace | controles"""
import sys
from hueco23 import *
from calibra23 import Pool
def ic(x):return '(%.2f a %.2f)'%tuple(np.percentile(x,(2.5,97.5)))
def linea(n,R,k):
    o,B,z=R[k];K=len(z);print(f'   {k:<8}',' | '.join(f'{o[i]:.2f} {ic(B[:,i])}' for i in range(K)),f'| pendiente {o[-1]:.2f} {ic(B[:,-1])}')
def bloque(a):
    n,s=a;Z=espacios();f={'todo':lambda q:True,'A':lambda q:q['v']=='A','B':lambda q:q['v']=='B','mano 2':lambda q:q['m']=='2','mano 3':lambda q:q['m']=='3','con dudosos':lambda q:True}[n];Y=[q for q in Z if f(q) and (n=='con dudosos' or not q['dud'])];rg=np.random.default_rng(s);return n,len(Y),tres(Y,rg,400),pendiente_pareja(Y,rg)
def controles():
    rg=np.random.default_rng(2323);Z=espacios();s=[q for q in Z if not q['dud']]
    print('== dudoso frente a seguro de ancho parecido')
    for v,Y in(('todo',Z),('A',[q for q in Z if q['v']=='A']),('B',[q for q in Z if q['v']=='B'])):
        o,B,n,m=dudoso(Y,rg);d=B[:,0]-B[:,1];print(f'  {v}: dudoso {o[0]:.2f} {ic(B[:,0])} n {n[0]} ancho {m[0]:.2f} | seguro {o[1]:.2f} {ic(B[:,1])} n {n[1]} ancho {m[1]:.2f} | diferencia {o[0]-o[1]:.2f} {ic(d)}')
    print('\n== qo- tras -y')
    for v in 'BA':
        R=qo([q for q in s if q['v']==v],rg);print(' ',v,'log razon por tramo',' | '.join(f'{R[0][i]:.2f} {ic(R[1][:,i])}' for i in range(4)),f'| pendiente {R[0][-1]:.2f} {ic(R[1][:,-1])} | muy ancho/estrecho {caida(R[0],R[2])[0]:.2f} {ic(caida(R[1],R[2]))}',regla({'limpio':R,'bruto':R,'soltura':R})[0] if v=='B' else '')
    P=parrafos();F=filas(P);print('\n== de las palabras en o-, % con horca detras (libro entero)');h={}
    for v in 'BA':
        for t in SIT:Y=[w for q,x,w in F if x==t and P[q]['lang']==v and w[0]=='o' and len(w)>1];h[v,t]=100*np.mean([w[1] in Gq for w in Y]);print(f'  {v} {t}: {h[v,t]:.1f} % de {len(Y)}')
    for v in 'BA':
        o,B,n,m=o_horca([q for q in s if q['v']==v],rg);cr=h[v,'comienzo de renglon']-np.mean([h[v,t] for t in SIT[2:5]]);x=regla_o(o,B,cr);print(f'  {v} por cuartil de ancho {m.round(2)}: {o.round(1)} n {n} | muy ancho - estrecho {x[1][0]:.1f} puntos ({x[1][1]:.1f} a {x[1][2]:.1f}); caida al empezar renglon {cr:.1f} ->',x[0])
    print('\n== qo- y o+horca segun la soltura del renglon (los demas huecos), % de palabras')
    for v in 'BA':
        Y=[q for q in s if q['v']==v];u=soltura(Y,np.array([q['y'] for q in Y]));t=tramo(u,[q['p'] for q in Y],3);print(' ',v,'qo- tras -y',[round(100*np.mean([q['w'][:2]=='qo' for q,k in zip(Y,t) if k==i and q['a']=='y']),1) for i in range(3)],'o+horca',[round(100*np.mean([q['b']=='o' and q['w'][1:2]!='' and q['w'][1:2] in Gq for q,k in zip(Y,t) if k==i]),1) for i in range(3)])
    print('\n== tras un dibujo y en la segunda palabra (libro entero), % de palabras')
    for v in 'BA':
        c=defaultdict(list)
        for p in P:
            if p['lang']!=v:continue
            for l in p['L']:
                ws,sp=l['ws'],l['sep']
                for i in range(1,len(ws)):
                    a,w=ws[i-1],ws[i]
                    if not(ok(a) and ok(w)):continue
                    k=('dibujo' if sp[i]=='|' else 'espacio' if sp[i]=='.' else None);y='tras -y' if a[-1]=='y' else 'tras otra'
                    if k:c[k,y].append(fina(w))
                    if k=='espacio' and i<=3:c[f'palabra {i+1}',y].append(fina(w))
        for k,L in sorted(c.items()):print(f"  {v} {k}: qo- {100*np.mean([x[:2]=='qo' for x in L]):.1f} | o+horca {100*np.mean([x=='o+galaza' for x in L]):.1f} | n {len(L)}")
if __name__=='__main__':
    if sys.argv[1]=='controles':controles();sys.exit()
    N=['todo','A','B','mano 2','mano 3','con dudosos']
    with Pool(6) as p:X=p.map(bloque,[(n,2300+i) for i,n in enumerate(N)],chunksize=1)
    for n,k,R,c in X:
        print(f'\n== {n}: {k} espacios. Fuerza por tramo ({", ".join(NOMT)}; soltura: renglon apretado, medio, suelto)')
        for q in('bruto','limpio','soltura'):linea(n,R,q)
        v=regla(R,c[1]);print('   muy ancho/estrecho %.2f (%.2f a %.2f)'%v[2],'| ancho segun preferencia de la pareja %.3f (%.3f a %.3f)'%(c[0],*c[1]),'sin',c[2][0],'%.3f'%c[2][1],'sin',c[3][0],'%.3f'%c[3][1],'| varianza %.3f'%c[4]);print('   VEREDICTO:',v[0],'|',v[1],'' if n=='todo' else '(solo informa)')
