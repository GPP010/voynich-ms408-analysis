"""Seccion 26, POSTERIOR al sello: ataque al resultado de los tres rotulos firmes"""
from potencia26 import *
from itertools import permutations
R,TT=rotulos();F3=[('f18v',212),('f19r',240),('f23r',213)];g=np.random.default_rng(9);T=tabla_rot(R,B)
todos={}
i=0
for p,L in TT.items():
    for w in L:todos[p,i]=w;i+=1
TA=tabla_rot(todos,B);mio={tuple(w):k for k,w in TA.items() for w in [todos[k]]}
print('rotulos de Farmaceutica con medida',len(TA))
def cerca(k,h):
    w=[x for x in R[k] if ok(x) and len(x)>2][0];return w,sorted(((round(1-ed(w,v)/max(len(w),len(v)),2),v,B[h].count(v)) for v in set(B[h])),reverse=True)[:4]
for h,k in F3:
    w,c=cerca(k,h);z=TA[mio[tuple(R[k])]][h];o=[TA[q][h] for q in TA];print(h,k,w,'mas parecidas en la pagina:',c,f'| valor {z:.2f}; puesto del rotulo entre todos los rotulos para esa pagina: {1+sum(x>z for x in o)} de {len(o)}; media de todos los rotulos en esa pagina {np.mean(o):.2f} (media general {np.mean([TA[q][x] for q in TA for x in ES]):.2f})')
print('largo (signos distintos) de las paginas',{h:(len(B[h]),len(set(B[h]))) for h,_ in F3},'mediana',np.median([len(B[h]) for h in ES]))
print('rotulos de f102r2 cambiados entre si:',prueba_rot(T,[('f18v',213),('f19r',240),('f23r',212)],EST,g,8000))
def azar_rot(P,TT_,n=8000):
    """otro azar: la misma pagina con otros rotulos cualesquiera de Farmaceutica"""
    K=list(TT_);o=np.mean([T[k][h] for h,k in P]);z=np.mean([g.choice([TT_[q][h] for q in K],n) for h,_ in P],0);return round(o-z.mean(),2),float((1+np.sum(z>=o))/(1+n))
print('misma pagina, otros rotulos:',azar_rot(F3,TA));
mu=np.mean([[TA[q][h] for h in ES] for q in TA]);
print('quitando cada uno: p',{h:round(prueba_rot(T,[x for x in F3 if x[0]!=h],EST,g,8000,[x for x in F3])[1],3) for h,_ in F3})
A8=[(h,k) for h,_,k,*_ in FIRMES+DUDOSAS if h in B and k in T];print('solo las cinco dudosas:',prueba_rot(T,[x for x in A8 if x not in F3],EST,g,8000))
# otras medidas de parecido, mismas tres
def sub(a,b):return max((j-i for i in range(len(a)) for j in range(i+1,len(a)+1) if a[i:j] in b),default=0)
def tri(a,b):x,y=({('^'+w+'$')[i:i+3] for i in range(len(w))} for w in(a,b));return len(x&y)/len(x|y)
def otra(f):
    c,n=frec(B.values());V=list(c);o={}
    for h,k in F3:
        w=[x for x in R[k] if ok(x) and len(x)>2][0];S={v:f(w,v) for v in V};a=np.array([S[v] for v in V],float);m=np.array([c[v] for v in V]);o[k]={x:-math.log(1-(1-min(m[a>=max(S[v] for v in B[x])-1e-9].sum()/n,1-1e-9))**len(B[x])) for x in B}
    e=prueba_rot(o,F3,EST,g,8000);return e,{h:1+sum(o[k][x]>o[k][h] for x in ES) for h,k in F3}
for n,f in(('trozo comun mas largo',sub),('trios de signos',tri),('distancia sin normalizar',lambda a,b:-ed(a,b)),('mismas letras iniciales',lambda a,b:next((i for i,(x,y) in enumerate(zip(a+'<',b+'>')) if x!=y),0))):print(n,otra(f))
# cuantas de las ternas rotulo-pagina al azar llegan igual de lejos con cualquiera de estas medidas no se corrige: es exploratorio
