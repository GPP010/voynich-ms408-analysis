"""Seccion 20, parte 2: los dos modelos con regla de margen izquierdo y derecho. Todo se aprende en los pliegos de ajuste; el texto se genera en los moldes de los de prueba."""
from duelo19 import *
from modelos13 import _P,_S
AL='abcdefghijklmnopqrstuvwxyz';SG='dyst';HU='CSa';DH=re.compile('[dyst][CSa]')
def regla_izq(L):
    """[pi por clase, reparto de signos por clase]: que parte de las palabras en ch-, sh-, a- toma signo al empezar renglon (sin primeras de parrafo), y cual. 12 numeros"""
    f=[l['ws'][0] for l in L if not l['ini'] and ok(l['ws'][0])];i=[w for l in L for w in l['ws'][1:-1] if ok(w)];nf,ni=max(len(f),1),max(len(i),1);F=Counter(w[:2] if DH.match(w) else w[0] for w in f);I=Counter(w[:2] if DH.match(w) else w[0] for w in i);o={}
    for c in HU:q=np.array([max(0.,F[x+c]/nf-I[x+c]/ni) for x in SG])+1e-6;o[c]=(min(1.,max(0.,1-F[c]/nf/max(I[c]/ni,1e-9))),q/q.sum())
    return o
def pon_izq(w,R,r):
    if w[0] in HU:
        p,q=R[w[0]]
        if r.random()<p:return r.choices(SG,q)[0]+w
    return w
# --- piezas
def pesos_n(M,W,n=None):
    """los n pesos de pareja que mas falta hacen en el bloque (desviacion entre casos vistos y esperados con la base); n=None: todos"""
    phi=M.pesos(W)
    if n is None:return phi
    ob=Counter();es=Counter()
    for w in W:
        x='^^'+w+'$'
        for i in range(2,len(x)):
            ob[x[i-1],x[i]]+=1;p=M.p(x[i-2:i])
            for a,b in phi:
                if a==x[i-1]:es[a,b]+=p[M.ia[b]]
    d=lambda k:2*(ob[k]*math.log((ob[k]+1e-9)/(es[k]+1e-9))-(ob[k]-es[k]));K=sorted(phi,key=d,reverse=True)[:n];f={k:1. for k in K}
    H=defaultdict(Counter)
    for w in W:
        x='^^'+w+'$'
        for i in range(2,len(x)):H[x[i-1]][x[i-2:i]]+=1
    for a in {k[0] for k in K}:
        c=list(H[a]);m=np.array([H[a][q] for q in c],float);P=np.array([M.p(q) for q in c]);g=np.ones(len(M.A));J=[M.ia[b] for x,b in K if x==a]
        for _ in range(60):
            Q=P*g;Q/=Q.sum(1)[:,None];e=(m[:,None]*Q).sum(0)
            for j in J:g[j]*=(ob[a,M.A[j]]+.3)/(e[j]+.3)
        for j in J:f[a,M.A[j]]=float(g[j])
    return f
def piezas20(tr,mo,r,npar=None,pu=1.,izq='com',k=4):
    """npar: pesos de pareja por bloque (None = todos, 0 = ninguno). pu: con que frecuencia se evita una union rara (un numero por variedad). izq: regla de margen comun ('com', 12 numeros) o por bloque ('blo')"""
    M=Comp(tr['T']);o=[None]*len(mo);RC=regla_izq([l for b in tr['b'].values() for l in b]+tr['otra'])
    for b in tr['b']:
        ix=[i for i,l in enumerate(mo) if l['blo']==b];W=interior(tr['b'][b]);phi=pesos_n(M,W,npar) if npar!=0 else None;uno=lambda:M.saca(r,phi);T=pmi([uno() for _ in range(6000)]);RI=RC if izq=='com' else regla_izq(tr['b'][b]) if izq else None
        for i in ix:
            l=mo[i];x=[];pv=None
            for j in range(l['n']):
                ev=pv is not None and r.random()<pu
                for q in range(1+k):
                    w=uno()
                    if not ev or not rara(T,pv,w[0]):break
                if j==0 and RI and not l['ini']:w=pon_izq(w,RI,r)
                x.append(w);pv=w[-1]
            o[i]=x
    return o
