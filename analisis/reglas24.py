"""Seccion 24: ¿cumple el modelo principal las reglas de A? Tres repartos nuevos, un texto cada uno."""
from modelo24 import *
def g(d):
    reparte(d);A=sum((haz24('P','A',k,7) for k in range(3)),[]);return d,A
def m(L):
    I=[w for l in L if len(l['ws'])>=4 for w in l['ws'][1:-1] if ok(w)];F=[l['ws'][-1] for l in L if len(l['ws'])>=4 and l['md'] and ok(l['ws'][-1])];C=[l['ws'][0] for l in L if len(l['ws'])>=4 and l['mi'] and not l['ini'] and ok(l['ws'][0])];t=lambda q,S:100*np.mean([bool(q(w)) for w in S]);cr=lambda w:w[0] in 'CS' and w[-1] in 'lr'
    return [t(lambda w:fina(w)=='qo+galaza',C)-t(lambda w:fina(w)=='qo+galaza',I),t(lambda w:fina(w)=='o+otra',C)-t(lambda w:fina(w)=='o+otra',I),t(lambda w:w[0]=='d',I),t(lambda w:w[0]=='d',F),t(cr,I),t(cr,F),t(lambda w:w[-1]=='m',F),sum('sd' in w or 'rk' in w or 'rt' in w for l in L for w in l['ws'])]
if __name__=='__main__':
    print('qo+horca y o+otra al empezar (puntos) | d- interior, fin | ch,sh..l,r interior, fin | -m fin | palabras con sd, rk, rt');print('Voynich',np.round(m(corpus('A')),1))
    with Pool(3) as p:X=p.map(g,[1,2,3])
    print('modelo ',np.mean([m(A) for _,A in X],0).round(1),[np.round(m(A),1).tolist() for _,A in X])
