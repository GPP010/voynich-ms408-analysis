"""-m en la mano 2: descomposicion de la caida y que forma gana el cierre en Balnearia (buscada en media Balnearia, comprobada en la otra)"""
from corre18 import *
G=nombre();T=re.compile('a(m|l|r|i*n)$')
def pag(L):
    g=defaultdict(list);[g[l['page']].append(l) for l in L if len(l['ws'])>=3 and ok(l['ws'][-1])];return g
def par(L):
    f=[l['ws'][-1] for l in L];i=[w for l in L for w in l['ws'][1:-1] if ok(w)];a=np.mean([bool(T.search(w)) for w in f]);b=np.mean([bool(T.search(w)) for w in i]);m=np.mean([w.endswith('am') for w in f]);return np.log([b,a/b,m/a])
def dos(L1,L2):d=par(L2)-par(L1);return np.r_[d,d.sum(),d/d.sum()]
rg=np.random.default_rng(0);A,B=pag(junta(G['Bot2'])),pag(junta(G['Baln']));re_=lambda g:sum((g[k] for k in rg.choice(list(g),len(g))),[]);j=lambda g:sum(g.values(),[])
o=dos(j(A),j(B));Z=np.array([dos(re_(A),re_(B)) for _ in range(600)]);print('caida de -am al cierre, Bot2 -> Balnearia (log):');[print(f'  {n}: {o[i]:.2f} ({np.percentile(Z[:,i],5):.2f} a {np.percentile(Z[:,i],95):.2f}); parte {o[i+4]:.2f} ({np.percentile(Z[:,i+4],5):.2f} a {np.percentile(Z[:,i+4],95):.2f})' if i<3 else f'  {n}: {o[i]:.2f}') for i,n in enumerate(('menos palabras en a+consonante en general','dejan de concentrarse al cierre','menos -m entre ellas','total'))]
# formas de cierre: dos ultimos signos
def tasa(L,k):return 100*np.mean([l['ws'][-1].endswith(k) for l in L]),100*np.mean([w.endswith(k) for l in L for w in l['ws'][1:-1] if ok(w)])
H=sorted({x['u'][0] for x in G['Baln']});E=[l for u in G['Baln'] if u['u'][0] in H[::2] for l in u['L'] if len(l['ws'])>=3 and ok(l['ws'][-1])];V=[l for u in G['Baln'] if u['u'][0] in H[1::2] for l in u['L'] if len(l['ws'])>=3 and ok(l['ws'][-1])];K=Counter(l['ws'][-1][-2:] for l in E)
print('hojas de busqueda',H[::2],'de comprobacion',H[1::2]);c=[]
for k,n in K.items():
    if n<8:continue
    a,b=tasa(E,k),tasa(j(A),k);c.append(((a[0]-a[1])-(b[0]-b[1]),k))
for d,k in sorted(c,reverse=True)[:6]+sorted(c)[:3]:
    print(f'  -{k}: exceso al cierre frente a Bot. B, busqueda {d:+.1f} puntos; comprobacion {(tasa(V,k)[0]-tasa(V,k)[1])-(tasa(j(A),k)[0]-tasa(j(A),k)[1]):+.1f}; cierre/interior '+' '.join(f'{n} {"%.1f/%.1f"%tasa(L,k)}' for n,L in(('Baln',E+V),('Bot2',j(A)),('Rec',[l for l in junta(G["Rec"]) if len(l["ws"])>=3]),('f58',[l for l in junta(G["f58"]) if len(l["ws"])>=3]),('O-S',[l for l in junta(G["O-S"]) if len(l["ws"])>=3]),('A-G',[l for l in junta(G["A-G"]) if len(l["ws"])>=3]))))
LY=lambda w:bool(re.search('ld?y$',w))
print('l(d)y al cierre / interior por pagina de Balnearia:',' '.join(f"{p}:{sum(LY(l['ws'][-1]) for l in L)}/{len(L)}" for p,L in B.items()))
for n,L in(('Baln',j(B)),('Bot2',j(A)),('Rec',[l for l in junta(G['Rec']) if len(l['ws'])>=3]),('Q2',[l for l in junta(G['Q2']) if len(l['ws'])>=3]),('N1',[l for u in unidades() if u['blo']=='B:Texto2' for l in u['L'] if len(l['ws'])>=3]),('A-G',[l for l in junta(G['A-G']) if len(l['ws'])>=3])):print(f"  {n}: -ly/-ldy cierre {100*np.mean([LY(l['ws'][-1]) for l in L]):.1f} % interior {100*np.mean([LY(w) for l in L for w in l['ws'][1:-1] if ok(w)]):.1f} %; -m + -l(d)y cierre {100*np.mean([LY(l['ws'][-1]) or l['ws'][-1][-1:]=='m' for l in L]):.1f}")
Bl=[l for l in j(B)];x=np.array([LY(l['ws'][-1]) for l in Bl]);print('longitud media de la ultima palabra: Baln -l(d)y %.1f, otras %.1f'%(np.mean([len(l['ws'][-1]) for l in np.array(Bl,object)[x]]),np.mean([len(l['ws'][-1]) for l in np.array(Bl,object)[~x]])))
