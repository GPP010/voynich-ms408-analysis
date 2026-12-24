"""Exploratorio, no sellado: ¿se arregla la huella 3 de Piezas con una fuerza de union intermedia en A? (la rejilla del ajuste solo tenia 0, 0,33, 0,67 y 1)"""
from duelo21 import *
from corre20b import puntos
if __name__=='__main__':
    P=parametros()['Pt','-'];U=(.5,.6);J=[('Pt','-',2,s,{k:{**x,'pu':u if k[0]=='A' else x['pu']} for k,x in P.items()}) for u in U for s in range(8)]
    with Pool(8) as p:Z=p.map(__import__('duelo21')._f,J,chunksize=1)
    for i,u in enumerate(U):
        X=[z[2] for z in Z[8*i:8*i+8]];M=med(X);h=puntos(M,T,R)[1];_,_,p8,p9=extra(X);print(f'union A={u}',{k:round(x,2) for k,x in h.items()},round(p8,2),round(float(np.mean(p9)),2),'total %.2f'%(sum(h.values())+p8+float(np.mean(p9))),'uni A %.3f ini A %.3f'%(M['A']['uni'],M['A']['ini']))
