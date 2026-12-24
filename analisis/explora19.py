"""Exploratorio, parte 1: ¿-m neutraliza cualquier consonante final?, ¿de que paradigma salen las raices?, ¿es -ly un relleno corto?"""
from marca19 import *
Z=zonas();rg=np.random.default_rng(2)
def rel(L):
    """a igual prefijo: que fraccion de cada cola esperada desaparece al cierre"""
    I=defaultdict(lambda:np.zeros(len(CO)));T=np.full(len(CO),.1);F=[]
    for _,w,f,*_ in casos(L):
        p,c=cola(w)
        if p is None:continue
        if f:F.append((p,IC[c]))
        else:
            for q in(p,p[-2:],p[-1]):I[q][IC[c]]+=1
            T[IC[c]]+=1
    g=T/T.sum();O=np.zeros(len(CO));E=np.zeros(len(CO))
    for p,c in F:
        v=g
        for q,k in((p[-1],20),(p[-2:],20),(p,4)):x=I.get(q) if q in I else 0*g;v=(x+k*v)/(x.sum()+k)
        O[c]+=1;E+=v
    return O,E
print('== vistos/esperados al cierre a igual prefijo (1 = no cambia)');t=np.zeros((2,len(CO)));bs=[]
for z in ZON:O,E=rel(Z[z]);t+=np.array([O,E]);print(f' {z:5s}',' '.join(f'{c}:{o:.0f}/{e:.0f}={o/e:.2f}' for c,o,e in zip(CO,O,E) if e>=4))
for _ in range(150):
    q=np.sum([rel(remues(Z[z],rg)) for z in ZON],0);bs.append(q[0]/q[1])
bs=np.array(bs);print(' todo ',' '.join(f'{c}:{t[0][i]/t[1][i]:.2f} ({np.percentile(bs[:,i],5):.2f}-{np.percentile(bs[:,i],95):.2f})' for i,c in enumerate(CO)))
for a,b in(('l','r'),('l','in'),('r','in')):d=np.log(bs[:,IC[a]]/bs[:,IC[b]]);print(f'  -{a} frente a -{b}: razon {t[0][IC[a]]/t[1][IC[a]]/(t[0][IC[b]]/t[1][IC[b]]):.2f} ({math.exp(np.percentile(d,5)):.2f} a {math.exp(np.percentile(d,95)):.2f})')
for v in 'ao':
    P=[rel([l for l in Z[z]]) for z in ZON]
print('== por vocal: vistos/esperados')
for v in 'ao':
    O=np.zeros(len(CO));E=np.zeros(len(CO))
    for z in ZON:
        I=np.zeros(len(CO));F=np.zeros(len(CO))
        for _,w,f,*_ in casos(Z[z]):
            p,c=cola(w)
            if p and p[-1]==v:(F if f else I)[IC[c]]+=1
        O+=F;E+=I/I.sum()*F.sum()
    print(f'  tras {v}:',' '.join(f'{c}:{o:.0f}/{e:.0f}={o/e:.2f}' for c,o,e in zip(CO,O,E) if e>=4))
print('== clase de final, cierre/interior (todas las palabras)')
for z in ZON:
    C=casos(Z[z]);k=lambda w:'a/o+l,r,in' if re.search('[ao](l|r|i*n)$',w) else '-m' if w[-1]=='m' else '-l(d)y' if LY.search(w) else '-edy' if w.endswith('edy') else 'otra -y' if w[-1]=='y' else 'resto';F,I=[Counter(k(c[1]) for c in C if c[2]==q) for q in(True,False)];nf,ni=sum(F.values()),sum(I.values());print(f' {z:5s}',' '.join(f'{x}:{100*F[x]/nf:.0f}/{100*I[x]/ni:.0f}' for x in('a/o+l,r,in','-m','-l(d)y','-edy','otra -y','resto')))
print('== ¿a que paradigma pertenecen las raices? afinidad/techo de las raices de -m y -ly al cierre con las de otras colas en el interior')
for q,rx in(('m',EM),('ly',LY)):
    o=[]
    for c in('l','r','in','s','dy','nada'):
        P=[]
        for z in ZON:
            A=[raiz(l['ws'][-1]) for l in Z[z] if ok(l['ws'][-1]) and rx.search(l['ws'][-1])];B=[cola(w)[0] for _,w,f,*_ in casos(Z[z]) if not f and cola(w)[1]==c];P.append(([h+v for v,h in A if v!='-'],[p for p in B]))
        r,p=conjunta(P,rg,199);o.append(f'-{c} {r:.2f} (p={p:.3f})')
    print(f'  -{q}:',' '.join(o))
print('== -l(d)y: palabras cortas oly, oldy, ly, ldy, aly, aldy')
for z in ZON:
    C=casos(Z[z]);s={'oly','oldy','ly','ldy','aly','aldy'};F=[c[1] for c in C if c[2] and LY.search(c[1])];I=[c[1] for c in C if not c[2]];nf=sum(c[2] for c in C);print(f'  {z:5s} cierres en -l(d)y {len(F)}, cortas {sum(w in s for w in F)}; cortas al cierre {100*sum(w in s for w in F)/nf:.1f}% interior {100*np.mean([w in s for w in I]):.2f}%')
print('== longitud media de la palabra (signos): cierre / interior',' '.join(f"{z} {np.mean([len(c[1]) for c in casos(Z[z]) if c[2]]):.1f}/{np.mean([len(c[1]) for c in casos(Z[z]) if not c[2]]):.1f}" for z in ZON))
print('== mismo prefijo con las dos formas en el vocabulario (todas las zonas): parejas Xm/Xly'); V=Counter(c[1] for z in ZON for c in casos(Z[z]));M=[w for w in V if EM.search(w)]
for n,f in(('Xl',lambda x:x+'l'),('Xr',lambda x:x+'r'),('X(i)in',lambda x:x+'iin'),('Xly/Xldy',lambda x:x+'ly')):
    k=[w for w in M if len(w)>1 and (f(w[:-1]) in V or (n=='Xly/Xldy' and w[:-1]+'ldy' in V))];print(f'  {n}: {len(k)} de {len(M)} formas en -m tienen pareja; esperable segun frecuencia de la cola: {sum(V[w] for w in V if (cola(w)[1]==dict(Xl="l",Xr="r").get(n,"in" if "in" in n else "ly")))} casos de esa cola')
