"""Seccion 24, posterior al sello. 'folios': el desempate quitando cada folio. 'uniones': de donde salen las sd, rk, rt del modelo."""
import sys
if sys.argv[1]=='folios':
    from prensa24 import *
    Z,J=base24();s=[q for q in Z if not q['dud']];X=senales(s,J);o,u,_,_=previsto(s,X);rg=np.random.default_rng(4);ps=sorted({q['p'] for q in s});T=trueques(s,o,rg);U=trueques(s,u,rg);_,B=contraste(s,o,rg,500);e=B[:,1].std();r=[]
    for f in [None]+ps:K=[p for p in ps if p!=f];b,bo=pend24(T,K)[1],pend24(U,K)[1];r.append((math.exp((b*b-(b-bo)**2)/(2*e*e)),f,round(b,2),round(bo,2)))
    print('todos: razon %.2f, pendiente prevista %.2f, propia %.2f'%(r[0][0],*r[0][2:]));z=sorted(r[1:],key=lambda x:x[0]);print('quitando un folio, razon distancia/habito de %.2f (sin %s, %.2f) a %.2f (sin %s, %.2f)'%(z[0][0],*z[0][1:3],z[-1][0],*z[-1][1:3]));print('folios que la suben de 1/3:',[(x[1],round(x[0],2)) for x in z if x[0]>1/3])
else:
    from modelo24 import *
    PP=['sd','rk','rt'];V=corpus('A')
    def cu(L):
        c=defaultdict(Counter);n=Counter()
        for l in L:
            for i,w in enumerate(l['ws']):
                if not ok(w):continue
                k='primera' if i==0 else 'ultima' if i==len(l['ws'])-1 else 'interior';n[k]+=1
                for p in PP:c[k][p]+=p in w
        return {k:{p:c[k][p] for p in PP} for k in n},dict(n)
    print('Voynich',cu(V),[w for l in V for w in l['ws'] if any(p in w for p in PP)][:20])
    for n,o in(('sin c',dict(c=0)),('con c',{})):L=sum((haz24('P','A',k,0,**o) for k in range(3)),[]);print(n,cu(L)[0],Counter(w for l in L for w in l['ws'] if 'sd' in w).most_common(8),Counter(w for l in L for w in l['ws'] if 'rk' in w).most_common(6))
