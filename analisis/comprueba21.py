"""Intentos de tumbar la seccion 21 (posteriores al sello). Uso: marcas | palabras"""
import sys
if sys.argv[1:]==['palabras']:from corre21c import *
def _marcas():
    from marcas21 import CONJ,MAR,NC,estratos,referencia,con_ic,lor,tramos,ok,SECN,loci
    import numpy as np,math,re
    from collections import Counter,defaultdict
    rg=np.random.default_rng(11);Rf=referencia();E=estratos();A={**Rf,**E}
    print('1. Solo entre palabras de ch,sh (con o sin signo delante): parte con y-,t- | con d-,s- | desnudas')
    raiz=re.compile('([dsyt]?)[CS]')
    for k,e in A.items():
        def f(j):
            c=Counter(m[1] for x in e.values() for w in x[j] for m in [raiz.match(w)] if m);n=sum(c.values());N=sum(len(x[j]) for x in e.values());return f"n={n:4d} ({100*n/max(N,1):4.1f} % de las palabras) y,t {100*(c['y']+c['t'])/max(n,1):5.1f} % ({c['y']+c['t']}) d,s {100*(c['d']+c['s'])/max(n,1):5.1f} % desnudas {100*c['']/max(n,1):5.1f} %"
        print(f'   {k:16} borde {f(0)} || interior {f(2)}')
    print('2. Final: entre palabras acabables en -m (a,o + l,r,n.. o m, ly, ldy): parte en -m | en -ly,-ldy')
    cl=re.compile('.*[ao](l|r|i*n|m|ly|ldy|ry)$')
    for k,e in A.items():
        def f(j):
            W=[w for x in e.values() for w in x[j] if cl.match(w)];return f"n={len(W):4d} -m {100*np.mean([w[-1]=='m' for w in W]) if W else 0:5.1f} % -ly,-ldy {100*np.mean([CONJ['fin','a'](w) for w in W]) if W else 0:5.1f} %"
        print(f'   {k:16} borde {f(1)} || interior {f(2)}')
    print('3. Etiquetas con otras selecciones (razon e IC 90 %)')
    T=tramos()['etiqueta'];uno={(l['page'],l['ws'][0]) for l in T if len(l['ws'])==1}
    def var(nom,g):
        e2={}
        for k,(a,b,c) in E['etiqueta'].items():
            a,b=g(k,a,b)
            e2[k]=(a,b,c)
        o,B=con_ic(e2,CONJ,rg,300);print(f'   {nom:42}',' | '.join('%s %.2f (%.2f a %.2f)'%(('inicio corte','inicio pagina','final corte','final pagina')[i],math.exp(o[q]),*np.exp(np.nanpercentile(B[q],(5,95)))) for i,q in enumerate(CONJ)))
    var('todas',lambda k,a,b:(a,b));var('solo de una palabra',lambda k,a,b:([w for w in a if (k[1],w) in uno],[w for w in b if (k[1],w) in uno]))
    var('cada forma una vez por pagina',lambda k,a,b:(sorted(set(a)),sorted(set(b))))
    v1,v2=set(),set()
    def g(k,a,b):
        x=[w for w in a if w not in v1];y=[w for w in b if w not in v2];v1.update(x);v2.update(y);return sorted(set(x)),sorted(set(y))
    var('cada forma una vez en total',g)
    for s in('Zodiaco','Astro/Cosmo','Farmaceutica','Balnearia'):var('sin '+s,lambda k,a,b,s=s:([],[]) if k[0]==s else (a,b))
    print('4. Formas en -m mas comunes: etiquetas',Counter(w for x in E['etiqueta'].values() for w in x[1] if w[-1]=='m').most_common(12),'| fin de renglon',Counter(w for x in Rf['margen conocido'].values() for w in x[1] if w[-1]=='m').most_common(12))
    print('5. Primera letra de las etiquetas frente al interior de su seccion (%):',{c:(round(100*np.mean([w[0]==c for x in E['etiqueta'].values() for w in x[0]]),1),round(100*np.mean([w[0]==c for x in E['etiqueta'].values() for w in x[2]]),1)) for c in 'oqyCSdastlkp'})
