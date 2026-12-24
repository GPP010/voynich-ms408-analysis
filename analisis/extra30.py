"""Seccion 30, fuera de la decision: el tocado de las ninfas (21 % en la clase menor, no llega al 25 % sellado). Escrito y sellado antes del cruce.
extra30.py potencia: etiquetas reales barajadas dentro de rueda y anillo, efecto inyectado. extra30.py cruza: la misma bateria que las pruebas selladas"""
from cruce30 import *
def base(r='tocado'):
    E=json.load(open('etiquetas30.json'));e=casan(*E['ninfa'][r]);return [(x[1],e[x[0]],x[2]+x[4],x[2]) for x in rotulos() if x[0] in e]
def sim(a):
    q,modo,s=a;r=np.random.default_rng(zlib.crc32(f'toc{round(q*1000)}{modo}{s}'.encode()));B=base();U=[b[0] for b in B];es=[b[2] for b in B];lab=revuelve([b[1] for b in B],es,r);voc=Counter(w for u in U for w in u);return a[:2],regla30(KS(inyecta(U,lab,q,modo,r,voc)),permuta(lab,es,r,NP),[b[3] for b in B])
if __name__=='__main__':
    with Pool(8 if sys.argv[1]=="potencia" else 2) as P:
        if sys.argv[1]=='potencia':
            for f in('tina','tocado'):B=base(f);n=[repartos([b[1] for b in B if b[2]==g],[g]*sum(b[2]==g for b in B)) for g in dict.fromkeys(b[2] for b in B)];print(f'{f}: {len(B)} rotulos, {sum(b[1] for b in B)} con el rasgo, repartos posibles {math.prod(n):.3g}')
            Q=[0,.2,.3,.4,.5,.6,.7];R=defaultdict(list);[R[k].append(v) for k,v in P.imap_unordered(sim,[(q,m,s) for q in Q for m in('palabras','familias') for s in range(200)],chunksize=20)]
            for m in('palabras','familias'):print(f'tocado, potencia, {m}:',' '.join(f'{100*q:.0f}%:{np.mean(R[q,m]):.2f}' for q in Q))
        else:
            B=base();u=[b[0] for b in B];es=[b[2] for b in B];bateria('exploratoria, ninfa: tocado',u,[b[1] for b in B],es,[b[3] for b in B],{'sin ed ni -ly':([[w for w in x if SINED(w)] for x in u],es)},P.map)
