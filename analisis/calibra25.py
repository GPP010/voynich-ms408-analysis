"""Seccion 25, calibracion con textos inventados y claros. No mide el Voynich. Uso: calibra25.py PARTE(0-3) | tabla"""
import sys
PRI=['piezas','celso','cocina','nbc','nbk','nboc','nbpc'];SEC_=['auto45','auto200','auto800','timm','pag','pag0','piezascv','hom3','rell50','desord']
NC,NT=24,12     # textos para fijar las bandas; textos nuevos para probar la regla
def parte(k):
    from textos25 import corre,INT,pickle
    from multiprocessing import Pool
    J=[(m,v,s) for s in range(1+12*k,13+12*k) for m in PRI for v in 'AB'] if k<3 else [(m,v,s) for s in range(25,37) for m in SEC_ for v in 'AB']
    with Pool(8) as p:Z=p.map(corre,J,chunksize=1)
    pickle.dump(Z,open(INT+f'cal25_{k}.pkl','wb'));print('parte',k,len(Z))
if __name__=='__main__':
    if sys.argv[1]!='tabla':parte(int(sys.argv[1]))
    else:
        from juicio25 import *
        tabla()
