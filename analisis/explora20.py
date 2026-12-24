"""Exploratorio, parte 1: por que Recetas no encaja; que restos llevan signo; y el comportamiento de cada signo"""
from margen20 import *
T=tabla20();rg=np.random.default_rng(5);ST=[t for t in T if t[2]==0];IN=[t for t in T if t[2]==1 and t[4]!='|']
GZ=(('mano 2',('Bot2','Baln','N1')),('Recetas+Q2',('Rec','Q2')),('A-G+O-S',('A-G','O-S')))
print('== Restos: % entre las palabras con signo al comienzo | entre las corrientes del interior | entre las que ya llevan el signo | entre restos de otros signos')
def forma(h):
    c=h[0];r=h[1:]
    if c=='a':return 'a'+{'iin':'iin','in':'in','r':'r','l':'l'}.get(r,'(otro)')
    e=re.match('e*',r)[0];return c+('e+' if e else '')+('d' if 'd' in r else 'gal' if re.search('[ktpfKTPF]',r) else 'ol/or' if re.search('o[lr]',r) else 'resto')
for n,zs in GZ:
    A=[tipo(t[3]) for t in ST if t[0] in zs];B=[tipo(t[3]) for t in IN if t[0] in zs];O=[OTR.match(t[3]) for t in IN if t[0] in zs]
    for c in HU:
        S=[Counter(forma(q[3]) for q in A if q and q[0]=='x' and q[2]==c),Counter(forma(q[3]) for q in B if q and q[0]=='h' and q[2]==c),Counter(forma(q[3]) for q in B if q and q[0]=='x' and q[2]==c),Counter(forma(m[2]) for m in O if m and m[2][0]==c)];print(f'  {n:10} {c} n={[sum(s.values()) for s in S]}',' '.join(f"{k}:{'|'.join('%.0f'%(100*s[k]/max(1,sum(s.values()))) for s in S)}" for k,_ in (S[0]+S[1]).most_common(6)))
print('\n== ¿Que baja al comienzo? puntos (comienzo - interior) por tipo de inicio')
TI=[('ch,sh,a',lambda w:w[0] in HU),('dyst+ch,sh,a',lambda w:bool(RXD.match(w))),('l,r,k,p,f..+ch,sh,a',lambda w:bool(re.match('[^dystoqCSa][CSa]',w))),('o,q+ch,sh,a',lambda w:bool(re.match('q?o?[CSa]',w)) and w[0] in 'oq'),('l+k,t',lambda w:bool(re.match('l[ktKT]',w))),('ok,ot',lambda w:bool(re.match('o[ktpfKTPF]',w))),('qo',lambda w:w[:2]=='qo'),('k,t+e,o..',lambda w:bool(re.match('[ktKTpfPF][^CSa]',w)) and w[0]!='t'),('o+l,r',lambda w:bool(re.match('o[lr]',w))),('y+k,t,p,f',lambda w:bool(re.match('y[ktpfKTPF]',w))),('d,s+o',lambda w:bool(re.match('[ds]o',w))),('t+e,o',lambda w:bool(re.match('t[eo]',w))),('dy, sy..',lambda w:bool(re.match('[ds][ye]',w)))]
R=lambda S,z,f:100*np.mean([f(t[3]) for t in S if t[0]==z])
print('  '+' '*21,' '.join(f'{z:>9}' for z in ZON))
for n,f in TI:print(f'  {n:21}',' '.join(f'{R(ST,z,f):4.0f}/{R(IN,z,f):<4.0f}' for z in ZON))
print('\n== Despues de un dibujo, por zona: % con signo (n) ; interior ; margen');
for z in('Bot2','Baln','Q2','O-S','A-G'):D_=[t for t in T if t[0]==z and t[2]==1 and t[4]=='|'];print(f'  {z:5s} n={len(D_)}',' '.join(f"{x}-:{100*np.mean([bool(RXD.match(t[3])) and t[3][0]==x for t in D_]):.0f}/{R(IN,z,lambda w:bool(RXD.match(w)) and w[0]==x):.0f}/{R(ST,z,lambda w:bool(RXD.match(w)) and w[0]==x):.0f}" for x in SG))
print('  tras dibujo, y + k,t,p,f: %.1f %% ; interior %.1f ; margen %.1f'%tuple(100*np.mean([bool(re.match('y[ktpfKTPF]',t[3])) for t in S if t[0] in('Bot2','Baln','Q2','O-S','A-G')]) for S in([t for t in T if t[2]==1 and t[4]=='|'],IN,ST)))
print('  palabras mas frecuentes tras dibujo con signo:',Counter(t[3] for t in T if t[2]==1 and t[4]=='|' and RXD.match(t[3])).most_common(12));print('  en el margen, mismas zonas:',Counter(t[3] for t in ST if t[0] in('Bot2','Baln','O-S','A-G') and RXD.match(t[3])).most_common(12))
print('\n== Primera linea de parrafo: ¿p-,t-,k-,f- delante de una palabra corriente?');G=re.compile('[ptkf]([CSaeo].*)$');V=Counter(t[3] for t in IN);F1=[t[3] for t in T if t[2]==3];g=[G.match(w)[1] for w in F1 if G.match(w)];h=[RXD.match(t[3])[2] for t in ST if RXD.match(t[3])];q=[t[3] for t in IN];k=lambda L:100*np.mean([V[w]>=3 for w in L])
print(f'  {len(g)} de {len(F1)} empiezan por galaza + ch,sh,a,e,o; al quitarla queda una palabra conocida (3+ veces) en {k(g):.0f} %; al quitar d,y,s,t en el margen {k(h):.0f} %; al quitar otro signo en el interior {k([OTR.match(w)[2] for w in q if OTR.match(w)]):.0f} %; interior tal cual (ch,sh,a) {k([w for w in q if w[0] in HU]):.0f} %')
