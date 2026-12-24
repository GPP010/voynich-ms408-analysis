"""Seccion 22, parte 2: -m y -ly/-ldy en cuatro posiciones limpias"""
from comienzo22 import *
from marcas21 import tramos
CM=re.compile('.*[ao](l|r|i*n|m|ly|ldy|ry)$');esm=lambda w:w[-1]=='m';esl=lambda w:bool(LY.search(w))
POS=['interior','(a) fin de renglon','(b) fin de parrafo','(c) ante un dibujo','(d) etiqueta','(d) radio','(d) circulo']
def fines(P,todo=True):
    """(estrato, hoja, posicion, palabra, largo relativo del renglon)"""
    o=[]
    for p in P:
        e=(p['sec'],p['mano']);n_=[sum(map(len,l['ws']))+len(l['ws'])-1 for l in p['L']];med_=np.median(n_[:-1]) if len(n_)>1 else np.nan
        for j,l in enumerate(p['L']):
            ws,sp=l['ws'],l['sep'];u=j==len(p['L'])-1
            if len(ws)<3:continue
            for i,w in enumerate(ws):
                if not ok(w) or i==0:continue
                if i==len(ws)-1:
                    if u and not p['ci']:continue
                    o.append((e,p['hoja'],POS[2] if u else POS[1],w,n_[j]/med_ if med_ else np.nan))
                else:o.append((e,p['hoja'],POS[3] if sp[i+1]=='|' else POS[0],w,np.nan))
    if todo:
        T_=tramos();corr={'A':'C'}
        for k,n in(('etiqueta',POS[4]),('radio',POS[5]),('circulo',POS[6])):
            for l in T_[k]:
                e=('T' if False else l['sec'],l['mano']);w=l['ws'][-1]
                if ok(w):o.append((e,l['hoja'],n,w,np.nan))
                if k!='etiqueta':o+=[(e,l['hoja'],POS[0],x,np.nan) for x in l['ws'][1:-1] if ok(x)]
    return o
def cubo_f(O,f,elig,pos=lambda x:x[2]):
    """(posicion, estrato, hoja) -> [casos, total]; elig: solo entre palabras que podrian llevar la marca"""
    U=defaultdict(lambda:np.zeros(2))
    for x in O:
        k=pos(x)
        if k is None or (elig and not CM.match(x[3])):continue
        U[k,x[0],x[1]]+=[f(x[3]),1]
    return U
def tasa(U,k,J=None):
    s=sum((v*(1 if J is None else J.get(q[1:],0)) for q,v in U.items() if q[0]==k),np.zeros(2));return s
def compara(U,a,b,rg,nb=1000,estr=True):
    """razon de tasas a/b. estr: b se promedia con los pesos de a por estrato (mismas secciones y manos)"""
    ks=sorted({q[1:] for q in U},key=str);ix={k:i for i,k in enumerate(ks)};es_=sorted({k[0] for k in ks},key=str);ie=np.array([es_.index(k[0]) for k in ks]);A=np.zeros((len(ks),2));B=np.zeros((len(ks),2))
    for q,v in U.items():
        if q[0]==a:A[ix[q[1:]]]+=v
        elif q[0]==b:B[ix[q[1:]]]+=v
    def r(w):
        if not estr:x,y=(A*w[:,None]).sum(0),(B*w[:,None]).sum(0);return math.log(((x[0]+.5)/(x[1]+1))/((y[0]+.5)/(y[1]+1)))
        x=np.zeros((len(es_),2));y=np.zeros((len(es_),2));np.add.at(x,ie,A*w[:,None]);np.add.at(y,ie,B*w[:,None]);k=(x[:,1]>0)&(y[:,1]>=5);return math.log((x[k,0].sum()+.5)/((x[k,1]*y[k,0]/y[k,1]).sum()+.5))
    o=r(np.ones(len(ks)));gi=[np.where(ie==i)[0] for i in range(len(es_))];Z=[]
    for _ in range(nb):w=np.zeros(len(ks));[np.add.at(w,rg.choice(g,len(g)),1) for g in gi];Z.append(r(w))
    return math.exp(o),np.exp(np.percentile(Z,(2.5,97.5)))
def largo(U_O,rg,f,elig=True,nb=1000):
    """fin de parrafo frente a fin de renglon entre renglones del mismo largo relativo"""
    B=lambda r:None if r!=r else 'corto' if r<.6 else 'medio' if r<.9 else 'lleno'
    return {b:cubo_f([x for x in U_O if B(x[4])==b],f,elig) for b in('corto','medio','lleno')}
def lectura(ba,bd,ca):
    """ba: (razon, IC) de fin de parrafo / fin de renglon; bd: fin de parrafo / etiquetas, radios y circulos; ca: dibujo / fin de renglon"""
    (r1,(l1,h1)),(r2,(l2,h2)),(r3,(l3,h3))=ba,bd,ca
    if l1>=.8:return 'CIERRE TOTAL' if h3<.5 else 'CIERRE SIN DISTINGUIR EL DIBUJO'
    if h1<.8:return ('MARCA DE MARGEN CON UN RESTO DE FINAL' if l2>.5 and h2<2 else 'MARCA DE MARGEN; NO CIERRA PARRAFOS' if h2<1 else 'MARCA DE MARGEN')
    return 'SIN DECIDIR'
