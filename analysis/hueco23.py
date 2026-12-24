"""Seccion 23: ¿depende el enlace entre palabras vecinas del ancho fisico del hueco? Medidas sobre los 20 folios ya medidos (secciones 10-12)."""
import pickle
from enlace22 import *
from comienzo22 import fina,Gq
BET=-.7      # pendiente que preveria la seccion 22 si el paso de 1,41 (dudoso, 0,76 anchos) a 1,01 (seguro, 1,34 anchos) se debiera solo al ancho
NT=4;NOMT=['estrecho','medio','ancho','muy ancho'];Bd=np.arange(-9,9.01,.06);cd=(Bd[1:]+Bd[:-1])/2
def espacios():
    """un registro por espacio medido: folio, hoja, renglon, variedad, a, b (signos), palabras, dudoso, ancho en anchos de signo, tabla S del enlace aprendida en otras hojas"""
    P=parrafos();E=parejas(P);S,_=tablas_cv(P,E);sp={}
    for q,p in enumerate(P):sp.setdefault(p['page'],(S[q],p['hoja']))
    Q=pickle.load(open('intermedios/alta.pkl','rb'))+pickle.load(open('intermedios/l2/alta.pkl','rb'));o=[]
    for q in Q:
        if q['Dnuc']==q['Dnuc'] and ok(q['ant']) and ok(q['w']):s,h=sp[q['p']];o.append(dict(p=q['p'],h=h,n=(q['p'],q['n']),v=q['lang'],m=q['mano'],a=q['a'],b=q['b'],x=q['ant'],w=q['w'],dud=q['e']==2,y=min(q['Dnuc'],3.),S=s))
    return o
def aditivo(Z,y,claves,ri=.5):
    """residuo de y tras quitar efectos aditivos (con un encogimiento minimo)"""
    n=len(Z);c=[]
    for f in claves:_,i=np.unique([f(q) for q in Z],return_inverse=True);M=np.zeros((n,i.max()+1));M[np.arange(n),i]=1;c.append(M)
    X=np.hstack(c);u=y-y.mean();return u-X@np.linalg.solve(X.T@X+ri*np.eye(X.shape[1]),X.T@u)
FO_,IZ,DE,PA=(lambda q:q['p']),(lambda q:q['a']),(lambda q:q['b']),(lambda q:q['p'][:0]+q['a']+q['b'])
def soltura(Z,y):
    """ancho medio de los OTROS huecos del mismo renglon, descontados folio y pareja exacta de signos: no usa el hueco que se juzga"""
    r=aditivo(Z,y,[FO_,PA],1.);g=defaultdict(list);[g[q['n']].append(i) for i,q in enumerate(Z)];u=np.full(len(Z),np.nan)
    for I in g.values():
        if len(I)>2:s=r[I].sum();u[I]=(s-r[I])/(len(I)-1+17.)      # 17 = (1-icc)/icc, media encogida hacia 0
    return u
