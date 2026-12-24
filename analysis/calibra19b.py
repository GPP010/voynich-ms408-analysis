"""Potencia de la prueba conjunta; y validez de la prueba 8 al quitar un pliego del Voynich; y comprobacion de que Naibbe se descifra igual con la capa y con el peso e+d"""
from duelo19 import *
from modelos13 import _P,_S
import marca19 as M
from calibra19 import N as TAM
def una(s):
    rg=np.random.default_rng(s);o=[];Z=M.zonas();H={}
    for z in M.ZON:
        h=defaultdict(list)
        for _,w,f,_,_,_ in M.casos(Z[z]):
            if not f:
                p,c=M.cola(w)
                if c in('l','r','in'):h[c].append(p)
                elif w.endswith('y'):h['y'].append(re.sub('e*d?y$','',w))
        H[z]=h
    for x,y in(('l','l'),('l','r'),('l','in'),('l','y')):
        P=[]
        for z in M.ZON:
            A,B=H[z][x],H[z][y];n,m=TAM[z]
            if x==y:q=rg.permutation(len(A));A,B=[A[i] for i in q[::2]],[A[i] for i in q[1::2]]
            P.append(([A[i] for i in rg.integers(0,len(A),n)],[B[i] for i in rg.integers(0,len(B),m)]))
        o.append(M.dictamen(*M.conjunta(P,rg,199)))
    return o
def quita(a):
    v,f=a;V=[[l for l in corpus(x) if (x,l['fold'])!=a] for x in 'AB'];return plano(V)
def descifra():
    r=random.Random(5);tx=nrm(letras('lat','B','B2',0));mo=[dict(n=8) for _ in range(500)];T=pmi(naibbe_orig(tx[:9000],random.Random(1),'B'));U=defaultdict(set);B=defaultdict(set)
    for k,g in COD.items():
        if k.startswith('unigram_'):U[compact(g)].add(k[-1])
    for t in TAB:
        for u in TAB:
            for a in 'abcdefghijklmnopqrstuvwxyz':
                for b in 'abcdefghijklmnopqrstuvwxyz':
                    p,s=_P[t,a],_S[u,b]
                    if p is not None and s is not None and p+s not in UNI and CAT[p+s]==1:B[compact(p+s)].add(a+b)
    for kw in(dict(),dict(ta=(.2,.1)),dict(ta=(.2,.1),ed=.28)):
        W=[w for l in naibbe19(mo,tx,r,BAR['B'],k=4,arr=1,T=T,**kw) for w in l];i=mal=amb=0
        for w in W:
            c=U.get(w,set())|B.get(w,set());amb+=len(c)>1;g=[x for x in c if tx.startswith(x,i)]
            if not g:mal+=1;break
            i+=len(max(g,key=len))
        print('descifrado',list(kw),'palabras',len(W),'errores',mal,'ambiguas %.1f%%'%(100*amb/len(W)),'| -m al cierre %.1f%% -ly %.1f%% ed %.1f%%'%(100*np.mean([W[j][-1]=='m' for j in range(7,len(W),8)]),100*np.mean([bool(LYx.search(W[j])) for j in range(7,len(W),8)]),100*np.mean(['ed' in w for w in W])))
if __name__=='__main__':
    J=[(v,f) for v in 'AB' for f in sorted({l['fold'] for l in corpus(v) if l['sec']!='S3'})]
    with Pool(8) as p:Z=p.map(una,range(80),chunksize=2);Q=p.map(quita,J,chunksize=2)
    for i,n in enumerate(('mismas (-l/-l)','-l/-r','-l/-in','-l/-y')):print('raices de',n,{k:f'{100*c/len(Z):.0f}%' for k,c in Counter(z[i] for z in Z).items()})
    P=pickle.load(open(INT+'ref19.pkl','rb'))['P'];h=[punt8(q,P) for q in Q];print('prueba 8 quitando un pliego: cumple %.0f%% de %d'%(100*np.mean(np.array(h)>=.75),len(h)));descifra()
