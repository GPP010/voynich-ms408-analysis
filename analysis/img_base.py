"""Laminas de TODOS los casos intra-palabra de ra, sa, la y de los mas anchos de lk, ol. Sin cifra ni orden por anchura, para juzgarlos a la vista."""
from img_resultado import *
from img_ver import *
import random,json
def recorte(q,num,esc=1.35,an=88):
    u=R[q['u']];im=IMS.setdefault(u['p'],lee(u['p']));X=np.clip(np.arange(q['x']-an,q['x']+an+1),0,len(u['Y'])-1);rr=np.arange(-50,42)[:,None]
    s=cv2.remap(im,np.broadcast_to(X[None]+u['x0'],(92,len(X))).astype(np.float32),(u['Y'][X][None]+rr).astype(np.float32),cv2.INTER_LINEAR);s=cv2.resize(s,None,fx=esc,fy=esc,interpolation=cv2.INTER_CUBIC)
    c=s.shape[1]//2;cv2.line(s,(c,0),(c,13),(0,0,230),2);cv2.line(s,(c,s.shape[0]-13),(c,s.shape[0]),(0,0,230),2)
    N={'C':'ch','S':'sh','T':'cth','K':'ckh','P':'cph','F':'cfh'};i=q['j'];a=i-1
    while a>0 and not u['E'][a]:a-=1
    z=i
    while z<len(u['G']) and not u['E'][z]:z+=1
    t=np.full((24,s.shape[1],3),255,np.uint8);cv2.putText(t,f"{num} "+''.join(N.get(x,x) for x in u['G'][a:i])+'+'+''.join(N.get(x,x) for x in u['G'][i:z]),(3,17),0,.5,(0,0,0),1);return cv2.copyMakeBorder(np.vstack([s,t]),1,1,1,1,cv2.BORDER_CONSTANT)
if __name__=='__main__':
    ids={}
    for k in('ra','sa','la','lk','ol'):
        I=[i for i,q in enumerate(J) if q['c']=='intra' and q['k']==k and not q['malo'] and np.isfinite(q['Dmin'])]
        if k in('lk','ol'):
            I=sorted(I,key=lambda i:-J[i]['Dmin']/J[i]['W'])[:20]+random.Random(1).sample(sorted(I,key=lambda i:-J[i]['Dmin']/J[i]['W'])[20:],20)
        random.Random(7).shuffle(I);ids[k]=I;T=[recorte(J[i],n+1) for n,i in enumerate(I)];
        while len(T)%8:T.append(np.full_like(T[0],255))
        cv2.imwrite(S+f'base_{k}.png',np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]));print(k,len(I))
    json.dump(ids,open(S+'base.json','w'))
