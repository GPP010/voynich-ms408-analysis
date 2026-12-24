"""Artefactos y separacion fina: espacios dudosos, salto de linea, lado de la vecina, pagina y eco, hueco de/e en A."""
from a15_contexto import *
def voy_dudas(lang):
    t,meta=load(' ~');L=[];last=None
    for x in t:
        if x.unit!='P' or x.lang!=lang: continue
        if (x.page,x.line)!=last: v=meta[x.page];L.append(dict(page=x.page,fold=v['Q']+v.get('B','?'),sec=x.sec+x.hand,ini=x.parstart,ws=[],du=[])); last=(x.page,x.line)
        L[-1]['ws'].append(compact(x.w.replace('~','')) or '?');L[-1]['du'].append(x.w[0]=='~')
    for i,l in enumerate(L): l['fin']=i+1==len(L) or L[i+1]['ini'] or L[i+1]['page']!=l['page']
    return L
def limpia(L):  # anula las fichas pegadas a un espacio dudoso
    o=[]
    for l in L:
        n=len(l['ws']);d=l['du']; o.append({**l,'mal':[d[i] or (i+1<n and d[i+1]) for i in range(n)]})
    return o
def ext_l(L,f,maxn=1500):
    idx=[]; T=[]
    for l in L:
        ws=l['ws'];m=l['mal']; M=[w if not b else w+'?' for w,b in zip(ws,m)]   # '?' hace que extrae las salte como objetivo
        T.append({**l,'ws':M})
    R=extrae(T,f,True,maxn); 
    for x in R: x['V']=tuple(v.rstrip('?') or '?' for v in x['V'])
    return R
PARES=[('raiz+ol/edy',suf('ol','edy')),('chol/chedy shol/shedy',en(('C','S'),suf('ol','edy'))),('X/dX',dpre),('aiin/daiin ain/dain',en(('aiin','ain'),dpre))]
LB=limpia(voy_dudas('B'))
print('1) SIN fichas junto a espacios dudosos (% incertidumbre eliminada, interior)')
for n,f in PARES:
    T=ext_l(LB,f);fo=folds(T);h=cv(T,[],fo);b=1-cv(T,['SEC','POS'],fo)/h;u=1-cv(T,['SEC','POS','UNION'],fo)/h;a=1-cv(T,BL,fo)/h; print(f'  {n:24s} n={len(T)} maquetacion+seccion {100*b:.1f} | +union {100*(u-b):.1f} | +resto {100*(a-u):.1f}')
print('\n2) Lado de la union (cada uno solo, interior)')
def lado(T,fo,h,s):
    TT=[{**x,'V':(x['V'][0],'#','#','#') if s=='ant' else ('#',x['V'][1],'#','#')} for x in T]; return 100*(1-cv(TT,['UNION'],fo)/h)
for n,f in PARES: T=ext_l(LB,f);fo=folds(T);h=cv(T,[],fo);print(f'  {n:24s} anterior {lado(T,fo,h,"ant"):5.1f}  siguiente {lado(T,fo,h,"sig"):5.1f}')
print('\n3) d- segun el ultimo signo de la palabra anterior, en la misma linea y a traves del salto de linea (raices aiin,ain,ar,al,air,am,or,ol)')
st=('aiin','ain','ar','al','air','am','or','ol'); f=en(st,dpre)
for lang in 'BA':
    L=limpia(voy_dudas(lang)); C={k:defaultdict(lambda:[0,0]) for k in('dentro','salto')}; pos=defaultdict(lambda:[0,0])
    for i,l in enumerate(L):
        for j,w in enumerate(l['ws']):
            z=f(w)
            if not z or l['mal'][j]: continue
            pos['inicio de parrafo' if j==0 and l['ini'] else 'inicio de linea' if j==0 else '2a' if j==1 else 'final' if j==len(l['ws'])-1 else 'interior'][z[1]]+=1
            if j>0: C['dentro'][l['ws'][j-1][-1]][z[1]]+=1
            elif i and not l['ini'] and L[i-1]['page']==l['page']: C['salto'][L[i-1]['ws'][-1][-1]][z[1]]+=1
    print(' lengua',lang,'% con d- (n):',{k:f'{100*b/(a+b):.0f}% ({a+b})' for k,(a,b) in pos.items()})
    for k in C:
        c=sorted(C[k].items(),key=lambda q:-sum(q[1]))[:7]; print('  ',k,{g:f'{100*b/(a+b):.0f}% ({a+b})' for g,(a,b) in c})
        # significacion de la dependencia: MI frente a barajar
        P=[(g,y) for g,(a,b) in C[k].items() for y in [0]*a+[1]*b]; H=lambda c:-sum(v/len(P)*math.log2(v/len(P)) for v in Counter(c).values()); m=lambda P:H([a for a,_ in P])+H([b for _,b in P])-H(P)
        r=random.Random(0);o=m(P);z=[]
        for _ in range(300): y=[b for _,b in P];r.shuffle(y);z.append(m(list(zip([a for a,_ in P],y))))
        print(f'      informacion {o:.3f} bits, barajado {sum(z)/300:.3f}, p={(1+sum(q>=o for q in z))/301:.3f}; exceso {o-sum(z)/300:.3f}')
