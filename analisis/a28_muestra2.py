"""Fase 1 de la prueba 'letra siguiente': recuentos por folio y eleccion del lote. Solo transcripcion e indice de Yale; no abre imagenes.
Los cortes por dibujo (<->) no cuentan como espacio."""
from textos import *
from voy import clean
from itertools import combinations
VIEJOS={'f1v','f99r','f58v','f39v','f76v','f105v','f113v','f66r'};G=lambda b:'ch' if b in 'CS' else b
SD=dict(a=.27,k=.27,l=.31,o=.40,na=.26,no=.36,ol=.24,xl=.34);DIF=dict(ya=.40,yk=.52,yl=.31,na=.28,ol=.34)  # de los 8 folios ya medidos
def cuenta():
    _,meta=load();R={}
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m or m[4]!='P':continue
        v=meta[m[1]];r=R.setdefault(m[1],dict(v=v.get('L','-'),h=v.get('H','?'),s=SEC.get(v.get('I'),'?'),c=Counter()))['c'];r['lin']+=1
        for seg in re.split(r'<->|<!gap>',m[6]):
            ws=[(compact(w.replace('~','')),w[0]=='~') for w in clean(seg,' ~') if w.replace('~','')]
            for (a,_),(b,du) in zip(ws,ws[1:]):
                a,b=a[-1],G(b[0])
                if a+b=='ol':r['ol']+=1;r['ol?']+=du
                if b=='l' and a in 'yrl':r['xl']+=1
                if not du:r[a+'|'+b]+=1
    return R
def yale():
    o={}
    for l in open('../datos/yale_ids.txt'):
        n,x=l.split(' | ');i,w,h=x.split()
        if re.fullmatch(r'\d+[rv]',n):o['f'+n]=(i,int(w)*int(h))
    return o
PESO=lambda px:px*2.345e6/10.55e6  # bytes por pixel medidos en los 8 JPEG (media 2,345 MB / 10,55 Mpx)
def z(d,s1,n1,s2,n2):return d/np.sqrt(s1*s1/max(n1,.3)+s2*s2/max(n2,.3))
from statistics import NormalDist
import numpy as np
POT=lambda zz:1-NormalDist().cdf(1.96-zz)
def pots(c,f=.94):
    n=lambda k:c[k]*f
    return dict(ya=POT(z(DIF['ya'],SD['a'],n('y|a'),SD['o'],n('y|o'))),yk=POT(z(DIF['yk'],SD['k'],n('y|k'),SD['o'],n('y|o'))),yl=POT(z(DIF['yl'],SD['l'],n('y|l'),SD['o'],n('y|o'))),na=POT(z(DIF['na'],SD['na'],n('n|a'),SD['no'],n('n|o'))),ol=POT(z(DIF['ol'],SD['ol'],n('ol'),SD['xl'],n('xl'))))
K=['y|a','y|k','y|l','y|o','y|q','y|ch','n|a','n|k','n|l','n|o','n|q','n|ch','ol','ol?','xl']
if __name__=='__main__':
    R=cuenta();Y=yale();C={p:r for p,r in R.items() if p in Y and p not in VIEJOS}
    ea=lambda S:sum((C[p]['c'] for p in S),Counter());val=lambda c,k:sum(1/(c[x]+.5) for x in k)
    A=[p for p in C if C[p]['v']=='A' and p!='f58r'];A=sorted(A,key=lambda p:-(2*C[p]['c']['y|k']+3*C[p]['c']['ol']+2*C[p]['c']['y|a']+C[p]['c']['n|a']))[:22]
    BA=min((('f58r',)+s for s in combinations(A,4)),key=lambda S:val(ea(S),['y|k','ol','y|a','y|o','n|a']))
    B=[p for p in C if C[p]['v']=='B'];sc=lambda p:3*C[p]['c']['y|a']+2*C[p]['c']['y|k']+2*C[p]['c']['ol']+C[p]['c']['n|a']+.2*C[p]['c']['y|l'];g=lambda h,n:sorted([p for p in B if C[p]['h']==h],key=lambda p:-sc(p))[:n]
    BB=min((a+b+c for a in combinations(g('2',14),2) for b in combinations(g('3',12),2) for c in combinations(g('5',5),1)),key=lambda S:val(ea(S),['y|a','y|k','ol','n|a','xl','y|l']))
    print('folio  var mano seccion      ID       MB  lin',*[x.rjust(4) for x in K]);tot=0
    for p in BA+BB:
        r=C[p];mb=PESO(Y[p][1])/1e6;tot+=mb;print(p.ljust(6),r['v'],r['h'],r['s'].ljust(13),Y[p][0],'%.2f'%mb,str(r['c']['lin']).rjust(4),*[str(r['c'][x]).rjust(4) for x in K])
    for t,S in(('A',BA),('B',BB),('todo',BA+BB)):c=ea(S);print(t.ljust(35),str(c['lin']).rjust(4),*[str(c[x]).rjust(4) for x in K],'potencia',{k:round(v,2) for k,v in pots(c).items()})
    print('MB estimados %.1f'%tot)
    print('maximo posible en A fuera de los 8, imagenes simples:',{k:ea([p for p in C if C[p]['v']=='A'])[k] for k in K});print('idem B:',{k:ea([p for p in C if C[p]['v']=='B'])[k] for k in K})
    allc=lambda v:sum((r['c'] for p,r in R.items() if r['v']==v and p not in VIEJOS),Counter());print('todas las imagenes A',{k:allc('A')[k] for k in K})
    alt=[p for p in g('3',12) if p not in BB][:4];print('reservas B mano 3',{p:dict((k,C[p]['c'][k]) for k in('y|a','y|k','y|l','ol','n|a')) for p in alt})
    print('puestos A',{p:dict((k,C[p]['c'][k]) for k in('y|a','y|k','y|l','ol','n|a')) for p in A[:12]})
