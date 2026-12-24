"""Ataque por sustitucion con controles positivos (textos reales cifrados) y negativos (Voynich con letras barajadas en cada palabra)."""
from voy import *; from collections import Counter; import random,math,sys,time
import numpy as np
AL='abcdefghijklmnopqrstuvwxyz'; SP=26
def enc(ws): 
    return np.array([SP]+[c for w in ws for c in [ord(x)-97 for x in w]+[SP]])
class LM:
    def __init__(s,ws):
        a=enc(ws); T=np.full((27,27,27),0.02); np.add.at(T,(a[:-2],a[1:-1],a[2:]),1)
        B=T.sum(2,keepdims=True); bi=T.sum(0)+.1; bi/=bi.sum(1,keepdims=True)
        s.L=np.log2((T+2*bi[None])/(B+2)); s.uni=np.bincount(a,minlength=27)[:26]/ (a!=SP).sum()
        c=Counter(ws); s.dic={w for w,k in c.items() if len(w)>=4}
def solve(cw,lm,rng,homo,restarts=6,iters=9000):
    sy=[c for c,_ in Counter(''.join(cw)).most_common()]; ix={c:i for i,c in enumerate(sy)}; n=len(sy)
    a=np.array([n]+[z for w in cw for z in [ix[c] for c in w]+[n]])
    tri,cnt=np.unique(np.stack([a[:-2],a[1:-1],a[2:]]),axis=1,return_counts=True); N=cnt.sum()
    freq=np.bincount(a,minlength=n+1)[:n]; order=np.argsort(-lm.uni); best=(-9e9,None)
    # triples por simbolo para actualizar rapido
    has=[np.where((tri==i).any(0))[0] for i in range(n)]
    for r in range(restarts):
        if homo: m=np.append(rng.choice(26,n,p=(lm.uni+1e-3)/(lm.uni+1e-3).sum()),SP)
        else:
            m=np.append((list(order)+[int(x) for x in rng.integers(0,26,40)])[:n],SP)
            for _ in range(3*r): i,j=rng.integers(0,min(n,26),2); m[i],m[j]=m[j],m[i]
        f=lambda m,ii: (cnt[ii]*lm.L[m[tri[0,ii]],m[tri[1,ii]],m[tri[2,ii]]]).sum()
        allii=np.arange(tri.shape[1]); cur=f(m,allii); 
        for k in range(iters):
            T=0.02*N*(1-k/iters)**2*0.05+1e-9; m2=m.copy()
            i=int(rng.integers(n))
            if homo and rng.random()<.6: m2[i]=rng.integers(26); ii=has[i]
            else:
                j=int(rng.integers(n)); 
                if i==j: continue
                if not homo and rng.random()<.3:  # letra no usada
                    fr=[x for x in range(26) if x not in set(m[:n])]
                    if fr: m2[i]=fr[int(rng.integers(len(fr)))]; ii=has[i]
                    else: m2[i],m2[j]=m[j],m[i]; ii=np.union1d(has[i],has[j])
                else: m2[i],m2[j]=m[j],m[i]; ii=np.union1d(has[i],has[j])
            d=f(m2,ii)-f(m,ii)
            if d>0 or rng.random()<math.exp(d/T): m=m2;cur+=d
        if cur>best[0]: best=(cur,m.copy())
    m=best[1]; dec=[''.join(AL[m[ix[c]]] for c in w) for w in cw]
    return best[0]/N,dec
def dicrate(ws,lm): 
    l=[w for w in ws if len(w)>=4]; return sum(w in lm.dic for w in l)/max(1,len(l))
def cipher(ws,rng,homo=0):
    p=rng.permutation(26); sym=[chr(0x100+i) for i in range(26+homo)]; base={AL[i]:[sym[p[i]]] for i in range(26)}
    if homo:
        for i,(c,_) in enumerate(Counter(''.join(ws)).most_common(homo)): base[c].append(sym[26+i])
    return [''.join(base[c][int(rng.integers(len(base[c])))] for c in w) for w in ws]
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); random.seed(0)
    t,meta=load(); N=4000
    A=[x.w for x in t if x.unit=='P' and x.lang=='A' and x.sec=='H' and '?' not in x.w][:N]
    B=[x.w for x in t if x.unit=='P' and x.lang=='B' and x.sec in 'SB' and '?' not in x.w][:N]
    novow=lambda ws:[v for v in (re.sub('[aeiou]','',w) for w in ws) if v]
    def merge(ws,k):   # cifra 'verbosa': fusiona los k pares de simbolos mas frecuentes
        ws=[list(w) for w in ws]; code=0x400
        for _ in range(k):
            c=Counter(p for w in ws for p in zip(w,w[1:])); p=c.most_common(1)[0][0]; s=chr(code); code+=1; o=[]
            for w in ws:
                q=[];i=0
                while i<len(w):
                    if i+1<len(w) and (w[i],w[i+1])==p: q.append(s);i+=2
                    else: q.append(w[i]);i+=1
                o.append(q)
            ws=o
        c=Counter(x for w in ws for x in w); keep={x for x,_ in c.most_common(45)}
        return [''.join(x for x in w if x in keep) or 'o' for w in ws]
    sh=lambda ws:[''.join(random.sample(w,len(w))) for w in ws]
    jobs={}
    for nm,X in (('VoyA',A),('VoyB',B)):
        C=[compact(w) for w in X]; jobs[nm]=C; jobs[nm+' al reves']=[w[::-1] for w in C]; jobs[nm+' verboso12']=merge(C,12); jobs[nm+' verboso25']=merge(C,25); jobs['(neg) '+nm+' barajado']=sh(C)
    print(f"{'texto cifrado':26s} {'clave':6s} {'lengua':13s} bits/letra  dicc(>=4)  muestra")
    for lang in FILES:
        full=control(lang); test=full[:N]; train=full[N:]
        for mode,f in (('normal',lambda x:x),('sin vocales',novow)):
            lm=LM(f(train)); 
            tt=f(test); a=enc(tt); nat=lm.L[a[:-2],a[1:-1],a[2:]].mean()
            print(f"--- {lang} {mode}: texto claro real {-nat:.2f} bits, dicc {dicrate(tt,lm):.2f}")
            js={'(pos) cifra simple':(cipher(tt,rng),0),'(pos) cifra homofona':(cipher(tt,rng,12),1)}
            for k,v in jobs.items():
                if mode=='sin vocales' and ('verboso' in k or 'reves' in k): continue
                js[k]=(v,1 if len(set(''.join(v)))>26 or 'verboso' in k else 0)
            for k,(cw,h) in js.items():
                s,d=solve(cw,lm,rng,h,restarts=5 if not h else 6,iters=7000 if not h else 12000)
                print(f"{k:26s} {'homof' if h else 'simple':6s} {lang:13s} {-s:6.2f}     {dicrate(d,lm):.2f}      {' '.join(d[:9])}",flush=True)
