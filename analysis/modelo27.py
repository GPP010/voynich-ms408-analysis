"""Seccion 27: los dos supervivientes con la misma fabrica de palabras, las mismas costumbres de pagina, la misma memoria de renglon y los mismos mandos.
S1 (sin mensaje): cada palabra se saca de la bolsa del bloque.
S2 (con mensaje): la bolsa se reparte en una clave: cada palabra pertenece a un solo grupo de 1 o 2 letras (17/36 de una letra, como la Naibbe de Greshko 2025). El texto claro dicta el grupo; el escriba elige entre sus homofonos con los mismos pesos que S1.
Memoria (los dos): dentro del renglon, a 1 o 2 palabras, repetir la misma palabra o cambiarle un signo. En S2 esas palabras son nulas y la regla permite quitarlas al leer."""
from textos25 import *
from bisect import bisect_right
BLK={'A':['E','L'],'B':['H2','B2','S3']};TODOS=[('A','E'),('A','L'),('B','H2'),('B','B2'),('B','S3')]
def _mitades():
    """dos mitades de hojas dentro de cada bloque: entre 2000 repartos, el de palabras mejor igualadas (solo mira tamaños)"""
    T={(v,b):Counter() for v,b in TODOS};[T[v,blk(l)].update({l['fold']:len(l['ws'])}) for v in 'AB' for l in corpus(v)];best=None
    for s in range(2000):
        r=random.Random(270000+s);H={};z=[]
        for k,c in T.items():
            f=sorted(c);r.shuffle(f);n=len(f)//2 if s%2 else -(-len(f)//2)
            for i,x in enumerate(f):H[k+(x,)]=int(i>=n)
            z.append(abs(sum(c[x] for x in f[:n])/sum(c.values())-.5))
        if best is None or max(z)<best[0]:best=(max(z),s,H)
    return best
DES,SEM,MIT=_mitades()
def mitad(v,h):return [l for l in corpus(v) if MIT[v,blk(l),l['fold']]==h]
def moldeh(v,h):return [{**{k:l[k] for k in('page','fold','sec','ini','mi','md')},'n':len(l['ws']),'mal':[not ok(w) for w in l['ws']]} for l in mitad(v,h)]
MANDOS=['pagina','repite','varia','pegada']       # lambda de costumbres, P(repetir), P(variar un signo), P(la fuente es la palabra anterior y no la de dos atras)
KS=15.
class Bolsa:
    """todo lo que se aprende de la mitad h en un bloque; igual para S1 y S2"""
    def __init__(s,v,b,h,seed,nb=NB):
        tr=mitad(v,h);ot=mitad('B' if v=='A' else 'A',h);L=[l for l in tr if blk(l)==b];W=LIM(L);r=random.Random(f'27{v}{b}{h}{seed}');M=Comp(LIM(tr)+LIM(ot));phi=pesos_n(M,W,None);B=[M.saca(r,phi) for _ in range(nb)];B=filtra(B,evitadas(B,W),r);c=Counter(B);mm=Counter(sobrescribe(w,'m',1) for w in B if re.search('([ao])(l|r|i*n)$',w))
        s.W=sorted(set(c)|set(mm));s.ix={w:i for i,w in enumerate(s.W)};n=len(s.W);s.f=np.array([c[w] for w in s.W],float);s.ff=s.f+np.array([mm[w] for w in s.W],float);s.f/=s.f.sum();s.ff/=s.ff.sum()
        s.pri=np.array([ord(w[0]) for w in s.W]);s.ult=[w[-1] for w in s.W];CI=[fina(w) for w in s.W];CF=[cfin(w) for w in s.W]
        def clase(S,f,C,base):
            """peso de cada palabra en un margen: frecuencia de su clase alli / en la bolsa"""
            x=Counter(f(w) for w in S(L));t=Counter(f(w) for w in S(tr));N=sum(t.values()) or 1;m=Counter()
            for q,y in zip(C,base):m[q]+=y
            z={q:(x[q]+KS*t[q]/N)/m[q] for q in m if m[q]>0};return np.array([z.get(q,0.) for q in C])*base
        s.med=s.f;s.ini={z:clase(S_INI[z],fina,CI,s.f) for z in(True,False)};s.ab=clase(S_AB,fina,CI,s.f);s.fin={z:clase(S_FIN[z],cfin,CF,s.ff) for z in(True,False)}
        S=tabla24(tr);s.enl={}
        for a in set(s.ult):
            z=np.ones(128)
            for (p,q),x in S.items():
                if p==a:z[ord(q)]=math.exp(x)
            s.enl[a]=z[s.pri]
        # costumbres de cada pagina de ajuste, como en la seccion 25: pesos de parejas de signos sobre la cadena del bloque
        Mb=Comp(W);tid={};fil=[];col=[]
        for i,w in enumerate(s.W):
            x='^^'+w+'$'
            for k in range(2,len(x)):fil.append(i);col.append(tid.setdefault((x[k-2:k],x[k]),len(tid)))
        fil=np.array(fil);col=np.array(col);ctx=defaultdict(list);[ctx[c_].append((a,j)) for (c_,a),j in tid.items()];P=defaultdict(list);[P[l['fold'],l['page']].extend(w for w in l['ws'] if ok(w)) for l in L];s.est={}
        for (fo,pg),ws in P.items():
            if len(ws)<20:continue
            ph=Mb.pesos(ws);val=np.zeros(len(tid))
            for c_,K in ctx.items():
                p=Mb.p(c_);g=np.array([ph.get((c_[1],a),1.) for a in Mb.A]);no=math.log((p*g).sum())
                for a,j in K:val[j]=math.log(ph.get((c_[1],a),1.))-no
            s.est.setdefault(fo,{})[pg]=np.bincount(fil,weights=val[col],minlength=n)
        s.ve=defaultdict(list)
        for a,q in vecinas(s.W):s.ve[a].append(q);s.ve[q].append(a)
        s.ve={k:np.array(x) for k,x in s.ve.items()}
