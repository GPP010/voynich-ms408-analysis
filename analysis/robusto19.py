"""Sensibilidades del duelo: tolerancias, dudosos unidos, semillas sueltas, huellas que no dependen de las formas; numero de parametros tomados del Voynich"""
from corre19b import *
Z=junta19();s=open('duelo14.py').read();src=s[s.index('def puntos'):s.index('def desajuste')];F={'.15':puntos}
for f in('.1','.2'):g={**globals()};exec(src.replace('.15*abs(d)',f+'*abs(d)'),g);F[f]=g['puntos']
print('total de 9 con tolerancia 0,10 | 0,15 | 0,20 | dudosos unidos || por semilla (min-max) || huellas 3+5+7 y pruebas 8+9')
for q in FAM:
    M=med(Z[q]);_,_,p8,p9=extra(Z[q]);e=p8+np.mean(p9);t=lambda h:sum(h.values());S=[t(puntos(m,T,R)[1])+extra([m])[2]+np.mean(extra([m])[3]) for m in Z[q]];h=puntos(M,T,R)[1]
    print(f'{NOM[q]:34}',' | '.join(f'{t(x)+e:.2f}' for x in(F['.1'](M,T,R)[1],h,F['.2'](M,T,R)[1],puntos(M,R['V']['union',None],R)[1])),f'|| {min(S):.2f}-{max(S):.2f} || {h[3]+h[5]+h[7]+e:.2f}')
b=defaultdict(list)
for v in 'AB':
    for l in lados(v,0)[0]:b[blk(l)].append(l)
A=[w for L in b.values() for w in interior(L)];C=Comp(A);n={x:sum(f!=1 for f in C.pesos(interior(L)).values()) for x,L in b.items()};t1=sum(len(set(w)) for w in []);print('pesos por bloque en Piezas-pares',n,'total',sum(n.values()),'| contextos de la base comun:',len(C.c2),'| palabras de ajuste',len(A),'| Naibbe + cierre + e+d: 15 (tres tasas por bloque) | Piezas-16: 80 + 10 | barajado: todas las palabras')
U=set(A);te=[w for v in 'AB' for l in lados(v,0)[1] for w in l['ws'] if ok(w)];print('Voynich de prueba: %% de palabras ya vistas en el ajuste %.0f'%(100*np.mean([w in U for w in te])))
print('Piezas-pares, huella 3 por submedida:',{(v,k):puntos(med(Z['Ppares','-']),T,R)[0].get((v,k)) for v in 'AB' for k in('uni','ini')},' Naibbe:',{(v,k):puntos(med(Z['Ncd','lat']),T,R)[0].get((v,k)) for v in 'AB' for k in('uni','ini')})
