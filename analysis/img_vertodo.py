"""Tiras de TODOS los renglones con las marcas del alineador, para revisarlos a la vista contra la transcripcion."""
from img_ver import *
if __name__=='__main__':
    R=pickle.load(open(S+'al.pkl','rb'))[0]
    for p in FO:
        T=[]
        for u in sorted((u for u in R if u['p']==p),key=lambda u:(u['n'],u['tr'])):
            t=tira(u)[8:];cv2.putText(t,f"{u['n']}.{u['tr']}",(2,20),0,.7,(0,130,0),2);T.append(t)
        # los trozos cortos comparten fila
        F=[];W=max(t.shape[1] for t in T)
        for t in T:
            if F and F[-1].shape[1]+t.shape[1]+30<=W: F[-1]=np.hstack([F[-1],np.full((t.shape[0],30,3),255,np.uint8),t])
            else: F.append(t)
        F=[cv2.copyMakeBorder(t,0,4,0,W-t.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for t in F];N=15;k=max(1,-(-len(F)//N))
        for i in range(k): v=np.vstack(F[i*len(F)//k:(i+1)*len(F)//k]);cv2.imwrite(S+f'r_{p}_{i}.jpg',v,[1,82])
        print(p,len(F),'filas',k,'imagenes',W)
