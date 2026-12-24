"""Seccion 32: S1 con una regla de vecindad entre familias, aprendida en UNA sola mano y aplicada a las dos. Sin mensaje.
La regla multiplica el peso de cada palabra por cuanto se buscan (o evitan) su familia y la de la palabra anterior: ((vistas+K)/(esperadas+K))^fuerza. No toca las parejas parecidas (mismos dos primeros o dos ultimos signos), que en la 29 no cuentan.
K se elige y la fuerza se ajusta SOLO con la mano que ensena, dejando fuera una hoja cada vez. Nada de esto mira la otra mano ni el cruce.
Uso: regla32.py igual | ajusta | controles MODELO SEM0 N PROC | voynich SEM0 N PROC [resumen]"""
import sys,copy,time
from manos29 import *
import modelo28,modelo27
from modelo28 import genera28
from calibra28 import MD8,lgs
REG={'sencilla':FAMS[PRI],'fina':lambda w:w[:2]+'.'+w[-2:]};KK=[2.,5.,10.,20.,40.,80.,160.];GG=[1.,1.5,2.,3.,4.];MAN=(0,1);BLO=('B2','S3')
class Enl:
    """enlace de S1 por la regla; se pide por la palabra anterior"""
    def __init__(s,B,f,T,K,g):
        s.B=B;F=[f(w) for w in B.W];ix={};s.c=np.array([ix.setdefault(x,len(ix)) for x in F]);n=len(ix);M=np.ones((n,n))
        for (a,b),(o,e) in T.items():
            if a in ix and b in ix:M[ix[a],ix[b]]=((o+K)/(e+K))**g
        s.M=M;u=lambda q:np.unique([q(w) for w in B.W],return_inverse=True)[1];s.p2=u(lambda w:w[:2]);s.u2=u(lambda w:w[-2:]);s.m={}
    def __getitem__(s,i):
        if i not in s.m:s.m[i]=s.B.enl[s.B.ult[i]]*np.where((s.p2==s.p2[i])|(s.u2==s.u2[i]),1.,s.M[s.c[i]][s.c])
        return s.m[i]
_bo={}
def bolsas(h,s):
    """solo los dos bloques que se comparan"""
    if (h,s) not in _bo:
        if len(_bo)>3:_bo.clear()
        _bo[h,s]={('B',b):modelo27.Bolsa('B',b,h,s) for b in BLO}
    return _bo[h,s]
def ordena(L):
    G=defaultdict(list);[G[l['fold'],l['page']].append(l) for l in L];return [[l for k in dict.fromkeys((l['fold'],l['page']) for l in bloqueB(b)) for l in G[k]] for b in BLO]
_mo=modelo27.moldeh
def genera(s,regla=None,m='S1',todo=0):
    """regla=(nombre, tabla, K, fuerza) o None (S1 de la 29). m='S2' escribe un texto con mensaje (control). todo=1: identico a la 29, con todos los bloques"""
    h=s%2;P=MD8[m,'B',h]
    if m=='S2' or todo:
        BB=modelo27.bolsa27(h,s)
    else:BB=bolsas(h,s)
    if regla:
        n,T,K,g=regla;D={}
        for x,B in BB.items():
            if x[0]=='B':C=copy.copy(B);C.enl=Enl(B,REG[n],T,K,g);C.ult=range(len(B.W));D[x]=C
            else:D[x]=B
    else:D=BB
    v1,v2,v3=modelo28.bolsa27,modelo28.moldeh,modelo28._ex.copy();modelo28.bolsa27=lambda h,q:D
    if not(m=='S2' or todo):modelo28.moldeh=lambda v,h:[l for l in _mo(v,h) if blk(l) in BLO];modelo28._ex.clear()
    try:L=sum((genera28(m,'B',h,s,P,d,bolsa=s,lg=lgs(s) if m=='S2' else None) for d in('prueba','ajuste')),[])
    finally:modelo28.bolsa27,modelo28.moldeh=v1,v2;modelo28._ex.clear()
    return ordena(L)
def hojas(L):
    """vistas y esperadas de cada hoja de una mano"""
    voc={w for l in L for w in l['ws']};return [mano([l for l in L if l['fold']==f],voc) for f in dict.fromkeys(l['fold'] for l in L)]
def tablas(H,n):return [tabla(h,REG[n]) for h in H]
def suma(Z):
    o={}
    for t in Z:
        for k,(a,b) in t.items():x=o.get(k,(0.,0.));o[k]=(x[0]+a,x[1]+b)
    return o
