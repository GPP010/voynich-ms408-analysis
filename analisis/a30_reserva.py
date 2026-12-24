"""Seccion 13: reserva de pliegos (bifolios), estratificada por variedad y seccion. Semilla fijada antes de mirar nada. Salida: reserva13.json"""
import os;os.environ['SIN_CORTES']='1'
from textos import *; import json
def reparte(frac=.35,seed=1313):
    r=random.Random(seed);te=[];tab={}
    for lang in 'AB':
        g=defaultdict(lambda:defaultdict(int))
        for l in voy(lang):
            if l['sec'][0] in 'HPBS': g[l['fold']][l['sec'][0]]+=len(l['ws'])
        # cada bifolio cuenta en su seccion principal
        S=defaultdict(list)
        for f,c in g.items(): S[max(c,key=c.get)].append(f)
        for s in sorted(S):
            ks=sorted(S[s]);r.shuffle(ks);tot=sum(sum(g[k].values()) for k in ks);n=0;t=[]
            for k in ks:
                w=sum(g[k].values())
                if len(ks)-len(t)>1 and n<frac*tot and n+w<(frac+.15)*tot:t.append(k);n+=w
            te+=[lang+':'+k for k in t];tab[lang+s]=(len(ks),tot,len(t),n)
    return te,tab
if __name__=='__main__':
    te,tab=reparte();json.dump(te,open('reserva13.json','w'));[print(k,'bifolios',v[0],'palabras',v[1],'| reservados',v[2],'palabras',v[3]) for k,v in tab.items()];print(te)
