"""Partes 1 y 2 en el Voynich, tras sellar. Salidas: r43.txt (piezas) con argumento piezas; r44.txt (rotulos) con argumento rotulos"""
from piezas14 import *
from rotulos14 import *
def secs(v,s,dud='espacio'):
    d=defaultdict(list)
    for l in voynich(v,'todo',dud):
        if l['sec']==s:d[l['fold']]+=[w for w in l['ws'] if ok(w)]
    return dict(d)
def pal(S1,S0,corte):
    W,C1,C0=matriz(S1,S0);J,m=cod(W,corte);T=C1.sum()+C0.sum();y1=C1.sum(1)*T/2/C1.sum();y0=C0.sum(1)*T/2/C0.sum();b,b0=ajusta(J,m,y1,y0,2.,200);q=1/(1+np.exp(-(b0+b[J].sum(1))));n=C1.sum(1)+C0.sum(1);e=n*0;ob=C1.sum(1);ex=n*(q*C1.sum()/(q*C1.sum()+(1-q)*C0.sum()));z=(ob-ex)/np.sqrt(np.maximum(ex*(1-ex/n),.5));i=np.argsort(-abs(z))[:14];return ', '.join(f'{W[k]} {int(ob[k])}/{int(n[k]-ob[k])} (esp. {ex[k]:.0f})' for k in i)
if __name__=='__main__':
    if 'piezas' in sys.argv:
        print('E = bits por palabra que añade la palabra entera; nulo = 199 rejillas por secciones')
        with Pool(4) as p:
            for n,(v,a,b) in list(CON.items())+[('B mano3/mano2 Recetas/Balnearia (confunde mano)',('B','S3','B2'))]:
                for dud in('espacio','union'):
                    for cn in(('tercios','eva','mitades') if dud=='espacio' else('tercios',)):
                        z=prueba(secs(v,a,dud),secs(v,b,dud),cn,199 if n in CON else 59,p,1);print(f"{n:22} dudosos={dud:8}{cn:8} Ip {z['ob']['Ip']:.3f} (nulo {z['Ip0']:.3f}, c={z['c']}) It {z['ob']['It']:.3f} | E {z['E'][0]:+.4f} nulo {z['E'][1]:+.4f}±{z['E'][2]:.4f} p={z['E'][3]:.3f} | exclusivas {z['exc'][0]:.1f}% nulo {z['exc'][1]:.1f}±{z['exc'][2]:.1f} p={z['exc'][3]:.3f}",flush=True)
                print('   palabras que mas se apartan de sus piezas (1.a/2.a seccion):',pal(secs(v,a),secs(v,b),tercios))
    if 'rotulos' in sys.argv:
        r=random.Random(5);T=secs('A','P1');resto=Counter(w for v in 'AB' for l in voynich(v,'todo') if l['sec']!='P1' for w in l['ws'] if ok(w));t,_=load();LB={n:[compact(x.w) for x in t if x.sec=='P' and x.unit=='L' and x.sub==s and '?' not in x.w] for s,n in(('c','recipientes'),('f','plantas'))};todo=Counter(resto);[todo.update(q) for q in T.values()]
        for cn in('eva','tercios'):
            co=globals()[cn];tb=Tabla([w for q in T.values() for w in q],co);m=tb.saca(r,20000);tasa=np.mean([w not in todo for w in m]);print(f'\n== corte {cn}: la tabla de Farmaceutica da {100*tasa:.0f}% de palabras nuevas entre las de 5-8 signos; los parrafos (fuera de su pliego), {100*np.mean([todo[w]==Counter(T[k])[w] for k in T for w in T[k] if en(w)]):.0f}%')
            Z={n:analiza(T,resto,l,co) for n,l in LB.items()}
            for n,z in Z.items():
                x,y=z['ref'],z['lab'];g=np.random.default_rng(1);bs=[g.choice(y,len(y)).mean()-g.choice(x,len(x)).mean() for _ in range(4000)];k=len(y);from math import comb
                pb=sum(comb(z['n'],i)*tasa**i*(1-tasa)**(z['n']-i) for i in range(k,z['n']+1));print(f"{n}: nuevas {k}/{z['n']} (p frente a la tabla {pb:.3g}); puntuacion frente a {len(x)} palabras nuevas de parrafo: {z['d']:+.2f} desv. (IC 95 % {np.percentile(bs,2.5):+.2f} a {np.percentile(bs,97.5):+.2f}), p={pval(x,y,r):.4f}")
                for nom,c in(('prefijo',[0]),('centro',[1]),('final',[2]),('sin prefijo',[1,2])):q=analiza(T,resto,LB[n],co,c);print(f"     {nom:12} {q['d']:+.2f} p={pval(q['ref'],q['lab'],r):.4f}")
                pz=[Counter(co(w)[j] for q in T.values() for w in q) for j in range(3)];print('     con alguna pieza nunca vista en los parrafos:',sum(any(pz[j][x_]==0 for j,x_ in enumerate(co(w))) for w in z['nuevas']),'de',k,'| referencia (tabla de otros pliegos)','%.0f%%'%(100*np.mean([any(Counter()[0]==0 and not any(co(u)[j]==x_ for kk in T if kk!=f for u in T[kk]) for j,x_ in enumerate(co(w))) for f in T for w in sorted(set(T[f])) if en(w) and todo[w]==Counter(T[f])[w]])))
            a,b=Z['recipientes']['lab'],Z['plantas']['lab'];print(f'recipientes frente a plantas: {a.mean()-b.mean():+.2f} desv., p dos colas {2*min(pval(a,b,r),pval(b,a,r)):.3f}')
            pl=[w for w in LB['plantas']];tp=Tabla(pl,co);tt=Tabla([w for q in T.values() for w in q],co);nv=Z['recipientes']['nuevas'];print('recipientes nuevos: log2 P media con la tabla de rotulos de plantas %.1f, con la de parrafos %.1f'%(np.mean([tp(w) for w in nv]),np.mean([tt(w) for w in nv])));print('iniciales: recipientes',Counter(w[0] for w in nv).most_common(5),'plantas',Counter(w[0] for w in Z['plantas']['nuevas']).most_common(5),'parrafos nuevas',Counter(w[0] for f in T for w in set(T[f]) if en(w) and todo[w]==Counter(T[f])[w]).most_common(5))