def dentro(Z,K):
    """bits por 1000 parejas que ganan las hojas de una mano con la tabla de las demas hojas de esa mano, menos lo que ganarian por azar"""
    T=suma(Z);s=n=0
    for t in Z:
        for k,(o,e) in t.items():a,b=T[k];s+=(o-e)*math.log2((a-o+K)/(b-e+K));n+=o
    return 1000*s/n
def prueba(Z,K):
    """verosimilitud: bits por 1000 parejas que gana la tabla de las demas hojas al predecir cada hoja, contando lo que falla. Sirve para elegir K"""
    T=suma(Z);s=n=0
    for t in Z:
        for k,(o,e) in t.items():a,b=T[k];F=(a-o+K)/(b-e+K);s+=o*math.log2(F)-e*(F-1)/math.log(2);n+=o
    return 1000*s/n
def aprende(L,n):
    """tabla, K y objetivo de una mano"""
    Z=tablas(hojas(L),n);d=[prueba(Z,K) for K in KK];K=KK[int(np.argmax(d))];return suma(Z),K,dentro(Z,K),d
def _aj(a):
    s,q,n,T,K,g=a;X=genera(s,(n,T,K,g));return (q,n,g),dentro(tablas(hojas(X[q]),n),K)
def fuerza(z,obj):
    """fuerza con la que el texto generado tiene, en la mano que ensena, la misma afinidad que el original: interpolacion lineal"""
    y=[0.]+[float(np.mean(z[g])) for g in GG];y=np.maximum.accumulate(y);x=[0.]+GG;return float(np.interp(max(obj,0),y,x))
def ajusta(X,mapa,s0,nt=8):
    """X: las dos manos. Devuelve {(mano, regla): (nombre, tabla, K, fuerza)}. Mismo numero de textos de ajuste para las dos reglas"""
    A={(q,n):aprende(X[q],n) for q in MAN for n in REG};Z=defaultdict(lambda:defaultdict(list))
    for (q,n,g),v in mapa(_aj,[(s0+i,q,n,A[q,n][0],A[q,n][1],g) for i in range(nt) for (q,n) in A for g in GG]):Z[q,n][g].append(v)
    return {k:(k[1],a[0],a[1],fuerza(Z[k],a[2])) for k,a in A.items()},A,Z
EJ=[('familias',('1',PRI)),('parejas','2'),('sentido','3')]
def cruza(X,s=1,ns=60,finas=0):o=duelo(*X,seed=s,ns=ns,barrido=0,finas=finas);return {**{n:1000*sum(o[q]['g'])/sum(o['n']) for n,q in EJ},'n':o['n'],'o':o}
def _pr(a):
    """todos los textos de una semilla: S1 sin regla y con cada regla aprendida en cada mano"""
    s,RR=a;o={}
    for k,R in RR.items():o[k]={q:v for q,v in cruza(genera(s,R),s).items() if q!='o'}
    return s,o
def compara(x,O,n,eje):
    """desviaciones de x sobre los textos de la regla n, aprendida en una mano o en la otra, juntos; y cuantos la igualan o superan"""
    v=np.array([o[q,n][eje] for _,o in O for q in MAN]);return (x[eje]-v.mean())/(v.std(ddof=1)*math.sqrt(1+1/len(v))),int((v>=x[eje]).sum()),len(v),v.mean(),v.std(ddof=1)
CO=1.96
def decide(x,O):
    """regla sellada. Para cada regla: ¿se queda corta en cada eje?"""
    r={n:{e:compara(x,O,n,e)[0]>CO for e,_ in EJ} for n in REG};val=[n for n in REG if not r[n]['familias']]
    if any(not r[n]['parejas'] and not r[n]['sentido'] for n in val):return 'EXPLICADA SIN CONTENIDO',r
    return ('QUEDA HUECO CONCRETO SIN EXPLICAR' if val else 'NULA: ninguna regla iguala las familias'),r
def rebaja(s,q=.23):
    """control exigente: S2 con una parte q de los renglones cambiada por los de S1 (misma bolsa y mismo molde), para que su exceso de parejas ronde el del Voynich"""
    A,B=genera(s,m='S2'),genera(s);r=random.Random(f'rebaja{s}');return [[y if r.random()<q else x for x,y in zip(u,v)] for u,v in zip(A,B)]
