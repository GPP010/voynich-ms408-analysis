from voy import *; from collections import Counter,defaultdict; import random,math
import numpy as np
random.seed(2); rng=np.random.default_rng(2)
t,meta=load(); t=[x for x in t if '?' not in x.w]
P=[x for x in t if x.unit=='P']
def jsd(a,b):
    a=Counter(a);b=Counter(b);na=sum(a.values());nb=sum(b.values());r=0
    for k in set(a)|set(b):
        p=a[k]/na;q=b[k]/nb;m=(p+q)/2
        if p:r+=p*math.log2(p/m)/2
        if q:r+=q*math.log2(q/m)/2
    return r
G=defaultdict(list)
for x in P: 
    if x.lang!='-': G[(SEC[x.sec],x.lang)].append(x.w)
    elif x.sec in 'AC': G[(SEC[x.sec],'-')].append(x.w)
G={k:v for k,v in G.items() if len(v)>=700}
ks=sorted(G,key=lambda k:(k[1],k[0])); n=700
print('JSD de vocabulario, muestras de',n,'palabras (media de 30); diagonal = ruido de muestreo')
lab=[k[0][:7]+'-'+k[1] for k in ks]; print(' '*11+' '.join(f'{l:>10}' for l in lab))
for i,a in enumerate(ks):
    r=[]
    for j,b in enumerate(ks):
        d=[]
        for _ in range(30):
            if a==b:
                if len(G[a])<2*n: d=[float('nan')];break
                s=random.sample(G[a],2*n); d.append(jsd(s[:n],s[n:]))
            else: d.append(jsd(random.sample(G[a],n),random.sample(G[b],n)))
        r.append(np.mean(d))
    print(f'{lab[i]:>11}'+' '.join(f'{x:10.3f}' for x in r))
print('\nRasgos por seccion/lengua (% de palabras)')
F={'qo-':lambda w:w[:2]=='qo','-dy':lambda w:w[-2:]=='dy','-edy':lambda w:w[-3:]=='edy','cho/chol/chor':lambda w:w.startswith('cho'),'-aiin/-ain':lambda w:w.endswith('ain') or w.endswith('aiin'),'ok/ot-':lambda w:w[:2]in('ok','ot'),'-ol/-or':lambda w:w[-2:] in('ol','or'),'-al/-ar':lambda w:w[-2:] in('al','ar'),'daiin':lambda w:w=='daiin'}
GG=dict(G); GG[('Zod.anillos','-')]=[x.w for x in t if x.sec=='Z' and x.unit=='C']; GG[('Zod.rotulos','-')]=[x.w for x in t if x.sec=='Z' and x.unit=='L']
print(' '*16+' '.join(f'{f:>10}' for f in F))
for k,v in GG.items(): print(f'{k[0][:12]+"-"+k[1]:16s}'+' '.join(f'{100*sum(map(f,v))/len(v):10.1f}' for f in F.values()),len(v))
# paginas: escriba vs tema
pg=defaultdict(list)
for x in P: pg[x.page].append(x.w)
def unitv(p,voc):
    c=Counter(pg[p]); v=np.zeros(len(voc))
    for w,k in c.items():
        if w in voc: v[voc[w]]=math.sqrt(k/len(pg[p]))
    return v
def sep(g1,g2,name,nperm=2000):
    ps=g1+g2; voc={w:i for i,w in enumerate(set(w for p in ps for w in pg[p]))}
    M=np.array([unitv(p,voc) for p in ps]); S=M@M.T; y=np.array([0]*len(g1)+[1]*len(g2))
    def st(y):
        same=(y[:,None]==y[None]); np.fill_diagonal(same,False); d=(y[:,None]!=y[None]); return S[same].mean()-S[d].mean()
    o=st(y); pr=sum(st(rng.permutation(y))>=o for _ in range(nperm))
    print(f'{name}: {len(g1)} vs {len(g2)} pags, sim.dentro - sim.entre = {o:.4f}, p={(pr+1)/(nperm+1):.4f}')
big=lambda **k:[p for p in pg if len(pg[p])>=40 and all(meta[p].get(a)==b for a,b in k.items())]
print('\nPermutacion por paginas (tema con escriba fijo / escriba con tema fijo)')
sep(big(I='H',H='2'),big(I='B',H='2'),'Mano 2: Botanica vs Balnearia')
sep(big(I='H',H='3',L='B'),big(I='S',H='3',L='B'),'Mano 3 (B): Botanica vs Recetas')
sep(big(I='H',H='1'),big(I='P',H='1'),'Mano 1: Botanica vs Farmaceutica')
sep(big(I='H',H='2'),big(I='H',H='3',L='B'),'Botanica B: mano 2 vs mano 3')
sep(big(I='H',L='A'),big(I='H',L='B'),'Botanica: lengua A vs B')
# clasificador hoja-fuera: centroide mas cercano
def loo(groups,name):
    ps=[(p,g) for g,l in groups.items() for p in l]; voc={w:i for i,w in enumerate(set(w for p,_ in ps for w in pg[p]))}
    M=np.array([unitv(p,voc) for p,_ in ps]); y=np.array([g for _,g in ps]); ok=0; per=Counter();tot=Counter()
    for i in range(len(ps)):
        best=max(groups,key=lambda g:(lambda c:M[i]@c/np.linalg.norm(c))(M[(y==g)&(np.arange(len(ps))!=i)].mean(0)))
        ok+=best==y[i];per[y[i]]+=best==y[i];tot[y[i]]+=1
    print(name,f'{ok}/{len(ps)}',{g:f'{per[g]}/{tot[g]}' for g in groups},'mayoria',max(tot.values()))
loo({'BotA':big(I='H',L='A'),'BotB':big(I='H',L='B'),'Baln':big(I='B'),'Farm':big(I='P'),'Rec':big(I='S',L='B')},'Clasificador por vocabulario')
# proximidad fisica en Botanica A
H=big(I='H',L='A'); voc={w:i for i,w in enumerate(set(w for p in H for w in pg[p]))}; M=np.array([unitv(p,voc) for p in H]);S=M@M.T
fol=lambda p:re.match(r'f\d+',p)[0]
cat=defaultdict(list)
for i in range(len(H)):
    for j in range(i):
        a,b=meta[H[i]],meta[H[j]]
        k='misma hoja' if fol(H[i])==fol(H[j]) else 'mismo bifolio' if a['Q']==b['Q'] and a.get('B')==b.get('B') and a.get('F') is not None and False else 'mismo cuaderno' if a['Q']==b['Q'] else 'otro cuaderno'
        cat[k].append(S[i,j])
print('\nBotanica A, similitud media entre paginas:',{k:(round(np.mean(v),4),len(v)) for k,v in cat.items()})