def tramo(u,p,k=NT):
    """cuantil de u dentro de cada folio (0..k-1)"""
    o=np.full(len(u),-1);p=np.array(p)
    for f in set(p):i=np.where((p==f)&np.isfinite(u))[0];o[i]=np.minimum(np.argsort(np.argsort(u[i],kind='stable'),kind='stable')*k//max(len(i),1),k-1)
    return o
def hist(Z,t,K,rg,val=None,tope=4000):
    """hoja -> histograma [tramo][d] de intercambios entre dos espacios del mismo folio y tramo. val(q_a, q_b): valor de la pareja; por defecto la tabla del enlace"""
    g=defaultdict(list);[g[q['p'],int(k)].append(i) for i,(q,k) in enumerate(zip(Z,t)) if k>=0];o=defaultdict(lambda:np.zeros((K,len(cd))))
    for (p,k),I in g.items():
        n=len(I)
        if n<4:continue
        a=sorted({Z[i]['a'] for i in I});b=sorted({Z[i]['b'] if val is None else val[1](Z[i]) for i in I});f=(lambda x,y,s=Z[I[0]]['S']:s.get((x,y),0.)) if val is None else val[0];M=np.array([[f(x,y) for y in b] for x in a]);A=np.array([a.index(Z[i]['a']) for i in I]);B=np.array([b.index(Z[i]['b'] if val is None else val[1](Z[i])) for i in I]);i,j=np.triu_indices(n,1);w=2/(n-1)
        if len(i)>tope:c=rg.choice(len(i),tope,replace=False);w*=len(i)/tope;i,j=i[c],j[c]
        d=M[A[i],B[i]]+M[A[j],B[j]]-M[A[i],B[j]]-M[A[j],B[i]];d=d[np.abs(d)>1e-9];o[Z[I[0]]['h'],Z[I[0]]['v']][k]+=np.histogram(np.clip(d,-8.9,8.9),Bd,weights=np.full(len(d),w))[0]
    return dict(o)
def recta(H,z):
    """lambda(z)=l0+beta*z, maxima verosimilitud conjunta sobre los tramos"""
    d=np.tile(cd,len(z));x=np.c_[d,d*np.repeat(z,len(cd))];w=H.ravel();l=np.zeros(2)
    for _ in range(30):
        p=1/(1+np.exp(-np.clip(x@l,-30,30)));g=x.T@(w*(1-p));h=(x*(w*p*(1-p))[:,None]).T@x+1e-6*np.eye(2);e=np.linalg.solve(h,g);l+=np.clip(e,-2,2)
        if np.abs(e).max()<1e-5:break
    return l
def analiza(Z,t,z,rg,nb=300,val=None):
    """fuerza por tramo y recta, con remuestreo de hojas dentro de variedad"""
    K=len(z);H=hist(Z,t,K,rg,val);ks=sorted(H,key=str);M=np.array([H[k] for k in ks]);v=np.array([k[1] for k in ks])
    def f(J):T_=M[J].sum(0);return np.r_[[fuerza(cd,T_[k]) for k in range(K)],recta(T_,z)]
    o=f(np.arange(len(ks)));B=[]
    for _ in range(nb):B.append(f(np.concatenate([rg.choice(np.where(v==x)[0],(v==x).sum()) for x in 'AB' if (v==x).any()])))
    return o,np.array(B)
def medias(u,t,K=NT):return np.array([u[t==k].mean() for k in range(K)])
def tres(Z,rg,nb=300):
    """las tres varas: bruto, limpio (sin folio, letra izquierda ni letra derecha) y soltura del renglon"""
    y=np.array([q['y'] for q in Z]);p=[q['p'] for q in Z];o={}
    for k,u,K in(('bruto',y,NT),('limpio',aditivo(Z,y,[FO_,IZ,DE]),NT),('soltura',soltura(Z,y),3)):
        t=tramo(u,p,K);m=medias(u,t,K);o[k]=(*analiza(Z,t,m-u[t>=0].mean(),rg,nb),m)
    return o
def caida(o,z,i=slice(None)):
    """fuerza prevista por la recta en el tramo muy ancho / en el estrecho"""
    o=np.atleast_2d(o);z=z-z.mean();a=o[:,-2]+o[:,-1]*z[0];b=o[:,-2]+o[:,-1]*z[-1];return b/np.maximum(a,.05)
def regla(R,par=None):
    """veredicto principal (vara limpia, con la bruta de apoyo; par: IC de pendiente_pareja) y causa (soltura)"""
    o,B,z=R['limpio'];r=caida(B,z);lo,hi=np.percentile(r,(2.5,97.5));bb=np.percentile(B[:,-1],97.5);br=R['bruto'][0][-1]
    if bb<0 and hi<1 and caida(o,z)[0]<.8 and br<0 and (par is None or par[1]<0):v='CAIDA CON EL HUECO'
    elif lo>.6:v='SOLO CORTE'
    else:v='NO CONCLUYENTE'
    l,h=np.percentile(R['soltura'][1][:,-1],(2.5,97.5));c='LA DISTANCIA ACTUA' if h<0 else 'LA DISTANCIA NO ACTUA' if l>BET/2 else 'CAUSA SIN DECIDIR'
    return v,c,(caida(o,z)[0],lo,hi),(o[-1],*np.percentile(B[:,-1],(2.5,97.5))),(R['soltura'][0][-1],l,h)
def pendiente_pareja(Z,rg,nb=1000):
    """ancho ~ folio + letra izquierda + letra derecha + c*S. c<0: las parejas preferidas van mas juntas. Remuestrea PAREJAS de signos, no folios"""
    y=np.array([q['y'] for q in Z]);s=np.array([q['S'].get((q['a'],q['b']),0.) for q in Z]);ry=aditivo(Z,y,[FO_,IZ,DE],1e-3);rs=aditivo(Z,s,[FO_,IZ,DE],1e-3);k,i=np.unique([PA(q) for q in Z],return_inverse=True);n=np.bincount(i,ry*rs,len(k));d=np.bincount(i,rs*rs,len(k));J=rg.integers(0,len(k),(nb,len(k)));b=n[J].sum(1)/d[J].sum(1);sin=(n.sum()-n)/(d.sum()-d);j=np.argsort(sin);return n.sum()/d.sum(),np.percentile(b,(2.5,97.5)),(k[j[-1]],sin[j[-1]]),(k[j[0]],sin[j[0]]),ry.var()
# --- controles: qo- tras -y, o- ante horca, espacio dudoso
QO=(lambda x,y:float(x=='y' and y=='qo'),lambda q:'qo' if q['w'][:2]=='qo' else 'no')
def qo(Z,rg,nb=300):
    """log de la razon de ventajas (tras -y / tras otra) x (qo- / no qo-), por tramo de ancho limpio; mismas funciones"""
    y=np.array([q['y'] for q in Z]);p=[q['p'] for q in Z];u=aditivo(Z,y,[FO_,IZ,DE]);t=tramo(u,p,NT);m=medias(u,t);return (*analiza(Z,t,m-u.mean(),rg,nb,QO),m)
def o_horca(Z,rg,nb=1000):
    """de las palabras en o-, % con horca detras, por cuartil de ancho (sin folio ni letra izquierda; la derecha es siempre o)"""
    Y=[q for q in Z if q['b']=='o' and len(q['w'])>1];y=np.array([q['y'] for q in Y]);u=aditivo(Y,y,[FO_,IZ]);t=tramo(u,[q['p'] for q in Y],NT);h=sorted({q['h'] for q in Y});C=np.zeros((len(h),NT,2))
    for q,k in zip(Y,t):C[h.index(q['h']),k]+=(q['w'][1] in Gq,1)
    f=lambda J:(lambda T_:100*T_[:,0]/T_[:,1])(C[J].sum(0));o=f(np.arange(len(h)));B=np.array([f(rg.integers(0,len(h),len(h))) for _ in range(nb)]);return o,B,C.sum(0)[:,1],medias(y,t)
def regla_o(o,B,caida_real):
    d=B[:,-1]-B[:,0];lo,hi=np.percentile(d,(2.5,97.5));r=o[-1]-o[0];return ('DEPENDE DEL HUECO' if hi<0 and r<=caida_real/3 else 'NO DEPENDE DEL HUECO' if lo>caida_real/3 else 'NO CONCLUYENTE'),(r,lo,hi)
def dudoso(Z,rg,nb=300,tope=1.05,eti=lambda q:q['dud']):
    """fuerza en espacios dudosos y en seguros de ancho parecido (los dos por debajo de tope; los seguros, repesados no: se eligen los de ancho mas proximo dentro del folio, dos por dudoso)"""
    D_=[q for q in Z if eti(q) and q['y']<tope];g=defaultdict(list);[g[q['p']].append(q) for q in Z if not eti(q) and q['y']<tope+.15];S=[]
    for q in sorted(D_,key=lambda q:q['y']):
        L=g[q['p']]
        for _ in range(2):
            if L:i=min(range(len(L)),key=lambda i:abs(L[i]['y']-q['y']));S.append(L.pop(i))
    Y=D_+S;t=np.r_[np.zeros(len(D_),int),np.ones(len(S),int)];o,B=analiza(Y,t,np.array([-.5,.5]),rg,nb);return o[:2],B[:,:2],(len(D_),len(S)),(np.mean([q['y'] for q in D_]),np.mean([q['y'] for q in S]))
if __name__=='__main__':
    Z=espacios();s=[q for q in Z if not q['dud']];print(len(Z),'espacios',len(s),'seguros',len({q['h'] for q in Z}),'hojas',len({q['p'] for q in Z}),'folios',len({q['n'] for q in Z}),'renglones',Counter(q['v'] for q in s))
    y=np.array([q['y'] for q in s]);p=[q['p'] for q in s]
    for k,u,K in(('bruto',y,4),('limpio',aditivo(s,y,[FO_,IZ,DE]),4),('soltura',soltura(s,y),3)):t=tramo(u,p,K);print(k,'n',np.bincount(t[t>=0]),'media',medias(u,t,K).round(3),'ancho bruto medio',medias(y,t,K).round(2))
