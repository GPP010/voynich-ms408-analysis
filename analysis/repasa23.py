"""Seccion 23, repaso de Currier A: que cambia al empezar y al acabar renglon, y que relacion hay entre espacio y pareja. Uso: repasa23.py a|b"""
import sys
from hueco23 import *
P=parrafos()
def lin(f):
    for p in P:
        if f(p):
            for l in p['L']:
                if len(l['ws'])>=4 and all(l['ws'][i]!='' for i in(0,-1)):yield p,l
if sys.argv[1]=='a':
    for n,f in(('A',lambda p:p['lang']=='A'),('A mano 1',lambda p:p['lang']=='A' and p['mano']=='1'),('A otras manos',lambda p:p['lang']=='A' and p['mano']!='1'),('B',lambda p:p['lang']=='B')):
        I=Counter();E=Counter();C=Counter();wi=Counter();we=Counter();wc=Counter();li=[];le=[];h=defaultdict(lambda:[Counter(),Counter()])
        for p,l in lin(f):
            ws=l['ws'];sp=l['sep'];m=[w for i,w in enumerate(ws[1:-1],1) if ok(w) and sp[i]!='|' and sp[i+1]!='|']
            wi.update(m);I.update(w[-1] for w in m);li+=map(len,m);h[p['hoja']][0].update(w[-1] for w in m)
            if ok(ws[-1]) and not l['fin']:we[ws[-1]]+=1;E[ws[-1][-1]]+=1;le.append(len(ws[-1]));h[p['hoja']][1][ws[-1][-1]]+=1
            if ok(ws[0]) and not l['ini']:wc[ws[0]]+=1
        ni,ne,nc=sum(I.values()),sum(E.values()),sum(wc.values());rg=np.random.default_rng(1);K=list(h);J=rg.integers(0,len(K),(500,len(K)));
        def d(c,idx=None):
            a=np.array([[h[k][0][c],sum(h[k][0].values()),h[k][1][c],sum(h[k][1].values())] for k in K],float);z=a.sum(0) if idx is None else a[idx].sum(1);z=np.atleast_2d(z);return 100*(z[:,2]/z[:,3]-z[:,0]/z[:,1])
        print(f'\n== {n}: finales de renglon {ne}, hojas {len(K)}; largo medio interior {np.mean(li):.2f} y al acabar {np.mean(le):.2f}');print('  ultimo signo, puntos frente al interior:',' | '.join(f"-{c} {d(c)[0]:+.1f} ({np.percentile(d(c,J),2.5):+.1f} a {np.percentile(d(c,J),97.5):+.1f})" for c in 'lrnymdso'))
        g=lambda W,N:sorted(((W[w]-N*wi[w]/ni,w,W[w],round(N*wi[w]/ni,1)) for w in set(W)|set(wi)),reverse=True)
        a=g(we,ne);print('  ganan al acabar',[(w,x,e) for _,w,x,e in a[:14]]);print('  pierden',[(w,x,e) for _,w,x,e in a[::-1][:12]])
        a=g(wc,nc);print('  ganan al empezar',[(w,x,e) for _,w,x,e in a[:14]]);print('  pierden',[(w,x,e) for _,w,x,e in a[::-1][:10]])
        # ¿pierde -l,-r lo que gana -m? mismas palabras sin el final
        R=re.compile('[lrnm]$');b=lambda W,N:Counter({c:sum(x for w,x in W.items() if re.search('[ao]'+c+'$',w)) for c in 'lrm'});print('  tras a,o: l,r,m interior',{c:round(100*x/ni,1) for c,x in b(wi,ni).items()},'al acabar',{c:round(100*x/ne,1) for c,x in b(we,ne).items()},'| -iin,-in interior %.1f al acabar %.1f'%tuple(100*sum(x for w,x in W.items() if re.search('i+n$',w))/N for W,N in((wi,ni),(we,ne))))
