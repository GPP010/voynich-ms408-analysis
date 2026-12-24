"""Seccion 21, parte 3b: ¿que modelo predice mejor las palabras del Voynich que nunca ha visto? Probabilidad exacta de cada palabra segun cada modelo, por bloque y sitio del renglon."""
from duelo21 import *
import heapq
CO_=re.compile('(.*[ao])(l|r|i*n)$')
class Escape:
    """modelo minimo comun a todos: signos sueltos segun su frecuencia y largo de palabra"""
    def __init__(s,W):
        c=Counter(''.join(W));n=sum(c.values());s.f={k:v/n for k,v in c.items()};l=Counter(map(len,W));m=len(W);s.l={k:(l[k]+.1)/(m+3) for k in range(1,31)}
    def __call__(s,w):
        p=s.l.get(len(w),1e-9)
        for c in w:p*=s.f.get(c,1e-5)
        return p
class Tabla:
    """barajado: cada palabra con la frecuencia que tiene en el bloque"""
    def __init__(s,W):c=Counter(W);n=len(W);s.d={w:k/n for w,k in c.items()}
    def __call__(s,w):return s.d.get(w,0.)
    def mejores(s):return s.d
class UnCambio:
    """liston justo: una palabra del bloque con un signo cambiado, quitado o puesto (un tercio cada cosa, en un lugar al azar, con los signos segun su frecuencia)"""
    def __init__(s,W):
        t=Tabla(W).d;c=Counter(''.join(W));n=sum(c.values());f=[(k,v/n) for k,v in c.items()];s.d=d=defaultdict(float)
        for u,p in t.items():
            m=len(u);q=p/3/m;h=p/3/(m+1)
            for i in range(m+1):
                a,b=u[:i],u[i:]
                for k,x in f:d[a+k+b]+=h*x
                if i<m:
                    e=u[i+1:]
                    if m>1:d[a+e]+=q
                    for k,x in f:d[a+k+e]+=q*x
        s.d=dict(d)
    def __call__(s,w):return s.d.get(w,0.)
    def mejores(s):return s.d
class PPiezas:
    def __init__(s,M,phi):s.M,s.phi=M,phi;s.z=1-M.p('^^',phi)[M.ia['$']];s.c={}
    def __call__(s,w):
        if w in s.c:return s.c[w]
        x='^^'+w+'$';p=1/s.z
        for i in range(2,len(x)):
            j=s.M.ia.get(x[i])
            if j is None:p=0.;break
            p*=s.M.p(x[i-2:i],s.phi)[j]
        s.c[w]=p;return p
    def mejores(s,um=4e-6):
        o={};P=[('^^',1/s.z)]
        while P:
            x,p=P.pop();v=s.M.p(x[-2:],s.phi)*p
            for j in np.where(v>um)[0]:
                a=s.M.A[j]
                if a=='$':
                    if len(x)>2:o[x[2:]]=float(v[j])
                elif len(x)<20:P.append((x+a,float(v[j])))
        return o
class PNaibbe:
    def __init__(s,W,tx,v,n):
        Tb,_=cambia_tablas(W,tx,BAR[v],n);z=nrm(tx)[:20000];f=Counter(z);g=Counter(zip(z,z[1:]));m=len(z);pw=dict(zip(TAB,np.array(BAR[v])/sum(BAR[v])));d=defaultdict(float)
        for (t,a),x in Tb['U'].items():d[CP[x]]+=17/36*pw[t]*f[a]/m
        for (a,b),k in g.items():
            L=[(BIEN.get((Tb['P'].get((t,a)),Tb['S'].get((u,b)))),pw[t]*pw[u]) for t in TAB for u in TAB];q=sum(y for x,y in L if x)
            for x,y in L:
                if x:d[x]+=19/36*k/(m-1)*y/q
        for fn,ob in((lambda w:'ed' in w,np.mean(['ed' in w for w in W])),(lambda w:w[-1]=='m',np.mean([w[-1]=='m' for w in W]))):s.pesa(d,fn,ob)
        z=sum(d.values());s.d={w:p/z for w,p in d.items()}
    @staticmethod
    def pesa(d,fn,ob):
        n=sum(p for w,p in d.items() if fn(w))/sum(d.values())
        if 0<n<1:
            for w in d:d[w]*=ob/n if fn(w) else (1-ob)/(1-n)
    def __call__(s,w):return s.d.get(w,0.)
    def mejores(s):return s.d
