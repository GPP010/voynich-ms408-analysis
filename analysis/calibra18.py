"""Potencia de f58: hojas de B de la mano 3 recortadas a 80 renglones a las que se quita -edy de varias maneras. No abre las terminaciones de f58."""
from termina18 import *
from multiprocessing import Pool
import pickle
ESC=['borra','difusa','sin d','ey','ol','eol','ody','sin e','y','ain']
def uno(a):
    fu,esc,i,n=a;G=nombre();rg=np.random.default_rng([i,ESC.index(esc) if esc in ESC else 99]);us=G['M3B'];o=[]
    if fu=='M3B':src=us[i];R=Ref(pals(junta(u for u in us if u is not src)))
    else:src=G[fu][i];R=Ref(pals(junta(us)))
    for _ in range(n):
        L=[src['L'][k] for k in rg.permutation(len(src['L']))[:80]];P=pals(L)
        P=quita(P,esc,rg,R) if fu in('M3B','Bot2') else P
        m=medida(P,R);o.append((fu,esc,i,m['th'],m['ga'],m['D'],m['h'],len(P)))
    return o
if __name__=='__main__':
    G=nombre();N=100
    J=[('M3B',e,i,N) for e in ESC for i in range(7)]+[('A-G','-',i,12) for i in range(len(G['A-G']))]+[('O-S','-',i,40) for i in range(len(G['O-S']))]+[('Bot2',e,i,40) for e in('borra','sin d') for i in range(5)]
    with Pool(8) as p:Z=sum(p.map(uno,J,chunksize=2),[])
    pickle.dump(Z,open('intermedios/cal18.pkl','wb'))
    n0=[z for z in Z if z[0]=='M3B' and z[1]=='borra'];TH=np.array([z[3] for z in n0]);u95=np.percentile(TH,95,0)
    print('hueco de -edy en f58 esperable (%% de palabras): %.1f'%(100*np.mean([z[6] for z in n0])))
    print('theta con -edy borrada: media y percentil 95');print(' '.join(f'{g}:{a:.2f}/{b:.2f}' for g,a,b in zip(['nadie']+GR[1:],TH.mean(0),u95)))
    D0=np.array([z[5] for z in Z if z[0]=='M3B']);print('D: por hoja',[round(np.mean([z[5] for z in Z if z[0]=='M3B' and z[2]==i]),2) for i in range(7)],'p95 %.2f max %.2f'%(np.percentile(D0,95),D0.max()))
    for fu,e in [('M3B',e) for e in ESC]+[('Bot2','borra'),('Bot2','sin d'),('O-S','-'),('A-G','-')]:
        z=[z for z in Z if z[0]==fu and z[1]==e];T=np.array([q[3] for q in z]);g=np.array([q[4] for q in z]);D=np.array([q[5] for q in z]);t=T[:,1:];k=t.argmax(1)+1;c=Counter(GR[x] for x in k)
        print(f'{fu:5s}{e:7s} gamma {g.mean():5.2f} ({np.percentile(g,5):5.2f} a {np.percentile(g,95):5.2f})  D {D.mean():.2f} ({np.percentile(D,5):.2f}-{np.percentile(D,95):.2f})  nadie {T[:,0].mean():.2f}  mayor:{c.most_common(2)} valor {t.max(1).mean():.2f}; media {[(GR[j],round(T[:,j].mean(),2)) for j in T.mean(0).argsort()[::-1][:4] if j]}')