_bl={}
def bolsa27(h,seed):
    if (h,seed) not in _bl:
        if len(_bl)>7:_bl.clear()
        _bl[h,seed]={x:Bolsa(*x,h,seed) for x in TODOS}
    return _bl[h,seed]
_tx={}
def claro27(lg):
    if lg not in _tx:_tx[lg]=[nrm(''.join(obra(b))) for b in(LIB if lg=='celso' else ['cocina'])]
    return _tx[lg]
_cl={}
def clave(h,seed,lg):
    """reparto de todas las palabras entre los grupos de letras: de la mas usada a la menos, cada una al grupo que mas la necesita en las cinco secciones a la vez. No usa ningun dato del Voynich que no use S1"""
    if (h,seed,lg) in _cl:return _cl[h,seed,lg]
    BB=bolsa27(h,seed);t=''.join(claro27(lg));f=Counter(t);g=Counter(zip(t,t[1:]));n=len(t);gr=[a for a in sorted(f)]+[a+b for a,b in sorted(g) if g[a,b]>=n/20000];q=np.array([17/36*f[x]/n if len(x)==1 else 19/36*g[x[0],x[1]]/n for x in gr]);q/=q.sum();r=np.random.default_rng(int(seed)*7+h);F=defaultdict(lambda:np.zeros(5))
    for k,x in enumerate(TODOS):
        for w,a,b in zip(BB[x].W,BB[x].f,BB[x].ff):F[w][k]+=.85*a+.15*b
    m=np.zeros((len(gr),5));K={};qq=q[:,None]
    for w in sorted(F,key=lambda w:-F[w].max()*(1+.2*r.random())):
        d=(m-qq)@F[w]/F[w].sum();j=int(np.argmin(d));K[w]=j;m[j]+=F[w]
    if len(_cl)>15:_cl.clear()
    mi={x:defaultdict(list) for x in TODOS}
    for x in TODOS:
        for i,w in enumerate(BB[x].W):mi[x][gr[K[w]]].append(i)
        mi[x]={k:np.array(z) for k,z in mi[x].items()}
    _cl[h,seed,lg]=(gr,K,mi,m,q);return _cl[h,seed,lg]
