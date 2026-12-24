"""La regla conecta palabras concretas (raiz a raiz) o solo reparte terminaciones?"""
from a10_reglas import *
def rank(v):
    s=sorted(range(len(v)),key=lambda i:v[i]);o=[0]*len(v);i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
        for q in range(i,j+1): o[s[q]]=(i+j)/2
        i=j+1
    return o
def rho(a,b):
    a,b=rank(a),rank(b);n=len(a);ma,mb=sum(a)/n,sum(b)/n; c=sum((x-ma)*(y-mb) for x,y in zip(a,b)); d=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b)); return c/d if d else 0
if __name__=='__main__':
    t,meta=load(); H=json.load(open('holdout.json')); RS=[x for x in json.load(open('r10.json')) if x[0]=='Voynich A->B' and x[1]==408][0][2]['reglas']; RS=[tuple(r) for r in RS]
    W=lambda ps:[compact(x.w) for x in t if x.unit=='P' and '?' not in x.w and x.page in ps]
    Atr,Ate,Btr,Bte=W(H['A']['train']),W(H['A']['test']),W(H['B']['train']),W(H['B']['test'])
    S=lambda s,l:[compact(x.w) for x in t if x.unit=='P' and '?' not in x.w and x.sec==s and x.lang==l]
    Far,Rec,Bal=S('P','A'),S('S','B'),S('B','B'); r=random.Random(5)
    print('1) TRANSFERENCIA EXTERNA: reglas aprendidas en Botanica, aplicadas a Farmaceutica A (seccion y paginas nunca usadas)')
    for n,X in (('Recetas B',Rec),('Balnearia B',Bal)):
        m=min(2000,len(Far)); a=Far[:m]; q=r.sample(X,len(X)); b=q[:m]; T=q[m:m+4000]; Q=norm(T); f=lambda v:(jsd(norm(v),Q),ce(v,T))
        I=f(a);R=[f(toks(a,RS,r)) for _ in range(4)];R=[sum(x[i] for x in R)/4 for i in(0,1)];U=f(b)
        print(f'  -> {n}: JSD ident {I[0]:.3f} reglas {R[0]:.3f} techo {U[0]:.3f} = {100*(I[0]-R[0])/(I[0]-U[0]):.0f}% | bits {I[1]:.2f} {R[1]:.2f} {U[1]:.2f} = {100*(I[1]-R[1])/(I[1]-U[1]):.0f}%')
    print('\n2) PALABRAS NUEVAS: formas generadas que no estan en A ni en B de entreno; cuantas existen en B reservado / en cualquier B')
    kA=set(Atr)|set(Ate)|set(Far)|set(Btr); T1=set(Bte); T2=T1|set(Rec)|set(Bal)
    def nuevos(rs,src):
        o=set()
        for w in set(src):
            for k,X,Y,f in rs:
                v=ap(w,k,X,Y)
                if v and v!=w and v not in kA: o.add(v)
        return o
    ends=[w[-i:] for w in Btr for i in (1,2,3) if len(w)>i]; begs=[w[:i] for w in Btr for i in (1,2) if len(w)>i]
    src=Ate+Atr; N=nuevos(RS,src); real=(len(N),len(N&T1)/len(N),len(N&T2)/len(N)); Z=[]
    for _ in range(300):
        rr=[]
        for k,X,Y,f in RS:
            while True:
                y=r.choice(ends if k=='suf' else begs if k=='pre' else ''.join(Btr))
                if y!=X and (k=='gli' or len(y)==len(Y) or not Y): break
            rr.append((k,X,y,f))
        n=nuevos(rr,src); Z.append((len(n&T1)/len(n),len(n&T2)/len(n)))
    for i,n in ((0,'B reservado'),(1,'cualquier B')):
        z=[x[i] for x in Z]; print(f'  {n}: reglas {100*real[i+1]:.1f}% de {real[0]}; reglas al azar con finales frecuentes de B {100*sum(z)/len(z):.1f}%; p={(1+sum(x>=real[i+1] for x in z))/(len(z)+1):.3f}')
    print('\n3) RAIZ A RAIZ: correlacion de Spearman entre frecuencia A(raiz+X) y B(raiz+Y); puesto de Y entre los finales posibles')
    A=Counter(Atr+Ate);B=Counter(Btr+Bte);BX=Counter(Bte)+Counter(Rec)+Counter(Bal)  # solo B no usado al ajustar
    ES=[e for e,_ in Counter(w[-i:] for w in BX.elements() for i in(1,2,3) if len(w)>i).most_common(30)]; PS=[e for e,_ in Counter(w[:i] for w in BX.elements() for i in(1,2) if len(w)>i).most_common(20)]+['']
    for k,X,Y,_ in RS:
        if k=='gli': continue
        st=[w[:-len(X)] if k=='suf' else w[len(X):] for w in A if (w.endswith(X) if k=='suf' else w.startswith(X)) and len(w)>len(X)]
        if len(st)<15: continue
        j=(lambda s,e:s+e) if k=='suf' else (lambda s,e:e+s); a=[A[j(s,X)] for s in st]
        c=[BX[j(s,Y)] for s in st]; o=rho(a,c); same=rho(a,[BX[j(s,X)] for s in st]); alt=sorted(((rho(a,[BX[j(s,y)] for s in st]),y) for y in (ES if k=='suf' else PS) if y!=X),reverse=True)
        pz=(1+sum(rho(a,r.sample(c,len(c)))>=o for _ in range(500)))/501
        print(f'  {k} {X}->{Y or "(nada)"}: raices={len(st)} rho={o:.2f} (p={pz:.3f}); sin cambiar rho={same:.2f}; puesto {1+sum(v>o for v,y in alt if y!=Y)}/{len(alt)}; mejores {[(y or "(nada)",round(v,2)) for v,y in alt[:4]]}')
    print('\n4) -ol y -edy por raiz: apariciones (por 10 000 palabras)')
    nA,nB=sum(A.values()),sum(B.values())
    for s in ['C','S','qok','ok','ot','k','t','d','T','K','Ce','Se','yk','l']: print(f'  {s:4s} A: ol {A[s+"ol"]*1e4/nA:5.0f} edy {A[s+"edy"]*1e4/nA:4.0f} | B: ol {B[s+"ol"]*1e4/nB:5.0f} edy {B[s+"edy"]*1e4/nB:4.0f}')
    for a,b in (('daiin','aiin'),('dain','ain'),('dar','ar'),('dal','al'),('dor','or'),('dol','ol')): print(f'  {a}/{b}  A {A[a]*1e4/nA:.0f}/{A[b]*1e4/nA:.0f}  B {B[a]*1e4/nB:.0f}/{B[b]*1e4/nB:.0f}')
    print('\n5) CONTINUO O DOS BLOQUES: % de palabras en -edy por pagina (paginas con 40+ palabras)')
    pg=defaultdict(list)
    for x in t:
        if x.unit=='P' and '?' not in x.w: pg[x.page].append(compact(x.w))
    for sec in 'HPSBTCA':
        for L in 'AB-':
            v=sorted(100*sum(w.endswith('edy') for w in ws)/len(ws) for p,ws in pg.items() if len(ws)>=40 and meta[p]['I']==sec and meta[p].get('L','-')==L)
            if v: print(f'  {SEC[sec]:13s}{L} n={len(v):3d} min {v[0]:.1f} mediana {v[len(v)//2]:.1f} max {v[-1]:.1f} | paginas en 2-6%: {sum(2<=x<6 for x in v)}')
    print('  por mano en Botanica B:',{h:round(100*sum(w.endswith('edy') for p in pg for w in pg[p] if meta[p]['I']=='H' and meta[p].get('L')=='B' and meta[p]['H']==h)/max(1,sum(len(pg[p]) for p in pg if meta[p]['I']=='H' and meta[p].get('L')=='B' and meta[p]['H']==h)),1) for h in '235'})
