"""Partes 1 y 2 selladas. Uso: corre21a.py regla|virgen"""
from sust21 import *
from marcas21 import *
import pickle
def regla():
    T=tabla20();PT=partes20(T);S=pickle.load(open('intermedios/sims21.pkl','rb'));rg=np.random.default_rng(5);iv=lambda v:'%+.1f a %+.1f'%tuple(v)
    for nom,si,gr in(('AL COMIENZO DE RENGLON',margen,GRU),('TRAS UN DIBUJO',dibujo,{'todo':('Bot2','Baln','Q2','O-S','A-G'),'Currier A':('O-S','A-G'),'Currier B':('Bot2','Baln','Q2')})):
        print('==',nom,'(puntos de cambio frente al interior, IC 90 %)')
        for g,zs in {**gr,**({z:(z,) for z in ZON} if nom[0]=='A' else {})}.items():
            o,B,n=balance(T,si,zs,rg);r=regla_bal(o,B);print(f"  {g:10} n={n:4d} y- gana {r['y']:+.1f} ({iv(r['icy'])}) | o- pierde {r['o']:+.1f} ({iv(r['ico'])}) | diferencia {r['dif']:+.1f} ({iv(r['icd'])}) | gana/pierde {r['raz']:.2f} -> {r['v']} || "+' '.join(f'{c} {o[IK[c]]:+.1f}' for c in KC if c not in('y+galaza','o+galaza')))
        U=cubos(T,si)
        ob=prueba_raiz(T,observadas(T,si),rg,PT);sm=S['margen' if nom[0]=='A' else 'dibujo'];print('  raices de las y+galaza: 0 = del rival, 1 = de o-')
        for g,zs in gr.items():
            R,n=indices_r(ob,sm,rg,zs);k=R['B'];print(f'   {g:10} n={n:3d}',' | '.join(f"frente a {FU[c]+'-' if FU[c] else 'galaza sola'} {R[c][0]:.2f} ({R[c][1][0]:.2f} a {R[c][1][1]:.2f}; sep {R[c][2]:.1f})" for c in 'NQB'),'->','RAIZ DE o- (NO GALAZA SOLA)' if k[0]>=.75 and k[1][0]>.5 else 'GALAZA SOLA' if k[0]<=.25 and k[1][1]<.5 else 'SIN DECIDIR')
        for g,zs in list(gr.items())[:3]:
            f=lambda s,x:Counter(q[1] for t in T if t[0] in zs and s(t) for q in [par_(t[3])] if q and q[0]==x);n1=sum(t[0] in zs and si(t) for t in T);n0=sum(t[0] in zs and interior_(t) for t in T);a=[f(si,'o'),f(interior_,'o'),f(si,'y'),f(interior_,'y')];tot=sorted(set(a[1])|set(a[2]),key=lambda r:-(a[1][r]*n1/n0+a[2][r]))[:12];gy=np.array([a[2][r]-a[3][r]*n1/n0 for r in tot]);lo=np.array([a[1][r]*n1/n0-a[0][r] for r in tot]);print(f'   {g}: raiz: y- vista/esperada, o- vista/esperada |',' ; '.join(f'{r} {a[2][r]}/{a[3][r]*n1/n0:.0f}, {a[0][r]}/{a[1][r]*n1/n0:.0f}' for r in tot[:8]),'| por galaza (ganado y-, perdido o-, puntos):',{x:(round(100*(sum(v for r,v in a[2].items() if r[0] in x)/n1-sum(v for r,v in a[3].items() if r[0] in x)/n0),1),round(100*(sum(v for r,v in a[1].items() if r[0] in x)/n0-sum(v for r,v in a[0].items() if r[0] in x)/n1),1)) for x in('kK','tT','pP','fF')})
def virgen():
    rg=np.random.default_rng(6);Rf=referencia();E=estratos();M={q:lor(Rf['margen conocido'],q[0],f)[0] for q,f in CONJ.items()};F={**CONJ,**{('ini' if v[0]=='ini' else 'fin',k):v[2] for k,v in MAR.items()}};res={}
    for k,e in {**Rf,**E}.items():
        o,B=con_ic(e,F,rg);res[k]=(o,{q:np.nanpercentile(b,(5,95)) for q,b in B.items()});v,d=dictamen21(o,B,M,'margen' in k or k=='parrafo');print(f'== {k.upper()}',('-> '+d) if k in E else '(referencia)')
        for q in F:
            l,r1,r0,n=lor(e,q[0],F[q]);ic=np.exp(res[k][1][q]);print(f"   {NC.get(q,'      '+q[1]):36} vistas {r1:5.1f} % esperadas {r0:5.1f} % n={n:4d} x{math.exp(l):.2f} ({ic[0]:.2f} a {ic[1]:.2f}) {v.get(q,'')}")
    pickle.dump(res,open('intermedios/virgen21.pkl','wb'));e=E['etiqueta'];print('\nEtiquetas por seccion (veces lo esperado)')
    for s in sorted({y[0] for y in e}):d={y:c for y,c in e.items() if y[0]==s};print(f'  {s:13}',' | '.join('%s %.1f/%.1f%% (n=%d)'%((NC[q].split(' (')[0],)+lor(d,q[0],f)[1:]) for q,f in CONJ.items()))
if __name__=='__main__':{'regla':regla,'virgen':virgen}[sys.argv[1]]()