print('\n4) Pagina y eco: varianza entre paginas (observada/esperada a seccion y mano iguales) y % de veces que repite la variante anterior de la misma pagina')
def pagina(L,f):
    T=[]
    for l in L:
        for j,w in enumerate(l['ws']):
            z=f(w) if '?' not in w else None
            if z: T.append((l['page'],l['sec'],z[0],z[1]))
    c=defaultdict(Counter)
    for p,s,r_,y in T:c[r_][y]+=1
    T=[x for x in T if min(c[x[2]][0],c[x[2]][1])>=3]; m={k:v[1]/(v[0]+v[1]) for k,v in c.items()}; e=[x[3]-m[x[2]] for x in T]
    def var(e):
        d=defaultdict(float)
        for x,v in zip(T,e): d[x[0]]+=v
        return sum(v*v for v in d.values())
    def eco(e): return np.mean([ (a>0)==(b>0) for (x,a),(y,b) in zip(zip(T,e),zip(T[1:],e[1:])) if x[0]==y[0]])
    def sh(key):
        g=defaultdict(list)
        for i,x in enumerate(T): g[key(x)].append(i)
        o=[0]*len(T)
        for ix in g.values():
            v=[e[i] for i in ix];r.shuffle(v)
            for i,q in zip(ix,v): o[i]=q
        return o
    r=random.Random(0); a=[var(sh(lambda x:(x[1],x[2]))) for _ in range(200)]; b=[eco(sh(lambda x:(x[0],x[2]))) for _ in range(200)]; v,k=var(e),eco(e)
    return f'n={len(T):4d} varianza x{v/np.mean(a):.2f} (p={(1+sum(q>=v for q in a))/201:.3f}) | eco {100*k:.1f}% frente a {100*np.mean(b):.1f}% barajando en la pagina (p={(1+sum(abs(q-np.mean(b))>=abs(k-np.mean(b)) for q in b))/201:.3f})'
DD=datos()
for n in ('VOY B: raiz+ol / raiz+edy','VOY B: solo ch,sh (chol/chedy, shol/shedy)','VOY B: X / dX (todas)','ITAL gramatica: -o / -a','LAT gramatica: -um / -o','CIFRA homofonos al azar','CIFRA homofonos por turno'): print(f'  {n:44s}',pagina(*DD[n]))
print('\n5) % -edy (frente a -ol) por seccion+mano, raices ch y sh')
c=defaultdict(Counter)
for l in voy_lineas():
    for w in l['ws']:
        if w in('Col','Cedy','Sol','Sedy'): c[l['sec']][w[-1]=='y']+=1
print('  ',{k:f'{100*v[True]/sum(v.values()):.0f}% ({sum(v.values())})' for k,v in sorted(c.items(),key=lambda q:-sum(q[1].values()))})
print('\n6) Hueco dol/dedy: % de veces que tras cada signo viene e, en B y en A (A no se uso para verlo)')
t,_=load()
for lang in 'BA':
    b=Counter();n=Counter()
    for x in t:
        if x.unit=='P' and x.lang==lang and '?' not in x.w:
            w=compact(x.w)
            for a,z in zip(w,w[1:]): n[a]+=1;b[a]+=z=='e'
    print('  ',lang,{g:f'{100*b[g]/n[g]:.1f}' for g in 'CSkKTtsdlrpfoaq' if n[g]})
    W=[compact(x.w) for x in t if x.unit=='P' and x.lang==lang and '?' not in x.w]; bad=sum(any(g+'e' in w for g in ('d','l','r','s','p','f','a','y')) for w in W); print('    palabras con e tras d,l,r,s,p,f,a,y:',bad,'de',len(W))
