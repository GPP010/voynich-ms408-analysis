"""Seccion 13: ajuste con los pliegos de ajuste y prueba final en la reserva. Salida: r36.txt"""
from marcador13 import *
from itertools import product
REJ=[('A1',l,{}) for l in('lat','ita')]+[('A3',l,{}) for l in('lat','ita')]+[('A2',l,dict(h=h,dis=d)) for l in('lat','ita') for h in(2,4,6) for d in(0,1)]+[('B',l,dict(pos=p,fus=f,hom=h)) for l in('lat','ita') for p in(0,1,2) for f in(0,8,20) for h in(0,1)]+\
 [('C',l,dict(k=k,modo=m,abr=a,ini=i)) for l in('lat','ita') for k,m in((1,'libre'),(2,'libre'),(3,'libre'),(2,'posicion'),(3,'posicion')) for a in(0,1) for i in(0,1)]+\
 [('D2','-',dict(back=b,mut=m)) for b in(10,45,120) for m in(.3,.5,.7)]+[('D3','-',dict(fil=f,tramo=t)) for f in(300,1440,4000) for t in(20,200)]
def uno(a):
    m,l,k,parte,s,cp=a;return a,todo(*genera(m,l,parte,s,con_capa=cp,**k),seed=s)
key=lambda m,l,k:(m,l,tuple(sorted(k.items())))
if __name__=='__main__':
    R=ref()
    with Pool(9) as p:G=p.map(uno,[(m,l,k,'aj',s,False) for m,l,k in REJ for s in range(2)],chunksize=2)
    A=defaultdict(list);[A[key(*a[:3])].append(M) for a,M in G];S={k:puntua(media(v),R,'aj') for k,v in A.items()};best={}
    print('== AJUSTE (pliegos de ajuste): desajuste medio (0 = igual, 1 = como el texto claro). Mejor y peor de cada submodelo')
    for (m,l,k),(P,H_,d) in S.items():
        if (m,l) not in best or d<best[m,l][1]:best[m,l]=(dict(k),d)
    for q,(k,d) in best.items():
        o=sorted(S[z][2] for z in S if z[:2]==q);print(q,k,f'{d:.2f}','| peor',f'{o[-1]:.2f}','de',len(o),'| puntos',{h:round(x,2) for h,x in S[key(*q,k)][1].items()})
    FIN=[(m,l,k) for (m,l),(k,_) in best.items()]+[('D1','-',{}),('claro','lat',{}),('claro','ita',{}),('markov2','-',{}),('barajado','-',{})]
    with Pool(9) as p:F=p.map(uno,[(m,l,k,'re',s,c) for m,l,k in FIN for c in(False,True) for s in range(5)],chunksize=1)
    Z=defaultdict(list);[Z[a[0],a[1],a[5]].append(M) for a,M in F];O={}
    print('\n== RESERVA: puntos por huella (1 cumple del todo). * = con capa de escriba')
    print(f"{'':16}"+'   '.join(str(h) for h in range(1,8))+'   total desaj.')
    for q,Ms in Z.items():
        M=media(Ms);P,H_,d=puntua(M,R,'re');O[q]=(M,P,H_,d,[puntua(x,R,'re')[1] for x in Ms]);print(f"{q[0]+' '+q[1]+(' *' if q[2] else ''):16}"+' '.join(f'{H_[h]:.2f}' for h in range(1,8))+f'  {sum(H_.values()):.2f}  {d:.2f}   '+' '.join(ver(H_[h])[0].upper() for h in range(1,8)))
    pickle.dump(dict(O=O,best=best,S=S),open(INT+'res13.pkl','wb'))
    K=[k for h in SUB for k in SUB[h]]
    for v in 'AB':
        print('\n==',v,'medidas en la reserva');print(f"{'':16}"+' '.join(f'{k:>6}' for k in K+['_tipos','_long','_sd','_rep','_alf']))
        for n,q in(('VOYNICH',R['V']['re','espacio'][v]),('cero',R['cero']['re'][v])):print(f'{n:16}'+' '.join(f"{q.get(k,float('nan')):6.2f}" for k in K+['_tipos','_long','_sd','_rep','_alf']))
        for q,(M,*_) in O.items():print(f"{q[0]+' '+q[1]+(' *' if q[2] else ''):16}"+' '.join(f'{M[v][k]:6.2f}' for k in K+['_tipos','_long','_sd','_rep','_alf']))
    print('\nAB',{q[0]+' '+q[1]+('*' if q[2] else ''):(round(o[0]['AB']['comun'],2),round(o[0]['AB']['div'],2)) for q,o in O.items()})
    print('d- interior / inicio de renglon (EVA), semilla 0:',{a[0]+' '+a[1]+('*' if a[5] else ''):(M['A']['_d'],M['B']['_d']) for a,M in F if a[4]==0 and a[0] in EVA})
