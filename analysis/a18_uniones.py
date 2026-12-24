"""Las uniones preferidas entre palabras son las mismas que dentro de palabra?"""
from textos import *
from a11_pares import rho
Vd={'Voynich A':voy('A'),'Voynich B':voy('B')}
def cuentas(L):
    F,D_=Counter(),Counter()
    for l in L:
        ws=l['ws']
        for i,w in enumerate(ws):
            if '?' in w: continue
            for a,b in zip(w,w[1:]): D_[a,b]+=1
            if i and '?' not in ws[i-1] and not l['du'][i]: F[ws[i-1][-1],w[0]]+=1
    return F,D_
def oe(C):
    a,b=Counter(),Counter()
    for (x,y),n in C.items():a[x]+=n;b[y]+=n
    N=sum(C.values());return {(x,y):(C[x,y],a[x]*b[y]/N) for x in a for y in b}
def compara(L,m=5):
    F,I=cuentas(L);f,i=oe(F),oe(I);ks=[k for k in f if k in i and f[k][1]>=m and i[k][1]>=m]
    lf=[math.log2((f[k][0]+.5)/(f[k][1]+.5)) for k in ks];li=[math.log2((i[k][0]+.5)/(i[k][1]+.5)) for k in ks]
    o=rho(lf,li);r=random.Random(0);xs=sorted({k[0] for k in ks});ys=sorted({k[1] for k in ks});z=[]   # permuta nombres de signos dentro de la tabla interna
    d=dict(zip(ks,li))
    for _ in range(400):
        px=dict(zip(xs,r.sample(xs,len(xs))));py=dict(zip(ys,r.sample(ys,len(ys))));p=[(u,d[px[a],py[b]]) for (a,b),u in zip(ks,lf) if (px[a],py[b]) in d]
        z.append(rho([a for a,_ in p],[b for _,b in p]))
    w=[f[k][0] for k in ks];ac=sum(q for q,a,b in zip(w,lf,li) if (a>0)==(b>0))/max(1,sum(w))
    return len(ks),sum(w)/sum(F.values()),o,(1+sum(q>=o for q in z))/401,sorted(zip(ks,lf,li),key=lambda q:-abs(q[1]))
if __name__=='__main__':
    T=todos();T.update(Vd)
    print('1) Parecido entre uniones a traves del espacio y dentro de palabra (Spearman de log observado/esperado)')
    for n,L in T.items():
        k,c,o,p,det=compara(L);print(f'  {n:44s} pares comparables {k:3d} (cubren {100*c:3.0f}% de las uniones) rho={o:+.2f} p={p:.3f}')
    for n in Vd: print('  ',n,'mas marcadas a traves del espacio [x|y fuera, dentro]:',[(f'{a}|{b}',round(u,1),round(v,1)) for (a,b),u,v in compara(Vd[n])[4][:16]])
    print('\n2) Prueba de la d-: % con d delante de aiin,ain,air,ar,al,am,or,ol, segun el signo previo, fuera y dentro de palabra')
    nuc='(?:aiin|ain|air|ar|al|am|or|ol)'
    for n,L in Vd.items():
        O=defaultdict(lambda:[0,0]);I=defaultdict(lambda:[0,0])
        for l in L:
            for i,w in enumerate(l['ws']):
                if '?' in w: continue
                m=re.fullmatch('(d?)'+nuc,w)
                if m and i and not l['du'][i]: O[l['ws'][i-1][-1]][m[1]=='d']+=1
                m=re.fullmatch('.*?([^d])(d?)'+nuc,w)
                if m: I[m[1]][m[2]=='d']+=1
        s=lambda q:f'{100*q[1]/sum(q):3.0f}% ({sum(q)})' if sum(q) else '   -'
        print('  ',n);[print(f'     tras {g}: fuera {s(O[g]):>12} | dentro {s(I[g]):>12}') for g in 'ylnrsoedaCSkt']
    print('\n3) Espacios dudosos segun la union (la distancia fisica es menor en estas uniones?)')
    for n,L in Vd.items():
        c=defaultdict(lambda:[0,0])
        for l in L:
            for i in range(1,len(l['ws'])): c[l['ws'][i-1][-1],l['ws'][i][0]][l['du'][i]]+=1
        t=sum(v[1] for v in c.values())/sum(sum(v) for v in c.values());print(f'   {n}: media {100*t:.1f}% dudosos;',[(f'{a}|{b}',f'{100*v[1]/sum(v):.0f}%',sum(v)) for (a,b),v in sorted(c.items(),key=lambda q:-q[1][1]/sum(q[1])) if sum(v)>=60][:9],'...',[(f'{a}|{b}',f'{100*v[1]/sum(v):.0f}%',sum(v)) for (a,b),v in sorted(c.items(),key=lambda q:q[1][1]/sum(q[1])) if sum(v)>=150][:5])
    print('\n4) Fusion: % de pares contiguos cuya union es otra palabra del texto (sin contar dudosos), frente a barajar la linea')
    for n,L in T.items():
        V=Counter(w for l in L for w in l['ws'] if '?' not in w);r=random.Random(0)
        def fu(L,ord=False):
            a=b=0
            for l in L:
                ix=list(range(len(l['ws'])))
                if ord:r.shuffle(ix)
                for i,j in zip(ix,ix[1:]):
                    x,y=l['ws'][i],l['ws'][j]
                    if '?' in x+y or (not ord and l['du'][j]) or len(x)<2 or len(y)<2: continue
                    b+=1;a+=V[x+y]>0
            return 100*a/b
        z=[fu(L,True) for _ in range(20)];o=fu(L);sd=np.std(z);print(f'  {n:44s} {o:5.2f}% frente a {np.mean(z):5.2f}% (x{o/max(np.mean(z),.01):.2f}, z={(o-np.mean(z))/max(sd,.001):.1f})')
