"""EXPLORATORIO: ¿O-S usa el repertorio de A-G con otros pesos o palabras reescritas? % de palabras corridas cuyo tipo no sale en A-G. Se anade a r59.txt"""
from cambios16 import *
if __name__=='__main__':
    F=[u for u in folios('A',('P1','H1')) if u['sec']=='P1' or u['cua'] in TARD];o=defaultdict(list)
    for s in range(40):
        r=random.Random(s);h=HS[:];r.shuffle(h);k=t=0
        while t<2250:t+=len(HJ[h[k]]);k+=1
        a=[w for x in h[:k] for w in HJ[x]];b={w for x in h[k:] for w in HJ[x]};f=lambda z:100*np.mean([w not in b for w in z]);o['otras hojas de A-G'].append(f(a));o['O-S real'].append(f([w for u in F for w in u['ws']]));o['Farmaceutica real'].append(f([w for u in F if u['sec']=='P1' for w in u['ws']]));o['Botanica O,Q real'].append(f([w for u in F if u['sec']=='H1' for w in u['ws']]))
        o['reglas al azar (0,8)'].append(f(reglas(a,.8,r)));o['reglas como O-S (0,8)'].append(f(vistas(a,.8,r)));o['mezcla con B (0,7)'].append(f(mezcla(a,.7,r)))
    print('\npalabras corridas de tipos ausentes en el resto de A-G, %:',{k:f'{np.mean(v):.1f} ({min(v):.1f}-{max(v):.1f})' for k,v in o.items()})
