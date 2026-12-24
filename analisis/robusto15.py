"""EXPLORATORIO, tras abrir los resultados: controles del hallazgo de la Botanica de O y Q. Salida r53.txt"""
from salto15 import *
def par2(a):
    """¿cuanto se distingue una pareja de hojas de X frente a Farmaceutica?"""
    t,c=a;H=folios('A',('H1',));P=folios('A',('P1',));L=[u for u in H if u['hoja'] in c];return a,plano(L,P)
def celso2(a):
    l1,l2,s=a;L=folios('A',('H1',));L=[u for u in L if u['cua'] in TARD];P=folios('A',('P1',));t1,t2=obra(l1),obra(l2);x=rellena_f(L,t1,s*1500);y=rellena_f(P,t2,9000 if l1==l2 else s*1500);return a,plano(x,y)
if __name__=='__main__':
    U=folios('A',('H1','P1'));M=Med(U);H,P,E,L=salto_A(M);hs=sorted({M.h[i] for i in E});r=random.Random(3);cs=[c for c in itertools.combinations(hs,2)];tam=lambda c:sum(M.n[i] for i in E if M.h[i] in c);cs=sorted(cs,key=lambda c:-tam(c))[:40]
    print('notas por folio de la Botanica tardia:',{U[i]['fol']:round(M.lam([i],E,P),2) for i in L},'| una sola hoja, placebo desv.',round(placebo(M,E,P,1).std(),2))
    print('distancia tardia-Farmaceutica %.2f | tardia-temprana %.2f | temprana-Farmaceutica %.2f | O2-S %.2f'%(dist(M.d2(L,P)),dist(M.d2(L,E)),dist(M.d2(E,P)),dist(M.d2([i for i in P if M.h[i]=='O2'],[i for i in P if M.h[i]!='O2']))))
    J=M.d2(L,E);z=[]
    for c in itertools.combinations(sorted({M.h[i] for i in E+L}),2):q=[i for i in E+L if M.h[i] in c];z.append(M.d2(q,[i for i in E+L if M.h[i] not in c]))
    print('dentro de Botanica: O1+Q1 frente al resto, puesto entre las',len(z),'parejas posibles:',1+sum(np.array(z)>J+1e-12))
    # alineacion: ¿va en la direccion de Farmaceutica? coseno
    print('fraccion del cambio tardia-temprana que va hacia Farmaceutica (coseno): %.2f'%((M.pi(L,P)-M.pi(L,E)-M.pi(E,P)+M.pi(E,E))/math.sqrt(M.d2(L,E)*M.d2(E,P))))
    with Pool(9) as p:
        A=p.map(par2,[('tardia',('O1','Q1'))]+[('temprana',c) for c in cs],chunksize=1);B=p.map(celso2,[(a,b,s) for a,b in(('celso5','celso7'),('celso2','celso5'),('celso4','celso5'),('celso2','celso7'),('celso5','celso5'),('celso7','celso7')) for s in range(3)],chunksize=1)
    x=[q['Ip'] for a,q in A if a[0]=='temprana'];print(f"plano, dos hojas frente a Farmaceutica: tardia Ip {A[0][1]['Ip']:+.3f} E {A[0][1]['E']:+.4f} | 40 parejas tempranas de mas texto ({tam(cs[0]):.0f}-{tam(cs[-1]):.0f} palabras; tardia {sum(M.n[L]):.0f}) Ip {np.mean(x):+.3f} ({min(x):+.3f} a {max(x):+.3f})")
    G=defaultdict(list);[G[a[0]+'/'+a[1]].append(q['Ip']) for a,q in B];print('Celso con esos mismos tamanos, Ip:',{k:[round(t,3) for t in v] for k,v in G.items()})
    print('\npiezas que mas se mueven: % en Botanica A-G | Botanica O,Q | Farmaceutica')
    for c,nm in((0,'inicio'),(1,'centro'),(2,'final')):
        C=[Counter(tercios(w)[c] for i in g for w in U[i]['ws']) for g in(E,L,P)];n=[sum(q.values()) for q in C];K=sorted((k for k in C[0]|C[2] if C[0][k]+C[2][k]>=60),key=lambda k:-abs(C[0][k]/n[0]-C[2][k]/n[2])/math.sqrt(C[0][k]/n[0]+C[2][k]/n[2]))[:9];print(nm,' '.join(f"{k or '(vacio)'} {100*C[0][k]/n[0]:.1f}|{100*C[1][k]/n[1]:.1f}|{100*C[2][k]/n[2]:.1f}" for k in K))
    pal=[Counter(w for i in g for w in U[i]['ws']) for g in(E,L,P)];n=[sum(q.values()) for q in pal];K=sorted((k for k in pal[0]|pal[2] if pal[0][k]+pal[2][k]>=40),key=lambda k:-abs(pal[0][k]/n[0]-pal[2][k]/n[2])/math.sqrt(pal[0][k]/n[0]+pal[2][k]/n[2]))[:14];print('palabras',' '.join(f"{k} {100*pal[0][k]/n[0]:.1f}|{100*pal[1][k]/n[1]:.1f}|{100*pal[2][k]/n[2]:.1f}" for k in K))
    # misma hoja frente a folio contiguo
    print('\nmisma hoja frente a otra hoja del mismo cuaderno (dist^2), permutando que folios comparten hoja')
    for nm,v,s,q in(('Botanica A, A-G','A',('H1',),'ABCDEFG'),('Balnearia','B',('B2',),'M'),('Recetas','B',('S3',),'T')):
        for inte in(False,True):
            V=[u for u in folios(v,s,'espacio',inte) if u['cua'] in q];m=Med(V);dg=np.diag(m.G);D2=dg[:,None]+dg[None,:]-2*m.G;Q=defaultdict(list);[Q[u['cua']].append(i) for i,u in enumerate(V)]
            def f(h):
                a=b=wa=wb=0
                for I in Q.values():
                    for i,j in itertools.combinations(I,2):
                        w=m.n[i]*m.n[j]
                        if h[i]==h[j]:a+=w*D2[i,j];wa+=w
                        else:b+=w*D2[i,j];wb+=w
                return a/wa,b/wb
            h=list(m.h);o=f(h);rr=np.random.default_rng(1);z=[]
            for _ in range(1500):
                g=h[:]
                for I in Q.values():
                    t=[h[i] for i in I];rr.shuffle(t)
                    for i,x_ in zip(I,t):g[i]=x_
                y=f(g);z.append(y[1]-y[0])
            ad=[D2[i,j] for I in Q.values() for i,j in itertools.combinations(I,2) if abs(V[i]['pos']-V[j]['pos'])==1 and h[i]!=h[j]];lej=[D2[i,j] for I in Q.values() for i,j in itertools.combinations(I,2) if h[i]==h[j] and abs(V[i]['pos']-V[j]['pos'])>=3]
            print(f"  {nm:16} {'interior' if inte else 'todo    '} misma hoja {o[0]:.2f} | otra {o[1]:.2f} | p={(1+sum(np.array(z)>=o[1]-o[0]))/1501:.4f} | contiguos de hojas distintas {np.mean(ad):.2f} (n={len(ad)}) | misma hoja separados 3 o mas {np.mean(lej):.2f} (n={len(lej)})")
    # otras hojas que rompen la pareja seccion-cuaderno en B
    T,_=load();ex=defaultdict(list)
    for x_ in T:
        if x_.unit=='P' and x_.sec in 'TC' and x_.lang=='B' and x_.hand=='2' and '?' not in x_.w:ex[re.match(r'f\w+?(?=[rv])|fRos',x_.page+'')[0] if re.match(r'f\w+?(?=[rv])',x_.page) else x_.page].append(compact(x_.w))
    U=folios('B',('H2','B2','S3','H3','H5'));V=U+[dict(fol=k,hoja='N'+k,cua='N',pos=0,sec='T2',ws=w) for k,w in ex.items() if len(w)>=60];m=Med(V);g=lambda s:ix(V,lambda u:u['sec']==s);print('\nEje Botanica B mano 2 (0) -> Balnearia mano 2 (1):',{V[i]['fol']+' '+V[i]['cua']+' '+V[i]['sec']:round(m.lam([i],g('H2'),g('B2')),2) for i in g('T2')+g('H5')+g('H3')})
    print('Eje Botanica B mano 2 (0) -> Recetas mano 3 (1): Botanica Q2 mano 3',round(m.lam(g('H3'),g('H2'),g('S3')),2),'| Botanica mano 5',round(m.lam(g('H5'),g('H2'),g('S3')),2),'| distancias: Q2-Recetas %.2f, Q2-Bot. mano 2 %.2f'%(dist(m.G[np.ix_(g('H3'),g('H3'))].mean()+m.pi(g('S3'),g('S3'))-2*m.pi(g('H3'),g('S3'))),dist(m.G[np.ix_(g('H3'),g('H3'))].mean()+m.pi(g('H2'),g('H2'))-2*m.pi(g('H3'),g('H2')))))