def _obj(a):m,s=a;return genera(s,m='S2') if m=='S2' else rebaja(s) if m=='S2reb' else genera(s,a_regla(m,s)) if m!='S1' else genera(s)
def a_regla(m,s):
    """control sin mensaje: S1 con la regla del Voynich (la ajustada), aprendida en la mano que toque"""
    return pickle.load(open(INT+'ajuste32.pkl','rb'))[s//2%2,m]
if __name__=='__main__':
    c=sys.argv[1]
    if c=='igual':
        a=texto29('S1',7001);b=genera(7001,todo=1);print('sin regla, igual que la 29:',[[l['ws'] for l in x] for x in a]==[[l['ws'] for l in x] for x in b]);T=aprende(bloqueB('B2'),'sencilla');d=genera(7001,('sencilla',T[0],T[1],0.),todo=1);print('con regla de fuerza 0, igual:',[[l['ws'] for l in x] for x in a]==[[l['ws'] for l in x] for x in d])
    elif c=='ajusta':
        X=[bloqueB(b) for b in BLO]
        with Pool(8) as p:R,A,Z=ajusta(X,lambda f,J:p.imap_unordered(f,J,chunksize=5),20000)
        pickle.dump(R,open(INT+'ajuste32.pkl','wb'))
        for (q,n),a in A.items():print(f"{('Balnearia','Estrellas')[q]:10} regla {n:9} casillas {len(a[0]):6} | bits por 1000 en la propia mano, hoja fuera, por K {dict(zip(KK,np.round(a[3],1).tolist()))} -> K={a[1]:g}, objetivo {a[2]:.1f} | textos con fuerza "+', '.join(f'{g:g}: {np.mean(Z[q,n][g]):.1f} ({np.std(Z[q,n][g],ddof=1):.1f})' for g in GG)+f' | fuerza {R[q,n][3]:.2f}')
    elif c=='controles':
        m,s0,n,pr=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);Q=[]
        with Pool(pr) as p:
            XX=p.map(_obj,[(m,s0+i) for i in range(n)],chunksize=1)
            for i,X in enumerate(XX):
                R,A,Z=ajusta(X,lambda f,J:p.imap_unordered(f,J,chunksize=3),30000+100*i+s0*7,nt=4);O=p.map(_pr,[(50000+s0*31+50*i+j,R) for j in range(16)],chunksize=1);x=cruza(X,1,200);v,r=decide(x,O);Q.append((m,s0+i,v,{(g,e):compara(x,O,g,e)[0] for g in REG for e,_ in EJ}))
                print(m,s0+i,v,'| bits por 1000 '+', '.join(f'{e} {x[e]:.1f}' for e,_ in EJ)+' | desviaciones '+' | '.join(f"{g}: "+', '.join(f"{e} {Q[-1][3][g,e]:+.1f}" for e,_ in EJ) for g in REG),flush=True)
                pickle.dump(Q,open(INT+f'control32_{m}_{s0}.pkl','wb'))
    elif c=='voynich':
        s0,n,pr=map(int,sys.argv[2:5]);R=pickle.load(open(INT+'ajuste32.pkl','rb'))
        with Pool(pr) as p:O=p.map(_pr,[(s0+i,{None:None,**R}) for i in range(n)],chunksize=1)
        pickle.dump(O,open(INT+f'voy32_{s0}.pkl','wb'));print('textos',s0,n)
    elif c=='resumen':
        O=[z for s0 in sys.argv[2:] for z in pickle.load(open(INT+f'voy32_{s0}.pkl','rb'))];x=cruza([bloqueB(b) for b in BLO],1,4000);v,r=decide(x,O);print('Voynich, bits por 1000 parejas:',{e:round(x[e],1) for e,_ in EJ},'| parejas',x['n'],'| semillas',len(O));y={e:np.array([o[None][e] for _,o in O]) for e,_ in EJ};print('S1 sin regla: '+' | '.join(f"{e} {y[e].mean():.1f} ({y[e].std(ddof=1):.1f}), lo alcanzan {(y[e]>=x[e]).sum()}/{len(O)}" for e in y))
        for g in REG:
            print(f'S1 con regla {g}: '+' | '.join('%s: %+.1f desviaciones, lo alcanzan %d/%d, media %.1f (%.1f)%s'%((e,)+compara(x,O,g,e)+(' CORTA' if r[g][e] else ' iguala',)) for e,_ in EJ))
            for q in MAN:w={e:np.array([o[q,g][e] for _,o in O]) for e,_ in EJ};print(f"    aprendida en {('Balnearia','Estrellas')[q]}: "+' | '.join(f"{e} {w[e].mean():.1f} ({w[e].std(ddof=1):.1f}), lo alcanzan {(w[e]>=x[e]).sum()}/{len(O)}" for e in w))
        print('VEREDICTO:',v)
