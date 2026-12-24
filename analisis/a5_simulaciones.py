"""Que mecanismos reproducen la huella estadistica del Voynich B? Un generador por proceso."""
from voy import *; from collections import Counter,defaultdict; import random,math
from multiprocessing import Pool
N=10000; LL=9
t,_=load(); VB=[compact(x.w) for x in t if x.unit=='P' and x.lang=='B' and '?' not in x.w]; VA=[compact(x.w) for x in t if x.unit=='P' and x.lang=='A' and '?' not in x.w]
def H(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def ed1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def feats(ws):
    ws=ws[:N]; c=Counter(ws); s=' '.join(ws); L=[len(w) for w in ws]; mu=sum(L)/len(L); f={}
    f['tipos']=len(c); f['hapax']=sum(v==1 for v in c.values())/len(c); f['top10']=sum(v for _,v in c.most_common(10))/len(ws)
    f['long']=mu; f['dt_long']=(sum((x-mu)**2 for x in L)/len(L))**.5; f['h2']=H(Counter(zip(s,s[1:])))-H(Counter(s))
    j=Counter((ch,'i' if i==0 else 'f' if i==len(w)-1 else 'm') for w in ws if len(w)>2 for i,ch in enumerate(w)); a=Counter();b=Counter()
    for (x,y),v in j.items(): a[x]+=v;b[y]+=v
    f['rigidez']=H(a)+H(b)-H(j)
    # orden dentro de la linea: pares contiguos frente a barajar cada linea
    lines=[ws[i:i+LL] for i in range(0,len(ws),LL)]; P=lambda ls:[p for l in ls for p in zip(l,l[1:])]
    def m(ls):
        p=P(ls); n=len(p); return sum(x==y for x,y in p)/n,sum(ed1(x,y) for x,y in p)/n,H(Counter(x for x,_ in p))+H(Counter(y for _,y in p))-H(Counter(p))
    o=m(lines); r=random.Random(0); z=[m([r.sample(l,len(l)) for l in lines]) for _ in range(8)]; av=[sum(q[i] for q in z)/8 for i in range(3)]
    f['iguales']=(o[0]+.0005)/(av[0]+.0005); f['casi_ig']=(o[1]+.0005)/(av[1]+.0005); f['orden_bits']=o[2]-av[2]
    loc=Counter(); 
    f['casi_local']=av[1]/max(1e-4,(lambda q:sum(ed1(x,y) for x,y in zip(q,q[1:]))/(len(q)-1))(r.sample(ws,len(ws))))
    return f
def markov(k):
    r=random.Random(1); T=defaultdict(list)
    for w in VB:
        q='^'*k+w+'$'
        for i in range(k,len(q)): T[q[i-k:i]].append(q[i])
    o=[]
    while len(o)<N:
        s='^'*k; w=''
        while True:
            c=r.choice(T[s]); 
            if c=='$': break
            w+=c; s=(s+c)[-k:]
        o.append(w)
    return o
def unigram(): r=random.Random(2); return r.sample(VB,N)
def autocopia():
    r=random.Random(3); o=[w for w in VB[:60]]; sim=[('C','S'),('k','t'),('p','f'),('o','a'),('r','l'),('K','T'),('ii','i'),('ee','e'),('d','s')]; pre=['q','o','y','d','l','C','S','']; 
    while len(o)<N+60:
        back=int(r.expovariate(1/45))+1; w=o[-min(back,len(o))]; u=r.random()
        if u<.62:
            for _ in range(1+(r.random()<.35)):
                x=r.random()
                if x<.6: 
                    a,b=r.choice(sim); 
                    if r.random()<.5:a,b=b,a
                    if a in w: w=w.replace(a,b,1)
                elif x<.8 and len(w)>3: w=w[1:]
                elif len(w)<7: 
                    p=r.choice(pre); w=('qo'+w.lstrip('qo') if p=='q' else p+w if not w.startswith(p) else w)
        elif u<.68: w=r.choice(VB[:60])
        if len(w)>1: o.append(w)
    return o[60:]
def halves():
    a=Counter();b=Counter()
    for w in VB:
        if len(w)>=3: i=(len(w))//2; a[w[:i]]+=1;b[w[i:]]+=1
    return a,b
def tabla():   # rejilla tipo Rugg: tabla prefijo-medio-sufijo recorrida con una plantilla movil
    r=random.Random(4); pre,mid,suf=[],[],[]
    for w in r.sample(VB,40*36):
        m=re.match(r'^(qo|o|y|d|)(.*?)(y|dy|a?i*n|[ao][lr]|)$',w); pre.append(m[1]);mid.append(m[2]);suf.append(m[3])
    o=[]
    while len(o)<N:
        d1,d2=r.randrange(1440),r.randrange(1440)
        for i in range(r.randrange(1440),r.randrange(1440)+200):
            w=pre[i%1440]+mid[(i+d1)%1440]+suf[(i+d2)%1440]
            if w:o.append(w)
    return o
def verbosa(lang):  # inspirada en la cifra Naibbe: 1-2 letras claras -> una 'palabra'; varias tablas
    r=random.Random(5); txt=''.join(control(lang)); fr=[c for c,_ in Counter(txt).most_common()]
    a,b=halves(); A=[x for x,_ in a.most_common(len(fr)*5)];B=[x for x,_ in b.most_common(len(fr)*5)];U=[x for x,_ in Counter(VB).most_common(len(fr)*5)]
    # tabla t: letra de rango i -> elemento 5*i+t (letras frecuentes, trozos frecuentes)
    ix={c:i for i,c in enumerate(fr)}; W=[.4,.25,.15,.12,.08]; pick=lambda:r.choices(range(5),W)[0]; o=[];i=0
    while len(o)<N:
        if r.random()<.45: o.append(U[5*ix[txt[i]]+pick()]);i+=1
        else: o.append(A[5*ix[txt[i]]+pick()]+B[5*ix[txt[i+1]]+pick()]);i+=2
    return o
J={'VOYNICH B':lambda:VB,'VOYNICH A':lambda:VA,'VoyB barajado':unigram,'Markov-1':lambda:markov(1),'Markov-2':lambda:markov(2),'Autocopia':autocopia,'Tabla/rejilla':tabla,'Verbosa(Latin)':lambda:verbosa('Latin'),'Verbosa(Ital.)':lambda:verbosa('Italiano'),'Latin claro':lambda:control('Latin'),'Italiano claro':lambda:control('Italiano'),'Espanol claro':lambda:control('Espanol'),'Ingles medio':lambda:control('Ingles medio')}
def go(k): return k,feats(J[k]())
if __name__=='__main__':
    with Pool(4) as p: R=dict(p.map(go,J))
    ks=list(R['VOYNICH B']); print(f"{'':16s}"+' '.join(f'{k:>10}' for k in ks)+'   dist')
    ref=R['VOYNICH B']
    for n,f in R.items():
        d=[abs(f[k]-ref[k]) if k=='orden_bits' else abs(math.log(max(f[k],1e-3)/ref[k])) for k in ks]
        print(f'{n:16s}'+' '.join(f'{f[k]:10.3f}' for k in ks)+f'   {sum(d)/len(d):.2f}')
