"""DESCRIPTIVO: rasgos fisicos de la mano 1 en folios ya medidos. Alto = franja del cuerpo de la letra; ancho = tinta de cada signo en esa franja. Salida r58.txt"""
import pickle,numpy as np
from collections import defaultdict
P=('f1r','f1v','f8r','f21v','f56r','f99r','f99v');T=defaultdict(lambda:defaultdict(list));ESP=defaultdict(lambda:defaultdict(list));H={};W=defaultdict(list)
for f in('intermedios/hu.pkl','intermedios/l2/hu.pkl'):
    R,J=pickle.load(open(f,'rb'))[:2]
    for q in J:
        if q['p'] not in P:continue
        H[q['p']]=q['H'];W[q['p']].append(q['W'])
        if q['e'] in(1,2) and not q['malo'] and np.isfinite(q['Dnuc']):ESP[q['p']]['todos'].append((q['n'],q['Dnuc'],q['Dnuc']/q['W']));ESP[q['p']][q['a']+q['b']].append((q['n'],q['Dnuc'],q['Dnuc']/q['W']))
        if q['e']==0 and not q['malo'] and np.isfinite(q['Dnuc']):ESP[q['p']]['intra'].append((q['n'],q['Dnuc'],q['Dnuc']/q['W']))
    for u in R:
        if u['p'] in P:
            for g,a in zip(u['G'],u['an']):
                if a>3:T[u['p']][g].append((u['n'],a))
rg=np.random.default_rng(0)
def ic(z):
    """media e IC95 remuestreando renglones"""
    if len(z)<3:return f"{np.mean([x[1] for x in z]):.2f} (n={len(z)})" if z else '-'
    L=defaultdict(list);[L[a].append(b) for a,b in z];K=list(L.values());m=[np.mean(np.concatenate([K[i] for i in rg.integers(0,len(K),len(K))])) for _ in range(1000)];return f"{np.mean([x[1] for x in z]):.2f} [{np.percentile(m,2.5):.2f}-{np.percentile(m,97.5):.2f}]"
print('folio | alto px | ancho signo px | ancho/alto por signo a,o,y,d,C (media de razones) | espacio/alto | espacio en anchos de signo | separacion dentro de palabra | y|k | y|o (anchos)')
RZ={}
for p in P:
    h=H[p];r=[(n,a/h) for g in 'aoydC' for n,a in T[p][g]];e=ESP[p];RZ[p]=(np.mean([np.mean([a for _,a in T[p][g]])/h for g in 'aoydC']),np.mean([x[2] for x in e['todos']]),np.mean([x[1]/h for x in e['todos']]),np.mean([x[2] for x in e['intra']]))
    print(p,h,'%.1f'%np.median(W[p]),'%.2f'%RZ[p][0],{g:'%.2f'%(np.mean([a for _,a in T[p][g]])/h) for g in 'aoydC'},ic([(n,d/h) for n,d,_ in e['todos']]),ic([(n,x) for n,_,x in e['todos']]),ic([(n,x) for n,_,x in e['intra']]),'yk',ic([(n,x) for n,_,x in e['yk']]),len(e['yk']),'yo',ic([(n,x) for n,_,x in e['yo']]),len(e['yo']),sep=' | ')
for i,nm in enumerate(('ancho/alto','espacio (anchos)','espacio/alto','separacion interna (anchos)')):a=[RZ[p][i] for p in P[:5]];b=[RZ[p][i] for p in P[5:]];print(f"{nm}: A-G {min(a):.2f} a {max(a):.2f} (media {np.mean(a):.2f}) | 99r {b[0]:.2f}, 99v {b[1]:.2f}")
pickle.dump(RZ,open('intermedios/fis16.pkl','wb'))
