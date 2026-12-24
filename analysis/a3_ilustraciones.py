from voy import *; from collections import Counter,defaultdict; import random,math
import numpy as np
random.seed(3); rng=np.random.default_rng(3)
t,meta=load(); t=[x for x in t if '?' not in x.w]
P=[x for x in t if x.unit=='P']
pg=defaultdict(list)
for x in P:
    if not x.parstart and x.pos>0 and x.pos<x.n-1: pg[x.page].append(x.w)   # sin 1a linea de parrafo ni bordes de linea
K=40
big=lambda **k:[p for p in pg if len(pg[p])>=K and all(meta[p].get(a)==b for a,b in k.items())]
def sep(g1,g2,name,reps=15,nperm=1000):
    ps=g1+g2; y=np.array([0]*len(g1)+[1]*len(g2)); S=0
    voc={w:i for i,w in enumerate(set(w for p in ps for w in pg[p]))}
    for _ in range(reps):
        M=np.zeros((len(ps),len(voc)))
        for i,p in enumerate(ps):
            for w,c in Counter(random.sample(pg[p],K)).items(): M[i,voc[w]]=math.sqrt(c/K)
        S=S+M@M.T/reps
    def st(y):
        same=(y[:,None]==y[None]);d=~same;same=same.copy();np.fill_diagonal(same,False)
        # media de (dentro g1, dentro g2) para no ponderar por tamano
        a=S[np.ix_(y==0,y==0)];b=S[np.ix_(y==1,y==1)];f=lambda m:(m.sum()-np.trace(m))/(len(m)*(len(m)-1))
        return (f(a)+f(b))/2-S[d].mean()
    o=st(y); pr=sum(st(rng.permutation(y))>=o for _ in range(nperm))
    print(f'{name}: {len(g1)} vs {len(g2)}, dif={o:.4f}, p={(pr+1)/(nperm+1):.4f}')
print(f'Permutacion corregida: {K} palabras por pagina, solo interior de linea')
sep(big(I='H',H='2'),big(I='B',H='2'),'Mano 2: Botanica vs Balnearia')
sep(big(I='H',H='3',L='B'),big(I='S',H='3',L='B'),'Mano 3: Botanica vs Recetas')
sep(big(I='H',H='1'),big(I='P',H='1'),'Mano 1: Botanica vs Farmaceutica')
sep(big(I='H',H='2'),big(I='H',H='3',L='B'),'Botanica B: mano 2 vs mano 3')
sep(big(I='H',L='A'),big(I='H',L='B'),'Botanica: A vs B')
sep(big(I='B',H='2'),big(I='S',H='3',L='B'),'B: Balnearia(m2) vs Recetas(m3)')
# palabras caracteristicas con escriba fijo (log-odds con prior)
def key(a,b,n=10):
    a=Counter(a);b=Counter(b);na=sum(a.values());nb=sum(b.values());T=a+b;N=na+nb;z={}
    for w,c in T.items():
        if c<8: continue
        pa=a[w]+100*c/N;pb=b[w]+100*c/N
        z[w]=(math.log(pa/(na+100-pa))-math.log(pb/(nb+100-pb)))/math.sqrt(1/pa+1/pb)
    s=sorted(z,key=z.get); f=lambda w:f'{w}({a[w]}/{b[w]})'
    return [f(w) for w in s[::-1][:n]],[f(w) for w in s[:n]]
W=lambda **k:[w for p in pg if all(meta[p].get(a)==b for a,b in k.items()) for w in pg[p]]
print('\nPalabras caracteristicas a mano fija')
for n,a,b in [('Mano2 Bot|Baln',W(I='H',H='2'),W(I='B',H='2')),('Mano1 Bot|Farm',W(I='H',H='1'),W(I='P',H='1'))]:
    x,y=key(a,b);print(n,'\n  +',*x,'\n  -',*y)
# primera palabra de las paginas botanicas: nombre de planta?
seen={}
allc=Counter(x.w for x in t)
def degal(w): return re.sub(r'^[ptkf]','',w)
def fw(sel):
    d={}
    for x in P:
        if x.parstart and x.pos==0 and sel(x): d.setdefault((x.page,x.line),x.w)
    return d
bot={};
for x in P:
    if x.sec=='H' and x.parstart and x.pos==0 and x.page not in bot: bot[x.page]=x.w
