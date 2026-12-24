"""Cuanto predicen los signos vecinos si hay espacio. Modelo de conteos con retroceso, validacion cruzada por pliegos/bloques."""
from textos import *
def huecos(L,dud='quitar'):
    G=[]
    for l in L:
        s='';b=[]   # b[i]: 1 espacio antes del signo i, 0 no, None dudoso
        for w,d in zip(l['ws'],l['du']):
            for k,c in enumerate(w): s+=c;b.append((None if dud=='quitar' else 1 if dud=='si' else 0) if (k==0 and d) else int(k==0))
        q='^^^'+s+'$$$'
        for i in range(1,len(s)):
            if b[i] is None or '?' in q[i:i+6]: continue
            G.append((l['fold'],q[i:i+3],q[i+3:i+6],b[i]))
    return G
NIV=[(1,0),(1,1),(2,1),(2,2),(3,3)]
def pred(G,k=6,al=3.):
    c=Counter(g[0] for g in G);lo=[0]*k;a={}
    for f,n in c.most_common(): i=lo.index(min(lo));a[f]=i;lo[i]+=n
    out={n:[] for n in NIV};Y=[]
    for t in range(k):
        T=[defaultdict(lambda:[0,0]) for _ in NIV];tot=[0,0]
        for f,l,r,y in G:
            if a[f]!=t:
                tot[y]+=1
                for j,(x,z) in enumerate(NIV): T[j][l[3-x:],r[:z]][y]+=1
        p0=tot[1]/sum(tot)
        for f,l,r,y in G:
            if a[f]==t:
                p=p0;Y.append(y)
                for j,(x,z) in enumerate(NIV):
                    n=T[j].get((l[3-x:],r[:z]),(0,0));p=(n[1]+al*p)/(n[0]+n[1]+al);out[x,z].append(p)
    return out,np.array(Y)
def pct(p,y): 
    p=np.clip(np.array(p),1e-5,1-1e-5);m=y.mean();h=-(m*math.log2(m)+(1-m)*math.log2(1-m));return 100*(1+np.mean(y*np.log2(p)+(1-y)*np.log2(1-p))/h)
def f1(p,y): p=np.array(p)>.5;return 100*2*(p&(y==1)).sum()/(p.sum()+y.sum())
def baraja(L,r):
    o=[]
    for l in L: i=list(range(len(l['ws'])));r.shuffle(i);o.append({**l,'ws':[l['ws'][j] for j in i],'du':[l['du'][j] for j in i]})
    return o
if __name__=='__main__':
    print('% de la incertidumbre sobre "hay espacio" que eliminan los signos vecinos (datos no vistos)');print(f"{'':44s} huecos %esp | 1+1   2+2   3+3  | aciertos F1 (3+3) | 1+1 barajando palabras en la linea")
    for n,L in todos().items():
        G=huecos(L);o,y=pred(G);r=random.Random(0);b=np.mean([pct(*(lambda q:(q[0][1,1],q[1]))(pred(huecos(baraja(L,r))))) for _ in range(3)])
        print(f"{n:44s} {len(y):6d} {100*y.mean():4.1f} | {pct(o[1,1],y):4.1f}  {pct(o[2,2],y):4.1f}  {pct(o[3,3],y):4.1f} | {f1(o[3,3],y):5.1f} | {b:4.1f}")
    print('\nEspacios dudosos tratados como espacio / como union (1+1 y 3+3)')
    for lang in 'AB':
        for d in('si','no'): o,y=pred(huecos(voy(lang),d));print(f'  Voynich {lang} dudoso={d}: {pct(o[1,1],y):.1f} {pct(o[3,3],y):.1f}')