def genera27(m,v,h,sem,mandos,donde='prueba',bolsa=None,lg=None,info=None,desord=0):
    """m: 'S1' o 'S2'. Aprende de la mitad h y escribe en el molde de la otra ('prueba') o, para ajustar los mandos, en el de la misma ('ajuste')"""
    la,pr,pv,be=mandos;bs=sem if bolsa is None else bolsa;BB=bolsa27(h,bs);r=random.Random(f'g{m}{v}{h}{sem}{donde}');mo=moldeh(v,1-h if donde=='prueba' else h);out=[]
    if m=='S2':gr,K,mi,_,_=clave(h,bs,lg);tx={}
    don={};pag={};nul=men=per=0
    for l in mo:
        x=(v,blk(l));B=BB[x]
        if l['page'] not in pag:
            if l['fold'] not in don:C=[f for f in sorted(B.est) if f!=l['fold']] or sorted(B.est);don[l['fold']]=r.choice(C)
            e=B.est[don[l['fold']]];s=e[r.choice(sorted(e))]*la;e=np.exp(np.minimum(s-s.max(),0)) if 0 else np.exp(np.clip(s,-30,12))
            pag.clear();pag[l['page']]={'med':B.med*e,'ab':B.ab*e,('i',True):B.ini[True]*e,('i',False):B.ini[False]*e,('f',True):B.fin[True]*e,('f',False):B.fin[False]*e}
        E=pag[l['page']];n=l['n'];ws=[]
        if m=='S2' and x not in tx:t=r.choice(claro27(lg));d=r.randrange(len(t));tx[x]=[t[d:]+t[:d],0]
        for j in range(n):
            u=E['ab' if l['ini'] else ('i',l['mi'])] if j==0 else E['f',l['md']] if j==n-1 else E['med']
            if j:u=u*B.enl[B.ult[ws[-1]]]
            w=None
            if j and r.random()<pr+pv:
                a=ws[-1] if j==1 or r.random()<be else ws[-2]
                if r.random()*(pr+pv)<pr:w=a if u[a]>0 else None
                else:
                    c=B.ve.get(a)
                    if c is not None:
                        z=u[c].cumsum()
                        if z[-1]>0:w=int(c[bisect_right(z,r.random()*z[-1])]) if len(c)>1 else int(c[0])
                if w is not None:nul+=1
            if w is None:
                if m=='S1':z=u.cumsum();w=min(int(np.searchsorted(z,r.random()*z[-1],'right')),len(u)-1)
                else:
                    T,i=tx[x];uno=r.random()<17/36;veto=set()
                    for a in ws[-2:]:veto.add(a);veto.update(B.ve.get(a,()))
                    for k in((1,2) if uno else (2,1)):
                        c=mi[x].get(T[i:i+k])
                        if c is None:continue
                        z=u[c]
                        if veto:z=np.where([y in veto for y in c.tolist()],0,z)
                        z=z.cumsum()
                        if z[-1]>0:w=int(c[min(int(np.searchsorted(z,r.random()*z[-1],'right')),len(c)-1)]);break
                    if w is None:   # ninguna palabra permitida en este sitio: vale cualquier homofono de la bolsa
                        for k in((1,2) if uno else (2,1)):
                            c=mi[x].get(T[i:i+k]);c=[] if c is None else [y for y in c.tolist() if y not in veto and B.ff[y]>0]
                            if c:w=r.choices(c,B.ff[c])[0];break
                        else:k=0
                    if k:
                        tx[x][1]=(i+k)%(len(T)-3);men+=k
                        if info is not None:info.setdefault('men',[]).append((x,T[i:i+k]))
                    else:
                        # sin homofono libre: se repite la palabra anterior como nula; si abre renglon, la letra se pierde (letras rarisimas sin palabra en la seccion)
                        if j:w=ws[-1];nul+=1
                        else:w=int(np.argmax(u));tx[x][1]=(i+1)%(len(T)-3);per+=1
            ws.append(w)
        if desord:r.shuffle(ws)
        out.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],mi=l['mi'],md=l['md'],ws=['?' if q else B.W[w] for w,q in zip(ws,l['mal'])],du=[False]*n))
        if info is not None:info.setdefault('ws',[]).append([B.W[w] for w in ws])
    if info is not None:info.update(nulas=nul,letras=men,perdidas=per,total=sum(l['n'] for l in mo))
    return out
def a_un_signo(a,b):
    if min(len(a),len(b))<4 or a==b:return False
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b):a,b=b,a
    return len(b)-len(a)==1 and any(b[:i]+b[i+1:]==a for i in range(len(b)))
def lee27(R,gr,K):
    """descifra S2 con la clave: quita las nulas (iguales o a un signo de alguna de las dos anteriores del renglon) y lee el grupo de cada palabra"""
    return [gr[K[w]] for ws in R for j,w in enumerate(ws) if not any(w==a or a_un_signo(w,a) for a in ws[max(0,j-2):j])]
