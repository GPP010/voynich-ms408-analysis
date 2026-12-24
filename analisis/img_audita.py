"""Auditoria a ciegas: uniones al azar, estratificadas pero barajadas; el recorte no dice la categoria."""
from img_ver import *
import random,json
from voy import load
DEB={('r','a'),('s','a'),('l','a'),('l','k'),('o','l')};FIR={('y','o'),('y','q'),('n','C'),('n','S'),('n','o'),('n','q')}
def cat(q):
    k=(q['a'],q['b'])
    if q['e']==3 or '?' in k: return None
    return 'intra' if q['e']==0 else 'debil' if k in DEB else 'firme' if k in FIR else 'otro'
if __name__=='__main__':
    R,J,Z,med=pickle.load(open(S+'hu.pkl','rb'));rnd=random.Random(int(sys.argv[1]));P=[]
    for c in ('debil','firme','intra'): P+=rnd.sample([i for i,q in enumerate(J) if cat(q)==c and not q['malo']],24)
    pg=sys.argv[2] if len(sys.argv)>2 else None;sal=f'_{pg}' if pg else ''
    if pg: P=rnd.sample([i for i,q in enumerate(J) if q['p']==pg and q['e']!=3 and '?' not in (q['a'],q['b'])],24)  # condicion 2 de exclusion
    rnd.shuffle(P);T=[];N={'C':'ch','S':'sh','T':'cth','K':'ckh','P':'cph','F':'cfh'}
    for k,i in enumerate(P):
        q=J[i];u=R[q['u']];im=IMS.setdefault(u['p'],lee(u['p']));x=q['x']+u['x0'];y=int(u['Y'][min(q['x'],len(u['Y'])-1)]);c=cv2.copyMakeBorder(im,80,80,120,120,cv2.BORDER_CONSTANT)[y+80-52:y+80+48,x+120-105:x+120+105].copy();c=cv2.resize(c,None,fx=1.45,fy=1.45,interpolation=cv2.INTER_CUBIC)
        X=c.shape[1]//2;cv2.line(c,(X,0),(X,18),(0,0,255),2);cv2.line(c,(X,122),(X,145),(0,0,255),2);t=np.full((26,c.shape[1],3),255,np.uint8);g=u['G'];j=q['j'];cv2.putText(t,f"{k+1}: "+'-'.join(N.get(z,z) for z in g[max(0,j-2):j])+' | '+'-'.join(N.get(z,z) for z in g[j:j+2]),(4,19),0,.6,(0,0,0),1);T.append(cv2.copyMakeBorder(np.vstack([c,t]),2,2,2,2,cv2.BORDER_CONSTANT))
    f=[np.hstack(T[i:i+6]) for i in range(0,len(P),6)];h=len(f)//2 if len(f)>6 else len(f);cv2.imwrite(S+f'au{sal}1.png',np.vstack(f[:h]));f[h:] and cv2.imwrite(S+f'au{sal}2.png',np.vstack(f[h:]));json.dump(P,open(S+f'au{sal}.json','w'))
