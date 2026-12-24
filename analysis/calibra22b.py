"""Lo que se mira antes de sellar: solo el interior de renglon, tamaños, y potencia con datos inventados. No usa los comienzos ni los finales de verdad de parrafo, renglon o etiqueta"""
from cierre22 import *
rg=np.random.default_rng(3);P=parrafos();F=filas(P);I=[x for x in F if x[1].startswith('interior')]
for g,s in GRP.items():
    print('==',g)
    for n,f in(('qo-',lambda w:w[0]=='q'),('o+galaza',lambda w:fina(w)=='o+galaza'),('ol-,or-',lambda w:fina(w)=='ol-,or-')):r=tasas22(cubo(P,[x for x in F if s(P[x[0]]) and x[1]!='abre parrafo' and x[1]!='tras dibujo'],f));print(f'   {n:9} tras -y {r[2]:.1f} % | tras consonante {r[3]:.1f} % | tras otra {r[4]:.1f} %')
C=Counter(x[1] for x in F);print(C)
# potencia del indice de permiso: comienzos inventados segun el sitio
def finge_(modo,rg):
    G=defaultdict(list);[G[(P[q]['lang'],P[q]['sec'],P[q]['mano']),s].append(w) for q,s,w in I];o=[x for x in F if x[1]!='comienzo de renglon']
    for q,s,w in F:
        if s=='comienzo de renglon':L=G[(P[q]['lang'],P[q]['sec'],P[q]['mano']),modo] or ['ol'];o.append((q,s,L[rg.integers(len(L))]))
    return o
for modo in('interior, tras consonante','interior, tras -y'):
    for g in('B','2 (B)','3 (B)'):
        R=[]
        for i in range(12):_,B,x,ic=(z:=permiso(P,finge_(modo,rg),GRP[g],lambda w:w[0]=='q',rg,100));R.append((x,ic[1]-ic[0],dic_permiso(*z)))
        print('verdad:',modo,g,'indice %.2f ancho %.2f'%(np.mean([r[0] for r in R]),np.mean([r[1] for r in R])),dict(Counter(r[2] for r in R)))
# falsos hallazgos de formas: comienzos sacados del interior sin mas
def nulo(rg):
    G=defaultdict(list);[G[P[q]['lang'],P[q]['sec'],P[q]['mano'],P[q]['hoja']].append(w) for q,s,w in I];o=list(I)
    for q,s,w in F:
        if s=='comienzo de renglon':
            L=G.get((P[q]['lang'],P[q]['sec'],P[q]['mano'],P[q]['hoja']))
            if L:o.append((q,s,L[rg.integers(len(L))]))
    return o
print('formas falsas por texto sin diferencias',[len(formas(P,nulo(rg),GRP['B'],'comienzo de renglon',seed=i)[0]) for i in range(10)])
O=fines(P);print('tamaños',Counter(x[2] for x in O),'| elegibles',Counter(x[2] for x in O if CM.match(x[3])))
B=lambda r:None if r!=r else 'corto' if r<.6 else 'medio' if r<.9 else 'lleno';print('largo relativo',Counter((x[2],B(x[4])) for x in O if x[2] in POS[1:3]))
N=Counter(x[2] for x in O if CM.match(x[3]))
for nom,q in(('cierre total',(.02,.26,.26,.06,.13)),('margen con resto',(.02,.26,.13,.06,.13)),('margen',(.02,.26,.03,.06,.13))):
    R=Counter()
    for _ in range(40):
        t=dict(zip(POS,q+(q[4],q[4])));x=[]
        for y in O:
            if CM.match(y[3]):x.append((y[0],y[1],'(d)' if y[2][:3]=='(d)' else y[2],'am' if rg.random()<t[y[2]] else 'al',1))
        U=cubo_f(x,esm,1);R[lectura(compara(U,POS[2],POS[1],rg,150),compara(U,POS[2],'(d)',rg,150,False),compara(U,POS[3],POS[1],rg,150))]+=1
    print('potencia -m, verdad:',nom,dict(R))
