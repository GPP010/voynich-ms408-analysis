"""Seccion 27, POSTERIOR al sello: curva de distancia y repeticion cercana por clases, Voynich y modelos"""
from juicio27 import *
Z=pickle.load(open(INT+'voy27.pkl','rb'))[0]
from medidas27 import R2
for v in 'AB':
    for j,n in((1,'distancia 1-2'),(2,'distancia 3-5')):print(v,n,'Voynich %.2f'%np.mean([Z[v,h,None]['_25']['_dist'][j] for h in(0,1)]),{m:'%.1f (%.1f a %.1f)'%(lambda D:(D.mean(),*np.percentile(D,[2.5,97.5])))(np.array([np.mean([carga[m][m,v,h,s]['_25']['_dist'][j] for h in(0,1)]) for s in range(1000,1032)])) for carga in [{q:carga27(q) for q in('S1','S2')}] for m in('S1','S2')})
    for k,n in((0,'iguales'),(1,'iguales raras y medias'),(2,'a un signo')):
        f=lambda M:[2**R2(M['_cerca'],[k],q) for q in([0],[1],[2])];print('  ',v,n,'renglon d1, d2, salto: Voynich',np.round(np.mean([f(Z[v,h,None]) for h in(0,1)],0),2),{m:np.round(np.mean([f(M) for a,M in carga27(m).items() if a[1]==v],0),2).tolist() for m in('S1','S2')},'casos Voynich',sum(Z[v,h,None]['_cerca'][0][k] for h in(0,1)))
