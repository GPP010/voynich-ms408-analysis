"""Seccion 16: cinco habitos ajenos al tema, como sucesos si/no con lo esperable descontado.
Cada habito = lista de casos (grupo, hoja, folio, clave de composicion, suceso). El esperado sale de la Botanica A-G; delta = cambio en log-razon."""
from salto15 import *
_L=None
def lineas16():
    """renglones de parrafo con la transcripcion cruda. sep[i] = signo delante de la palabra i: '.', ',' o '|' (dibujo)"""
    global _L
    if _L is not None:return _L
    _,meta=load();o=[];qb={}
    tx=open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1').read().split('\n')
    for l in tx:
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',l)
        if m:qb[m[1]]=re.search(r'\$B=(\w+)',m[2])
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[4]!='P':continue
        pg,ln,_,_,_,t=m.groups();v=meta[pg]
        if v.get('I') not in list('HPBS') or v.get('L','-') not in 'AB':continue
        ini='<%>' in t;t=re.sub(r'<->|<~>','|',t);t=re.sub(r'<[^>]*>','',t)
        while re.search(r'\[[^\[\]]*\]',t):t=re.sub(r'\[([^\[\]:]*)(:[^\[\]]*)?\]',r'\1',t)
        t=t.strip();P=re.split(r'([.,|]+)',t);ws=[];sp=[];s='^'
        for i,x in enumerate(P):
            x=x.strip()
            if i%2:s='|' if '|' in x else ',' if ',' in x else '.'
            elif x:ws.append(x);sp.append(s)
        f=re.match(r'f\d+',pg)[0];b=qb[pg]
        o.append(dict(page=pg,fol=f,cua=v['Q'],hoja=v['Q']+(b[1] if b else '?'),sec=v['I']+v.get('H','?'),lang=v['L'],ini=ini,raw=ws,ws=[limpia(w) for w in ws],sep=sp))
    _L=o;return o
def limpia(w): return compact(re.sub(r'@\d+;','?',w).replace('{','').replace('}','').replace("'",'').lower())
def grupo(l):
    if l['sec']=='H1' and l['lang']=='A':return 'L' if l['cua'] in TARD else 'E'
    if l['sec']=='P1' and l['lang']=='A':return 'P'
    if l['lang']=='B' and l['sec'] in('H2','B2','S3'):return l['sec']
RARO=re.compile(r"@\d+;|\{|'|[bgjuvxz]")
HAB=['dudosos','m_cierre','horca_1a','d_inicial','raros']
def raices(m=3):
    """raices que existen con y sin d- (en todo el texto A y B)"""
    C=Counter(w for l in lineas16() for w in l['ws'] if ok(w));return {r for r in C if r and C[r]>=m and C['d'+r]>=m}
def casos():
    R=raices();O={h:[] for h in HAB}
    for l in lineas16():
        g=grupo(l)
        if not g:continue
        ws,sp,n=l['ws'],l['sep'],len(l['ws']);a=lambda h,k,y:O[h].append((g,l['hoja'],l['fol'],k,int(y)))
        for i in range(1,n):
            if sp[i]!='|' and ok(ws[i-1][-1:]) and ok(ws[i][:1]) and ws[i] and ws[i-1]:a('dudosos',('u',ws[i-1][-1],ws[i][0]),sp[i]==',')
        if n>=3 and ok(ws[-1]):a('m_cierre',('c',),ws[-1][-1]=='m')
        for i,w in enumerate(ws):
            if ok(w) and l['ini']:a('horca_1a',('i',i==0),bool(re.search('[pfPF]',w)))
            if i and ok(w) and ok(ws[i-1]) and sp[i]=='.' and (i+1==n or sp[i+1]!=','):
                r=w if w in R else w[1:] if w[0]=='d' and w[1:] in R else None
                if w[0]=='d' and w[1:] in R:r=w[1:]
                if r:a('d_inicial',('d',ws[i-1][-1],r),w[0]=='d' and w[1:]==r)
            a('raros',('r',),bool(RARO.search(l['raw'][i].lower())))
    return O
# --- esperado segun composicion, ajustado en E
def modelo(K,Y,hab,ridge=.5,it=12):
    """logistica con efectos por componente de la clave (encogidos). Devuelve funcion clave -> logit"""
    ix_={}
    def f(k):
        if hab=='dudosos':return [('a',k[1]),('b',k[2]),('ab',k[1],k[2])]
        if hab=='d_inicial':return [('a',k[1]),('r',k[2])]
        if hab=='horca_1a':return [('i',k[1])]
        return []
    C=defaultdict(lambda:[0,0])
    for k,y in zip(K,Y):C[k][0]+=1;C[k][1]+=y
    ks=list(C);n=np.array([C[k][0] for k in ks],float);y=np.array([C[k][1] for k in ks],float)
    for k in ks:
        for z in f(k):ix_.setdefault(z,len(ix_)+1)
    X=np.zeros((len(ks),len(ix_)+1));X[:,0]=1
    for i,k in enumerate(ks):
        for z in f(k):X[i,ix_[z]]=1
    R=np.eye(X.shape[1])*ridge;R[0,0]=1e-6;q=(y.sum()+.5)/(n.sum()+1);b=np.zeros(X.shape[1]);b[0]=math.log(q/(1-q))
    for _ in range(it):
        p=1/(1+np.exp(-np.clip(X@b,-30,30)));H=(X*(n*p*(1-p))[:,None]).T@X+R;b=b+np.clip(np.linalg.solve(H,X.T@(y-n*p)-R@b),-2,2)
    return lambda k:b[0]+sum(b[ix_[z]] for z in f(k) if z in ix_)
