"""Seccion 22, parte 1b: ¿por que el comienzo de renglon rechaza qo- y o- en B, y que ocupa el hueco?"""
from enlace22 import *
from sust21 import clase,KC
GRP={'2 (B)':lambda p:p['lang']=='B' and p['mano']=='2','3 (B)':lambda p:p['lang']=='B' and p['mano']=='3','B':lambda p:p['lang']=='B','A':lambda p:p['lang']=='A'}
YF=set('y');CF=set('lrnm')      # finales: -y ; consonante
Gq='ktpfKTPF'
def fina(w):
    """clase fina de comienzo"""
    if w[:2]=='qo':return 'qo+galaza' if w[2:3] and w[2] in Gq else 'qo+otra'
    if w[0]=='q':return 'qo+otra'
    if w[0]=='o':return 'o+galaza' if w[1:2] and w[1] in Gq else 'ol-,or-' if w[1:2] and w[1] in 'lr' else 'o+otra'
    if w[0] in 'kK':return 'k-'
    if w[0] in 'tT':return 't-' if not re.match('t[CS]',w) else 't+ch,sh'
    if w[0] in 'pfPF':return 'p-,f-'
    if w[0] in 'CS':return 'ch-,sh-'
    if w[0]=='a':return 'a-'
    if w[0]=='l':return 'l-'
    if w[0]=='r':return 'r-'
    m=re.match('([dsy])(.?)',w)
    if m:
        x,c=m[1],m[2]
        return x+('+ch,sh' if c and c in 'CS' else '+a' if c=='a' else '+o' if c=='o' else '+galaza' if c and c in Gq else '+otra')
    return 'otras'
KF=['qo+galaza','qo+otra','o+galaza','ol-,or-','o+otra','ch-,sh-','a-','k-','t-','p-,f-','l-','r-','t+ch,sh','d+ch,sh','s+ch,sh','y+ch,sh','d+a','s+a','y+a','d+o','s+o','y+o','y+galaza','d+otra','s+otra','y+otra','d+galaza','s+galaza','otras'];IF={k:i for i,k in enumerate(KF)}
SIT=['abre parrafo','comienzo de renglon','interior, tras -y','interior, tras consonante','interior, tras otra','tras dibujo']
def filas(P):
    """(parrafo, sitio, palabra)"""
    o=[]
    for q,p in enumerate(P):
        for j,l in enumerate(p['L']):
            ws,sp=l['ws'],l['sep']
            for i,w in enumerate(ws):
                if not ok(w):continue
                if i==0:s='abre parrafo' if l['ini'] else 'comienzo de renglon'
                elif sp[i]=='|':s='tras dibujo'
                elif not ok(ws[i-1]) or i==len(ws)-1:continue
                else:s='interior, tras -y' if ws[i-1][-1] in YF else 'interior, tras consonante' if ws[i-1][-1] in CF else 'interior, tras otra'
                o.append((q,s,w))
    return o
def cubo(P,F,f):
    """(estrato, hoja) -> cuentas [sitio][f si/no]"""
    U=defaultdict(lambda:np.zeros((len(SIT),2)))
    for q,s,w in F:p=P[q];U[(p['lang'],p['sec'],p['mano']),p['hoja']][SIT.index(s),int(not f(w))]+=1
    return U
def tasas22(U,J=None):
    """% por sitio; cada estrato pesa por sus comienzos de renglon"""
    S=defaultdict(lambda:np.zeros((len(SIT),2)))
    for k,v in U.items():S[k[0]]+=v*(1 if J is None else J.get(k,0))
    nu=np.zeros(len(SIT));de=np.zeros(len(SIT))
    for v in S.values():
        n=v.sum(1);w=n[1]
        if w<20:continue
        ok_=n>=5;nu+=np.where(ok_,w*v[:,0]/np.maximum(n,1),0);de+=np.where(ok_,w,0)
    return 100*nu/np.maximum(de,1e-9)
def remuestra(U,rg,nb,f=tasas22):
    g=defaultdict(list);[g[k[0]].append(k) for k in U];o=[]
    for _ in range(nb):o.append(f(U,Counter(v[i] for v in g.values() for i in rg.integers(0,len(v),len(v)))))
    return np.array(o)
