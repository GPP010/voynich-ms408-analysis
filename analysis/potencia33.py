"""Seccion 33, esbozo: potencia de cruzar un rasgo de la planta con el texto de su pagina, en Botanica. NO usa ninguna etiqueta real: se sortean y el efecto se inyecta. Permutaciones dentro de cada pliego. Corte 0,05/3 y aguantar sin cada pliego no se simula.
Uso: potencia33.py PROCESOS"""
from potencia30 import *
from manos29 import corpus,blk
CO33=.05/3
def pags():
    I={}
    for v in 'AB':
        for l in corpus(v):
            if blk(l) in('E','H2'):I[l['page']]=(blk(l),l['fold'])
    L=lee();U=[];e=[];b=[]
    for p,(k,f) in I.items():
        u,_=filtra([l for l in L if l['p']==p and l['t'][0]=='P'])
        if len(u)>=20:U.append(u);e.append(f);b.append(k)
    return U,e,b
X=pags()
def una33(a):
    g,f,q,modo,s=a;U,e,b=X;i=[j for j in range(len(U)) if g=='A y B' or b[j]=='E'];U=[U[j] for j in i];e=[b[j]+e[j] for j in i];r=np.random.default_rng(zlib.crc32(f'33{g}{f}{q}{modo}{s}'.encode()));lab=(r.random(len(U))<f).astype(int);Z=permuta(lab,e,r,NP);voc=Counter(w for u in U for w in u);return a[:4],prueba(KS(inyecta(U,lab,q,modo,r,voc) if q else U),Z)<=CO33
if __name__=='__main__':
    U,e,b=X;print('paginas',Counter(b),'pliegos',len(set(zip(b,e))),'palabras utiles por pagina',np.percentile([len(u) for u in U],[10,50,90]).tolist());J=[(g,f,q,m,s) for g in('solo A','A y B') for f in(.5,.25) for m in('palabras','familias') for q in(0,.04,.08,.12,.16) for s in range(100)]
    with Pool(int(sys.argv[1])) as p:R=p.map(una33,J,chunksize=20)
    c=defaultdict(list);[c[k].append(v) for k,v in R]
    for g in('solo A','A y B'):
        for f in(.5,.25):
            for m in('palabras','familias'):print(f'{g}, rasgo en el {100*f:.0f} % de las paginas, efecto en {m}: '+' | '.join(f'{100*q:.0f} % del texto: {np.mean(c[g,f,q,m]):.2f}' for q in(0,.04,.08,.12,.16)))
