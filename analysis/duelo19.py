"""Seccion 19, parte 2: duelo con las reglas nuevas. Parametros solo de los pliegos de ajuste; texto generado en los moldes de los pliegos de prueba."""
from duelo14 import *
from piezas14 import CON,mide_exceso
BLO=['E','L','H2','B2','S3'];LYx=re.compile('ld?y$')
from textos import D
from modelos13 import _P,_S
def _cuad():
    o={}
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',l)
        if m:q=re.search(r'\$Q=(\w)',m[2]);o[m[1]]=q[1] if q else '?'
    return o
CUAD=_cuad()
def blk(l): return ('L' if l['sec']=='P1' or CUAD.get(l['page'].split('_')[0],'?') in 'OPQRS' else 'E') if l['sec'] in('H1','P1') else l['sec']
interior=lambda L:[w for l in L for w in l['ws'][:-1] if ok(w)]
# --- modelo de piezas: signo a signo (orden 2), base comun A+B, con pesos de pares por bloque
class Comp:
    def __init__(s,W,k=4.):
        s.A=sorted(set(''.join(W))|{'$'});s.ia={a:i for i,a in enumerate(s.A)};n=len(s.A);s.c2=defaultdict(lambda:np.zeros(n));s.c1=defaultdict(lambda:np.zeros(n));s.k=k
        for w in W:
            x='^^'+w+'$'
            for i in range(2,len(x)):s.c2[x[i-2:i]][s.ia[x[i]]]+=1;s.c1[x[i-1]][s.ia[x[i]]]+=1
        s.u=sum(s.c1.values());s.u=s.u/s.u.sum();s.m={}
    def p(s,c,phi=None):
        q=(c,id(phi))
        if q in s.m:return s.m[q]
        z=0*s.u;x=s.c1.get(c[1],z);v=(x+s.k*s.u*(x.sum()<1))/(x.sum()+s.k*(x.sum()<1));y=s.c2.get(c,z);v=(y+s.k*v)/(y.sum()+s.k)
        if phi:
            f=np.array([phi.get((c[1],a),1.) for a in s.A]);v=v*f;v=v/v.sum()
        s.m[q]=v;return v
    def pesos(s,W,nmin=8):
        """un factor por pareja de signos seguidos: iguala las veces esperadas con las vistas"""
        H=defaultdict(Counter)
        for w in W:
            x='^^'+w+'$'
            for i in range(2,len(x)):H[x[i-1]][x[i-2:i],x[i]]+=1
        phi={}
        for a,C in H.items():
            ob=Counter();ctx=Counter()
            for (c,b),n in C.items():ob[b]+=n;ctx[c]+=n
            K=list(ctx);n=np.array([ctx[c] for c in K],float);P=np.array([s.p(c) for c in K]);f=np.ones(len(s.A));o=np.array([ob[b] for b in s.A],float);libre=(o>=nmin)|((n[:,None]*P).sum(0)>=nmin)
            for _ in range(40):Q=P*f;Q/=Q.sum(1)[:,None];e=(n[:,None]*Q).sum(0);f=np.where(libre,f*(o+.3)/(e+.3),f)
            for i,b in enumerate(s.A):
                if libre[i]:phi[a,b]=float(f[i])
        return phi
    def saca(s,r,phi=None):
        while 1:
            x='^^'
            while len(x)<20:
                a=r.choices(s.A,s.p(x[-2:],phi))[0]
                if a=='$':break
                x+=a
            if len(x)>2:return x[2:]
def tasas_cierre(L):
    """exceso de -m y de -l(d)y al cierre sobre el interior, en el bloque"""
    f=[l['ws'][-1] for l in L if len(l['ws'])>=3 and ok(l['ws'][-1])];i=[w for l in L if len(l['ws'])>=3 for w in l['ws'][1:-1] if ok(w)];t=lambda q,S:np.mean([q(w) for w in S]) if S else 0.
    m=lambda w:w[-1]=='m';y=lambda w:bool(LYx.search(w));return max(0,t(m,f)-t(m,i)),max(0,t(y,f)-t(y,i))