def delta(lo,y,pr=.05):
    """desplazamiento comun en log-razon (penalizacion debil) e informacion"""
    lo=np.asarray(lo);y=np.asarray(y);d=0.
    for _ in range(40):
        p=1/(1+np.exp(-(lo+d)));v=(p*(1-p)).sum()+pr;s=(y-p).sum()-pr*d;d+=max(-1,min(1,s/v))
        if abs(s/v)<1e-7:break
    return d,v
# --- estimacion por grupo y reglas de decision (selladas)
LN2=math.log(2)
class Hab:
    """ajusta el esperado en 'base' (Botanica A-G menos las hojas de 'fuera') y mide delta de cualquier conjunto de casos"""
    def __init__(s,O,fuera=()):
        s.O=O;s.f={};s.tau={}
        for h in HAB:
            B=[x for x in O[h] if x[0]=='E' and x[1] not in fuera];s.f[h]=modelo([x[3] for x in B],[x[4] for x in B],h)
            S=defaultdict(list);[S[x[1]].append(x) for x in B];d,v=zip(*(delta([s.f[h](x[3]) for x in q],[x[4] for x in q]) for q in S.values()));d,v=np.array(d),np.array(v);m=(d*v).sum()/v.sum();Q=(v*(d-m)**2).sum();s.tau[h]=(max(0,(Q-(len(d)-1))/(v.sum()-(v**2).sum()/v.sum())),len(d),v.sum())
    def lo(s,h,q): return np.array([s.f[h](x[3]) for x in q])
    def mide(s,sel):
        """sel(x)->bool. Por habito: delta, error (muestreo + diferencia normal entre hojas), casos, sucesos, esperados"""
        o={}
        for h in HAB:
            q=[x for x in s.O[h] if sel(x)];lo=s.lo(h,q);y=np.array([x[4] for x in q]);o[h]=s.err(h,lo,y,[x[1] for x in q])
        return o
    def err(s,h,lo,y,hojas):
        d,v=delta(lo,y);p=1/(1+np.exp(-(lo+d)));w=p*(1-p);u=defaultdict(float);[u.__setitem__(a,u[a]+b) for a,b in zip(hojas,w)];t2,k,V=s.tau[h];W=sum(u.values());se=math.sqrt(1/v+t2*(sum(z*z for z in u.values())/W**2+1/k)+1/V);return dict(d=d,se=se,n=len(y),y=int(sum(y)),e=float((1/(1+np.exp(-lo))).sum()))
def Phi(z): return .5*math.erfc(-z/math.sqrt(2))
def chi5(x):
    """P(chi2 con 5 grados > x)"""
    s=math.sqrt(x);return 2*(1-Phi(s))+math.sqrt(2/math.pi)*math.exp(-x/2)*(s+s**3/3)
def omni(m): S=sum((m[h]['d']/m[h]['se'])**2 for h in HAB);return S,chi5(S)
def holm(p):
    o={};k=0.
    for i,h in enumerate(sorted(p,key=p.get)):k=max(k,min(1,p[h]*(len(p)-i)));o[h]=k
    return o
DUROS=('m_cierre','horca_1a','d_inicial')   # no dependen del juicio del transcriptor
def veredicto(mL,mP):
    """L = Botanica de O y Q; P = Farmaceutica de O y S; bloque = los dos ponderados por precision"""
    pL=omni(mL)[1];b={};B={}
    for h in HAB:wl,wp=1/mL[h]['se']**2,1/mP[h]['se']**2;B[h]=((mL[h]['d']*wl+mP[h]['d']*wp)/(wl+wp),1/math.sqrt(wl+wp));b[h]=2*(1-Phi(abs(B[h][0]/B[h][1])))
    b=holm(b);zl={h:mL[h]['d']/mL[h]['se'] for h in HAB};zp={h:mP[h]['d']/mP[h]['se'] for h in HAB}
    cam=[h for h in HAB if b[h]<.05 and zl[h]*zp[h]>0 and abs(zp[h])>=1.28];sol=[h for h in HAB if abs(zl[h])>1.96];igu=[h for h in HAB if abs(B[h][0])+1.645*B[h][1]<LN2]
    v='tanda' if pL<.05 and len(cam)>=2 and any(h in cam for h in sol) and any(h in DUROS for h in cam) else 'contenido' if pL>=.05 and len(igu)>=4 and not cam and not sol else 'inconcluyente'
    return v,dict(pL=pL,holm=b,bloque=B,cambian=cam,iguales=igu,solo_L=sol)
