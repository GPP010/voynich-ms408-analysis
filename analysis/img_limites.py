"""EXPLORATORIO: ¿influyen los limites laterales puestos a mano? Salida: r32.txt"""
import warnings;warnings.filterwarnings('ignore')
from img_contrastes import *
from img_lote2 import LIM,_L
from collections import Counter
TX={'f104r','f108r','f111r','f58r','f76r','f1r'}  # folios sin dibujo al final del renglon
K=lambda q:(q['p'],R[q['u']]['tr'],R[q['u']]['n'])
us={(u['p'],u['tr'],u['n']) for u in R};L0={(p,t,n) for p,a in _L.items() for t,b in a.items() for n in b}
fin={k for k,v in LIM.items() if k[0] in TX and v[1]>0};izq={k for k in LIM if k[0] in TX}-fin
print('renglones con limite a mano:',len(LIM),'; no casan con ningun trozo:',len(set(LIM)-us),'; anadidos o cambiados en la segunda pasada: nuevos',len(set(LIM)-L0))
print('fin de renglon en folios sin dibujo al final:',len(fin),dict(Counter(k[0] for k in fin)),'| solo inicio en esos folios:',len(izq),dict(Counter(k[0] for k in izq)))
print('junto a dibujos (resto):',len(LIM)-len(fin)-len(izq))
for et,ex in(('todos',set()),('sin los de fin de renglon sin dibujo',fin),('sin ningun renglon limitado en esos seis folios',fin|izq),('sin ningun renglon con limite a mano',set(LIM))):
    E=[q for q in esp if K(q) not in ex];print('\n'+et,'| espacios',len(E))
    for c in list(CO)[:5]:
        r,a,b=dif(c,'Dnuc',W0,E);x,z=ic(r),ic(r,99);print(f"  {c:<18} {a}/{b} {r[0]:+.2f} [{x[0]:+.2f},{x[1]:+.2f}] 99% [{z[0]:+.2f},{z[1]:+.2f}] {dec(r)}")
