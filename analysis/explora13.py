"""Seccion 13, EXPLORATORIO y posterior al protocolo: (1) puntuacion corregida; (2) minimos de h2 por familia; (3) eleccion de homofono por la union. Salida: r38.txt"""
from marcador13 import *
from modelos13 import _P,_S
def informativas(R,parte='re'):
    V=R['V'][parte,'espacio'];o=set()
    for v in 'AB':
        for h in SUB:
            for k in SUB[h]:
                d=abs(V[v][k]-R['cero'][parte][v][k])
                if d>max(1.96*R['se'][v][k],.15*d):o.add((v,k))
    return o|{('AB','div')}
def corr(M,R,I):
    P,_,_=puntua(M,R,'re');o={h:[P[v,k] for v in 'AB' for k in SUB[h] if (v,k) in I] for h in SUB};o[6]=[P['AB','comun'],P['AB','div']];return {h:float(np.nanmean(o[h])) if o[h] else float('nan') for h in range(1,8)}
def pmi(ws):
    o,_=oe(Counter(p for w in ws for p in zip(w,w[1:])));return {k:lo(v) for k,v in o.items() if v[1]>=5}
def elige(cands,prev,T,b,r):
    if prev is None or b==0:return cands[r.randrange(len(cands))]
    w=[2**(b*T.get((prev,c[0]),0)) for c in cands];return r.choices(cands,w)[0]
def naibbe_union(txt,r,v,b,n):
    """Naibbe original, pero la tabla no la decide la carta: se sacan 6 cartas y se elige la que mejor enlaza con el final anterior, segun las reglas INTERNAS del propio cifrado"""
    T=pmi(naibbe_orig(txt[:9000],random.Random(1),v));txt=re.sub('k','c',txt.replace('w','uu').replace('j','i'));o=[];i=0;pv=None
    while i<len(txt) and len(o)<n:
        cs=[]
        if i==len(txt)-1 or r.random()<17/36:
            cs=[compact(COD[f'unigram_{t}_{txt[i]}']) for t in r.choices(TAB,BAR[v],k=6)];i+=1
        else:
            for _ in range(60):
                w=_P[r.choices(TAB,BAR[v])[0],txt[i]]+_S[r.choices(TAB,BAR[v])[0],txt[i+1]]
                if w not in UNI and CAT[w]==1:cs.append(compact(w))
                if len(cs)==6:break
            i+=2
            if not cs:cs=[compact(w)]
        w=elige(cs,pv,T,b,r);o.append(w);pv=w[-1]
    return o
def generador_union(m,v,r,b,n):
    """rejilla o palabras barajadas: 6 candidatas y se elige por la union con las mismas reglas internas"""
    z=rejilla(6*n,v,r,300,20) if m=='D3' else autocita(6*n,v,r,120,.5) if m=='D2' else [r.choice(piezas(v)[3]) for _ in range(6*n)];T=pmi(z[:9000]);o=[];pv=None
    for i in range(n):w=elige([z[i+j*n] for j in range(6)],pv,T,b,r);o.append(w);pv=w[-1]
    return o
def gu(a):
    m,lg,b,parte,s=a;o=[]
    for v in 'AB':
        mo=molde(v,parte);N=sum(l['n'] for l in mo);r=random.Random(f'{m}{lg}{b}{s}{v}')
        if m=='A1':
            c=claro(lg,v,s);L=rellena(mo,lambda q:naibbe_union(''.join(c(q)),r,v,b,sum(l['n'] for l in mo if l['sec'][0]==q)+5))
        else:
            z=generador_union(m,v,r,b,N);i=0;L=[]
            for l in mo:L.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=z[i:i+l['n']],du=[False]*l['n']));i+=l['n']
        o.append(L)
    return a,todo(*o,seed=s)
