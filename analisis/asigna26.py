"""Seccion 26, POSTERIOR al sello: comprueba la asignacion rotulo-fragmento con los numeros escritos en ZL3b y mide el efecto de la discrepancia de f23r entre voynich.nu (#213) y ZL3b (f102r2[3,1] = #212)"""
from potencia26 import *
R,TT=rotulos();N={}
for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
    m=re.match(r'^<(f\w+)\.\w+,.Lf[^>]*>\s+<!(\d+)[^>]*>(.*)$',l)
    if m:N.setdefault(int(m[2]),(m[1],[compact(x.replace('~','')) for x in clean(m[3],' ~') if x.replace('~','')]))
print('fragmentos numerados en ZL3b',len(N),'| asignados por mi',len(R),'| en ambos',len(set(N)&set(R)),'| distintos',{k:(R[k],N[k]) for k in R if k in N and R[k]!=N[k][1]})
T=tabla_rot(R,B);g=np.random.default_rng(5)
A8=[(h,k) for h,_,k,*_ in FIRMES+DUDOSAS if h in B and k in T]
for n,P in (('voynich.nu (sellado)',[('f18v',212),('f19r',240),('f23r',213)]),('ZL3b: f23r con #212',[('f18v',212),('f19r',240),('f23r',212)]),('sin f23r',[('f18v',212),('f19r',240)])):
    print(n,'| firmes',tuple(round(x,4) for x in prueba_rot(T,P,EST,g,40000)[:2]),'| todas',tuple(round(x,4) for x in prueba_rot(T,P+[x for x in A8 if x[0] not in('f18v','f19r','f23r')],EST,g,40000)[:2]))
print('puesto de f23r con #212',1+sum(T[212][x]>T[212]['f23r'] for x in ES),'de',len(ES))
# con todos los rotulos numerados en ZL3b
R2={**R,**{k:v[1] for k,v in N.items() if v[1]}};T2=tabla_rot(R2,B);P2=[(h,k) for h,_,k,*_ in FIRMES+DUDOSAS if h in B and k in T2];F2=[(h,k) for h,_,k,*_ in FIRMES if h in B and k in T2]
print('con todos los numerados: firmes',len(F2),tuple(round(x,4) for x in prueba_rot(T2,F2,EST,g,40000)[:2]),'| todas',len(P2),tuple(round(x,4) for x in prueba_rot(T2,P2,EST,g,40000)[:2]),'| nuevas',[(h,k,R2[k]) for h,k in P2 if k not in R])