def palabras():
    Z=pickle.load(open(INT+'pal21.pkl','rb'));rg=np.random.default_rng(12);print('1. Aciertos entre 1000: IC 95 % sin perder palabras (mitades de hojas al azar, corregido por tamaño)')
    H=[]
    for a,out,top,_ in Z:
        g=defaultdict(set);[g[o[1]].add(o[4]) for o in out if o[5]];H.append((sorted(g),g,{m:set(t) for m,t in top.items()}))
    def c(sel):
        o=np.zeros(len(MOD));t=0
        for (hs,g,tp),J in zip(H,sel):S=set().union(*(g[h] for h in J));t+=len(S);o+=[len(S&tp[m]) for m in MOD]
        return o,t
    o,t=c([h[0] for h in H]);L=[]
    for _ in range(1000):x,n=c([list(rg.permutation(h[0])[:len(h[0])//2]) for h in H]);L.append(x/n)
    L=np.array(L);C=L.mean(0)
    for a,b in CP2:
        i,j=MOD.index(a),MOD.index(b);d=(L[:,i]-L[:,j]);s=d.std();e=(o[i]-o[j])/t;print(f'   {NMO[a]} - {NMO[b]}: {t*e:+.0f} ({t*(e-1.96*s):.0f} a {t*(e+1.96*s):.0f}) de {t} formas nuevas')
    print('2. Parte de las palabras nuevas que cada modelo puede formar sin el escape:',{m:round(100*np.mean([o[7][i]>1e-9 for z in Z for o in z[1] if o[5]])) for i,m in enumerate(MOD)})
    print('3. Bits solo en las palabras nuevas que TODOS los modelos inventores (Piezas, un signo, Naibbe) pueden formar')
    F,B=bits(Z,True);nu=[o for v in 'AB' for k in range(3) for a,out,_,_ in Z if a==(v,k) for o in out if o[5]];ix=[i for i,x in enumerate(nu) if all(x[7][MOD.index(m)]>1e-9 for m in('Pt','P20','V1','Nt','N20'))];print('  ',len(ix),{m:round(-B[ix,i].mean(),2) for i,m in enumerate(MOD)})
    print('4. ¿Añade algo parecerse a una palabra conocida? Mezcla de Piezas y otro, pesos estimados fuera')
    for ot in('V1','P0','Nt'):
        R=[]
        for v in 'AB':
            D_={a[1]:[o for o in out if o[5]] for a,out,_,_ in Z if a[0]==v}
            for k in range(3):
                f=lambda S:np.array([[o[7][0],o[7][MOD.index(ot)],o[9]] for o in S]);w=em(f([o for j in D_ if j!=k for o in D_[j]]));R+=list(np.log2(f(D_[k])@w))
        R=np.array(R);print(f'   Piezas + {ot}: {-R.mean():.2f} bits frente a {-B[:,0].mean():.2f} de Piezas sola; peso de {ot} {w[1]:.2f}')
    print('5. Por variedad y parte: ventaja de Piezas (todos | parca) sobre un signo cambiado y sobre Naibbe con todas las tablas');h=0
    for v in 'AB':
        for k in range(3):n=sum(o[5] for a,out,_,_ in Z if a==(v,k) for o in out);b=B[h:h+n].mean(0);h+=n;print(f'   {v}{k} n={n}',' '.join(f'{b[MOD.index(a)]-b[MOD.index(c)]:+.2f}' for a in('Pt','P20') for c in('V1','Nt')))
    print('6. Largo de las nuevas',round(np.mean([len(x[4]) for x in nu]),2),'; ejemplos acertados por Piezas y por nadie mas',[w for w in Z[3][2]['Pt'] if w in {o[4] for o in Z[3][1]} and not any(w in Z[3][2][m] for m in('V1','Vm','Nt','N20'))][:15]);print('   sus fallos mas altos',[w for w in Z[3][2]['Pt'][:60] if w not in {o[4] for o in Z[3][1]}][:12])
if __name__=='__main__':{'marcas':_marcas,'palabras':palabras}[sys.argv[1]]()