def sobrescribe(w,cual,solo):
    """capa de cierre sobre el texto: el ultimo signo pasa a -m, o a -ly. solo=1: unicamente si la palabra acaba en a/o + l, r o i*n"""
    m=re.search('([ao])(l|r|i*n)$',w)
    if m:return w[:m.end(1)]+('m' if cual=='m' else 'ly')
    if solo:return w
    return (w[:-1] or w)+('m' if cual=='m' else 'ly')
def cierra(L,ta,r,solo=0):
    """L: renglones ya generados de un bloque"""
    pm,pl=ta
    if solo:
        a=np.mean([bool(re.search('[ao](l|r|i*n)$',l['ws'][-1])) for l in L]) or 1;pm,pl=min(1,pm/a),min(1,pl/a)
    for l in L:
        if len(l['ws'])<3:continue
        u=r.random()
        if u<pm:l['ws'][-1]=sobrescribe(l['ws'][-1],'m',solo)
        elif u<pm+pl:l['ws'][-1]=sobrescribe(l['ws'][-1],'ly',solo)
def piezas19(tr,mo,r,modo,k=2,solo=0,capa=1,ini=0):
    """modo: 'base' sin pesos; '16' = solo pesos de 16 terminaciones; 'pares' = un peso por pareja de signos. k: si la union con el final anterior es rara, se compone otra palabra, hasta k veces"""
    from termina18 import rt,NG
    M=Comp([w for w in tr['T']]);o=[None]*len(mo)
    for b in tr['b']:
        ix=[i for i,l in enumerate(mo) if l['blo']==b];W=interior(tr['b'][b]);phi=M.pesos(W) if modo=='pares' else None;ac=None
        if modo=='16':
            f=lambda S:(lambda c:c/c.sum())(np.bincount([rt(w)[1] for w in S],minlength=NG)+.5);G=[M.saca(r) for _ in range(6000)];q=f(W)/f(G);ac=q/q.max()
        def uno():
            while 1:
                w=M.saca(r,phi)
                if ac is None or r.random()<ac[rt(w)[1]]:return w
        T=pmi([uno() for _ in range(6000)]);fi=None
        if ini:
            c1=Counter(l['ws'][0][0] for l in tr['v'][b] if not l['ini'] and ok(l['ws'][0]));c0=Counter(w[0] for l in tr['v'][b] for w in l['ws'][1:] if ok(w));n1,n0=sum(c1.values()),sum(c0.values());fi={a:(c1[a]+.5)/n1/((c0[a]+.5)/n0) for a in c0};mx=max(fi.values())
        for i in ix:
            l=mo[i];x=[];pv=None
            for j in range(l['n']):
                for q in range(1+k):
                    w=uno()
                    if fi and j==0 and not l['ini']:
                        while r.random()>fi.get(w[0],0)/mx:w=uno()
                    if pv is None or not k or not rara(T,pv,w[0]):break
                x.append(w);pv=w[-1]
            o[i]=x
    return o