def barajado20(b,mo,r,pu=1.,RI=None,k=4):
    ws=interior(b);T=pmi(ws);o=[]
    for l in mo:
        x=[];pv=None
        for j in range(l['n']):
            ev=pv is not None and r.random()<pu
            for q in range(1+k):
                w=r.choice(ws)
                if not ev or not rara(T,pv,w[0]):break
            if j==0 and RI and not l['ini']:w=pon_izq(w,RI,r)
            x.append(w);pv=w[-1]
        o.append(x)
    return o
# --- Naibbe con tablas cambiadas en parte por bloque
P0={k:v for k,v in _P.items() if v is not None};S0={k:v for k,v in _S.items() if v is not None};U0={(t,a):COD[f'unigram_{t}_{a}'] for t in TAB for a in AL if COD.get(f'unigram_{t}_{a}')}
CP={v:compact(v) for D_ in(P0,S0,U0) for v in D_.values()};BIEN={(a,b):compact(a+b) for a in P0.values() for b in S0.values() if a+b not in UNI and CAT[a+b]==1}
def escribibles(W,it=30):
    """cuantas veces usa el bloque cada cadena de las tablas publicadas (EM sobre las palabras que Naibbe puede escribir)"""
    C=Counter(W);A=defaultdict(list)
    for s in set(U0.values()):A[CP[s]].append((s,))
    for q,w in BIEN.items():
        if w in C:A[w].append(q)
    D_=[(n,A[w]) for w,n in C.items() if w in A];p=Counter()
    for v in P0.values():p['P',v]=1/len(P0)
    for v in S0.values():p['S',v]=1/len(S0)
    for v in U0.values():p['U',v]=1/len(U0)
    for _ in range(it):
        z=Counter()
        for n,L in D_:
            q=[17/36*p['U',x[0]] if len(x)==1 else 19/36*p['P',x[0]]*p['S',x[1]] for x in L];s=sum(q) or 1
            for x,y in zip(L,q):
                if len(x)==1:z['U',x[0]]+=n*y/s
                else:z['P',x[0]]+=n*y/s;z['S',x[1]]+=n*y/s
        t={k:sum(v for (a,_),v in z.items() if a==k) or 1 for k in 'PSU'};p=Counter({k:v/t[k[0]] for k,v in z.items()})
    return p,sum(n for n,_ in D_)/len(W)
def cambia_tablas(W,txt,pesos,n):
    """n intercambios de cadenas entre dos casillas de la misma tabla de prefijos, sufijos o letras sueltas, los que mas acercan el uso esperado al del bloque. Las cadenas son las publicadas: solo cambia que letra representan. n=None: hasta que no mejore"""
    T=dict(P=dict(P0),S=dict(S0),U=dict(U0))
    if n==0:return T,0
    z=nrm(txt)[:20000];f=Counter(z);m=sum(f.values());pw=dict(zip(TAB,np.array(pesos)/sum(pesos)));t,_=escribibles(W);G={}
    for k in 'PSU':
        ce=[c for c in T[k] if not(k=='U' and T[k][c]=='dar')];q=np.log(np.array([pw[a]*(f[b]+.5)/m for a,b in ce]));x=np.array([t[k,T[k][c]] for c in ce])*(17/36 if k=='U' else 19/36);G[k]=[ce,q,x]
    h=0
    while n is None or h<n:
        best=(1e-6,)
        for k,(ce,q,x) in G.items():g=(x[:,None]-x[None])*(q[None]-q[:,None]);i,j=np.unravel_index(g.argmax(),g.shape);best=max(best,(float(g[i,j]),k,int(i),int(j)))
        if len(best)==1:break
        _,k,i,j=best;ce,_,x=G[k];a,b=ce[i],ce[j];T[k][a],T[k][b]=T[k][b],T[k][a];x[i],x[j]=x[j],x[i];h+=1
    return T,h
