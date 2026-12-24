"""Calibracion y potencia de la parte 1 SOLO con textos de control en los moldes del Voynich (sin mirar palabras del Voynich). Salida r41.txt"""
from piezas14 import *
def fuentes():
    c=obra('cocina');o=[]
    for i,(a,b) in enumerate([('celso5','celso7'),('celso7','celso5'),('celso2','celso7'),('celso2','celso5'),('celso3','celso8'),('celso6','celso7'),('celso4','celso5'),('celso7','celso8')]):o.append(('Celso libros distintos',f'{a[-1]}/{b[-1]}',obra(a),obra(b),0))
    o.append(('Recetario ini/fin','',c,c[::-1] and c,1));o.append(('Celso mismo libro','7',obra('celso7'),obra('celso7'),2));o.append(('Celso mismo libro','5',obra('celso5'),obra('celso5'),2));o.append(('Celso mismo libro','3',obra('celso3'),obra('celso3'),2));return o
def haz(a):
    con,i,tr=a;v,s1,s0=CON[con];n1,n0=tam(v,s1),tam(v,s0);cl,nm,x,y,modo=fuentes()[i];r=random.Random(i)
    if tr=='silabas':x,y=(silabas(z) for z in(x,y))
    if tr=='naibbe':x,y=(naibbe_orig(''.join(z),r,v,sum(n1+n0)+10) for z in(x,y))
    if modo==1:
        N=sum(n1)+sum(n0);x=x[:len(x)//2+0] if False else x;S1=corta_en(x,n1,0);S0=corta_en(x,n0,len(x)-sum(n0))
    elif modo==2:   # mismo libro: pliegos intercalados al azar, sin diferencia de tema
        ns=[(n,1,j) for j,n in enumerate(n1)]+[(n,0,j) for j,n in enumerate(n0)];r.shuffle(ns);S1,S0={},{};k=0
        for n,q,j in ns:(S1 if q else S0)[j]=[x[(k+u)%len(x)] for u in range(n)];k+=n
    else:S1,S0=corta_en(x,n1),corta_en(y,n0)
    return con,cl,nm,tr,prueba(S1,S0,n=39,seed=i)
if __name__=='__main__':
    print({c:(tam(CON[c][0],CON[c][1]),tam(CON[c][0],CON[c][2])) for c in CON})
    Q=[(c,i,t) for c in CON for t in('claro','silabas','naibbe') for i in range(12) if t=='claro' or i in(0,2,4,8,9)]
    with Pool(9) as p:Z=p.map(haz,Q,chunksize=1)
    for con,cl,nm,tr,z in Z:print(f"{con} {tr:8}{cl:24}{nm:5} Ip {z['ob']['Ip']:.3f} (nulo {z['Ip0']:.3f} c={z['c']}) It {z['ob']['It']:.3f} | E {z['E'][0]:.4f} nulo {z['E'][1]:.4f}±{z['E'][2]:.4f} p={z['E'][3]:.3f} | exclusivas {z['exc'][0]:.1f}% nulo {z['exc'][1]:.1f}±{z['exc'][2]:.1f} p={z['exc'][3]:.3f}")