def con_reglas(P,RI,ta,cl,naibbe=False):
    """probabilidad al comienzo, en el interior y al cierre. RI: regla izquierda ampliada; ta: tasas de -m y -l(d)y al cierre; cl: masa de las palabras que pueden tomar -m"""
    def ini(w):
        c=w[0]
        if c in HU:return P(w)*(1-RI[c][0])
        if OG.match(w):return P(w)*(1-RI['y'])
        p=P(w)
        if DH.match(w):q=RI[w[1]];p+=P(w[1:])*q[0]*q[1][SG.index(c)]
        elif YG.match(w):p+=P('o'+w[1:])*RI['y']
        return p
    pm,pl=(min(1,x/max(cl,1e-6)) for x in ta)
    def fin(w):
        m=CO_.match(w)
        if m:return P(w)*max(0,1-pm-pl)
        p=P(w)
        for s,x in(('m',pm),('ly',pl)):
            if x and w.endswith(s) and len(w)>len(s) and w[:-len(s)][-1] in 'ao':r=w[:-len(s)];p+=x*sum(P(r+t) for t in('l','r','n','in','iin','iiin'))
        return p
    if naibbe:
        g=dict(P.d);[PNaibbe.pesa(g,f,min(.9,o)) for f,o in((lambda w:w[-1]=='m',np.mean([0])+sum(p for w,p in P.d.items() if w[-1]=='m')+ta[0]),(lambda w:bool(LYx.search(w)),sum(p for w,p in P.d.items() if LYx.search(w))+ta[1]))];z=sum(g.values());fin=lambda w:g.get(w,0.)/z
    return dict(ini=ini,med=P,fin=fin)
def sitio(l,j):return 'ini' if j==0 and not l['ini'] else 'fin' if j==len(l['ws'])-1 and len(l['ws'])>=3 else 'med'
MOD=['Pt','P20','P0','Vm','V1','Nt','N20','N0'];NMO={'Pt':'Piezas, todos los pares','P20':'Piezas parca','P0':'Piezas sin pesos','Vm':'Barajado + reglas','V1':'Barajado, un signo cambiado','Nt':'Naibbe, todas las tablas','N20':'Naibbe, 20 cambios','N0':'Naibbe publicada'}
def prepara(v,k):
    """modelos de una variedad y una parte, aprendidos sin los pliegos de prueba"""
    tr,te=lados(v,k);ot=lados('B' if v=='A' else 'A',k)[0];b=bloquea(tr);todo=[w for l in tr+ot for w in l['ws'] if ok(w)];V=set(todo);M=Comp(interior(tr)+interior(ot));RI={x:regla_amp(b[x]) for x in b};O={}
    for x in b:
        W=interior(b[x]);ta=tasas_cierre(b[x]);cl=np.mean([bool(CO_.match(w)) for w in W]);s=Counter(l['sec'] for l in b[x]).most_common(1)[0][0];tx=letras('ita',v,s,0)
        for m in MOD:
            P=PPiezas(M,None if m=='P0' else pesos_n(M,W,None if m=='Pt' else 20)) if m[0]=='P' else Tabla(W) if m=='Vm' else UnCambio(W) if m=='V1' else PNaibbe(W,tx,v,{'Nt':None,'N20':20,'N0':0}[m]);O[m,x]=(P,con_reglas(P,RI[x],ta,cl,m[0]=='N'))
    return dict(tr=tr,te=te,V=V,O=O,E=Escape(todo),todas=Tabla(todo),b=list(b))
def evalua(a):
    """por palabra de prueba: (hoja, bloque, sitio, palabra, nueva, [prob. por modelo], [prob. entre las nuevas], escape, escape entre nuevas, prob. en el total); y las 1000 palabras nuevas que cada modelo da por mas probables"""
    v,k=a;D_=prepara(v,k);O,V=D_['O'],D_['V'];mas={(m,x,s):sum(f(w) for w in V) for (m,x),(P,R_) in O.items() for s,f in R_.items()};em=sum(map(D_['E'],V));out=[];peso=Counter()
    for l in D_['te']:
        x=blk(l)
        for j,w in enumerate(l['ws']):
            if not ok(w):continue
            s=sitio(l,j);peso[x,s]+=1;p=[O[m,x][1][s](w) for m in MOD];nu=w not in V;out.append((v,l['fold'],x,s,w,nu,p,[q/max(1-mas[m,x,s],1e-9) for q,m in zip(p,MOD)] if nu else None,D_['E'](w),D_['E'](w)/(1-em),D_['todas'](w)))
    N=sum(peso.values());top={}
    for m in MOD:
        C=set()
        for x in D_['b']:
            K=O[m,x][0].mejores();K=[w for w in sorted(K,key=K.get,reverse=True) if w][:20000];C.update(K)
            C.update(y+w for w in K[:3000] if w[0] in HU for y in SG);C.update('y'+w[1:] for w in K[:3000] if OG.match(w));C.update(q[1]+t for w in K[:3000] for q in [CO_.match(w)] if q for t in('m','ly'))
        C-=V;S={w:0. for w in C}
        for (x,s),n in peso.items():
            f=O[m,x][1][s]
            for w in C:S[w]+=n/N*f(w)
        t=sorted((w for w in S if S[w]>0),key=S.get,reverse=True)[:1000];top[m]=t
    return a,out,top,{m:float(np.average([1-mas[m,x,s] for (x,s) in peso],weights=list(peso.values()))) for m in MOD}
def em(P,it=200):
    """pesos de mezcla de maxima verosimilitud; P: casos x componentes"""
    w=np.full(P.shape[1],1/P.shape[1])
    for _ in range(it):q=P*w;q/=q.sum(1)[:,None]+1e-300;w=q.mean(0)
    return w
