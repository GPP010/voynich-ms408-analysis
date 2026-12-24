import pickle,cv2,numpy as np,sys
from img_alinea import *
def tira(u,esc=1,lab=True,a=None,b=None):
    im=IMS.setdefault(u['p'],lee(u['p']));H,W=im.shape[:2];X=np.arange(u['x0'],u['x0']+len(u['Y']));rr=np.arange(-52,48)[:,None]
    s=cv2.remap(im,np.broadcast_to(X[None],(100,len(X))).astype(np.float32),(u['Y'][None]+rr).astype(np.float32),cv2.INTER_LINEAR)
    t=np.full((26,s.shape[1],3),255,np.uint8)
    for j,(c,(p,q)) in enumerate(zip(u['G'],u['seg'])):
        col=[(200,60,0),(0,0,210)][j%2];cv2.line(s,(p,96),(q,96),col,4);cv2.putText(t,{'C':'ch','S':'sh','T':'cth','K':'ckh','P':'cph','F':'cfh'}.get(c,c),(p,19),0,.62,col,2)
    return np.vstack([s,t])
IMS={}
if __name__=='__main__':
    R,M,f,Fs,Zs=pickle.load(open(S+'al.pkl','rb'))
    for k,(p,ns) in enumerate([('f105v',(1,9,24,36)),('f113v',(1,13,28,43)),('f58v',(4,14,22,33)),('f66r',(3,10,19,28)),('f76v',(1,19,29,41)),('f99r',(1,9,15,17)),('f39v',(2,5,9,13)),('f1v',(1,5,7,10))]):
        T=[tira(u) for u in R if u['p']==p and u['n'] in ns];w=max(t.shape[1] for t in T);v=np.vstack([cv2.copyMakeBorder(t,0,6,0,w-t.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for t in T]);cv2.imwrite(S+f'v_{p}.jpg',v,[1,85]);print(p,v.shape)