# --- Naibbe encadenada: la capa y el peso e+d solo eligen entre homofonos (el mensaje no cambia)
def naibbe19(ms,txt,r,pesos,k=0,arr=0,T=None,ed=None,ta=None,phi=None,pasos=8):
    """ed: tasa objetivo de palabras con e+d en el bloque. ta: tasas de cierre; en la ultima palabra se prefiere un homofono que acabe en -m o en -l(d)y, con una letra o con dos.
    phi (exploratorio): peso de cada pareja de signos; se acepta la carta segun ese peso"""
    txt=nrm(txt);carta=baraja(pesos,r);i=0;o=[]
    def dos(a,b,t=None):
        for _ in range(200):
            w=_P[t or carta(),a]+_S[carta(),b]
            if w not in UNI and CAT[w]==1:return compact(w)
            t=None
        return compact(w)
    def hom(a,b,rx):
        U=[w for w in(compact(COD[f'unigram_{t}_{a}']) for t in TAB) if re.search(rx,w)];B=[]
        for t in TAB:
            for u in TAB:
                w=_P[t,a]+_S[u,b]
                if w not in UNI and CAT[w]==1 and re.search(rx,compact(w)):B.append(compact(w))
        return U,B
    ch={}
    def H(a,b,q):
        if (a,b,q) not in ch:ch[a,b,q]=hom(a,b,'m$' if q=='m' else 'ld?y$')
        return ch[a,b,q]
    z=[txt[j:j+2] for j in range(0,min(4000,len(txt)-2))];disp={q:np.mean([bool(sum(map(len,H(s[0],s[1],q)))) for s in z]) for q in('m','ly')} if ta else {}
    if ed is not None:
        n=np.mean([bool(re.search('ed',(dos(s[0],s[1]) if r.random()>17/36 else compact(COD[f'unigram_{carta()}_{s[0]}'])))) for s in z[:3000]]);aed=min(1,ed*(1-n)/(n*(1-ed)));ano=min(1,n*(1-ed)/(ed*(1-n)))
    for l in ms:
        ws=[];pv=None
        for j in range(l['n']):
            if i>=len(txt)-2:i=0
            a,b=txt[i],txt[i+1];uno=r.random()<17/36;w=None
            if ta and j==l['n']-1 and l['n']>=3:
                u=r.random();q='m' if u<ta[0]/max(disp['m'],1e-9) else None
                if q is None and r.random()<ta[1]/max(disp['ly'],1e-9)/max(1e-9,1-min(1,ta[0]/max(disp['m'],1e-9))):q='ly'
                if q:
                    U,B=H(a,b,q)
                    if U or B:
                        if not B or (U and uno):w=r.choice(U);uno=True
                        else:w=r.choice(B);uno=False
            if w is None:
                for q in range(1+k):
                    for h in range(pasos if ed is not None or phi else 1):
                        t='alpha' if j==0 and arr and q==0 and h==0 else None;w=compact(COD[f'unigram_{t or carta()}_{a}']) if uno else dos(a,b,t)
                        if ed is not None and r.random()>(aed if 'ed' in w else ano):continue
                        if phi:
                            x='^'+w+'$';g=np.mean([math.log(phi.get(y,1.)) for y in zip(x,x[1:])])
                            if r.random()>min(1,math.exp(3*g)):continue
                        break
                    if pv is None or not k or not rara(T,pv,w[0]):break
            i+=1 if uno else 2;ws.append(w);pv=w[-1]
        o.append(ws)
    return o
def bloquea(tr): 
    g=defaultdict(list);[g[blk(l)].append(l) for l in tr];return dict(g)
def haz19(m,lg,v,k_,seed,donde='prueba',**par):
    tr,te=lados(v,k_);ot=lados('B' if v=='A' else 'A',k_)[0];L=te if donde=='prueba' else tr;r=random.Random(f'19{m}{lg}{v}{k_}{seed}{donde}');mo=[{**l,'blo':blk(a)} for l,a in zip(molde_(L),L)];b=bloquea(tr);TR=dict(T=interior(tr)+interior(ot),b=b,v={x:tr for x in b});ta={x:tasas_cierre(b[x]) for x in b};p=dict(par);capa=p.pop('capa',1);solo=p.pop('solo',0)
    if m[0]=='P':z=piezas19(TR,mo,r,**p)
    elif m[0]=='V':
        z=[None]*len(mo);todas=[w for l in tr for w in l['ws'] if ok(w)]
        for x in b:
            ix=[i for i,l in enumerate(mo) if l['blo']==x]
            for i,y in zip(ix,bolsa([mo[i] for i in ix],[w for l in b[x] for w in l['ws'] if ok(w)] if m=='Vb' else todas,r,**p)):z[i]=y
    else:
        z=[None]*len(mo);ed_=p.pop('ed',0);pb=p.pop('pb',0)
        for s in SEC[v]:
            tx=letras(lg,v,s,seed);n=len(tx)*k_//3;tx=tx[n:]+tx[:n];T=pmi(naibbe_orig(tx[:9000],random.Random(1),v));d=0
            for x in b:
                ix=[i for i,l in enumerate(mo) if l['sec']==s and l['blo']==x]
                if not ix:continue
                W=interior(b[x]);phi=None
                if pb:
                    N0=[compact(w) for w in naibbe_orig(tx[:9000],random.Random(2),v)];phi=Comp(N0+W).pesos(W);ph0=Comp(N0+W).pesos(N0);phi={q:phi.get(q,1.)/ph0.get(q,1.) for q in set(phi)|set(ph0)}
                y=naibbe19([mo[i] for i in ix],tx[d:]+tx[:d],r,BAR[v],T=T,ed=np.mean(['ed' in w for w in W])+1e-3 if ed_ else None,ta=ta[x] if capa else None,phi=phi,**p);d+=len(tx)//3
                for i,q in zip(ix,y):z[i]=q
    o=[dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=list(x),du=[False]*len(x)) for l,x in zip(mo,z)]
    if capa and m[0] in 'PV':
        for x in b:cierra([a for a,l in zip(o,mo) if l['blo']==x],ta[x],r,solo)
    return o,tr
