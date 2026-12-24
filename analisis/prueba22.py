"""Comprobacion del generador en los moldes de ajuste (no de prueba): recupera el enlace que se le pone, dentro y entre renglones"""
from duelo22 import *
import enlace22 as E22
if __name__=='__main__':
    rg=np.random.default_rng(1);tr=lados('B',0)[0];S,FC,n=tabla22(tr);print('casillas',n,'fila tras consonante',{b:round(math.exp(x),2) for b,x in sorted(FC.items(),key=lambda z:-z[1])[:6]},'q',round(math.exp(FC['q']),2))
    print('regla sobre base tras consonante, B2:',{k:(np.round(x[0],2) if isinstance(x,tuple) else round(x,2)) for k,x in regla22(bloquea(tr)['B2'],'cons').items()},'| sobre todo:',{k:(np.round(x[0],2) if isinstance(x,tuple) else round(x,2)) for k,x in regla22(bloquea(tr)['B2'],'todo').items()})
    for s,lam in((1.,0.),(1.,1.),(.5,0.)):
        L=haz22('P','B',0,1,'ajuste',s=s,ini='libre',lam=lam);P=[];c=None
        for l in L:
            if c is None or l['ini'] or c['page']!=l['page']:c=dict(lang='B',mano='x',sec=l['sec'],page=l['page'],hoja=l['fold'],L=[]);P.append(c)
            c['L'].append({**l,'sep':['^']+['.']*(len(l['ws'])-1)})
        X=E22.parejas(P);o,B,m=E22.mide(P,X,[S]*len(P),rg,nb=60,clases=['dentro','entre renglones']);print(f'puesto: dentro {s}, entre renglones {lam} -> medido',{k:(round(o[k],2),np.percentile(B[k],(2.5,97.5)).round(2).tolist()) for k in o})
