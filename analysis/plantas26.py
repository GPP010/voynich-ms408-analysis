"""Seccion 26, parte 1. Parejas Botanica - Farmaceutica tomadas de fuentes publicadas; medidas de vocabulario compartido entre paginas y de rotulo con pagina."""
from textos25 import *
from voy import clean
VN='https://www.voynich.nu/'
# (pagina de Botanica, pagina de Farmaceutica, fragmento de Petersen segun voynich.nu, fuente del enlace, quien segun ZL3b)
FIRMES=[('f1v','f102r1',204,'q01','Petersen, Stolfi'),('f18v','f102r2',212,'q03','FSG, Stolfi (?)'),('f19r','f102v1',240,'q03','Stolfi (?)'),('f23r','f102r2',213,'q03','FSG, GL'),('f32v','f102r2',206,'q04','FSG, Stolfi (?)'),('f37v','f102r1',203,'q05','Stolfi (?)'),('f47v','f102r2',205,'q06','Petersen'),('f48r','f89v2',61,'q06','Stolfi (?)'),('f48v','f89v2',54,'q06','Stolfi (?)')]
DUDOSAS=[('f4v','f101r',168,'q01',''),('f10v','f89v2',50,'q02',''),('f13v','f100v',133,'q02',''),('f17v','f99r',94,'q03',''),('f24r','f89v2',56,'q03',''),('f30r','f89r1',28,'q04',''),('f30v','f101r',150,'q04',''),('f33r','f89r1',31,'q05','Petersen'),('f34v','f99v',110,'q05',''),('f35v','f89r2',35,'q05',''),('f36r','f102v2',225,'q05',''),('f37r','f101v',188,'q05',''),('f44r','f99v',95,'q06',''),('f49r','f101r',155,'q07',''),('f51r','f99r',80,'q07',''),('f53r','f102r2',209,'q07',''),('f55v','f101r',150,'q07',''),('f57r','f89r1',25,'q08',''),('f90r2','f88r',11,'q15',''),('f90v2','f100v',136,'q15','Stolfi da f100r[1,3] (?)'),('f94v','f88v',22,'q17',''),('f96v','f99r',94,'q17','GL (?)'),('f96v','f100r',116,'q17',''),('f15v','f88r',8,'q15','Petersen'),('f40v','f89v2',52,'q15','Petersen'),('f43v','f89r1',26,'q15','Petersen'),('f87v','f89r2',40,'q15','Petersen')]
FILAS={'f88r':[5,4,2,1],'f88v':[4,3,3],'f89r1':[4,3,3],'f89r2':[4,2,6,4],'f89v2':[5,3,4],'f99r':[9,3,7,7,1],'f99v':[8,6,5,1],'f100r':[5,6,5],'f100v':[4,5,4],'f102r1':[1,1,2],'f102r2':[2,5,2],'f102v1':[5,3],'f102v2':[7,7,5]}
PRIM={'f88r':1,'f88v':13,'f89r1':23,'f89r2':33,'f89v2':50,'f99r':68,'f99v':95,'f100r':115,'f100v':131,'f102r1':201,'f102r2':205,'f102v1':234,'f102v2':214}
SALTA={39,228}
def rotulos():
    """rotulo de cada fragmento, solo si en su fila hay tantos rotulos (Lf) como fragmentos numerados. {fragmento: [palabras]} y todos los rotulos por pagina"""
    G=defaultdict(lambda:[[]]);T=defaultdict(list)
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[1] not in FILAS:continue
        if m[4]=='L' and m[5]=='f':
            w=[compact(x.replace('~','')) for x in clean(m[6],' ~') if x.replace('~','')];G[m[1]][-1].append(w);T[m[1]].append(w)
        elif G[m[1]][-1]:G[m[1]].append([])
    R={}
    for p,g in G.items():
        g=[x for x in g if x];n=PRIM[p];F=[]
        for k in FILAS[p]:
            f=[]
            while len(f)<k:
                if n not in SALTA:f.append(n)
                n+=1
            F.append(f)
        pares=zip(F,g) if len(F)==len(g) else ([(F[-1],g[-1])] if len(g)==1 and len(g[0])==len(F[-1])!=len(F[0]) else [])
        for f,x in pares:
            if len(f)==len(x):R.update(dict(zip(f,x)))
    if len(T['f102r2'])==2:R.update({212:T['f102r2'][0],213:T['f102r2'][1]})     # unicos rotulos de la pagina; van al final, tras el tercer parrafo: fila 3
    return R,T
def paginas():
    """texto de parrafo por pagina de A, mano 1: Botanica (E: cuadernos A-G; L: O-S) y Farmaceutica"""
    B=defaultdict(list);F=defaultdict(list);b={}
    for l in corpus('A'):
        w=[x for x in l['ws'] if ok(x)]
        if l['sec']=='P1':F[l['page']]+=w
        else:B[l['page']]+=w;b[l['page']]=blk(l)
    return dict(B),dict(F),b