otros=[x.w for x in P if x.sec!='H' and x.parstart and x.pos==0]
hap=lambda l:sum(allc[w]==1 for w in l)/len(l)
lineini=[x.w for x in P if not x.parstart and x.pos==0]; second=[x.w for x in P if x.sec=='H' and x.parstart and x.pos==1]
gen=[x.w for x in P if not x.parstart and x.pos>0]
print(f'\nPalabras unicas (1 aparicion): 1a palabra de pag. botanica {hap(list(bot.values())):.2f} (n={len(bot)}); 1a de parrafo en otras secciones {hap(otros):.2f} (n={len(otros)}); 2a palabra {hap(second):.2f}; inicio de linea {hap(lineini):.2f}; interior {hap(gen):.2f}')
ini=Counter(w[0] for w in bot.values()); print('letra inicial de pag. botanica',ini.most_common(6))
d=[degal(w) for w in bot.values()]; print('tras quitar la gallow inicial, existe como otra palabra:',sum(allc[w]>0 for w in d)/len(d),' (parrafos no botanicos:',sum(allc[degal(w)]>0 for w in otros)/len(otros),')')
print('ejemplos',list(bot.items())[:14])
# rotulos farmaceuticos en paginas botanicas
def labs(sec,sub): return [x.w for x in t if x.sec==sec and x.unit=='L' and x.sub==sub and len(x.w)>=4]
herb=defaultdict(set)
for x in P:
    if x.sec=='H': herb[x.w].add(x.page)
hc=set(herb)
print('\nRotulos: % que aparece en texto botanico / en el resto del texto corrido / unico')
rest=set(x.w for x in P if x.sec!='H'); 
sets={'Farm: fragmentos de planta':labs('P','f'),'Farm: recipientes':labs('P','c'),'Zodiaco':labs('Z','z'),'Estrellas':labs('A','s'),'Ninfas/tubos':labs('B','n')+labs('B','t')}
for n,l in sets.items():
    print(f'{n:28s} n={len(l)} bot={np.mean([w in hc for w in l]):.2f} resto={np.mean([w in rest for w in l]):.2f} unico={hap(l):.2f} o-inicial={np.mean([w[0]=="o" for w in l]):.2f}')
pf=[x.w for x in P if x.sec=='P' and len(x.w)>=4]
print(f'{"(control) texto farm.":28s} n={len(pf)} bot={np.mean([w in hc for w in pf]):.2f} resto={np.mean([w in rest-set(pf)|set(w for w in pf if allc[w]>1) for w in pf]):.2f} unico={hap(pf):.2f} o-inicial={np.mean([w[0]=="o" for w in pf]):.2f}')
l=[w for w in set(sets['Farm: fragmentos de planta']) if w in herb and len(herb[w])<=2]
print('rotulos de planta que salen en solo 1-2 paginas botanicas:',[(w,sorted(herb[w])) for w in l])
print('rotulos repetidos en fragmentos:',[(w,c) for w,c in Counter(sets['Farm: fragmentos de planta']).most_common(8) if c>1])
z=sets['Zodiaco'];print('zodiaco mas repetidos',Counter(z).most_common(10),'distintos',len(set(z)))
# rotulos zodiacales por signo: solapamiento
zp=defaultdict(set)
for x in t:
    if x.sec=='Z' and x.unit=='L': zp[x.page].add(x.w)
print({p:len(s) for p,s in zp.items()})
# concentracion tematica (Montemurro-Zanette simplificado): info palabra-pagina vs barajado, por bloque homogeneo
def info(seqs):
    N=sum(map(len,seqs)); c=Counter(w for s in seqs for w in s); r=0
    for s in seqs:
        for w,k in Counter(s).items(): r+=k/N*math.log2(k*N/(c[w]*len(s)))
    return r
def conc(ws,name,L=200):
    ws=ws[:6000]; seq=[ws[i:i+L] for i in range(0,len(ws)-L+1,L)]; o=info(seq); z=[]
    for _ in range(20): s=ws[:];random.shuffle(s); z.append(info([s[i:i+L] for i in range(0,len(s)-L+1,L)]))
    print(f'{name:16s} info palabra-bloque excedente = {o-np.mean(z):.3f} bits/palabra')
print('\nConcentracion de vocabulario (6000 palabras, bloques de 200)')
for n,k in [('Botanica A',dict(sec='H',lang='A')),('Balnearia B',dict(sec='B',lang='B')),('Recetas B',dict(sec='S',lang='B'))]:
    conc([x.w for x in P if x.sec==k['sec'] and x.lang==k['lang']],n)
for k in FILES: conc(control(k),k)
