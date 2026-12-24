"""Parte 3a sellada: las 9 pruebas con la regla izquierda ampliada. 'final N|P' ; 'tabla'"""
from duelo21 import *
from corre20b import puntos,NOM
def final(g,S=range(8)):
    P=parametros();J=[(m,l,n,s,P[m,l]) for s in S for m,l,n in FAM21 if (m[0]=='N')==(g=='N')]
    with Pool(8) as p:pickle.dump(p.map(_f,J,chunksize=1),open(INT+f'fin21{g}.pkl','wb'))
def junta21():
    Z=defaultdict(list)
    for q,s,M in junta20('fin20'):Z[q[0],q[1],0].append(M)
    for g in 'NP':
        for q,s,M in pickle.load(open(INT+f'fin21{g}.pkl','rb')):Z[q].append(M)
    return Z
def tabla():
    Z=junta21();Q=sorted([(m,l,0) for m,l,n in FAM21 if n==1]+FAM21,key=lambda q:([*NOM21].index(q[0]),q[2]));O={};RG=['regla de la seccion 20','+ y- por o- ante galaza','+ y- por o- y signo + o-'];t=lambda h:sum(h.values())
    print(f"{'':56}"+'    '.join(map(str,range(1,8)))+'   suma7  8    9   total | huella 3: uni A B, ini A B (Voynich %.2f %.2f, %.2f %.2f)'%(T['A']['uni'],T['B']['uni'],T['A']['ini'],T['B']['ini']))
    for q in Q:M=med(Z[q]);h=puntos(M,T,R)[1];_,pl,p8,p9=extra(Z[q]);O[q]=(M,h,p8+float(np.mean(p9)));print(f'{NOM21[q[0]]:27}{RG[q[2]]:28}',' '.join(f'{h[k]:.2f}' for k in h),f' {t(h):.2f}  {p8:.2f} {np.mean(p9):.2f}  {t(h)+O[q][2]:.2f} | {M["A"]["uni"]:.2f} {M["B"]["uni"]:.2f}, {M["A"]["ini"]:.2f} {M["B"]["ini"]:.2f}','por semilla ini B %.2f-%.2f'%(min(m['B']['ini'] for m in Z[q]),max(m['B']['ini'] for m in Z[q])))
    Sg={q:np.array([t(puntos(O[q][0],b,R)[1]) for b in R['B']]) for q in Q};f=lambda d:'%.0f%% (%+.2f)'%(100*np.mean(d>1e-9),d.mean());print('\n% de 200 remuestreos: ampliada frente a la de la seccion 20 (9 pruebas) | frente al barajado con la misma regla (7) | (9)')
    for q in Q:
        if q[2]:b=(q[0],q[1],0);v=('Vm','-',q[2]);print(f'  {NOM21[q[0]]:27}{RG[q[2]]:28}',f(Sg[q]+O[q][2]-Sg[b]-O[b][2]),'|',f(Sg[q]-Sg[v]),'|',f(Sg[q]+O[q][2]-Sg[v]-O[v][2]))
if __name__=='__main__':{'final':lambda:final(sys.argv[2]),'tabla':tabla}[sys.argv[1]]()
