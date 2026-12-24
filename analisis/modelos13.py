"""Seccion 13: las cuatro familias. genera(nombre, lengua, parte, semilla, **par) -> (LA, LB), renglones en el molde de los pliegos."""
from huella import *
import csv
COD={r['code']:r['glyphs'] for r in csv.DictReader(open(X+'naibbe_tables.csv',encoding='utf-8-sig'))}
TAB=['alpha','beta1','beta2','beta3','gamma1','gamma2'];BAR={'B':[28,14,11,11,7,7],'A':[7,11,14,11,28,7]}
UNI={g for c,g in COD.items() if c.startswith('unigram_')};CAT=Counter()
_P={(t,c):COD.get(f'prefix_{t}_{c}') for t in TAB for c in 'abcdefghijklmnopqrstuvwxyz'};_S={(t,c):COD.get(f'suffix_{t}_{c}') for t in TAB for c in 'abcdefghijklmnopqrstuvwxyz'}
for a in _P.values():
    for b in _S.values():
        if a is not None and b is not None:CAT[a+b]+=1
def naibbe_orig(txt,r,v='B',n=10**9):
    """reimplementacion de naibbe_v2.py (Greshko 2025), leido y no ejecutado: 17/36 letras sueltas, baraja de 78, sin combinaciones ambiguas"""
    txt=re.sub('k','c',txt.replace('w','uu').replace('j','i'));mz=[];o=[];i=0
    def carta():
        nonlocal mz
        if not mz:mz=[t for t,k in zip(TAB,BAR[v]) for _ in range(k)];r.shuffle(mz)
        return mz.pop()
    while i<len(txt) and len(o)<n:
        if i==len(txt)-1 or r.random()<17/36:o.append(COD[f'unigram_{carta()}_{txt[i]}']);i+=1
        else:
            for _ in range(400):
                w=_P[carta(),txt[i]]+_S[carta(),txt[i+1]]
                if w not in UNI and CAT[w]==1:break
            o.append(w);i+=2
    return [compact(w) for w in o]
FR=lambda t:[c for c,_ in Counter(t).most_common()]
def verbosa(txt,r,tr,h=4,dis=0,n=10**9):
    al='abcdefghijklmnopqrst';a1,a2=(al[:12],al[8:]) if dis else (al,al);g=lambda a:''.join(tr.choice(a) for _ in range(tr.choice([1,2,2,3])))
    ab='abcdefghijklmnopqrstuvwxyz';U,P,S_=({c:[g(a) for _ in range(h)] for c in ab} for a in(al,a1,a2));w=[.6**k for k in range(h)];o=[];i=0
    if dis:U={c:[g(a1)+g(a2) if tr.random()<.7 else g(a2) for _ in range(h)] for c in ab}
    while i<len(txt) and len(o)<n:
        if r.random()<.45 or i+1>=len(txt):o.append(r.choices(U[txt[i]],w)[0]);i+=1
        else:o.append(r.choices(P[txt[i]],w)[0]+r.choices(S_[txt[i+1]],w)[0]);i+=2
    return o
