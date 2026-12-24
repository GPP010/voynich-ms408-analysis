"""Seccion 28, calibracion sin medir el Voynich de prueba. Uso: calibra28.py textos MODELO [procesos] | nueve [procesos]"""
import sys
from medidas28 import *
from multiprocessing import Pool
from calibra27 import VIS,lgs,haz27
from juicio27 import carga27
MD8=pickle.load(open(INT+'mandos28.pkl','rb'));NT8=48
MODN28={'S1':'S1, sin mensaje','S2':'S2, con mensaje','S1r0':'S1 sin rimas','S1p0':'S1 sin partidas','S2d':'S2 desordenado en el renglon','S1v':'S1 de la seccion 27','S2v':'S2 de la seccion 27','timm':'Autocopia de Timm','celso':'Celso en claro','cocina':'Recetario en claro'}
def haz28(m,v,h,s,info=None):
    """texto de m para la mitad 1-h, aprendido en la mitad h"""
    if m in('S1v','S2v'):return haz27(m[:2],v,h,s)
    if m[:2] not in('S1','S2'):return haz27(m,v,h,s)
    P=list(MD8[m[:2],v,h])
    if m=='S1r0':P[3]=0.
    if m=='S1p0':P[5]=0.
    return genera28(m[:2],v,h,s,P,'prueba',lg=lgs(s) if m[:2]=='S2' else None,desord=m=='S2d',info=info)
def mide28(L):
    """la pregunta y sus controles"""
    return dict(_q=pregunta28(L),_qi=pregunta28(recorta(L)),_q2=pregunta28(L,enl=2),_qa=pregunta28(L,ajuste=1),_cif=cifras28(L)[0])
def uno28(a):
    m,v,h,s=a;I={};L=haz28(m,v,h,s,I);M=mide28(L);M['_qb']=menos(L,s)
    if m in('S1','S2') and s<1032:M.update(mide27(L,VIS[v,h],None,s))
    if m=='S2':
        gr,K,*_=clave(h,s,lgs(s));me=[b for _,b in I['men']];M['_descifra']=(lee28(I['pal'],gr,K)==me,I['cnt']['nul']/I['total'],I['cnt']['men'],I['cnt']['per'],I['cnt']['par']/I['total'],np.mean([junta28(a,K)==b for a,b in zip(I['ws'],I['pal'])]))
    return a,M
def nueve28(a):
    """las 9 pruebas locales con el libro entero: cada mitad, escrita por el modelo que aprendio en la otra"""
    m,s=a;Z=[]
    for v in 'AB':
        G=defaultdict(list);[G[l['fold']].append(l) for h in(0,1) for l in haz28(m,v,h,s)];o=[l for f in dict.fromkeys(l['fold'] for l in corpus(v)) for l in G[f]]
        for l in o:l['du']=[False]*len(l['ws'])
        Z.append(o)
    M=medir20(Z,s);M['_perfil']=perfil22(Z[0]+Z[1]);return a,M
if __name__=='__main__':
    q=sys.argv[1]
    if q=='textos':
        m=sys.argv[2];n=NT8 if m in('S1','S2') else 24 if m[:2] in('S1','S2') else 12;J=[(m,v,h,s) for s in range(1000,1000+n) for h in(0,1) for v in 'AB']
        with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 8) as p:pickle.dump(p.map(uno28,J,chunksize=4),open(INT+f'cal28_{m}.pkl','wb'))
    if q=='nueve':
        with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 8) as p:pickle.dump(p.map(nueve28,[(m,s) for m in('S1','S2') for s in range(1000,1016)],chunksize=2),open(INT+'cal28_9.pkl','wb'))
