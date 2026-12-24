"""Potencia de la prueba de raices iguales con los tamanos de cada zona. Solo usa palabras del interior y los recuentos de cierres ya conocidos (seccion 18)"""
from marca19 import *
from multiprocessing import Pool
N={'Bot2':(52,6),'Baln':(59,99),'N1':(52,5),'Q2':(12,5),'Rec':(242,51),'f58':(22,10),'O-S':(45,20),'A-G':(100,34)}
def una(a):
    z,s=a;L=zonas()[z];rg=np.random.default_rng(s);h=defaultdict(list)
    for _,w,f,_,_,_ in casos(L):
        if not f:
            p,c=cola(w)
            if c in('l','r','in') :h[c].append(p[:-1])
            elif w.endswith('y'):h['y'].append(re.sub('e*d?y$','',w))
    n,m=N[z];o=[]
    for x,y in(('l','l'),('l','r'),('l','in'),('l','y')):
        A,B=h[x],h[y]
        if x==y:q=rg.permutation(len(A));A,B=[A[i] for i in q[::2]],[A[i] for i in q[1::2]]
        if min(len(A),len(B))<5:o.append((np.nan,np.nan));continue
        o.append(raices_iguales([A[i] for i in rg.integers(0,len(A),n)],[B[i] for i in rg.integers(0,len(B),m)],rg,199))
    return z,o
if __name__=='__main__':
    with Pool(8) as p:Z=p.map(una,[(z,s) for z in ZON for s in range(60)],chunksize=4)
    print('% de veces que la prueba dice «raices distintas» (p<0,05) y afinidad/techo media, segun de donde salgan las raices de los dos cierres')
    for z in ZON:
        a=np.array([o for k,o in Z if k==z]);print(f'{z:5s} n={N[z]}',' | '.join(f'{n}: {100*np.nanmean(a[:,i,1]<.05):.0f}% ({np.nanmean(a[:,i,0]):.2f})' for i,n in enumerate(('mismas (-l/-l)','-l frente a -r','-l frente a -in','-l frente a -y'))))
