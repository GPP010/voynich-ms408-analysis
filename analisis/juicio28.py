"""Seccion 28: regla sellada. La pregunta: entre palabras sin parecido, ¿tiene el Voynich mas orden propio y mas parejas repetidas que S1, en A y en B?"""
from juicio27 import *
from medidas28 import FIL
def carga28(m):return dict(pickle.load(open(INT+f'cal28_{m}.pkl','rb')))
def carga28o(m):return {a:M for a,M in carga28(m).items() if a[3]<1032}      # los textos con las 8 cifras
def val(M,fil,qi='_qb'):return np.array(M[qi][fil][:2])       # orden propio, parejas repetidas
def tab28(Z,m,fil=FIL[0],qi='_qb'):
    """texto x (A,B) x (orden, parejas): media de las dos mitades"""
    S=sorted({a[3] for a in Z});return np.array([[np.mean([val(Z[m,v,h,s],fil,qi) for h in(0,1)],0) for v in 'AB'] for s in S])
def zetas(x,X):
    """z por variedad y combinada frente a los textos X; x: (A,B) x (orden, parejas)"""
    z=(x-X.mean(0))/(X.std(0,ddof=1)*math.sqrt(1+1/len(X)));return z,z.sum(0)/math.sqrt(2)
CORTE=1.96
def decide(x,X):
    z,c=zetas(x,X);s=[bool(c[i]>CORTE and (z[:,i]>0).all()) for i in(0,1)]
    return ('SEÑAL' if all(s) else 'SOLO ORDEN' if s[0] else 'SOLO PAREJAS' if s[1] else 'NADA'),z,c
def tablaq(ms=('S1','S1v','S2','S2v','S2d','timm','celso','cocina')):
    from calibra28 import MODN28
    Z={m:carga28(m) for m in ms};out={}
    for fil,qi,n in((FIL[0],'_qb','SIN PARECIDO, menos el propio texto barajado (principal)'),(FIL[1],'_qb','SIN PARECIDO ESTRICTA, menos el propio texto barajado'),(FIL[0],'_q','SIN PARECIDO, sin restar el barajado'),(FIL[0],'_qi','SIN PARECIDO, solo dentro del renglon (sin la primera ni la ultima)'),(FIL[0],'_q2','SIN PARECIDO, descontando el enlace de dos signos con dos'),(FIL[0],'_qa','SIN PARECIDO, con lo esperado igualado palabra a palabra'),(FIL[2],'_qb','CON PARECIDO, menos el propio texto barajado (informa)')):
        T={m:tab28(Z[m],m,fil,qi) for m in ms};X=T['S1'];print(f'== {n}: orden propio y parejas repetidas, log2: media (desviacion) | que dice la regla con textos de cada modelo')
        for m in ms:
            c=Counter(decide(T[m][i],np.delete(X,i,0) if m=='S1' else X)[0] for i in range(len(T[m])));a,b=T[m].mean(0),T[m].std(0,ddof=1);print(f'  {MODN28[m]:30} orden A {a[0,0]:+.2f} ({b[0,0]:.2f}) B {a[1,0]:+.2f} ({b[1,0]:.2f}) | parejas A {a[0,1]:+.2f} ({b[0,1]:.2f}) B {a[1,1]:+.2f} ({b[1,1]:.2f}) |',dict(c))
        out[fil,qi]=T
    return out
def dist28(M):return M['_25']['_dist'][1:3]
def claves28(CL_=CLV):
    """las 8 cifras y la regla de caida de la seccion 27, con 32 textos nuevos de cada modelo"""
    Z={m:carga28o(m) for m in('S1','S2')};return Z,{(m,v):bandas27(matriz(Z[m],m,v,CL_)) for m in Z for v in 'AB'},{(m,v):matriz(Z[m],m,v,CL_) for m in Z for v in 'AB'}
def tabla8():
    for n,C in(('sin partidas',CLV),('parejas en bruto',CLB)):
        Z,B,M=claves28(C)
        print('== las 8 cifras de la seccion 27,',n)
        for v in 'AB':
            for m in('S1','S2'):print(f'  {v} {m} '+' | '.join(f'{k[:20]} {a:.2f} ({b:.2f})' for k,a,b in zip(C,*B[m,v])))
        s=fuera(M);print('  la regla con sus propios textos:',{m:(dict(Counter(veredicto(x['total'],s)[0] for x in s[m])),'cae S1',sum(x['cae']['S1'][0] for x in s[m]),'cae S2',sum(x['cae']['S2'][0] for x in s[m])) for m in s})
    d=[M_['_descifra'] for M_ in carga28('S2').values()];print(f'S2 se descifra sin errores sabiendo los cortes en {sum(x[0] for x in d)} de {len(d)} textos ({sum(x[0] for x in d if not x[3])} de {sum(not x[3] for x in d)} si no se pierde ninguna letra); nulas {100*np.mean([x[1] for x in d]):.1f} %; partidas {100*np.mean([x[4] for x in d]):.1f} %; sin saber los cortes se leen bien {100*np.mean([x[5] for x in d]):.0f} % de los renglones')
    for v in 'AB':
        for m in('S1','S2'):D=np.array([dist28(M_) for a,M_ in Z[m].items() if a[1]==v]);print('  distancia, veces lo esperado, palabras no muy frecuentes:',v,m,'1-2: %.1f | 3-5: %.1f'%tuple(D.mean(0)))
if __name__=='__main__':tablaq();tabla8()
