"""Seccion 14: robustez y pruebas EXPLORATORIAS posteriores al sellado. Argumento: piezas (r47), rotulos (r48), duelo (r49)"""
from corre14b import *
from corre14a import secs
from rotulos14 import *
def _p(a):
    t,x=a
    if t=='fuera':
        n,j,dud=x;v,s1,s0=CON[n];A,B=secs(v,s1,dud),secs(v,s0,dud);f=(sorted(A)+sorted(B))[j];A={k:z for k,z in A.items() if k!=f};B={k:z for k,z in B.items() if k!=f};z=prueba(A,B,'tercios',39,None,j);return a,(f,z)
    if t=='celso':
        con,p,q,cn=x;v,s1,s0=CON[con];z=prueba(corta_en(obra(p),tam(v,s1)),corta_en(obra(q),tam(v,s0)),cn,19,None,1);return a,z
    if t=='azar':     # sin diferencia real: Botanica A partida en dos grupos de bifolios
        n,s=x;v='A';A=secs('A','H1');k=sorted(A);r=random.Random(s);r.shuffle(k);z=prueba({i:A[i] for i in k[:8]},{i:A[i] for i in k[8:]},'tercios',39,None,s);return a,z
def piezas():
    Q=[('fuera',(n,j,'espacio')) for n,m in(('A mano1 H/P',0),('B mano2 H/B',10)) for j in(range(24,27) if not m else range(10))]+[('celso',(c,p,q,cn)) for c in CON for p,q in(('celso5','celso7'),('celso2','celso7'),('celso2','celso5'),('celso3','celso8'),('celso4','celso5')) for cn in('tercios','mitades')]+[('azar',('H',s)) for s in range(6)]
    with Pool(9) as p:Z=p.map(_p,Q,chunksize=1)
    f=lambda z:f"Ip {z['ob']['Ip']:+.3f} It {z['ob']['It']:+.3f} E {z['E'][0]:+.4f} (nulo {z['E'][1]:+.4f}) p={z['E'][3]:.3f} parte entera {100*z['E'][0]/max(z['ob']['It'],1e-9):.0f}%"
    for a,z in Z:print(a[0],a[1],('sin '+z[0]+' '+f(z[1])) if a[0]=='fuera' else f(z))
    S,B=secs('B','H2'),secs('B','B2')
    for w in('Sey','Sedy','Cedy','Sol','dol','Ceody','s','Ceky','qokal'):print(w,'Bot.',[S[k].count(w) for k in sorted(S)],'Baln.',[B[k].count(w) for k in sorted(B)])
def rotulos():
    r=random.Random(5);t,_=load();T=secs('A','P1');resto=Counter(w for v in 'AB' for l in voynich(v,'todo') if l['sec']!='P1' for w in l['ws'] if ok(w));todo=Counter(resto);[todo.update(q) for q in T.values()]
    L={n:[compact(x.w) for x in t if x.sec==S and x.unit=='L' and (s is None or x.sub==s) and '?' not in x.w] for S,s,n in(('P','c','recipientes'),('P','f','plantas'),('Z',None,'zodiaco'),('B',None,'balnearia'),('A',None,'astronomia'))};HA=secs('A','H1');L['nuevas de Botanica A']=[w for k in HA for w in set(HA[k]) if en(w) and todo[w]==HA[k].count(w)]
    for cn in('eva','tercios','mitades'):
        print('\ncorte',cn)
        for n,l in L.items():
            res=resto if n[0]!='n' else Counter({w:c for w,c in resto.items() if w not in set(l)});z=analiza(T,res,l,globals()[cn]);print(f"  {n:22} nuevas {len(z['lab'])}/{z['n']}  {z['d']:+.2f} desv. p={pval(z['ref'],z['lab'],r):.4f}")
    # ¿rotulos = dos palabras pegadas?
    fr={w for w,c in todo.items() if c>=5 and len(w)>=2};par=lambda w:any(w[:i] in fr and w[i:] in fr for i in range(2,len(w)-1));ref=[w for f in T for w in set(T[f]) if en(w) and todo[w]==Counter(T[f])[w]];ref+=L['nuevas de Botanica A']
    print('\n% de palabras nuevas de 5-8 signos que son dos palabras frecuentes (>=5 casos, >=2 signos) pegadas, igualando longitud con las de referencia')
    por=defaultdict(list);[por[len(w)].append(par(w)) for w in ref]
    for n,l in L.items():
        q=[w for w in l if en(w) and (w not in todo or n[0]=='n')];e=np.mean([np.mean(por[len(w)]) for w in q]);sm=[np.mean([r.choice(por[len(w)]) for w in q]) for _ in range(2000)];o=np.mean([par(w) for w in q]);print(f"  {n:22} n={len(q)} {100*o:.0f}% | referencia {100*e:.0f}% (95 %: {100*np.percentile(sm,2.5):.0f}-{100*np.percentile(sm,97.5):.0f})")
    print('recipientes:',[(w,[w[:i]+'+'+w[i:] for i in range(2,len(w)-1) if w[:i] in fr and w[i:] in fr][:1]) for w in L['recipientes'] if en(w) and w not in todo])
