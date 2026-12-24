"""Umbrales y potencia de la regla de decision de f58, a partir de cal18.pkl"""
from termina18 import *
import pickle
def juntas(T): return np.concatenate([T[...,1:],(T[...,1]+T[...,2])[...,None],(T[...,6]+T[...,7])[...,None]],-1)
NJ=GR[1:]+['ey+eey','ol+eol']
def umbrales():
    Z=pickle.load(open('intermedios/cal18.pkl','rb'));n=np.array([z[3] for z in Z if z[0]=='M3B' and z[1] in('borra','difusa')]);d=np.array([z[5] for z in Z if z[0]=='M3B']);g=[z[4] for z in Z if z[0]=='M3B' and z[1]=='borra'];s=[z[4] for z in Z if z[0]=='M3B' and z[1] not in('borra',)];return Z,np.maximum(np.percentile(juntas(n),99,0),.5),np.percentile(d,97.5),np.percentile(s,95),np.percentile(g,5)
def decide(th,ga,D,u):
    _,ut,ud,ga_a,ga_s=u;j=juntas(th);x=np.flatnonzero(j>=ut)
    if D>ud:return 'vocabulario distinto'
    if len(x):return 'sustitucion: '+NJ[x[j[x].argmax()]]
    if ga>ga_a:return 'añadido'
    if ga<ga_s:return 'sustitucion difusa'
    return 'sin decidir'
if __name__=='__main__':
    u=umbrales();Z=u[0];print('umbral theta',{g:round(x,2) for g,x in zip(NJ,u[1])});print('umbral D %.2f; añadido si gamma > %.2f; difusa si gamma < %.2f'%u[2:])
    for k in dict.fromkeys((z[0],z[1]) for z in Z):
        c=Counter(decide(z[3],z[4],z[5],u) for z in Z if (z[0],z[1])==k);n=sum(c.values());print(k,{a:f'{100*b/n:.0f}%' for a,b in c.most_common(5)})