def naibbe20(ms,txt,r,pesos,Tb,Tu,pu=1.,arr=0,ta=None,ed=None,mi=None,RI=None,phi=None,k=4,pasos=8):
    """como naibbe19, con tablas propias del bloque (Tb), regla de margen izquierdo como signo nulo y, ademas, homofonos que evitan -m en el interior. El mensaje no cambia.
    Margen izquierdo: si la palabra empieza por ch-, sh-, a- se le antepone d-, y-, s-, t- con la probabilidad de la regla; y al comienzo de renglon se evita todo homofono que ya empiece asi, para que el lector pueda quitar siempre el signo"""
    txt=nrm(txt);carta=baraja(pesos,r);i=0;o=[];P,S,U=Tb['P'],Tb['S'],Tb['U'];w2={}
    def dos(a,b,t=None):
        for _ in range(200):
            w=BIEN.get((P[t or carta(),a],S[carta(),b]))
            if w:return w
            t=None
        for x in TAB:
            for y in TAB:
                if (P[x,a],S[y,b]) in BIEN:return BIEN[P[x,a],S[y,b]]
    def H(a,b,q):
        if (a,b,q) not in w2:rx=re.compile('m$' if q=='m' else 'ld?y$');w2[a,b,q]=([w for w in(CP[U[t,a]] for t in TAB) if rx.search(w)],[w for t in TAB for u in TAB for w in [BIEN.get((P[t,a],S[u,b]))] if w and rx.search(w)])
        return w2[a,b,q]
    z=[txt[j:j+2] for j in range(0,min(4000,len(txt)-2))];disp={q:max(1e-9,np.mean([bool(sum(map(len,H(s[0],s[1],q)))) for s in z])) for q in('m','ly')} if ta else {};N=[dos(s[0],s[1]) if r.random()>17/36 else CP[U[carta(),s[0]]] for s in z[:3000]];cond=[]
    for ob,f in((ed,lambda w:'ed' in w),(mi,lambda w:w[-1]=='m')):
        if ob is not None:n=min(.98,max(.002,np.mean([f(w) for w in N])));ob=max(ob,.001);cond.append((f,min(1,ob*(1-n)/(n*(1-ob))),min(1,n*(1-ob)/(ob*(1-n)))))
    for l in ms:
        ws=[];pv=None
        for j in range(l['n']):
            if i>=len(txt)-2:i=0
            a,b=txt[i],txt[i+1];uno=r.random()<17/36;w=None;izq=RI and j==0 and not l['ini']
            if ta and j==l['n']-1 and l['n']>=3:
                p1=min(1,ta[0]/disp['m']);u=r.random();q='m' if u<p1 else 'ly' if r.random()<ta[1]/disp['ly']/max(1e-9,1-p1) else None
                if q:
                    A,B=H(a,b,q)
                    if A or B:
                        if not B or (A and uno):w=r.choice(A);uno=True
                        else:w=r.choice(B);uno=False
            if w is None:
                ev=pv is not None and r.random()<pu
                for q in range(25 if izq else 1+k):
                    for h in range(pasos if cond or phi else 1):
                        t='alpha' if j==0 and arr and q==0 and h==0 else None;w=CP[U[t or carta(),a]] if uno else dos(a,b,t)
                        if any(r.random()>(x if f(w) else y) for f,x,y in cond):continue
                        if phi:
                            x='^'+w+'$';g=np.mean([math.log(phi.get(y,1.)) for y in zip(x,x[1:])])
                            if r.random()>min(1,math.exp(3*g)):continue
                        break
                    if izq:
                        if not DH.match(w):break
                    elif not ev or not rara(Tu,pv,w[0]):break
                if izq and DH.match(w):
                    A=[y for y in([CP[U[t,a]] for t in TAB] if uno else [BIEN.get((P[t,a],S[u,b])) for t in TAB for u in TAB]) if y and not DH.match(y)];w=r.choice(A) if A else w
                if izq:w=pon_izq(w,RI,r)
            i+=1 if uno else 2;ws.append(w);pv=w[-1]
        o.append(ws)
    return o