def cambia_clave(t,s,seed):
    """misma cifra y tablas; cada seccion baraja que letra ocupa cada fila de la tabla (cambio de clave)"""
    r=random.Random(f'{s}{seed}');a='abcdefghilmnopqrstuvxyz';b=list(a);r.shuffle(b);return nrm(t).translate(str.maketrans(a,''.join(b)))
def _d(a):
    t,m,l,s=a;P=pickle.load(open(INT+'par14.pkl','rb'));import duelo14 as D
    if t=='particion':D.PAR.clear();D.PAR.update(partes(99));L=cruzado(nm(m),l,s,P[m,l])
    else:
        k,cl=m;f=D.letras
        if cl:D.letras=lambda lg,v,q,sd:cambia_clave(f(lg,v,q,sd),q if cl=='seccion' else 'x',s)
        L=cruzado('N',l,s,{i:dict(k=k,arr=1) for i in range(3)});D.letras=f
    M=mide14(*L,s)
    for q,(v,x,y) in CON.items():
        g=[defaultdict(list),defaultdict(list)]
        for z in L['AB'.index(v)]:
            if z['sec'] in(x,y):g[z['sec']==y][z['fold']]+=z['ws']
        e=mide_exceso(g[0],g[1],tercios,1,s);M['_E',q]=(e['Ip'],e['E'],e['exc'])
    if t=='particion':D.PAR.clear();D.PAR.update(partes(14))
    return a,M
def duelo():
    from puntua14 import N_,L,tot,med
    R=pickle.load(open(INT+'ref14.pkl','rb'));T=R['V']['espacio',None];Q=[('particion',m,l,s) for m,l in(('N','lat'),('N','ita'),('Rs','-'),('Rs0','-'),('V0','-'),('Vs','-')) for s in range(4)]+[('clave',(k,c),l,s) for k,c in((4,None),(4,'fija'),(4,'seccion'),(8,None),(16,None)) for l in('lat','ita') for s in range(4)]
    with Pool(9) as p:Z=p.map(_d,Q,chunksize=1)
    G=defaultdict(list);[G[a[:3]].append(M) for a,M in Z]
    for q,Ms in G.items():
        M=med(Ms);h=puntos(M,T,R)[1];g=lambda k:'%.2f/%.2f'%(M['A'][k],M['B'][k]);print(f"{str(q):38}",' '.join(f'{h[k]:.2f}' for k in h),L(h),f'{tot(h):.2f}','| h2',g('h2'),'rho',g('rho'),'uni',g('uni'),'ini',g('ini'),'sec',g('sec'),'secB mano2 %.2f'%np.mean([x['B']['_secm2'] for x in Ms]),'div %.2f'%M['AB']['div'],'| Ip,E',' '.join('%.3f %+.4f'%tuple(np.mean([x['_E',c][:2] for x in Ms],0)) for c in CON))
if __name__=='__main__':globals()[sys.argv[1]]()
