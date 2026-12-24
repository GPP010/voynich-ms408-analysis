"""Seccion 31: la puerta. ¿Detecta la medida elegida (trio entero, misma b, por hoja) los textos con mensaje conocido? Textos nuevos, sin latin repetido, a tamano 1, 2 y 4 veces el del Voynich (misma clave).
Uso: puerta31.py K SEMILLA0 PROCESOS modelo:n [modelo:n ...]. Al final, puerta31.py voynich, solo si se abre la puerta"""
from trios31 import *
import modelo28,textos25
from modelo28 import genera28
from calibra28 import MD8,lgs
ELEG=dict(med='palabra',ambito='hoja',niv=['palabras'],trio=1)
def grande(m,s,k):
    M=[bloqueB(MANO[q]) for q in '23'];o=[[],[]];r=random.Random(f'31{m}{s}')
    if m in('S1','S2','S2d'):
        h=s%2;P=MD8[m[:2],'B',h];v=modelo28.claro27;T=v('celso');seg=[t[i:i+12000] for t in T for i in range(0,len(t)-11999,12000)];r.shuffle(seg);modelo28.claro27=lambda lg:[seg.pop()]
        try:C=[sum((genera28(m[:2],'B',h,s+100000*j,P,d,bolsa=s,lg='celso' if m!='S1' else None,desord=m=='S2d') for d in('prueba','ajuste')),[]) for j in range(k)]
        finally:modelo28.claro27=v
    elif m=='nbc':
        ch=[obra(b)[i:i+2800] for b in LIB for i in range(0,len(obra(b))-2799,2800)];r.shuffle(ch);v=textos25.trozo;textos25.trozo=lambda r_,n,f:ch.pop()
        try:C=[haz25('nbc','B',s+100000*j) for j in range(k)]
        finally:textos25.trozo=v
    else:C=[None]
    for j,L in enumerate(C):
        if L is None:x=texto29(m,s)
        else:G=defaultdict(list);[G[l['fold'],l['page']].append(l) for l in L];x=[[l for q in dict.fromkeys((l['fold'],l['page']) for l in y) for l in G[q]] for y in M]
        for a,y in zip(o,x):a+=[{**l,'page':f"{l['page']}#{j}",'fold':f"{l['fold']}#{j}"} for l in y]
    return o
def corre(a):
    m,s,k=a;return a,mide(*grande(m,s,k),seed=s,ns=200,**ELEG)
if __name__=='__main__':
    if sys.argv[1]=='voynich':o=mide(bloqueB('B2'),bloqueB('S3'),seed=1,ns=4000,**ELEG);print(o['n'],o['tot'],o['z'])
    else:
        k,s0,np_=map(int,sys.argv[1:4]);J=[(m,s0+i,k) for x in sys.argv[4:] for m,n in [x.split(':')] for i in range(int(n))]
        with Pool(np_) as p:O=p.map(corre,J,chunksize=1)
        pickle.dump(O,open(INT+f"puerta31_{k}_{s0}_{'_'.join(sys.argv[4:]).replace(':','')}.pkl",'wb'))
        for x in sys.argv[4:]:
            m=x.split(':')[0];X=[o for a,o in O if a[0]==m];z=[o['z']['palabras'] for o in X];print(f"tamano x{k} | {NOM29[m]:38} trios utiles {np.mean([o['n'] for o in X],0).round().astype(int).tolist()} de {np.mean([o['tot'] for o in X],0).round().astype(int).tolist()} | detecta {sum(q[1]<=.05 and min(q[2])>0 for q in z)}/{len(z)}, z media {np.mean([q[0] for q in z]):+.2f}",flush=True)
