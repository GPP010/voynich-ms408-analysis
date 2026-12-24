"""Seccion 26, parte 1: potencia, SIN puntuar las parejas publicadas. Uso: potencia26.py inserta | reales"""
import sys
from plantas26 import *
from multiprocessing import Pool
B,F,EST=paginas();VETA=[(h,q) for h,q,*_ in FIRMES+DUDOSAS];P7=[(h,q) for h,q,*_ in FIRMES if h in B];ES=[h for h in B if EST[h]=='E']
AMP=[(h,q) for h,q,*_ in FIRMES+DUDOSAS if h in B and q in F]
def senuelo(r,P):
    """paginas de Botanica al azar, ninguna emparejada con esa farmaceutica en las fuentes"""
    while 1:
        o=[(r.choice([x for x in B if EST[x]==EST[h]]),q) for h,q in P]
        if not set(o)&set(VETA) and len(set(o))==len(o):return o
def ins(a):
    m,k,cerca,s=a;r=random.Random(f'{a}');P=senuelo(r,P7 if m=='firmes' else AMP);G={q:list(x) for q,x in F.items()}
    for h,q in P:
        for w in r.sample(sorted(set(B[h])),k):G[q][r.randrange(len(G[q]))]=w
    return a[:3],Vocab(B,G,1,cerca).prueba(P,EST,np.random.default_rng(s),800,VETA)[1]
def real(a):
    """textos claros en el molde: cada pagina de Botanica habla de lo suyo (trozo seguido de 1 obra); la de Farmaceutica dedica m palabras seguidas a cada planta emparejada (continuacion de su texto) y el resto a otras cosas"""
    f,m,n,s=a;r=random.Random(f'{a}');t=obra('cocina') if f=='cocina' else obra(r.choice(LIB));P=P7 if n=='firmes' else AMP;b={};fin={}
    for h in B:d=r.randrange(len(t)-len(B[h])-60);b[h]=t[d:d+len(B[h])];fin[h]=d+len(B[h])
    g={}
    for q in F:
        x=[]
        for h,z in P:
            if z==q:x+=t[fin[h]:fin[h]+m]
        while len(x)<len(F[q]):d=r.randrange(len(t)-m);x+=t[d:d+m]
        g[q]=x[:max(len(F[q]),m*sum(z==q for _,z in P))]
    return a[:3],Vocab(b,g,1,0).prueba(P,EST,np.random.default_rng(s),800,VETA)[1]
def rot(a):
    n,p,s=a;r=random.Random(f'{a}');R,_=rotulos();K=[k for h,q,k,*_ in(FIRMES if n=='firmes' else FIRMES+DUDOSAS) if h in B and k in R];c,N=frec(B.values());V=list(c);T={};P=[]
    for i,k in enumerate(K):
        h=r.choice(ES);w=r.choice([x for x in set(B[h]) if len(x)>3 and c[x]<=20]) if r.random()<p else r.choice([x for x in V if len(x)>3]);T[i]=[w];P.append((h,i))
    return (n,p,len(K)),prueba_rot(tabla_rot(T,B),P,EST,np.random.default_rng(s),800)[1]
def lanza(j):return globals()[j[0]](j[1])
if __name__=='__main__':
    q=sys.argv[1];N=80
    print('parejas utilizables: firmes',len(P7),'| todas en A mano 1',len(AMP),'| paginas de azar E',len(ES),'L',len(B)-len(ES))
    if q=='inserta':J=[('ins',(m,k,c,s)) for m in('firmes','todas') for k in(0,1,2,3,5) for c in(0,1) for s in range(N)]
    elif q=='reales':J=[('real',(f,m,n,s)) for f in('celso','cocina') for m in(8,15,30) for n in('firmes','todas') for s in range(N)]
    else:J=[('rot',(n,p,s)) for n in('firmes','todas') for p in(0,.25,.5,1.) for s in range(40)]
    with Pool(8) as p:Z=p.map(lanza,J,chunksize=4)
    G=defaultdict(list);[G[k].append(x) for k,x in Z];[print(k,'detecta (p<=0,025)',f'{100*np.mean(np.array(x)<=.025):.0f} %','(p<=0,05)',f'{100*np.mean(np.array(x)<=.05):.0f} %') for k,x in G.items()]