def cruzado19(m,lg,seed,par):
    return [sum((haz19(m,lg,v,k,seed,**par[k])[0] for k in range(3)),[]) for v in 'AB']
# --- pruebas nuevas
def rasgos(L):
    """por bloque: % de palabras con e+d; exceso de -m y de -l(d)y al cierre (puntos); % de d- ante aiin y companeras en el interior"""
    g=defaultdict(list);[g[blk(l)].append(l) for l in L];o={}
    for b,X_ in g.items():
        W=[w for l in X_ for w in l['ws'] if ok(w)];F=[l['ws'][-1] for l in X_ if len(l['ws'])>=3 and ok(l['ws'][-1])];I=[w for l in X_ if len(l['ws'])>=3 for w in l['ws'][1:-1] if ok(w)];t=lambda q,S:100*np.mean([q(w) for w in S]);m=lambda w:w[-1]=='m';y=lambda w:bool(LYx.search(w));d=[q[1]=='d' for l in X_ for w in l['ws'][1:] for q in [re.fullmatch('(d?)(?:aiin|ain|air|ar|al|am|or|ol)',w)] if q]
        o[b]=(t(lambda w:'ed' in w,W),t(m,F)-t(m,I),t(y,F)-t(y,I),100*np.mean(d) if len(d)>=8 else np.nan)
    return o
RAS=['e+d','-m al cierre','-l(d)y al cierre','d- interior']
def plano(L2):
    """(Ip, E) en los dos contrastes con mano fija"""
    o={}
    for q,(v,x,y) in CON.items():
        g=[defaultdict(list),defaultdict(list)]
        for l in L2['AB'.index(v)]:
            if l['sec'] in(x,y):g[l['sec']==y][l['fold']]+=[w for w in l['ws'] if ok(w)]
        e=mide_exceso(g[0],g[1],tercios,1,0);o[q]=(e['Ip'],e['E'])
    return o
def punt8(p,V):
    o=[]
    for q in V:
        i,e=p[q];o.append(0. if not .5<=i/V[q][0]<=1.5 else 1. if e<=V[q][1]+.005 else .5)
    return float(np.mean(o))
def punt9(t,V,se):
    """por rasgo: media de los 5 bloques; 1 si cae dentro de max(1,96 error, 15 % del recorrido entre bloques), 0,5 si dentro del doble"""
    o=[]
    for j in range(4):
        re_=np.nanmax([V[b][j] for b in BLO])-np.nanmin([V[b][j] for b in BLO]);q=[]
        for b in BLO:x=abs(t[b][j]-V[b][j]);tol=max(1.96*se[b][j],.15*re_);q.append(0. if x!=x else 1. if x<=tol else .5 if x<=2*tol else 0.)
        o.append(float(np.mean(q)))
    return o
def medir19(L2,seed):
    M=mide14(*L2,seed);M['_ras']=rasgos(L2[0]+L2[1]);M['_pl']=plano(L2);return M