def permiso(P,F,sel,f,rg,nb=500):
    """¿el comienzo de renglon se porta como el sitio que sigue a una consonante (0) o a -y (1)?"""
    U=cubo(P,[x for x in F if sel(P[x[0]])],f);r=tasas22(U);B=remuestra(U,rg,nb);ix=lambda t:(t[...,1]-t[...,3])/(t[...,2]-t[...,3]);return r,B,float(ix(r)),np.percentile(ix(B),(2.5,97.5))
def dic_permiso(r,B,i,ic):
    sep=np.percentile(B[:,2]-B[:,3],2.5);return 'NO APLICABLE' if sep<=0 else 'COMO SIN -y DELANTE' if ic[1]<.35 else 'RECHAZO PROPIO' if False else 'COMO TRAS -y' if ic[0]>.65 else 'SIN DECIDIR'
def formas(P,F,sel,sitio,trans=lambda w:w,seed=22,minimo=5):
    """formas que ganan o pierden sitio frente al interior: se buscan en media coleccion de hojas y se confirman en la otra, en los dos sentidos. z de Poisson con esperado por estrato"""
    H=sorted({(P[q]['lang'],P[q]['hoja']) for q,_,_ in F if sel(P[q])});r=__import__('random').Random(seed);r.shuffle(H);mit={h:i%2 for i,h in enumerate(H)};D_=[[defaultdict(Counter),defaultdict(Counter)] for _ in range(2)]
    for q,s,w in F:
        p=P[q]
        if sel(p) and (s==sitio or s.startswith('interior')):D_[mit[p['lang'],p['hoja']]][int(s==sitio)][p['lang'],p['sec'],p['mano']][trans(w)]+=1
    def z(m):
        I,B=D_[m];o={};O=Counter();E=Counter()
        for g,b in B.items():
            i=I.get(g,Counter());ni,nb=sum(i.values()),sum(b.values())
            if ni<20:continue
            for w in set(i)|set(b):O[w]+=b[w];E[w]+=nb*(i[w]+.0)/ni
        n=sum(O.values());return {w:(O[w],E[w],(O[w]-E[w])/math.sqrt(max(E[w],.5)+.5*E[w]**2/n+.25*O[w])) for w in set(O)|set(E)}
    Z=[z(0),z(1)];o={}
    for a,b in((0,1),(1,0)):
        for w,(ob,es,v) in Z[a].items():
            if abs(v)>2.5 and max(ob,es)>=minimo and w in Z[b] and Z[b][w][2]*np.sign(v)>1.64:o[w]=(Z[0].get(w,(0,0,0))[0]+Z[1].get(w,(0,0,0))[0],Z[0].get(w,(0,0,0))[1]+Z[1].get(w,(0,0,0))[1])
    return sorted(o.items(),key=lambda x:-(x[1][0]-x[1][1])),sum(sum(max(0,v[0]) for v in z_.values()) for z_ in Z)
def cuenta_clases(P,F,sel,f=fina,K=KF):
    """% por clase fina en cada sitio, estratificado"""
    U=defaultdict(lambda:np.zeros((len(SIT),len(K))));ix={k:i for i,k in enumerate(K)}
    for q,s,w in F:
        p=P[q]
        if sel(p):U[(p['lang'],p['sec'],p['mano']),p['hoja']][SIT.index(s),ix[f(w)]]+=1
    def t(U_,J=None):
        S=defaultdict(lambda:np.zeros((3,len(K))))
        for k,v in U_.items():S[k[0]]+=np.array([v[0],v[1],v[2]+v[3]+v[4]])*(1 if J is None else J.get(k,0))
        nu=np.zeros((3,len(K)));de=np.zeros(3)
        for v in S.values():
            n=v.sum(1);w=n[1]
            if w<20 or n[2]<20:continue
            o_=n>=5;nu+=(w*o_)[:,None]*v/np.maximum(n,1)[:,None];de+=w*o_
        return 100*nu/np.maximum(de,1e-9)[:,None]
    return U,t
