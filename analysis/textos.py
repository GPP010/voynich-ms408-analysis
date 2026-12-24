"""Textos comunes para la prueba de espacios: cada linea = dict(page,fold,ws, du) ; du[i]=True si el espacio ANTES de i es dudoso (coma en ZL)."""
from a15_contexto import *
def voy(lang):
    if os.environ.get('SIN_CORTES'): return voy_sin(lang)
    t,meta=load(' ~');L=[];last=None
    for x in t:
        if x.unit!='P' or x.lang!=lang: continue
        if (x.page,x.line)!=last: v=meta[x.page];L.append(dict(page=x.page,fold=v['Q']+v.get('B','?'),sec=x.sec+x.hand,ini=x.parstart,ws=[],du=[])); last=(x.page,x.line)
        w=compact(x.w.replace('~',''))
        if w: L[-1]['ws'].append(w);L[-1]['du'].append(x.w[0]=='~')
    return L
def voy_sin(lang):
    """igual que voy, pero cada trozo entre cortes por dibujo (<->) es un renglon aparte: la union a traves del dibujo no cuenta"""
    from voy import clean
    t,meta=load(' ~');inf={}
    for x in t: inf.setdefault((x.page,x.line),x)
    L=[]
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[4]!='P' or (m[1],m[2]) not in inf or inf[m[1],m[2]].lang!=lang: continue
        x=inf[m[1],m[2]];v=meta[x.page]
        for k,s in enumerate(re.split(r'<->|<~>',m[6])):
            ws=[(compact(w.replace('~','')),w[0]=='~') for w in clean(s,' ~') if w.replace('~','')]
            if ws: L.append(dict(page=x.page,fold=v['Q']+v.get('B','?'),sec=x.sec+x.hand,ini=x.parstart and k==0,ws=[w for w,_ in ws],du=[d for _,d in ws]))
    return L
def corta(L,n):  # primeras n palabras
    o=[];k=0
    for l in L:
        if k>=n: break
        o.append(l);k+=len(l['ws'])
    return o
def lengua(name): return [{**l,'du':[False]*len(l['ws'])} for l in ctl_lineas(name)]
def con(L,f): 
    o=[]
    for l in L:
        w=[x for x in f(l['ws']) if x]
        if w: o.append({**l,'ws':w,'du':[False]*len(w)})
    return o
ONS=r'(?:[bcdfgptv][rl]|s[bcdfgmpqtv][rl]?|[cg]h[rl]?|gn|gl|qu|[a-z])'
SIL=re.compile(r'(?:%s)?[aeiou]+(?:[^aeiou](?![aeiou])(?=[^aeiou]|$))*'%ONS)
def silabas(ws):  # espacios por silaba en texto continuo
    s=''.join(ws);o=[];i=0
    for m in SIL.finditer(s):
        if m.start()>i: 
            if o:o[-1]+=s[i:m.start()]
            else:o.append(s[i:m.start()])
        o.append(m[0]);i=m.end()
    if i<len(s): 
        if o:o[-1]+=s[i:]
        else:o=[s]
    return o
def bloques_azar(seed=1):
    r=random.Random(seed);le=[len(w) for l in voy('B') for w in l['ws']]
    def f(ws):
        s=''.join(ws);o=[]
        while s: k=r.choice(le);o.append(s[:k]);s=s[k:]
        return o
    return f
def verbosa_propia(seed=1):  # tablas al azar, alfabeto comun para ambas mitades: 1-2 letras claras -> una 'palabra'
    r=random.Random(seed);al='abcdefghijklmno';g=lambda:''.join(r.choice(al) for _ in range(r.choice([1,2,2,3])))
    P={c:[g() for _ in range(3)] for c in 'abcdefghijklmnopqrstuvwxyz'};S={c:[g() for _ in range(3)] for c in P}
    def f(ws):
        s=''.join(ws);o=[];i=0
        while i<len(s):
            if r.random()<.3 or i+1>=len(s): o.append(r.choice(P[s[i]]));i+=1
            else: o.append(r.choice(P[s[i]])+r.choice(S[s[i+1]]));i+=2
        return o
    return f
def verbosa_letra(seed=2):   # cada letra -> grupo fijo de 1-3 signos; se conservan los espacios reales
    r=random.Random(seed);al='abcdefghijklmno';G={c:''.join(r.choice(al) for _ in range(r.choice([1,2,2,3]))) for c in 'abcdefghijklmnopqrstuvwxyz'}
    return lambda ws:[''.join(G[c] for c in w) for w in ws]
def naibbe(seed=5):  # como a5: mitades de palabras de Voynich B
    r=random.Random(seed);VB=[w for l in voy('B') for w in l['ws'] if '?' not in w];a=Counter();b=Counter()
    for w in VB:
        if len(w)>=3:a[w[:len(w)//2]]+=1;b[w[len(w)//2:]]+=1
    fr=[c for c,_ in Counter(''.join(control('Italiano'))).most_common()];q=lambda c:[x for x,_ in c.most_common(130)];A,B_,U=q(a),q(b),q(Counter(VB));ix={c:i for i,c in enumerate(fr)};W=[.4,.25,.15,.12,.08]
    def f(ws):
        s=''.join(ws);o=[];i=0;p=lambda T,c:T[min(5*ix[c]+r.choices(range(5),W)[0],len(T)-1)]
        while i<len(s):
            if r.random()<.45 or i+1>=len(s):o.append(p(U,s[i]));i+=1
            else:o.append(p(A,s[i])+p(B_,s[i+1]));i+=2
        return o
    return f
def copista(ws):  # latin con grafias medievales segun posicion: s larga/redonda, v/u, abreviaturas finales
    o=[]
    for w in ws:
        if w=='et': o.append('&');continue
        if len(w)>3 and w.endswith('us'): w=w[:-2]+'9'
        elif len(w)>3 and w[-1]=='m': w=w[:-1]+'3'
        if len(w)>4 and w[:3]=='con': w='9'+w[3:]
        if w[0]=='u': w='v'+w[1:]
        w=w[:-1].replace('s','S')+w[-1]; o.append(w)
    return o
def todos(n=10000):
    I=lengua('Italiano');La=lengua('Latin')
    return {'Voynich A':corta(voy('A'),n),'Voynich B':corta(random.Random(4).sample(voy('B'),len(voy('B'))),n),'Italiano':corta(I,n),'Latin':corta(La,n),'Espanol':corta(lengua('Espanol'),n),'Ingles medio':corta(lengua('Ingles medio'),n),
     'Latin con grafias de copista':corta(con(La,copista),n),'Italiano, espacios por silaba':corta(con(I,silabas),n),'Italiano, bloques al azar':corta(con(I,bloques_azar()),n),
     'Cifra verbosa (letra->grupo, esp. reales)':corta(con(I,verbosa_letra()),n),'Cifra verbosa (bloques, tablas mias)':corta(con(I,verbosa_propia()),n),'Cifra tipo Naibbe (trozos de Voy B)':corta(con(I,naibbe()),n)}
