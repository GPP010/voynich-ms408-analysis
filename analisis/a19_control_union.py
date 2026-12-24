"""Intentos de refutar el parecido dentro/fuera."""
from a18_uniones import *; from a17_espacios import baraja
def sin1(L):  # anula palabras de un signo (y corta la union alrededor)
    return [{**l,'ws':[w if len(w)>1 else '?' for w in l['ws']]} for l in L]
def fuerza(L,m=5):  # P(x|y) ~ f(x) i(y) OE_dentro^lam ; lam por maxima verosimilitud en mitad de pliegos, evaluado en la otra
    fs=sorted({l['fold'] for l in L},key=str);r=random.Random(2);r.shuffle(fs);h=set(fs[::2]);S=[[l for l in L if (l['fold'] in h)==b] for b in(True,False)]
    res=[]
    for A,B in((S[0],S[1]),(S[1],S[0])):
        F,I=cuentas(A);G,_=cuentas(B);i=oe(I);a,b=Counter(),Counter()
        for (x,y),n in F.items():a[x]+=n;b[y]+=n
        def ll(C,lam):
            Z=0;w={}
            for x in a:
                for y in b: n,e=i.get((x,y),(0,0));w[x,y]=a[x]*b[y]*((n+2)/(e+2))**lam;Z+=w[x,y]
            c=[(k,n) for k,n in C.items() if k in w];return sum(n*math.log2(w[k]/Z) for k,n in c)/sum(n for _,n in c)
        lam=max([j/10 for j in range(-3,16)],key=lambda q:ll(F,q));res.append((lam,1000*(ll(G,lam)-ll(G,0))))
    return np.mean([q[0] for q in res]),np.mean([q[1] for q in res])
if __name__=='__main__':
    print(f"{'':44s} rho todo | sin palabras de 1 signo (pares,p) | palabras barajadas en la linea | fuerza lambda, ganancia en pliegos no vistos (milibits/union)")
    T=todos();T.update(Vd)
    for n,L in T.items():
        if 'bloques, tablas' in n: continue
        a=compara(L);b=compara(sin1(L));r=random.Random(0);z=[compara(baraja(L,r))[2] for _ in range(5)];f=fuerza(sin1(L))
        print(f'{n:44s} {a[2]:+.2f} | {b[2]:+.2f} ({b[0]}, {b[3]:.3f}) | {np.mean(z):+.2f} | {f[0]:.2f} {f[1]:+.0f}')
    print('\nPrueba d- sin palabras de un signo antes:')
    for n,L in Vd.items():
        O=defaultdict(lambda:[0,0])
        for l in L:
            for i,w in enumerate(l['ws']):
                m=re.fullmatch('(d?)(?:aiin|ain|air|ar|al|am|or|ol)',w)
                if m and i and not l['du'][i] and len(l['ws'][i-1])>1: O[l['ws'][i-1][-1]][m[1]=='d']+=1
        print('  ',n,{g:f'{100*O[g][1]/sum(O[g]):.0f}% ({sum(O[g])})' for g in 'ylnrs' if sum(O[g])})
    print('\nPor seccion en B (rho sin palabras de 1 signo):',{s:tuple(round(q,2) for q in compara(sin1([l for l in Vd['Voynich B'] if l['sec'][0]==s]),3)[:3:2]) for s in 'HBS'})
