"""Parte 1 sellada: el margen izquierdo"""
from margen20 import *
import pickle
if __name__=='__main__':
    T=tabla20();PT=partes20(T);S=pickle.load(open('intermedios/sims20.pkl','rb'));rg=np.random.default_rng(3);ob=prueba_resto(T,None,rg,PT);pf,zf=parecido(T,rg,60,PT,'familia');ps,zs_=parecido(T,rg,60,PT,'signo');r=indices(ob,S,rg)
    fm=lambda r:'poca potencia' if r is None else f"n={r['n']} kW {r['W']:.2f} ({r['icW'][0]:.2f} a {r['icW'][1]:.2f}) kO {r['O']:.2f} ({r['icO'][0]:.2f} a {r['icO'][1]:.2f}) sep {r['sep']:.1f}"
    print('== 1. ¿Signo añadido o palabras distintas?');print(' todo',fm(r),f'| parecido familia {pf:.2f}, solo las que llevan signo {ps:.2f}');print('VEREDICTO:',dictamen20(r,pf))
    for z in ZON:print(f'  {z:5s}',fm(indices(ob,S,rg,lambda k:k[0]==z,300)),f'| parecido {zf[z]:.2f} / {zs_[z]:.2f}')
    for x in SG:print(f'  {x}-   ',fm(indices(ob,S,rg,lambda k:k[1]==x,300)))
    for n,q in(('mano 2',('Bot2','Baln','N1')),('mano 3',('Q2','Rec','f58')),('mano 1',('O-S','A-G'))):print(f'  {n}',fm(indices(ob,S,rg,lambda k:k[0] in q,300)))
    print('\n== Tasas (%): comienzo / interior; familia ch,sh,a con y sin signo')
    F,I,nf,ni=tasas(T)
    for z in ZON:f=lambda D,n,s:100*sum(v for (x,c),v in D[z].items() if (x is not None)==s)/n[z];print(f'  {z:5s} n={nf[z]} sin signo {f(F,nf,0):.0f}/{f(I,ni,0):.0f} con signo {f(F,nf,1):.0f}/{f(I,ni,1):.0f} suma {f(F,nf,0)+f(F,nf,1):.0f}/{f(I,ni,0)+f(I,ni,1):.0f} | '+' '.join(f'{x}-:{100*sum(F[z][x,c] for c in HU)/nf[z]:.0f}/{100*sum(I[z][x,c] for c in HU)/ni[z]:.0f}' for x in SG))
    print('\n== 2. ¿Que decide el signo?');C=casos_signo();C1=[c for c in C if c['parrafo']!='primera'];n=Counter(c['x'] for c in C1);H=-sum(v/len(C1)*math.log2(v/len(C1)) for v in n.values());print(f' n={len(C1)} (sin primeras de parrafo)',dict(n),f'entropia {H:.2f} bits de 2');RAS_=['clase','raiz','zona','parrafo','final_previo','signo_previo'];tod={}
    for q in [[a] for a in RAS_]+[['clase','zona'],RAS_]+[[b for b in RAS_ if b!=a] for a in RAS_]:o=np.mean([explica(C1,q,seed=s) for s in range(4)],0);tod[tuple(q)]=parte_explicada(C1,o,rg);print(f"  {'+'.join(q):62} explica {tod[tuple(q)][0]:5.1f} % ({tod[tuple(q)][1][0]:.1f} a {tod[tuple(q)][1][1]:.1f})")
    q=tod[tuple(RAS_)][0];print('VEREDICTO signo:','ELECCION EN GRAN PARTE LIBRE' if q<20 else 'LO DECIDEN LOS MOTIVOS MEDIDOS' if q>=50 else 'DECIDIDO SOLO EN PARTE','| cuentan por si solos:',[a for a in RAS_ if tod[(a,)][0]>=5 and tod[(a,)][1][0]>0])
    print(' signo x clase (casos):',{c:dict(Counter(x['x'] for x in C1 if x['clase']==c)) for c in HU});print(' signo x zona (%):',{z:{x:round(100*np.mean([c['x']==x for c in C1 if c['z']==z])) for x in SG} for z in ZON})
    print('\n== 3. ¿Tambien despues de un dibujo? (0 = como el interior, 1 = como el margen)');co=lambda w:(lambda q:bool(q and q[0]=='x'))(tipo(w));si=lambda w:(lambda q:bool(q and q[0]=='h'))(tipo(w));res={}
    for n,f in [('d,y,s,t + ch,sh,a',co),('ch,sh,a sin signo',si)]+[(x+'- + ch,sh,a',lambda w,x=x:co(w) and w[0]==x) for x in SG]:(k,R,m),ic=indice_corte(T,f,lambda t:t[2]==0,lambda t:t[2]==1 and t[4]=='|',rg);res[n]=(k,ic);print(f'  {n:22} margen {R[0]:.1f} % | tras dibujo {R[1]:.1f} % | interior {R[2]:.1f} % | indice {k:.2f} ({ic[0]:.2f} a {ic[1]:.2f}) n={m:.0f}')
    nx={(t[5],i):None for i,t in enumerate(T)};sig=[T[i+1][4] if i+1<len(T) and T[i+1][5]==t[5] else '$' for i,t in enumerate(T)];TD=[(*t[:4],s,t[5]) for t,s in zip(T,sig)]
    for n,f in(('-m',lambda w:w[-1]=='m'),('-ly/-ldy',lambda w:bool(LY.search(w)))):(k,R,m),ic=indice_corte(TD,f,lambda t:t[2]==2,lambda t:t[2]==1 and t[4]=='|',rg);print(f'  {n:22} margen {R[0]:.1f} % | antes de dibujo {R[1]:.1f} % | interior {R[2]:.1f} % | indice {k:.2f} ({ic[0]:.2f} a {ic[1]:.2f}) n={m:.0f}')
    k,ic=res['d,y,s,t + ch,sh,a'];print('VEREDICTO dibujo:','TAMBIEN TRAS EL DIBUJO' if k>=.5 and ic[0]>.25 else 'SOLO EN EL MARGEN' if ic[1]<.25 else 'SIN DECIDIR')
    print('\n== 4. Primera, media y ultima linea del parrafo: % con signo / % sin signo al comienzo');U=defaultdict(lambda:defaultdict(lambda:np.zeros(3)))
    for z,L in zonas().items():
        for l in L:
            w=l['ws'][0]
            if ok(w):U['primera' if l['ini'] else 'ultima' if l['fin'] else 'media'][z,hoja_(z,l)]+=[co(w),si(w),1]
    def raz(a,i,J=None):
        """razon de probabilidades conjunta por zona frente a las lineas medias"""
        nu=de=0.
        for z in ZON:
            s=[sum((U[q][k]*m for k,m in (J or {k:1 for k in set(U['media'])|set(U[a])}).items() if k[0]==z),np.zeros(3)) for q in(a,'media')]
            if min(s[0][2],s[1][2])<1:continue
            w=1/(1/(s[0][i]+.5)+1/(s[1][i]+.5));nu+=w*razon(s[0][i],s[0][2],s[1][i],s[1][2]);de+=w
        return math.exp(nu/de)
    ks=sorted(set(U['media'])|set(U['primera'])|set(U['ultima']))
    for a in('primera','media','ultima'):
        s=sum(U[a].values());t=f'  {a:8s} n={s[2]:.0f} con signo {100*s[0]/s[2]:.1f} % sin signo {100*s[1]/s[2]:.1f} %'
        if a!='media':
            for i,n in((0,'con signo'),(1,'sin signo')):B=[raz(a,i,Counter(ks[j] for j in rg.integers(0,len(ks),len(ks)))) for _ in range(300)];t+=f' | {n} x{raz(a,i):.2f} ({np.percentile(B,5):.2f} a {np.percentile(B,95):.2f})'
        print(t)
    print('  ultima linea por zona, con signo %:',{z:'%.0f (media %.0f)'%tuple(100*(lambda s:s[0]/max(s[2],1))(sum((v for k,v in U[q].items() if k[0]==z),np.zeros(3))) for q in('ultima','media')) for z in ZON});print('  primeras de parrafo, signo inicial:',Counter(l['ws'][0][0] for L in zonas().values() for l in L if l['ini']).most_common(8))
