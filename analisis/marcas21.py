"""Seccion 21, parte 2: marcas de corte (a) y de pagina (b) en cada clase de tramo"""
from virgen21 import *
G='ktpfKTPF'
MAR={'d-,s- + ch,sh':('ini','a',lambda w:bool(re.match('[ds][CS]',w))),'d-,s- + a':('ini','a',lambda w:bool(re.match('[ds]a',w))),'y- + galaza':('ini','a',lambda w:bool(re.match('y['+G+']',w))),'-ly,-ldy':('fin','a',lambda w:bool(LY.search(w))),'y-,t- + ch,sh':('ini','b',lambda w:bool(re.match('[yt][CS]',w))),'-m':('fin','b',lambda w:w[-1]=='m')}
CONJ={('ini','a'):lambda w:any(MAR[k][2](w) for k in list(MAR)[:3]),('ini','b'):MAR['y-,t- + ch,sh'][2],('fin','a'):MAR['-ly,-ldy'][2],('fin','b'):MAR['-m'][2]}
NC={('ini','a'):'inicio, de corte (d-,s-,y+galaza)',('ini','b'):'inicio, de pagina (y-,t- + ch,sh)',('fin','a'):'final, de corte (-ly,-ldy)',('fin','b'):'final, de pagina (-m)'}
def estratos():
    """por clase de tramo: {(estrato,pagina): (primeras, ultimas, interior)}. Las etiquetas se comparan con el interior del texto corrido de su misma seccion y mano"""
    T_=tramos();o={k:defaultdict(lambda:([],[],[])) for k in T_};corr=defaultdict(list)
    for k in('parrafo','circulo','radio'):
        for l in T_[k]:
            e=(k,l['sec'],l['mano']) if k=='parrafo' else (l['sec'],l['mano']);ws=l['ws'];c=o[k][e,l['page']]
            if ok(ws[0]) and not l['ini']:c[0].append(ws[0])
            if ok(ws[-1]):c[1].append(ws[-1])
            if k!='radio':c[2].extend(w for w in ws[1:-1] if ok(w))
            corr[SECN[l['sec']]]+=[(l['page'],w) for w in ws[1:-1] if ok(w) and k!='radio']
    for l in loci():
        if l['tipo']=='P' and len(l['ws'])>=3 and l['sec'] in 'PBH':corr[SECN[l['sec']]]+=[(l['page'],w) for w in l['ws'][1:-1] if ok(w)]
    for l in T_['etiqueta']:
        e=SECN[l['sec']];c=o['etiqueta'][e,l['page']];ws=l['ws']
        if ok(ws[0]):c[0].append(ws[0])
        if ok(ws[-1]):c[1].append(ws[-1])
    for e in {k[0] for k in o['etiqueta']}:
        for p,w in corr[e]:o['etiqueta'][e,p][2].append(w)
    for (e,p) in list(o['radio']):
        for q,w in corr[SECN[e[0]]]:
            if q==p:o['radio'][e,p][2].append(w)
    return o
def referencia():
    """lo mismo en las ocho zonas de siempre: margen real y junto a un dibujo"""
    T=tabla20();o={k:defaultdict(lambda:([],[],[])) for k in('margen conocido','dibujo conocido')};DZ=('Bot2','Baln','Q2','O-S','A-G')
    for i,t in enumerate(T):
        k=(t[0],t[1]);sg=T[i+1][4] if i+1<len(T) and T[i+1][5]==t[5] else '$'
        if t[2]==0:o['margen conocido'][k][0].append(t[3])
        elif t[2]==2:o['margen conocido'][k][1].append(t[3])
        elif t[2]==1:
            for q in o:
                if q[0]=='m' or t[0] in DZ:o[q][k][2].append(t[3])
            if t[0] in DZ and t[4]=='|':o['dibujo conocido'][k][0].append(t[3])
            if t[0] in DZ and sg=='|':o['dibujo conocido'][k][1].append(t[3])
    return o