def haz20(m,lg,v,k_,seed,donde='prueba',capa=1,**p):
    """m: 'P' piezas, 'V' barajado por bloque, 'N' Naibbe. Devuelve el texto y los renglones de ajuste"""
    tr,te=lados(v,k_);ot=lados('B' if v=='A' else 'A',k_)[0];L=te if donde=='prueba' else tr;r=random.Random(f'20{m}{lg}{v}{k_}{seed}{donde}');mo=[{**l,'blo':blk(a)} for l,a in zip(molde_(L),L)];b=bloquea(tr);ta={x:tasas_cierre(b[x]) for x in b};p=dict(p);izq=p.pop('izq',None);RC=regla_izq(tr+ot);regla=lambda x:RC if izq=='com' else regla_izq(b[x]) if izq=='blo' else None
    if m=='P':z=piezas20(dict(T=interior(tr)+interior(ot),b=b,otra=ot),mo,r,izq=izq,**p)
    else:
        z=[None]*len(mo);n_=p.pop('n',0);pb=p.pop('pb',0)
        for s in SEC[v]:
            if m=='N':tx=letras(lg,v,s,seed);n=len(tx)*k_//3;tx=tx[n:]+tx[:n];Tu=pmi(naibbe_orig(tx[:9000],random.Random(1),v));d=0
            for x in b:
                ix=[i for i,l in enumerate(mo) if l['sec']==s and l['blo']==x]
                if not ix:continue
                ms=[mo[i] for i in ix]
                if m=='V':y=barajado20(b[x],ms,r,RI=regla(x),**p)
                else:
                    W=interior(b[x]);Tb,_=cambia_tablas(W,tx,BAR[v],n_);phi=None
                    if pb:N0=[w for l in naibbe20([dict(n=8,ini=1)]*600,tx,random.Random(2),BAR[v],Tb,Tu) for w in l];C=Comp(N0+W);a1,a0=C.pesos(W),C.pesos(N0);phi={q:a1.get(q,1.)/a0.get(q,1.) for q in set(a1)|set(a0)}
                    y=naibbe20(ms,tx[d:]+tx[:d],r,BAR[v],Tb,Tu,ta=ta[x],ed=np.mean(['ed' in w for w in W]),mi=np.mean([w[-1]=='m' for w in W]),RI=regla(x),phi=phi,**p);d+=len(tx)//3
                for i,q in zip(ix,y):z[i]=q
    o=[dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=list(x),du=[False]*len(x)) for l,x in zip(mo,z)]
    if capa and m in 'PV':
        for x in b:cierra([a for a,l in zip(o,mo) if l['blo']==x],ta[x],r,1)
    return o,tr
def cruzado20(m,lg,seed,par):
    """par: {(variedad, parte): parametros}"""
    return [sum((haz20(m,lg,v,k,seed,**par[v,k])[0] for k in range(3)),[]) for v in 'AB']
def margen_izq(L):
    """por bloque: % de comienzos de renglon con signo, y sin signo, menos el interior"""
    g=defaultdict(list);[g[blk(l)].append(l) for l in L];o={}
    for b,X_ in g.items():f=[l['ws'][0] for l in X_ if not l['ini'] and ok(l['ws'][0])];i=[w for l in X_ for w in l['ws'][1:-1] if ok(w)];t=lambda q,S:100*np.mean([bool(q(w)) for w in S]);o[b]=(t(DH.match,f)-t(DH.match,i),t(lambda w:w[0] in HU,f)-t(lambda w:w[0] in HU,i))
    return o
def medir20(L2,seed):M=medir19(L2,seed);M['_mi']=margen_izq(L2[0]+L2[1]);return M
def lee(ws,ini,Tb,U1=None):
    """lectores de un bloque: cadena -> letras; quita el signo del margen al comienzo de renglon"""
    if U1 is None:
        U1=defaultdict(set)
        for (t,a),s in Tb['U'].items():U1[CP[s]].add(a)
        iP={s:a for (t,a),s in Tb['P'].items()};iS={s:a for (t,a),s in Tb['S'].items()}
        for (p,s),w in BIEN.items():U1[w].add(iP[p]+iS[s])
    return [U1.get(w[1:] if j==0 and not ini and DH.match(w) else w,set()) for j,w in enumerate(ws)],U1
