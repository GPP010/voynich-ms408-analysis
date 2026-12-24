"""EXPLORATORIO: ¿que tipo de cambio mueve las piezas sin mover palabras enteras? Mitades de hojas de A-G (o de un libro de Celso con los mismos tamanos); el cambio se aplica solo a una mitad. Salida r59.txt"""
from habitos16 import *
import pickle
E_=[u for u in folios('A',('H1',)) if u['cua'] not in TARD]
HJ=defaultdict(list);[HJ[u['hoja']].extend(u['ws']) for u in E_];HS=sorted(HJ);BB=[w for u in folios('B',('H2',)) for w in u['ws']]
V=Counter(w for x in HJ.values() for w in x);PZ=[Counter(tercios(w)[c] for w in V.elements()) for c in range(3)]
TOD=[w for x in HJ.values() for w in x];U_=sorted(V);TZ=[tercios(w) for w in U_]
PB=[Counter(tercios(w)[c] for w in BB) for c in range(3)]
def pesos(ws,s,r):
    """sesgo por pieza: cada pieza gana o pierde peso; todas las palabras salen del mismo monton comun"""
    f=[{k:math.exp(r.gauss(0,s)) for k in q} for q in PZ];return r.choices(U_,[V[u]*f[0][a]*f[1][b]*f[2][c] for u,(a,b,c) in zip(U_,TZ)],k=len(ws))
def haciaB(ws,s,r):
    """las piezas toman pesos de Currier B en parte, pero las palabras siguen siendo las de A"""
    N=sum(PB[0].values());M=len(TOD);f=[{k:(((PB[c][k]+1)/N)/((PZ[c][k]+1)/M))**s for k in PZ[c]} for c in range(3)];return r.choices(U_,[V[u]*f[0][a]*f[1][b]*f[2][c] for u,(a,b,c) in zip(U_,TZ)],k=len(ws))
def reglas(ws,q,r,n=(3,2,4)):
    """reglas de ortografia: en cada posicion, unas piezas frecuentes pasan a otra pieza existente, con probabilidad q, sin mirar la palabra"""
    m=[]
    for c in range(3):k=[x for x,_ in PZ[c].most_common(14) if x];a=r.sample(k,2*n[c]);m.append(dict(zip(a[:n[c]],a[n[c]:])))
    return [''.join(m[c][p] if p in m[c] and r.random()<q else p for c,p in enumerate(tercios(w))) for w in ws]
def vistas(ws,q,r):
    """reglas del tipo que se observa en O-S: menos d-, Cy->Cey, -or->-ol, C->Ce"""
    o=[]
    for w in ws:
        if w[0]=='d' and len(w)>2 and r.random()<q:w=w[1:]
        if w[-2:] in('Cy','Sy','Ty','Ky') and r.random()<q:w=w[:-1]+'ey'
        if w[-2:]=='or' and r.random()<q:w=w[:-1]+'l'
        w=re.sub('[CS](?=o)',lambda m:m[0]+('e' if r.random()<q else ''),w);o.append(w)
    return o
def mezcla(ws,q,r): return [r.choice(BB) if r.random()<q else w for w in ws]
def relevo(ws,q,r):
    """palabras enteras: una parte de los tipos frecuentes cede su sitio a otra palabra existente"""
    k=[w for w,_ in V.most_common(400)];r.shuffle(k);n=int(q*200);m=dict(zip(k[:n],k[200:200+n]));return [m.get(w,w) for w in ws]
def clave(ws,q,r):
    a=[c for c,_ in Counter(''.join(ws)).most_common(14)];r.shuffle(a);t={}
    for i in range(int(q)):t[a[2*i]],t[a[2*i+1]]=a[2*i+1],a[2*i]
    return [''.join(t.get(c,c) for c in w) for w in ws]
def orto(ws,q,r):
    """latin: misma mano, otra ortografia"""
    o=[]
    for w in ws:
        f=lambda p:r.random()<p
        if f(q):w=w.replace('ae','e')
        if f(q):w=re.sub('ti(?=[aeou])','ci',w)
        if f(q) and w[0]=='h' and len(w)>2:w=w[1:]
        if f(q) and w[-1]=='m' and len(w)>2:w=w[:-1]+'~'
        if f(q):w=re.sub('que$','q3',w)
        if f(q):w=re.sub('us$','9',w)
        if f(q):w=re.sub('^con|^com','9',w)
        o.append(w)
    return o