if __name__=='__main__' and sys.argv[1:]!=['union']:
    R=ref();res=pickle.load(open(INT+'res13.pkl','rb'));I=informativas(R);print('submedidas que NO distinguen el Voynich del cero (excluidas):',[(v,k) for v in 'AB' for h in SUB for k in SUB[h] if (v,k) not in I])
    print('\n== 1. puntuacion corregida (sin submedidas no informativas), reserva');print(f"{'':16}"+'    '.join(str(h) for h in range(1,8))+'   total | sin 1,2,4')
    f=lambda n,H_:print(f"{n:16}"+' '.join(f'{H_[h]:.2f}' for h in range(1,8))+f'  {sum(H_.values()):.2f} | {sum(H_[h] for h in(3,5,6,7)):.2f}  '+' '.join(ver(H_[h])[0].upper() for h in range(1,8)))
    f('Voynich ajuste',corr(R['V']['aj','espacio'],R,I));[f(q[0]+' '+q[1]+(' *' if q[2] else ''),corr(o[0],R,I)) for q,o in res['O'].items()]
    print('\n== 1b. objetivo con dudosos unidos: huellas que cambian de veredicto');V2={**R,'V':{**R['V'],('re','espacio'):R['V']['re','union']}}
    for q,o in res['O'].items():
        a,b=corr(o[0],R,I),corr(o[0],V2,I);d={h:(ver(a[h]),ver(b[h])) for h in a if ver(a[h])!=ver(b[h])}
        if d and not q[2]:print('  ',q[0],q[1],d)
    print('\n== 2. variante de cada familia con menor h2 y mayor masa prohibida, pliegos de ajuste (Voynich A/B h2 %.2f/%.2f, proh %.2f/%.2f)'%tuple(R['V']['aj','espacio'][v][k] for k in('h2','proh') for v in 'AB'))
    with Pool(9) as p:
        import corre13;G=p.map(corre13.uno,[(m,l,k,'aj',0,False) for m,l,k in corre13.REJ if m in 'BCA2'],chunksize=2)
        for m in('A2','B','C'):
            z=[(M[v]['h2'],v,a[1],str(a[2]),M[v]['proh'],M[v]['rig'],M[v]['esp']) for a,M in G if a[0]==m for v in 'AB'];print('  ',m,'h2 min',[round(x,2) if isinstance(x,float) else x for x in min(z)],'| proh max %.2f'%max(q[4] for q in z))
    print('\n== 4. e precedida de C,S,k,t,p,f,K,T,P,F,e (%)');g=lambda L:(lambda c:round(100*sum(v for (a,b),v in c.items() if b=='e' and a in 'CSktpfKTPFe')/max(1,sum(v for (a,b),v in c.items() if b=='e')),1))(internos(L))
    print({'Voynich A':g(voynich('A','re')),'Voynich B':g(voynich('B','re')),**{m+v:g(genera(m,l,'re',0)[i]) for m,l in(('A1','lat'),('A3','lat'),('D1','-'),('D2','-'),('D3','-')) for i,v in enumerate('AB')}})
if __name__=='__main__' and sys.argv[1:]==['union']:
    R=ref();I=informativas(R);f=lambda n,H_:print(f"{n:22}"+' '.join(f'{H_[h]:.2f}' for h in range(1,8))+f'  {sum(H_.values()):.2f} | {sum(H_[h] for h in(3,5,6,7)):.2f}  '+' '.join(ver(H_[h])[0].upper() for h in range(1,8)))
    with Pool(9) as p:
        print('\n== 3. homofono o candidata elegidos por la union (beta ajustado en los pliegos de ajuste)')
        BE=(0,.25,.5,.75,1,1.5);Q=[('A1','lat'),('A1','ita'),('D3','-'),('D2','-'),('barajado','-')];G=p.map(gu,[(m,l,b,'aj',s) for m,l in Q for b in BE for s in range(2)],chunksize=1);A=defaultdict(list);[A[a[:3]].append(M) for a,M in G];best={}
        for (m,l,b),Ms in A.items():
            M=media(Ms);e=sum(abs(M[v][k]-R['V']['aj','espacio'][v][k])/abs(R['V']['aj','espacio'][v][k]) for v in 'AB' for k in('rho','uni'))
            if (m,l) not in best or e<best[m,l][0]:best[m,l]=(e,b)
        F=p.map(gu,[(m,l,b,'re',s) for (m,l),(_,b) in best.items() for s in range(5)],chunksize=1);Z=defaultdict(list);[Z[a[:3]].append(M) for a,M in F]
        for q,Ms in Z.items():
            M=media(Ms);f(f'{q[0]} {q[1]} b={q[2]}',corr(M,R,I));print('     ',{v:{k:round(M[v][k],2) for k in('h2','rig','esp','rho','uni','ini','proh','sec')} for v in 'AB'})