def lr(O,E):return math.log((O+.5)/(E+.5))
def lor(E,lado,f):
    """log de casos vistos / esperados por la tasa del interior de su estrato; y tasas"""
    S=defaultdict(lambda:np.zeros(4));j=0 if lado=='ini' else 1
    for k,c in E.items():S[k[0]]+=[sum(map(f,c[j])),len(c[j]),sum(map(f,c[2])),len(c[2])]
    O=Ex=n=0.
    for a,na,b,nb in S.values():
        if na>=1 and nb>=20:O+=a;Ex+=na*b/nb;n+=na
    return lr(O,Ex),100*O/max(n,1),100*Ex/max(n,1),int(n)
def precalc(E,F):
    """cuentas por hoja/pagina para remuestrear deprisa"""
    return {k:{q:(sum(map(f,c[0 if q[0]=='ini' else 1])),len(c[0 if q[0]=='ini' else 1]),sum(map(f,c[2])),len(c[2])) for q,f in F.items()} for k,c in E.items()}
def lor_(P,q,K):
    S=defaultdict(lambda:np.zeros(4))
    for k in K:S[k[0]]+=P[k][q]
    O=Ex=0.
    for a,na,b,nb in S.values():
        if na>=1 and nb>=20:O+=a;Ex+=na*b/nb
    return lr(O,Ex)
def con_ic(E,F,rg,nb=500):
    P=precalc(E,F);g=defaultdict(list);[g[k[0]].append(k) for k in P];o={q:lor_(P,q,list(P)) for q in F};B={q:[] for q in F}
    for _ in range(nb):
        K=[v[i] for v in g.values() for i in rg.integers(0,len(v),len(v))]
        for q in F:B[q].append(lor_(P,q,K))
    return o,{q:np.array(v) for q,v in B.items()}
def dictamen21(o,B,M,pagina):
    """M: log-razon en el margen conocido. pagina=True: se esperan las cuatro marcas; False: solo las de corte. Devuelve por prueba SI / NO / ? """
    v={}
    for q in CONJ:
        lo,hi=np.nanpercentile(B[q],(5,95));sube=lo>0
        v[q]=('SI' if sube else 'NO' if hi<=max(0,.25*M[q]) else '?') if pagina or q[1]=='a' else ('SI' if hi<.5*M[q] else 'NO' if lo>0 and o[q]>=.5*M[q] else '?')
    s=list(v.values());return v,'CONFIRMA' if s.count('SI')==4 else 'CONTRADICE' if s.count('NO')>=2 or (v['ini','a']=='NO' or v['fin','a']=='NO') else 'SIN DECIDIR'
def potencia(rg,n=40):
    """con los tamaños reales y las tasas del interior: textos donde los bordes son un corte (razones del dibujo), un margen (razones del margen) o nada"""
    E=estratos();Rf=referencia();RZ={k:{q:lor(Rf[k],q[0],f)[0] for q,f in CONJ.items()} for k in Rf};RZ['nada']={q:0. for q in CONJ};print('razones de referencia',{k:{f'{a}-{b}':round(math.exp(x),1) for (a,b),x in v.items()} for k,v in RZ.items()})
    for k,e in E.items():
        P=precalc(e,CONJ);S0={(s,q):sum(P[y][q][2] for y in P if y[0]==s)/max(1,sum(P[y][q][3] for y in P if y[0]==s)) for s in {y[0] for y in P} for q in CONJ};g=defaultdict(list);[g[y[0]].append(y) for y in P]
        for m,z in RZ.items():
            c=Counter();cv=Counter()
            for _ in range(n):
                P2={}
                for y in P:
                    d={}
                    for q in CONJ:d[q]=(rg.binomial(P[y][q][1],min(.95,S0[y[0],q]*math.exp(z[q]))),)+P[y][q][1:]
                    P2[y]=d
                o={q:lor_(P2,q,list(P2)) for q in CONJ};B={q:[] for q in CONJ}
                for _ in range(80):
                    K=[v[i] for v in g.values() for i in rg.integers(0,len(v),len(v))]
                    for q in CONJ:B[q].append(lor_(P2,q,K))
                v,d=dictamen21(o,B,RZ['margen conocido'],k=='parrafo');c[d]+=1;cv.update(f'{q[0]}-{q[1]}:{x}' for q,x in v.items())
            print(f'  {k:9} si los bordes son {m:16}',dict(c),{a:cv[a] for a in sorted(cv)})