TI={'Pesos de piezas al azar':(pesos,(.3,.45,.6,.8)),'Pesos de piezas hacia B':(haciaB,(.2,.35,.5,.7)),'Reglas de ortografía al azar':(reglas,(.3,.6,.8,1.)),'Reglas como las de O–S':(vistas,(.3,.5,.65,.8)),'Mezcla con palabras de B':(mezcla,(.3,.5,.7,.9)),'Relevo de palabras enteras':(relevo,(.2,.4,.7,1.)),'Clave con letras cambiadas':(clave,(1,2,3,4))}
LA={'Latín: grafías nuevas en la tanda':(0.,(.2,.4,.55,.7)),'Latín: otra proporción de grafías':(.25,(.5,.7,.85,1.))}
def junta(S,r):
    """7-8 hojas de unas 330 palabras -> 3 hojas grandes, como Farmaceutica"""
    o={0:[],1:[],2:[]};[o[i%3].extend(S[x]) for i,x in enumerate(S)];return o
def uno(a):
    n,i,s=a;r=random.Random(f'{a}');h=HS[:];r.shuffle(h);k=t=0
    while t<2250:t+=len(HJ[h[k]]);k+=1
    S1=junta({x:HJ[x] for x in h[:k]},r);S0={x:HJ[x] for x in h[k:]}
    if n in LA:
        t=obra('celso5' if s%2 else 'celso7');B=[t[37*j:37*j+37] for j in range(len(t)//37)];r.shuffle(B);t=[w for b in B for w in b];j=0
        for S,q in((S1,LA[n][1][i-1] if i else LA[n][0]),(S0,LA[n][0])):
            for x in S:m=len(S[x]);S[x]=orto([t[(j+z)%len(t)] for z in range(m)],q,r);j+=m
    elif n=='REAL':
        S1=defaultdict(list);[S1[u['hoja']].extend(u['ws']) for u in folios('A',('P1',))]
    elif i or n.startswith('Pesos'):
        f,v=TI[n];z=[w for x in S1 for w in S1[x]]
        if f in(pesos,haciaB):
            for x in S0:S0[x]=r.choices(TOD,k=len(S0[x]))
            z=f(z,v[i-1],r) if i else r.choices(TOD,k=len(z))
        else:
            z=f(z,v[i-1],r)
        j=0
        for x in S1:m=len(S1[x]);S1[x]=z[j:j+m];j+=m
    e=mide_exceso(S1,S0,tercios,1,s);return a,(e['Ip'],e['E'])
if __name__=='__main__':
    N=16;T_=list(TI)+list(LA);J=[(n,i,s) for n in T_ for i in range(5) for s in range(N)]+[('REAL',0,s) for s in range(N)]
    with Pool(9) as p:Z=p.map(uno,J,chunksize=1)
    G=defaultdict(list);[G[a[0],a[1]].append(m) for a,m in Z];R=np.array(G['REAL',0]);CU={'REAL':R}
    print(f"REAL: Farmaceutica frente a las mismas hojas de A-G que usa cada simulacion: Ip {R[:,0].mean():+.3f} E {R[:,1].mean():+.4f} ({R[:,1].min():+.4f} a {R[:,1].max():+.4f})");x0=R[:,0].mean()
    for n in T_:
        c=np.array([np.mean(G[n,i],0) for i in range(5)]);CU[n]=c;q=np.array([m for i in range(5) for m in G[n,i]]);k=(q[:,0]>x0-.035)&(q[:,0]<x0+.035)
        print(f"{n:34} "+' '.join(f"({a:+.3f},{b:+.4f})" for a,b in c)+(f" | textos con piezas como O-S: {k.sum()}, E media {q[k,1].mean():+.4f}, E <= la real mas alta en {100*(q[k,1]<=R[:,1].max()).mean():.0f} %" if k.sum()>2 else ' | no llega o lo salta'))
    pickle.dump(CU,open('intermedios/cam16.pkl','wb'))
