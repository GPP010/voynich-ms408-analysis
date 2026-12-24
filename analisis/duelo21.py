"""Seccion 21, parte 3a: los modelos de la seccion 20 con la regla izquierda ampliada. Los mismos parametros de entonces."""
import duelo20 as D20
from duelo20 import *
from corre20b import parametros,med,extra,R,F9,T,junta as junta20
import contextlib
GA='ktpfKTPF';YG=re.compile('y['+GA+']');OG=re.compile('o['+GA+']');OX=re.compile('o[^'+GA+']');SOX=re.compile('[dst]o[^'+GA+']|[dst]o$')
_ri,_pi,_dh=D20.regla_izq,D20.pon_izq,D20.DH
def regla_amp(L,dos=False):
    """la regla izquierda mas: 'y' = parte de las o+galaza que pasan a y+galaza (1 numero); 'x' = parte de las o+otra que toman d-, s-, t- (4 numeros)"""
    o=_ri(L);f=[l['ws'][0] for l in L if not l['ini'] and ok(l['ws'][0])];i=[w for l in L for w in l['ws'][1:-1] if ok(w)];t=lambda rx,S:np.mean([bool(rx.match(w)) for w in S]) if S else 0.
    o['y']=float(min(1,max(0,(t(YG,f)-t(YG,i))/max(t(OG,i),1e-9))))
    if dos:g=np.array([max(0,t(re.compile(x+'o(?!['+GA+'])'),f)-t(re.compile(x+'o(?!['+GA+'])'),i)) for x in 'dst'])+1e-9;o['x']=(float(min(1,g.sum()/max(t(re.compile('o(?!['+GA+'])'),i),1e-9))),g/g.sum())
    return o
def pon_amp(w,R_,r):
    if OG.match(w):return 'y'+w[1:] if r.random()<R_['y'] else w
    if w[0]=='o' and 'x' in R_:return r.choices('dst',R_['x'][1])[0]+w if r.random()<R_['x'][0] else w
    return _pi(w,R_,r)
@contextlib.contextmanager
def ampliada(n):
    if n:
        D20.regla_izq=lambda L:regla_amp(L,n==2);D20.pon_izq=pon_amp;D20.DH=re.compile('[dyst][CSa]|y['+GA+']'+('|[dst]o(?!['+GA+'])' if n==2 else ''))
    try:yield
    finally:D20.regla_izq,D20.pon_izq,D20.DH=_ri,_pi,_dh
FAM21=[('Pt','-',1),('P20','-',1),('Vm','-',1),('Nt','ita',1),('N20','ita',1),('Pt','-',2),('Vm','-',2)]
NOM21={'Pt':'Piezas, todos los pares','P20':'Piezas parca, 20 pesos','Vm':'Barajado + reglas','Nt':'Naibbe, todas las tablas','N20':'Naibbe, 20 cambios'}
def _f(a):
    m,l,n,s,par=a
    q=(m,l)
    with ampliada(n):L=cruzado20(m[0],l,s,par)
    return (m,l,n),s,medir20(L,s)
