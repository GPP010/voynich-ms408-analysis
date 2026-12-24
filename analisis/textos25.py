"""Seccion 25: los competidores, todos en el molde de paginas, parrafos y renglones de cada variedad."""
from largo25 import *
from modelos13 import autocita,naibbe_orig,timm
def molde25(v):return [{**{k:l[k] for k in('page','fold','sec','ini','mi','md')},'n':len(l['ws']),'mal':[not ok(w) for w in l['ws']]} for l in corpus(v)]
MO={v:molde25(v) for v in 'AB'}
def viste(v,W):
    """W: palabras por renglon del molde. Se tapan los mismos sitios ilegibles que en el Voynich"""
    return [{**{k:x for k,x in l.items() if k not in('n','mal')},'ws':['?' if q else w for w,q in zip(ws,l['mal'])]} for l,ws in zip(MO[v],W)]
def reparte_(v,f):
    """f(bloque, renglones, n) -> lista de palabras seguidas para el bloque"""
    o=[None]*len(MO[v]);G=defaultdict(list);[G[blk(l)].append(i) for i,l in enumerate(MO[v])]
    for b,I in sorted(G.items()):
        n=sum(MO[v][i]['n'] for i in I);z=f(b,[MO[v][i] for i in I],n);k=0
        if z and isinstance(z[0],list):
            for i,x in zip(I,z):o[i]=x
        else:
            for i in I:o[i]=z[k:k+MO[v][i]['n']];k+=MO[v][i]['n']
    return viste(v,o)
LIB=['celso%d'%k for k in range(1,9)]
def trozo(r,n,fuente):
    """n palabras seguidas de un libro de Celso o del recetario, desde un punto al azar, sin dar la vuelta"""
    c=[b for b in(LIB if fuente=='celso' else ['cocina']) if len(obra(b))>=n];t=obra(r.choice(c));d=r.randrange(len(t)-n+1);return t[d:d+n]
from huella import obra
import modelo24
def pieza(v,seed,cruz=0):
    """el modelo principal de la seccion 24. cruz=0: aprende de todas las hojas (un solo saco por bloque). cruz=1: por tercios de hojas, como en la 24; ahi cada tercio tiene su propio saco y eso ya junta algo las palabras raras de unas hojas"""
    if cruz:L=sum((haz24('P',v,k,seed) for k in range(3)),[])
    else:
        a=modelo24.lados;modelo24.lados=lambda v,k:(corpus(v),corpus(v))
        try:L=haz24('P',v,0,seed)
        finally:modelo24.lados=a
    G=defaultdict(list)
    for l in L:G[l['fold']].append(l)
    ix=Counter();o=[]      # devuelve los renglones al orden del molde
    for l in MO[v]:o.append(G[l['fold']][ix[l['fold']]]['ws']);ix[l['fold']]+=1
    return viste(v,o)
def pieza_pagina(v,seed,fuente=None):
    """Piezas sin mensaje, pero con las costumbres de cada pagina: los pesos de parejas de signos se vuelven a ajustar en la propia pagina (generoso: usa la misma pagina)"""
    L=fuente or corpus(v);r=random.Random(f'pp{v}{seed}');Mo={};o=[None]*len(L);G=defaultdict(list);B=defaultdict(list);[(G[l['page']].append(i),B[blk(l)].extend(w for w in l['ws'] if ok(w))) for i,l in enumerate(L)]
    for b in B:Mo[b]=Comp(B[b])
    for p,I in G.items():
        M=Mo[blk(L[I[0]])];phi=M.pesos([w for i in I for w in L[i]['ws'] if ok(w)]);n=0
        for i in I:o[i]=[M.saca(r,phi) for _ in L[i]['ws']]
        M.m={k:x for k,x in M.m.items() if k[1]==id(None)}
    return viste(v,o)
def haz25(m,v,seed):
    r=random.Random(f'25{m}{v}{seed}')
    if m=='piezas':return pieza(v,seed)
    if m=='piezascv':return pieza(v,seed,1)
    if m=='pag':return pieza_pagina(v,seed)
    if m=='pag0':return pieza_pagina(v,seed,pieza(v,seed))
    if m in('celso','cocina'):return reparte_(v,lambda b,q,n:trozo(r,n,m))
    if m[:4]=='auto':return reparte_(v,lambda b,q,n:autocita(n,v,r,back=int(m[4:])))
    if m=='timm':
        z=[w for L in timm() for l in L for w in l['ws']];return reparte_(v,lambda b,q,n:(lambda d:z[d:d+n])(r.randrange(len(z)-n+1)))
    if m in('hom3','rell50','desord'):
        def g(b,q,n):
            t=trozo(r,n,'celso')
            if m=='hom3':return [w+'~#+'[r.randrange(3)] for w in t]
            if m=='rell50':
                c=[f'z{k}' for k in range(1200)];p=[1/(k+3) for k in range(1200)];k=0;o=[]
                for _ in range(n):
                    if r.random()<.5:o.append(r.choices(c,p)[0])
                    else:o.append(t[k]);k+=1
                return o
            G=defaultdict(list);k=0;o=[]
            for l in q:G[l['page']].append(l['n'])
            for p_ in dict.fromkeys(l['page'] for l in q):
                x=t[k:k+sum(G[p_])];k+=len(x);r.shuffle(x);o+=x
            return o
        return reparte_(v,g)
    fu='celso' if m[-1]=='c' else 'cocina'
    def f(b,q,n):
        tx=nrm(''.join(trozo(r,min(n,7000),fu)))
        if m[:3]=='nbo':return naibbe_orig(tx,r,v,n)
        if m[:3]=='nbp':
            T=pmi(naibbe_orig(tx[:9000],random.Random(1),v));o=[];k=0;P=list(dict.fromkeys(l['page'] for l in q))
            for p_ in P:
                e=[r.gammavariate(1.,1.)*x for x in BAR[v]];e=[max(1,round(78*x/sum(e))) for x in e];ql=[l for l in q if l['page']==p_];w=naibbe_cad(ql,tx[k:]+tx[:k],r,e,k=4,arr=1,T=T);k=(k+int(1.53*sum(map(len,w))))%len(tx);o+=w
            return o
        T=pmi(naibbe_orig(tx[:9000],random.Random(1),v));return naibbe_cad(q,tx,r,BAR[v],k=4,arr=1,T=T)
    return reparte_(v,f)
from modelos13 import BAR
def corre(a):
    m,v,s=a;reparte(s%11);return a,mide25(haz25(m,v,s),s)
MODN={'piezas':'Piezas 8,80 (sin mensaje)','celso':'Celso','cocina':'Recetario s. XIV','nbc':'Celso en bloques (Naibbe enc.)','nboc':'Celso en bloques (Naibbe orig.)','nbk':'Recetario en bloques (Naibbe enc.)','nbpc':'Celso en bloques, baraja por pagina','auto45':'Autocopia, memoria 45','auto200':'Autocopia, memoria 200','auto800':'Autocopia, memoria 800','timm':'Timm, texto publicado (sin mensaje)','pag':'Piezas con habitos de pagina','pag0':'idem sobre texto sin habitos','piezascv':'Piezas por tercios de hojas','hom3':'Celso, 3 homofonos por palabra','rell50':'Celso, mitad de relleno','desord':'Celso, desordenado en la pagina'}
