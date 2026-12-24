"""Nulo clave: aprender hacia B desde un A cuyas raices y finales se han recombinado al azar (mismas frecuencias de piezas, sin vocabulario propio)."""
from a10_reglas import *
def rec(g,seed):
    r=random.Random(seed); al=[w for v in g.values() for _,w in v if len(w)>3]; e=[w[-2:] for w in al]; r.shuffle(e); it=iter(e)
    return {k:[(p,w[:-2]+next(it) if len(w)>3 else w) for p,w in v] for k,v in g.items()}
def f(s):
    t,meta=load(); A=grupos(t,meta,'H','A');B=grupos(t,meta,'H','B'); x=tarea(('r',rec(A,s),B,s))[2]; return s,x['R']['identidad'],x['R']['reglas'],x['R']['techo B']
def i_r(b,i,q): return 'JSD %.3f/%.3f bits %.2f/%.2f'%(b['identidad'][0]-b['reglas'][0],i[0]-q[0],b['identidad'][1]-b['reglas'][1],i[1]-q[1])
if __name__=='__main__':
    ss=[408,1,2,3,4,5]; base={s:r['R'] for n,s,r in json.load(open('r10.json')) if n=='Voynich A->B'}
    with Pool(6) as p:
        for s,i,q,u in p.map(f,ss): b=base[s]; print(f"semilla {s}: JSD tras reglas: A real {b['reglas'][0]:.3f} / A recombinado {q[0]:.3f} ganancia {i_r(b,i,q)} (antes {b['identidad'][0]:.3f}/{i[0]:.3f}, techo {b['techo B'][0]:.3f}); bits {b['reglas'][1]:.2f} / {q[1]:.2f}")
