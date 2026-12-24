"""Comprobacion del relevo -m / -l(d)y al cierre: remuestreo por paginas, permutacion dentro del renglon, maquetacion y espacios dudosos"""
from corre18 import *
import pickle
G=nombre();G['N1']=[u for u in unidades() if u['blo']=='B:Texto2'];LY=lambda w:bool(re.search('ld?y$',w));M=lambda w:w[-1]=='m';rg=np.random.default_rng(5)
def pag(b):
    g=defaultdict(list)
    for l in junta(G[b]):
        if len(l['ws'])>=3 and ok(l['ws'][-1]):g[l['page']].append(l)
    return g
def ex(L):
    f=[l['ws'][-1] for l in L];i=[w for l in L for w in l['ws'][1:-1] if ok(w)];r=[100*np.mean([c(w) for w in q]) for c in(M,LY) for q in(f,i)];return np.array([r[0]-r[1],r[2]-r[3],r[0]-r[1]+r[2]-r[3],r[0],r[2]])
S={}
for b in('Bot2','Baln','Q2','Rec','N1','f58','O-S','A-G'):
    g=pag(b);K=list(g);S[b]=(ex(sum(g.values(),[])),np.array([ex(sum((g[K[i]] for i in rg.integers(0,len(K),len(K))),[])) for _ in range(500)]));o,z=S[b];print(f'{b:5s} exceso al cierre sobre el interior: -m {o[0]:.1f}  -l(d)y {o[1]:.1f} ({np.percentile(z[:,1],5):.1f} a {np.percentile(z[:,1],95):.1f})  suma {o[2]:.1f} ({np.percentile(z[:,2],5):.1f} a {np.percentile(z[:,2],95):.1f})   cierre bruto {o[3]:.1f} / {o[4]:.1f}')
d=S['Baln'][1]-S['Bot2'][1];o=S['Baln'][0]-S['Bot2'][0];print('Balnearia - Botanica B:',' '.join(f'{n} {o[i]:+.1f} ({np.percentile(d[:,i],5):+.1f} a {np.percentile(d[:,i],95):+.1f})' for i,n in enumerate(('-m','-l(d)y','suma'))))
V=[l for p,L in pag('Baln').items() for l in L if l['hoja'] in('M2','M4')];a=sum(LY(l['ws'][-1]) for l in V);z=[sum(LY(q[rg.integers(len(q))]) for q in ([w for w in l['ws'][1:] if ok(w)] for l in V)) for _ in range(2000)];print(f'hojas de comprobacion M2 y M4: {a} cierres en -l(d)y de {len(V)}; si la palabra se elige al azar en el renglon {np.mean(z):.1f}, maximo {max(z)}')
L=sum(pag('Baln').values(),[]);x=np.array([LY(l['ws'][-1]) for l in L]);print('espacio dudoso delante de la ultima: -l(d)y %.0f%%, otras %.0f%%'%(100*np.mean([l['sep'][-1]==',' for l,q in zip(L,x) if q]),100*np.mean([l['sep'][-1]==',' for l,q in zip(L,x) if not q])));W=Counter(l['ws'][-1] for l,q in zip(L,x) if q);print(W.most_common(12))
O=[o for o in lin_m() if o['b']];y=np.array([LY(o['w']) for o in O]);g=np.array([o['g'] for o in O]);print('Balnearia, -l(d)y por largo del renglon:',' '.join(f'{lo}-{hi}:{100*y[(g>=lo)&(g<hi)].mean():.0f}%' for lo,hi in((0,25),(25,35),(35,45),(45,99))),'| ultima del parrafo %.0f%% otras %.0f%%'%(100*y[[o['fin'] for o in O]].mean(),100*y[[not o['fin'] for o in O]].mean()))
Z=pickle.load(open('intermedios/cal18.pkl','rb'));t=np.array([z[3][IG['al']] for z in Z if z[0]=='M3B' and z[1] in('borra','difusa')]);print('theta de -al en hojas simuladas sin sustitucion: p99 %.2f, parte >=0,37: %.4f'%(np.percentile(t,99),(t>=.37).mean()));n=Counter(z[4]>1.75 for z in Z if z[0]=='M3B' and z[1]!='borra')
pickle.dump({b:S[b][0] for b in S},open('intermedios/cierre18.pkl','wb'))
