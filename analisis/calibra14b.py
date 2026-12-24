"""Calibracion, segunda parte (antes de sellar): generadores SIN mensaje hechos por secciones, y potencia de los rotulos con textos de control. Salida r42.txt
Los generadores usan piezas del Voynich de la variedad entera, sin separar secciones: no revelan el resultado real."""
from piezas14 import *
from rotulos14 import *
def gen(a):
    con,m,s=a;v,s1,s0=CON[con];n1,n0=tam(v,s1),tam(v,s0);r=random.Random(f'{con}{m}{s}');V=[w for l in voynich(v,'todo') if l['sec'] in(s1,s0) for w in l['ws'] if ok(w)]
    def rej(filas,N,tr):
        P=[eva(w) for w in filas];n=len(P);o=[]
        while len(o)<N:
            d1,d2,i0=(r.randrange(n) for _ in range(3))
            for i in range(i0,i0+tr):
                w=P[i%n][0]+P[(i+d1)%n][1]+P[(i+d2)%n][2]
                if w:o.append(w)
        return o[:N]
    def aut(sem,N,back,mut):
        o=list(sem)
        while len(o)<N+len(sem):
            w=o[-min(int(r.expovariate(1/back))+1,len(o))]
            if r.random()<mut:
                x=r.random()
                if x<.6:p,q=r.choice(SIM);p,q=(q,p) if r.random()<.5 else (p,q);w=w.replace(p,q,1)
                elif x<.8 and len(w)>3:w=w[1:]
                elif len(w)<7:p=r.choice(PRE);w=w if w.startswith(p) else p+w
            if len(w)>1:o.append(w)
        return o[len(sem):]
    o=[]
    for ns in(n1,n0):
        N=sum(ns)+5
        if m.startswith('rejilla'):f,t=map(int,m.split()[1:]);z=rej(r.sample(V,f),N,t)
        else:b,mu=m.split()[1:];z=aut(r.sample(V,60),N,int(b),float(mu))
        o.append(corta_en(z,ns))
    return con,m,prueba(*o,n=39,seed=s)
def rot(a):
    """tabla de un texto; palabras nuevas de otro tema frente a palabras nuevas propias"""
    nm,base,ajena,s=a;r=random.Random(s);t=obra(base);n=[910,823,573];d=r.randrange(len(t)-2400);T=corta_en(t,n,d);resto=t[:d]+t[d+2400:];u=obra(ajena);u=r.sample(u,min(len(u),6000));z=analiza(T,Counter(resto[:28000]),u,tercios);return nm,{k:potencia(z,k,r) for k in(27,79)},z['d']
if __name__=='__main__':
    with Pool(9) as p:
        G=p.map(gen,[(c,m,s) for c in CON for m in('rejilla 300 20','rejilla 300 200','rejilla 1440 200','autocita 45 0.5','autocita 120 0.5','autocita 1000 0.3') for s in range(2)],chunksize=1)
        for c,m,z in G:print(f"{c} {m:18} Ip {z['ob']['Ip']:.3f} (nulo {z['Ip0']:.3f}) | E {z['E'][0]:.4f} nulo {z['E'][1]:.4f}±{z['E'][2]:.4f} p={z['E'][3]:.3f} | exclusivas {z['exc'][0]:.1f}% nulo {z['exc'][1]:.1f}±{z['exc'][2]:.1f} p={z['exc'][3]:.3f}")
        Q=[('Celso5 / arboles de Plinio','celso5','plinio'),('Celso7 / arboles de Plinio','celso7','plinio'),('Celso2 / remedios de Celso5','celso2','celso5'),('Celso5 / Celso7','celso5','celso7'),('recetario / Dante','cocina','dante')];Z=p.map(rot,[(*q,s) for q in Q for s in range(6)],chunksize=1)
    print('\nRotulos: diferencia tipica (en desviaciones) entre palabras nuevas ajenas y propias, y % de muestras de 27 y 79 que darian p<0,025')
    for q in Q:x=[z for z in Z if z[0]==q[0]];print(f"{q[0]:30} d {np.mean([z[2] for z in x]):+.2f} | potencia n=27 {np.mean([z[1][27] for z in x]):.0f}%  n=79 {np.mean([z[1][79] for z in x]):.0f}%")
    from math import comb
    print('\nn=30 frente a 128, prueba exacta: % de deteccion (una cola 0,025) segun las tasas verdaderas');cdf=lambda n,p:[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    def fis(a,b,c,d):n=a+b+c+d;return sum(comb(a+b,x)*comb(c+d,a+c-x) for x in range(a,min(a+b,a+c)+1) if a+c-x<=c+d)/comb(n,a+c)
    for p2 in(.5,.6,.7):
        for p1 in(.75,.85,.9,.95):
            A,B=cdf(30,p1),cdf(128,p2);print(f'  plantas {p2:.2f} recipientes {p1:.2f}: {100*sum(A[i]*B[j] for i in range(31) for j in range(129) if A[i]*B[j]>1e-7 and fis(i,30-i,j,128-j)<.025):.0f}%',end='')
        print()
    print('efecto minimo detectable (80 %, dos colas 0,05), en desviaciones: 27 frente a 250:',round(2.8*math.sqrt(1/27+1/250),2),'| 79 frente a 250:',round(2.8*math.sqrt(1/79+1/250),2),'| 27 frente a 79:',round(2.8*math.sqrt(1/27+1/79),2))