_pz={}
def piezas(v):
    if v not in _pz:
        V=[w for l in voynich(v,'aj') for w in l['ws'] if ok(w)];a=Counter();b=Counter()
        for w in V:
            if len(w)>=3:a[w[:len(w)//2]]+=1;b[w[len(w)//2:]]+=1
        _pz[v]=[[x for x,_ in c.most_common(130)] for c in(a,b,Counter(V))]+[V]
    return _pz[v]
def naibbe_piezas(txt,r,v,n=10**9):
    A,B,U,_=piezas(v);ix={c:i for i,c in enumerate(FR(txt))};W=[.4,.25,.15,.12,.08];p=lambda T,c:T[min(5*ix[c]+r.choices(range(5),W)[0],len(T)-1)];o=[];i=0
    while i<len(txt) and len(o)<n:
        if r.random()<.45 or i+1>=len(txt):o.append(p(U,txt[i]));i+=1
        else:o.append(p(A,txt[i])+p(B,txt[i+1]));i+=2
    return o
VOC='aeiou'
def silabico(ws,pos=0,fus=0,hom=0):
    o=silabas(ws)
    if fus:
        q=[p for p,_ in Counter(a+b for w in o for a,b in zip(w,w[1:])).most_common(fus)];T={p:chr(0x100+i) for i,p in enumerate(q)};f=lambda w:re.sub('|'.join(map(re.escape,q)),lambda m:T[m[0]],w);o=[f(w) for w in o]
    if hom:o=[''.join(c+"'" if False else (chr(ord(c)+0x400) if i and w[i-1] in VOC and c not in VOC else c) for i,c in enumerate(w)) for w in o]
    if pos:o=[(w[:-1]+chr(ord(w[-1])+0x800)) if len(w)>1 else w for w in o];o=[(chr(ord(w[0])+0x1000)+w[1:]) if len(w)>1 and pos>1 else w for w in o]
    return o
AB_L=[('^et$','&'),('que$','Q'),('^con','9'),('^com','9'),('us$','9'),('orum$','R'),('m$','3'),('per','P'),('pro','O'),('^qu','q')]
AB_I=[('^et$|^e$|^ed$','&'),('^che$','Q'),('^con','9'),('mente$','M'),('^per','P'),('^qu','q'),('nn','N'),('n$','3')]
def consonantes(ws,r,k=1,modo='libre',abr=0,ini=0,lg='lat'):
    o=[];W=[.55,.3,.15]
    for w in ws:
        if abr:
            for a,b in(AB_L if lg=='lat' else AB_I):w=re.sub(a,b,w)
        v=w[0] in VOC;s=re.sub('['+VOC+']','',w);s=('A' if ini and v else '')+s
        if not s:s='A' if ini else ''
        if not s:continue
        if k>1:s=''.join(chr(ord(c)+0x400*((r.choices(range(k),W[:k])[0]) if modo=='libre' else min(k-1,0 if i==0 else 1 if i==len(s)-1 else 2))) if c.islower() else c for i,c in enumerate(s))
        o.append(s)
    return o
SIM=[('C','S'),('k','t'),('p','f'),('o','a'),('r','l'),('K','T'),('ii','i'),('ee','e'),('d','s')];PRE=['q','o','y','d','l','C','S']
def autocita(n,v,r,back=45,mut=.6):
    ls=[l for l in voynich(v,'aj') if len(l['ws'])>5];k=r.randrange(len(ls)-8);se=[w for l in ls[k:k+7] for w in l['ws'] if ok(w)][:60];o=list(se)
    while len(o)<n+60:
        w=o[-min(int(r.expovariate(1/back))+1,len(o))]
        if r.random()<mut:
            for _ in range(1+(r.random()<.35)):
                x=r.random()
                if x<.6:
                    a,b=r.choice(SIM);a,b=(b,a) if r.random()<.5 else (a,b);w=w.replace(a,b,1)
                elif x<.8 and len(w)>3:w=w[1:]
                elif len(w)<7:p=r.choice(PRE);w='qo'+w.lstrip('qo') if p=='q' else w if w.startswith(p) else p+w
        if len(w)>1:o.append(w)
    return o[60:]
def rejilla(n,v,r,fil=1440,tramo=200):
    V=piezas(v)[3];pr,md,sf=[],[],[]
    for w in r.sample(V,min(fil,len(V))):m=re.match(r'^(qo|o|y|d|)(.*?)(y|dy|a?i*n|[ao][lr]|)$',w);pr.append(m[1]);md.append(m[2]);sf.append(m[3])
    N=len(pr);o=[]
    while len(o)<n:
        d1,d2,i0=r.randrange(N),r.randrange(N),r.randrange(N)
        for i in range(i0,i0+tramo):
            w=pr[i%N]+md[(i+d1)%N]+sf[(i+d2)%N]
            if w:o.append(w)
    return o[:n]
_mk={}
def markov2(n,v,r):
    if v not in _mk:
        T=defaultdict(list)
        for w in piezas(v)[3]:
            q='^^'+w+'$';[T[q[i-2:i]].append(q[i]) for i in range(2,len(q))]
        _mk[v]=T
    T=_mk[v];o=[]
    while len(o)<n:
        s='^^';w=''
        while (c:=r.choice(T[s]))!='$':w+=c;s=(s+c)[-2:]
        o.append(w)
    return o
def timm():
    L=[]
    for l in open(X+'timm_generated_text.txt',encoding='utf-8-sig'):
        l=l.strip()
        if l and not l.startswith('#'):L.append([compact(w) for w in re.findall(r'[a-z]+',l)])
    L=[l for l in L if l];o={'A':[],'B':[]};n=0;corte={'A':[(2854,'H'),(3686,'P')],'B':[(1370,'H'),(3416,'B'),(10**9,'S')]}
    for i,ws in enumerate(L):
        v='A' if n<3686 else 'B';k=n if v=='A' else n-3686;pg=i//29;o[v].append(dict(page=f'{v}{pg}',fold=f'{v}{pg//4}',sec=next(s for c,s in corte[v] if k<c)+'0',ini=False,ws=ws,du=[False]*len(ws)));n+=len(ws)
    return o['A'],o['B']
# ---- capa de escriba, con tasas de los pliegos de ajuste
_cp={}
def tasas(v):
    if v not in _cp:
        L=voynich(v,'aj');u=[l['ws'][-1] for l in L if len(l['ws'])>3 and ok(l['ws'][-1])];pm=np.mean([w[-1]=='m' for w in u]);I=defaultdict(lambda:[0,0]);S=[0,0]
        for l in L:
            for i,w in enumerate(l['ws']):
                m=re.fullmatch('(d?)(?:aiin|ain|air|ar|al|am|or|ol)',w)
                if not m:continue
                if i==0:S[m[1]=='d']+=1
                elif ok(l['ws'][i-1]):I[l['ws'][i-1][-1]][m[1]=='d']+=1
        f=[c for c,_ in Counter(w[-1] for l in L for w in l['ws'] if ok(w)).most_common(8)];anf=np.mean([bool(re.fullmatch('d?(?:aiin|ain|air|ar|al|am|or|ol)',w)) for l in L for w in l['ws']])
        _cp[v]=(pm,[I[c][1]/max(1,sum(I[c])) for c in f],S[1]/sum(S),anf)
    return _cp[v]
def capa(L,v,r,eva):
    pm,pd,ps,anf=tasas(v);W=Counter(w for l in L for w in l['ws']);n=sum(W.values());F=[c for c,_ in Counter(w[-1] for l in L for w in l['ws']).most_common(8)];cz,xz=('m','d') if eva else ('\u2020','\u2021');hu=set();k=0
    for w,c in W.most_common():        # palabras huesped: las mas frecuentes hasta cubrir la misma proporcion que aiin/daiin y companeras
        if k>=anf*n:break
        if eva and not re.fullmatch('(?:aiin|ain|air|ar|al|am|or|ol)',w):continue
        hu.add(w);k+=c
    o=[]
    for l in L:
        ws=[]
        for i,w in enumerate(l['ws']):
            b=w[1:] if eva and w[0]=='d' and w[1:] in hu else w
            if b in hu:p=ps if i==0 else pd[F.index(ws[-1][-1])] if ws[-1][-1] in F else np.mean(pd);w=xz+b if r.random()<p else b
            if i==len(l['ws'])-1 and len(l['ws'])>3 and r.random()<pm:w=(w[:-1] or w)+cz
            ws.append(w)
        o.append({**l,'ws':ws})
    return o
EVA={'A1','A3','D1','D2','D3','markov2','barajado'}
def genera(m,lg,parte,seed,con_capa=False,**k):
    r=random.Random(f'{m}{lg}{seed}');tr=random.Random(f't{seed}');out=[]
    if m=='D1':LA,LB=timm();out=[LA,LB]
    else:
        for v in 'AB':
            mo=molde(v,parte);N=sum(l['n'] for l in mo);c=claro(lg,v,seed) if lg in('lat','ita') else None;tx=lambda s:''.join(c(s))
            if m=='claro':f=c
            elif m=='A1':f=lambda s:naibbe_orig(tx(s),r,v,N)
            elif m=='A2':sd=f't{seed}';f=lambda s:verbosa(tx(s),r,random.Random(sd),n=N,**k)
            elif m=='A3':f=lambda s:naibbe_piezas(tx(s),r,v,N)
            elif m=='B':f=lambda s:silabico(c(s),**k)
            elif m=='C':f=lambda s:consonantes(c(s),r,lg=lg,**k)
            else:
                z=autocita(N,v,r,**k) if m=='D2' else rejilla(N,v,r,**k) if m=='D3' else markov2(N,v,r) if m=='markov2' else (lambda V:[r.choice(V) for _ in range(N)])(piezas(v)[3])
                p=[0];
                def f(s,z=z):return z
            if m in('D2','D3','markov2','barajado'):
                i=0;L=[]
                for l in mo:L.append(dict(page=l['page'],fold=l['fold'],sec=l['sec'],ini=l['ini'],ws=z[i:i+l['n']],du=[False]*l['n']));i+=l['n']
            else:L=rellena(mo,f)
            out.append(L)
    if con_capa:out=[capa(L,v,r,m in EVA) for L,v in zip(out,'AB')]
    return out[0],out[1]