def frec(P):
    c=Counter(w for x in P for w in x);n=sum(c.values());return c,n
def bigr(ws):return Counter(q for w in ws for q in zip('^'+w,w+'$'))
class Vocab:
    """S(h,q): palabras distintas de q que tambien estan en h, menos las esperadas por el largo de h, con peso -ln(frecuencia). Despues se descuenta, con una recta por q, lo que anuncia el parecido de signos de las dos paginas"""
    def __init__(s,B,F,signos=1,cerca=0):
        s.H=sorted(B);s.Q=sorted(F);c,n=frec(list(B.values())+list(F.values()));s.f=lambda w:(c.get(w,0)+.5)/(n+1);NH={h:len(B[h]) for h in B};SH={h:set(B[h]) for h in B};M=np.zeros((len(s.H),len(s.Q)))
        if cerca:
            V=[w for w in c];ix=defaultdict(set)
            for a,b in vecinas(V):ix[V[a]].add(V[b]);ix[V[b]].add(V[a])
        Wd=sorted(set().union(*[set(x) for x in F.values()]));iw={w:i for i,w in enumerate(Wd)};hw=[[iw[x] for x in SH[h] if x in iw] for h in s.H];X0=np.zeros((len(s.H),len(Wd)));[X0[i].__setitem__(z,1) for i,z in enumerate(hw)];p=np.array([s.f(w) for w in Wd]);X1=X0
        if cerca:
            X1=X0.copy();SHi=[SH[h] for h in s.H];uso=np.array([len(w)>=4 for w in Wd])
            for w in Wd:
                if ix[w]:
                    K=ix[w];p[iw[w]]+=sum(s.f(x) for x in K)
                    for i,S_ in enumerate(SHi):
                        if not K.isdisjoint(S_):X1[i,iw[w]]=1
        p=np.minimum(p,.9);nh=np.array([NH[h] for h in s.H])[:,None];Y=(X1-(1-(1-p)[None,:]**nh))*(-np.log(p))
        if cerca:Y=Y*uso
        for j,q in enumerate(s.Q):M[:,j]=Y[:,[iw[w] for w in set(F[q])]].sum(1)
        if signos:
            al=sorted(set().union(*[bigr(x) for x in list(B.values())+list(F.values())]));vec=lambda ws:(lambda k:(lambda z:np.sqrt(z/z.sum()))(np.array([k[a]+.05 for a in al],float)))(bigr(ws));X=np.array([vec(B[h]) for h in s.H])@np.array([vec(F[q]) for q in s.Q]).T
            x=X-X.mean(0);y=M-M.mean(0);M=y-(x*y).sum()/(x*x).sum()*x
        s.M=M;s.ih={h:i for i,h in enumerate(s.H)};s.iq={q:j for j,q in enumerate(s.Q)}
    def prueba(s,P,est,r,nb=4000,veta=()):
        """P: parejas (h,q); est: pagina -> estrato. Media de S menos la de paginas al azar del mismo estrato. veta: parejas publicadas, que no valen como azar"""
        o=np.mean([s.M[s.ih[h],s.iq[q]] for h,q in P]);V=set(veta)|set(P);C=[[s.ih[x] for x in s.H if est[x]==est[h] and (x,q) not in V] for h,q in P];J=[s.iq[q] for _,q in P]
        z=np.mean([s.M[r.choice(c,nb),j] for c,j in zip(C,J)],0);return o-z.mean(),float((1+np.sum(z>=o))/(1+nb)),z.std()
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def tabla_rot(R,B):
    """para cada rotulo y pagina: -ln de las palabras que, por azar y segun el largo de la pagina, se le parecerian tanto como la mas parecida"""
    c,n=frec(B.values());V=list(c);out={}
    for k,ws in R.items():
        ws=[w for w in ws if ok(w) and len(w)>2]
        if not ws:continue
        z={}
        for w in ws:
            S={v:1-ed(w,v)/max(len(w),len(v)) for v in V};a=np.array([S[v] for v in V]);m=np.array([c[v] for v in V]);u=sorted(set(a));F={x:m[a>=x-1e-9].sum()/n for x in u}
            for h in B:
                s=max(S[x] for x in B[h]);z[h]=max(z.get(h,-9),-math.log(1-(1-min(F[s],1-1e-9))**len(B[h])))
        out[k]=z
    return out
def prueba_rot(T,P,est,r,nb=4000,veta=()):
    """P: (pagina, fragmento)"""
    P=[(h,k) for h,k in P if k in T];V=set(veta)|set(P)
    if not P:return None
    o=np.mean([T[k][h] for h,k in P]);z=np.mean([r.choice([T[k][x] for x in T[k] if est[x]==est[h] and (x,k) not in V],nb) for h,k in P],0);return o-z.mean(),float((1+np.sum(z>=o))/(1+nb)),len(P)
