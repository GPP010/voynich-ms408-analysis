"""Exploratorio, parte 1 (sigue): balance por tipo de resto, regla sin galazas, y clase de palabra tras el dibujo"""
from margen20 import *
from multiprocessing import Pool
GAL=re.compile('[ktpfKTPF]');T=tabla20();ST=[t for t in T if t[2]==0];IN=[t for t in T if t[2]==1 and t[4]!='|'];TF=[t for t in T if not((q:=tipo(t[3])) and GAL.search(q[3]))];PT=partes20(T);MU=Mundo(TF,PT)
def una(a):c,s=a;rg=np.random.default_rng(7000*'abc'.index(c)+s+50);ob,_=MU.crea(c,rg);return c,suma(prueba_resto(TF,ob,rg,PT))
if __name__=='__main__':
    print('== Balance por resto, % de las palabras de cada sitio: corriente comienzo/interior ; con signo comienzo/interior ; suma comienzo/interior')
    f=lambda S,zs,k,g:100*sum(1 for t in S if t[0] in zs for q in [tipo(t[3])] if q and q[0]==k and g(q[3]))/sum(t[0] in zs for t in S)
    for n,zs in(('mano 2',('Bot2','Baln','N1')),('Recetas+Q2',('Rec','Q2')),('A-G+O-S',('A-G','O-S'))):
        for m,g in(('ch,sh con galaza',lambda h:h[0]!='a' and GAL.search(h)),('ch,sh sin galaza',lambda h:h[0]!='a' and not GAL.search(h)),('aiin, ain',lambda h:h in('aiin','ain')),('al',lambda h:h=='al'),('ar',lambda h:h=='ar'),('a- otras',lambda h:h[0]=='a' and h not in('aiin','ain','al','ar'))):v=[f(S,zs,k,g) for k in 'hx' for S in(ST,IN)];print(f'  {n:11}{m:17} {v[0]:4.1f}/{v[1]:4.1f} ; {v[2]:4.1f}/{v[3]:4.1f} ; {v[0]+v[2]:4.1f}/{v[1]+v[3]:4.1f}')
    with Pool(8) as p:Z=p.map(una,[(c,s) for c in 'abc' for s in range(24)],chunksize=2)
    S={c:[d for k,d in Z if k==c] for c in 'abc'};rg=np.random.default_rng(3);ob=prueba_resto(TF,None,rg,PT);print('\n== Prueba principal sin contar palabras con galaza (exploratorio)')
    for n,s in(('todo',lambda k:True),('mano 2',lambda k:k[0] in('Bot2','Baln','N1')),('mano 3',lambda k:k[0] in('Q2','Rec','f58')),('mano 1',lambda k:k[0] in('O-S','A-G'))):r=indices(ob,S,rg,s,400);print(f"  {n:7} n={r['n']} kW {r['W']:.2f} ({r['icW'][0]:.2f} a {r['icW'][1]:.2f}) kO {r['O']:.2f} ({r['icO'][0]:.2f} a {r['icO'][1]:.2f}) sep {r['sep']:.1f}")
    zs=('Bot2','Baln','Q2','O-S','A-G');DB=lambda t:t[2]==1 and t[4]=='|';print('\n== Tras un dibujo: indice (0 interior, 1 margen)')
    for n,g in(('signo + a-',lambda w:bool(re.match('[dyst]a',w))),('signo + ch-,sh-',lambda w:bool(re.match('[dyst][CS]',w))),('d- + ch-,sh-',lambda w:bool(re.match('d[CS]',w))),('daiin',lambda w:w=='daiin'),('y + galaza',lambda w:bool(re.match('y[ktpfKTPF]',w))),('ch-,sh- sin signo',lambda w:w[0] in 'CS'),('a- sin signo',lambda w:w[0]=='a'),('q-',lambda w:w[0]=='q'),('o-',lambda w:w[0]=='o')):(k,R,m),ic=indice_corte(T,g,lambda t:t[2]==0,DB,rg,300);print(f'  {n:18} margen {R[0]:.1f} | tras dibujo {R[1]:.1f} | interior {R[2]:.1f} | indice {k:.2f} ({ic[0]:.2f} a {ic[1]:.2f})')
    V=Counter(t[3] for t in IN);print('\n== Las mas frecuentes con signo al comienzo: casos vistos y esperables por la tasa del interior; y la palabra sin signo en el interior')
    nf,ni=len(ST),len(IN);C=Counter(t[3] for t in ST if RXD.match(t[3]));print('  '+' | '.join(f'{w} {n} ({V[w]*nf/ni:.0f}); {w[1:]} {V[w[1:]]}' for w,n in C.most_common(16)))
