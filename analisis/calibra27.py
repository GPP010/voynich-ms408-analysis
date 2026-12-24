"""Seccion 27, calibracion sin medir el Voynich de prueba. Uso: calibra27.py textos MODELO | nueve | tabla"""
import sys
from medidas27 import *
from multiprocessing import Pool
MD=pickle.load(open(INT+'mandos27.pkl','rb'));NT=32
MODN27={'S1':'S1, sin mensaje','S2':'S2, con mensaje','S1m0':'S1 sin memoria','S1p0':'S1 sin costumbres de pagina','S2d':'S2 desordenado en el renglon','nbpc':'Naibbe publicada, tablas por pagina','timm':'Autocopia de Timm','celso':'Celso en claro','cocina':'Recetario en claro'}
VIS={(v,h):{w for l in mitad(v,h) for w in l['ws'] if ok(w)} for v in 'AB' for h in(0,1)}
lgs=lambda s:('celso','cocina')[s%2]
def haz27(m,v,h,s,info=None):
    """texto de m para la mitad 1-h, aprendido en la mitad h. Los de referencia no aprenden nada: se recorta la mitad de su texto"""
    if m[:2] not in('S1','S2'):
        L=haz25(m,v,s);return [l for l in L if MIT[v,blk(l),l['fold']]==1-h]
    P=list(MD[m[:2],v,h])
    if m=='S1m0':P[1]=P[2]=0.
    if m=='S1p0':P[0]=0.
    return genera27(m[:2],v,h,s,P,'prueba',lg=lgs(s) if m[:2]=='S2' else None,desord=m=='S2d',info=info)
def uno(a):
    m,v,h,s=a;I={};L=haz27(m,v,h,s,I);M=mide27(L,VIS[v,h],None,s)
    if m=='S2':gr,K,*_=clave(h,s,lgs(s));M['_descifra']=(lee27(I['ws'],gr,K)==[b for _,b in I['men']],I['nulas']/I['total'],I['letras'],I['perdidas'],len(gr),len(K))
    return a,M
def nueve(a):
    """las 9 pruebas locales: el libro entero, cada mitad escrita por el modelo que aprendio en la otra"""
    m,s=a;Z=[]
    for v in 'AB':
        G=defaultdict(list);[G[l['fold']].append(l) for h in(0,1) for l in haz27(m,v,h,s)];o=[];vis=[]
        for l in corpus(v):
            if l['fold'] not in vis:vis.append(l['fold']);o+=G[l['fold']]
        for l in o:l.setdefault('du',[False]*len(l['ws']));l['du']=[False]*len(l['ws'])
        Z.append(o)
    M=medir20(Z,s);M['_perfil']=perfil22(Z[0]+Z[1]);return a,M
if __name__=='__main__':
    q=sys.argv[1]
    if q=='textos':
        m=sys.argv[2];n=NT if m in('S1','S2') else 12;J=[(m,v,h,s) for s in range(1000,1000+n) for h in(0,1) for v in 'AB']
        with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 4) as p:pickle.dump(p.map(uno,J,chunksize=4),open(INT+f'cal27_{m}.pkl','wb'))
    if q=='nueve':
        with Pool(8) as p:pickle.dump(p.map(nueve,[(m,s) for m in('S1','S2','S1m0','S1p0') for s in range(1000,1000+(16 if m in('S1','S2') else 8))],chunksize=2),open(INT+'cal27_9.pkl','wb'))
